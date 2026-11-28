# ai4science-hpc SDK

Source for the `ai4science-hpc` command-line client and its shared schemas.

## Packages

| Path | Package | Purpose |
| --- | --- | --- |
| `packages/ai4science-hpc` | `ai4science-hpc` | CLI client and bundled scientific workflows |
| `packages/ai4science-hpc-common` | `ai4science-hpc-common` | Request and response models shared by the client |

## Development

Requires Python 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --all-packages
uv run pytest
uv run ruff check .
uv run mypy
uv run ai4science-hpc --help
```

## Build

```bash
uv build --all-packages
```

The release wheels for the Windows, Linux, and macOS installers are built from this source.
