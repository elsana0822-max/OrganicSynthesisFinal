#!/usr/bin/env python3
"""Offline OpenCode handoff and provenance collection; no API calls or installs.

Only the explicit `version` subcommand launches OpenCode, with --version and a
five-second timeout. Export JSON is preserved, not interpreted as proof of the
underlying model: current V1/V2 CLI docs do not promise a stable export schema.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from project import (ROOT, ValidationError, build_bundle, check_project,
                     contained_path, finite_tree, git_head, read_json, read_small,
                     resolve_run, sha256_bytes, utc_now, write_json)
from report_semantic_checks import REQUIRED_SEMANTIC_CHECKS

MAX_HANDOFF_BYTES = 8 * 1024 * 1024
MAX_EXPORT_BYTES = 8 * 1024 * 1024
MAX_FIGURE_BYTES = 10 * 1024 * 1024
FIGURE_SUFFIXES = {".png", ".svg", ".jpg", ".jpeg"}
DEFAULT_RUN = "runs/celecoxib-20261214-experiment01-askcos-local"


def json_bytes(value: dict) -> bytes:
    text = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    # Match Path.write_text/write_json newline translation so the integrated
    # run bundle and its immutable handoff are byte-identical on Windows too.
    if os.linesep != "\n":
        text = text.replace("\n", os.linesep)
    return text.encode("utf-8")


def validate_model_reference(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_./:#-]+", value):
        raise ValidationError("Use the actual provider/model entry from /models")
    if any(word in value.lower() for word in ("actual_provider", "your_provider", "placeholder")):
        raise ValidationError("Replace the placeholder with the actual /models entry")
    return value


def parse_version(value: str) -> str:
    value = value.strip()
    if value == "unverified":
        return value
    if not value or len(value) > 120 or "\n" in value or "\r" in value:
        raise ValidationError("Supply one line of actual opencode --version output")
    if not re.search(r"\b\d+\.\d+(?:\.\d+)?", value):
        raise ValidationError("OpenCode version must include a numeric version")
    return value


def probe_version(repo_root: Path = ROOT) -> dict:
    """Explicit local command only; never starts a session or selects a model."""
    try:
        try:
            result = subprocess.run(["opencode", "--version"], cwd=repo_root,
                                    capture_output=True, text=True, timeout=5, check=False)
        except FileNotFoundError:
            if os.name != "nt":
                raise
            # Windows deployments may expose only the npm PowerShell shim.
            # Invoke the fixed version command through PowerShell; no session or API call.
            result = subprocess.run(
                ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "opencode --version"],
                cwd=repo_root, capture_output=True, text=True, timeout=5, check=False)
    except FileNotFoundError:
        return {"status": "not_available", "model_called": False,
                "note": "OpenCode was not found here; no installation was attempted."}
    except subprocess.TimeoutExpired:
        return {"status": "timed_out", "model_called": False,
                "note": "Version command stopped after five seconds."}
    if result.returncode:
        return {"status": "command_failed", "returncode": result.returncode,
                "model_called": False}
    return {"status": "version_observed", "version": parse_version(result.stdout),
            "model_called": False,
            "note": "This describes the computer executing this command only."}


def file_record(path: Path, base: Path, limit: int = MAX_HANDOFF_BYTES) -> dict:
    path = contained_path(base, path, "input file", allow_absolute=True)
    data = read_small(path, limit)
    return {"path": path.relative_to(base.resolve()).as_posix(),
            "sha256": sha256_bytes(data), "bytes": len(data)}


def source_records(folder: Path, bundle: dict, repo_root: Path) -> list[dict]:
    paths = [folder / name for name in ("target.json", "config.json", "manifest.json", "results.json")]
    paths += [repo_root / item["path"] for item in bundle["instructions"]]
    paths += [repo_root / item["path"] for item in bundle.get("target_evidence", [])]
    paths += [folder / item["path"] for item in bundle.get("figure_manifests", [])]
    paths += [folder / item["path"] for item in bundle["evidence"]]
    return [file_record(path, repo_root) for path in sorted(set(paths))]


def figure_records(folder: Path) -> list[dict]:
    def is_report_figure(path: Path) -> bool:
        parts = path.relative_to(folder).parts
        if len(parts) >= 2 and parts[:2] == ("opencode", "current"):
            return False
        return ("figures" in {part.lower() for part in parts[:-1]}
                or (len(parts) >= 2 and parts[-2] == "experiment05"
                    and path.name.startswith("drfp_") and path.suffix.lower() == ".png"))
    paths = sorted(path for path in folder.rglob("*") if path.is_file()
                   and path.suffix.lower() in FIGURE_SUFFIXES and is_report_figure(path))
    if len(paths) > 100:
        raise ValidationError("More than 100 figures; select the report figures first")
    return [file_record(path, folder, MAX_FIGURE_BYTES) for path in paths]


def fenced(text: str, language: str = "") -> str:
    longest = max((len(match.group()) for match in re.finditer(r"`+", text)), default=2)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{text}\n{fence}\n"


def build_prompt(bundle: dict, manifest: dict, relative_folder: str,
                 repo_root: Path = ROOT) -> str:
    """Build a clean, current prompt whose controlling source is the embedded Skill."""
    if manifest["mode"] == "preparation_handoff":
        opening = f"""# Report preparation validation request

