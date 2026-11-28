from __future__ import annotations

import json

import ai4science_hpc.cli as cli
import ai4science_hpc.config as config
from typer.testing import CliRunner

runner = CliRunner()


def _isolate_config(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "config_dir", lambda: tmp_path)
    monkeypatch.delenv("AI4SCIENCE_HPC_KEY", raising=False)
    monkeypatch.delenv("AI4SCIENCE_HPC_TOKEN", raising=False)
    monkeypatch.delenv("AI4SCIENCE_HPC_ENDPOINT", raising=False)


def test_key_file_is_read_and_env_takes_precedence(tmp_path, monkeypatch):
    _isolate_config(monkeypatch, tmp_path)
    path = config.save_key("file-key")

    assert path == tmp_path / "key"
    assert path.read_text(encoding="utf-8").strip() == "file-key"
    assert config.load_config().token == "file-key"

    monkeypatch.setenv("AI4SCIENCE_HPC_KEY", "env-key")
    assert config.load_config().token == "env-key"


def test_key_cli_set_status_path_and_clear(tmp_path, monkeypatch):
    _isolate_config(monkeypatch, tmp_path)

    result = runner.invoke(cli.app, ["key", "set"], input="secret-key\n")
    assert result.exit_code == 0
    assert "secret-key" not in result.output
    assert (tmp_path / "key").read_text(encoding="utf-8").strip() == "secret-key"

    status = runner.invoke(cli.app, ["--json", "key", "status"])
    assert status.exit_code == 0
    assert '"key": "set"' in status.output

    path = runner.invoke(cli.app, ["--json", "key", "path"])
    assert path.exit_code == 0
    assert json.loads(path.output)["data"]["key_path"] == str(tmp_path / "key")

    cleared = runner.invoke(cli.app, ["--json", "key", "clear"])
    assert cleared.exit_code == 0
    assert not (tmp_path / "key").exists()
