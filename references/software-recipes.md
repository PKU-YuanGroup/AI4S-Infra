# Software recipes and environment setup

The authoritative source for every software path is the response from:

```powershell
ai4science-hpc --json software <query> --cluster <cluster_id>
```

Use `data.items[0].launch_path`, `data.items[0].environment_setup`,
`glibc_version`, and `requires_exclusive` from that response. Do not copy paths
from another center or from an old job.

## Environment setup contract

`environment_setup` is an ordered list. Execute **every** entry, in order, in
the same shell that launches the software:

- `module use` and `module load` prepare the module tree.
- `source .../env.sh` prepares the application.
- `export ...` sets paths such as `PBE_PP`, `VASP_PP_PATH`, and
  `VDW_KERNEL`. `module load` does not replace these exports.

A common failure is executing only the module lines. When `PBE_PP` or a similar
path is empty, the cause is almost always a skipped `export` line.

Do **not** use `set -u` while sourcing catalog `env.sh` files. Some center
environment scripts reference an unset `LIBRARY_PATH`; the common
`set -euo pipefail` then aborts before the software starts. Use
`set -eo pipefail` in job scripts.

Write `run.sh` with Unix (LF) line endings. A script created in Windows
PowerShell may contain CRLF, which `bash` can reject with `$'\r': command not
found`. If needed, normalize before uploading:

```powershell
$text = [IO.File]::ReadAllText("$PWD\run.sh").Replace("`r`n", "`n")
[IO.File]::WriteAllText("$PWD\run.sh", $text)
```

## run.sh template

Put this in `run.sh`, replace the environment block with the complete
`environment_setup` array, and upload it with `--input`:

```bash
#!/usr/bin/env bash
set -eo pipefail

# Replace these comment lines with every environment_setup entry, in order.
# module use ...
# source ...
# export ...

# Files uploaded with --input are under inputs/.
cp inputs/POSCAR inputs/INCAR inputs/KPOINTS .

# Use the absolute launch_path from the same software response.
/absolute/path/from/software > stdout.log 2> stderr.log
```

Submit it with:

```powershell
ai4science-hpc --json submit `
  --command "bash inputs/run.sh" `
  --input .\run.sh `
  --input .\POSCAR --input .\INCAR --input .\KPOINTS `
  --software vasp `
  --nodes 1 --cpus 4 --wall-time 01:00:00 `
  --cluster <cluster_id>
```

The job runs in `work_dir`, not in the directory where `run.sh` was authored.
Use `inputs/` for uploaded files and write results under the current directory.

## VASP

VASP needs a licensed POTCAR. The production catalog exposes the library
through `PBE_PP`; the path comes from `environment_setup`.

```bash
cat "$PBE_PP/Si/POTCAR" > POTCAR
```

For multiple elements, concatenate in the same order as the species in
`POSCAR`:

```bash
: > POTCAR
for element in Si O; do
  cat "$PBE_PP/$element/POTCAR" >> POTCAR
done
```

Rules:

- Do not commit POTCAR files or the licensed library to a repository.
- `vasp-input-generator` writes `POTCAR.spec`, not `POTCAR`; build `POTCAR`
  on the remote machine from the licensed library.
- Use the `launch_path` value (for example, a `vasp_std` binary); do not assume
  the executable is on `PATH`.
- Confirm the requested `wall_time` is within the queue's
  `max_wall_time_display`.

## ORCA

The production ORCA build is ORCA 4.1.0 with an OpenMPI 3.1.3 build. Run it
serially:

- Set `%pal nprocs 1` in the input, or omit `%pal` entirely.
- Request `--cpus 1` for the job.
- Call the absolute `launch_path`; ORCA rejects some parallel launch forms
  without the full path.
- Source the complete `environment_setup` before launching.
- If the output freezes during MPI startup, cancel the job and remove parallel
  settings rather than waiting.
- ORCA may write its main output only to scheduler stdout rather than a
  `*.out` file in `work_dir`. Check `files`; if `*.out` is absent, read or save
  `logs --stream stdout` instead of treating a download 404 as job failure.

The `molecular-esp` skill contains the tested ORCA → Multiwfn → VMD recipe and
a longer pitfalls list.

## Scheduler options

- `requires_exclusive: true` means the software expects a full node. Pass
  `--software <key>` to `submit`; the server applies that catalog item's
  `requires_exclusive` and `glibc_version` even when the real command is inside
  `run.sh`.
- Do not add `--glibc` to a normal shared job. `--glibc` requires
  `--exclusive` on SCNet, and a full-node allocation can wait much longer.
- Check `resources <cluster_id>` for `free_nodes`, `free_cpu_cores`, and
  `max_wall_time_display` before choosing a queue.
- If the user did not specify a queue, omit `--queue` and let the server select
  a compatible one.

## Bundled workflows

After `ai4science-hpc skills install --dest .ai4science/skills --force`, read
the specialized skill before running it:

- `.ai4science/skills/molecular-esp/SKILL.md` — ORCA + Multiwfn + VMD ESP
  surface, with local Pillow post-processing.
- `.ai4science/skills/vasp-input-generator/SKILL.md` — pymatgen POSCAR/INCAR/
  KPOINTS/POTCAR.spec generation.

Run bundled Python scripts through the CLI so the bundled interpreter and
dependencies are used:

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

Do not call the scripts with a different Python installation; the Windows
binary already contains Pillow, matplotlib, and pymatgen.

## Software not in the catalog

If `software <query>` returns no item, do not invent a module or launch path.
Check `discover` for available software keys, choose another center, or tell
the user that the software is not available.
