---
name: ai4science-hpc
description: Install and use the AI4Science HPC CLI on Windows, Linux, or macOS to submit, monitor, cancel, and retrieve SCNet HPC jobs.
---

# AI4Science HPC

The CLI is installed with uv on Windows, Linux, and macOS. It submits jobs to
SCNet through the AI4Science HPC API. The server holds the SCNet credentials;
do not call SCNet directly.

Use this skill when the user asks to run VASP, ORCA, xtb, or another catalog
application on SCNet, inspect an existing job, or retrieve its results. Do not
use it for local-only calculations or software absent from `discover`.

## Install and verify (once)

### Windows x64

Download `install.ps1` from the latest release and run it:

```powershell
Invoke-WebRequest `
  -Uri "https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.ps1" `
  -OutFile install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The installer prepares uv and Python, then installs the CLI with the `esp` and
`vasp` extras. Open a new terminal after installation.

### Linux / macOS

Download and run the installer:

```bash
curl -fsSLO https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.sh
bash install.sh
```

The installer prepares uv and Python, then installs the CLI with the `esp` and
`vasp` extras. If `~/.local/bin` is not on `PATH`, add it or open a new
terminal.

Ask the user to store the website API key interactively, or pipe it without
echoing it:

```powershell
ai4science-hpc key set
# or, without echoing:
$key | ai4science-hpc key set
```

The examples below use PowerShell line continuations. On Linux/macOS, use the
same commands with `\` line breaks.

Verify, in order:

```powershell
ai4science-hpc --json key status
ai4science-hpc --version
ai4science-hpc --json doctor
ai4science-hpc --json discover
```

`doctor` checks configuration, workspace, API health, and discovery. If
`api:discover` is transiently unavailable, rerun `doctor` or `discover`; do not
reinstall. Never print, commit, or log the API key.

## Mental model

- `discover` returns center IDs and software keys.
- `resources <cluster_id>` returns queues and `free_nodes`.
- `software <name> --cluster <cluster_id>` returns `launch_path`, the complete
  `environment_setup` array, `glibc_version`, and `requires_exclusive`.
- `submit` returns a `job_id`; `--input` files land under `inputs/` in the
  remote `work_dir`, where `--command` runs.
- `wait` exit `0` means “terminal”, not “success”. Inspect `data.state`:
  `completed`, `failed`, and `cancelled` are terminal.
- `submission_unconfirmed` means the submission result is unknown: poll, never
  submit a replacement. `cancel_requested` is not final: poll until
  `cancelled`.

## First successful job

1. Discover a center and inspect the software:

```powershell
ai4science-hpc --json discover
ai4science-hpc --json resources <cluster_id>
ai4science-hpc --json software vasp --cluster <cluster_id>
```

Use `data.items[0].environment_setup` verbatim, in order, including every
`export` line. Paths differ by center.

2. Put the job logic in `run.sh` and execute it with
   `--command "bash inputs/run.sh"`. The script must source the complete
   environment and call the absolute `launch_path`; see
   `references/software-recipes.md`.

3. Submit with one idempotency key per logical job. Pass `--software` so the
   server applies the catalog's scheduler requirements instead of guessing from
   a command string:

```powershell
$key = [guid]::NewGuid().ToString()
ai4science-hpc --json submit `
  --command "bash inputs/run.sh" `
  --input .\run.sh `
  --software vasp `
  --nodes 1 --cpus 4 --wall-time 01:00:00 `
  --cluster <cluster_id> --idempotency-key $key
```

`--input` is repeatable. For large files, pre-upload and use `--file-ref`; see
`references/job-lifecycle.md`. Do not pass `--glibc` or `--exclusive` unless
the `software` response or the user explicitly requires them; `--software`
handles catalog requirements.

The equivalent Linux/macOS invocation is:

```bash
job_key="$(uuidgen)"
ai4science-hpc --json submit \
  --command "bash inputs/run.sh" \
  --input ./run.sh \
  --software vasp \
  --nodes 1 --cpus 4 --wall-time 01:00:00 \
  --cluster <cluster_id> --idempotency-key "$job_key"
```

4. Wait, then check the state and logs:

```powershell
ai4science-hpc --json wait <job_id> --seconds 900
ai4science-hpc --json status <job_id> --detail
ai4science-hpc --json logs <job_id> --stream stdout
ai4science-hpc --json logs <job_id> --stream stderr
```

`wait` exit `6` means still running: poll again, never resubmit. A failed job is
terminal but returns exit `0`; read stderr and `last_error` before changing
anything.

5. Retrieve results:

```powershell
ai4science-hpc --json files <job_id>
ai4science-hpc --json download <job_id> result.json --out .\outputs\result.json
ai4science-hpc --json download-dir <job_id> results --out .\outputs\job-results --format zip
```

`download-dir --out` is a **directory**; the archive is `<out>.<format>`. Exit
`7` means partial results: read `errors` and retry the missing files.

## Failure and safety

- Exit `3`: missing/invalid key; ask the user, do not loop.
- Exit `5`: provider/network; retry with the same idempotency key.
- Exit `6`: `wait` timeout; poll, do not submit a new job.
- Exit `7`: partial download; retry, do not treat it as complete.
- Full exit-code matrix: `references/troubleshooting.md`.

Never put the key in a repository, prompt, log, or output. Keep generated
artifacts under `outputs/`. Ask the user before a full-node or long-wall-time
job; `--exclusive` can sit behind a busy queue.

## References

- `references/job-lifecycle.md` — states, idempotency, upload resume, cancel,
  and download semantics.
- `references/software-recipes.md` — environment setup, VASP/POTCAR, ORCA, and
  scheduler rules.
- `references/troubleshooting.md` — exit codes, failure matrix, retry rules.

Install bundled workflows before reading them:

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

- `.ai4science/skills/molecular-esp/SKILL.md` — ORCA + Multiwfn + VMD ESP.
- `.ai4science/skills/vasp-input-generator/SKILL.md` — pymatgen VASP inputs.
