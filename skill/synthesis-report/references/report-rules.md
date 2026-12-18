# Report writing rules

This reference governs academic prose, evidence distinction, formatting, and review. The Skill and current report facts are authoritative. Target-specific facts below apply only if `target.target_id == "celecoxib"`; never transfer them to another compound. The selected author model writes the academic narrative and chemical interpretation. Deterministic code may select hash-bound facts, insert required figures, format the DOCX, render PDF, and validate files; it must not rewrite the author's prose.

## Purpose, length, and style

Explain why the compound was selected, how AI route search and literature comparison relate, what each condition model returned, whether a numerical yield can be adopted, and what additional analyses do and do not establish. Discuss chemical meaning and limitations rather than listing tool outputs.

Write a Korean academic report in plain declarative style. Distinguish a model proposal, a literature observation, a program's internal reference value, and chemical interpretation. Do not claim that an experiment was performed when only predicted or literature results exist. Never invent a number, unit, citation, reaction condition, mechanism detail, or figure. Cite only sources actually inspected and connect claims to the repository's relative evidence paths in the separate review/reproducibility record; do not put full file paths or SHA-256 strings in the paper.

Use A4, 20 mm margins, and 11 pt body text. Aim for 15–18 pages; 20 pages is the absolute limit including references and any appendix. Omit a separate cover, contents, abstract, long summary, submitter placeholders, verbose hash/path appendices, repeated conclusion, empty pages, and needless page breaks. Keep all required chemistry, measured/model numbers, limitations, and figures; reduce redundant prose first. Tables have at most six columns, readable widths, non-splitting rows, and repeating header rows. Keep long interpretation in prose, not narrow cells. Use a single model-authored body for DOCX and PDF. Do not shrink text below 11 pt to meet the page limit.

## Writing from evidence

Before drafting, read `report_facts.md`, `report_outline.md`, and `required_figures.json` from the verified current handoff; query `report_facts.json` only as needed. `report_facts.json` is the single-value selection map derived from original run data. Each fact links to source paths and hashes and marks selected versus comparison runs and allowed/forbidden interpretation. Confirm the selected value against the linked source before citing it. If an inconsistency appears, stop using the disputed value and preserve the original experiment record; do not alter source results to fit prose.

Use the exact headings in `report_outline.md`. At minimum the paper should cover compound selection, models and methods, route/mechanism, S01 and S02 conditions/properties, yield/model applicability, MOPAC, structural/accessibility analysis, integrated discussion, conclusion, and references. In the integrated discussion, state which steps are chemically reviewable and what still needs experimental verification. Do not make reaction feasibility or yield claims from a single descriptor.

## Celecoxib evidence contract — section completion matrix

Applies only to target_id=celecoxib. Use the exact current outline headings. Each row is a mandatory deliverable in the actual body, not merely a fact to read or a limitation to mention. For each analysis present the observed numerical/structural evidence, its chemical interpretation, and the boundary of that interpretation. Missing evidence must be explicitly identified, never invented. Use current facts first and retrieve only missing source fields.

