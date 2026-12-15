from pathlib import Path
import hashlib, json

REPO = Path(__file__).resolve().parents[5]
RUN = REPO / "runs" / "celecoxib-20261214-experiment01-askcos-local"
ANALYSIS = RUN / "analysis" / "experiment07"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


manifest = load(ANALYSIS / "experiment07_manifest.json")
manifest_checked = 0
for item in manifest["evidence"]:
    path = REPO / item["path"]
    assert path.is_file(), f"Experiment07 evidence missing: {item['path']}"
    assert path.stat().st_size == item["bytes"], f"Size changed: {item['path']}"
    assert sha(path) == item["sha256"], f"Hash changed: {item['path']}"
    manifest_checked += 1

bundle = load(RUN / "report_bundle.json")
assert bundle["ready_for_report"] is True
instruction_checked = 0
for item in bundle["instructions"]:
    path = REPO / item["path"]
    assert path.is_file(), f"Instruction missing: {item['path']}"
    assert sha(path) == item["sha256"], f"Instruction hash mismatch: {item['path']}"
    assert path.read_bytes().decode("utf-8") == item["content"], f"Instruction content differs: {item['path']}"
    instruction_checked += 1

evidence_checked = 0
for item in bundle["evidence"]:
    path = RUN / item["path"]
    assert path.is_file(), f"Bundle evidence missing: {item['path']}"
    assert sha(path) == item["sha256"], f"Bundle evidence hash mismatch: {item['path']}"
    assert path.read_bytes().decode("utf-8") == item["content"], f"Bundle content differs: {item['path']}"
    evidence_checked += 1

results = bundle["results"]
figures = results.get("supplementary_figures", [])
expected = set(results["supplementary_analyses"]["experiment07"]["figure_paths"])
figure_checked = 0
for item in figures:
    if item["path"] not in expected:
        continue
    path = RUN / item["path"]
    assert path.is_file(), f"Figure missing: {item['path']}"
    assert path.stat().st_size == item["bytes"]
    assert sha(path) == item["sha256"], f"Figure hash mismatch: {item['path']}"
    figure_checked += 1
assert figure_checked == len(expected), (figure_checked, len(expected))

parent_manifest = load(RUN / "manifest.json")
assert parent_manifest["experiment07_followup"]["manifest_sha256"] == sha(ANALYSIS / "experiment07_manifest.json")
yield_result = load(ANALYSIS / "experiment07_results.json")
assert yield_result["accepted_ai_yields"]["S01"] is None
assert yield_result["accepted_ai_yields"]["S02"] is None
docx_check = load(ANALYSIS / "verification" / "docx_smoke_experiment07_v2_check.json")
assert docx_check["status"] == "passed" and docx_check["body_11pt_verified"]
assert docx_check["final_report"] is False

result = {
    "status": "passed",
    "experiment07_manifest_files_checked": manifest_checked,
    "bundle_instruction_files_checked": instruction_checked,
    "bundle_text_evidence_checked": evidence_checked,
    "experiment07_figures_checked": figure_checked,
    "bundle_ready_for_report": True,
    "accepted_ai_yields_remain_null": True,
    "docx_smoke_valid_11pt_korean_table_image": True,
    "final_report_written": False,
    "solar_pro4_called": False,
}
out = RUN / "verification" / "experiment07_final_validation.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=True))
