"""AI4Science HPC command-line interface."""

from __future__ import annotations

import getpass
import runpy
import shutil
import sys
import time
import uuid
from functools import wraps
from pathlib import Path

import typer

from . import __version__
from .client import HpcApiError, HpcClient
from .config import clear_key, key_path, load_config, save_key
from .doctor import run_doctor
from .output import (
    EXIT_GENERAL,
    EXIT_PARTIAL,
    EXIT_PENDING,
    EXIT_USAGE,
    CliError,
    envelope,
    print_error,
    print_result,
)
from .transfer import download_dir, download_file, upload_file

app = typer.Typer(
    name="ai4science-hpc",
    help="Submit and manage SCNet HPC jobs from the command line.",
    no_args_is_help=True,
    invoke_without_command=True,
    rich_markup_mode=None,
)
key_app = typer.Typer(help="Manage the website-issued API key.", rich_markup_mode=None)
skills_app = typer.Typer(help="Install and inspect bundled HPC skills.", rich_markup_mode=None)
app.add_typer(key_app, name="key")
app.add_typer(skills_app, name="skills")


def _ctx_json(ctx: typer.Context | None) -> bool:
    return bool(ctx and ctx.obj and ctx.obj.get("json"))


def _handle_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        ctx = kwargs.get("ctx")
        if ctx is None and args and isinstance(args[0], typer.Context):
            ctx = args[0]
        json_output = _ctx_json(ctx)
        try:
            return func(*args, **kwargs)
        except (CliError, HpcApiError) as exc:
            print_error(
                exc.message,
                code=exc.code,
                data=exc.data,
                json_output=json_output,
            )
            raise typer.Exit(code=exc.exit_code) from exc
        except typer.Exit:
            raise
        except Exception as exc:  # noqa: BLE001 - CLI boundary
            print_error(str(exc), code="UnexpectedError", json_output=json_output)
            raise typer.Exit(code=EXIT_GENERAL) from exc

    return wrapper


def _client_or_fail() -> HpcClient:
    config = load_config()
    if not config.token:
        raise CliError(
            "no API key configured; run `ai4science-hpc key set` or set AI4SCIENCE_HPC_KEY",
            code="KeyRequired",
            exit_code=3,
        )
    return HpcClient(config)


def _progress_enabled(ctx: typer.Context | None) -> bool:
    return bool(ctx and ctx.obj and ctx.obj.get("progress"))


def _progress(label: str, ctx: typer.Context | None = None):
    enabled = _progress_enabled(ctx)

    def callback(done: int, total: int) -> None:
        if enabled and total:
            print(f"\r{label}: {done}/{total}", end="", file=sys.stderr, flush=True)
            if done >= total:
                print(file=sys.stderr)

    return callback


@app.callback()
def main_callback(
    ctx: typer.Context,
    json_output: bool = typer.Option(False, "--json", help="Emit a JSON result envelope."),
    no_progress: bool = typer.Option(
        False, "--no-progress", help="Disable transfer progress output."
    ),
    version: bool = typer.Option(
        False, "--version", is_eager=True, help="Show the CLI version and exit."
    ),
) -> None:
    ctx.ensure_object(dict)
    ctx.obj["json"] = json_output
    ctx.obj["progress"] = bool(not json_output and not no_progress and sys.stderr.isatty())
    if version:
        if json_output:
            print_result(
                envelope(
                    ok=True,
                    summary=f"ai4science-hpc {__version__}",
                    data={"version": __version__},
                ),
                json_output=True,
            )
        else:
            print(f"ai4science-hpc {__version__}")
        raise typer.Exit(code=0)
    if ctx.invoked_subcommand is None:
        if json_output:
            print_result(
                envelope(
                    ok=False,
                    status="failed",
                    summary="a command is required",
                    errors=[{"code": "CommandRequired", "message": "a command is required"}],
                ),
                json_output=True,
            )
            raise typer.Exit(code=EXIT_USAGE)
        typer.echo(ctx.get_help())
        raise typer.Exit(code=EXIT_USAGE)


# ---------------------------------------------------------------------------
# key / discovery
# ---------------------------------------------------------------------------


