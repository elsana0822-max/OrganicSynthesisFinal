# Model connections and current evidence

This document distinguishes the reusable input/output helpers from models that were actually run. The integrated results live in `runs/celecoxib-20261214-experiment01-askcos-local/`; do not repeat completed inference when preparing the report.

## Current experiment record

| Task | Current evidence | Interpretation and limits |
|---|---|---|
| Route search | AiZynthFinder local and prior Colab results; route `AIz-R01-LITEXP` is the selected comparison route | It combines the AI pyrazole step with a literature-expanded Claisen step. Do not call the two-step expanded route a single fully AI-generated route. See `results.json`, `analysis/experiment02/`, and `analysis/experiment03/`. |
| SynthEx | Original API failures and partial guided result preserved | Per instructor guidance, no more calls. A bond cleavage that lacks full atom/bond edits is not a complete reaction. |
| Conditions | Actual ASKCOS FP and Parrot inference for the two route steps | Read `analysis/experiment02/condition_candidates_comparison.csv`, raw JSON/CSV, and `analysis/experiment06/EXPERIMENT06_REPORT.md`. ASKCOS raw temperature is Kelvin; derived Celsius values are separate. Parrot USPTO has no temperature output. Model scores are not yields or success probabilities. |
| Yield-BERT | Actual raw USPTO checkpoint outputs preserved | Matching training split/scaler is not established; no inverse transform and no accepted percent yield. Accepted Celecoxib step yields remain `null`. |
| DRFP | Fingerprints and Experiment05 exploratory RF evaluation preserved | DRFP is a feature generator. The USPTO splits contain repeated records, and the exploratory RF has weak evaluation and limited reaction similarity; it is not accepted for S01/S02. |
| MOPAC | Six PM6/COSMO calculations and limited retries preserved | Normal termination/SCF convergence are distinct from geometry convergence. No geometry met GNORM 0.1. Never execute `mopac-bz.exe`; computed descriptors are not yield or barrier evidence. |
| EPI Suite | Experiment06 Celecoxib properties, Experiment07 4-methylacetophenone, Experiment08 ethyl trifluoroacetate/diketone/hydrazine free base | Use each experiment's raw file and status. EPI outputs are estimates; embedded database matches are separate from independent literature measurements. Experiment08 hydrazine is free base while the literature uses the hydrochloride. Reused Celecoxib WSKOWWIN solubility is 4.341 mg/L at 25 C. |
| Discovery Studio | Existing BIOVIA Discovery Studio Client 2025 opened the source six-entry SDF; CPK view selected | Complete report images for Celecoxib, the diketone, and 4-sulfamidophenylhydrazine are listed in `discovery_studio_followup.images`. Fit To Screen was used for the one-entry intermediate views. These are RDKit ETKDGv3/MMFF visualization conformers, not optimized structures; no calculation or accessibility analysis was run. |
| RDKit accessibility | Experiment07 ETKDGv3/MMFF conformer ensemble, atom maps, 265 approach-path observations and summary/3D figures | Geometry-only descriptors for isolated molecules; no encounter complex, solvent, transition state, rate, regioselectivity, or yield prediction. The 3D arrow figure is RDKit/Matplotlib, not Discovery Studio. |
| Pi / Feynman | Pi 1.10.0 version/help verified; Feynman 0.5.83 version verified, help did not return | Isolated project npm prefix, lifecycle scripts disabled. No model calls or same-model comparison. |

## Reproducing model I/O for a new run

`scripts/model_io.py` is a standard-library-only importer/preparer. It does not install packages, retrieve model weights, run inference, or call APIs. First create a distinct run, then save actual route results with source evidence before preparing condition inputs:

```powershell
python scripts/project.py check
python scripts/project.py init --run-id <new-run-id>
python scripts/model_io.py prepare --run-dir runs/<new-run-id> --route-id <actual-route-id> --selection-reason "Evidence-based route selection"
```

The helper creates one Parrot text input and one ASKCOS JSON request per step, plus an input manifest with hashes. Never put a literature-only step into the AI route record. Inspect `python scripts/model_io.py --help` for the current importer options.

### Parrot

The verified project inference used the existing CPU environment and USPTO checkpoint. For a new reaction, use the pinned project source and an already configured matching checkpoint. The upstream input format is one reaction SMILES per TXT file; the output is CSV. The configured USPTO model does not predict temperature. Preserve the command, exit code, full CSV, checkpoint/source identity, and input/output hashes. Do not treat candidate scores as reaction probabilities.

### ASKCOS Context Recommender

The verified Context Recommender FP implementation was run in the existing isolated WSL2 CPU service. The route request uses `/api/v2/condition/FP`; the local host/port belong to the saved deployment record and must not be guessed on another machine. Preserve raw request/response. The implementation emits temperature in Kelvin. Keep that raw value and unit; if a separate Celsius column is needed, calculate `°C = K − 273.15` and retain both values. Unspecified reagent roles remain unspecified/unknown.

### Yield-BERT and DRFP

For Yield-BERT, inspect the exact checkpoint's reaction scope, output scale, training split and associated scaler before converting outputs. A standardized raw value is not a percentage; do not borrow statistics from a different checkpoint or split. For any DRFP workflow, record the fingerprint settings and the separately trained regressor, its dataset, split, metrics, and reaction applicability. Fingerprints alone never produce a yield. Out-of-domain, unknown, and not-run results keep `prediction: null`.

## Bundle and report provenance

For the existing integrated run, refresh the fixed authoring materials with:

```powershell
python scripts/current_report_handoff.py prepare
python scripts/finalize_report.py verify-current
```

For a distinct new experiment, first use `project.py init` and `project.py bundle` as documented by `python scripts/project.py --help`; do not replace the existing report current by creating another run.

`ready_for_report` means required records and evidence links are present; it does not assert chemical validity or complete every optional analysis. Keep AI output, literature observations, chemical interpretation, and failed/partial work in separate fields. Never overwrite an existing run or pending report request. The user-selected model authors the Korean DOCX text after reading the Skill and references; all author models use the same official renderer and quality gates. The professor's Solar Pro 4 requirement is separate course-submission guidance.

## Versioned source map

Repository/source revisions and official model links are maintained in `config/model_sources.json`. Machine-specific environment locations are in local installation records, not hard-coded as portable requirements. Model weights, datasets, API credentials, and virtual environments remain outside Git.


## Experiment07 additional analyses

See the experiment07 report/results/manifest. EPI scope is one new MPBPWIN result plus reused Experiment06 Celecoxib output. RDKit accessibility is an independent geometry descriptor workflow. Existing MOPAC results are reinterpreted only; no new MOPAC run or unsupported C-H/N-H pKa is claimed. Harness inference was not executed; same model/provider and cost authorization were not verified. The report bundle links Experiment07 text evidence and figures.

## Experiment08 additional analyses

See `analysis/experiment08/EXPERIMENT08_REPORT.md`, JSON and SHA-256 manifest. Three additional EPI MPBPWIN GUI outputs were identity-checked. The full summary provides estimates; the diketone's raw text is complete although a dedicated result-pane screenshot was not retained. The RDKit 2D atom-map image is not Discovery Studio output; Experiment06 DS CPK figures and Experiment07 approach descriptors are reused. No same-model harness call or Solar Pro 4 request was made because provider and cost/quota were not verified.
