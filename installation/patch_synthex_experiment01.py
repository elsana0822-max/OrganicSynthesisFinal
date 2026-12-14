from pathlib import Path
import re
root=Path(r"C:\OrganicSynthesisWorkspace\repositories\synthex")
def edit(rel, old, new, count=1):
    p=root/rel; s=p.read_text(encoding="utf-8")
    if old not in s: raise RuntimeError(f"anchor not found in {rel}: {old[:80]!r}")
    s=s.replace(old,new,count)
    p.write_text(s,encoding="utf-8")
edit("src/synthex/config.py",
"""    max_attempts: int = Field(default=3, ge=1)
    thinking_level:""",
"""    max_attempts: int = Field(default=3, ge=1)
    max_output_tokens: int = Field(default=512, ge=1, le=4096)
    max_api_calls: int = Field(default=20, ge=1, le=20)
    max_total_tokens: int = Field(default=60000, ge=1, le=60000)
    thinking_level:""")
edit("src/synthex/application.py",
"""        max_attempts=config.llm.max_attempts,
        thinking_level=config.llm.thinking_level,""",
"""        max_attempts=config.llm.max_attempts,
        thinking_level=config.llm.thinking_level,
        max_output_tokens=config.llm.max_output_tokens,
        max_api_calls=config.llm.max_api_calls,
        max_total_tokens=config.llm.max_total_tokens,""")
edit("src/synthex/agents/strategy_generator.py",
'prompt_version = "strategy-generator-v1"',
'prompt_version = "strategy-generator-v2-supported-ops"')
edit("src/synthex/agents/route_builder.py",
'prompt_version = "route-builder-reactionjson-v2"',
'prompt_version = "route-builder-reactionjson-v3-aromatic-safety"')
edit("src/synthex/prompts/strategy_generator_v1.py",
"For the following molecule, identify the main scaffold, then give exactly {{N_STRATEGIES}} one-sentence strategies as a list of python strings to synthesize that scaffold, following the instructions above. {{STOCK_CONSTRAINT_SENTENCE}}",
"""IMPLEMENTABILITY LIMITS FOR THE DOWNSTREAM REACTIONJSON EXECUTOR
A proposed strategy must be expressible by the supplied operation vocabulary. The executor only edits non-aromatic single, double, and triple bonds. break_bond removes only a non-aromatic sigma single bond. change_bond_order accepts only a non-aromatic bond with an integer bond order. No operation kekulizes a ring or opens an aromatic ring. Do not propose a ring-forming or ring-opening disconnection that would require editing bonds inside an aromatic ring. If the target scaffold would require such an unsupported edit, choose a distinct supported exocyclic disconnection or state that the desired transformation cannot be represented; never imply that an unsupported graph edit is executable. A chemically plausible reaction class is not enough: its retrosynthetic graph edit must pass these constraints.

For the following molecule, identify the main scaffold, then give exactly {{N_STRATEGIES}} one-sentence strategies as a list of python strings to synthesize that scaffold, following the instructions above. {{STOCK_CONSTRAINT_SENTENCE}}""")
edit("src/synthex/prompts/route_builder_v1.py",
"COMPOSITION PATTERNS. Most real disconnections need several operations; fill in the map numbers for your molecule.",
"""EXECUTOR-SUPPORTED CHEMISTRY — HARD CONSTRAINT
The current executor rejects every aromatic bond in break_bond and change_bond_order. There is no Kekule-conversion operation. Never split, open, or change bond order inside an aromatic ring, including heteroaromatic rings. Do not claim that writing an aromatic SMILES in Kekule form changes executor support: RDKit sanitization re-perceives aromaticity. An exocyclic aromatic-N substituent must be removed with remove_group as described below, but the resulting disconnection still needs chemically credible coupling handles and a valid forward reaction. Do not treat bare hydrogen-capped fragments as a complete cross-coupling. If a strategy requires unsupported aromatic ring construction or cannot be expressed as a chemically complete ReactionJSON step, return done=true with an explicit concise reason in the rationale/note; do not fabricate an operation or bypass validation. A candidate that renders is only graph-valid, not experimentally validated.

COMPOSITION PATTERNS. Most real disconnections need several operations; fill in the map numbers for your molecule.""")
# Replace Gemini adapter with bounded calls/token reservations while preserving the existing API flow.
p=root/"src/synthex/integrations/gemini.py"
s=p.read_text(encoding="utf-8")
s=s.replace("import asyncio\nimport os\nfrom typing import Any","import asyncio\nimport json\nimport math\nimport os\nfrom pathlib import Path\nfrom typing import Any")
s=s.replace("class GeminiClient:\n", "class GeminiBudgetExceeded(RuntimeError):\n    \"\"\"Raised before a Gemini request would exceed the configured safety budget.\"\"\"\n\n\nclass GeminiClient:\n")
s=s.replace("""        thinking_level: str | None = None,
    ) -> None:""",
"""        thinking_level: str | None = None,
        max_output_tokens: int = 512,
        max_api_calls: int = 20,
        max_total_tokens: int = 60000,
    ) -> None:""")
