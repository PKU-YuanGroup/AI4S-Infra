#!/usr/bin/env bash
set -euo pipefail

# 1. Replace this block with the complete environment_setup array returned by
#    `ai4science-hpc --json software <name> --cluster <cluster_id>`.
#    Keep every module/source/export line, in order. Do not keep the comments
#    as a substitute for the real lines.
# module use ...
# source ...
# export ...

# 2. Files uploaded with --input are available under inputs/.
# cp inputs/POSCAR inputs/INCAR inputs/KPOINTS .

# 3. Use the absolute launch_path from the same software response.
# /absolute/path/from/software > stdout.log 2> stderr.log
