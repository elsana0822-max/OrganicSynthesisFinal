# Canonical report facts (generated from retained source records)

This is a compact, report-ready fact sheet generated from the retained experiment files. It is not a report draft. Values below preserve AI output, literature observations, program estimates, and interpretation as separate categories.

## Bounded JSON lookup index

Query only the named object in `report_facts.json` when a detail is needed; do not load the full file into the writing context.
- Selected route, steps, candidate routes, literature source/yields, SynthEx: `route`.
- Model condition top-three candidates by step: `conditions` (each item has `model_id`, `step_id`, `candidates`, and source path).
- Yield-BERT raw scale and accepted values: `yieldbert`.
- DRFP data audit, model metrics, split, parameters, domain counts/similarity: `drfp_experiment05`.
- MOPAC initial and follow-up attempt values and per-atom charges: `mopac`.
- EPI estimates and embedded database references for five route compounds: `epi_suite.compounds`.
- RDKit conformer protocol and reactive-atom map: `rdkit_accessibility.method`.
- Global allowed/forbidden interpretation rules: `interpretation_contract`.

## Route and literature evidence

Selected route: `AIz-R01-LITEXP`. AiZynthFinder R01 directly matches the published pyrazole cyclocondensation; one stock diketone precursor is expanded as a separately labelled literature Claisen step. This hybrid route is not an entirely AI-predicted route.
AI route steps and literature-expanded steps are distinct. Report S01 as literature expansion; S02 as the AiZynthFinder R01 step matching the cited literature cyclocondensation.

### AIZ-R01-S01 — literature_expansion_not_ai_prediction
- Reaction SMILES: `CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1`
- Literature conditions: {"base":"sodium ethoxide in situ from sodium","equiv":1.4,"solvent":"absolute ethanol","temperature_c":25,"duration_h":3,"reactant_equiv":{"4-methylacetophenone":1.0,"ethyl trifluoroacetate":1.1}}
- Isolated literature yield: 100% (not an AI prediction).

### AIZ-R01-S02 — AiZynthFinder_R01_literature_matched
- Reaction SMILES: `Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1`
- Literature conditions: {"reactant_salt":"4-sulfamidophenylhydrazine hydrochloride","reactant_equiv":{"diketone":1.1,"hydrazine_hydrochloride":1.0},"solvent":"absolute ethanol","temperature_c":80,"duration_h":17,"concentration_m":0.08,"base":"not specified"}
- Isolated literature yield: 90% (not an AI prediction).

