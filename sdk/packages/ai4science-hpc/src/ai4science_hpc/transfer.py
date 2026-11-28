"""Chunked upload and streaming download helpers for the CLI."""

from __future__ import annotations

import tarfile
import time
import zipfile
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any

from .client import HpcClient
from .output import EXIT_GENERAL, CliError

ProgressCallback = Callable[[int, int], None]


def _read_chunk(path: Path, index: int, chunk_size: int) -> bytes:
    start = (index - 1) * chunk_size
    with path.open("rb") as handle:
        handle.seek(start)
        return handle.read(chunk_size)


def _safe_local_relative(relative: str) -> Path:
    """Convert a remote relative path into a path that cannot escape locally."""
    value = str(relative or "").strip()
    if not value or "\x00" in value or "\\" in value:
        raise CliError("invalid remote relative path", code="InvalidRemotePath")
    posix = PurePosixPath(value)
    windows = PureWindowsPath(value)
    if (
        posix.is_absolute()
        or windows.is_absolute()
        or windows.drive
        or any(part in {"", ".", ".."} for part in posix.parts)
    ):
        raise CliError("remote path escapes the download directory", code="InvalidRemotePath")
    return Path(*posix.parts)


def upload_file(
    client: HpcClient,
    path: Path,
    *,
    remote_name: str = "",
    chunk_size: int | None = None,
    concurrency: int = 4,
    resume_upload_id: str = "",
    progress: ProgressCallback | None = None,
) -> dict[str, Any]:
    size = path.stat().st_size
    name = remote_name or path.name
    if resume_upload_id:
        status = client.get_upload(resume_upload_id)
        server_name = str(status.get("file_name") or "")
        server_size = int(status.get("size_bytes") or 0)
        if server_name and server_name != name:
            raise CliError(
                f"upload {resume_upload_id} is for {server_name!r}, not {name!r}",
                code="ResumeMismatch",
            )
        if server_size != size:
            raise CliError(
                f"upload {resume_upload_id} expects {server_size} bytes, local file has {size}",
                code="ResumeMismatch",
            )
        upload_id = resume_upload_id
        server_chunk_size = int(status["chunk_size"])
        total_chunks = int(status["total_chunks"])
        received = set(int(item) for item in status.get("received_chunks") or [])
        resumed = True
    else:
        created = client.create_upload(file_name=name, size_bytes=size, chunk_size=chunk_size)
        upload_id = str(created["upload_id"])
        server_chunk_size = int(created["chunk_size"])
        total_chunks = int(created["total_chunks"])
        received = set(int(item) for item in created.get("received_chunks") or [])
        resumed = bool(created.get("resume"))

    missing = [index for index in range(1, total_chunks + 1) if index not in received]
    completed = len(received)
    if progress is not None:
        progress(completed, total_chunks)

    def send(index: int) -> int:
        content = _read_chunk(path, index, server_chunk_size)
        last_error: Exception | None = None
        for attempt in range(3):
            try:
                client.upload_chunk(upload_id, index, content)
                return index
            except Exception as exc:  # noqa: BLE001 - retry transient transport failures
                last_error = exc
                if attempt < 2:
                    time.sleep(0.5 * (2**attempt))
        assert last_error is not None
        raise last_error

    errors: list[Exception] = []
    workers = max(1, min(int(concurrency), 16))
    if missing:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(send, index): index for index in missing}
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as exc:  # noqa: BLE001 - report first failure
                    errors.append(exc)
                    for pending in futures:
                        pending.cancel()
                    break
                completed += 1
                if progress is not None:
                    progress(completed, total_chunks)
    if errors:
        raise CliError(
            f"upload failed: {errors[0]}",
            code="UploadFailed",
            exit_code=EXIT_GENERAL,
            data={"upload_id": upload_id, "resume_upload_id": upload_id},
        )

    completed_payload = client.complete_upload(upload_id)
    return {
        **completed_payload,
        "upload_id": upload_id,
        "chunk_size": server_chunk_size,
        "total_chunks": total_chunks,
        "resumed": resumed,
    }


