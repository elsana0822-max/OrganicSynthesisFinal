#!/usr/bin/env python3
"""Render the saved two-step Celecoxib route as a report-ready 2D figure.

This is a depiction of the validated route SMILES already in results.json; it
does not infer or run a chemical model. Run from any directory:
    python scripts/draw_full_route.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import Draw

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local"
RESULTS = RUN / "results.json"
OUT = RUN / "analysis/experiment08/figures/celecoxib_full_two_step_route.png"
FIGURE_MANIFEST = RUN / "analysis/experiment08/figure_manifest.json"
ROUTE_ID = "AIz-R01-LITEXP"
EXPECTED_STEPS = ("AIZ-R01-S01", "AIZ-R01-S02")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = ([r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"]
                  if bold else [r"C:\Windows\Fonts\arial.ttf"])
    for candidate in candidates:
        if Path(candidate).is_file():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def molecule(smiles: str, width: int, height: int) -> Image.Image:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Invalid saved SMILES: {smiles}")
    return Draw.MolToImage(mol, size=(width, height), kekulize=True,
                           wedgeBonds=True, fitImage=True, options=None).convert("RGB")


def centered_text(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], text: str,
                  face, fill=(25, 35, 48)) -> None:
    x0, y0, x1, y1 = box
    bounds = draw.textbbox((0, 0), text, font=face)
    draw.text((x0 + (x1 - x0 - (bounds[2] - bounds[0])) / 2,
               y0 + (y1 - y0 - (bounds[3] - bounds[1])) / 2),
              text, font=face, fill=fill)


def paste_mol(canvas: Image.Image, smiles: str, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    picture = molecule(smiles, x1 - x0, y1 - y0)
    canvas.paste(picture, (x0, y0))


def draw_arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int]) -> None:
    draw.line((start, end), fill=(37, 55, 74), width=5)
    x, y = end
    draw.polygon([(x, y), (x - 20, y - 12), (x - 20, y + 12)], fill=(37, 55, 74))


def main() -> None:
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    if data.get("target_id") != "celecoxib":
        raise ValueError("Saved results target is not Celecoxib")
    route = next((r for r in data["routes"] if r["route_id"] == ROUTE_ID), None)
    if route is None:
        raise ValueError(f"Missing selected route: {ROUTE_ID}")
    steps = route["steps"]
    if tuple(s["step_id"] for s in steps) != EXPECTED_STEPS:
        raise ValueError("Selected route step IDs/order changed; inspect source before rendering")
    if any(not s.get("reaction_smiles") for s in steps):
        raise ValueError("A selected step lacks its saved reaction SMILES")

    # Validate source reactants/products, including the explicitly separate HCl
    # component in the literature salt input. Never infer structures from labels.
    for step in steps:
        lhs, rhs = step["reaction_smiles"].split(">>")
        for smi in lhs.split(".") + rhs.split("."):
            if Chem.MolFromSmiles(smi) is None:
                raise ValueError(f"Invalid component in {step['step_id']}: {smi}")
    target = Chem.MolFromSmiles(data["target_smiles"])
    reported_product = Chem.MolFromSmiles(steps[-1]["product_smiles"])
    if target is None or reported_product is None or Chem.MolToInchiKey(target) != Chem.MolToInchiKey(reported_product):
        raise ValueError("Final saved product does not match the saved target structure")

    width, height = 3000, 1740
    canvas = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(canvas)
    title = font(52, True)
    section = font(37, True)
    label = font(28)
    foot = font(23)
    draw.text((90, 45), "Celecoxib: two-step synthesis route", font=title, fill=(20, 37, 58))
    draw.text((95, 118), "Structures are rendered from the saved, validated forward reaction SMILES", font=label, fill=(80, 91, 104))

    # Step 1 row: acetophenone + ethyl trifluoroacetate -> beta-diketone.
    draw.text((90, 220), "Step 1 · AIZ-R01-S01 · literature expansion (not an AiZynthFinder prediction)", font=section, fill=(20, 37, 58))
    ytop, ybottom = 290, 670
    boxes1 = [(80, ytop, 620, ybottom), (680, ytop, 1220, ybottom), (1760, ytop, 2870, ybottom)]
    paste_mol(canvas, steps[0]["reactants"][0], boxes1[0])
    paste_mol(canvas, steps[0]["reactants"][1], boxes1[1])
    paste_mol(canvas, steps[0]["product_smiles"], boxes1[2])
    centered_text(draw, (620, 400, 680, 510), "+", section)
    draw_arrow(draw, (1250, 515), (1710, 515))
    centered_text(draw, (1280, 365, 1680, 405), "NaOEt (1.4 equiv.)", label)
    centered_text(draw, (1280, 405, 1680, 445), "absolute EtOH", label)
    centered_text(draw, (1280, 445, 1680, 485), "25 °C · 3 h", label)
    centered_text(draw, (80, 670, 620, 735), "4-methylacetophenone", label)
    centered_text(draw, (680, 670, 1220, 735), "ethyl trifluoroacetate", label)
    centered_text(draw, (1760, 670, 2870, 735), "β-diketone intermediate", label)

    # Step 2 row: show neutral hydrazine and hydrogen chloride together as the
    # hydrochloride input, faithful to the saved disconnected-component SMILES.
    draw.text((90, 830), "Step 2 · AIZ-R01-S02 · AiZynthFinder R01, literature-matched", font=section, fill=(20, 37, 58))
    ytop, ybottom = 900, 1320
    boxes2 = [(80, ytop, 660, ybottom), (760, ytop, 1530, ybottom), (2070, ytop, 2880, ybottom)]
    paste_mol(canvas, steps[1]["reactants"][0], boxes2[0])
    salt_smiles = ".".join(steps[1]["reactants"][1:])
    paste_mol(canvas, salt_smiles, boxes2[1])
    paste_mol(canvas, steps[1]["product_smiles"], boxes2[2])
    centered_text(draw, (660, 1050, 760, 1160), "+", section)
    draw_arrow(draw, (1560, 1205), (2015, 1205))
    centered_text(draw, (1585, 1010, 1985, 1055), "absolute EtOH", label)
    centered_text(draw, (1585, 1060, 1985, 1105), "80 °C · 17 h", label)
    centered_text(draw, (1585, 1110, 1985, 1155), "0.08 M", label)
    centered_text(draw, (80, 1320, 660, 1380), "β-diketone intermediate", label)
    centered_text(draw, (760, 1320, 1530, 1380), "4-sulfamidophenylhydrazine hydrochloride", label)
    centered_text(draw, (2070, 1320, 2880, 1380), "Celecoxib", label)

    draw.line((90, 1460, 2910, 1460), fill=(208, 216, 225), width=2)
    draw.text((95, 1480), "S01 is literature-based route completion; S02 is the AiZynthFinder R01 disconnection matched to literature.", font=foot, fill=(55, 66, 77))
    draw.text((95, 1520), "Reported isolated literature yields: 100% (S01), 90% (S02). Accepted AI yield estimates: not available (null).", font=foot, fill=(55, 66, 77))
    draw.text((95, 1560), "The hydrochloride is shown as neutral hydrazine plus [ClH], exactly as represented by the saved reaction input.", font=foot, fill=(55, 66, 77))
    draw.text((95, 1600), "Conditions are literature values, not AI recommendations. See the bundle for separate ASKCOS/Parrot candidates and source evidence.", font=foot, fill=(55, 66, 77))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT, format="PNG", dpi=(300, 300), optimize=True)
    manifest = {
        "schema_version": 1,
        "figure_id": "celecoxib_full_two_step_route",
        "route_id": ROUTE_ID,
        "source_results": RESULTS.relative_to(ROOT).as_posix(),
        "source_results_sha256": sha256(RESULTS),
        "source_steps": [{"step_id": s["step_id"], "source_type": s["source_type"],
                          "reaction_smiles": s["reaction_smiles"]} for s in steps],
        "script": Path(__file__).relative_to(ROOT).as_posix(),
        "script_sha256": sha256(Path(__file__)),
        "figure": OUT.relative_to(ROOT).as_posix(),
        "figure_sha256": sha256(OUT),
        "pixels": {"width": width, "height": height},
        "dpi": 300,
        "target_inchikey": Chem.MolToInchiKey(target),
        "figure_type": "RDKit 2D reaction scheme; derived from saved route SMILES",
    }
    FIGURE_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"figure": manifest["figure"], "sha256": manifest["figure_sha256"],
                      "pixels": manifest["pixels"], "steps": EXPECTED_STEPS}, ensure_ascii=False))


if __name__ == "__main__":
    main()