Route candidate comparison:
- `AIz-R01-LITEXP` (partial): R01 directly matches a literature-supported pyrazole cyclocondensation; its stock diketone leaf was expanded with a separately labelled literature Claisen step. R02 is the same diketone tautomer; R03 compresses several transformations; R04/R05 lack baseline condition validation.
AiZynthFinder R01–R05 source comparison (precursor structures, stock flags, and search scores are in `route.route_comparison`; original route JSON is hash-linked in `route.aizynthfinder_source`):
- AIz-R01 (raw tree 1): score=0.9976287063411217; precursors=NNc1ccc(S(N)(=O)=O)cc1 (in_stock=True; InChIKey=NBJSNAGTUCWQRO-UHFFFAOYSA-N); Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1 (in_stock=True; InChIKey=WRZMHTIRFOFFPY-UHFFFAOYSA-N); retrosynthetic edit=[cH:1]1[c:2][c:3](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>O=[CH:1][C:2][C:3](=O)[cH3:4].[N:5][N:6][cH3:7]
- AIz-R02 (raw tree 2): score=0.9976287063411217; precursors=NNc1ccc(S(N)(=O)=O)cc1 (in_stock=True; InChIKey=NBJSNAGTUCWQRO-UHFFFAOYSA-N); Cc1ccc(C(=O)C=C(O)C(F)(F)F)cc1 (in_stock=True; InChIKey=SLHAPDLXLHGRKY-UHFFFAOYSA-N); retrosynthetic edit=[cH:1]1[c:2][c:3](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>O=[C:3]([C:2]=[CH:1]O)[cH3:4].[N:5][N:6][cH3:7]
- AIz-R03 (raw tree 3): score=0.9976287063411217; precursors=CC(=O)c1ccc(C)cc1 (in_stock=True; InChIKey=GNKZMNRKLCTJAY-UHFFFAOYSA-N); CCOC(=O)C(F)(F)F (in_stock=True; InChIKey=STSCVKRWJPWALQ-UHFFFAOYSA-N); NNc1ccc(S(N)(=O)=O)cc1 (in_stock=True; InChIKey=NBJSNAGTUCWQRO-UHFFFAOYSA-N); retrosynthetic edit=[cH:1]1[c:3][c:2](-[cH3:4])[n:6](-[cH3:7])[n:5]1>>CCO[CH:1]=O.O=[C:2]([C:3])[cH3:4].[N:5][N:6][cH3:7]
- AIz-R04 (raw tree 4): score=0.9976287063411217; precursors=NS(=O)(=O)c1ccc(F)cc1 (in_stock=True; InChIKey=LFLSATHZMYYIAQ-UHFFFAOYSA-N); Cc1ccc(-c2cc(C(F)(F)F)n[nH]2)cc1 (in_stock=True; InChIKey=NQEFIPVOJGJVRG-UHFFFAOYSA-N); retrosynthetic edit=[c:1]([cH2:2])([cH2:3])-[n:5](:[NH:4])[cH2:6]>>F[c:1]([cH2:2])[cH2:3].[NH:4]:[n:5][cH2:6]
- AIz-R05 (raw tree 5): score=0.9976287063411217; precursors=Cc1ccc(-c2cc(C(F)(F)F)n[nH]2)cc1 (in_stock=True; InChIKey=NQEFIPVOJGJVRG-UHFFFAOYSA-N); NS(=O)(=O)c1ccc(Br)cc1 (in_stock=True; InChIKey=STYQHICBPYRHQK-UHFFFAOYSA-N); retrosynthetic edit=[c:1]([cH2:2])([cH2:3])-[n:5](:[NH:4])[cH2:6]>>Br[c:1]([cH2:2])[cH2:3].[NH:4]:[n:5][cH2:6]
Route comparison interpretation is linked to `route.route_interpretation` and the retained route analysis source; do not treat stock flags or state score as experimental validation.
SynthEx outcomes (failed/partial only; none is an adopted route):
- failed_execution: Analyst exhausted three response attempts without required <reaction_conditions> section. Reviewed route also contained unsupported generic sulfonamide cleavage and bare-H N-arylation fragments; do not adopt as a chemical route. Raw evidence: `raw/synthex_auto_20261214-144703/manifest.json`.
- partial: ReactionJSON-valid exocyclic remove_group operations were not sufficient to represent chemically complete transformations: no aryl leaving group/coupling handle for N-arylation and generic C-S cleavage. Critic's satisfactory verdict was a false positive against these chemical constraints; retain raw route, reject as experimental plan. Raw evidence: `raw/synthex_auto_20261214-144703/reviewed_routes.json`.

## Conditions: actual model outputs

Candidate scores are model scores, not reaction success probabilities or yield. ASKCOS temperatures are stored in Kelvin; Celsius is K − 273.15. ASKCOS `amt` is not verified experimental equivalents. Parrot provides no temperature for these runs; do not fill one.

### AIZ-R01-S01 / parrot — top 3
- rank 1: score=-2.2676; solvent=['CCOCC']; reagents=['Cl', 'C[O-].[Na+]']; temperature=not provided
- rank 2: score=-2.5014; solvent=['COC(C)(C)C']; reagents=['Cl', 'C[O-].[Na+]']; temperature=not provided
- rank 3: score=-2.9515; solvent=['C1CCOC1']; reagents=['[H-].[Na+]']; temperature=not provided
- Interpretation limit: Original model score; not a yield or calibrated experimental success probability. Raw: `raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S01/response.csv`.

### AIZ-R01-S02 / parrot — top 3
- rank 1: score=-1.2558; solvent=['CCO']; reagents=[]; temperature=not provided
- rank 2: score=-2.1196; solvent=['CCO']; reagents=['Cl']; temperature=not provided
- rank 3: score=-2.5905; solvent=['CO']; reagents=[]; temperature=not provided
- Interpretation limit: Original model score; not a yield or calibrated experimental success probability. Raw: `raw/conditions/parrot/AIz-R01-LITEXP/AIZ-R01-S02/response.csv`.

### AIZ-R01-S01 / askcos_context_recommender — top 3
- rank 1: score=0.03480020978320285; T=270.73 K / -2.42 °C; agents=CC(=O)c1ccc(C)cc1 [REACTANT; amt=1.0 None]; CCOC(=O)C(F)(F)F [REACTANT; amt=1.2264198064804077 None]; Cl [UNKNOWN; amt=1.8364770412445068 None]; COC(C)(C)C [UNKNOWN; amt=14.041703224182129 None]; CO[Na] [UNKNOWN; amt=1.3506088256835938 None]
- rank 2: score=0.030121426603923297; T=269.97 K / -3.18 °C; agents=CC(=O)c1ccc(C)cc1 [REACTANT; amt=1.0 None]; CCOC(=O)C(F)(F)F [REACTANT; amt=1.215440034866333 None]; CO [UNKNOWN; amt=12.066587448120117 None]; Cl [UNKNOWN; amt=1.2866345643997192 None]; COC(C)(C)C [UNKNOWN; amt=16.897350311279297 None]; CO[Na] [UNKNOWN; amt=1.4082540273666382 None]
- rank 3: score=0.014232483170678153; T=268.12 K / -5.03 °C; agents=CC(=O)c1ccc(C)cc1 [REACTANT; amt=1.0 None]; CCOC(=O)C(F)(F)F [REACTANT; amt=1.2283375263214111 None]; COC(C)(C)C [UNKNOWN; amt=15.605910301208496 None]; CO[Na] [UNKNOWN; amt=1.556790828704834 None]
- Interpretation limit: Original model score; not a yield or calibrated experimental success probability. Raw: `raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/response.json`.

### AIZ-R01-S02 / askcos_context_recommender — top 3
- rank 1: score=0.28865941850984633; T=301.81 K / 28.66 °C; agents=Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1 [REACTANT; amt=1.0 None]; NNc1ccc(S(N)(=O)=O)cc1 [REACTANT; amt=1.0 None]; [ClH] [REACTANT; amt=1.1013513803482056 None]; CCO [UNKNOWN; amt=35.12232208251953 None]
- rank 2: score=0.03330038195842342; T=299.11 K / 25.96 °C; agents=Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1 [REACTANT; amt=1.0 None]; NNc1ccc(S(N)(=O)=O)cc1 [REACTANT; amt=1.0 None]; [ClH] [REACTANT; amt=1.1154550313949585 None]; CCO [UNKNOWN; amt=26.834928512573242 None]; CCOC(C)=O [UNKNOWN; amt=101.86901092529297 None]
- rank 3: score=0.03227580546155031; T=298.64 K / 25.49 °C; agents=Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1 [REACTANT; amt=1.0 None]; NNc1ccc(S(N)(=O)=O)cc1 [REACTANT; amt=1.0 None]; [ClH] [REACTANT; amt=1.0871354341506958 None]; CCO [UNKNOWN; amt=28.606857299804688 None]; O [UNKNOWN; amt=231.06057739257812 None]
- Interpretation limit: Original model score; not a yield or calibrated experimental success probability. Raw: `raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S02/response.json`.

## Yield evidence

- AIZ-R01-S01: Yield-BERT raw standardized output `0.00802888534963131`; accepted AI yield `None`. No matching training scaler and target applicability evidence; do not convert to percent.
- AIZ-R01-S02: Yield-BERT raw standardized output `0.006726166699081659`; accepted AI yield `None`. No matching training scaler and target applicability evidence; do not convert to percent.

- DRFP target AI yield remains null for S01 and S02. Literature isolated yields are separate.
- Experiment05 model: scikit-learn RandomForestRegressor; DRFP settings `DRFP 2048-bit, default min_radius=0 radius=3 rings=true`; RF settings `{"n_estimators":120,"max_depth":20,"min_samples_leaf":3,"max_features":"sqrt","n_jobs":2,"random_state":42}`.
- Internal holdout {'train': 9564, 'test': 2391}: MAE 19.9857 percentage points, RMSE 23.8306, R² 0.07825; training-mean baseline MAE 20.9479, RMSE 24.8301, R² -0.00069.
- Dataset audit `jablonkagroup/uspto_yield raw_data` revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`: 36564 source rows; internal evaluated train/test 9564/2391. Official split duplication makes official split metrics unusable; internal holdout is exploratory.
- The metrics are not target-specific calibration. Sparse reaction-family support and low/moderate nearest-neighbor similarity make both target predictions inapplicable.

## MOPAC values: keep executions separate

PM6/COSMO descriptors are not reaction barriers, yield evidence, or proof of full optimization. `initial_experiment02` and `followup_experiment03` are separate runs. For the follow-up, present the lowest-GNORM recorded attempt per molecule and retain the attempt identity; no result meets GNORM 0.1.

- Initial E02 `celecoxib`: ΔHf -173.31626 kcal/mol; HOMO -9.477 eV; LUMO -1.319 eV; gap 8.158000000000001 eV; GNORM 6.35967 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Initial E02 `4-methylacetophenone`: ΔHf -37.40077 kcal/mol; HOMO -9.81 eV; LUMO -0.72 eV; gap 9.09 eV; GNORM 0.30596 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Initial E02 `ethyl trifluoroacetate`: ΔHf -250.89123 kcal/mol; HOMO -11.948 eV; LUMO -0.61 eV; gap 11.338000000000001 eV; GNORM 0.88204 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Initial E02 `4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione`: ΔHf -220.72638 kcal/mol; HOMO -9.945 eV; LUMO -1.157 eV; gap 8.788 eV; GNORM 1.26959 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Initial E02 `4-sulfamidophenylhydrazine`: ΔHf -60.33245 kcal/mol; HOMO -8.858 eV; LUMO -0.546 eV; gap 8.312000000000001 eV; GNORM 9.28653 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Initial E02 `hydrogen chloride`: ΔHf -36.23526 kcal/mol; HOMO -11.744 eV; LUMO 2.561 eV; gap 14.305 eV; GNORM 1.80826 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True.
- Follow-up E03 `celecoxib` selected by original analysis as `ARC EF retry 2 (LET DDMIN=0)`: ΔHf -173.2166 kcal/mol; HOMO -9.488 eV; LUMO -1.318 eV; gap 8.17 eV; GNORM 0.59832 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.
- Follow-up E03 `4-methylacetophenone` selected by original analysis as `ARC EF retry 2 (LET DDMIN=0)`: ΔHf -37.32308 kcal/mol; HOMO -9.808 eV; LUMO -0.717 eV; gap 9.091 eV; GNORM 0.24989 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.
- Follow-up E03 `ethyl trifluoroacetate` selected by original analysis as `ARC BFGS retry 1`: ΔHf -250.89355 kcal/mol; HOMO -11.947 eV; LUMO -0.61 eV; gap 11.337 eV; GNORM 0.41486 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.
- Follow-up E03 `4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione` selected by original analysis as `ARC EF retry 2 (LET DDMIN=0)`: ΔHf -221.68246 kcal/mol; HOMO -9.953 eV; LUMO -1.133 eV; gap 8.82 eV; GNORM 0.50798 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.
- Follow-up E03 `4-sulfamidophenylhydrazine` selected by original analysis as `ARC EF retry 2 (LET DDMIN=0)`: ΔHf -60.622 kcal/mol; HOMO -8.839 eV; LUMO -0.583 eV; gap 8.256 eV; GNORM 1.34845 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.
- Follow-up E03 `hydrogen chloride` selected by original analysis as `Experiment02`: ΔHf -36.23526 kcal/mol; HOMO -11.744 eV; LUMO 2.561 eV; gap 14.305 eV; GNORM 1.80826 kcal mol⁻¹ Å⁻¹; SCF=True; normal end=True; GNORM target met=False.

## EPI Suite estimates and compound states

EPI values are predictions; database references are separate. Pure-compound MP/BP comparisons do not determine solution phase, solubility, reaction success, or thermal stability. Hydrazine free base and hydrochloride must not be conflated.

- Ethyl trifluoroacetate (CAS 383-63-1; `CCOC(=O)C(F)(F)F`): predicted MP -85.17 °C; predicted BP 60.16 °C; EPI database MP/BP None/61 °C; water solubility estimate 8063.0 mg/L. Source: `analysis/experiment08/raw/episuite/experiment08_ethyl_trifluoroacetate_epi_summary.txt`.
- 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione (CAS 720-94-5; `Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1`): predicted MP 56.47 °C; predicted BP 268.17 °C; EPI database MP/BP None/None °C; water solubility estimate 1388.0 mg/L. Source: `analysis/experiment08/raw/episuite/experiment08_diketone_epi_summary.txt`.
- 4-sulfamidophenylhydrazine free base (CAS 4392-54-5; `NNc1ccc(S(N)(=O)=O)cc1`): predicted MP 131.93 °C; predicted BP 351.92 °C; EPI database MP/BP None/None °C; water solubility estimate 258800.0 mg/L. Source: `analysis/experiment08/raw/episuite/experiment08_sulfamidophenylhydrazine_freebase_epi_summary.txt`.
- 4-methylacetophenone (CAS 122-00-9; `CC(=O)C1=CC=C(C)C=C1`): predicted MP 7.85 °C; predicted BP 209.72 °C; EPI database MP/BP 28.0/226.0 °C; water solubility estimate None mg/L. Source: `analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt`.
- Celecoxib (CAS 169590-42-5; `CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F`): predicted MP 212.62 °C; predicted BP 500.04 °C; EPI database MP/BP 158/None °C; water solubility estimate None mg/L. Source: `analysis/experiment06/epi_suite/celecoxib_epiw_summary_transcription.txt`.
- Celecoxib (Experiment06, reused): {"log_kow":{"value":3.47,"unit":"dimensionless","method":"KOWWIN v1.68"},"boiling_point":{"value":500.04,"unit":"deg C","method":"MPBPWIN v1.43; adapted Stein & Brown"},"melting_point":{"value":212.62,"unit":"deg C","method":"MPBPWIN v1.43; mean of weighted MP"},"vapor_pressure_25C":[{"value":1.19e-09,"unit":"mm Hg","method":"MPBPWIN modified Grain"},{"value":1.59e-07,"unit":"Pa","method":"MPBPWIN modified Grain"}],"subcooled_liquid_vapor_pressure_25C":[{"value":2.74e-08,"unit":"mm Hg","method":"MPBPWIN Mod-Grain"},{"value":3.65e-06,"unit":"Pa","method":"MPBPWIN Mod-Grain"}],"water_solubility":{"value":4.341,"unit":"mg/L at 25 deg C","method":"WSKOW v1.42","input_log_kow":3.47,"raw_path":"analysis/experiment06/epi_suite/wskowwin_v1.42_celecoxib.dat","previously_not_run":true},"reported_experimental_database_melting_point":{"value":158,"unit":"deg C","note":"EPI output labels this experimental database value; not a model prediction and not independently verified here."}} Source: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/experiment06_results.json`.

## Structure, accessibility, and analysis limits

- RDKit method and atom mapping: `school_handoff\structures\celecoxib_route_structures_3d.sdf`; ETKDGv3 seed 20261216; conformer selection is per molecule and recorded in `rdkit_accessibility.method.molecule_atom_maps`. Atom indices are zero-based; MOPAC charge indices are one-based.
- Access summary: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_summary.csv`. This is intramolecular geometry only, not intermolecular docking, reaction rate, regioselectivity, or yield.
- Accessibility CSV columns below are model-derived geometric descriptors across selected conformers. At carbonyls, approach directions are the two BD107 plane vectors; only the listed atom and bonded-atom exclusions apply.

| Molecule/site | Direction | Path Å | Conformers | Median nearest Å | Minimum nearest Å | Median heavy atoms within 2 Å |
|---|---|---:|---:|---:|---:|---:|
| 4-methylacetophenone / alpha_C | alpha_C_outward | 1.5 | 1 | 3.79 | 3.79 | 0.0 |
| 4-methylacetophenone / alpha_C | alpha_C_outward | 2.0 | 1 | 4.272 | 4.272 | 0.0 |
| 4-methylacetophenone / alpha_C | alpha_C_outward | 2.5 | 1 | 4.758 | 4.758 | 0.0 |
| 4-methylacetophenone / alpha_C | alpha_C_outward | 3.0 | 1 | 5.214 | 5.214 | 0.0 |
| 4-methylacetophenone / alpha_C | alpha_C_outward | 4.0 | 1 | 6.107 | 6.107 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_1 | N_outward | 1.5 | 3 | 3.814 | 3.803 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_1 | N_outward | 2.0 | 3 | 4.291 | 4.266 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_1 | N_outward | 2.5 | 3 | 4.741 | 4.682 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_1 | N_outward | 3.0 | 3 | 5.174 | 5.112 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_1 | N_outward | 4.0 | 3 | 6.071 | 6.006 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_2 | N_outward | 1.5 | 3 | 2.855 | 2.854 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_2 | N_outward | 2.0 | 3 | 3.147 | 3.146 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_2 | N_outward | 2.5 | 3 | 3.487 | 3.486 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_2 | N_outward | 3.0 | 3 | 3.863 | 3.861 | 0.0 |
| 4-sulfamidophenylhydrazine / hydrazine_N_2 | N_outward | 4.0 | 3 | 4.683 | 4.681 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side-1 | 1.5 | 10 | 1.967 | 1.81 | 1.0 |
| diketone / carbonyl_C_1 | BD107_side-1 | 2.0 | 10 | 1.808 | 1.457 | 1.0 |
| diketone / carbonyl_C_1 | BD107_side-1 | 2.5 | 10 | 1.781 | 1.213 | 1.0 |
| diketone / carbonyl_C_1 | BD107_side-1 | 3.0 | 10 | 1.891 | 1.148 | 1.0 |
| diketone / carbonyl_C_1 | BD107_side-1 | 4.0 | 10 | 2.425 | 1.585 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side1 | 1.5 | 10 | 2.736 | 1.83 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side1 | 2.0 | 10 | 2.988 | 1.484 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side1 | 2.5 | 10 | 3.297 | 1.247 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side1 | 3.0 | 10 | 3.649 | 1.186 | 0.0 |
| diketone / carbonyl_C_1 | BD107_side1 | 4.0 | 10 | 4.438 | 1.616 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side-1 | 1.5 | 10 | 2.354 | 2.29 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side-1 | 2.0 | 10 | 2.473 | 2.422 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side-1 | 2.5 | 10 | 2.666 | 2.587 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side-1 | 3.0 | 10 | 2.946 | 2.647 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side-1 | 4.0 | 10 | 3.654 | 3.015 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side1 | 1.5 | 10 | 2.299 | 2.29 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side1 | 2.0 | 10 | 2.476 | 2.422 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side1 | 2.5 | 10 | 2.666 | 2.567 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side1 | 3.0 | 10 | 2.946 | 2.62 | 0.0 |
| diketone / carbonyl_C_2 | BD107_side1 | 4.0 | 10 | 3.655 | 2.987 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side-1 | 1.5 | 3 | 2.53 | 2.488 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side-1 | 2.0 | 3 | 2.759 | 2.707 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side-1 | 2.5 | 3 | 3.052 | 2.995 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side-1 | 3.0 | 3 | 3.395 | 3.212 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side-1 | 4.0 | 3 | 4.176 | 3.802 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side1 | 1.5 | 3 | 2.53 | 2.488 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side1 | 2.0 | 3 | 2.759 | 2.707 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side1 | 2.5 | 3 | 3.053 | 2.994 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side1 | 3.0 | 3 | 3.395 | 3.213 | 0.0 |
| ethyl_trifluoroacetate / carbonyl_C | BD107_side1 | 4.0 | 3 | 4.176 | 3.802 | 0.0 |

### Verified literature source

- `SR2021`: DOI [10.1039/D0RE00346H](https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h); scope: 두 주요 반응 단계. 4-sulfamidophenylhydrazine hydrochloride는 투입물로 취급하며 그 전구체 제조는 이 경로의 수율에 합산하지 않는다.. This is literature evidence, not an AI inference.

## Additional analysis scope

- Discovery Studio: Experiment06 CPK/structure visualization evidence only; Experiment08 later viewport black-render failure remains a separate failed attempt. It did not calculate reaction centers, transition states, energy, or quantitative accessibility.
- Same-model OpenCode/Pi/Feynman comparison: not performed; no comparable no-cost/common-provider permission confirmed.

## Source hash registry

- `integrated_results`: `runs/celecoxib-20261214-experiment01-askcos-local/results.json` — SHA-256 `0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456`
- `integrated_manifest`: `runs/celecoxib-20261214-experiment01-askcos-local/manifest.json` — SHA-256 `2c0afe3e894085bfc06850584e5ccc53470e1617c465a7f3bd4807f6f177bd02`
- `route_manifest`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figure_manifest.json` — SHA-256 `c069a3b3eca91d8323a2dfb53198587d4d0d3f82f145afa12d0dea781a28a8de`
- `aizynthfinder_routes`: `runs/celecoxib-20261214-experiment01-askcos-local/raw/aizynthfinder/route_reactions.json` — SHA-256 `0852fb03da1028d1d931ee98a7ccfcb8f35f832af5eada592a0be1f895bc6df8`
- `aizynthfinder_route_analysis`: `runs/celecoxib-20261214-experiment01-askcos-local/raw/aizynthfinder/route_analysis.md` — SHA-256 `4338c3f6a6ff4420532fb1a7104aa5493b6185a161f93004d028f1defe619663`
- `conditions`: `runs/celecoxib-20261214-experiment01-askcos-local/results.json` — SHA-256 `0cd664cad9947d96efb4e2ff764c0e213c14d85ee2bc257c19f5e799666ed456`
- `yieldbert_raw`: `runs/celecoxib-20261214-experiment01-askcos-local/raw/yields/yieldbert_uspto_milligram_exploratory.json` — SHA-256 `f9b80b8b9c52a476817e4d41abcb5529fb873156cfd2bba5b231dda9e1769a3f`
- `drfp_metrics`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_rf_metrics.json` — SHA-256 `79147366438b67fe6f1bcc108f0c07ad8748f150956f60eab97b48de6d82ddca`
- `drfp_domain`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/drfp_domain_summary.json` — SHA-256 `3bf57c52a98856c41736f23a580dee79e8ee8c8982834da39606df8cc378bee8`
- `drfp_audit`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/uspto_yield_audit.json` — SHA-256 `868158f6d116ca2c3db0e5ecb543d6c7e85af543d6bba08db31846e6cc6f93ed`
- `mopac_initial`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/mopac/parsed/mopac_results.json` — SHA-256 `ce5b6547a20e77d666c4872492d89fabf3951a28684b15bae63230bf80b2f956`
- `mopac_followup`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment03/mopac_best_results.json` — SHA-256 `82170d1a0634904519734775646cd66ae5d5ea2a38914125a6d737061943763f`
- `epi`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/epi_properties.json` — SHA-256 `63b39915c269c95da57a4ecdd1dbc5ba366ea68ca5e40f5122acf6ef03983440`
- `epi_temperature`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/epi_temperature_comparison.csv` — SHA-256 `ea1bdd60ba3bfdabc5beab1edb896fed2cf24173899824a1456720935ecca5cc`
- `accessibility`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/approach_accessibility_summary.csv` — SHA-256 `536fa3ca3cfcbe367a99025cb2bf01bef3258e7323056da1a102c519cd54d0e7`
- `atom_mapping`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/accessibility/atom_mapping_and_method.json` — SHA-256 `2ea08fea5db14771fcdf5f43250cfb6081b2165b4714ef96c27c82c1859bce81`
- `experiment06`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment06/experiment06_results.json` — SHA-256 `33bd676e602e89e9d085d040d363e067a076c667c18b36db07cf5871b7064c18`
- `experiment08`: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/experiment08_results.json` — SHA-256 `17f3c55c4592cee1be3c63453682ca1f0c03f8462be1f45b55874e5c0679e88e`

## Non-negotiable interpretation

- AI yield acceptance is null for S01/S02. Literature isolated yields are separate evidence.
- Use Experiment03 MOPAC follow-up values as selected comparisons while presenting Experiment02 initial values separately; no selected GNORM meets 0.1.
- EPI Suite figures are estimates and pure-compound phase comparisons do not prove solution behavior.
- Discovery Studio images are qualitative visualizations; RDKit accessibility is a separate computation.
- Parrot temperature is not available; ASKCOS amount is not verified experimental stoichiometry.
