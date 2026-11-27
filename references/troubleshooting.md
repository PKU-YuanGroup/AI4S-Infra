# Troubleshooting

Use `--json` for machine-readable decisions. The envelope is always:

```json
{"ok": true, "status": "success", "summary": "...", "data": {}, "warnings": [], "errors": []}
```

`ok` describes whether the command completed; it does not describe whether the
scientific job succeeded. `--json` suppresses transfer progress and doctor
progress; add `--no-progress` to suppress progress in a non-JSON script. Use
`--version` to identify the client.

Without `--json`, output is a summary followed by `key: value` fields; complex
values are pretty-printed JSON. `--json` is the stable machine-readable
contract. Help and error text use plain Click formatting, not Rich tables.

## Exit codes

| Code | Meaning | Action |
|---|---|---|
| `0` | Command completed | For `wait`/`status`, inspect `data.state`; only `completed` is success |
| `1` | Other failure | Read `errors` and `data`; fix the cause before retrying |
| `2` | Invalid arguments | Correct the command; check `--help` |
| `3` | Authentication/key failure | Ask the user to run `key set`; do not loop |
| `4` | Job or file not found | Verify the job ID/path and that the key owns the job |
| `5` | Provider/network error | Retry with backoff and the same idempotency key |
| `6` | `wait` timeout | Poll again; do not resubmit |
| `7` | Partial `download-dir` | Inspect `errors`, retry the missing files |

## Failure matrix

| Symptom | Cause | Action |
|---|---|---|
| `no API key configured` | Key missing | Ask the user to run `ai4science-hpc key set` |
| `401`/`403` | Invalid or revoked key | Ask the user for a valid website key |
| `doctor` reports `api:discover` timeout | Transient provider read | Rerun `doctor` and `discover`; do not reinstall |
| `doctor` reports `python:*` missing | Optional local dependency absent | Informational only; use the full binary if scripts fail |
| `glibcVersion must be specified together with --exclusive` | `--glibc` was passed for a shared job | Omit `--glibc`; let the server apply catalog requirements |
| Job waits a long time in `queued` | No free nodes, or exclusive allocation | Check `resources`, `queue_wait`, and `free_nodes`; choose another queue or wait |
| `submission_unconfirmed` | Submission result unknown | Poll `status`/`wait`; do not create a new job |
| `wait` exit `6` | Job still running | Poll again; it is not a failure |
| `wait` exit `0` but state is `failed` | Command failed inside the job | Read `stdout`, `stderr`, and `last_error` |
| `cancel` returns `cancel_requested` | Cancellation is asynchronous | Poll until `cancelled` |
| `PBE_PP` is empty or `POTCAR` missing | `environment_setup` exports were skipped | Execute every setup line, in order, in the same shell |
| `LIBRARY_PATH: unbound variable` | `run.sh` used `set -u` while sourcing `env.sh` | Use `set -eo pipefail` |
| `$'\r': command not found` | `run.sh` has Windows CRLF endings | Normalize to LF before uploading |
| `status.exclusive` is false but catalog says `requires_exclusive` | Software is hidden inside `run.sh`, so command matching misses it | Submit with `--software <catalog-key>` |
| ORCA `.out` download returns file-not-found | ORCA output went to scheduler stdout | Use `logs --stream stdout` or `logs --out` |
| ORCA hangs during startup | Parallel ORCA 4.1 build | Use `%pal nprocs 1`, `--cpus 1`, and the absolute launch path |
| `download-dir` produced an unusable archive | `--out` was treated as a filename | Pass a directory; archive is `<out>.<format>` |
| `download-dir` exit `7` | Some files failed | Read `errors`, fix the path/network, rerun |
| Upload interrupted | Transport failure | Use the returned `resume_upload_id` with `upload --resume`, or rerun the same upload; an unfinished matching upload is reused |
| `submit` timed out after upload | Network/server failure | Retry with the **same** `--idempotency-key` |
| `429` | Rate limited | Wait for `Retry-After`; the CLI retries transient reads |
| `422` | Invalid request field | Fix the argument; inspect the error message |
| `404` | Wrong job/file ID or another user's job | Verify the ID; do not guess |

## Diagnostic order

1. `ai4science-hpc --json key status`
2. `ai4science-hpc --json doctor`
3. `ai4science-hpc --json discover`
4. `ai4science-hpc --json status <job_id> --detail`
5. `ai4science-hpc --json logs <job_id> --stream stdout`
6. `ai4science-hpc --json logs <job_id> --stream stderr`
7. `ai4science-hpc --json files <job_id>`

Do not begin by reinstalling the binary or generating a new API key. Most
failures are argument, environment-setup, scheduler, or transient provider
issues.

## Retry rules

- Retry read-only commands freely.
- Retry `submit` only with the same idempotency key.
- Retry upload chunks with the same `upload_id`/`--resume`; do not create a new
  upload for the same file.
- Do not retry a `failed` job without changing the command, inputs, or
  environment; it will fail again.
- Do not turn a `wait` timeout into a new job. The original job is still
  tracked.

## API key storage

`ai4science-hpc key path` prints the key file location. The file contains the
API key as plain text and is intended for a single-user workstation:

- Treat the file like a password; do not commit, sync, or copy it into a
  repository.
- `AI4SCIENCE_HPC_KEY` overrides the file for automation.
- On a shared machine, use a separate OS account and restrictive filesystem
  permissions; Windows DPAPI encryption is not implemented in this release.
