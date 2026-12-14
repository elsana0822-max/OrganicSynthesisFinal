from __future__ import annotations
import json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
workspace = Path(r"C:\OrganicSynthesisWorkspace")
secret = os.environ.get("GEMINI_API_KEY")
if not secret:
    print("BLOCKED: GEMINI_API_KEY unavailable; no API request sent.")
    raise SystemExit(3)
project = workspace / "repositories" / "OrganicSynthesisFinal"
smiles = json.loads((project / "inputs" / "celecoxib.json").read_text(encoding="utf-8"))["smiles"]
cli = workspace / "environments" / "synthex-py311" / "Scripts" / "synthex.exe"
config = workspace / "installation" / "synthex-live-seeded.yml"
run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
run_dir = workspace / "verification" / "synthex" / f"live-seeded-celecoxib-{run_id}"
log = workspace / "logs" / f"synthex-live-seeded-{run_id}.log"
strategy = ("Retrosynthetic disconnection: preserve the aromatic pyrazole ring as an intact precursor. "
            "Disconnect only the exocyclic single bond joining the pyrazole carbon to the p-tolyl group, "
            "giving a p-tolyl coupling partner and a pyrazole-bearing partner. Never break a bond within "
            "an aromatic ring. Use only chemically valid ReactionJSON operations.")
def invoke(args):
    p = subprocess.run([str(cli), *args], cwd=workspace / "repositories" / "synthex",
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
    out = (p.stdout or "").replace(secret, "[REDACTED]")
    err = (p.stderr or "").replace(secret, "[REDACTED]")
    with log.open("a", encoding="utf-8") as f:
        f.write(out + "\n" + err + "\n")
    print((out + "\n" + err).strip())
    return p.returncode
code = invoke(["stage", "strategies", smiles, "--target-id", "celecoxib", "--config", str(config),
               "--output", str(run_dir), "--strategy", strategy])
if code == 0:
    code = invoke(["stage", "routes", str(run_dir), "--config", str(config),
                   "--route-steps", "1", "--edit-rounds", "0", "--model", "gemini-3.5-flash-lite"])
manifest_path = run_dir / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
record = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "status": "PASS" if code == 0 else "FAIL",
          "strategy_origin": "user-specified constraint; not AI-generated", "model": "gemini-3.5-flash-lite",
          "route_step_limit": 1, "route_proposal_attempts": 1, "edit_rounds": 0,
          "exit_code": code, "run_dir": str(run_dir), "log": str(log),
          "manifest_status": manifest.get("status"), "completed_stages": manifest.get("completed_stages"),
          "llm_usage": manifest.get("llm_usage")}
(workspace / "verification" / "synthex" / "live_seeded_route.json").write_text(
    json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(json.dumps(record, indent=2))
raise SystemExit(code)