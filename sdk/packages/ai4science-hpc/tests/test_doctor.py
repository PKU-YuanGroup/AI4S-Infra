from __future__ import annotations

from pathlib import Path

import ai4science_hpc.doctor as doctor
from ai4science_hpc.client import HpcApiError
from ai4science_hpc.config import CliConfig


class FailingDiscoverClient:
    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def health(self):
        return {"status": "ok"}

    def discover(self):
        raise HpcApiError("provider unavailable", code="ProviderError")


def test_doctor_fails_when_discover_fails(monkeypatch):
    monkeypatch.setattr(doctor, "HpcClient", lambda _config, **_kwargs: FailingDiscoverClient())
    result = doctor.run_doctor(
        CliConfig(
            endpoint="https://hpc.example",
            token="key",
            config_path=Path("config.toml"),
        )
    )

    assert result["ok"] is False
    assert any(
        check["name"] == "api:discover" and check["ok"] is False for check in result["checks"]
    )


def test_doctor_reports_each_check(monkeypatch):
    monkeypatch.setattr(doctor, "HpcClient", lambda _config, **_kwargs: FailingDiscoverClient())
    seen: list[tuple[str, bool]] = []

    result = doctor.run_doctor(
        CliConfig(
            endpoint="https://hpc.example",
            token="key",
            config_path=Path("config.toml"),
        ),
        progress=lambda name, ok, _detail: seen.append((name, ok)),
    )

    assert result["ok"] is False
    assert ("api:health", True) in seen
    assert ("api:discover", False) in seen
