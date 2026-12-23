<div align="center">

# AI4S-Infra

### Give scientific computing, scientific visualization, and experiment records to your agent

**One-sentence setup · Natural-language workflow · Results back to your machine**

![HPC](https://img.shields.io/badge/ai4science--hpc-Available-2ea44f?style=flat-square)
![Agent](https://img.shields.io/badge/Codex%20%7C%20Claude%20Code-Agent--Ready-7c3aed?style=flat-square)
[![Figure](https://img.shields.io/badge/ai4science--figure-Available-2ea44f?style=flat-square)](https://github.com/PKU-YuanGroup/AI4S-Figure)
![ELN](https://img.shields.io/badge/ai4science--eln-Coming%20Soon-orange?style=flat-square)

**Peking University–YuanKong Intelligence AI Joint Research Laboratory**

[简体中文](README.md) | [English](README.en.md)

</div>

> **Built for research workflows in bioinformatics, protein structure prediction, molecular dynamics, materials and molecular calculations, and related fields.**

| 🧪 Scientific computing | 🎨 Scientific visualization | 📓 Experiment notebook |
| :---: | :---: | :---: |
| **`ai4science-hpc`** | **[`ai4science-figure`](https://github.com/PKU-YuanGroup/AI4S-Figure)** | **`ai4science-eln`** |
| **Available** | **[Available · View repository](https://github.com/PKU-YuanGroup/AI4S-Figure)** | **Coming soon** |
| Remote HPC jobs, software discovery, submission, and result retrieval | Publication-ready figures, molecular and materials visualization | Methods, parameters, execution history, and results |

### Hand it to your agent

> [!TIP]
> Paste this into Codex, Claude Code, or another skill-compatible agent:
>
> “Install the ai4science-hpc skill and local client from https://github.com/PKU-YuanGroup/AI4S-Infra/, follow SKILL.md to set it up, guide me through setting my API key in the local terminal, and then use it to help me run scientific computing tasks.”

<p align="center">
  <img src="assets/apply.png" alt="Agent automatically installs and verifies the AI4S-Infra client" width="100%">
</p>

Or add the skill from the command line:

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

| 🚀 One-sentence setup | 📦 Ready to run | 🧪 Real workflows | 🔁 Recoverable jobs |
| :---: | :---: | :---: | :---: |
| Let your agent install, configure, and verify | The installer prepares Python and scientific dependencies | VASP, ORCA, xtb, and molecular ESP workflows are connected | Idempotent submission, resumable uploads, logs, and downloads |


## What you can ask your agent to do

- **VASP**: prepare inputs from a CIF structure, submit a relaxation or static calculation, and retrieve the results.
- **ORCA**: run molecular optimizations or single-point calculations, then read logs and output files.
- **xtb**: run semi-empirical calculations and collect energies and structures.
- **Molecular ESP**: run the complete ORCA → Multiwfn → VMD → local PNG workflow.
- **More software**: use `discover` to inspect the available centers, queues, and software.

<p align="center">
  <img src="assets/caculate.png" alt="Agent completes an Fe magnetic calculation and summarizes the results" width="100%">
</p>

## Bundled scientific workflows

> These commands require the local client to be installed first; see Quick start below.

| Workflow | What it provides |
| --- | --- |
| `molecular-esp` | ORCA → Multiwfn → VMD molecular electrostatic potential workflow with local image post-processing. |
| `vasp-input-generator` | Generate VASP inputs from structures using pymatgen. |

Install the workflow files:

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

`skills install` also installs 318 software-specific calculation skills covering Abaqus, ANSYS, COMSOL, CP2K, DeePMD-kit, GROMACS, Gaussian 16, LAMMPS, Multiwfn, ORCA, OVITO, OpenMolcas, Packmol, Quantum ESPRESSO, VASP, VESTA, VMD, and xTB, stored under `.ai4science/skills/<skill>/SKILL.md`. Use `ai4science-hpc --json skills list` to list all bundled skills.

Ask the agent to read the corresponding `SKILL.md` under `.ai4science/skills/` before running a workflow. `--force` overwrites existing workflow files.

You can also run the bundled scripts through the client:

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

## Why it is reliable

- **Complete job lifecycle**: upload inputs, submit, wait, inspect status and logs, list files, download results, and cancel.
- **Idempotent submission**: with `--idempotency-key`, timeouts and retries do not create duplicate jobs.
- **Resumable uploads**: continue a large transfer after an interruption instead of starting over.
- **Clear state and error semantics**: distinguish pending jobs, failed jobs, partial downloads, and provider errors.
- **Machine-readable output**: management and job commands support `--json`, with stable exit codes for agents and scripts; `skills run` output and exit codes are determined by the script it runs.
- **Validated with real jobs**: VASP, ORCA, xtb, the molecular ESP workflow, interrupted transfers, and recovery were tested end to end.

## Quick start

### Option 1: Let your agent install it (recommended)

Send the sentence above to Codex, Claude Code, or another skill-compatible agent. The agent will:

1. Add the `ai4science-hpc` skill;
2. Download and install the local client;
3. Guide you through setting the API key;
4. Run `doctor` and `discover` to verify the environment;
5. Prepare and submit jobs for your research task.

The target machine does not need Python, pip, or conda preinstalled; the installer prepares uv and Python, then installs the client from GitHub release wheels.


### Option 2: Add the skill manually

From your research project directory:

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

Choose Codex, Claude Code, or another agent when prompted. The
[Skills CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or later and installs to the current project by default; add `-g` to make it available across projects.

This adds the agent instructions only. It does not install the computing client or configure your account; follow the steps below for the client.

### Windows / Linux / macOS

All three platforms use the same uv + GitHub release wheel installation.

Windows PowerShell:

```powershell
Invoke-WebRequest -Uri "https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.ps1" -OutFile install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Linux / macOS:

```bash
curl -fsSLO https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.sh
bash install.sh
```

The installer prepares uv and Python, then installs `ai4science-hpc[esp,vasp]` from the GitHub release wheels. The CLI package itself does not come from PyPI; its Python dependencies are resolved from PyPI by uv. uv manages the Python environment, so you do not need to install Python, pip, or conda manually.

The `ai4science-hpc` executable is usually placed in `~/.local/bin`; add that directory to `PATH` or open a new terminal if it is not found.

### Configure the API key

Obtain an API key from the AI4Science website and store it interactively:

```powershell
ai4science-hpc key set
```

You can also pipe an existing variable without echoing the key:

```powershell
$key | ai4science-hpc key set
```

The key is stored in the user config directory and reused automatically. `ai4science-hpc key path` prints its location. Keep the key out of prompts, repositories, and logs.

### Verify the environment

```powershell
ai4science-hpc --json key status
ai4science-hpc --version
ai4science-hpc --json doctor
ai4science-hpc --json discover
```

The agent can then follow [`SKILL.md`](SKILL.md) to inspect resources, prepare job scripts, submit jobs, monitor progress, and download results.

## Source and development

The client SDK source lives in [`sdk/`](sdk/). This repository contains the client and shared schemas. The wheels published on GitHub Releases are built from this source.

```bash
cd sdk
uv sync --all-packages
uv run pytest
uv run ai4science-hpc --help
```

Build the wheels:

```bash
cd sdk
uv build --all-packages
```

## Documentation

This README is the researcher quickstart. [`SKILL.md`](SKILL.md) is the canonical agent entry point for installation, discovery, the first successful job, and command exit codes.

| Resource | Contents |
| --- | --- |
| [`references/job-lifecycle.md`](references/job-lifecycle.md) | Job states, idempotency, upload resume, cancellation, and downloads. |
| [`references/software-recipes.md`](references/software-recipes.md) | Environment setup, VASP/POTCAR, ORCA, and scheduler requirements. |
| [`references/troubleshooting.md`](references/troubleshooting.md) | Failure matrix, exit codes, and retry rules. |
| [`examples/`](examples/) | Job-script template and adaptation notes. |
| [`install.ps1`](install.ps1) | uv installer for Windows. |
| [`install.sh`](install.sh) | uv installer for Linux and macOS. |
| [`sdk/`](sdk/) | Client SDK source and local development setup. |

Client wheels and packaged workflows are distributed through GitHub Releases; their source lives in [`sdk/`](sdk/).

## License

[MIT](LICENSE)
