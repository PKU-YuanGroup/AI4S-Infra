<div align="center">

# AI4S-Infra

### Give scientific computing, scientific visualization, and experiment records to your agent

**One-sentence setup · Natural-language workflow · Results back to your machine**

![HPC](https://img.shields.io/badge/ai4science--hpc-Available-2ea44f?style=flat-square)
![Agent](https://img.shields.io/badge/Codex%20%7C%20Claude%20Code-Agent--Ready-7c3aed?style=flat-square)
![Figure](https://img.shields.io/badge/ai4science--figure-Coming%20Soon-orange?style=flat-square)
![ELN](https://img.shields.io/badge/ai4science--eln-Coming%20Soon-orange?style=flat-square)

**Peking University–YuanKong Intelligence AI Joint Research Laboratory**

[简体中文](README.md) | [English](README.en.md)

</div>

> **Built for research workflows in bioinformatics, protein structure prediction, molecular dynamics, materials and molecular calculations, and related fields.**

| 🧪 Scientific computing | 🎨 Scientific visualization | 📓 Experiment notebook |
| :---: | :---: | :---: |
| **`ai4science-hpc`** | **`ai4science-figure`** | **`ai4science-eln`** |
| **Available** | **Coming soon** | **Coming soon** |
| Remote HPC jobs, software discovery, submission, and result retrieval | Publication-ready figures, molecular and materials visualization | Methods, parameters, execution history, and results |

### Hand it to your agent

> [!TIP]
> Paste this into Codex, Claude Code, or another skill-compatible agent:
>
> “Install the ai4science-hpc skill and local client from https://github.com/PKU-YuanGroup/AI4S-Infra/, follow SKILL.md to set it up, guide me through setting my API key in the local terminal, and then use it to help me run scientific computing tasks.”

Or add the skill from the command line:

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

| 🚀 One-sentence setup | 📦 Ready to run | 🧪 Real workflows | 🔁 Recoverable jobs |
| :---: | :---: | :---: | :---: |
| Let your agent install, configure, and verify | The Windows client bundles Python, Pillow, matplotlib, and pymatgen | VASP, ORCA, xtb, and molecular ESP workflows are connected | Idempotent submission, resumable uploads, logs, and downloads |

> **Natural-language task → agent selects a skill → remote HPC execution → logs and results → local figures**

### Start in 30 seconds

| Step | What to do |
| :---: | --- |
| **1** | Send the sentence above to your agent |
| **2** | Set the API key in your local terminal when prompted |
| **3** | Describe your research task in natural language |

The agent follows the skill to inspect resources, prepare scripts, submit jobs, monitor progress, and download results.

---

## What you can ask your agent to do

- **VASP**: prepare inputs from a CIF structure, submit a relaxation or static calculation, and retrieve the results.
- **ORCA**: run molecular optimizations or single-point calculations, then read logs and output files.
- **xtb**: run semi-empirical calculations and collect energies and structures.
- **Molecular ESP**: run the complete ORCA → Multiwfn → VMD → local PNG workflow.
- **More software**: use `discover` to inspect the available centers, queues, and software.

## Bundled scientific workflows

| Workflow | What it provides |
| --- | --- |
| `molecular-esp` | ORCA → Multiwfn → VMD molecular electrostatic potential workflow with local image post-processing. |
| `vasp-input-generator` | Generate VASP inputs from structures using pymatgen. |

Install the workflow files:

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

Ask the agent to read the corresponding `SKILL.md` under `.ai4science/skills/` before running a workflow. `--force` overwrites existing workflow files.

## Why it is reliable

- **Complete job lifecycle**: upload inputs, submit, wait, inspect status and logs, list files, download results, and cancel.
- **Idempotent submission**: timeouts and retries do not create duplicate jobs.
- **Resumable uploads**: continue a large transfer after an interruption instead of starting over.
- **Clear state and error semantics**: distinguish pending jobs, failed jobs, partial downloads, and provider errors.
- **Machine-readable output**: every command supports `--json`, with stable exit codes for agents and scripts.
- **Validated with real jobs**: VASP, ORCA, xtb, the molecular ESP workflow, interrupted transfers, and recovery were tested end to end.

## Quick start

### Option 1: Let your agent install it (recommended)

Send the sentence above to Codex, Claude Code, or another skill-compatible agent. The agent will:

1. Add the `ai4science-hpc` skill;
2. Download and install the local client;
3. Guide you through setting the API key;
4. Run `doctor` and `discover` to verify the environment;
5. Prepare and submit jobs for your research task.

The Windows client is downloaded from GitHub Releases. The target machine does not need a separate Python or `uv` installation.

### Option 2: Add the skill manually

From your research project directory:

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

Choose Codex, Claude Code, or another agent when prompted. The
[Skills CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or later and installs to the current project by default; add `-g` to make it available across projects.

This adds the agent instructions only. It does not install the computing client or configure your account; follow the steps below for the client.

### Install the Windows client

Download `ai4science-hpc-<version>-windows-x64.zip` from the
[latest release](https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest), extract the complete archive, and open PowerShell in the extracted directory:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The release bundles Python, Pillow, matplotlib, and pymatgen. The installer copies the application to `%LOCALAPPDATA%\Programs\ai4science-hpc` and adds it to the user `PATH`. Use `-NoPath` to skip the PATH change or `-InstallDir <path>` to choose another location.

Open a new terminal after installation.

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

## Documentation

This README is the researcher quickstart. [`SKILL.md`](SKILL.md) is the canonical agent entry point for installation, discovery, the first successful job, and command exit codes.

| Resource | Contents |
| --- | --- |
| [`references/job-lifecycle.md`](references/job-lifecycle.md) | Job states, idempotency, upload resume, cancellation, and downloads. |
| [`references/software-recipes.md`](references/software-recipes.md) | Environment setup, VASP/POTCAR, ORCA, and scheduler requirements. |
| [`references/troubleshooting.md`](references/troubleshooting.md) | Failure matrix, exit codes, and retry rules. |
| [`examples/`](examples/) | Job-script template and adaptation notes. |
| [`install.ps1`](install.ps1) | Per-user Windows client installer. |

The Windows binary and bundled workflows are distributed through GitHub Releases, not committed to this repository.

## Current limitations

- The computing client currently supports **Windows x64**; macOS and Linux clients are not available yet.
- An AI4Science API key is required.
- Available centers and software depend on the live catalog returned by `discover`; different centers and queues may expose different resources.
- `ai4science-figure` and `ai4science-eln` are still in development and are not installable yet.

## Contribute

Contributions that help researchers use agents for scientific work are welcome: domain-specific skills, reproducible computing recipes, scientific visualization workflows, experiment notebook integrations, and documentation improvements. Open an issue to describe a research use case or propose a workflow, or submit a pull request with instructions and examples.
