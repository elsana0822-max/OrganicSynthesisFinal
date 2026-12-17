# Report writing rules

This reference governs academic prose, evidence distinction, formatting, and review. The Skill and current report facts are authoritative. Target-specific facts below apply only if `target.target_id == "celecoxib"`; never transfer them to another compound. The Solar model writes the academic narrative and chemical interpretation. Deterministic code may select hash-bound facts, insert required figures, format the DOCX, render PDF, and validate files; it must not rewrite the author's prose.

## Purpose, length, and style

Explain why the compound was selected, how AI route search and literature comparison relate, what each condition model returned, whether a numerical yield can be adopted, and what additional analyses do and do not establish. Discuss chemical meaning and limitations rather than listing tool outputs.

Write a Korean academic report in plain declarative style. Distinguish a model proposal, a literature observation, a program's internal reference value, and chemical interpretation. Do not claim that an experiment was performed when only predicted or literature results exist. Never invent a number, unit, citation, reaction condition, mechanism detail, or figure. Cite only sources actually inspected and connect claims to the repository's relative evidence paths in the separate review/reproducibility record; do not put full file paths or SHA-256 strings in the paper.

Use A4, 20 mm margins, and 11 pt body text. Aim for 15–18 pages; 20 pages is the absolute limit including references and any appendix. Omit a separate cover, contents, abstract, long summary, submitter placeholders, verbose hash/path appendices, repeated conclusion, empty pages, and needless page breaks. Keep all required chemistry, measured/model numbers, limitations, and figures; reduce redundant prose first. Tables have at most six columns, readable widths, non-splitting rows, and repeating header rows. Keep long interpretation in prose, not narrow cells. Use a single Solar-authored body for DOCX and PDF. Do not shrink text below 11 pt to meet the page limit.

## Writing from evidence

Before drafting, read `report_facts.json`, `report_facts.md`, `report_outline.md`, and `required_figures.json` from the verified current handoff. `report_facts.json` is the single-value selection map derived from original run data. Each fact links to source paths and hashes and marks selected versus comparison runs and allowed/forbidden interpretation. Confirm the selected value against the linked source before citing it. If an inconsistency appears, stop using the disputed value and preserve the original experiment record; do not alter source results to fit prose.

Use the exact headings in `report_outline.md`. At minimum the paper should cover compound selection, models and methods, route/mechanism, S01 and S02 conditions/properties, yield/model applicability, MOPAC, structural/accessibility analysis, integrated discussion, conclusion, and references. In the integrated discussion, state which steps are chemically reviewable and what still needs experimental verification. Do not make reaction feasibility or yield claims from a single descriptor.

## Celecoxib evidence contract

This subsection applies only to the retained Celecoxib run and must remain consistent with its source records.

### Route and reaction chemistry

- The representative route is `AIz-R01-LITEXP`, but its provenance is hybrid. S02 is the AiZynthFinder R01 pyrazole-forming disconnection matched to literature. S01 is a separately labelled literature Claisen expansion of the diketone stock leaf, not an independent AiZynthFinder prediction.
- Compare AiZynthFinder R01–R05 from the original tree and reaction structures. Explain why R01 was selected; identify R02 as a diketone tautomer alternative, R03 as a compressed multi-transformation proposal, and R04/R05 by their recorded route/stock/validation limitations. Do not present the literature-expanded two-step sequence as a wholly AI-predicted route.
- Show the two verified forward reaction SMILES and correctly connected structures. S01 forms the β-diketone through enolate formation/acyl substitution. Explain the base's role as a chemistry interpretation, not a model-generated mechanism. S02 forms the substituted pyrazole by hydrazine condensation/cyclization and dehydration; connect pyrazole N1/C3/C5 substituents and retained sulfonamide to the final structure. Discuss possible regioisomers without asserting selectivity from connectivity alone.
- Keep `Cl`, `[ClH]`, `[Cl-]`, and `[Cl]` chemically distinct. A SMILES token does not by itself prove the experimental reagent's ionic/radical form. Literature's hydrazine hydrochloride salt is not the same material as the EPI neutral free-base proxy.
- SynthEx is a retained failed/partial run. Explain the rejected aromatic bond edit and incomplete stock/completion results from its original logs. Do not call the partial graph a complete route or run SynthEx again.

