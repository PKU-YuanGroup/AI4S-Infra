---
name: molecular-esp
description: Render publication-quality molecular electrostatic potential (ESP) surfaces with ORCA, Multiwfn, and VMD on SCNet HPC, then post-process the result locally.
---

# Molecular ESP Surface Rendering

Render literature-quality electrostatic potential (ESP) surfaces: a semi-transparent
ESP-colored van der Waals isosurface (ρ = 0.001 a.u.) over a ball-and-stick skeleton,
with a BWR colorbar (red = positive ESP, blue = negative, white = transition).

## When to Use This Skill

- The user asks for 静电势图 / ESP 图 / ESP 表面 / 分子表面静电势 / ESP-mapped van der
  Waals surface of a molecule.
- A quantum chemistry structure is available or can be optimized on HPC (ORCA).
- Target style: publication figure with a colorbar, for one molecule or a small set.

Do NOT use for: crystal/periodic ESP (use VASP/other workflows), MD trajectory frames,
or quantitative 2D plots (use matplotlib instead).

## Prerequisites

If you use the Windows full binary, Python and the ESP dependencies are already
bundled. If you use the Python package instead:

```bash
uv tool install "ai4science-hpc[esp]"
```

Install the skill files:

```bash
ai4science-hpc skills install --dest .ai4science/skills
```

The user gets an API key from the AI4Science website. Store it once; the CLI
reads it automatically on every command:

```bash
ai4science-hpc key set
```

Do not write the key into a project repository or print it.

Set `SKILL_DIR=.ai4science/skills/molecular-esp` for the commands below.

## Workflow

Execution is split: compute stages run on HPC (ORCA 4.1 parallel builds segfault, so
use one CPU); post-processing runs on the user's computer.

Values such as `<cluster_id>` and `$SKILL_DIR` are resolved from `discover`,
`software`, and the skill install path. Do not invent a short `source ...` line;
put the complete `environment_setup` array, including every `export` line, into
the uploaded `run-*.sh` and launch the absolute `launch_path`.

### Stage 0 — Prepare

1. Confirm the structure (xyz/SMILES). If only SMILES, generate a 3D conformer locally
   with rdkit or pymatgen.
2. Discover resources and inspect software:

```bash
ai4science-hpc --json discover
ai4science-hpc --json resources <cluster_id>
ai4science-hpc --json software orca --cluster <cluster_id>
ai4science-hpc --json software multiwfn --cluster <cluster_id>
ai4science-hpc --json software vmd --cluster <cluster_id>
```

Use the returned `launch_path` and `environment_setup` lines verbatim; paths differ
between centers.

### Stage 1 — HPC job 1: ORCA geometry optimization (optional)

Skip if the user provides an optimized structure. Prepare `opt.inp` and a
`run-opt.sh` that contains the complete ORCA `environment_setup` array:

```bash
#!/usr/bin/env bash
set -eo pipefail

# Paste every environment_setup entry from `software orca` here, in order.
# module use ...
# source ...
# export ...

ORCA_BIN="${ORCA_BIN:?set to the absolute launch_path from software}"
mkdir -p work
cd work
cp ../inputs/opt.inp opt.inp
"$ORCA_BIN" opt.inp
orca_2mkl opt -molden
```

Submit it:

```bash
ai4science-hpc submit \
  --command "bash inputs/run-opt.sh" \
  --input run-opt.sh \
  --input opt.inp \
  --software orca \
  --nodes 1 --cpus 1 --wall-time 02:00:00 \
  --cluster <cluster_id>
```

Do not use `%pal nprocs` with ORCA 4.1 (parallel runs segfault). Use the absolute
`launch_path`.

Track the job:

```bash
ai4science-hpc wait <job_id> --seconds 900
ai4science-hpc status <job_id> --detail
ai4science-hpc logs <job_id> --stream stdout
```

Download the optimized geometry:

```bash
ai4science-hpc download <job_id> work/opt.molden.input --out ./work/opt.molden.input
# Optional if the file exists:
ai4science-hpc download <job_id> work/opt.out --out ./work/opt.out || true
```

ORCA may write its main output to scheduler stdout instead of `work/opt.out`.
Check `files` first; if `.out` is absent, save stdout with:

```bash
ai4science-hpc logs <job_id> --stream stdout --out ./work/opt.stdout.log
```

### Stage 2 — HPC job 2: Multiwfn cubes + VMD scene + tachyon render

Upload `opt.molden.input`, the VMD script `$SKILL_DIR/assets/render_esp.tcl`,
and a `run-esp.sh` that contains both the Multiwfn and VMD environment setup:

```bash
#!/usr/bin/env bash
set -o pipefail

# Paste every environment_setup entry from `software multiwfn` and
# `software vmd` here, in order.
# module use ...
# source ...
# export ...

export OMP_STACKSIZE=200M
cp inputs/opt.molden.input mol.molden
cp inputs/render_esp.tcl .

printf '5\n1\n1\n2\nq\n' | Multiwfn mol.molden
printf '5\n12\n1\n2\nq\n' | Multiwfn mol.molden

if [ ! -s density.cub ] || [ ! -s totesp.cub ]; then
  echo "Multiwfn did not produce the expected cube files" >&2
  exit 1
fi

ESP_DENSITY_CUBE=density.cub \
ESP_ESP_CUBE=totesp.cub \
ESP_OUT_DAT=esp_iso.dat \
vmd -dispdev text -e render_esp.tcl

if [ ! -s esp_iso.dat ]; then
  echo "VMD did not produce esp_iso.dat" >&2
  exit 1
fi

TACHYON_BIN="${TACHYON_BIN:?set to the tachyon binary from the VMD package}"
"$TACHYON_BIN" esp_iso.dat -aasamples 12 -format TARGA -o esp_iso.tga
```