s=s.replace("""        self.thinking_level = thinking_level
        if use_vertex_ai:""",
"""        self.thinking_level = thinking_level
        self.max_output_tokens = max_output_tokens
        self.max_api_calls = max_api_calls
        self.max_total_tokens = max_total_tokens
        ledger = os.environ.get("SYNTHEX_API_USAGE_LEDGER")
        self.usage_ledger = Path(ledger) if ledger else None
        self._memory_budget = {"calls_used": 0, "tokens_used": 0, "reserved_tokens": 0}
        if use_vertex_ai:""")
anchor="""    async def generate(self, request: LLMRequest) -> LLMResponse:
        config_kwargs: dict[str, Any] = {"""
replacement="""    def _load_budget(self) -> dict[str, int]:
        if self.usage_ledger is None or not self.usage_ledger.exists():
            return dict(self._memory_budget)
        data = json.loads(self.usage_ledger.read_text(encoding="utf-8"))
        return {
            "calls_used": int(data.get("calls_used", 0)),
            "tokens_used": int(data.get("tokens_used", 0)),
            "reserved_tokens": int(data.get("reserved_tokens", 0)),
        }

    def _save_budget(self, budget: dict[str, int]) -> None:
        self._memory_budget = dict(budget)
        if self.usage_ledger is None:
            return
        self.usage_ledger.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            **budget,
            "max_api_calls": self.max_api_calls,
            "max_total_tokens": self.max_total_tokens,
            "max_output_tokens_per_call": self.max_output_tokens,
            "model": self.model,
        }
        temp = self.usage_ledger.with_suffix(self.usage_ledger.suffix + ".tmp")
        temp.write_text(json.dumps(payload, indent=2) + "\\n", encoding="utf-8")
        temp.replace(self.usage_ledger)

    def _reserve_request(self, request: LLMRequest) -> int:
        payload = {
            "system": request.system,
            "messages": [message.model_dump(mode="json") for message in request.messages],
            "tools": [tool.model_dump(mode="json") for tool in request.tools],
            "response_schema": request.response_schema,
        }
        # One UTF-8 byte per input token is a conservative preflight upper bound.
        estimated_input_tokens = len(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        )
        reservation = estimated_input_tokens + self.max_output_tokens
        budget = self._load_budget()
        if budget["calls_used"] >= self.max_api_calls:
            raise GeminiBudgetExceeded("Gemini API call budget exhausted before request.")
        if budget["tokens_used"] + budget["reserved_tokens"] + reservation > self.max_total_tokens:
            raise GeminiBudgetExceeded("Gemini token budget would be exceeded; request was not sent.")
        budget["calls_used"] += 1
        budget["reserved_tokens"] += reservation
        self._save_budget(budget)
        return reservation

    def _settle_request(self, reservation: int, actual_tokens: int | None) -> None:
        budget = self._load_budget()
        budget["reserved_tokens"] = max(0, budget["reserved_tokens"] - reservation)
        budget["tokens_used"] += reservation if actual_tokens is None else actual_tokens
        self._save_budget(budget)

    async def generate(self, request: LLMRequest) -> LLMResponse:
        config_kwargs: dict[str, Any] = {"""
if anchor not in s: raise RuntimeError("Gemini generate anchor missing")
s=s.replace(anchor,replacement)
s=s.replace("""            "tools": self._tools(request),
        }""","""            "tools": self._tools(request),
            "max_output_tokens": self.max_output_tokens,
        }""")
old="""        for attempt in range(1, self.max_attempts + 1):
            try:
                response = await asyncio.wait_for("""
new="""        for attempt in range(1, self.max_attempts + 1):
            reservation = self._reserve_request(request)
            try:
                response = await asyncio.wait_for("""
if old not in s: raise RuntimeError("Gemini retry loop anchor missing")
s=s.replace(old,new)
old="""                metadata = getattr(response, "usage_metadata", None)
                usage = None
                if metadata is not None:"""
new="""                metadata = getattr(response, "usage_metadata", None)
                usage = None
                if metadata is not None:"""
# actual reservation settles after constructing response and before return
oldret="""                return LLMResponse(
                    text="".join(text_parts),
                    tool_calls=tuple(calls),
                    usage=usage,
                    model=self.model,
                )
            except Exception as exc:
                last_error = exc"""
newret="""                self._settle_request(
                    reservation,
                    getattr(usage, "total_tokens", None) if usage is not None else None,
                )
                return LLMResponse(
                    text="".join(text_parts),
                    tool_calls=tuple(calls),
                    usage=usage,
                    model=self.model,
                )
            except GeminiBudgetExceeded:
                raise
            except Exception as exc:
                last_error = exc"""
if oldret not in s: raise RuntimeError("Gemini response return anchor missing")
s=s.replace(oldret,newret)
p.write_text(s,encoding="utf-8")
print("Patched SynthEx prompts and Gemini API budget enforcement.")