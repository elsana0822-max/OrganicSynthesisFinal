from __future__ import annotations
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"C:\OrganicSynthesisWorkspace\verification\synthex\gemini_api_smoke.json")
out.parent.mkdir(parents=True, exist_ok=True)
result = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "provider": "Google Gemini API", "model": "gemini-3.5-flash-lite", "credential_present": bool(os.environ.get("GEMINI_API_KEY")), "status": "BLOCKED"}
if not result["credential_present"]:
    result["reason"] = "GEMINI_API_KEY is not present in this process; no request sent"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    sys.exit(3)
try:
    from google import genai
    from google.genai import types
    client = genai.Client()
    response = client.models.generate_content(
        model=result["model"],
        contents="Reply with exactly API_OK.",
        config=types.GenerateContentConfig(temperature=0, max_output_tokens=8),
    )
    result["status"] = "PASS"
    result["response_text"] = (response.text or "").strip()[:40]
    usage = getattr(response, "usage_metadata", None)
    if usage is not None:
        result["usage"] = {
            "prompt_token_count": getattr(usage, "prompt_token_count", None),
            "candidates_token_count": getattr(usage, "candidates_token_count", None),
            "total_token_count": getattr(usage, "total_token_count", None),
        }
except Exception as exc:
    result["status"] = "FAIL"
    result["error_type"] = type(exc).__name__
    code = getattr(exc, "code", None)
    if isinstance(code, (int, str)):
        result["http_or_api_code"] = code
    result["reason"] = "See sanitized failure class/code; exception text intentionally omitted to protect credentials."
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    sys.exit(1)
out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
