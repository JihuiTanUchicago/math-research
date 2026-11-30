# Experiment evidence

The [continuous research report](../sources/continuous-research.md)
records a Python run for R021. The report describes bitwise Gaussian
elimination over \(\mathbb F_2\), a degree-six ideal rank of 27 in a
28-dimensional space, and a rank-four annihilator. The two reported
output lines are preserved verbatim in the report. The original script
and standalone log were unavailable at import. No experiment was rerun
for this baseline.

When importing an actual run, record its original code, inputs, command,
environment, output, and relationship to the theorem under review.

## a-strength experiments (R022–R026)

Directory [a-strength](a-strength/). Environment: Python 3.13, gcc 13.3,
2 cores, no external solver. Scripts are named by research round
(`r244.py` … `r301.py`) and import earlier ones by `exec`; run them from
that directory. C sources are in `a-strength/sat/`; build each with
`gcc -O2 -o sat/NAME sat/NAME.c` (some take `-DNK= -DNF=`, see the header
of `soN.c`). Binaries and large regenerable tables are not committed.
The round-by-round commands and outputs are in
[the session log](../sources/claude-session/NOTES.md).
Key files for R025: `r254.py`–`r258.py` (dimension 6), `r266.py`–`r272.py`,
`r285.py` (dimension 7), `r273.py`–`r284b.py` (dimension 8), `r287.py`,
`r297.py`–`r298b.py` (independent re-verification), `r299.py`–`r301.py`
(5 products). Data: killer lists `r242_C5_k3.txt`, `r242_C5_k4.txt`;
residual instances `r275_list.json`; verification logs `r287_done_*.json`,
`r298a_done.json`, `r300_done_*.json`.

`a-strength/r305.py` (command `python3 r305.py`, output `r305.out`,
Python 3.13, no dependencies) recomputes R021 and checks R001 and one R011
identity; see the audit record.