### Reaction conditions

- For S01 and S02, report each ASKCOS and Parrot top-three candidate with the original component fields and original score. Explain that scores are model rankings, not success probabilities or yields; do not compare the two models' scores as one scale.
- Preserve ASKCOS temperature in its original Kelvin field and show independently checked Celsius conversion only as a separate derived value. Do not interpret `amt` as experimental equivalents unless the original unit and semantics establish that interpretation.
- Parrot did not provide usable temperature for these inputs. Leave temperature absent; do not fill from ASKCOS or literature.
- Discuss methanol, solvent, reagent, salt, and acid/base compatibility from each actual candidate. A token `Cl` is not sufficient evidence to call it chloride ion or chlorine radical. Compare model candidates with the literature recipe without making an unsupported direct model-accuracy claim.

### Yield and DRFP

- Yield-BERT outputs `0.0080288853` (S01) and `0.0067261667` (S02) are standardized regression outputs, not percentages. The matching checkpoint training split/scaler for inverse transformation was not recovered; retain accepted AI yield as `null`.
- DRFP is a fingerprint, not a yield model. Distinguish the existing Buchwald–Hartwig XGBoost model from Experiment05's exploratory Random Forest. Experiment05 used the train split after canonical-reaction deduplication, 11,955 candidate rows with 9,564 training and 2,391 internal test rows, a seeded 42 split, 2,048-bit DRFP (radius 3, rings enabled), and a 120-tree RandomForest (`max_depth=20`, `min_samples_leaf=3`, `max_features=sqrt`). Report the original metrics: MAE 19.9857 and RMSE 23.8306 percentage points, R² 0.07825; mean baseline MAE 20.9479, RMSE 24.8301, R² -0.00069. These are internal holdout results, not official USPTO-split performance; the published split was duplicated/leaky in this acquisition.
- Include the Claisen and pyrazole candidate counts (95 and 14), nearest-neighbor support and both actual DRFP figures. State why this generic patent-derived model is not calibrated to the two target steps. Accepted AI yields for both steps remain null. Literature isolated yields of 100% and 90% are separate literature observations, never AI predictions.

### MOPAC

- Present Experiment02 initial and Experiment03 follow-up values separately, per compound and per execution. Where reporting selected follow-up descriptors, use values from that same attempt; do not mix heat of formation, HOMO/LUMO/gap, partial charge, coordinates, or GNORM across attempts.
- Separate SCF convergence, normal job termination, and geometry criterion. The requested GNORM was 0.1 kcal mol⁻¹ Å⁻¹; no selected follow-up structure met it. Describe these structures as partially converged, not fully optimized. Experiment03 did not retry HCl. The BZ executable was not used.
- State MOPAC atom charges use one-based numbering. RDKit indices are zero-based; map via recorded atom-order evidence before associating a charge with a reactive center. Values are geometry/configuration dependent and are not yields, reaction barriers, or direct proof of a reaction mechanism.
- Do not transfer the course O–H pKa method to Celecoxib or to C–H/N–H sites. Do not infer pKa from a simple heat-of-formation difference. Use solvent-matched literature acidity evidence when available, with its scope stated.

### EPI Suite, Discovery Studio, and RDKit

- For the five route materials, report the EPI MPBPWIN MP/BP estimates from the current facts. For Celecoxib also report available KOWWIN, WSKOWWIN water-solubility/log S, and vapor-pressure estimates with units. Separate predictions from EPI internal database reference fields and independent experimental literature. Estimates are not measurements.
- Compare S01/S02 ASKCOS candidate and literature temperatures with MP/BP only as pure-component screening. A temperature below an estimated melting point does not make a pure compound liquid; it also does not establish the phase or solubility in a reacting solvent mixture. Do not infer boiling/thermal stability from predicted BP. Treat hydrazine free-base estimates and hydrazine hydrochloride experiment as different forms.
- Discovery Studio Experiment06 images document the actual qualitative structure/CPK views only. Do not claim quantitative docking, optimization, reaction-center calculation, or energy. Keep the Experiment08 black-graphics-viewport retry as a separate failed visualization attempt.
- RDKit Experiment07 conformer accessibility is a separate intramolecular geometric descriptor based on the recorded ETKDG/MMFF conformers and approach vectors. Link each reactive atom index, molecule, direction, radius, and distance to its source table/figure. It is not Discovery Studio output, intermolecular encounter modeling, reaction rate, regioselectivity, or yield.

