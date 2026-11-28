"""CLI result envelopes and human-readable rendering."""

from __future__ import annotations

import json
from typing import Any

from ai4science_hpc_common.models import ResultEnvelope

EXIT_OK = 0
EXIT_GENERAL = 1
EXIT_USAGE = 2
EXIT_AUTH = 3
EXIT_NOT_FOUND = 4
EXIT_PROVIDER = 5
EXIT_PENDING = 6
EXIT_PARTIAL = 7


class CliError(Exception):
    def __init__(
        self,
        message: str,
        *,
        code: str = "CliError",
        exit_code: int = EXIT_GENERAL,
        data: dict[str, Any] | None = None,
    ):
        super().__init__(message)
        self.message = message
        self.code = code
        self.exit_code = exit_code
        self.data = data or {}


def envelope(
    *,
    ok: bool,
    status: str = "success",
    summary: str = "",
    data: dict[str, Any] | None = None,
    warnings: list[str] | None = None,
    errors: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    return ResultEnvelope(
        ok=ok,
        status=status,  # type: ignore[arg-type]
        summary=summary,
        data=data or {},
        warnings=warnings or [],
        errors=errors or [],
    ).model_dump()


def _print_human_data(data: dict[str, Any]) -> None:
    for key, value in data.items():
        if isinstance(value, str):
            if "\n" in value:
                print(f"{key}:")
                print(value)
            else:
                print(f"{key}: {value}")
        elif isinstance(value, (int, float, bool)) or value is None:
            print(f"{key}: {value}")
        else:
            print(f"{key}:")
            print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def print_result(payload: dict[str, Any], *, json_output: bool) -> None:
    if json_output:
        print(json.dumps(payload, ensure_ascii=False, indent=2, default=str))
        return
    summary = str(payload.get("summary") or "")
    if summary:
        print(summary)
    data = payload.get("data") or {}
    if data:
        _print_human_data(data)
    for warning in payload.get("warnings") or []:
        print(f"[warning] {warning}")


def print_error(
    message: str,
    *,
    code: str = "CliError",
    data: dict[str, Any] | None = None,
    json_output: bool,
) -> None:
    payload = envelope(
        ok=False,
        status="failed",
        summary=message,
        data=data or {},
        errors=[{"code": code, "message": message}],
    )
    if json_output:
        print(json.dumps(payload, ensure_ascii=False, indent=2, default=str))
    else:
        print(f"[error] {message}")
        if data:
            _print_human_data(data)