This is an offline preparation handoff, not a request to write the final report. First read and follow the current repository `skill/synthesis-report/SKILL.md` and every referenced document. Historical prompts, prior handoffs, and fixed version instructions are records only; they never replace or override the current Skill or bundle.

Check `report_coverage.missing`, `not_run` statuses, evidence paths, file formats, and hashes. Do not change an unrun experiment to success or infer missing results. In this mode do not call a model/API, install or download software, run chemistry models, or create final prose or DOCX.

The handoff-tool model field `{manifest['requested_model']}` and OpenCode `{manifest['opencode_version']}` are preparation metadata only. Neither selects or restricts the authoring model, proves active provider connectivity, nor verifies authorship.
"""
    else:
        opening = f"""# Model-independent report writing request

Write the Korean organic-synthesis course report from the latest verified evidence using the model selected by the user. Every model uses the same Skill, evidence, content checks, renderer, human review, and quality approval path. The professor's Solar Pro 4 requirement is assignment submission guidance only; it does not restrict this workflow. The handoff-tool model field `{manifest['requested_model']}` and OpenCode `{manifest['opencode_version']}` are preparation metadata only, not author identity. Record the actual session harness, provider, model, and observed settings; use `unverified` where a setting cannot be confirmed.

First read and follow the current repository `skill/synthesis-report/SKILL.md` and every referenced document. The current Skill and current report bundle are authoritative. Historical prompts, old handoff text, and statuses captured during earlier experiments are history only; they cannot override the current Skill or bundle. Run the Skill's ensure command before writing; it refreshes only changed writing instructions, not altered experiment sources.

Target `{manifest['target_id']}`, run `{manifest['run_id']}`. This is the sole active handoff at `runs/{manifest['run_id']}/opencode/current/`; do not search for or open any historical handoff or report. First verify the fixed request prompt, this handoff manifest, the root report bundle, canonical `report_facts.json`, `required_figures.json`, `report_outline.md`, and all bound source hashes. Any missing file or mismatch means stop with no fallback. Canonical facts are the single-value selection map derived from retained originals; initial and follow-up calculations remain separate. Use the exact headings from `report_outline.md`. The finalizer automatically inserts source-derived numerical tables, exact forward SMILES, primary literature citation and each required figure after its specified heading; do not substitute, omit, duplicate, or relabel figures. Do not rerun experiments or make model/API calls. Separate AI estimates, literature observations, embedded program references, chemical interpretation, failures, and missing values. Never invent numerical results, conditions, citations, or figures. `ready_for_report` is record coverage, not chemical validation.

