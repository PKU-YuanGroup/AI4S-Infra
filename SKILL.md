---
name: ai4science-hpc
description: Install and use the self-contained AI4Science HPC CLI on Windows to submit and manage SCNet jobs.
---

# AI4Science HPC

This skill installs and uses the self-contained Windows binary. The binary
includes Python, Pillow, matplotlib, and pymatgen, so the target machine does
not need Python or `uv`.

## Install

Download the latest Windows release asset:

```text
https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest
```

Extract the zip, then run from the extracted directory:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The installer copies the application to
`%LOCALAPPDATA%\Programs\ai4science-hpc`, adds it to the user `PATH`, and
verifies the bundled skills. Open a new terminal afterward.

To install without changing `PATH`:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -NoPath
```

## API key

The user obtains an API key from the AI4Science website. Ask the user for the
key, then store it once:

```powershell
ai4science-hpc key set
```

Paste the key when prompted, or pipe it without echoing:

```powershell
$key | ai4science-hpc key set
```

The CLI stores the key under the user config directory and reads it
automatically on every command. Print the exact path with:

```powershell
ai4science-hpc key path
```

`AI4SCIENCE_HPC_KEY` overrides the stored key for automation. Do not write the
key into a project repository, SKILL.md, logs, or command output.

The default endpoint is `https://hpc.e2sci.com`; for local PoC testing,
override it with `AI4SCIENCE_HPC_ENDPOINT`.

## Install the skills

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

Bundled skills:

- `molecular-esp` — ORCA + Multiwfn + VMD ESP workflow, with local
  post-processing.
- `vasp-input-generator` — pymatgen VASP input generation.

## Use

```powershell
ai4science-hpc doctor
ai4science-hpc --json discover
ai4science-hpc --json software orca --cluster 20057
```

Skill scripts must run through the binary so they use the embedded Python:

```powershell
ai4science-hpc skills run molecular-esp assets/validate_esp.py -- --cubes density.cub totesp.cub
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

The `--` separator is required before arguments intended for the skill script.

## Notes

- This release is Windows x64 only.
- The binary does not contain SCNet credentials; the server holds them.
- The only mandatory user step is providing the website API key once; the
  agent stores it with `ai4science-hpc key set`.
- All job submission and file transfer are performed through `ai4science-hpc`;
  do not call SCNet directly.
