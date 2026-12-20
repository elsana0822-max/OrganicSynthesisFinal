"""Ordinary report authoring: prepare a fixed workspace, then build and verify.
No model calls, experiment reruns, manual hash entry or final publication.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from project import ROOT, ValidationError, read_json
from start_report import check_checkout, prepare_authoring
from finalize_report import preview_draft, verify_preview, select_latest_verified_handoff

WORK = "report/staging/authoring"
STATUS = "READY_TO_AUTHOR_NOT_FINAL_REPORT"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def prepare(root: Path = ROOT) -> dict:
    work = root / WORK
    if work.exists():
        raise ValidationError("Authoring workspace already exists. Preserve it; use its successful receipt in this session or start a fresh clone.")
    state = prepare_authoring(root)
    if state.get("status") != STATUS or (state.get("data_tables"), state.get("required_figures"),
                                        state.get("source_fact_cards")) != (14, 10, 21):
        raise ValidationError("Report preparation did not pass")
    if len(state.get("cards", [])) != 21:
        raise ValidationError("Prepared fact cards are incomplete")
    work.mkdir(parents=True, exist_ok=False)
    cards = work / "authoring_cards.json"
    write_json(cards, state["cards"])
    receipt = {k: v for k, v in state.items() if k != "cards"}
    receipt.update({"schema_version": 1, "draft_path": WORK + "/report.md",
                    "authoring_cards_path": WORK + "/authoring_cards.json",
                    "authoring_cards_sha256": digest(cards)})
    write_json(work / "run_source.json", receipt)
    return {**receipt, "receipt_path": str((work / "run_source.json").resolve()),
            "draft_path": str((work / "report.md").resolve()),
            "authoring_cards_path": str(cards.resolve())}


def build(root: Path = ROOT) -> dict:
    work = root / WORK
    # A failed or incomplete rebuild must not leave a stale delivery pointer.
    # Successful previews themselves are never deleted.
    delivery_path = work / "delivery_files.json"
    review_path = work / "over_limit_review_files.json"
    for pointer in (delivery_path, review_path):
        if pointer.exists():
            pointer.unlink()
    receipt_path = work / "run_source.json"
    if not receipt_path.is_file():
        raise ValidationError("Missing run_source.json: run report_pipeline.py prepare before writing")
    receipt = read_json(receipt_path)
    if receipt.get("schema_version") != 1 or receipt.get("status") != STATUS:
        raise ValidationError("Invalid preparation receipt")
    if Path(receipt["checkout_dir"]).resolve() != root.resolve():
        raise ValidationError("Preparation receipt belongs to another checkout")
    if receipt.get("head_sha") != check_checkout(root):
        raise ValidationError("Checkout changed since report preparation")
    selected = select_latest_verified_handoff(repo_root=root)
    if (selected.get("status") != "selected_current_verified"
            or selected["bundle_sha256"] != receipt.get("bundle_sha256")
            or selected["path"] != receipt.get("current_path")):
        raise ValidationError("Current handoff differs from preparation receipt")
    cards = work / "authoring_cards.json"
    if (receipt.get("authoring_cards_path") != WORK + "/authoring_cards.json"
            or not cards.is_file() or digest(cards) != receipt.get("authoring_cards_sha256")):
        raise ValidationError("Prepared fact cards missing or changed")
    draft = work / "report.md"
    if receipt.get("draft_path") != WORK + "/report.md" or not draft.is_file() or draft.is_symlink():
        raise ValidationError("Save the new authored report.md at the prepared draft path")
    # Existing gates perform assembly, original-data validation, page/layout
    # checks and exact-file delivery verification. No fallback generator.
    preview = preview_draft(draft)
    docx = root / preview["docx_path"]
    audit = verify_preview(docx)
    over_limit = audit.get("status") == "OVER_LIMIT_REVIEW_ONLY"
    if (audit.get("status") not in ("PASS_DELIVERY_ASSETS_ONLY", "OVER_LIMIT_REVIEW_ONLY")
            or (audit.get("data_tables"), audit.get("embedded_images"),
                audit.get("source_fact_cards")) != (14, 10, 21)
            or audit.get("source_fact_cards_verified") is not True
            or audit.get("docx_path") != preview["docx_path"]
            or digest(docx) != audit.get("docx_sha256")):
        raise ValidationError("Exact DOCX delivery verification did not pass")
    pdf = root / audit["pdf_path"] if audit.get("pdf_path") else None
    if pdf is not None and digest(pdf) != audit.get("pdf_sha256"):
        raise ValidationError("Exact PDF delivery verification did not pass")
    files = [{"path": str(docx.resolve()), "sha256": audit["docx_sha256"]}]
    if pdf is not None:
        files.append({"path": str(pdf.resolve()), "sha256": audit["pdf_sha256"]})
    if over_limit:
        counts = audit.get("renderer_checks") or []
        if (audit.get("page_limit_met") is not False or audit.get("page_count_verified") is not True
                or pdf is None or not counts or not any(x["pages"] > 20 for x in counts)):
            raise ValidationError("Invalid over-limit review")
        attempts = sum(1 for p in (work / "previews").iterdir() if p.is_dir())
        if attempts < 3:
            stage = "REVISE_PAGE_LIMIT_ONCE" if attempts == 1 else "REVISE_PAGE_LIMIT_FINAL"
            focus = ("remove repeated table/card values and cross-section prose" if attempts == 1 else
                     "review remaining redundant paragraphs and section allocation; preserve every essential interpretation")
            raise ValidationError(f"{stage}: actual renderer counts {counts}; {focus}, then build again (adjustment {attempts}/2; no arbitrary deletion)")
        # This is not a successful submission or a normal delivery pointer.
        write_json(review_path, {"status": "OVER_LIMIT_REVIEW_ONLY", "head_sha": receipt["head_sha"],
                                 "draft_sha256": digest(draft), "files": files, "page_limit_met": False,
                                 "renderer_checks": counts, "publish_allowed": False})
        return {**audit, "review_files": files, "review_receipt_path": str(review_path.resolve()),
                "delivery_files": [], "submission_eligible": False}
    # Stable, machine-written selection for the agent/file delivery. This is
    # not an extra approval, and does not replace verify-preview.
    write_json(delivery_path, {"status": audit["status"], "head_sha": receipt["head_sha"],
                              "draft_sha256": digest(draft), "files": files,
                              "page_count_verified": audit.get("page_count_verified"),
                              "pages": audit.get("pages"),
                              "pdf_unavailable_reason": audit.get("pdf_unavailable_reason")})
    return {"delivery_files": files, "delivery_receipt_path": str(delivery_path.resolve()),
            **audit, "docx_path": str(docx.resolve()),
            "pdf_path": str(pdf.resolve()) if pdf else None,
            "delivery_audit_path": str((docx.parent / "delivery_audit.json").resolve()),
            "preview_content_path": str((docx.parent / "preview_content.json").resolve()),
            "preview_proof_path": str((docx.parent / "preview_proof.json").resolve()),
            "author_prose_check_path": str((docx.parent / "author_prose_check.json").resolve())}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "build"))
    args = parser.parse_args(argv)
    try:
        if Path.cwd().resolve() != ROOT.resolve():
            raise ValidationError("Run from the fresh checkout root")
        result = prepare() if args.command == "prepare" else build()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        print("Do not deliver an independently converted DOCX/PDF or resize exhibits. Resolve only the actual blocker; attach only current build receipt files, never unlisted files.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
