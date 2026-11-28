---
name: vasp-input-generator
description: Prepare baseline VASP relaxation or static input files for an inorganic crystal with pymatgen.
---

# VASP Input Generator

Use pymatgen to prepare baseline POSCAR, INCAR, KPOINTS, POTCAR.spec, and a
run manifest from a standardized periodic structure. This skill covers
relaxation and static calculations; it does not select a production functional,
Hubbard-U parameters, or convergence settings for a specific material.

## Prerequisites

If you use the Windows full binary, Python and pymatgen are already bundled. If
you use the Python package instead:

```bash
uv tool install "ai4science-hpc[vasp]"
```

Install the skill files:

```bash
ai4science-hpc skills install --dest .ai4science/skills
```

Set `SKILL_DIR=.ai4science/skills/vasp-input-generator` for the commands below.

## Inputs and outputs

Provide an ordered, pymatgen-readable periodic structure. The default output directory is
`results/vasp-input/` and contains `POSCAR`, `INCAR`, `KPOINTS`, `POTCAR.spec`,
and `run_manifest.json`.

## Workflow

1. Run the generator with `--task relax` or `--task static`:

```bash
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- \
  input.cif --task relax --spin polarized --output-dir results/vasp-input
```

Review the initial magnetic moments; spin is unpolarized by default. Read the
generated files before changing defaults. This helper produces a POTCAR
specification only; validate convergence choices in a small calculation before
production use.

Use `--element-magmom Fe=5`, `--site-magmom 3=-5`, or both with
`--spin polarized` for material-specific magnetic starting states. Site indices
refer to the loaded structure before POSCAR species sorting. Use `--potcar
Ti=Ti_pv` to select a licensed POTCAR variant, and set `--encut` and
`--kpoints-density` from convergence tests.

2. **VERIFICATION:** read `run_manifest.json`, `INCAR`, and `POTCAR.spec` to verify
   the source hash, task, spin setting, and pseudopotential specification.

The generator creates the output directory with `exist_ok=False`; do not pre-create
`results/vasp-input/`.

## Optional HPC run

VASP 5.4.4 and 6.4.2 are available in the SCNet production catalog. After
inspecting the software response:

```bash
ai4science-hpc --json software vasp --cluster <cluster_id>
```

Create `run-vasp.sh` with the complete VASP `environment_setup` array and a
licensed POTCAR:

```bash
#!/usr/bin/env bash
set -eo pipefail

# Paste every environment_setup entry from `software vasp` here, in order.
# module use ...
# source ...
# export ...

VASP_BIN="${VASP_BIN:?set to the absolute launch_path from software}"
cp inputs/POSCAR inputs/INCAR inputs/KPOINTS .

# Replace "Si O" with the species order in POSCAR.
: > POTCAR
for element in Si O; do
  cat "$PBE_PP/$element/POTCAR" >> POTCAR
done

"$VASP_BIN" > stdout.log 2> stderr.log
```

Submit it:

```bash
ai4science-hpc submit \
  --command "bash inputs/run-vasp.sh" \
  --input run-vasp.sh \
  --input results/vasp-input/POSCAR \
  --input results/vasp-input/INCAR \
  --input results/vasp-input/KPOINTS \
  --software vasp \
  --nodes 1 --cpus 32 --wall-time 24:00:00 \
  --cluster <cluster_id>
```

Use the `launch_path` and `environment_setup` returned by `software`, and keep the
licensed POTCAR files outside this skill. The `PBE_PP` library comes from the
`environment_setup` exports; `POTCAR.spec` is not a substitute for `POTCAR`.
