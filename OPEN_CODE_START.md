# Report writing entry point

Use the current [synthesis-report Skill](skill/synthesis-report/SKILL.md). This is the sole authoring procedure. Do not use instructions from historical handoffs, earlier Skill versions, or old prompts.

For any request to write, regenerate, or convert a report (including a final report for the course), follow the Skill and use these commands at the repository root:

```powershell
python scripts/current_report_handoff.py ensure
python scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md
```

Write the actual academic Markdown between those commands; substitute your session directory. The existing draft may be reused if it belongs to this request and meets the current Skill. The preview performs automated content, figure, layout, and actual page checks. It does not require review.json, session_record.json, session proof files, or manual SHA-256 transcription. Deliver the generated DOCX/PDF as the checked review copy; human scientific and visual review remain separate.

Only if the user explicitly requests publication into report/final/ and actual review/session evidence is available, follow the approval instructions in [final-review.md](skill/synthesis-report/references/final-review.md). Never impersonate a human reviewer or invent session data. The professor's Solar Pro 4 requirement is course submission guidance, not a software execution gate.
