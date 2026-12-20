# Experiment05 notebook follow-up — 2026-12-14

## Scope

Resumed the existing Celecoxib run without rerunning AiZynthFinder, ASKCOS, Parrot, SynthEx, or MOPAC. No package, model checkpoint, or new environment was installed. API calls were not made.

## USPTO yield dataset

Downloaded the three `raw_data` Parquet files from the pinned Hugging Face revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`. All expected byte sizes and recorded SHA-256 values matched. Total source data: 14,327,237 bytes; 36,564 records (12,188 per named split). The data remains outside the repository and handoff ZIP because the dataset card says CC0 while the parent ChemPile-LIFT record says CC BY-NC-SA 4.0; provenance is unresolved, so this use is restricted to local academic, non-commercial analysis and no source rows or fitted model weights are redistributed.

All 36,564 reaction SMILES parsed with RDKit (100%). No missing yield values. `yield` equals the arithmetic mean of `CalculatedYield` and `TextMinedYield`; labels are percentage points and are patent-text-derived/noisy, not experimental ground truth. 699/36,564 labels are outside 0–100%. The official train/validation/test reaction inputs and label values are identical row-for-row (12,188 repeated rows per split), so their official held-out metrics are leakage-contaminated and unusable. Each split has no within-split duplicate after canonicalization.

Coarse SMARTS screen, using only the train split: 95 Claisen-like rows and 14 pyrazole cyclocondensation-like rows. These are candidate counts, not expert annotations. The local DRFP 2048-bit/Tanimoto top-neighbor maxima were 0.274 for S01 and 0.386 for S02.

A limited CPU RandomForest was fitted on 11,955 valid train-split rows with yields in [0,100], and evaluated on a new seeded (42) internal random 80:20 holdout (9,564/2,391). Test metrics were MAE 19.99, RMSE 23.83, R² 0.078; train-mean baseline MAE 20.95, RMSE 24.83, R² -0.001. The modest improvement and sparse target-class coverage do not support target-specific yields. **No numerical DRFP yield is adopted for S01 or S02; both remain null.** Fit/predict took 5.79 s; DRFP extraction took 286.95 s. CPU only, two RF workers. Fingerprint matrix size was about 23.35 MiB; sampled process working set was 61.6–82.6 MiB, not a guaranteed peak.

## Yield-BERT

The existing raw standardized outputs remain 0.0080288853 (S01) and 0.0067261667 (S02). The exact checkpoint-training split/scaler and inverse transform were not recovered, and the newly downloaded derived dataset is not the matching Yield-BERT milligram data. Valid yield percentages remain null.

## EPA EPI Suite downloads — execution withheld

Downloaded only the EPA-linked v4.11 self-extracting EXE and July 2017 update ZIP (sizes and SHA-256 in `download_verification.json`). No official SHA-256 was published in the cited EPA page. The EXE is Authenticode `NotSigned`; the ZIP was not extracted. AhnLab V3 Lite service is running, but no fresh scan outcome could be confirmed from local logs; the Windows Defender API reports disabled. Therefore, the EXE was not extracted or run, the ZIP was not extracted, and installation/MPBPWIN inference were not attempted. A separate user decision is required to proceed despite unsigned/unverifiable files, and a scan result should first be supplied. The EPA source itself does not establish harmlessness.

## Discovery Studio and harnesses

No BIOVIA registration or personal data was submitted. The official Visualizer download remains registration-gated; actual installer size/signature were not available without that step. Full-product system requirement sources are not enough to confirm the free Visualizer on Windows 11 Home. No download/install was attempted.

Pi and Feynman npm package-to-upstream links are official, but the professor's lecture source was not present locally, so exact course identity could not be verified. No package was downloaded or installed. No Solar Pro 4 or other model calls were made because cost, quota, and provider mapping remain unverified; reserve usage for final report generation.

## Storage and deliverables

C: free space before downloads was 198.72 GiB; after the three Parquet files and EPI pair it was 198.60 GiB, above the 100 GiB floor. Dataset analysis and CPU computation ran in existing Python 3.11.18 environments. Details, scripts, hashes, and limitations are in the adjacent JSON files. The final Solar Pro 4 report was not written.

## Source references

- Dataset and displayed CC0 label: https://huggingface.co/datasets/jablonkagroup/uspto_yield
- Parent dataset license provenance: https://huggingface.co/datasets/jablonkagroup/chempile-lift
- Yield-BERT/USPTO data exploration and scale-specific train/test preparation: https://rxn4chemistry.github.io/rxn_yields/uspto_data_exploration/
- EPA official EPI Suite v4.11 distribution, terms and installation instructions: https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411
- BIOVIA Visualizer download and registration page: https://discover.3ds.com/discovery-studio-visualizer-download
- BIOVIA 2023 SP1 system requirements: https://www.3ds.com/fileadmin/PRODUCTS-SERVICES/BIOVIA/PDF/biovia-system-requirements-discovery-studio-2023.pdf

## Figures

- `drfp_holdout_vs_baseline.png` compares the exploratory holdout MAE/RMSE with the train-mean baseline.
- `drfp_domain_support.png` shows only coarse reaction-class counts and nearest-neighbor similarity; it contains no yield predictions.