@key_app.command("set")
@_handle_errors
def key_set(ctx: typer.Context) -> None:
    if sys.stdin.isatty():
        value = getpass.getpass("Paste the AI4Science API key: ")
    else:
        value = sys.stdin.read()
    value = value.strip()
    if not value:
        raise CliError(
            "no API key provided; pipe it on stdin or run this command interactively",
            code="KeyRequired",
            exit_code=EXIT_USAGE,
        )
    path = save_key(value)
    payload = envelope(
        ok=True,
        summary=f"API key saved to {path}",
        data={"key_path": str(path), "endpoint": load_config().endpoint},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@key_app.command("status")
@_handle_errors
def key_status(ctx: typer.Context) -> None:
    config = load_config()
    payload = envelope(
        ok=bool(config.token),
        status="success" if config.token else "failed",
        summary="API key configured" if config.token else "no API key configured",
        data={
            "endpoint": config.endpoint,
            "key": "set" if config.token else "missing",
            "key_path": str(key_path()),
        },
    )
    print_result(payload, json_output=_ctx_json(ctx))


@key_app.command("path")
@_handle_errors
def key_path_command(ctx: typer.Context) -> None:
    payload = envelope(
        ok=True,
        summary="API key path",
        data={"key_path": str(key_path())},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@key_app.command("clear")
@_handle_errors
def key_clear(ctx: typer.Context) -> None:
    removed = clear_key()
    payload = envelope(
        ok=True,
        summary="API key removed" if removed else "no API key to remove",
        data={"key_path": str(key_path())},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("doctor")
@_handle_errors
def doctor(ctx: typer.Context) -> None:
    def report(name: str, ok: bool, detail: str) -> None:
        if _progress_enabled(ctx):
            status = "ok" if ok else "failed"
            suffix = f" ({detail})" if detail else ""
            print(f"[doctor] {name}: {status}{suffix}", file=sys.stderr, flush=True)

    result = run_doctor(load_config(), progress=report)
    payload = envelope(
        ok=bool(result["ok"]),
        status="success" if result["ok"] else "failed",
        summary=str(result["summary"]),
        data={"checks": result["checks"]},
    )
    print_result(payload, json_output=_ctx_json(ctx))
    if not result["ok"]:
        raise typer.Exit(code=EXIT_GENERAL)


@app.command("discover")
@_handle_errors
def discover(ctx: typer.Context) -> None:
    with _client_or_fail() as client:
        data = client.discover()
    payload = envelope(
        ok=True,
        summary=f"found {len(data.get('centers') or [])} computing center(s)",
        data=data,
        warnings=list(data.get("warnings") or []),
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("resources")
@_handle_errors
def resources(ctx: typer.Context, cluster_id: str = typer.Argument(...)) -> None:
    with _client_or_fail() as client:
        data = client.resources(cluster_id)
    payload = envelope(
        ok=True,
        summary=f"resources for {cluster_id}",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("software")
@_handle_errors
def software(
    ctx: typer.Context,
    query: str = typer.Argument(default=""),
    cluster_id: str = typer.Option("", "--cluster"),
    offset: int = typer.Option(0, min=0),
    limit: int = typer.Option(20, min=1, max=100),
) -> None:
    with _client_or_fail() as client:
        data = client.software(query, cluster_id=cluster_id, offset=offset, limit=limit)
    payload = envelope(
        ok=True,
        summary=f"{data.get('total', 0)} matching software item(s)",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


# ---------------------------------------------------------------------------
# upload / submit
# ---------------------------------------------------------------------------


@app.command("upload")
@_handle_errors
def upload(
    ctx: typer.Context,
    path: Path = typer.Argument(..., exists=True, dir_okay=False),
    name: str = typer.Option("", help="Remote file name."),
    chunk_size: int | None = typer.Option(None, help="Chunk size in bytes."),
    concurrency: int = typer.Option(4, min=1, max=16),
    resume: str = typer.Option("", help="Resume an existing upload id."),
) -> None:
    with _client_or_fail() as client:
        data = upload_file(
            client,
            path,
            remote_name=name,
            chunk_size=chunk_size,
            concurrency=concurrency,
            resume_upload_id=resume,
            progress=_progress("upload", ctx),
        )
    payload = envelope(
        ok=True,
        summary=f"uploaded {path.name}",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("submit")
@_handle_errors
def submit(
    ctx: typer.Context,
    command: str = typer.Option(
        ..., "--command", help="Remote command run from the work directory."
    ),
    nodes: int = typer.Option(1, min=1),
    cpus_per_node: int = typer.Option(1, "--cpus", min=1),
    gpus_per_node: int = typer.Option(0, "--gpus", min=0),
    dcus_per_node: int = typer.Option(0, "--dcus", min=0),
    wall_time: str = typer.Option("01:00:00", "--wall-time"),
    job_name: str = typer.Option("ai4science-job", "--job-name"),
    cluster_id: str = typer.Option("", "--cluster"),
    queue: str = typer.Option("", "--queue"),
    software: str = typer.Option(
        "",
        "--software",
        help="Catalog software key (for example vasp or orca); applies its scheduler requirements.",
    ),
    glibc_version: str = typer.Option(
        "", "--glibc", help="SCNet glibc comment; requires --exclusive and is rarely needed."
    ),
    exclusive: bool = typer.Option(False, "--exclusive"),
    input_paths: list[Path] = typer.Option([], "--input", help="Local input file (repeatable)."),
    file_refs: list[str] = typer.Option(
        [], "--file-ref", help="Existing upload file_ref (repeatable)."
    ),
    idempotency_key: str = typer.Option(
        "", "--idempotency-key", help="Stable key for retry-safe submission."
    ),
) -> None:
    inputs: list[dict[str, str]] = []
    with _client_or_fail() as client:
        for path in input_paths:
            uploaded = upload_file(
                client,
                path,
                progress=_progress(f"upload {path.name}", ctx),
            )
            inputs.append({"file_ref": str(uploaded["file_ref"]), "target_name": path.name})
        for file_ref in file_refs:
            inputs.append({"file_ref": file_ref, "target_name": ""})
        payload = {
            "command": command,
            "nodes": nodes,
            "cpus_per_node": cpus_per_node,
            "gpus_per_node": gpus_per_node,
            "dcus_per_node": dcus_per_node,
            "wall_time": wall_time,
            "job_name": job_name,
            "cluster_id": cluster_id,
            "queue": queue,
            "software_key": software.strip(),
            "glibc_version": glibc_version,
            "exclusive": exclusive,
            "input_files": inputs,
        }
        submitted_key = idempotency_key.strip() or uuid.uuid4().hex
        data = client.submit_job(payload, idempotency_key=submitted_key)
    result = envelope(
        ok=True,
        summary=f"submitted {data.get('job_id')}",
        data={**data, "idempotency_key": submitted_key},
    )
    print_result(result, json_output=_ctx_json(ctx))


# ---------------------------------------------------------------------------
# jobs
# ---------------------------------------------------------------------------


@app.command("jobs")
@_handle_errors
def jobs(
    ctx: typer.Context,
    page: int = typer.Option(1, min=1),
    page_size: int = typer.Option(20, min=1, max=100),
) -> None:
    with _client_or_fail() as client:
        data = client.list_jobs(page=page, page_size=page_size)
    payload = envelope(
        ok=True,
        summary=f"{data.get('total', 0)} job(s)",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("status")
@_handle_errors
def status(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    detail: bool = typer.Option(False, "--detail"),
) -> None:
    with _client_or_fail() as client:
        data = client.get_job(job_id, detail=detail)
    payload = envelope(
        ok=True,
        summary=f"{job_id}: {data.get('state')}",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("logs")
@_handle_errors
def logs(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    stream: str = typer.Option("stdout", "--stream"),
    path: str = typer.Option("", "--path"),
    page: int = typer.Option(1, min=1),
    direction: str = typer.Option("UP", "--direction"),
    out: Path | None = typer.Option(None, "--out", help="Write the log content to a local file."),
) -> None:
    with _client_or_fail() as client:
        data = client.get_logs(job_id, stream=stream, path=path, page=page, direction=direction)
    if out is not None:
        destination = out
        if destination.is_dir():
            destination = destination / (Path(path).name or f"{job_id}-{stream}.log")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(str(data.get("content") or ""), encoding="utf-8")
        data = {**data, "local_path": str(destination)}
    payload = envelope(
        ok=True,
        summary=f"logs for {job_id}",
        data=data,
        warnings=list(data.get("warnings") or []),
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("files")
@_handle_errors
def files(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    path: str = typer.Option("", "--path"),
    start: int = typer.Option(0, min=0),
    limit: int = typer.Option(100, min=1, max=500),
) -> None:
    with _client_or_fail() as client:
        data = client.list_files(job_id, path=path, start=start, limit=limit)
    payload = envelope(
        ok=True,
        summary=f"{len(data.get('files') or [])} file(s)",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("wait")
@_handle_errors
def wait(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    seconds: int = typer.Option(60, min=1, max=3600),
    verbose: bool = typer.Option(False, "--verbose", help="Print polling state to stderr."),
) -> None:
    started = time.monotonic()
    deadline = started + seconds
    last: dict = {}
    with _client_or_fail() as client:
        while True:
            last = client.get_job(job_id)
            if verbose and not _ctx_json(ctx):
                elapsed = int(time.monotonic() - started)
                print(
                    f"[wait] state={last.get('state')} elapsed={elapsed}s",
                    file=sys.stderr,
                    flush=True,
                )
            if last.get("is_terminal"):
                break
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            time.sleep(min(5.0, max(1.0, remaining)))
    terminal = bool(last.get("is_terminal"))
    payload = envelope(
        ok=terminal,
        status="success" if terminal else "partial",
        summary=(
            f"{job_id}: {last.get('state')}"
            if terminal
            else f"{job_id} is still {last.get('state')}; background polling continues"
        ),
        data=last,
    )
    print_result(payload, json_output=_ctx_json(ctx))
    if not terminal:
        raise typer.Exit(code=EXIT_PENDING)


@app.command("cancel")
@_handle_errors
def cancel(ctx: typer.Context, job_id: str = typer.Argument(...)) -> None:
    with _client_or_fail() as client:
        data = client.cancel_job(job_id)
    payload = envelope(
        ok=True,
        summary=f"cancellation requested for {job_id}",
        data=data,
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("download")
@_handle_errors
def download(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    remote_path: str = typer.Argument(...),
    out: Path | None = typer.Option(None, "--out"),
) -> None:
    with _client_or_fail() as client:
        destination = download_file(
            client, job_id, remote_path, out_path=out, progress=_progress("download", ctx)
        )
    payload = envelope(
        ok=True,
        summary=f"downloaded {remote_path}",
        data={"local_path": str(destination)},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@app.command("download-dir")
@_handle_errors
def download_dir_command(
    ctx: typer.Context,
    job_id: str = typer.Argument(...),
    remote_dir: str = typer.Argument(default=""),
    out: Path | None = typer.Option(
        None, "--out", help="Directory to populate; archive is written as <out>.<format>."
    ),
    concurrency: int = typer.Option(4, min=1, max=16),
    archive_format: str = typer.Option("tar.gz", "--format", help="tar.gz, zip, or none."),
) -> None:
    if archive_format not in {"tar.gz", "zip", "none"}:
        raise CliError("archive format must be tar.gz, zip, or none", code="InvalidArchiveFormat")
    destination = out or Path(Path(remote_dir).name or "downloads")
    with _client_or_fail() as client:
        data = download_dir(
            client,
            job_id,
            remote_dir,
            out_dir=destination,
            concurrency=concurrency,
            archive_format=archive_format,
            progress=_progress("download", ctx),
        )
    payload = envelope(
        ok=not data.get("errors"),
        status="success" if not data.get("errors") else "partial",
        summary=f"downloaded {data.get('downloaded_count')}/{data.get('file_count')} file(s)",
        data=data,
        warnings=list(data.get("errors") or []),
    )
    print_result(payload, json_output=_ctx_json(ctx))
    if data.get("errors"):
        raise typer.Exit(code=EXIT_PARTIAL)


@app.command("quota")
@_handle_errors
def quota(ctx: typer.Context) -> None:
    with _client_or_fail() as client:
        data = client.quota()
    payload = envelope(ok=True, summary="quota", data=data)
    print_result(payload, json_output=_ctx_json(ctx))


# ---------------------------------------------------------------------------
# skills
# ---------------------------------------------------------------------------


def _skills_root() -> Path:
    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
        return base / "ai4science_hpc" / "skills"
    return Path(__file__).resolve().parent / "skills"


@skills_app.command("list")
@_handle_errors
def skills_list(ctx: typer.Context) -> None:
    root = _skills_root()
    items = []
    if root.is_dir():
        for path in sorted(item for item in root.iterdir() if item.is_dir()):
            if (path / "SKILL.md").exists() or (path / "skill.json").exists():
                items.append(path.name)
    payload = envelope(
        ok=True,
        summary=f"{len(items)} bundled skill(s)",
        data={"skills": items, "package_path": str(root)},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@skills_app.command("install")
@_handle_errors
def skills_install(
    ctx: typer.Context,
    dest: Path = typer.Option(Path(".ai4science/skills"), "--dest"),
    force: bool = typer.Option(False, "--force"),
) -> None:
    source = _skills_root()
    if not source.is_dir():
        raise CliError("bundled skills directory is missing", code="SkillsMissing")
    if dest.exists() and not force:
        raise CliError(
            f"{dest} already exists; pass --force to merge",
            code="DestinationExists",
        )
    dest.mkdir(parents=True, exist_ok=True)
    for path in sorted(item for item in source.iterdir() if item.is_dir()):
        shutil.copytree(path, dest / path.name, dirs_exist_ok=True)
    payload = envelope(
        ok=True,
        summary=f"skills installed to {dest}",
        data={"destination": str(dest.resolve())},
    )
    print_result(payload, json_output=_ctx_json(ctx))


@skills_app.command("path")
@_handle_errors
def skills_path(ctx: typer.Context) -> None:
    payload = envelope(
        ok=True,
        summary="skill paths",
        data={
            "package_path": str(_skills_root()),
            "default_install_path": str(Path(".ai4science/skills").resolve()),
        },
    )
    print_result(payload, json_output=_ctx_json(ctx))


@skills_app.command(
    "run",
    context_settings={"allow_extra_args": True, "ignore_unknown_options": True},
    help="Run a bundled skill Python script with the CLI's Python runtime.",
)
@_handle_errors
def skills_run(
    ctx: typer.Context,
    skill: str = typer.Argument(..., help="Bundled skill name, for example molecular-esp."),
    script: str = typer.Argument(..., help="Script path relative to the skill directory."),
) -> None:
    root = _skills_root().resolve()
    target = (root / skill / script).resolve()
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise CliError(
            "skill script escapes the bundled skills directory", code="InvalidSkill"
        ) from exc
    if target.suffix != ".py" or not target.is_file():
        raise CliError(f"skill script not found: {skill}/{script}", code="SkillScriptNotFound")
    previous_argv = sys.argv
    try:
        sys.argv = [str(target), *ctx.args]
        runpy.run_path(str(target), run_name="__main__")
    except SystemExit as exc:
        code = exc.code
        if isinstance(code, int):
            raise typer.Exit(code=code) from exc
        if code is None:
            raise typer.Exit() from exc
        print_error(str(code), code="SkillRunFailed", json_output=_ctx_json(ctx))
        raise typer.Exit(code=EXIT_GENERAL) from exc
    finally:
        sys.argv = previous_argv


def main() -> None:
    # Keep JSON output UTF-8 even when stdout is redirected on Windows.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8")
            except (TypeError, ValueError):
                pass
    # Accept ``--json`` before or after the subcommand, which is friendlier for
    # agent-generated shell commands.  Do not touch arguments after a ``--``
    # separator: those belong to a skill script.
    args = sys.argv[1:]
    separator = args.index("--") if "--" in args else len(args)
    before_separator = args[:separator]
    if "--json" in before_separator:
        before_separator = ["--json"] + [item for item in before_separator if item != "--json"]
    args = before_separator + args[separator:]
    app(args=args)


if __name__ == "__main__":
    main()
