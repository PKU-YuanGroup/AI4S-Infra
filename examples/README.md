# Examples

`run-template.sh` is a template for the script uploaded with
`--input` and executed with `--command "bash inputs/run.sh"`.

It is intentionally not runnable as-is:

- Replace the environment block with every entry from the `software` response,
  including all `export` lines.
- Replace the launch-path placeholder with the absolute `launch_path` from the
  same response.
- Keep `set -eo pipefail`; do not add `-u` because some center `env.sh` files
  reference unset variables.
- Upload it as `run.sh`, keep inputs under `inputs/`, and pass
  `--software <catalog-key>` so scheduler requirements are applied.

See `references/software-recipes.md` for VASP, ORCA, and scheduler details.
