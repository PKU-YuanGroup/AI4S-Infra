# AI4S-Infra

**Scientific computing, professional scientific visualization, and experiment notebooks — delivered as agent skills.**

[English](README.md) | [简体中文](README.zh-CN.md)

**Launched by the Peking University–YuanKong Intelligence AI Joint Research Laboratory.**

AI4S-Infra brings scientific workflows to researchers through the agents they
already use, including **Codex, Claude Code, and other skill-compatible agent
products**. Our goal is simple: **add a skill in one step, then describe your
research task in natural language**. The agent uses the skill's instructions,
tools, and workflows to help carry out the work.

We are building skills around three core capabilities:

| Skill | Capability | Status | Scope |
| --- | --- | --- | --- |
| `ai4science-hpc` | Scientific computing sandboxes | **Available** | Computational workflows across disciplines, including bioinformatics, materials and molecular calculations, protein structure prediction, and molecular dynamics simulation. Current coverage is described below. |
| `ai4science-figure` | Professional scientific visualization | **Coming soon** | Analysis plots, molecular and materials visualizations, and publication-ready figures. |
| `ai4science-eln` | Scientific experiment notebooks | **Coming soon** | Recording methods, inputs, parameters, execution history, results, and artifacts so research can be reviewed and reproduced. |

These describe the project's scope. Currently, **only `ai4science-hpc` is available**, focusing on **Windows-based access to remote HPC computing**. `ai4science-figure` and `ai4science-eln` are not yet available to install; broader computing domain coverage is also a direction for expansion.

## Quick start

### Option 1: Ask your agent to install it (recommended)

Paste this sentence into Codex, Claude Code, or another skill-compatible agent:

> Install the ai4science-hpc skill and YuanKong HPC local service from https://github.com/PKU-YuanGroup/AI4S-Infra/, follow SKILL.md to set it up, guide me through setting my API key in the local terminal, and then use it to help me run high-performance computing tasks.

This follows the agent-led setup approach on the
[Open Compute page](https://www.e2sci.com/app/open-compute). The agent follows
the repository instructions to install and verify the client; you complete
the interactive API key setup in your local terminal. The current computing
client requires Windows x64.

### Option 2: Add the skill from the command line

From your research project directory, run:

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

Choose your agent, such as Codex or Claude Code, when prompted. The
[Skills CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or
later and installs to the current project by default; add `-g` to make the
skill available across projects.

This adds the agent instructions in [`SKILL.md`](SKILL.md) and their supporting
references. The current computing workflow also requires the Windows x64 CLI
and an AI4Science API key; follow the setup below, or ask your agent to guide
you through it. Adding the skill does not install the computing runtime or
configure your account.

Once setup is complete, try asking your agent:

> Use the AI4Science HPC skill to check available compute centers and software,
> prepare VASP relaxation inputs from my CIF file, and show me the job plan
> before submitting it. Download the results when it finishes.

## Workflows bundled with ai4science-hpc

| Skill / workflow | What it provides |
| --- | --- |
| `molecular-esp` | An ORCA → Multiwfn → VMD molecular electrostatic potential workflow, with local image post-processing. Bundled with the CLI. |
| `vasp-input-generator` | Generate VASP inputs from structures using pymatgen. Bundled with the CLI. |

The `ai4science-hpc` skill discovers compute centers and software, and submits,
monitors, cancels, and retrieves SCNet HPC jobs through the AI4Science HPC API.
The current client runs on **Windows x64**. Available applications and resources depend on the live software
catalog returned by `discover`; the research areas above do not imply that
every application is available in the current release.

## Set up the computing client

### 1. Download and install

Download `ai4science-hpc-<version>-windows-x64.zip` from the
[latest release](https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest)
and extract the complete archive. Open PowerShell in the extracted directory:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The release bundles Python, Pillow, matplotlib, and pymatgen; no separate
Python or `uv` installation is needed. The installer copies the application to
`%LOCALAPPDATA%\Programs\ai4science-hpc` and adds it to the user `PATH`.
Use `-NoPath` to skip the PATH change or `-InstallDir <path>` to choose another
location. Open a new terminal after installation.

The installer needs the complete release archive, including the executable;
cloning this repository alone does not provide the runtime.

### 2. Configure your API key

Obtain your API key from the AI4Science website, then store it interactively:

```powershell
ai4science-hpc key set
```

You can also pipe an existing variable without echoing the key:

```powershell
$key | ai4science-hpc key set
```

The key is stored in the user config directory and reused automatically.
`ai4science-hpc key path` prints its location. Keep the key out of prompts,
repositories, and logs.

### 3. Verify and discover

```powershell
ai4science-hpc --json key status
ai4science-hpc --version
ai4science-hpc --json doctor
ai4science-hpc --json discover
```

Your agent can then follow [`SKILL.md`](SKILL.md) to inspect resources,
prepare a job script, submit a job, monitor it, and download results.

## Use the bundled scientific workflows

Extract the bundled workflow skills into your current project:

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

This extracts workflow files for your agent to read; it is separate from
adding the main skill to your agent. Have the agent read the relevant
`SKILL.md` under `.ai4science/skills/` before running a workflow. `--force`
overwrites existing installed workflow files.

Run workflow scripts through the CLI to use its embedded Python and dependencies:

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

## Documentation

This README is the researcher quickstart. [`SKILL.md`](SKILL.md) is the
canonical agent entry point for installation, discovery, the first successful
job, and command exit codes.

| Resource | Contents |
| --- | --- |
| [`references/job-lifecycle.md`](references/job-lifecycle.md) | Job states, idempotency, upload resume, cancellation, and downloads. |
| [`references/software-recipes.md`](references/software-recipes.md) | Environment setup, VASP/POTCAR, ORCA, and scheduler requirements. |
| [`references/troubleshooting.md`](references/troubleshooting.md) | Failure matrix, exit codes, and retry rules. |
| [`examples/`](examples/) | Job-script template and instructions for adapting it. |
| [`install.ps1`](install.ps1) | Per-user Windows client installer. |

The Windows binary and bundled workflows are distributed through GitHub
Releases, not committed to this repository.

## Contribute

Contributions that help researchers use agents for scientific work are welcome:
new domain skills, reproducible computing recipes, scientific visualization
workflows, experiment notebook integrations, and documentation improvements.
Open an issue to describe a research use case or propose a workflow, or submit
a pull request with the relevant instructions and examples.
