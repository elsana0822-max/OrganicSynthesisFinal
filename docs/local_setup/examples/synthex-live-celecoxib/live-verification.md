# SynthEx live Gemini verification

Captured 2026-12-14 (Asia/Seoul). Credential presence was checked in process and Windows user scopes. The credential value was never printed or stored.

## Authentication and API smoke test

- Process scope: present; user scope: present.
- Provider/model: Google Gemini API, gemini-3.5-flash-lite.
- PASS: one short request returned API_OK; usage was 8 prompt, 3 candidate, 11 total tokens.
- Record: gemini_api_smoke.json.

## Live Celecoxib route exploration

### Automatic strategy run

Run: live-celecoxib-20261214-133955 (d0f8428ed4d952f0).

SynthEx generated a strategy to form the pyrazole ring and called the live route builder. Route generation failed because the model proposed breaking a bond within an aromatic ring, which the deterministic ReactionJSON executor rejects. A retry with two proposals repeated the invalid aromatic cleavage. The run manifest records 6 model calls and 15,413 tokens (input + output). This is a model chemistry/representation failure, not an authentication failure.

### Constrained route-stage run

Run: live-seeded-celecoxib-20261214-134255 (d82f92ba9b9a903c).

A provided strategy asked the model to preserve the aromatic pyrazole ring and disconnect only its exocyclic C-C bond to the p-tolyl group. The strategy was user-provided, not AI-generated. Gemini generated one ReactionJSON step. The routes and reviewed_routes artifacts were produced, rendered, and passed deterministic graph-edit validation.

The proposed step describes a generic cross-coupling, but the generated leaf fragments are not in stock. The model did not provide concrete coupling handles, reagents, catalyst, solvent, temperature, or literature-backed conditions. Completion and stock checking were disabled. This is a successful live route-stage inference and a partial retrosynthetic disconnection, not a complete synthesis route or actionable procedure.

- Rendered route: live-seeded-celecoxib-20261214-134255/reviewed_routes.tree.json.
- Usage: 1 model call, 2,465 input + 188 output = 2,653 tokens.
- Stage budget: one route step, one proposal, zero critic/editor rounds.

## Aggregate usage and offline-demo separation

The verification used 8 Gemini calls and 18,077 total model tokens across the API smoke test and route attempts. The prior offline demo remains separate: its five LLM responses were simulated/replayed, not live API inference.

## Reproduction

With GEMINI_API_KEY present in the PowerShell process, run:
1. C:/OrganicSynthesisWorkspace/environments/synthex-py311/python.exe C:/OrganicSynthesisWorkspace/installation/verify_synthex_gemini.py
2. C:/OrganicSynthesisWorkspace/environments/synthex-py311/python.exe C:/OrganicSynthesisWorkspace/installation/run_synthex_seeded_route.py

The scripts inherit the key through the process environment, do not pass it as a command-line argument, and do not write it to output files. Keep the failed automatic run visible in any analysis. All routes need chemical and literature review.
