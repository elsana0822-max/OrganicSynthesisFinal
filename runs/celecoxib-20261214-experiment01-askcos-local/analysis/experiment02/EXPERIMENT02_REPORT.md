# Experiment02 review: yield models, MOPAC and result consistency

Run: `celecoxib-20261214-experiment01-askcos-local` · Parent run: `celecoxib-20261214-experiment01`. Parent files are preserved.

## Yield-model conclusion

| Route step | Literature isolated yield | Yield-BERT raw output | Accepted AI yield | DRFP yield |
|---|---:|---:|---:|---:|
| AIZ-R01-S01 (Claisen) | 100% (literature) | 0.0080288853 standardized value | — | — (BH regressor OOD) |
| AIZ-R01-S02 (pyrazole cyclocondensation) | 90% (literature) | 0.0067261667 standardized value | — | — (BH regressor OOD) |

The `rxn_yields` training implementation takes the selected USPTO milligram random-split training labels, calculates their mean and sample standard deviation, then standardizes train/test labels. The raw output values above cannot be read as fractions or percentages. The exact training split and its scaler were unavailable locally; the documented Box data endpoint returned 404 in the previous read-only check. No reverse scaling was attempted. Even with an exact inverse scaler, these Claisen/pyrazole reactions have no established checkpoint-domain validation. The public `drfp` repo defines the fingerprint, not a yield model. The local XGBoost checkpoint is Buchwald–Hartwig-specific; AZ files present locally are data/features for training, not a broad-domain pretrained checkpoint. No new model, data or training was introduced.

## MOPAC PM6/COSMO

The verified v23.2.6 `mopac.exe` SHA-256 is `0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967`. The release ZIP SHA-256 previously rechecked against the official v23.2.6 release asset was `7a6ff27cfd3b7653ca6c60798bba6a0bbd36c9a65d3e18efb0975ab7f3d97da5`. The user reports a full V3 scan found no additional detections; this is recorded as user-reported, not as an independently read V3 event log. The flagged `mopac-bz.exe` remained excluded. The official v23.2.6 CMake sets `BUILD_BZ` off by default and creates BZ conditionally; official BZ docs describe periodic Brillouin-zone work. No BZ file was restored or used. The MOPAC keyword is `EPS=78.4` (which activates COSMO); `COSMO` is not a separate keyword, and `CHARGES` is a diagnostic that deliberately ends the calculation. Production runs therefore used `PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)`. Two failed keyword-diagnostic attempts and one long-path failure are preserved in calculation folders/log records; successful outputs are separate.

No software or model checkpoint was downloaded for Experiment02. Previously recorded free space before resuming was 199.14 GiB; current C: free space is 198.72 GiB. The observed difference is not attributed solely to these calculation files.

| Structure | Formula | ΔHf (kcal/mol) | HOMO (eV) | LUMO (eV) | Gap (eV) | Final GNORM | GNORM≤0.1 | SCF / output |
|---|---|---:|---:|---:|---:|---:|:---:|---|
| celecoxib | C17H14F3N3O2S | -173.316 | -9.477 | -1.319 | 8.158 | 6.360 | no | SCF converged; normal output |
| 4-methylacetophenone | C9H10O | -37.401 | -9.810 | -0.720 | 9.090 | 0.306 | no | SCF converged; normal output |
| ethyl trifluoroacetate | C4H5F3O2 | -250.891 | -11.948 | -0.610 | 11.338 | 0.882 | no | SCF converged; normal output |
| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | C11H9F3O2 | -220.726 | -9.945 | -1.157 | 8.788 | 1.270 | no | SCF converged; normal output |
| 4-sulfamidophenylhydrazine | C6H9N3O2S | -60.332 | -8.858 | -0.546 | 8.312 | 9.287 | no | SCF converged; normal output |
| hydrogen chloride | HCl | -36.235 | -11.744 | 2.561 | 14.305 | 1.808 | no | SCF converged; normal output |

MOPAC normal termination/SCF success does not mean the requested `GNORM=0.1 kcal mol⁻¹ Å⁻¹` criterion was reached: none of the six outputs met it. Celecoxib’s L-BFGS output reports Herbert’s termination test satisfied but final GNORM 6.35967 (1.00555 per atom); an independent EF retry ended with GNORM 8.94774 and BFGS retry with 9.56671, so the initial L-BFGS ARC is retained with explicit partial-convergence status. The others report final gradient norms in the CSV. These calculated descriptors describe the stated isolated molecular representations in implicit water; they are not activation energies, reaction yields, experimental solubility, pKa or proof of reaction feasibility. The source SDF encodes the hydrazine and HCl as separate neutral components; MOPAC analyzed them separately as encoded, not as a validated salt aggregate. The teaching O–H pKa protocol was not applied.

