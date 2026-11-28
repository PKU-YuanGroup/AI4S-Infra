"""CLI configuration and website-issued API key storage."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

import platformdirs
import tomli_w

DEFAULT_ENDPOINT = "https://hpc.e2sci.com"
CONFIG_DIR_NAME = "ai4science-hpc"
CONFIG_FILE_NAME = "config.toml"
KEY_FILE_NAME = "key"


@dataclass(frozen=True)
class CliConfig:
    endpoint: str
    token: str
    config_path: Path


def config_dir() -> Path:
    return Path(platformdirs.user_config_dir(CONFIG_DIR_NAME, appauthor=False))


def config_path() -> Path:
    return config_dir() / CONFIG_FILE_NAME


def key_path() -> Path:
    """Return the file where the website-issued API key is stored."""
    return config_dir() / KEY_FILE_NAME


def _read_file(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        with path.open("rb") as handle:
            payload = tomllib.load(handle)
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _read_key(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def load_config() -> CliConfig:
    path = config_path()
    payload = _read_file(path)
    endpoint = (
        os.getenv("AI4SCIENCE_HPC_ENDPOINT")
        or str(payload.get("endpoint") or "")
        or DEFAULT_ENDPOINT
    )
    # AI4SCIENCE_HPC_KEY is the public name. Keep the old TOKEN variable as a
    # compatibility alias for existing local environments.
    token = (
        os.getenv("AI4SCIENCE_HPC_KEY")
        or os.getenv("AI4SCIENCE_HPC_TOKEN")
        or _read_key(key_path())
        or str(payload.get("token") or "")
    )
    return CliConfig(endpoint=endpoint.rstrip("/"), token=token.strip(), config_path=path)


def save_key(key: str) -> Path:
    """Store the key as plaintext with user-only permissions and an atomic replace."""
    value = key.strip()
    if not value:
        raise ValueError("API key is empty")
    path = key_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(value + "\n", encoding="utf-8")
    try:
        temporary.chmod(0o600)
    except OSError:
        pass
    temporary.replace(path)
    return path


def clear_key() -> bool:
    """Remove the API key file and any legacy token in config.toml."""
    removed = False
    path = key_path()
    if path.exists():
        path.unlink()
        removed = True
    config = _read_file(config_path())
    if "token" in config:
        config.pop("token")
        config_file = config_path()
        with config_file.open("wb") as handle:
            tomli_w.dump(config, handle)
        removed = True
    return removed
