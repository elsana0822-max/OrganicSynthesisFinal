# Report writing entry point

Use the current [synthesis-report Skill](skill/synthesis-report/SKILL.md). This is the sole authoring procedure. Do not use instructions from historical handoffs, earlier Skill versions, or old prompts.

For any request to write, regenerate, or convert a report (including a final report for the course), first clone as specified in SKILL.md and use the returned CHECKOUT_DIR as the repository root. Execute these commands yourself in the available terminal, in order. Do not ask the user to run them, send paths/logs or approve routine preparation. Continue automatically through delivery after successful gates; report only actual blockers.

```powershell
python scripts/start_report.py
python scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md
python scripts/finalize_report.py verify-preview --docx <returned docx_path>
```

Write the academic Markdown only after READY_TO_AUTHOR_NOT_FINAL_REPORT (14 data tables, 10 figures, 21 fact cards) and exit 0, before preview-draft. Substitute your session directory. Verify the exact returned DOCX; deliver only on PASS_DELIVERY_ASSETS_ONLY. If startup fails, report the actual failed command, not a web-only draft. The existing draft may be reused if it belongs to this request and meets the current Skill. The preview performs automated content, figure, layout, and actual page checks. It does not require review.json, session_record.json, session proof files, or manual SHA-256 transcription. Deliver the generated DOCX/PDF as the checked review copy; human scientific and visual review remain separate.

Only if the user explicitly requests publication into report/final/ and actual review/session evidence is available, follow the approval instructions in [final-review.md](skill/synthesis-report/references/final-review.md). Never impersonate a human reviewer or invent session data. The professor's Solar Pro 4 requirement is course submission guidance, not a software execution gate.
