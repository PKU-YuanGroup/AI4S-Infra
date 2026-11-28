from __future__ import annotations

from pathlib import Path

import ai4science_hpc.client as client_module
from ai4science_hpc.client import HpcClient
from ai4science_hpc.config import CliConfig


class RetryResponse:
    def __init__(self, status_code: int, payload: dict | None = None):
        self.status_code = status_code
        self.headers: dict[str, str] = {}
        self._payload = payload or {}

    def json(self):
        return self._payload

    @property
    def text(self):
        return ""

    def close(self):
        return None


class RetryHttp:
    def __init__(self):
        self.calls = 0

    def request(self, _method, _path, **_kwargs):
        self.calls += 1
        if self.calls == 1:
            return RetryResponse(503)
        return RetryResponse(200, {"ok": True})


def test_get_retries_transient_server_error(monkeypatch):
    monkeypatch.setattr(client_module.time, "sleep", lambda _seconds: None)
    client = HpcClient(
        CliConfig(
            endpoint="https://hpc.example",
            token="key",
            config_path=Path("config.toml"),
        )
    )
    fake_http = RetryHttp()
    client._http = fake_http  # type: ignore[assignment]

    assert client._request("GET", "/v1/hpc/quota") == {"ok": True}
    assert fake_http.calls == 2


def test_discover_retries_read_only_post(monkeypatch):
    monkeypatch.setattr(client_module.time, "sleep", lambda _seconds: None)
    client = HpcClient(
        CliConfig(
            endpoint="https://hpc.example",
            token="key",
            config_path=Path("config.toml"),
        )
    )
    fake_http = RetryHttp()
    client._http = fake_http  # type: ignore[assignment]

    assert client.discover() == {"ok": True}
    assert fake_http.calls == 2
