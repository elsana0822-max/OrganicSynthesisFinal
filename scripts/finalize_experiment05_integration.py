from pathlib import Path
import json,hashlib
repo=Path(r"C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal"); run=repo/'runs'/'celecoxib-20261214-experiment01-askcos-local'; out=run/'analysis'/'experiment05'
# Record decisions made against Experiment04 approval gates without rewriting the historical queue.
decisions={'format':'experiment05-approval-decisions-v1','as_of':'2026-12-14','source_queue':'../experiment04/approval_queue.json','items':[
 {'id':'dataset_uspto_yield_raw_data','approved_action':'download','status':'completed_hash_verified','details':'Pinned three Parquet files downloaded; expected sizes and recorded SHA-256 matched; local academic noncommercial analysis only; source rows/weights excluded from GitHub/archive due license provenance mismatch.'},
 {'id':'epa_epi_suite_411','approved_action':'download_only','status':'downloaded_execution_withheld','details':'Installer is unsigned, no official SHA-256 was published, and no fresh AhnLab scan result was confirmed. Do not extract/run/install until a separate user decision and scan evidence; never disable or bypass antivirus.'},
 {'id':'pi_and_feynman_npm_install','approved_action':'isolated_install_if_exact_project_verified','status':'not_installed_identity_gate_unmet','details':'Official package/repository identity links checked, but professor lecture material was not present to confirm exact assignment projects. No package was downloaded.'},
 {'id':'paid_or_quota_bearing_solar_call','approved_action':'minimal_only_after_cost_and_quota_confirmed','status':'not_called','details':'Provider mapping, authorization, cost, and remaining quota not verified; preserve for final Solar Pro 4 report.'},
 {'id':'mopac','approved_action':'no_new_execution','status':'not_rerun','details':'Experiment03 partial results remain unchanged; mopac-bz.exe not restored or run.'}
]}
(out/'approval_decisions.json').write_text(json.dumps(decisions,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
# Fix terminology in status table: DRFP is feature extraction, not an inference model.
p=out/'model_status.csv'; s=p.read_text(encoding='utf-8-sig').replace('INFERENCE_VERIFIED','FEATURE_EXTRACTION_VERIFIED'); p.write_text(s,encoding='utf-8-sig')
# Verify the target reaction inputs in the domain audit are byte-for-byte the pre-existing verified request inputs.
manifest=json.loads((run/'inputs'/'conditions'/'AIz-R01-LITEXP'/'manifest.json').read_text(encoding='utf-8-sig')); domain=json.loads((out/'drfp_domain_summary.json').read_text(encoding='utf-8-sig'))
# The domain summary intentionally contains scores, not target SMILES; the generation script's literals are checked against the manifest here.
gen=(repo/'scripts'/'experiment05_generate_drfp.py').read_text(encoding='utf-8-sig')
for step in manifest['steps']:
 if step['reaction_smiles'] not in gen: raise ValueError(f"Target reaction differs from route manifest: {step['step_id']}")
# Update hashes and references.
bp=run/'report_bundle.json'; b=json.loads(bp.read_text(encoding='utf-8-sig')); f=b['experiment_followups']['experiment05']; f['analysis_paths'] += ['analysis/experiment05/approval_decisions.json','analysis/experiment05/model_status.csv','analysis/experiment05/experiment05_execution.log'];
for n in ['approval_decisions.json','model_status.csv','EXPERIMENT05_REPORT.md']:
 f.setdefault('sha256',{})[n]=hashlib.sha256((out/n).read_bytes()).hexdigest()
bp.write_text(json.dumps(b,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print('approval decisions recorded; route inputs matched; status terminology corrected')
