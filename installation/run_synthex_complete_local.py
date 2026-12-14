import json,os,subprocess
from pathlib import Path
w=Path(r"C:\OrganicSynthesisWorkspace")
raw=w/"repositories"/"OrganicSynthesisFinal"/"runs"/"celecoxib-20261214-experiment01"/"raw"
run=raw/"synthex_auto_20261214-144703"
ledger=raw/"synthex_gemini_budget_20261214-144703.json"
log=raw/"synthex_local_completion.log"
if not os.environ.get("GEMINI_API_KEY"):
    print("BLOCKED: SynthEx composition root requires Gemini credential presence.")
    raise SystemExit(3)
env=os.environ.copy(); env["SYNTHEX_API_USAGE_LEDGER"]=str(ledger); env["PYTHONUTF8"]="1"
secret=env["GEMINI_API_KEY"]
cmd=[str(w/"environments"/"synthex-py311"/"Scripts"/"synthex.exe"),"complete",str(run),
     "--config",str(w/"installation"/"synthex-experiment01.yml")]
p=subprocess.run(cmd,cwd=w/"repositories"/"synthex",env=env,capture_output=True,text=True,
                 encoding="utf-8",errors="replace",timeout=600,check=False)
out=(p.stdout or "").replace(secret,"[REDACTED]"); err=(p.stderr or "").replace(secret,"[REDACTED]")
log.write_text("STDOUT\n"+out+"\nSTDERR\n"+err,encoding="utf-8")
print((out+"\n"+err).strip())
print(json.dumps({"exit_code":p.returncode,"completion_invoked":"local AiZynthFinder; no new Gemini generation intended",
                  "log":str(log),"run_dir":str(run)},indent=2))
raise SystemExit(p.returncode)