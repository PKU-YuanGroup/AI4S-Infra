# AI4S-Infra

AI4S-Infra is the user-facing entry point for the AI4Science HPC client. It
contains the Windows installer, agent instructions, and links to the standalone
release.

## Download

Download the latest Windows release from:

```text
https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest
```

The release asset is named:

```text
ai4science-hpc-<version>-windows-x64.zip
```

It is self-contained: Python, Pillow, matplotlib, and pymatgen are bundled.
The target machine does not need Python or `uv`.

## Install

1. Download and extract the release zip.
2. Open PowerShell in the extracted directory.
3. Run:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The installer copies the application to
`%LOCALAPPDATA%\Programs\ai4science-hpc` and adds that directory to the user
`PATH`. Use `-NoPath` to skip the PATH change, or `-InstallDir <path>` to choose
another location.

4. Open a new terminal.
5. Store the API key from the AI4Science website:

```powershell
ai4science-hpc key set
```

Paste the key when prompted, or pipe it without echoing:

```powershell
$key | ai4science-hpc key set
```

The key is stored under the user config directory and reused automatically.
`ai4science-hpc key path` prints the exact location.

6. Check the installation:

```powershell
ai4science-hpc doctor
```

## Skills

Install the bundled skills into the current project:

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

Bundled skills:

- `molecular-esp` — ORCA + Multiwfn + VMD ESP workflow, with local
  post-processing.
- `vasp-input-generator` — pymatgen VASP input generation.

Run skill scripts through the binary so they use the embedded Python:

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

## Job lifecycle

See [`SKILL.md`](SKILL.md) for the complete submit / wait / logs / files /
download workflow, environment setup, software-specific pitfalls, and download
directory semantics.

## Files

- `SKILL.md` — agent installation and usage entry point
- `install.ps1` — per-user installer

The Windows binary is distributed through GitHub Releases, not committed to
this repository.
