#!/usr/bin/env python3
"""Record the user-resumed Discovery Studio GUI retry; never claims a render succeeded."""
from __future__ import annotations
import csv, hashlib, json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RUN = ROOT / "runs" / "celecoxib-20261214-experiment01-askcos-local"
AN = RUN / "analysis" / "experiment08"
RAW = AN / "raw" / "discovery_studio"
now = datetime.now().astimezone().isoformat(timespec="seconds")
files = [
    "analysis/experiment08/raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png",
    "analysis/experiment08/raw/discovery_studio/experiment08_ds_blank_graphics_retry.png",
]
evidence = []
for rel in files:
    p = RUN / rel
    evidence.append({"path": rel, "bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
record = {
    "recorded_local": now,
    "product": "BIOVIA Discovery Studio Visualizer 2025 Client",
    "version": "25.1.0.24284 (existing project record)",
    "status": "FAILED_RENDER_BLACK_GRAPHICS_VIEW",
    "steps_observed": [
        "The user accepted the existing setup prompt; the running process opened the Client.",
        "The existing celecoxib_route_structures_3d SDF document was active and displayed its six-molecule data table.",
        "The Graphics view was enabled and the Data Table view was toggled to expose the graphics pane.",
        "The graphics viewport remained black with no visible molecular geometry; fit-to-screen, atom annotation, distance measurement, and image export were not completed.",
    ],
    "interpretation": "A live Client and loaded SDF were confirmed, but no new Discovery Studio molecular visualization or analysis was produced. Existing Experiment06 Discovery Studio images remain the only successful DS figures; the new reaction-center figure remains RDKit-generated.",
    "evidence": evidence,
}
(AN / "discovery_studio_retry.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
res_path = AN / "experiment08_results.json"
res = json.loads(res_path.read_text(encoding="utf-8"))
ds = res["discovery_studio_and_geometry"]
ds["status"] = "PARTIAL_REUSE_WITH_RDKIT_ANNOTATION; DS_RETRY_FAILED_BLACK_GRAPHICS_VIEW"
ds["latest_gui_retry"] = record
# Preserve the older setup-dialog observation as a historical first attempt.
ds["prior_gui_attempt_history"] = "The first launch had shown Set Up Discovery Studio; after the user accepted it, the Client opened the existing SDF, but the graphics viewport rendered black."
res_path.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
status_path = AN / "model_status.csv"
with status_path.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f)); fields = list(rows[0].keys())
for row in rows:
    if row["analysis"].startswith("Discovery Studio"):
        row["status"] = "PARTIAL_REUSE_DS_RENDER_RETRY_FAILED"
        row["result_or_limitation"] = "Client opened existing six-structure SDF; Graphics view remained black; no new DS structure image, atom labels, fit, or measurements. Prior Experiment06 DS figures reused."
        row["evidence_paths"] = "../experiment06/figures/*.png; raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png; raw/discovery_studio/experiment08_ds_blank_graphics_retry.png"
with status_path.open("w", encoding="utf-8", newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");w.writeheader();w.writerows(rows)
report = AN / "EXPERIMENT08_REPORT.md"
addition = f"""

## Discovery Studio 재시도 기록 ({now})

사용자가 이전 설정 창을 승인한 뒤 Discovery Studio Visualizer Client가 실행되어 기존 `celecoxib_route_structures_3d` SDF 문서와 6개 구조의 데이터 표가 열려 있음을 확인했다. 그래픽 뷰를 활성화하고 데이터 표를 전환해 표시를 시도했으나, 그래픽 뷰포트가 검은 화면으로 남아 분자 구조가 렌더링되지 않았다. 따라서 화면 맞춤, 반응 중심 원자 표시, 거리 측정 및 새 DS 그림 내보내기는 완료하지 못했다. 이는 계산 결과가 아니며, RDKit 생성 그림과 구분한다.

- SDF가 열린 데이터 표 화면: `{files[0]}`
- DS 그래픽 뷰포트가 검게 표시된 화면: `{files[1]}`
- 각 캡처 SHA-256: `{evidence[0]['sha256']}`, `{evidence[1]['sha256']}`
- 기존 Experiment06 DS 이미지 3개는 계속 재사용한다. Experiment07의 RDKit 접근성 지표도 재실행하지 않았다.
"""
text = report.read_text(encoding="utf-8")
if "## Discovery Studio 재시도 기록" not in text:
    report.write_text(text.rstrip() + addition + "\n", encoding="utf-8")
log = AN / "logs" / "execution_notes.md"
log.parent.mkdir(parents=True, exist_ok=True)
log.write_text(log.read_text(encoding="utf-8") + f"\n\n## Discovery Studio retry ({now})\n\n- User confirmed the setup prompt; existing Client opened the six-entry route SDF.\n- Enabled Graphics view and attempted to expose the molecule view; viewport remained black. No fit, atom annotation, distance measurement, or DS export succeeded.\n- Evidence: `{files[0]}`, `{files[1]}`.\n- Status: `FAILED_RENDER_BLACK_GRAPHICS_VIEW`; no DS result claimed.\n", encoding="utf-8")
print(json.dumps({"status": record["status"], "evidence": evidence}, ensure_ascii=False, indent=2))
