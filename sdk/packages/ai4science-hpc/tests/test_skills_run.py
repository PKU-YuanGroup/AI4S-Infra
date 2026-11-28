from __future__ import annotations

import sys

import ai4science_hpc.cli as cli
from typer.testing import CliRunner

runner = CliRunner()


def _write_script(root, body: str):
    skill_dir = root / "demo" / "scripts"
    skill_dir.mkdir(parents=True)
    script = skill_dir / "echo.py"
    script.write_text(body, encoding="utf-8")
    return script


def test_skills_run_passes_arguments_and_exit_code(tmp_path, monkeypatch):
    _write_script(
        tmp_path,
        "import sys\nprint('ARGS=' + ','.join(sys.argv[1:]))\nsys.exit(7)\n",
    )
    monkeypatch.setattr(cli, "_skills_root", lambda: tmp_path)

    result = runner.invoke(
        cli.app,
        ["skills", "run", "demo", "scripts/echo.py", "--", "--foo", "bar"],
    )

    assert result.exit_code == 7
    assert "ARGS=--foo,bar" in result.output


def test_skills_run_rejects_path_escape(tmp_path, monkeypatch):
    (tmp_path / "demo").mkdir()
    monkeypatch.setattr(cli, "_skills_root", lambda: tmp_path)

    result = runner.invoke(
        cli.app,
        ["skills", "run", "demo", "../../outside.py", "--"],
    )

    assert result.exit_code == 1
    assert "skill script escapes" in result.output


def test_skills_root_uses_frozen_bundle(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(tmp_path), raising=False)

    assert cli._skills_root() == tmp_path / "ai4science_hpc" / "skills"
