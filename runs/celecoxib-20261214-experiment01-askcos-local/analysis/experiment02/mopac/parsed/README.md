# Parsed MOPAC outputs

Canonical final-geometry file: `mopac_pm6_cosmo_arc_final_geometries.sdf`. It is atom-order verified against the source SDF and stores each final GNORM value; none of the six structures met the requested `GNORM=0.1` cutoff. These must not be described as converged to that threshold.

`mopac_pm6_cosmo_optimized.sdf` is an earlier generated derivative from the first parser iteration. It is retained as an intermediate record; use the canonical ARC-named SDF above. The earlier `celecoxib_pm6_cosmo_optimized_3d_preview.png` is similarly superseded by `celecoxib_pm6_cosmo_final_geometry_preview.png` in the parent Experiment02 analysis folder.

`mopac_results.json` and `mopac_results.csv` are the parsed descriptors and gradient-status table. `mopac_atomic_charges.csv` contains the 122 atom-level charge rows across six molecular representations.
