#!/usr/bin/env python3
"""Parse MOPAC PM6/COSMO outputs and make coordinate-preserving SDF copies."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

from rdkit import Chem


FLOAT = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[EeDd][-+]?\d+)?"


def sha256(path: Path) -> str | None:
    if not path.exists():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def number(value: str) -> float:
    return float(value.replace("D", "E").replace("d", "e"))


def extract_float(pattern: str, text: str) -> float | None:
    match = re.search(pattern, text, re.I | re.M)
    return number(match.group(1)) if match else None


def parse_charge_rows(text: str) -> list[dict]:
    section = re.search(
        r"NET ATOMIC CHARGES AND DIPOLE CONTRIBUTIONS(.*?)(?:DIPOLE\s+X\s+Y\s+Z)",
        text,
        re.I | re.S,
    )
    if not section:
        return []
    rows = []
    pattern = re.compile(rf"^\s*(\d+)\s+([A-Z][a-z]?)\s+({FLOAT})\s+({FLOAT})", re.M)
    for match in pattern.finditer(section.group(1)):
        rows.append({"atom_index_1based": int(match.group(1)), "element": match.group(2), "net_charge_e": number(match.group(3))})
    return rows


def parse_arc(path: Path) -> tuple[list[str], list[tuple[float, float, float]]]:
    elements, coords = [], []
    in_geometry = False
    for line in path.read_text(errors="replace").splitlines():
        if "FINAL GEOMETRY OBTAINED" in line:
            in_geometry = True
            continue
        if not in_geometry:
            continue
        parts = line.split()
        if len(parts) < 7 or not re.fullmatch(r"[A-Z][a-z]?", parts[0]):
            if elements:
                break
            continue
        try:
            xyz = (number(parts[1]), number(parts[3]), number(parts[5]))
        except ValueError:
            if elements:
                break
            continue
        elements.append(parts[0])
        coords.append(xyz)
    return elements, coords


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preparation", type=Path, required=True)
    parser.add_argument("--calculations", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(args.preparation.read_text(encoding="utf-8"))
    source_sdf = Path(manifest["input_sdf"])
    source_mols = [m for m in Chem.SDMolSupplier(str(source_sdf), removeHs=False) if m is not None]
    execution_lookup = {}
    for execution_file in args.calculations.rglob("execution*.json"):
        records = json.loads(execution_file.read_text(encoding="utf-8-sig"))
        if isinstance(records, dict):
            records = [records]
        for record in records:
            key = Path(record.get("working_directory", "")).name
            if key:
                execution_lookup[key] = record
            execution_lookup[record.get("name", "")] = record
    sources = {
        1: args.calculations / "01_celecoxib_retry_output_q" / "01_celecoxib.out",
        2: args.calculations / "02_4_methylacetophenone" / "02_4_methylacetophenone.out",
        3: args.calculations / "03_ethyl_trifluoroacetate" / "03_ethyl_trifluoroacetate.out",
        4: args.calculations / "04_diketone" / "04_diketone.out",
        5: args.calculations / "05_hydrazine" / "05_hydrazine.out",
        6: args.calculations / "06_hcl" / "06_hcl.out",
    }
    identifiers = {1: "celecoxib", 2: "4-methylacetophenone", 3: "ethyl trifluoroacetate", 4: "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione", 5: "4-sulfamidophenylhydrazine", 6: "hydrogen chloride"}
    rows, charges = [], []
    optimized_writer = Chem.SDWriter(str(args.output / "mopac_pm6_cosmo_arc_final_geometries.sdf"))
    for record in manifest["target_and_route_components"]:
        index = record["record"]
        out_path = sources[index]
        text = out_path.read_text(errors="replace") if out_path.exists() else ""
        arc_path = out_path.with_suffix(".arc")
        heat = extract_float(rf"FINAL HEAT OF FORMATION\s*=\s*({FLOAT})\s*KCAL/MOL", text)
        orbitals = re.search(rf"HOMO LUMO ENERGIES \(EV\)\s*=\s*({FLOAT})\s+({FLOAT})", text, re.I)
        homo = number(orbitals.group(1)) if orbitals else None
        lumo = number(orbitals.group(2)) if orbitals else None
        gnorm_match = re.search(rf"GRADIENT NORM\s*=\s*({FLOAT})\s*=\s*({FLOAT})\s+PER ATOM", text, re.I)
        gnorm = number(gnorm_match.group(1)) if gnorm_match else None
        per_atom = number(gnorm_match.group(2)) if gnorm_match else None
        charge_rows = parse_charge_rows(text)
        for charge in charge_rows:
            charge["structure_id"] = identifiers[index]
            charges.append(charge)
        arc_elements, coords = parse_arc(arc_path) if arc_path.exists() else ([], [])
        initial = source_mols[index - 1]
        initial_elements = [atom.GetSymbol() for atom in initial.GetAtoms()]
        geometry_valid = bool(coords) and arc_elements == initial_elements and len(coords) == initial.GetNumAtoms()
        if geometry_valid:
            mol = Chem.Mol(initial)
            conf = mol.GetConformer()
            for atom_index, xyz in enumerate(coords):
                conf.SetAtomPosition(atom_index, xyz)
            mol.SetProp("_Name", identifiers[index])
            mol.SetProp("Geometry_source", "MOPAC v23.2.6 ARC final geometry; PM6 EPS=78.4; requested GNORM threshold not met")
            mol.SetProp("Heat_of_formation_kcal_mol", "" if heat is None else f"{heat:.8f}")
            mol.SetProp("HOMO_eV", "" if homo is None else f"{homo:.6f}")
            mol.SetProp("LUMO_eV", "" if lumo is None else f"{lumo:.6f}")
            mol.SetProp("Gradient_norm_kcal_mol_A", "" if gnorm is None else f"{gnorm:.6f}")
            mol.SetProp("GNORM_target_0.1_met", str(gnorm is not None and gnorm <= 0.1).lower())
            optimized_writer.write(mol)
        execution = execution_lookup.get(out_path.parent.name, {})
        # Some calculation folders use short aliases; look up by the output location as a fallback.
        if not execution:
            for value in execution_lookup.values():
                if Path(value.get("working_directory", "")).name in {"04_diketone", "05_hydrazine", "06_hcl"} and index in {4, 5, 6}:
                    if Path(value["working_directory"]).name == {4: "04_diketone", 5: "05_hydrazine", 6: "06_hcl"}[index]:
                        execution = value
        wall = extract_float(rf"WALL-CLOCK TIME\s*=\s*({FLOAT})\s*SECONDS", text)
        rows.append({
            "structure_id": identifiers[index], "record": index, "formula": record["formula"],
            "canonical_smiles": record["canonical_smiles"], "formal_charge_as_sdf": record["formal_charge"],
            "mopac_version": "23.2.6", "hamiltonian": "PM6", "solvent_model": "COSMO", "dielectric_eps": 78.4,
            "heat_of_formation_kcal_mol": heat, "homo_eV": homo, "lumo_eV": lumo,
            "homo_lumo_gap_eV": None if homo is None or lumo is None else lumo - homo,
            "gradient_norm_kcal_mol_A": gnorm, "gradient_norm_per_atom_kcal_mol_A": per_atom,
            "gnorm_target": 0.1, "gnorm_target_met": bool(gnorm is not None and gnorm <= 0.1),
            "scf_converged": "SCF FIELD WAS ACHIEVED" in text,
            "optimization_termination_note": "Herbert's test reported satisfied" if "HERBERTS TEST WAS SATISFIED" in text else None,
            "job_ended_normally": "JOB ENDED NORMALLY" in text,
            "mopac_arc_geometry_present": arc_path.exists(), "arc_atom_order_matches_input_sdf": geometry_valid,
            "mopac_wall_clock_seconds": wall,
            "process_elapsed_seconds": execution.get("elapsed_seconds"), "process_exit_code": execution.get("exit_code"),
            "mopac_bz_used": False, "pka": None, "pka_note": "not applicable; the course O-H protocol was not applied",
            "input_path": str(out_path.with_suffix(".mop")), "input_sha256": sha256(out_path.with_suffix(".mop")),
            "output_sha256": sha256(out_path), "arc_sha256": sha256(arc_path),
            "output_relpath": str(out_path), "arc_relpath": str(arc_path),
        })
    optimized_writer.close()
    (args.output / "mopac_results.json").write_text(json.dumps({"format": "experiment02-mopac-results-v1", "keyword_line": "PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)", "interpretation_note": "SCF completion and normal job termination are separate from meeting the requested GNORM=0.1 geometry criterion. Electronic descriptors are not yields or activation barriers.", "results": rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (args.output / "mopac_results.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    with (args.output / "mopac_atomic_charges.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["structure_id", "atom_index_1based", "element", "net_charge_e"])
        writer.writeheader(); writer.writerows(charges)
    print(json.dumps({"structures": len(rows), "charge_rows": len(charges), "geometry_matches": sum(r["arc_atom_order_matches_input_sdf"] for r in rows), "gnorm_0_1_met": sum(r["gnorm_target_met"] for r in rows), "output": str(args.output.resolve())}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