Submit it:

```bash
ai4science-hpc submit \
  --command "bash inputs/run-esp.sh" \
  --input ./work/opt.molden.input \
  --input $SKILL_DIR/assets/render_esp.tcl \
  --input run-esp.sh \
  --software multiwfn \
  --nodes 1 --cpus 1 --wall-time 02:00:00 \
  --cluster <cluster_id>
```

Notes:

- Multiwfn function 5 uses option **12** for ESP (3 is Laplacian).
- The grid scheme must match between the density and ESP cube runs (both use `1` = Low).
- Multiwfn may print `forrtl: severe (59)` after exporting the cube. Treat it as
  harmless only after verifying the cube exists. Do not wrap the Multiwfn steps
  in `set -e`; check `density.cub` and `totesp.cub` explicitly before VMD.
- Use `render Tachyon <file>.dat` (text scene) plus external tachyon; never use
  `TachyonInternal` with external tachyon.
- `tachyon_LINUXAMD64` is not always on `PATH`. Resolve it from the VMD package,
  for example `<vmd_package>/app/lib/vmd/tachyon_LINUXAMD64`, and pass the full path.

Download all four artifacts needed for local validation:

```bash
ai4science-hpc download <job_id> density.cub --out ./work/density.cub
ai4science-hpc download <job_id> totesp.cub --out ./work/totesp.cub
ai4science-hpc download <job_id> esp_iso.dat --out ./work/esp_iso.dat
ai4science-hpc download <job_id> esp_iso.tga --out ./work/esp_iso.tga
```

Do NOT use `render TachyonInternal` (binary scene unusable by external tachyon) or
OSPRay renderers (silently drop isosurfaces).

### Stage 3 — Local post-processing

```bash
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- \
  --input ./work/esp_iso.tga --output ./outputs/esp.png --scale 2
ai4science-hpc skills run molecular-esp assets/validate_esp.py -- \
  --cubes ./work/density.cub ./work/totesp.cub \
  --scene ./work/esp_iso.dat \
  --png ./outputs/esp.png
```

Deliver `./outputs/esp.png` and mention the colorbar range (±0.03 a.u. = ±18.8 kcal/mol
default; adjust per molecule polarity, see Parameter Quick Reference).

## Critical Pitfalls (full list: references/pitfalls.md)

1. ORCA 4.1 parallel runs segfault (`GTOInt`); always serial, always full pathname.
2. Multiwfn function 5: ESP is option **12** (3 is Laplacian). Grid scheme must match
   between the two cube runs.
3. VMD headless: `display` commands silently abort the script; use
   `color Display Background white` instead of `display resize`.
4. `mol addfile` does NOT create a rep — must `mol addrep 0` before isosurface styling.
5. Use `render Tachyon <file>.dat` (text scene) + external tachyon, never
   `TachyonInternal` + external tachyon.
6. Post-processing PNGs must be cleanly re-saved (`convert("RGB")` + optimize); PNGs
   with metadata fail to load in some viewers.
7. Multiwfn trailing `forrtl: severe (59)` after export is harmless — verify outputs
   with `ls` instead of the exit code.

## Parameter Quick Reference

| Item | Value |
|---|---|
| vdW surface | ρ = 0.001 a.u. isosurface (Bader) |
| Grid | Low (~133k points, 0.38 Bohr); same scheme for both cubes |
| Isosurface rep | `Isosurface 0.001000 0 0 0 1 1` |
| Color | `Volume 1` (ESP cube), BWR |
| Colorbar (default) | ±0.03 a.u. = ±18.8 kcal/mol; weak-polar molecules may need tighter |
| Material | EdgyGlass, opacity 0.45, specular 0.15, shininess 0.95 |
| Molecule rep | `CPK 1.0 0.3 22 22` |
| Tachyon | `-aasamples 12 -format TARGA` |
| Upscale | PIL LANCZOS 2× (headless VMD renders fixed 669×834) |

## Verification (validate_esp.py)

- `density.cub` and `totesp.cub` exist and share the same grid dimensions.
- Scene file contains triangle meshes (`grep -c -i triangle esp_iso.dat > 0`).
- Final PNG loads with empty `img.info` and non-blank content.

## References

- Multiwfn: Tian Lu, Feiwu Chen, *J. Comput. Chem.* **33**, 580-592 (2012); fast ESP
  algorithm: *Phys. Chem. Chem. Phys.* **23**, 20323 (2021).
- VMD: Humphrey, Dalke, Schulten, *J. Molec. Graphics* **14**, 33-38 (1996).
- Method tutorials: sobereva.com/196, sobereva.com/443 (official drawESP scripts).
