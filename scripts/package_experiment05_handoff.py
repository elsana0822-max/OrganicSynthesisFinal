from pathlib import Path
import hashlib, json, zipfile, sys
REPO=Path(__file__).resolve().parents[1]
RUN=REPO/'runs'/'celecoxib-20261214-experiment01-askcos-local'
OUT=Path(r"C:\OrganicSynthesisWorkspace\handoff\OrganicSynthesis_Experiment05_Handoff.zip")
SYNC_RECEIPT=Path(r"C:\OrganicSynthesisWorkspace\handoff\experiment05_github_sync.json")
files=[
 'README.md','SCHOOL_START.md','config/project.json','docs/STATUS.md','docs/MODEL_CONNECTIONS.md','skill/synthesis-report/SKILL.md',
 'scripts/experiment05_download_approved.py','scripts/experiment05_audit_yield_data.py','scripts/experiment05_generate_drfp.py','scripts/experiment05_fit_drfp_rf.py','scripts/experiment05_make_figures.py','scripts/build_experiment05_records.py','scripts/finalize_experiment05_integration.py','scripts/validate_experiment05.py','scripts/package_experiment05_handoff.py',
 'runs/celecoxib-20261214-experiment01-askcos-local/manifest.json','runs/celecoxib-20261214-experiment01-askcos-local/results.json','runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json']
files += [str(p.relative_to(REPO)).replace('\\','/') for p in sorted((RUN/'analysis'/'experiment05').iterdir()) if p.is_file()]
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists(): OUT.unlink()
with zipfile.ZipFile(OUT,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name in files:
  p=REPO/name
  if not p.is_file(): raise FileNotFoundError(p)
  # Refuse accidental binary/software payloads and any local raw data/features.
  if p.suffix.lower() in {'.exe','.msi','.parquet','.npz','.pt','.pth','.ckpt','.pkl','.pickle'}: raise ValueError(f'forbidden handoff payload: {p}')
  z.write(p,arcname=name)
 if SYNC_RECEIPT.is_file():
  z.write(SYNC_RECEIPT,arcname='handoff/experiment05_github_sync.json')
with zipfile.ZipFile(OUT) as z:
 bad=z.testzip(); names=z.namelist()
 if bad: raise RuntimeError(f'ZIP integrity failure: {bad}')
 forbidden=[n for n in names if any(n.lower().endswith(s) for s in ['.exe','.msi','.parquet','.npz','.pt','.pth','.ckpt','.pkl','.pickle'])]
 if forbidden: raise RuntimeError(f'forbidden files in ZIP: {forbidden}')
h=hashlib.sha256(OUT.read_bytes()).hexdigest()
manifest={'format':'experiment05-handoff-archive-v1','path':str(OUT),'sha256':h,'bytes':OUT.stat().st_size,'members':len(names),'integrity_test':'passed','contains_installers_raw_parquet_model_weights_api_keys':False,'members_list':names}
sidecar=OUT.with_suffix('.manifest.json'); sidecar.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(manifest,indent=2,ensure_ascii=False))
