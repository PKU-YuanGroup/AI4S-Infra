"""Environment and connectivity checks for the CLI."""

from __future__ import annotations

import importlib
import os
from collections.abc import Callable
from pathlib import Path
from typing import Any

from .client import HpcApiError, HpcClient
from .config import CliConfig

DoctorProgress = Callable[[str, bool, str], None]
DOCTOR_TIMEOUT_SECONDS = 20.0


def _check(name: str, ok: bool, detail: str = "") -> dict[str, Any]:
    return {"name": name, "ok": ok, "detail": detail}


def run_doctor(
    config: CliConfig,
    *,
    progress: DoctorProgress | None = None,
    timeout: float = DOCTOR_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def add(name: str, ok: bool, detail: str = "") -> None:
        item = _check(name, ok, detail)
        checks.append(item)
        if progress is not None:
            progress(name, ok, detail)

    add(
        "config",
        bool(config.token),
        f"endpoint={config.endpoint} token={'set' if config.token else 'missing'}",
    )
    try:
        writable = Path.cwd().is_dir() and os.access(Path.cwd(), os.W_OK)
    except OSError:
        writable = False
    add("workspace", writable, str(Path.cwd()))

    for module, extra in (
        ("PIL", "esp"),
        ("matplotlib", "esp"),
        ("pymatgen", "vasp"),
    ):
        try:
            importlib.import_module(module)
            add(f"python:{module}", True, "installed")
        except Exception:  # noqa: BLE001
            add(
                f"python:{module}",
                False,
                f"missing; install with: uv tool install 'ai4science-hpc[{extra}]'",
            )

    if not config.token:
        return {
            "ok": False,
            "summary": "doctor found configuration problems",
            "checks": checks,
        }

    try:
        with HpcClient(config, timeout=timeout) as client:
            health = client.health()
            add("api:health", True, str(health.get("status") or "ok"))
            try:
                discover = client.discover()
                centers = discover.get("centers") or []
                add(
                    "api:discover",
                    bool(centers),
                    f"{len(centers)} center(s), "
                    f"{len(discover.get('software_keys') or [])} software key(s)",
                )
                software_keys = set(discover.get("software_keys") or [])
                for key in ("orca", "multiwfn", "vmd"):
                    add(
                        f"software:{key}",
                        key in software_keys,
                        "present in prod catalog" if key in software_keys else "not found",
                    )
            except HpcApiError as exc:
                add("api:discover", False, exc.message)
    except HpcApiError as exc:
        add("api:health", False, exc.message)

    ok = all(
        item["ok"]
        for item in checks
        if item["name"] in {"config", "workspace", "api:health", "api:discover"}
    )
    return {
        "ok": ok,
        "summary": "doctor checks completed" if ok else "doctor found problems",
        "checks": checks,
    }
