from __future__ import annotations

import json

import ai4science_hpc.cli as cli
from typer.testing import CliRunner

runner = CliRunner()


class FakeClient:
    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def get_job(self, _job_id):
        return {"job_id": "job", "state": "running", "is_terminal": False}

    def get_logs(self, _job_id, **_kwargs):
        return {"job_id": "job", "stream": "stdout", "content": "hello\n", "warnings": []}


def test_version_is_available():
    result = runner.invoke(cli.app, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == f"ai4science-hpc {cli.__version__}"

    structured = runner.invoke(cli.app, ["--json", "--version"])
    payload = json.loads(structured.output)
    assert structured.exit_code == 0
    assert payload["data"]["version"] == cli.__version__


def test_help_is_plain_text():
    result = runner.invoke(cli.app, ["--help"])

    assert result.exit_code == 0
    assert "Usage:" in result.output
    assert "┌" not in result.output


def test_json_without_command_is_an_error():
    result = runner.invoke(cli.app, ["--json"])

    assert result.exit_code == cli.EXIT_USAGE
    payload = json.loads(result.output)
    assert payload["ok"] is False
    assert payload["errors"][0]["code"] == "CommandRequired"


def test_logs_can_be_saved_locally(monkeypatch, tmp_path):
    monkeypatch.setattr(cli, "_client_or_fail", lambda: FakeClient())
    destination = tmp_path / "stdout.log"

    result = runner.invoke(cli.app, ["--json", "logs", "job", "--out", str(destination)])

    assert result.exit_code == 0
    assert destination.read_text(encoding="utf-8") == "hello\n"
    payload = json.loads(result.output)
    assert payload["data"]["local_path"] == str(destination)


def test_json_upload_suppresses_progress(monkeypatch, tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"x")
    monkeypatch.setattr(cli, "_client_or_fail", lambda: FakeClient())

    def fake_upload(_client, _path, **kwargs):
        kwargs["progress"](1, 2)
        return {"file_ref": "hpc-file-1", "upload_id": "u1"}

    monkeypatch.setattr(cli, "upload_file", fake_upload)

    result = runner.invoke(cli.app, ["--json", "upload", str(path)])

    assert result.exit_code == 0
    assert "upload:" not in result.stderr
    assert json.loads(result.output)["data"]["file_ref"] == "hpc-file-1"


def test_wait_timeout_is_nonzero(monkeypatch):
    monkeypatch.setattr(cli, "_client_or_fail", lambda: FakeClient())

    result = runner.invoke(cli.app, ["--json", "wait", "job", "--seconds", "1"])

    assert result.exit_code == cli.EXIT_PENDING
    payload = json.loads(result.output)
    assert payload["ok"] is False
    assert payload["status"] == "partial"


def test_wait_verbose_emits_state(monkeypatch):
    monkeypatch.setattr(cli, "_client_or_fail", lambda: FakeClient())
    monkeypatch.setattr(cli, "_progress_enabled", lambda _ctx: True)

    result = runner.invoke(cli.app, ["wait", "job", "--seconds", "1", "--verbose"])

    assert result.exit_code == cli.EXIT_PENDING
    assert "[wait]" in result.stderr


def test_download_dir_partial_is_nonzero(monkeypatch):
    monkeypatch.setattr(cli, "_client_or_fail", lambda: FakeClient())
    monkeypatch.setattr(
        cli,
        "download_dir",
        lambda *args, **kwargs: {
            "job_id": "job",
            "remote_dir": "",
            "local_dir": "downloads",
            "file_count": 2,
            "downloaded_count": 1,
            "errors": ["one file failed"],
            "archive": "",
        },
    )

    result = runner.invoke(cli.app, ["--json", "download-dir", "job", ""])

    assert result.exit_code == cli.EXIT_PARTIAL
    payload = json.loads(result.output)
    assert payload["ok"] is False
    assert payload["status"] == "partial"
