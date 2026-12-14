# Preserved long-path attempt

The sequential run attempted to create a MOPAC input beneath a descriptive directory and filename for the diketone. PowerShell `Set-Content` failed with `GetContentWriterDirectoryNotFoundError` because the full Windows path exceeded the usable path length in that invocation.

- Error: path could not be found while writing `04_4_4_4_trifluoro_1__4_methylphenyl_butane_1_3_dione.mop`.
- The MOPAC executable was not launched for this attempt.
- The subsequent retry used the short directory `04_diketone` and short input name `04_diketone.mop`; that calculation completed with exit code 0 and preserved output files.
- The exact failure time was not captured in a file at the time; this note records the actual error and retry, not an invented timestamp.