| Exact section | Required body content and analysis |
|---|---|
| 선정 이유와 연구 질문 | Identity, structure, COX-2 context, verified approval background if available; explain why two distinct reaction classes, asymmetric diketone regioisomerism, literature comparator and yield-domain limitations make this target useful. |
| 모델과 연구 방법 | Actual model roles, versions, inputs, execution outcomes and limitations; SynthEx aromatic edit failure/incomplete route; distinguish installation from inference. OpenCode/Pi CLI verified, Feynman package version only and CLI timeout; same-model harness comparison not performed. |
| 합성 경로와 반응 메커니즘 | Compact R01–R05 comparison with actual disconnections/precursors and selection reasons; R02 tautomer, R03 compressed transformations, R04/R05 specific recorded N-aryl alternatives and validation limitations. AIz-R01-LITEXP is hybrid: S01 literature expansion of stock leaf, S02 AI disconnection. Both verified forward reaction SMILES and whole-route figure. Explain enolate/acyl substitution, product deprotonation/base consumption and pyrazole condensation/dehydration. Explicitly map terminal N→N2, aryl-bound N→N1, CF3-side carbonyl C→C3, aryl-side carbonyl C→C5; distinguish observed connectivity from hypothetical reaction order and regioselectivity. |
| S01 조건 및 물성 검토 | Both models' top three original candidates, scores, roles, raw amount when available (unit unknown, not equivalents), ASKCOS K and checked °C; Parrot no temperature. Compare acid/base compatibility, NaOMe/NaH and solvent suitability, literature sodium 1.4 equiv and actual recipe, 25°C/3 h/100% isolated. EPI 4-MAP MP/BP 7.85/209.72°C, ETFA −85.17/60.16°C: ASKCOS −5.033 to −2.418°C below pure 4-MAP MP, ETFA liquid range; discuss dissolution/mixing and volatility, not proven solution phase. |
| S02 조건 및 물성 검토 | Both models' top three with same field rules; distinguish Cl/[ClH] from chloride/radical and hydrochloride from free base. Ethanol match, acid activation versus hydrazine protonation, water/condensation and temperature gap. Literature 80°C/17 h/90% isolated and recorded stoichiometry/concentration. EPI diketone 56.47/268.17°C, hydrazine free base 131.93/351.92°C, Celecoxib 212.62/500.04°C MP/BP; ASKCOS 25.489–28.660°C below diketone MP. Discuss pure-component screening, salt mismatch, mixing and product isolation; no thermal-stability inference. Include Celecoxib KOWWIN log Kow, WSKOWWIN input distinction, water solubility, dimensionless log S and vapor pressure with units; distinguish internal DB from measurements. |
| 수율 모델 성능과 적용 범위 | Yield-BERT raw 0.0080288853/0.0067261667, missing matching scaler and domain evidence; AI step/total yields null, not zero. DRFP fingerprint versus BH XGBoost versus exploratory RF. Dataset 36,564 rows, identical official splits, 699 out-of-range labels, label provenance, valid train 11,955, internal 9,564/2,391 seed42; DRFP 2048 bits radius3 rings enabled; RF120 trees depth20 min_samples_leaf3 max_features sqrt. MAE/RMSE 19.9857/23.8306 pp, R² .07825 versus mean baseline 20.9479/24.8301/−.00069. Coarse counts 95/14 and maximum Tanimoto .274/.386; both DRFP figures and interpretation. Literature step yields and directly reported overall batch 90%/20 h separately, not calculated AI yield. |
| MOPAC 전자구조 분석 | Actual six-compound table of initial and selected follow-up heat of formation, HOMO, LUMO, gap, GNORM (same-attempt values, units); HCl not retried. Separate SCF/normal termination from GNORM≤0.1 failure. Actual reactive-center partial-charge table with molecule, one-based atom ID, charge and attempt; include 4-MAP alpha/carbonyl C, ETFA carbonyl C, both diketone carbonyl C and both hydrazine N. Discuss carbonyl electrophilic character and N charge differences qualitatively, neutral ketone not enolate evidence; no barrier/selectivity proof. Include recorded solvent-specific acidity literature and base comparison; O–H pKa procedure not applicable to C–H/N–H, no invented pKa. |
| 구조 시각화와 반응 중심 접근성 | All three DS images (diketone, hydrazine free base, Celecoxib), describe visible spatial arrangement and reactive-center surroundings, generic 3D display unless mode verified. DS viewer only; black viewport retry failed. RDKit 2D mapping and 3D vectors separately: zero-based indices S01 alpha C0/ester C3, S02 diketone C5/C8 and hydrazine N0/N1; distinguish MOPAC one-based indices. Recorded conformer selection, probe range, 107° carbonyl approach and N/alpha-C proxy distinction; S02 2.5 Å probe medians aryl 1.781/3.297 Å, CF3 2.666/2.666 Å. Explain directional asymmetry and limitations, not intermolecular kinetics or regioselectivity. |
| 종합 논의 | Separate S01 and S02 paragraphs each connecting condition candidates, literature, electronic/acidity evidence, EPI phase screening and relevant geometry. State which candidates merit further review and why, counterevidence and what remains unverified. Do not merely repeat results or assert an experimentally validated optimum. |
| 결론 | Concise answer to research questions, hybrid route, condition applicability, null AI yields, literature benchmark, actual experimental limitations. |
| 참고문헌 | Verify Scholtz/Riley bibliographic record and DOI; individual model papers/repositories, dataset source and recorded license uncertainty, EPI and acidity sources as actually inspected. No fabricated citations or claim of independent inspection. |

Preserve the strengths of the comparison report: clear AI/literature/interpretation separation, exact raw outputs, candid failure and domain limitations, coherent Korean academic prose. Avoid its omissions: a GNORM-only table, MP/BP without phase analysis, images without spatial interpretation, generic mechanism without connectivity, and a conclusion that only repeats earlier sections. Keep long interpretations outside tables; omit author/runtime sections, abstract and path appendix. Before rendering, check every row against the actual draft. Derive literal excerpts and evidence links mechanically; do not add another review file or another model call.

