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

## Verify the installation

Run these in order:

```powershell
ai4science-hpc key status
ai4science-hpc doctor
ai4science-hpc --json discover
```

`doctor` checks the local configuration, key, API health, and catalog.
If `api:discover` is temporarily unavailable, run `discover` again; the CLI
retries transient read-only discovery failures.

## Discover resources and software

```powershell
ai4science-hpc --json discover
ai4science-hpc --json resources 20057
ai4science-hpc --json software vasp --cluster 20057
ai4science-hpc --json software orca --cluster 20057
```

Read `launch_path` and the complete `environment_setup` array from the
`software` response. Use the returned values verbatim; paths differ by center.

## Install the skill files

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

Bundled skills:

- `molecular-esp` — ORCA + Multiwfn + VMD ESP workflow, with local
  post-processing.
- `vasp-input-generator` — pymatgen VASP input generation.

After installing, read the relevant `SKILL.md` before using a specialized
workflow. For the ORCA/VMD recipe, also read:

```text
.ai4science/skills/molecular-esp/references/pitfalls.md
```

## Submit a job

Use a `run.sh` for nontrivial commands. This avoids multiline shell quoting and
makes the job reproducible. `--input` uploads the file and places it under the
job's `inputs/` directory.

```powershell
ai4science-hpc submit `
  --command "bash inputs/run.sh" `
  --input .\run.sh `
  --nodes 1 --cpus 8 --wall-time 01:00:00 `
  --cluster 20057
```

Important options:

- `--command` — command executed from the job work directory
- `--input` — local file copied to `inputs/`; repeatable
- `--file-ref` — reuse an already uploaded file
- `--nodes`, `--cpus`, `--wall-time`, `--queue`
- `--idempotency-key` — stable key for retry-safe submission
- `--glibc` / `--exclusive` — advanced SCNet scheduler settings; do not pass
  them unless the catalog or resource response requires them

The server automatically applies catalog software requirements when it can
identify the software in the command. `--glibc` must be paired with
`--exclusive`; passing it for an ordinary shared job can put the job behind a
full-node allocation.

### Software environment setup

The `environment_setup` field is a list. Execute every entry, in order,
including all `export` lines. Executing only `module use` / `module load` is
not enough.

For VASP, the production catalog exposes the licensed POTCAR library through
`PBE_PP`:

```bash
cat "$PBE_PP/Si/POTCAR" > POTCAR
```

Do not assume `PBE_PP` is set by `module load` alone; it is defined by an
`export` entry in `environment_setup`.

### Software-specific pitfalls

- ORCA 4.1.0 builds on SCNet must run serially (`%pal nprocs 1`); parallel
  startup can hang. This is documented in `molecular-esp` and its pitfalls.
- VASP commands must execute the full environment setup before launching.
- Use `run.sh` plus `bash inputs/run.sh` rather than embedding a long
  multiline command in `--command`.

## Monitor and collect results

```powershell
ai4science-hpc wait <job_id> --seconds 900
ai4science-hpc status <job_id> --detail
ai4science-hpc logs <job_id> --stream stdout
ai4science-hpc logs <job_id> --stream stderr
ai4science-hpc files <job_id>
```

`wait` exits with code `6` when the timeout expires and the job is still
running. That is not a job failure; poll again with `status` or `wait`.

Download one file:

```powershell
ai4science-hpc download <job_id> result.json --out .\outputs\result.json
```

Download a directory:

```powershell
ai4science-hpc download-dir <job_id> results --out .\outputs\job-results --format tar.gz
```

`--out` is a **directory**, not an archive filename. The archive is written as
`<out>.<format>`; use `--format none` to keep only the flat files. The command
exits with code `7` if some files fail; inspect its `errors` and `warnings`.

Cancel:

```powershell
ai4science-hpc cancel <job_id>
```

## Notes

- This release is Windows x64 only.
- The binary does not contain SCNet credentials; the server holds them.
- The only mandatory user step is providing the website API key once; the
  agent stores it with `ai4science-hpc key set`.
- All job submission and file transfer are performed through `ai4science-hpc`;
  do not call SCNet directly.
