from pathlib import Path
root=Path(r"C:\OrganicSynthesisWorkspace\repositories\synthex")
p=root/"src/synthex/prompts/route_builder_v1.py"; s=p.read_text(encoding="utf-8")
anchor="Aromatic rings cannot be taken apart."
addition="""EXECUTOR LIMIT: a proposed route must be a chemically credible forward reaction when reversed.
The executor rejects every aromatic bond in break_bond and change_bond_order, and it has no
Kekule-conversion operation. Writing a Kekule-looking SMILES does not override RDKit aromaticity
perception. Never split, open, or change bond order inside an aromatic or heteroaromatic ring.
Do not propose aromatic ring-forming edits the vocabulary cannot execute. If the requested strategy
requires one, stop that strategy and state that it is unsupported rather than inventing graph edits.
An exocyclic disconnection is not automatically a valid reaction: the resulting reactants need
credible coupling handles and a balanced forward transformation. Bare hydrogen-capped fragments
are not a complete cross-coupling. A graph-valid route still requires chemistry and stock review.

"""
if addition not in s:
    if anchor not in s: raise RuntimeError("route prompt aromatic rule anchor missing")
    s=s.replace(anchor,addition+anchor,1)
p.write_text(s,encoding="utf-8")
p=root/"src/synthex/integrations/gemini.py"; s=p.read_text(encoding="utf-8")
s=s.replace("import asyncio\nimport os\nfrom typing import Any","import asyncio\nimport json\nimport os\nfrom pathlib import Path\nfrom typing import Any")
s=s.replace("class GeminiClient:\n","class GeminiBudgetExceeded(RuntimeError):\n    \"\"\"Raised before a Gemini request would exceed the configured safety budget.\"\"\"\n\n\nclass GeminiClient:\n")
s=s.replace("""        thinking_level: str | None = None,
    ) -> None:""",
"""        thinking_level: str | None = None,
        max_output_tokens: int = 768,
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
        # UTF-8 byte count conservatively bounds tokenized input for these text requests.
        estimated_input_tokens = len(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":"), default=str).encode("utf-8")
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
s=s.replace(anchor,replacement,1)
s=s.replace("""            "tools": self._tools(request),
        }""","""            "tools": self._tools(request),
            "max_output_tokens": self.max_output_tokens,
        }""",1)
s=s.replace("""        for attempt in range(1, self.max_attempts + 1):
            try:
                response = await asyncio.wait_for(""",
"""        for attempt in range(1, self.max_attempts + 1):
            reservation = self._reserve_request(request)
            try:
                response = await asyncio.wait_for(""",1)
s=s.replace("""                return LLMResponse(
                    text="".join(text_parts),
                    tool_calls=tuple(calls),
                    usage=usage,
                    model=self.model,
                )
            except Exception as exc:""",
"""                self._settle_request(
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
            except Exception as exc:""",1)
p.write_text(s,encoding="utf-8")
print("Patched route prompt and Gemini runtime budget enforcement.")