## 완전성 판정 — 모든 작성 모델 공통
위 11개 절 기준표를 실제 산출물의 합격 조건으로 사용한다. 모델 종류나 reasoning 수준에 따라 내용 범위를 줄이지 않는다. 기존 review의 각 항목에 실제 본문 위치와 근거를 연결한다. 아래는 별도 파일을 요구하지 않는 핵심 누락 판정이다.
- R01–R05 각각의 전구체/절단/선정 근거와 S01/S02 정방향 SMILES 2개, S02 연결성 4개가 실제 본문에 있어야 한다.
- 조건 후보는 단계별 ASKCOS 3개와 Parrot 3개씩 총 12개 개별 식별 가능해야 한다. 원본 score/K/°C/amt 및 화학종을 해당 후보에 연결한다. 미제공 필드는 명시하고 통합 행으로 후보 조합을 숨기지 않는다.
- DRFP 36564→12188→11955→9564/2391, 설정/성능/적용 범위, 두 그림, 직접 보고된 문헌 batch 90%/20h 필수.
- MOPAC 6종 초기 및 선택 후속 수치(ΔHf/HOMO/LUMO/gap/GNORM), HCl 재사용 표시, 7개 반응 중심 전하와 원자 ID/시도, 산성도 및 화학적 해석 필수. 수렴 실패 설명만으로 대체 불가.
- EPI 5종 MP/BP와 Celecoxib 추가 물성, S01/S02 각각의 온도-상태-혼합/휘발/분리 분석, DS 3종 공간 관찰, RDKit 2D/3D와 거리 정의/방향 해석 필수.
- S01/S02 각각의 종합 판단, 개별 모델/데이터/문헌 출처, manifest 10개 그림을 검수한다. 실제 미수행 항목과 이미 확보했으나 본문에서 생략한 항목은 구분한다. 후자는 FAIL이다.
분량 계획은 연구 목적/모델 1.5쪽, 경로/기작 2쪽, 조건 3쪽, 수율 2쪽, MOPAC 2.5쪽, EPI 1.5쪽, 구조/접근성 2.5쪽, 종합/결론 1.5쪽, 참고문헌 1쪽(합계 약 17.5쪽)을 참고한다. 이는 최소 페이지 강제가 아니며 EPI 분석은 단계별 절에 배분한다. 20쪽 초과 시 중복과 배치를 먼저 개선한다. 정확성 및 완전성 모두 충족하기 전 완료로 표시하지 않는다.

## Required images and automatic insertion

The current handoff's `required_figures.json` is authoritative for figure ID, source path/hash, exact insertion heading, caption, alt text, and size. The official renderer automatically inserts every listed image immediately after its specified exact Markdown heading. The author must not type placeholder insertion markers, manual figure captions or image links. Missing heading, missing image, source or asset hash mismatch, duplicate figure bytes/ID, or incomplete manifest blocks rendering. Never substitute a caption/path/URL for an embedded image.

The Celecoxib current manifest requires ten figures: the two-step whole route; DRFP holdout/baseline performance; DRFP domain support; separate S01 and S02 EPI temperature/property comparisons; three actual Discovery Studio structures; RDKit atom mapping; and the RDKit approach-vector figure. Use the captions and source attribution from the manifest. The figure set is not an assertion that Discovery Studio performed the RDKit computations.

## Common model-independent rendering
Every author model uses the same current Skill, facts, outline, required figures, content gate, renderer and approval path. Record actual author/provider/model without guessing. Use render-draft without model-specific flags. Quality approval is independent of model identity; the professor specifies Solar Pro 4 for the submitted assignment; this is submission guidance, not a software gate. Quality approval and course submission eligibility are distinct. Missing evidence fails regardless of author or page count.

## One official authoring and release workflow

From the repository root, run:

```powershell
python scripts/finalize_report.py verify-current
```

Follow the Skill's priority reading sequence: verified current facts, outline, figures and relevant references first; query other fields only when needed. Do not repeatedly load full raw files. Only `runs/<run-id>/opencode/current/` is active. Do not scan archive/old version folders, use an earlier report as a template, or fallback if current is absent or corrupt. If verification fails solely because the Skill revision changed, run `python scripts/current_report_handoff.py prepare` once and verify again. No separate Codex session, ZIP, or full test suite is required. The exact user request can be short; this Skill contains the full instructions.

The selected author model writes the Korean Markdown draft and substantive scientific review, with observed session metadata under `report/staging/<session-id>/`. Record the actual harness/provider/model and observed reasoning/context/output plus Skill-read/write evidence from that session. Mark unavailable settings `unverified`; never substitute preparation metadata or block quality review because of model identity. The official tooling must derive mechanical evidence links, literal excerpts, numeric checks and figure IDs from the verified draft and manifest; the author supplies substantive judgments, not manually reconstructed metadata. Human chemical/mechanism/citation review is required where automation cannot decide.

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


