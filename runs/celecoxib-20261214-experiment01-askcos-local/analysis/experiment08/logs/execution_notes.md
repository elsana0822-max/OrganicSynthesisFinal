# Experiment08 execution notes

- Prepared at 2026-12-15T17:13:47+00:00 UTC. Existing EPI Suite GUI EPIWINNT.exe was reused; no EPI installation or package download occurred.
- The GUI CALCULATE action opened a Run Estimation Programs modal. The prior Experiment07 failure came from leaving this modal without pressing START. Experiment08 pressed START and retained copied complete EPI summaries for exact SMILES inputs.
- EPI Suite window was observed as v4.10 and MPBPWIN as v1.43. The full summary also includes other EPI estimates; only requested MP/BP values and clearly labeled supplemental outputs are used.
- The diketone summary text is retained and identity-checked, but its per-molecule results-pane screenshot was not retained before the GUI moved on. This is an evidence-capture limitation, not a failed inference.
- DiscoveryStudio2025.exe was invoked with the existing SDF and reported a window title `Set Up Discovery Studio`; no setup wizard action was taken. Prior Experiment06 Client figures remain the only DS structure views.
- OpenCode/Pi/Feynman versions and stored-provider presence were checked. No credentials were read, printed, or saved. There was no billing/quota evidence, so all model calls were withheld.
- No Solar Pro 4 call, chemical model inference, MOPAC executable, or prior model workflow was repeated.


## Discovery Studio retry (2026-12-16T02:42:24+09:00)

- User confirmed the setup prompt; existing Client opened the six-entry route SDF.
- Enabled Graphics view and attempted to expose the molecule view; viewport remained black. No fit, atom annotation, distance measurement, or DS export succeeded.
- Evidence: `analysis/experiment08/raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png`, `analysis/experiment08/raw/discovery_studio/experiment08_ds_blank_graphics_retry.png`.
- Status: `FAILED_RENDER_BLACK_GRAPHICS_VIEW`; no DS result claimed.
