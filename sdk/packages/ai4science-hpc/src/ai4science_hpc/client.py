"""HTTP client for the AI4Science HPC API."""

from __future__ import annotations

import time
from typing import Any

import httpx

from .config import CliConfig
from .output import EXIT_AUTH, EXIT_GENERAL, EXIT_NOT_FOUND, EXIT_PROVIDER, EXIT_USAGE


class HpcApiError(Exception):
    def __init__(
        self,
        message: str,
        *,
        status_code: int = 0,
        code: str = "ApiError",
        data: dict[str, Any] | None = None,
        retryable: bool = False,
        retry_after: float | None = None,
    ):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.data = data or {}
        self.retryable = retryable
        self.retry_after = retry_after

    @property
    def exit_code(self) -> int:
        if self.status_code in {401, 403}:
            return EXIT_AUTH
        if self.status_code == 404:
            return EXIT_NOT_FOUND
        if self.status_code == 422:
            return EXIT_USAGE
        if self.status_code in {0, 408, 429} or self.status_code >= 500:
            return EXIT_PROVIDER
        return EXIT_GENERAL


class HpcClient:
    def __init__(self, config: CliConfig, *, timeout: float = 120.0):
        self.config = config
        self._http = httpx.Client(
            base_url=config.endpoint,
            headers={"Authorization": f"Bearer {config.token}"} if config.token else {},
            timeout=httpx.Timeout(timeout, connect=min(15.0, timeout)),
        )

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> HpcClient:
        return self

    def __exit__(self, *_args) -> None:
        self.close()

    def _request(self, method: str, path: str, *, retry: bool = False, **kwargs: Any) -> Any:
        attempts = 3 if retry or method.upper() in {"GET", "HEAD", "PUT"} else 1
        for attempt in range(attempts):
            try:
                response = self._http.request(method, path, **kwargs)
            except httpx.HTTPError as exc:
                if attempt + 1 < attempts:
                    time.sleep(0.5 * (2**attempt))
                    continue
                raise HpcApiError(
                    f"cannot reach {self.config.endpoint}: {exc}",
                    code="NetworkError",
                    retryable=True,
                ) from exc

            if response.status_code in {408, 429, 500, 502, 503, 504}:
                retry_after = response.headers.get("Retry-After")
                try:
                    delay = float(retry_after) if retry_after else 0.5 * (2**attempt)
                except ValueError:
                    delay = 0.5 * (2**attempt)
                if attempt + 1 < attempts:
                    response.close()
                    time.sleep(max(0.0, min(delay, 10.0)))
                    continue

            if response.status_code >= 400:
                payload: dict[str, Any] = {}
                try:
                    parsed = response.json()
                    if isinstance(parsed, dict):
                        payload = parsed
                except ValueError:
                    payload = {}
                message = str(
                    payload.get("message")
                    or payload.get("detail")
                    or response.text
                    or "request failed"
                )
                retry_after = response.headers.get("Retry-After")
                try:
                    parsed_retry_after = float(retry_after) if retry_after else None
                except ValueError:
                    parsed_retry_after = None
                raise HpcApiError(
                    message,
                    status_code=response.status_code,
                    code=str(payload.get("code") or "ApiError"),
                    data=payload.get("data") if isinstance(payload.get("data"), dict) else {},
                    retryable=response.status_code in {408, 429} or response.status_code >= 500,
                    retry_after=parsed_retry_after,
                )
            if response.status_code == 204:
                return {}
            return response.json()

    def health(self) -> dict[str, Any]:
        return self._request("GET", "/health")

    def discover(self) -> dict[str, Any]:
        # Discovery is read-only despite using POST for its payload shape.
        return self._request("POST", "/v1/hpc/discover", retry=True)

    def resources(self, cluster_id: str) -> dict[str, Any]:
        return self._request("GET", f"/v1/hpc/resources/{cluster_id}")

    def software(
        self, query: str = "", *, cluster_id: str = "", offset: int = 0, limit: int = 20
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/v1/hpc/software",
            params={
                "query": query,
                "cluster_id": cluster_id,
                "offset": offset,
                "limit": limit,
            },
        )

    def create_upload(
        self, *, file_name: str, size_bytes: int, chunk_size: int | None = None
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/v1/hpc/uploads",
            json={
                "file_name": file_name,
                "size_bytes": size_bytes,
                "chunk_size": chunk_size,
            },
        )

    def get_upload(self, upload_id: str) -> dict[str, Any]:
        return self._request("GET", f"/v1/hpc/uploads/{upload_id}")

    def upload_chunk(self, upload_id: str, index: int, content: bytes) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/v1/hpc/uploads/{upload_id}/chunks/{index}",
            content=content,
            headers={"Content-Type": "application/octet-stream"},
        )

    def complete_upload(self, upload_id: str) -> dict[str, Any]:
        return self._request("POST", f"/v1/hpc/uploads/{upload_id}/complete")

    def submit_job(self, payload: dict[str, Any], *, idempotency_key: str = "") -> dict[str, Any]:
        headers = {"Idempotency-Key": idempotency_key} if idempotency_key else {}
        return self._request("POST", "/v1/hpc/jobs", json=payload, headers=headers)

    def list_jobs(self, *, page: int = 1, page_size: int = 20) -> dict[str, Any]:
        return self._request("GET", "/v1/hpc/jobs", params={"page": page, "page_size": page_size})

    def get_job(self, job_id: str, *, detail: bool = False) -> dict[str, Any]:
        return self._request(
            "GET", f"/v1/hpc/jobs/{job_id}", params={"detail": str(detail).lower()}
        )

    def get_logs(
        self,
        job_id: str,
        *,
        stream: str = "stdout",
        path: str = "",
        page: int = 1,
        direction: str = "UP",
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            f"/v1/hpc/jobs/{job_id}/logs",
            params={
                "stream": stream,
                "path": path,
                "page": page,
                "direction": direction,
            },
        )

    def list_files(
        self,
        job_id: str,
        *,
        path: str = "",
        start: int = 0,
        limit: int = 100,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            f"/v1/hpc/jobs/{job_id}/files",
            params={"path": path, "start": start, "limit": limit},
        )

    def cancel_job(self, job_id: str) -> dict[str, Any]:
        return self._request("POST", f"/v1/hpc/jobs/{job_id}/cancel")

    def quota(self) -> dict[str, Any]:
        return self._request("GET", "/v1/hpc/quota")

    def stream_download(self, job_id: str, remote_path: str):
        return self._http.stream(
            "GET",
            f"/v1/hpc/jobs/{job_id}/download",
            params={"path": remote_path},
        )