## 최신 초안 오류 회귀 검수 및 분량 계약
작성 전 current facts와 대상별 최신 판정표를 대조한다. 숫자·화학종·원자 ID·서지정보는 검증된 원본 필드에서 직접 복사하고 별도 review에 출처와 실제 본문 위치를 기록한다. 원본과 불일치하거나 출처 없는 값은 수정 전 render 금지. 표뿐 아니라 종합 논의/결론의 반복 수치와 방향 해석도 검수한다. 자동 검수가 통과해도 화학적 검토를 생략하지 않는다.
- 조건표는 짧은 화학종 이름/원본 SMILES와 rank/score/K/°C/amt를 읽기 쉽게 배치하고 긴 역할 설명은 공통 주석으로 분리. 원본 필드를 생략하지 않되 반복 반응물은 공통 행/문장으로 묶는다. 경로표는 실제 전구체와 절단 설명 중심, 긴 매핑 템플릿 반복 금지. 반응 SMILES는 단계별 한 번만 제시하고 모델 입력이 다르면 차이를 명시한다.
- MOPAC 초기/후속 동일 시도 수치와 GNORM, 전하 표 필수. EPI 5종 단일 표, DRFP 데이터 흐름과 실제 그림 설명, DS 정성적 공간 관찰, RDKit 거리 방향 해석 필수. 종합 논의는 후보별 판단과 상충 근거를 연결하고 결론은 짧게. 불필요한 환경/해시/경로/중복 설명 제거.
- 그림 번호는 실제 등장 순서와 본문 참조 일치; manifest가 다르면 시스템 오류로 보고하고 작성 중 임의 변경하지 않는다. DS 3개는 가독성을 유지하는 컴팩트 배치 권장. 10개 필수 원본 그림 삭제 금지. 실제 Word/PDF 20쪽 이하, 본문 11pt, 표 행 분할 금지, 반복 헤더, Markdown 기호 노출·잘린 코드·목록 번호 오류 검수.
- 사용자가 DOCX 변환을 요청해도 일반 Markdown 변환으로 대체하지 않는다. 반드시 공식 render-draft 실행 및 결과 확인. 실패 시 실패 이유와 수정할 항목을 명시하고 현재 작성 모델이 MD를 수정한 뒤 재렌더링한다. 승인 대기 중이면 공식 staging 렌더만 검토용으로 제공하고 최종본이라고 하지 않는다. 사람 검수 없이 approve-render 금지. 외부 변환본 제공을 완료로 처리 금지.


## 공통 실행 효율 계약
현재 선택된 작성 모델에 동일하게 적용한다. 기존 정확성·완전성·필수 그림·11pt·20쪽 기준을 유지한다. 검증된 manifest의 명시적 기준 디렉터리로 경로를 해석하고 원본 존재 및 해시를 코드에서 확인한다. 본문 발췌는 실제 초안에서 추출하며 쉼표나 공백 때문에 본문을 수정하지 않는다. 한국어 설폰아마이드/술폰아미드와 sulfonamide 등 검증된 동등 용어는 문맥과 구조를 확인하여 인정한다. 파일 경로와 해시는 본문에 강제로 넣지 않는다. 기계적 검수 필드는 코드가 생성하고 의미 검토와 사람 승인 상태를 자동 PASS로 만들지 않는다. 검수 오류는 한 번에 모아 본문 오류와 시스템 오류를 구분한다. 본문 수정은 최대 한 차례 후에도 실패하면 초안과 진단을 보존하고 중단한다. 시스템 오류는 모델의 반복 수정으로 우회하지 않는다. 공식 코드가 이 계약을 지원하지 않으면 준비 단계에서 수정 및 시험해야 하며 작성 중 임의 검수 우회나 코드 변경을 하지 않는다.


### Mechanical review metadata and bounded correction

The official `render-draft` path derives `body_excerpt`, section location, evidence paths and hashes, figure bindings, the exact draft hash, and numeric-record metadata from the staged Markdown plus verified current bundle. Do not ask the authoring model to calculate or repair these fields manually. Generation must preserve `status`, semantic decisions, reviewer identity, manual verification, and visual attestations; no human or semantic decision may be set to PASS by automation.

The gate returns a deduplicated diagnostic set grouped into report-content/completeness, mechanical record, source/system integrity, and human semantic/visual review. The authoring model may revise actual prose once after the initial render. Generated-path/hash or execution failures are not prose errors: preserve the draft and diagnostic output, stop, and have the environment owner repair the tool/source issue. The Skill cannot prevent a harness from retrying transport requests internally; never initiate a new API request for rate-limit or environment failures.
