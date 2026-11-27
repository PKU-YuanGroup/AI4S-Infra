# Job lifecycle

This is the detailed contract behind `SKILL.md`. Use it when the happy path is
not enough: retries, interrupted transfers, cancellation, or a job that does not
reach `completed`.

## Objects

| Object | Meaning |
|---|---|
| `cluster_id` | A computing center returned by `discover`; use it in `resources`, `software`, and `submit`. |
| `job_id` | Public handle such as `hpc-job-0123456789ab`; use it for every job command. |
| `work_dir` | Remote directory where the command runs and where `inputs/` and outputs are placed. |
| `file_ref` | Reference to an uploaded file; reuse it in `submit --file-ref` instead of uploading again. |
| `data.state` | Canonical job state; branch on this, not on the exit code alone. |

## States

| State | Terminal | Meaning and next action |
|---|---|---|
| `submitted` | No | The job record exists; SCNet may not have accepted it yet. Poll. |
| `submission_unconfirmed` | No | The submission outcome is unknown. Poll; do **not** submit a new job. |
| `queued` | No | Waiting for scheduler resources. Check `status --detail` for `queue_wait`. |
| `running` | No | The command is executing. Poll or `wait`. |
| `cancel_requested` | No | Cancellation was accepted; poll until `cancelled`. |
| `completed` | Yes | The scheduler reports success. Inspect logs/files, but validate the science too. |
| `failed` | Yes | The job failed. Read stdout, stderr, and `last_error`; do not keep waiting. |
| `cancelled` | Yes | The job is cancelled. Do not download or resubmit unless the user asks. |

`is_terminal` in the response is authoritative for terminal detection.

## Submit

```powershell
$key = [guid]::NewGuid().ToString()
ai4science-hpc --json submit `
  --command "bash inputs/run.sh" `
  --input .\run.sh `
  --software vasp `
  --nodes 1 --cpus 4 --wall-time 01:00:00 `
  --cluster <cluster_id> `
  --idempotency-key $key
```

Fields that matter:

- `--command` is executed from `work_dir`; use `bash inputs/run.sh` for
  nontrivial jobs.
- `--input` copies a local file to `inputs/<file name>`; repeat it for each
  input.
- `--file-ref` reuses an existing upload. Use it for large files or when a
  previous `upload` already completed.
- `--software` names the catalog key used by the job. The server applies that
  item's `requires_exclusive` and `glibc_version`; use it whenever the command
  is a wrapper such as `bash inputs/run.sh`.
- `--nodes`, `--cpus`, `--gpus`, `--dcus`, `--wall-time`, and `--queue` describe
  the allocation. Start small unless the user asked for specific resources.
- `--glibc` and `--exclusive` are low-level scheduler settings. Prefer
  `--software`; do not pass them manually unless the user explicitly requires
  an override.

### Idempotency

- Generate one key per logical job. A UUID is fine.
- The CLI returns the key in `data.idempotency_key`; keep it with your notes.
- On a timeout, connection drop, or 5xx, retry with the **same** key. The server
  returns the original job instead of creating a duplicate.
- Reusing a key with a different command, input, or resource request returns a
  conflict. Use a new key for a genuinely new job.
- Do not create a second job just because `wait` returned exit `6`.

### Inputs

For small files, `submit --input` is enough. For large files or unreliable
networks, pre-upload:

```powershell
ai4science-hpc --json upload .\data.bin --name data.bin
ai4science-hpc --json submit --command "bash inputs/run.sh" --file-ref <file_ref> ...
```

If an upload is interrupted, the error data includes `resume_upload_id`. Resume
with the same local file and name:

```powershell
ai4science-hpc --json upload .\data.bin --name data.bin --resume <upload_id>
```

The server checks the file name and size before accepting a resume. A resumed
upload cannot change the local file. If the process was killed before it could
return an id, rerunning the same `upload` automatically reuses the matching
unfinished upload; the result includes `resumed: true`.

## Wait and status

```powershell
ai4science-hpc --json wait <job_id> --seconds 900 --verbose
ai4science-hpc --json status <job_id> --detail
```

- `wait --seconds` is bounded to 1–3600 seconds; default is 60.
- `wait --verbose` prints the current state to stderr in an interactive
  terminal; `--json` remains silent on stdout.
- `wait` exit `6` means “still not terminal”; it is not a job failure. Poll
  again or use `status`.
- `wait` exit `0` means “terminal”; inspect `data.state` and `data.is_terminal`.
- `status --detail` adds `remote_detail` and, while queued, `queue_wait` with
  scheduler reason/priority/position when the provider exposes them.
- `last_error` is the last provider or recovery error; it may be present while
  the job is still pollable.

## Logs and files

```powershell
ai4science-hpc --json logs <job_id> --stream stdout
ai4science-hpc --json logs <job_id> --stream stderr
ai4science-hpc --json logs <job_id> --path <remote_log_path>
ai4science-hpc --json files <job_id>
ai4science-hpc --json files <job_id> --path <remote_dir> --start 0 --limit 100
```

- Read `stdout` and `stderr` before changing a failed command.
- `logs --path` reads a specific remote log file.
- `logs --out <file>` saves the returned log content locally; use it when a
  software writes its main output only to scheduler stdout.
- `files --limit` is capped at 500; `start` paginates.
- `download-dir` walks subdirectories and paginates internally.

## Cancel

```powershell
ai4science-hpc --json cancel <job_id>
```

- The response is normally `state: cancel_requested`, `is_terminal: false`.
- Poll `status`/`wait` until `cancelled`.
- If the job is already terminal, the response reports the terminal state.
- If no external job ID exists yet, cancellation is rejected; wait for
  submission to resolve first.
- Cancellation is not a substitute for fixing a command. Do not resubmit
  automatically after cancelling.

## Download

Single file:

```powershell
ai4science-hpc --json download <job_id> result.json --out .\outputs\result.json
```

- Remote paths are relative to the job work directory.
- If `--out` names a directory, the remote file name is appended.

Directory:

```powershell
ai4science-hpc --json download-dir <job_id> results --out .\outputs\job-results --format zip
```

- `--out` is a **directory**. The archive is `<out>.<format>`.
- `--format` is `tar.gz`, `zip`, or `none`. Use `zip` on Windows.
- Exit `7` (or `ok: false`, `status: partial`) means some files failed. Read
  `errors`, fix the remote path or connectivity, and rerun; completed files may
  be downloaded again.
- The command also writes flat files into the directory; the archive is an
  additional artifact.
- Do not treat a partial download as a complete result.

## Recovery sequence

1. Read `status --detail` and `last_error`.
2. If the state is `submission_unconfirmed`, keep polling; do not resubmit.
3. If the state is `failed`, read `stdout`, `stderr`, and the software output.
4. If the failure is a network/provider error before submission is confirmed,
   retry with the same idempotency key.
5. If inputs are incomplete or corrupt, fix them and submit a new job with a
   new key.
6. If a download is partial, retry the missing files; do not assume success.
