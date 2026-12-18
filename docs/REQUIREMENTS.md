# Course requirements and current evidence

This checklist reflects the provided course brief and Experiment01–08 records. Experiment08 adds three EPI MPBPWIN substrate estimates and a temperature/phase comparison, but the new Discovery Studio reaction-center view and same-model harness comparison remain incomplete. Generated draft reports are not equivalent to a human-reviewed quality-approved release. The professor requires Solar Pro 4 for course submission; the common report workflow itself is model-independent.

| Requirement | Evidence prepared | Remaining report-stage work |
|---|---|---|
| GitHub repository plus report | Versioned Skill, source map, run records, raw outputs, figures, and report bundle | Review the remote files, then author and commit the quality-approved DOCX/PDF. Solar Pro 4 is the professor's submission requirement, not an execution gate. |
| Reusable Skill accepts a compound | `skill/synthesis-report/` plus structured input and evidence contract | On a future compound, configure its model environments and record actual calls; current reproducibility is for this Celecoxib run |
| Route, conditions, and yields | AiZynthFinder, ASKCOS FP, Parrot, literature route, and explicit null yield assessments | Present actual candidates and limits; do not turn literature yields or model scores into AI yields |
| Readable structures | Existing RDKit target/route/step figures mapped to route and step IDs; Experiment06 also contains full Celecoxib and two intermediate Discovery Studio CPK viewport figures | Use the three linked DS figures as visualizations of existing RDKit ETKDGv3/MMFF conformers. They are not optimized geometries or accessibility calculations. |
| Reproducibility and limitations | Source revisions, checkpoint identities/hashes, inputs, outputs, execution records, failure logs, environment notes | The selected author model records its actual model/session; do not claim byte-identical reproduction across different machine environments |
| Additional analyses | MOPAC PM6/COSMO partial convergence; EPI Suite KOWWIN/MPBPWIN estimates plus WSKOW 4.341 mg/L water-solubility estimate; Discovery Studio GUI figures; Pi/Feynman CLI checks | Explain partial MOPAC GNORM, EPI estimates vs database reference, WSKOW input dependence, and absent DS calculation/harness model comparison |
| Max 20-page DOCX/PDF | Model-neutral current handoff and official renderer use the same gates for every author; renderer can be smoke-tested offline | The selected model authors the Korean report; render DOCX/PDF, inspect layout and actual page count, then use common quality approval |

## Score-oriented status

- **Synthesis information diversity (30):** route, two condition models, and yield model applicability audit are available. No valid AI yield was accepted; state that clearly.
- **Readability (30):** use existing route and reaction images with IDs and condition comparison tables. Do not use the cropped Discovery Studio screenshot as a complete figure.
- **Skill reproducibility (20):** the latest Skill and references require evidence-first authoring through one model-independent procedure. Solar Pro 4 is the professor's submission condition, not a software gate. Style corrections must be made in the Skill/prompt and regenerated, not by manually rewriting report prose.
- **Additional analysis (20):** MOPAC and EPI Suite supplied partial supplementary evidence. A Discovery Studio computation and same-model harness comparison were not performed.

The repository is a reproducible project record, not a claim that every optional calculation was performed. Open `docs/STATUS.md`, then `OPEN_CODE_START.md` to begin the report stage.
