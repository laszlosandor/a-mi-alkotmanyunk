# Pass-2 reproduction scripts

Prevalence and durability computations behind the pass-2 topic files
(`research/topics/*-pass2.md`). Committed per PLAN §5e's reproducibility
discipline ("robustness status" — computations should be re-runnable).

These read the local CCP data (`data/characteristics/ccpcnc_v5.csv`,
`data/chronology/ccpcce_v6.csv` — gitignored, available from
comparativeconstitutionsproject.org under CC BY-NC 3.0) and the EU-weighted
country scores from `research/country-weights.md`.

Currently preserved (the executive topic, topic 06):
- `exec_pass2.py` — prevalence across the in-force snapshot for the executive
  variables.
- `exec_durability.py`, `exec_durability2.py` — chronology-based durability
  (additions / removals / within-system flips) for the same variables.

The analogous scripts for the other fifteen topics were run inside their
sessions; where they were not preserved, the numbers in each pass-2 file's §2/§3
remain reproducible by adapting these three against that topic's variable list
(the `VARS = [...]` block at the top of `exec_pass2.py`).
