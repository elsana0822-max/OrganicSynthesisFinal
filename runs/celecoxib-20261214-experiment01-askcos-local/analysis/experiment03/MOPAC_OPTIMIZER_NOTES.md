# MOPAC optimization record — control settings and interpretation

## What the stopping messages mean

- `GNORM=0.1` requests a gradient norm cutoff of 0.1 kcal mol⁻¹ Å⁻¹. The actual final `GRADIENT NORM` value must be checked; exit code 0, `JOB ENDED NORMALLY`, SCF convergence, a geometry saved in `.arc`, or a “Herbert's test” message alone do not prove the requested cutoff was reached.
- MOPAC's optimization-criteria page describes Herbert/`DELHOF` and other geometry tests, and notes which tests are overridden when GNORM is specified. In the stored BFGS output the text `HERBERTS TEST WAS SATISFIED IN BFGS` appears together with final GNORM 6.35967 despite `GNORM=0.1`. The recorded conclusion follows the numerical gradient and treats the message as a BFGS termination signal, not cutoff compliance.
- The prior ordinary outputs include `TRUST RADIUS NOW LESS THAN 0.00010 OPTIMIZATION TERMINATING`. That is optimizer termination caused by a trust-radius limit, not evidence that the requested gradient norm was attained.

## Optimizers and bounded restarts

- The original Celecoxib production calculation used L-BFGS; separate Experiment02 diagnostic/retry calculations also tried EF and BFGS from the prior starting coordinates. The other route components used EF. Their independent records remain in the Experiment02 folders.
- Experiment03 restart 1 copied each verified prior `.arc` final Cartesian geometry into a new input and used explicit `BFGS` with `PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)`. All x/y/z flags remained 1. No `CYCLES=n` was specified.
- Restart 2 was limited to the five non-HCl components and used the preceding ARC geometry with `EF LET DDMIN=0`. Official guidance describes `LET DDMIN=0` for premature small-trust-radius termination. `LET` changes optimizer safety behavior and can allow EF energy to rise along a step; it is recorded as a distinct method choice. It does not mean the geometry is converged, and GNORM remained 0.1.
- The MOPAC default time is `T=2D`; an external 300-second timeout was also enforced per process and a 3,600-second total budget. No MOPAC process reached its timeout. `PRECISE`'s 60-cycle setting for L-BFGS lowest-energy bookkeeping is not a whole-geometry cycle cap. The last actual `CYCLE:` values for the selected best outputs are in `EXPERIMENT03_REPORT.md` and `mopac_best_results.json`.
- Hydrogen chloride was not restarted: MOPAC's precision guidance treats diatomic geometry optimization as a line-search special case in which the GNORM criterion is not used in the normal way.

## Geometry and descriptors

The MMFF94 structure is only an initial conformer. ARC restarts are local optimizations from that geometry and do not establish a global minimum. The six chosen ARC geometries are atom-order checked against the source SDF and saved in `mopac_best_arc_geometries_partial.sdf`, with the unmet cutoff recorded in each record. Best-output charges are in `mopac_best_atomic_charges.csv`; parsed energies, HOMO/LUMO and gradient comparisons are in `mopac_best_results.json` and `mopac_retry_comparison.csv`.

## Official references

- [GNORM](https://openmopac.net/Manual/gnorm.html)
- [Geometry optimization criteria](https://openmopac.net/Manual/Geometry_criteria.html)
- [EF](https://openmopac.net/Manual/ef.html), [BFGS](https://openmopac.net/Manual/bfgs.html), and [L-BFGS](https://openmopac.net/Manual/lbfgs.html)
- [CYCLES](https://openmopac.net/Manual/cycles.html), [PRECISE](https://openmopac.net/Manual/precise.html), and [LET](https://openmopac.net/Manual/let.html)
- [Geometry considerations](https://openmopac.net/Manual/Geometry_considerations.html), [precision](https://openmopac.net/Manual/precision.html), and [MOPAC basic usage / ARC](https://openmopac.net/guides/basics/)
