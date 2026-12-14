import json, os
from pathlib import Path
from synthex.integrations.gemini import GeminiClient, GeminiBudgetExceeded
from synthex.llm import LLMRequest, Message
ledger=Path(r"C:\OrganicSynthesisWorkspace\verification\experiment01\synthex_budget_selfcheck.json")
ledger.parent.mkdir(parents=True,exist_ok=True)
if ledger.exists(): ledger.unlink()
os.environ["SYNTHEX_API_USAGE_LEDGER"]=str(ledger)
client=GeminiClient(model="gemini-3.5-flash-lite",max_attempts=1,max_output_tokens=128,max_api_calls=1,max_total_tokens=4096)
request=LLMRequest(system="budget self-check",messages=(Message(role="user",content="no network request"),),temperature=0)
reserved=client._reserve_request(request)
client._settle_request(reserved,7)
try:
    client._reserve_request(request)
except GeminiBudgetExceeded:
    pass
else:
    raise SystemExit("call cap was not enforced")
data=json.loads(ledger.read_text(encoding="utf-8"))
assert data["calls_used"]==1 and data["tokens_used"]==7 and data["reserved_tokens"]==0
print(json.dumps({"offline_budget_selfcheck":"PASS","api_calls_sent":0,"ledger":str(ledger),"calls_used":data["calls_used"],"tokens_used":data["tokens_used"],"blocked_second_request":True},indent=2))