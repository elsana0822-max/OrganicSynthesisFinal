from __future__ import annotations
import json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
workspace = Path(r"C:\OrganicSynthesisWorkspace")
run_dir = Path(sys.argv[1])
secret = os.environ.get("GEMINI_API_KEY")
if not secret:
    print("BLOCKED: GEMINI_API_KEY is unavailable; no API request sent.")
    raise SystemExit(3)
cli = workspace / "environments" / "synthex-py311" / "Scripts" / "synthex.exe"
config = workspace / "installation" / "synthex-live-retry.yml"
cmd = [str(cli), "stage", "routes", str(run_dir), "--config", str(config), "--route-steps", "3", "--edit-rounds", "0", "--model", "gemini-3.5-flash-lite"]
p = subprocess.run(cmd, cwd=workspace / "repositories" / "synthex", capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
safe_out = (p.stdout or "").replace(secret, "[REDACTED]")
safe_err = (p.stderr or "").replace(secret, "[REDACTED]")
log = workspace / "logs" / "synthex-live-route-retry.log"
log.write_text("STDOUT\n" + safe_out + "\nSTDERR\n" + safe_err, encoding="utf-8")
record = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "stage": "routes", "model": "gemini-3.5-flash-lite", "route_proposal_attempts": 2, "route_step_limit": 3, "edit_rounds": 0, "credential_present": True, "exit_code": p.returncode, "status": "PASS" if p.returncode == 0 else "FAIL", "log": str(log)}
out = workspace / "verification" / "synthex" / "live_route_retry.json"
out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print((safe_out + "\n" + safe_err).strip())
print(json.dumps(record, indent=2))
raise SystemExit(p.returncode)