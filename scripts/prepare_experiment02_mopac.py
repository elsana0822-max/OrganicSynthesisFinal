#!/usr/bin/env python3
"""Prepare reproducible PM6/COSMO input decks from the saved Celecoxib route SDF.

This script only creates RDKit MMFF94 starting geometries, SDF snapshots, MOPAC
input files, and a preparation manifest. It never starts MOPAC.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-sdf", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-iterations", type=int, default=1000)
    args = parser.parse_args()

    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise SystemExit(f"Refusing to overwrite non-empty output directory: {args.output_dir}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    input_dir = args.output_dir / "inputs"
    sdf_dir = args.output_dir / "starting_structures_mmff94"
    input_dir.mkdir()
    sdf_dir.mkdir()

    supplier = Chem.SDMolSupplier(str(args.input_sdf), removeHs=False)
    records = []
    for index, original in enumerate(supplier):
        if original is None:
            raise SystemExit(f"Could not parse SDF record {index + 1}")
        if original.GetNumConformers() != 1:
            raise SystemExit(f"Expected one 3D conformer in record {index + 1}")
        name = original.GetProp("_Name").strip() if original.HasProp("_Name") else f"route_component_{index+1}"
        safe_name = "".join(c.lower() if c.isalnum() else "_" for c in name).strip("_")
        mol = Chem.Mol(original)
        props = AllChem.MMFFGetMoleculeProperties(mol, mmffVariant="MMFF94")
        if props is None:
            # Keep the checked input-SDF coordinates for species outside the
            # MMFF94 parameter set (e.g. isolated hydrogen chloride).
            before_energy = after_energy = None
            status = None
            starting_geometry_method = "input SDF geometry retained; MMFF94 parameters unavailable"
        else:
            before_force = AllChem.MMFFGetMoleculeForceField(mol, props)
            before_energy = float(before_force.CalcEnergy())
            status = AllChem.MMFFOptimizeMolecule(
                mol, mmffVariant="MMFF94", maxIters=args.max_iterations
            )
            after_force = AllChem.MMFFGetMoleculeForceField(mol, props)
            after_energy = float(after_force.CalcEnergy())
            starting_geometry_method = "RDKit MMFF94 minimized from supplied route SDF coordinates"
        formula = rdMolDescriptors.CalcMolFormula(mol)
        smiles_no_h = Chem.MolToSmiles(Chem.RemoveHs(mol), canonical=True)
        smiles_no_h_mol = Chem.MolFromSmiles(smiles_no_h)
        # Keep explicit hydrogen in metadata when removing H atoms would change
        # the molecular formula (notably the isolated HCl component).
        smiles = (
            smiles_no_h
            if smiles_no_h_mol is not None and rdMolDescriptors.CalcMolFormula(smiles_no_h_mol) == formula
            else Chem.MolToSmiles(mol, canonical=True)
        )

        sdf_path = sdf_dir / f"{index + 1:02d}_{safe_name}.sdf"
        writer = Chem.SDWriter(str(sdf_path))
        mol.SetProp("Preparation", starting_geometry_method + "; not MOPAC output")
        mol.SetProp("MMFF94_optimization_status", "not applicable" if status is None else str(status))
        mol.SetProp("MMFF94_energy_before_kcal_mol", "not applicable" if before_energy is None else f"{before_energy:.10f}")
        mol.SetProp("MMFF94_energy_after_kcal_mol", "not applicable" if after_energy is None else f"{after_energy:.10f}")
        writer.write(mol)
        writer.close()

        mop_path = input_dir / f"{index + 1:02d}_{safe_name}.mop"
        lines = [
            "PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)",
            f"{name}; neutral component as represented in saved route SDF; RDKit MMFF94 starting geometry",
            "All Cartesian coordinates are free to optimize; COSMO dielectric constant is water-like EPS=78.4.",
        ]
        conformer = mol.GetConformer()
        for atom in mol.GetAtoms():
            pos = conformer.GetAtomPosition(atom.GetIdx())
            lines.append(
                f"{atom.GetSymbol():<2s} {pos.x:14.8f} 1 {pos.y:14.8f} 1 {pos.z:14.8f} 1"
            )
        mop_path.write_text("\n".join(lines) + "\n", encoding="ascii")
        records.append(
            {
                "record": index + 1,
                "name": name,
                "file_stem": safe_name,
                "canonical_smiles": smiles,
                "formula": formula,
                "formal_charge": sum(a.GetFormalCharge() for a in mol.GetAtoms()),
                "atom_count_including_hydrogens": mol.GetNumAtoms(),
                "source_sdf_sha256": sha256(args.input_sdf),
                "input_mop": mop_path.name,
                "input_mop_sha256": sha256(mop_path),
                "mmff94_start_sdf": sdf_path.name,
                "mmff94_start_sdf_sha256": sha256(sdf_path),
                "mmff94_optimization_status": None if status is None else int(status),
                "mmff94_energy_before_kcal_mol": before_energy,
                "mmff94_energy_after_kcal_mol": after_energy,
                "starting_geometry_method": starting_geometry_method,
                "mopac_method": "PM6",
                "solvation": "COSMO; EPS=78.4",
                "coordinate_optimization_flags": 1,
                "mopac_bz_used": False,
                "pka_calculation": "not applicable; O-H based course protocol not used",
            }
        )

    if not records:
        raise SystemExit("No valid SDF records found")
    manifest = {
        "schema_version": 1,
        "format": "experiment02-mopac-preparation-v1",
        "input_sdf": str(args.input_sdf.resolve()),
        "input_sdf_sha256": sha256(args.input_sdf),
        "source_geometry_note": "RDKit MMFF94 optimization provides starting geometry only; MOPAC PM6 optimization is a separate calculation.",
        "rdkit_version": Chem.rdBase.rdkitVersion,
        "mmff_variant": "MMFF94",
        "mmff_max_iterations": args.max_iterations,
        "mopac_keywords": "PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)",
        "keyword_notes": {
            "cosmo": "EPS=78.4 activates COSMO; COSMO is not a separate MOPAC keyword.",
            "atomic_charges": "OUTPUT(Q) requests fractional atomic charges without the diagnostic CHARGES keyword, which intentionally stops the run after charge-structure diagnostics."
        },
        "target_and_route_components": records,
    }
    (args.output_dir / "preparation_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"prepared_count": len(records), "output_dir": str(args.output_dir.resolve()),
                      "records": records}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
