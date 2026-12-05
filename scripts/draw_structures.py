#!/usr/bin/env python3
"""Render saved molecular structures with an existing school RDKit installation.

Drawing performs no synthesis inference. Reaction images use saved forward
reaction SMILES. Conditions/yields belong in captions linked by route/step ID.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import traceback

from run_aizynth import read_json, save_json, sha256


def safe_id(value) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", value):
        raise ValueError("Route and step IDs must be safe alphanumeric file names")
    return value


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--school", action="store_true")
    parser.add_argument("--whole-route", action="store_true", help="Also render the first AiZynthFinder tree using its installed image API")
    args = parser.parse_args(argv)
    if not args.school:
        parser.error("School-only drawing command; no packages were imported or installed. Add --school at school.")
    run_dir = args.run_dir.resolve()
    for filename in ("target.json", "results.json"):
        if not (run_dir / filename).is_file():
            parser.error(f"Missing saved run file: {filename}")
    figures = run_dir / "figures"
    figures.mkdir(exist_ok=True)
    provenance_path = figures / "provenance.json"
    if provenance_path.exists() or any(figures.glob("*.png")):
        parser.error("Drawings or provenance already exist; preserve them before creating a new drawing version.")
    provenance = {"status": "running", "started_at": datetime.now(timezone.utc).isoformat(),
                  "target_sha256": sha256(run_dir / "target.json"),
                  "results_sha256": sha256(run_dir / "results.json"),
                  "images": [], "warnings": [], "chemistry_prediction_performed": False}
    with provenance_path.open("x", encoding="utf-8") as stream:
        stream.write("{}\n")
    save_json(provenance_path, provenance)
    try:
        from rdkit import Chem, rdBase
        from rdkit.Chem import Draw, rdChemReactions

        target = read_json(run_dir / "target.json")
        results = read_json(run_dir / "results.json")
        if results.get("target_smiles") != target["smiles"] or results.get("target_id") != target["target_id"]:
            raise ValueError("Saved results and target identity disagree")
        provenance["rdkit_version"] = rdBase.rdkitVersion
        molecule = Chem.MolFromSmiles(target["smiles"])
        if molecule is None:
            raise ValueError("Target SMILES cannot be parsed")
        target_key = Chem.MolToInchiKey(molecule)
        if target.get("inchikey") and target_key != target["inchikey"]:
            raise ValueError("Target SMILES does not match the supplied InChIKey")
        provenance["validated_target_inchikey"] = target_key

        def add_image(path, **fields):
            provenance["images"].append({"path": path.relative_to(run_dir).as_posix(),
                                          "sha256": sha256(path), **fields})

        image = figures / "target.png"
        Draw.MolToFile(molecule, str(image), size=(900, 600))
        add_image(image, kind="target", smiles=target["smiles"])
        for route in results.get("routes", []):
            route_id = safe_id(route["route_id"])
            steps = route["steps"]
            if not steps:
                raise ValueError(f"{route_id} has no synthesis steps")
            final_molecule = Chem.MolFromSmiles(steps[-1]["product_smiles"])
            if final_molecule is None or Chem.MolToInchiKey(final_molecule) != target_key:
                raise ValueError(f"{route_id} final product does not match target")
            for step in steps:
                step_id = safe_id(step["step_id"])
                for smiles in step["reactants"] + [step["product_smiles"]]:
                    if Chem.MolFromSmiles(smiles) is None:
                        raise ValueError(f"Invalid molecule SMILES at {route_id}/{step_id}")
                expected = ".".join(step["reactants"]) + ">>" + step["product_smiles"]
                if step["reaction_smiles"] != expected:
                    raise ValueError(f"Reaction SMILES and saved structures differ at {route_id}/{step_id}")
                reaction = rdChemReactions.ReactionFromSmarts(expected, useSmiles=True)
                if reaction is None:
                    raise ValueError(f"Cannot draw {route_id}/{step_id}")
                image = figures / f"{route_id}_{step_id}.png"
                if image.exists():
                    raise ValueError(f"Duplicate route/step image: {image.name}")
                Draw.ReactionToImage(reaction, subImgSize=(450, 350)).save(str(image))
                add_image(image, kind="reaction_step", route_id=route_id, step_id=step_id,
                          reaction_smiles=expected, depends_on=step.get("depends_on", []),
                          note="Saved model structures; conditions and yields are separate evidence-linked captions.")
        if args.whole_route:
            ai_routes = [route for route in results.get("routes", []) if route.get("model_id") == "aizynthfinder"]
            if ai_routes:
                from aizynthfinder.reactiontree import ReactionTree

                route = ai_routes[0]
                raw_path = (run_dir / route["raw_path"]).resolve()
                if not raw_path.is_relative_to(run_dir):
                    raise ValueError("Raw route path escapes the run directory")
                tree = read_json(raw_path)[route["raw_tree_index"]]
                image = figures / f"{safe_id(route['route_id'])}_tree.png"
                ReactionTree.from_dict(tree).to_image().save(str(image))
                add_image(image, kind="retrosynthesis_tree", route_id=route["route_id"],
                          source=route["raw_path"], source_sha256=sha256(raw_path),
                          note="AiZynthFinder retrosynthesis tree; step images show forward reactions.")
            else:
                provenance["warnings"].append("No AiZynthFinder route exists for whole-route drawing")
        if not results.get("routes"):
            provenance["warnings"].append("Only the target was drawn; no saved synthesis route exists")
        provenance["status"] = "ok"
    except Exception as error:
        provenance["status"] = "failed_execution"
        provenance["reason"] = f"{type(error).__name__}: {error}"
        (figures / "traceback.txt").write_text(traceback.format_exc(), encoding="utf-8")
    provenance["ended_at"] = datetime.now(timezone.utc).isoformat()
    save_json(provenance_path, provenance)
    print(f"Structure drawing: {provenance['status']}; {len(provenance['images'])} images. See figures/provenance.json.")
    return 0 if provenance["status"] == "ok" else 3


if __name__ == "__main__":
    raise SystemExit(main())