### Harnesses and references

OpenCode, Pi, and Feynman CLI presence was checked, but a common model/provider and no-cost comparable execution were not confirmed. Record the same-model harness comparison as not performed. Do not present dissimilar model outputs as a harness effect.

Verify literature bibliographic fields and model/dataset sources from the retained source record or a directly inspected primary source. Do not treat the original cited article as independently rechecked if it was not opened. The course handout was not supplied to Codex; do not claim direct inspection of it.

## Required images and automatic insertion

The current handoff's `required_figures.json` is authoritative for figure ID, source path/hash, exact insertion heading, caption, alt text, and size. The official renderer automatically inserts every listed image immediately after its specified exact Markdown heading. Solar need not type an image link. Missing heading, missing image, source or asset hash mismatch, duplicate figure bytes/ID, or incomplete manifest blocks rendering. Never substitute a caption/path/URL for an embedded image.

The Celecoxib current manifest requires ten figures: the two-step whole route; DRFP holdout/baseline performance; DRFP domain support; separate S01 and S02 EPI temperature/property comparisons; three actual Discovery Studio structures; RDKit atom mapping; and the RDKit approach-vector figure. Use the captions and source attribution from the manifest. The figure set is not an assertion that Discovery Studio performed the RDKit computations.

## One official authoring and release workflow

From the repository root, run:

```powershell
python scripts/finalize_report.py verify-current
```

Read the current Skill and all references plus current `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json`, bundle, and manifest. Only `runs/<run-id>/opencode/current/` is active. Do not scan archive/old version folders, use an earlier report as a template, or fallback if current is absent or corrupt. The exact user request can be short; this Skill contains the full instructions.

Solar Pro 4 writes the Korean Markdown draft, completed content review, and actual session record under `report/staging/<session-id>/`. Record provider/model/reasoning/context/output and Skill-read/write evidence from that actual session; preparation metadata is not session evidence. Do not claim an unobserved model setting. The content review links every criterion to body location/excerpt, source path, numeric check, and relevant figure IDs. Human chemical/mechanism/citation review is required where automation cannot decide.

Write ordinary Markdown paragraphs, headings, tables (up to six columns), lists, blockquotes, inline emphasis/links, and fenced literal/code blocks as needed. The converter preserves fenced SMILES/code content as text. Do not use embedded HTML. The official renderer inserts figures from the manifest. Hashes are calculated by the renderer, not by the author.

Render the reviewed draft:

```powershell
python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md
```

This creates a unique `report/staging/<session-id>/renders/<render-id>/` containing one DOCX body, a PDF made from that DOCX, hash-bound content/layout records, and a pending visual-review template. It automatically inserts manifest figures, sets A4/20 mm/11 pt, checks table rules, verifies every required DOCX drawing/relationship/source hash/caption, checks actual rendered PDF image objects, invokes an installed actual renderer, and enforces at most 20 pages. It does not publish and cannot mark visual review PASS.

A human must inspect every page of the exact rendered DOCX/PDF, including clipping, structure visibility, captions, tables, and pagination. Fill `visual_review.json` with reviewer identity and the exact `render_proof.json`, DOCX, and PDF SHA-256 values. Then run:

```powershell
python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>
```

Approval rechecks current bundle/Skill, review/session hashes, DOCX/PDF bytes, content gate, required figure IDs and image objects, actual page counts, A4 margins, 11 pt body, and the human review. Only the exact reviewed files are atomically published under `report/final/<release-id>/`. Single-step `finalize`, direct `report/final/` writes, renderer absence, review pending, any missing figure, or any failed check blocks release. An arbitrary external DOCX can be created outside the repository, but it is not an approved submission unless published by this gate.

Automated gates check file/evidence coverage and format; they cannot certify all chemistry, source interpretation, or truth of a human review. Report preparation readiness is not proof that every experiment succeeded or that the final paper is scientifically correct.