RDKit MMFF94 geometry optimization only provided starting coordinates. MOPAC ARC geometries were converted to SDF after exact atom-order/count matches against the source SDF. The 3D figure is a Matplotlib rendering of MOPAC ARC coordinates, not Discovery Studio.

## Temperature and condition comparison

The source data remain in `../results.json` and raw JSON/CSV paths. ASKCOS temperatures are returned in kelvin and converted by °C = K − 273.15. Parrot USPTO outputs no temperature for either step. Scores are model-specific and are not compared across ASKCOS and Parrot or treated as yield/success probability.

| Step | Model | Leading condition evidence | Literature comparison |
|---|---|---|---|
| S01 | ASKCOS FP | Rank 1: 270.732 K = −2.418 °C; role-unknown agents include MTBE-like `COC(C)(C)C`, sodium methoxide representation `CO[Na]`, and `Cl` (RDKit HCl representation); no assigned solvent/catalyst. | Literature: sodium ethoxide in absolute ethanol, 25 °C, 3 h. Solvent/base and temperature differ; top candidate needs manual review. |
| S01 | Parrot USPTO | Rank 1: diethyl ether + sodium methoxide plus `Cl` (RDKit HCl representation); no temperature. Other candidates include MTBE/NaOMe and THF/NaH. | No exact reproduction of literature ethanol/sodium ethoxide condition; source role is retained. |
| S02 | ASKCOS FP | Rank 1: 301.810 K = 28.660 °C; ethanol appears as `UNKNOWN`, HCl is an explicit reactant; ranks 2–3 also include ethyl acetate or water. | Literature: absolute ethanol, 80 °C, 17 h, hydrazine hydrochloride. Ethanol aligns, temperature is 51.34 °C lower, rank-1 roles/amounts still need review. |
| S02 | Parrot USPTO | Rank 1: ethanol, no listed additional reagent, no temperature. | Solvent aligns with literature, but omitted salt/reagent and temperature make it incomplete for protocol reproduction. |

RDKit 2023.09.6 parses model token `Cl` as a neutral HCl representation with one implicit hydrogen (formula HCl), not chloride `[Cl-]` and not a radical. The model's original role labels (including ASKCOS `UNKNOWN`) are retained; do not infer reagent identity from the token alone or fill missing conditions from score ranking.

![ASKCOS and literature temperature comparison](askcos_literature_temperature_comparison.png)

## Structure identity and model result integrity

RDKit 2023.09.6: formula `C17H14F3N3O2S` and InChIKey `RZEKVGVHFLEQIL-UHFFFAOYSA-N`; both match the fixed Celecoxib identity. The follow-on manifest now identifies `celecoxib-20261214-experiment01-askcos-local` and source commit `3617b01d0b77ecc5a42826b5137d0a8776f77ec9`; its parent remains `celecoxib-20261214-experiment01`. Existing AI route IDs, reaction SMILES, raw ASKCOS/Parrot records and literature expansion are preserved. `ready_for_report` in the regenerated bundle indicates evidence coverage only, not chemical validation or completed experiment.

## EPI Suite and Discovery Studio

Neither program was installed or executed. EPA still lists EPI Suite v4.11 and its stated Windows requirements cover legacy Windows releases; compatibility and installation prerequisites should be checked on the school computer before use. BIOVIA offers a free Discovery Studio Visualizer through a registration/download form; advanced Discovery Studio is paid. No installer or account request was performed. Use the school task list; do not label RDKit/Matplotlib figures as Discovery Studio.

## Reproducibility files

- MOPAC inputs, process execution metadata, stdout/stderr, `.out`, `.arc`: `mopac/calculations/`.
- Sequential reproducibility runner (refuses nonmatching executable hash and output overwrite): `scripts/run_experiment02_mopac.ps1`; it was added but not rerun during bundle preparation.
- Final corrected starting geometries and preparation manifest: `mopac/preparation_v3/`; earlier failed preparation attempt is retained under `preparation_v2/` and `preparation_attempt1.error.txt`.
- Parsed energies, orbitals, gradients and charges: `mopac/parsed/`.
- Security provenance and excluded BZ scope: `mopac/security_review.json`.
- Atom-order-verified MOPAC ARC final-geometry SDF (GNORM target unmet): `mopac/parsed/mopac_pm6_cosmo_arc_final_geometries.sdf`.
- Condition candidate table: `condition_candidates_comparison.csv`.
- Yield review and checkpoint file hashes: `yield_model_assessment.json`, `yieldbert_checkpoint_files.sha256` (weights themselves are not included in GitHub handoff bundles).
- Structure and chlorine-token checks: `structure_validation.json`, `chlorine_smiles_semantics.json`.
- Figures: temperature comparison, descriptor/gradient plot, MOPAC 3D preview.
