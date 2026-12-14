# Cleanup guide

Do not clean up until the GitHub backup is confirmed and any experimental outputs needed for the course have been copied to a second location. The script is intentionally dry-run by default and has not been run.

1. Preview managed targets:

   ```powershell
   & C:\OrganicSynthesisWorkspace\installation\cleanup.ps1
   ```

   This lists only workspace-managed environments, models, datasets, cache, logs, and verification output. It preserves source repositories by default, always preserves `repositories\OrganicSynthesisFinal`, and keeps the installation record and handoff ZIP.

2. If backups are confirmed, request actual deletion of the listed managed data:

   ```powershell
   & C:\OrganicSynthesisWorkspace\installation\cleanup.ps1 -Execute
   ```

   It asks for the exact phrase `REMOVE C:\OrganicSynthesisWorkspace`. Do not confirm unless backups are complete.

3. Downloaded upstream source clones are excluded unless explicitly requested:

   ```powershell
   & C:\OrganicSynthesisWorkspace\installation\cleanup.ps1 -IncludeRepositories
   ```

   To remove source clones as well as managed data, pass both `-Execute -IncludeRepositories`. The script requests a second exact confirmation. The OrganicSynthesisFinal project repository is never an eligible deletion target.

The script validates every deletion path is under `C:\OrganicSynthesisWorkspace`, rejects reparse points and trees containing reparse points, uses literal paths, and does not touch system Python, the Anaconda base, OpenCode/Codex data, or other projects. Existing shared pip/Conda caches outside the workspace may have been reused during this setup; they are intentionally not part of cleanup because other projects can use them. Future installs can use the process-scoped `set_project_env.ps1` to keep caches inside this workspace. Manual review of the dry-run output is still required before a future cleanup.

## Experiment06 external installation note

Experiment06 installed EPA EPI Suite into `C:\EPISUITE41`, outside the workspace boundary. The dry-run/deletion script deliberately cannot remove this path. If removal is later desired after backups, use Windows **Installed Apps** to uninstall the registered EPI Suite application, then inspect any remaining `C:\EPISUITE41` directory manually. Do not add it to the workspace cleanup script: its target validation intentionally confines deletion to `C:\OrganicSynthesisWorkspace`. The separately created Pi/Feynman npm prefix and cache are under the managed workspace locations listed in the Experiment06 addition record.