def download_file(
    client: HpcClient,
    job_id: str,
    remote_path: str,
    *,
    out_path: Path | None = None,
    progress: ProgressCallback | None = None,
) -> Path:
    destination = out_path or Path(PurePosixPath(remote_path).name or "download")
    if destination.is_dir():
        destination = destination / PurePosixPath(remote_path).name
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".part")
    total = 0
    try:
        with client.stream_download(job_id, remote_path) as response:
            if response.status_code >= 400:
                response.read()
                raise CliError(
                    f"download failed with HTTP {response.status_code}",
                    code="DownloadFailed",
                    exit_code=EXIT_GENERAL,
                )
            with temporary.open("wb") as handle:
                for chunk in response.iter_bytes(chunk_size=1024 * 1024):
                    if chunk:
                        handle.write(chunk)
                        total += len(chunk)
        temporary.replace(destination)
    finally:
        if temporary.exists():
            temporary.unlink(missing_ok=True)
    if progress is not None:
        progress(total, total)
    return destination


def _is_directory(item: dict[str, Any]) -> bool:
    for key in ("isDir", "is_dir", "isDirectory"):
        if key in item:
            return bool(item.get(key))
    file_type = str(item.get("type") or item.get("fileType") or "").casefold()
    if file_type in {"dir", "directory", "folder"}:
        return True
    return str(item.get("path") or "").endswith("/")


def _relative_to_request(item: dict[str, Any], remote_dir: str) -> str:
    raw = str(item.get("relative_path") or item.get("name") or "").strip("/")
    if raw:
        prefix = remote_dir.strip("/")
        if prefix and raw.startswith(prefix + "/"):
            return raw[len(prefix) + 1 :]
        if prefix and raw == prefix:
            return PurePosixPath(raw).name
        return raw
    return PurePosixPath(str(item.get("path") or "")).name


def list_tree(client: HpcClient, job_id: str, remote_dir: str = "") -> list[tuple[str, str]]:
    """Return ``(relative_path, remote_path)`` for every file below a directory."""
    result: list[tuple[str, str]] = []
    seen_files: set[tuple[str, str]] = set()
    pending = [remote_dir]
    seen_dirs: set[str] = set()
    while pending:
        current = pending.pop()
        if current in seen_dirs:
            continue
        seen_dirs.add(current)
        start = 0
        while True:
            payload = client.list_files(job_id, path=current, start=start, limit=500)
            items = payload.get("files") or []
            for item in items:
                if not isinstance(item, dict):
                    continue
                relative = _relative_to_request(item, remote_dir)
                remote_path = str(item.get("relative_path") or item.get("path") or "")
                if _is_directory(item):
                    pending.append(remote_path)
                else:
                    key = (relative, remote_path)
                    if key not in seen_files:
                        seen_files.add(key)
                        result.append(key)
            if len(items) < 500 or not items:
                break
            start += len(items)
    return result


def _make_archive(directory: Path, archive_format: str) -> Path:
    if archive_format == "zip":
        target = directory.with_name(directory.name + ".zip")
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in directory.rglob("*"):
                if path.is_file():
                    archive.write(path, path.relative_to(directory))
        return target
    target = directory.with_name(directory.name + ".tar.gz")
    with tarfile.open(target, "w:gz") as archive:
        archive.add(directory, arcname=directory.name)
    return target


def download_dir(
    client: HpcClient,
    job_id: str,
    remote_dir: str,
    *,
    out_dir: Path,
    concurrency: int = 4,
    archive_format: str = "tar.gz",
    progress: ProgressCallback | None = None,
) -> dict[str, Any]:
    files = list_tree(client, job_id, remote_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    base_dir = out_dir.resolve()
    workers = max(1, min(int(concurrency), 16))
    completed = 0

    def fetch(relative: str, remote_path: str) -> Path:
        local = out_dir / _safe_local_relative(relative)
        resolved = local.resolve()
        if resolved != base_dir and base_dir not in resolved.parents:
            raise CliError(
                f"remote path escapes the download directory: {relative!r}",
                code="InvalidRemotePath",
            )
        return download_file(client, job_id, remote_path, out_path=local)

    errors: list[str] = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(fetch, relative, remote_path): relative for relative, remote_path in files
        }
        for future in as_completed(futures):
            try:
                future.result()
            except Exception as exc:  # noqa: BLE001 - keep downloading other files
                errors.append(f"{futures[future]}: {exc}")
            completed += 1
            if progress is not None:
                progress(completed, len(files))

    archive_path = ""
    if archive_format and archive_format != "none":
        archive_path = str(_make_archive(out_dir, archive_format))
    return {
        "job_id": job_id,
        "remote_dir": remote_dir,
        "local_dir": str(out_dir),
        "file_count": len(files),
        "downloaded_count": len(files) - len(errors),
        "errors": errors,
        "archive": archive_path,
    }