Save the selected-model Markdown and any review/session records only under `report/staging/<session-id>/`. For an ordinary authoring request use `scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md` to deliver the actual DOCX and a PDF rendered from that same DOCX, not a certified final. Markdown is intermediate only. If PDF export is unavailable, deliver the verified DOCX returned with DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED, state the reason and that actual pages are unverified, and stop; never substitute Markdown or claim layout approval. Use `scripts/finalize_report.py` as the sole official release path; it independently verifies current handoff, content review, actual Word/LibreOffice rendering, page count, format, and output hashes. Never write to `report/final/` directly. Any failed integrity/content/page-limit gate blocks quality approval; the DOCX-only preview for PDF conversion unavailability is not an approval. For Celecoxib, verify auto-generated exhibits and retain chemical contradiction checks, correct molecule/step/atom mapping, distinct model outputs, and manual figure/mechanism review. Automated gates do not certify chemistry. The finalizer produces requested formats from one DOCX body, with both DOCX and PDF as default. The finalizer and content gate derive body excerpts, section locations, evidence paths and hashes, figure bindings, draft hashes, and numeric-record metadata from the actual draft and current bundle. Do not hand-edit those mechanical review fields. The content gate batches and categorizes findings; fix only actual body/content errors. A prose correction and rerender may be attempted once after the initial attempt. Mechanical/path/hash failures are system findings: do not change prose or review attestations to hide them; preserve the draft and diagnostics and stop. Course submission eligibility is assessed separately from quality approval.
"""

        # Keep the active model-facing prompt small. Full bundle JSON, Skill text,
        # source records, and images are already hash-bound as files in current;
        # duplicating them here consumed context without adding evidence.
        required_refs = "\n".join(
            f"- `{item['path']}`" for item in bundle.get("instructions", [])
        )
        target_refs = "\n".join(
            f"- `{item['path']}` (only when target is `{item['target_id']}`)"
            for item in bundle.get("target_evidence", [])
        ) or "- No target-specific evidence file is registered."
        return opening + f"""
## Read only the bounded authoring set

- `skill/synthesis-report/SKILL.md`
- `skill/synthesis-report/references/report-rules.md`
- `skill/synthesis-report/references/celecoxib-evidence.md` (only for this target)
- `runs/{manifest['run_id']}/opencode/current/report_facts.md`
- `runs/{manifest['run_id']}/opencode/current/report_outline.md`
- `runs/{manifest['run_id']}/opencode/current/required_figures.json`

Also read these current hash-bound instruction/reference files (the verifier checks their SHA-256):
{required_refs}
Target-specific references, when applicable:
{target_refs}

Use `report_facts.json` by querying only the section named in the facts index. Do not read or paste the complete run bundle, raw source corpus, all model logs, or every original output into the writing context. Open a linked original only to resolve a specific missing fact, discrepancy, calculation, or citation. The handoff verifier has already checked all bound paths and SHA-256 values; if a source changes afterward, stop and refresh current.

The prepared report outline contains the exact figure anchors. The renderer inserts every manifest figure and the finalizer assembles the data exhibits; author prose only, no tables, code blocks, reaction SMILES or image links and do not repeat figure paths, hashes, or captions as a technical appendix. Keep prose within the Skill's 15–18 page target and 20-page limit without omitting required chemistry, numerical results, or limitations.

