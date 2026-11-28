import argparse
import hashlib
import importlib
import json
import math
from pathlib import Path


def require_pymatgen():
    try:
        return importlib.import_module("pymatgen")
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "Missing dependency: pymatgen. Install the dependency declared in pyproject.toml before running this Skill."
        ) from exc


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_mapping(values, value_parser, option_name, parser):
    mapping = {}
    for item in values:
        if "=" not in item:
            parser.error(f"{option_name} values must use KEY=VALUE syntax.")
        key, raw_value = item.split("=", 1)
        key = key.strip()
        raw_value = raw_value.strip()
        if not key or not raw_value or key in mapping:
            parser.error(f"{option_name} contains an empty or duplicate key: {key!r}.")
        try:
            mapping[key] = value_parser(raw_value)
        except ValueError:
            parser.error(f"{option_name} has an invalid value for {key}: {raw_value!r}.")
    return mapping


def map_poscar_sites_to_input(structure, poscar_structure, parser):
    """Map each POSCAR-ordered site back to its original structure index."""
    mapping = []
    for output_site in poscar_structure:
        candidates = [
            index
            for index, input_site in enumerate(structure)
            if input_site.specie == output_site.specie
            and structure.lattice.get_distance_and_image(
                input_site.frac_coords, output_site.frac_coords
            )[0]
            < 1e-6
        ]
        if len(candidates) != 1:
            parser.error(
                "Could not uniquely map a POSCAR site to its original structure index for --site-magmom."
            )
        mapping.append(candidates[0])
    return mapping


def main():
    p = argparse.ArgumentParser()
    p.add_argument("structure")
    p.add_argument("--output-dir", default="results/vasp-input")
    p.add_argument("--task", choices=["relax", "static"], default="relax")
    p.add_argument("--spin", choices=["polarized", "unpolarized"], default="unpolarized")
    p.add_argument(
        "--initial-magmom",
        type=float,
        help="Fallback moment in Bohr magnetons on transition-metal sites.",
    )
    p.add_argument(
        "--element-magmom",
        action="append",
        default=[],
        metavar="ELEMENT=VALUE",
        help="Override the initial moment for every site of an element; repeat as needed.",
    )
    p.add_argument(
        "--site-magmom",
        action="append",
        default=[],
        metavar="INDEX=VALUE",
        help="Override one zero-based site moment; repeat as needed.",
    )
    p.add_argument(
        "--potcar",
        action="append",
        default=[],
        metavar="ELEMENT=SYMBOL",
        help="Choose a POTCAR symbol such as Ti=Ti_pv; repeat as needed.",
    )
    p.add_argument("--encut", type=float, default=520.0)
    p.add_argument("--kpoints-density", type=int, default=1000)
    a = p.parse_args()
    initial_magmom_supplied = a.initial_magmom is not None
    if a.initial_magmom is None:
        a.initial_magmom = 5.0
    if not math.isfinite(a.initial_magmom) or a.initial_magmom < 0:
        p.error("--initial-magmom must be a finite nonnegative number.")
    if not math.isfinite(a.encut) or a.encut <= 0 or a.kpoints_density <= 0:
        p.error("--encut must be finite and positive; --kpoints-density must be positive.")
    require_pymatgen()
    from pymatgen.core import Structure
    from pymatgen.io.vasp.inputs import Incar, Kpoints, Poscar

    s = Structure.from_file(a.structure)
    if any(not site.is_ordered for site in s):
        p.error("Disordered input sites are unsupported; provide an ordered structure.")
    if not s.is_valid(tol=0.01):
        p.error("Input structure has overlapping or otherwise invalid geometry.")
    element_magmom = parse_mapping(a.element_magmom, float, "--element-magmom", p)
    site_magmom = parse_mapping(a.site_magmom, float, "--site-magmom", p)
    potcar_map = parse_mapping(a.potcar, str, "--potcar", p)
    if any(not math.isfinite(value) for value in (*element_magmom.values(), *site_magmom.values())):
        p.error("--element-magmom and --site-magmom values must be finite.")
    symbols = {site.specie.symbol for site in s}
    unknown_elements = (set(element_magmom) | set(potcar_map)) - symbols
    if unknown_elements:
        p.error(
            "Overrides reference elements absent from the structure: "
            + ", ".join(sorted(unknown_elements))
        )
    try:
        site_magmom = {int(index): value for index, value in site_magmom.items()}
    except ValueError:
        p.error("--site-magmom indices must be integers.")
    if len(site_magmom) != len(a.site_magmom):
        p.error("--site-magmom contains duplicate site indices.")
    if any(index < 0 or index >= len(s) for index in site_magmom):
        p.error("--site-magmom index is outside the input structure.")
    if a.spin == "unpolarized" and (element_magmom or site_magmom or initial_magmom_supplied):
        p.error("Magnetic-moment settings require --spin polarized.")
    out = Path(a.output_dir)
    out.mkdir(parents=True, exist_ok=False)
    # POSCAR writes sites grouped by species. Sort the in-memory POSCAR structure
    # the same way so MAGMOM order follows the coordinates written to disk.
    poscar = Poscar(s, sort_structure=True)
    poscar_to_input = map_poscar_sites_to_input(s, poscar.structure, p)
    incar = {
        "ENCUT": a.encut,
        "EDIFF": 1e-5,
        "ISMEAR": 0,
        "SIGMA": 0.05,
        "ISPIN": 2 if a.spin == "polarized" else 1,
        "IBRION": 2 if a.task == "relax" else -1,
        "NSW": 99 if a.task == "relax" else 0,
    }
    if a.spin == "polarized":
        moments = []
        for poscar_index, site in enumerate(poscar.structure):
            input_index = poscar_to_input[poscar_index]
            fallback = a.initial_magmom if site.specie.is_transition_metal else 0.0
            moments.append(
                site_magmom.get(input_index, element_magmom.get(site.specie.symbol, fallback))
            )
        incar["MAGMOM"] = moments
    potcar_symbols = [potcar_map.get(symbol, symbol) for symbol in poscar.site_symbols]
    poscar.write_file(out / "POSCAR")
    Incar(incar).write_file(out / "INCAR")
    Kpoints.automatic_density(s, a.kpoints_density).write_file(out / "KPOINTS")
    (out / "POTCAR.spec").write_text("\n".join(potcar_symbols) + "\n", encoding="utf-8")
    manifest = {
        "input_file_name": Path(a.structure).name,
        "input_file_sha256": sha256(a.structure),
        "task": a.task,
        "spin": a.spin,
        "initial_magmom": a.initial_magmom if a.spin == "polarized" else None,
        "element_magmom": element_magmom,
        "site_magmom": site_magmom,
        "incar": incar,
        "kpoints_density": a.kpoints_density,
        "potcar_symbols": potcar_symbols,
        "potcar_specification": "POTCAR.spec",
    }
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
