# Experiment 01 GitHub verification

- Experiment commit on main: `c15313558d5f570d92c617588c5242ae6fc6c4c5`
- Remote branch: `origin/main`
- Verification: `git fetch origin main`, `git ls-remote origin refs/heads/main`, Git blob ID comparison, and SHA-256 of normalized file contents retrieved with `git show origin/main:<path>`.
- Result: local HEAD, fetched origin/main, and ls-remote SHA are identical. Selected files match after Git line-ending normalization.
- Model environments, datasets, credentials, and model weights are excluded.

| File | Git blob | Normalized SHA-256 |
|---|---|---|
| `runs/celecoxib-20261214-experiment01/results.json` | `7c07b69a4f57afb571d25a754de473b424d39434` | `166b99c86db7f42f9832ee40d769a3ac8f38da14d46e33e6d714cba89cd2aec6` |
| `runs/celecoxib-20261214-experiment01/raw/experiment01_summary.md` | `543ca6f517b4186ecbe22d73108428b34ec6c2d8` | `b9f8d08ac36bf625ea2328ae5c8fa13ec03fda16f645d99a3d9d63f2f3b66790` |
| `runs/celecoxib-20261214-experiment01/raw/aizynthfinder/route_reactions.json` | `a1ecea336614fc356e123af55205250f08b79022` | `cfb3449351f94e17bf4beb5def51ca5fc59b216427ff2ed7ff2aae4d683bf64e` |
| `runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S01.official.csv` | `b1afed6f7983ba51338eb5f49b16988137e131a0` | `61250213ec2a963f80ab85d9cd4ba3a6a14540db23885b1adc288e15aa55fb04` |
| `runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S02.official.csv` | `4b81dddc585e37e5ea1a3e2505d0e9d790620763` | `0aa83b91bf93582114421553a84cc120f0702f7a1f11c8507874a895717a86b5` |
| `runs/celecoxib-20261214-experiment01/raw/yields/yieldbert_uspto_milligram_exploratory.json` | `1451a2f30ef651fb6d778b69f62a54b1203df587` | `9e98686adb85f40fb4f880b463c47561b4e357028d85da6b75132c4c3a91d35a` |
| `runs/celecoxib-20261214-experiment01/raw/drfp/experiment01.json` | `2b67fd3bb75774f6211c3dca3e9839455fc78d37` | `1e29361870931b6cbe6ca6a2aabac251b38020ca41a43b066dc67fc74f3cc609` |
| `runs/celecoxib-20261214-experiment01/raw/synthex_auto_20261214-144703/reviewed_routes.json` | `f7b989c1517cffc742787aeb340acc46925b2976` | `6c28b152cd4d3f933459f2dba82e608ae22b220c0883b8a1c0014833f50963dc` |
| `skill/synthesis-report/SKILL.md` | `f397bf49b6ab286d933dabe070bcf1b7d0b28784` | `8d404873abe6c8d4ca195d0e8094b8391bd0f1229bcacdefa90c8e07dde67c8d` |
| `school_handoff/structures/celecoxib_route_structures_3d.sdf` | `8251b2b2e3c192b824a70c3e6a6f330f71f96f87` | `203a225d672e25e611d7daac4ae62025123b1b2bd31a02484c5f565cd91e8715` |