On an API rate limit, context/resource limit, execution-environment failure, or code error, stop the report attempt and preserve the current draft/error. The Skill limits author-directed prose correction and rerender to one correction after the first attempt, but cannot control OpenCode's transport-layer retries or internal context compaction. Never retry indefinitely. Do not make an automatic API retry if the harness is rate-limited.
"""

    sections = [opening]
    current = repo_root / relative_folder
    if manifest["mode"] == "report_handoff":
        require_canonical = (repo_root.resolve() == ROOT.resolve()
                             and relative_folder.endswith("/opencode/current"))
        for filename, title, language in (
            ("report_facts.md", "Canonical report facts (read before drafting)", "markdown"),
            ("report_outline.md", "Required report outline (use exact headings)", "markdown"),
            ("required_figures.json", "Required figure manifest (all must appear in the rendered DOCX)", "json"),
        ):
            file = current / filename
            if not file.is_file():
                if require_canonical:
                    raise ValidationError(f"Canonical report authoring material is missing: {file}")
                continue
            sections.extend([f"## {title}\n", fenced(file.read_text(encoding="utf-8"), language)])
    sections.extend(["## Bound input files and source paths\n",
                fenced(json.dumps(manifest["source_files"], ensure_ascii=False, indent=2), "json"),
                "## Verified report figure inventory\n",
                fenced(json.dumps(manifest["figures"], ensure_ascii=False, indent=2), "json")])
    for instruction in bundle["instructions"]:
        sections.extend([
            f"## Current required instruction: {instruction['path']}\n",
            f"SHA-256: `{instruction['sha256']}`\n",
            fenced(instruction["content"], "markdown"),
        ])
    for item in bundle.get("target_evidence", []):
        sections.extend([
            f"## Target-specific evidence for `{item['target_id']}`: {item['path']}\n",
            f"SHA-256: `{item['sha256']}`\n",
            "Apply this material only when the selected target ID matches. Confirm claims against linked source records; do not carry any fact or number over to another target.\n",
            fenced(item["content"], "markdown"),
        ])
    payload = {key: value for key, value in bundle.items() if key != "instructions"}
    sections.extend([
        "## Current run results and linked source evidence\n",
        fenced(json.dumps(payload, ensure_ascii=False, indent=2), "json"),
    ])
    return "\n".join(sections)

def prepare_handoff(run_dir: str | Path, attempt: str, model: str,
                    opencode_version: str, repo_root: Path = ROOT, mode: str = "auto", reuse_existing_figures: bool = False) -> Path:
    repo_root = repo_root.resolve()
    folder = resolve_run(run_dir, repo_root)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", attempt):
        raise ValidationError("attempt: use 1–80 letters, numbers, underscores or hyphens")
    if model == "unselected":
        # Fixed authoring materials must not require a model choice at preparation time.
        pass
    else:
        model = validate_model_reference(model)
    version = parse_version(opencode_version)
    if (attempt == "current" and mode in {"auto", "report"}
            and repo_root.resolve() == ROOT.resolve()
            and Path(run_dir).name == DEFAULT_RUN.split("/")[-1]):
        from build_report_authoring_materials import ensure_report_figures
        if not reuse_existing_figures:
            ensure_report_figures(repo_root)
    check_project(repo_root)
    bundle = build_bundle(folder, repo_root)
    if mode not in {"auto", "preparation", "report"}:
        raise ValidationError("mode must be auto, preparation, or report")
    if mode == "report" and not bundle["ready_for_report"]:
        raise ValidationError("Evidence is not ready: not_run stages or missing per-step/model results or limitations. Check report_coverage.missing and use preparation mode.")
    report_mode = mode == "report" or (mode == "auto" and bundle["ready_for_report"])
    parent = contained_path(folder, "opencode", "OpenCode output")
    output = contained_path(parent, attempt, "attempt")
    if output.exists():
        raise ValidationError(f"Handoff already exists; use a new attempt: {output}")
    # Only the fixed active entry point owns the canonical run bundle. Creating
    # an archival/test attempt must not invalidate current or mutate the
    # source used by the official selector.
    if attempt == "current":
        write_json(folder / "report_bundle.json", bundle)
    manifest = {
        "schema_version": 1, "created_utc": utc_now(),
        "mode": "report_handoff" if report_mode else "preparation_handoff",
        "run_id": bundle["run_id"], "target_id": bundle["target"]["target_id"],
        "source_commit": git_head(repo_root), "requested_model": model,
        "opencode_version": version,
        "version_source": "not_available_at_preparation" if version == "unverified" else "user_supplied_command_output",
        "source_files": source_records(folder, bundle, repo_root),
        "figures": figure_records(folder),
        "model_called": False, "authorship_verified": False, "submission_ready": False,
    }
    parent.mkdir(exist_ok=True)
    output.mkdir()
    if (attempt == "current" and report_mode and repo_root.resolve() == ROOT.resolve()
            and folder.name == DEFAULT_RUN.split("/")[-1]):
        from build_report_authoring_materials import build as build_authoring_materials
        manifest["authoring_materials"] = build_authoring_materials(repo_root, output)
    relative_folder = output.relative_to(repo_root).as_posix()
    prompt_data = build_prompt(bundle, manifest, relative_folder, repo_root).encode("utf-8")
    bundle_data = json_bytes(bundle)
    if max(len(prompt_data), len(bundle_data)) > MAX_HANDOFF_BYTES:
        raise ValidationError("Handoff exceeds 8 MiB; curate the referenced evidence first")
    manifest["artifacts"] = {
        "prompt.md": sha256_bytes(prompt_data),
        "report_bundle.json": sha256_bytes(bundle_data),
    }
    for name in ("report_facts.json", "report_facts.md", "required_figures.json", "report_outline.md"):
        if (output / name).is_file():
            manifest["artifacts"][name] = sha256_bytes((output / name).read_bytes())
    for image in sorted((output / "figures").glob("*.png")):
        manifest["artifacts"][f"figures/{image.name}"] = sha256_bytes(image.read_bytes())
    (output / "prompt.md").write_bytes(prompt_data)
    (output / "report_bundle.json").write_bytes(bundle_data)
    write_json(output / "handoff_manifest.json", manifest)
    semantic_ids = REQUIRED_SEMANTIC_CHECKS
    write_json(output / "author_review.template.json", {
        "schema_version": 3, "review_status": "pending",
        "draft_path": "report/staging/<session-id>/report.md", "draft_sha256": None,
        "session_id": None, "observed_provider_id": "unverified", "observed_model_id": "unverified",
        "model_identity_source": None, "writer_message_ids": [],
        "skill_read_evidence": None, "report_write_evidence": None,
        "authorship_verified": False,
        "course_submission_eligibility": "NOT_ASSESSED_BY_QUALITY_GATE",
        "visual_review": {"status": "PENDING", "all_pages_inspected": False,
                          "reviewer_id": None, "method": None,
                          "clipping_checked": False, "captions_checked": False,
                          "notes": None},
        "content_review": {
            "report_path": "report.md",
            "criteria": [
                {"id": "structure_mechanism", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "conditions", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "yields_drfp", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "mopac", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "epi_ds_rdkit", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "synthesis_integration", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
                {"id": "references_scope", "status": "PENDING", "report_location": None, "body_excerpt": None, "evidence_paths": [], "numeric_check": {"status": "PENDING", "method": None, "notes": None}, "figure_refs": [], "figure_paths": [], "reviewer_notes": None},
            ],
        },
        "semantic_review": {
            "schema_version": 1, "target_id": bundle["target"]["target_id"],
            "checks": [{"id": check_id, "status": "PENDING", "manually_verified": False,
                        "reviewer_id": None, "review_method": None, "report_excerpt": None,
                        "evidence_paths": [], "reviewer_notes": None,
                        **({"visual_inspection": {"reviewer_id": None, "figure_path": None,
                                                   "caption_excerpt": None,
                                                   "axes_checked": False, "legend_checked": False,
                                                   "caption_checked": False}}
                           if check_id == "figure_axis_caption_review" else
                           {"visual_inspection": {"reviewer_id": None, "figure_paths": [],
                                                   "axes_checked": False, "legend_checked": False,
                                                   "captions_checked": False}}
                           if check_id == "drfp_visual_review" else {})}
                       for check_id in semantic_ids],
        },
        "note": "A reviewer must inspect actual OpenCode message/model metadata, Skill reads and report writes. A model self-claim is not evidence. The content gate cross-checks row-local chemistry/evidence relationships and actual report excerpts; manual mechanism and figure-semantic review remain required.",
    })
    return output


def check_handoff(handoff_dir: str | Path, repo_root: Path = ROOT) -> tuple[Path, Path, dict]:
    repo_root = repo_root.resolve()
    output = contained_path(repo_root, handoff_dir, "handoff directory", allow_absolute=True)
    if output.parent.name != "opencode":
        raise ValidationError("Use runs/<run>/opencode/<attempt> as handoff directory")
    folder = resolve_run(output.parent.parent, repo_root)
    manifest = read_json(output / "handoff_manifest.json")
    if manifest.get("schema_version") != 1 or manifest.get("mode") not in {"report_handoff", "preparation_handoff"}:
        raise ValidationError("Unrecognized handoff manifest")
    for name in manifest.get("artifacts", {}):
        data = read_small(output / name, MAX_HANDOFF_BYTES)
        if sha256_bytes(data) != manifest.get("artifacts", {}).get(name):
            raise ValidationError(f"Handoff artifact changed or is missing: {name}; create a new attempt")
    for name in ("prompt.md", "report_bundle.json"):
        if name not in manifest.get("artifacts", {}):
            raise ValidationError(f"Handoff manifest does not bind required artifact: {name}")
    current = build_bundle(folder, repo_root)
    if source_records(folder, current, repo_root) != manifest["source_files"]:
        raise ValidationError("Inputs/instructions/evidence changed after preparation; create a new attempt")
    saved = json.loads(read_small(output / "report_bundle.json", MAX_HANDOFF_BYTES).decode("utf-8"))
    if not isinstance(saved, dict):
        raise ValidationError("Saved report bundle must be an object")
    for key in ("target", "config", "manifest", "results", "instructions",
                "target_evidence", "evidence", "figures", "figure_manifests",
                "ready_for_report", "report_coverage"):
        if saved.get(key) != current.get(key):
            raise ValidationError(f"Report bundle changed after preparation ({key}); create a new attempt")
    if manifest["mode"] == "report_handoff" and not current["ready_for_report"]:
        raise ValidationError("Evidence is no longer report-ready; check not_run stages and report_coverage.missing")
    if figure_records(folder) != manifest["figures"]:
        raise ValidationError("Figures changed after preparation; create a new attempt")
    return output, folder, manifest


def select_latest_verified_handoff(run_dir: str | Path = DEFAULT_RUN,
                                   repo_root: Path = ROOT) -> dict:
    """Select only the fixed active current handoff; never scan/fallback."""
    repo_root = repo_root.resolve()
    folder = resolve_run(run_dir, repo_root)
    output = contained_path(folder, "opencode/current", "current report handoff")
    if not output.is_dir():
        raise ValidationError("The fixed opencode/current handoff is missing; fallback is disabled")
    output, _, manifest = check_handoff(output, repo_root)
    if output.name != "current" or manifest.get("mode") != "report_handoff":
        raise ValidationError("The fixed current handoff is not a verified report handoff")
    request = repo_root / "prompts/REPORT_IN_OPEN_CODE.md"
    request_record = manifest.get("request_prompt", {})
    if request_record.get("path") != "prompts/REPORT_IN_OPEN_CODE.md" or not request.is_file():
        raise ValidationError("Fixed report request prompt is missing or not bound")
    if sha256_bytes(read_small(request)) != request_record.get("sha256"):
        raise ValidationError("Fixed report request prompt hash mismatch; fallback is disabled")
    profile = read_json(output / "runtime_profile.json")
    if profile.get("request_prompt_sha256") != request_record["sha256"]:
        raise ValidationError("Runtime profile is not bound to the fixed request prompt")
    root_bundle = read_small(folder / "report_bundle.json", MAX_HANDOFF_BYTES)
    active_bundle = read_small(output / "report_bundle.json", MAX_HANDOFF_BYTES)
    if root_bundle != active_bundle:
        raise ValidationError("Root and current handoff bundles differ")
    if manifest["mode"] == "report_handoff" and folder.name == DEFAULT_RUN.split("/")[-1]:
        facts_path = output / "report_facts.json"
        figure_manifest_path = output / "required_figures.json"
        outline_path = output / "report_outline.md"
        for required in (facts_path, output / "report_facts.md", figure_manifest_path, outline_path):
            if not required.is_file():
                raise ValidationError(f"Canonical report authoring material is missing: {required.name}")
        facts = read_json(facts_path)
        for item in facts.get("source_records", {}).values():
            source = repo_root / item["path"]
            if not source.is_file() or sha256_bytes(read_small(source)) != item["sha256"]:
                raise ValidationError(f"Canonical report fact source changed: {item.get('path')}")
        figure_manifest = read_json(figure_manifest_path)
        figures = figure_manifest.get("figures", [])
        if figure_manifest.get("required_count") != len(figures) or len(figures) < 10:
            raise ValidationError("Current required figure manifest is incomplete")
        bundle_figures = {x["path"]: x for x in read_json(output / "report_bundle.json").get("figures", [])}
        for item in figures:
            asset = output / item["path"]
            if not asset.is_file() or sha256_bytes(read_small(asset, MAX_FIGURE_BYTES)) != item["sha256"]:
                raise ValidationError(f"Current required figure asset is missing or corrupt: {item['id']}")
            source_rel = Path(item["source_path"]).as_posix()
            prefix = f"runs/{manifest['run_id']}/"
            bundle_rel = source_rel[len(prefix):] if source_rel.startswith(prefix) else None
            bound = bundle_figures.get(bundle_rel) if bundle_rel else None
            source = repo_root / source_rel
            if (not source.is_file() or sha256_bytes(read_small(source, MAX_FIGURE_BYTES)) != item["source_sha256"]
                    or not bound or bound.get("sha256") != item["source_sha256"]):
                raise ValidationError(f"Required figure source is not hash-bound to the root bundle: {item['id']}")
    return {
        "status": "selected_current_verified", "version": None,
        "path": output.relative_to(repo_root).as_posix(), "mode": manifest["mode"],
        "manifest_sha256": sha256_bytes(read_small(output / "handoff_manifest.json")),
        "bundle_sha256": manifest["artifacts"]["report_bundle.json"],
        "request_prompt_sha256": request_record["sha256"],
        "instruction_hashes": [{"path": item["path"], "sha256": item["sha256"]}
                                for item in read_json(output / "report_bundle.json")["instructions"]],
        "model_called": False,
    }


def collect_record(handoff_dir: str | Path, session_export: str | Path,
                   repo_root: Path = ROOT) -> Path:
    """Bind unchanged inputs, report and opaque JSON export, without author claims."""
    output, folder, manifest = check_handoff(handoff_dir, repo_root)
    if manifest["mode"] != "report_handoff":
        raise ValidationError("Preparation handoff cannot collect final report provenance")
    if (output / "provenance.json").exists():
        raise ValidationError("Provenance exists; refusing to overwrite it")
    export_path = contained_path(repo_root.resolve(), session_export,
                                 "session export", allow_absolute=True)
    if not export_path.is_relative_to(folder) or export_path.suffix.lower() != ".json":
        raise ValidationError("Save the session export as JSON inside this run folder first")
    export_data = read_small(export_path, MAX_EXPORT_BYTES)
    try:
        exported = json.loads(export_data.decode("utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationError("Session export must be valid UTF-8 JSON, not terminal commentary") from exc
    if not isinstance(exported, dict) or not exported:
        raise ValidationError("Session export must be a nonempty JSON object")
    finite_tree(exported)
    report_data = read_small(output / "report.md")
    if not report_data.decode("utf-8-sig").strip():
        raise ValidationError("report.md is empty")
    provenance = {
        "schema_version": 1, "created_utc": utc_now(), "harness": "opencode",
        "run_id": manifest["run_id"], "requested_model": manifest["requested_model"],
        "opencode_version": manifest["opencode_version"],
        "handoff_manifest_sha256": sha256_bytes(read_small(output / "handoff_manifest.json")),
        "prompt_sha256": manifest["artifacts"]["prompt.md"],
        "report_bundle_sha256": manifest["artifacts"]["report_bundle.json"],
        "session_export": file_record(export_path, repo_root.resolve(), MAX_EXPORT_BYTES),
        "report": file_record(output / "report.md", repo_root.resolve()),
        "authorship_status": "unverified_requires_export_review",
        "actual_model": None, "authorship_verified": False,
        "page_count_verified": False, "submission_ready": False,
        "note": "Hashes bind saved files only. No stable V1/V2 export schema is assumed. Review actual assistant-message model metadata, Skill-read events and report-writing events; this collector never promotes a self-claim or selected-model string to verified authorship.",
    }
    write_json(output / "provenance.json", provenance)
    return output / "provenance.json"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="Offline preparation file checks")
    commands.add_parser("version", help="Run installed opencode --version only (5s limit)")
    select = commands.add_parser("verify-current", help="Verify only fixed current; never scan or fall back")
    select.add_argument("--run-dir", default=DEFAULT_RUN,
                        help=f"Integrated run (default: {DEFAULT_RUN})")
    prepare = commands.add_parser("prepare", help="Create immutable report handoff; no model call")
    prepare.add_argument("--run-dir", required=True)
    prepare.add_argument("--attempt", required=True)
    prepare.add_argument("--model", default="unselected",
                         help="Optional preparation metadata only; the author model is chosen in the actual writing session")
    prepare.add_argument("--opencode-version", required=True)
    prepare.add_argument("--mode", choices=("auto", "preparation", "report"), default="auto",
                         help="auto uses preparation mode for not_run stages or missing step/model evidence")
    record = commands.add_parser("record", help="Collect export/report hashes; does not certify authorship")
    record.add_argument("--handoff-dir", required=True)
    record.add_argument("--session-export", required=True, help="Saved JSON path within the same run")
    args = parser.parse_args(argv)
    try:
        if args.command == "version":
            result = probe_version()
        elif args.command == "check":
            result = check_project()
        elif args.command == "verify-current":
            result = select_latest_verified_handoff(args.run_dir)
        elif args.command == "prepare":
            if args.attempt != "current":
                raise ValidationError("Official report preparation uses only attempt 'current'; use current_report_handoff.py")
            output = prepare_handoff(args.run_dir, args.attempt, args.model, args.opencode_version,
                                     mode=args.mode)
            result = {"status": "handoff_prepared", "directory": output.relative_to(ROOT).as_posix(),
                      "mode": read_json(output / "handoff_manifest.json")["mode"],
                      "model_called": False, "authorship_verified": False}
        else:
            output = collect_record(args.handoff_dir, args.session_export)
            result = {"status": "evidence_recorded", "file": output.relative_to(ROOT).as_posix(),
                      "authorship_verified": False, "submission_ready": False}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, UnicodeError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

