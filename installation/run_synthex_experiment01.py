from __future__ import annotations
import json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
workspace=Path(r"C:\OrganicSynthesisWorkspace")
repo=workspace/"repositories"/"OrganicSynthesisFinal"
run=repo/"runs"/"celecoxib-20261214-experiment01"
raw=run/"raw"; raw.mkdir(parents=True,exist_ok=True)
if not os.environ.get("GEMINI_API_KEY"):
    print("BLOCKED: Gemini API credential unavailable; request not sent.")
    raise SystemExit(3)
target=json.loads((repo/"inputs"/"celecoxib.json").read_text(encoding="utf-8"))
stamp=datetime.now().strftime("%Y%m%d-%H%M%S")
out=raw/f"synthex_auto_{stamp}"
ledger=raw/f"synthex_gemini_budget_{stamp}.json"
log=raw/f"synthex_auto_{stamp}.log"
cli=workspace/"environments"/"synthex-py311"/"Scripts"/"synthex.exe"
config=workspace/"installation"/"synthex-experiment01.yml"
cmd=[str(cli),"plan",target["smiles"],"--target-id","celecoxib","--config",str(config),
     "--output",str(out),"--strategy-count","1","--route-steps","3","--edit-rounds","1",
     "--model","gemini-3.5-flash-lite"]
env=os.environ.copy()
env["SYNTHEX_API_USAGE_LEDGER"]=str(ledger)
env["PYTHONUTF8"]="1"
secret=env["GEMINI_API_KEY"]
try:
    p=subprocess.run(cmd,cwd=workspace/"repositories"/"synthex",env=env,capture_output=True,
                     text=True,encoding="utf-8",errors="replace",timeout=900,check=False)
    stdout=(p.stdout or "").replace(secret,"[REDACTED]")
    stderr=(p.stderr or "").replace(secret,"[REDACTED]")
    log.write_text("STDOUT\n"+stdout+"\nSTDERR\n"+stderr,encoding="utf-8")
    manifest_path=out/"manifest.json"
    manifest=json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    budget=json.loads(ledger.read_text(encoding="utf-8")) if ledger.exists() else {}
    result={"started_at_unknown":False,"finished_utc":datetime.now(timezone.utc).isoformat(),
            "status":manifest.get("status","failed_execution"),"exit_code":p.returncode,
            "target_id":"celecoxib","model":"gemini-3.5-flash-lite","config":str(config),
            "run_dir":str(out),"manifest":str(manifest_path),"log":str(log),
            "api_budget_ledger":str(ledger),"api_key_value_written":False,
            "llm_usage":manifest.get("llm_usage"),"budget":budget,
            "completed_stages":manifest.get("completed_stages"),
            "failure":manifest.get("failure")}
    summary=raw/f"synthex_auto_{stamp}_result.json"
    summary.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=False))
    raise SystemExit(p.returncode)
except subprocess.TimeoutExpired as e:
    so=(e.stdout or b"").decode("utf-8","replace") if isinstance(e.stdout,bytes) else (e.stdout or "")
    se=(e.stderr or b"").decode("utf-8","replace") if isinstance(e.stderr,bytes) else (e.stderr or "")
    log.write_text("TIMEOUT\nSTDOUT\n"+so.replace(secret,"[REDACTED]")+"\nSTDERR\n"+se.replace(secret,"[REDACTED]"),encoding="utf-8")
    print("SynthEx command hit the 900-second outer timeout; credential value was not logged.")
    raise SystemExit(124)