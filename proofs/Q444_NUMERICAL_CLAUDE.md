# Item 23: numerical search for Q(<4,4,4>) >= 10 (started round 935)

Method (experiments/s22/r935_numsub.py): Levenberg-Marquardt (scipy least_squares, analytic Jacobian) on the residual
(A (x) B (x) C)<n,n,n> - <q> plus an l2 penalty sqrt(lam) x (lam = 1e-6), random Gaussian starts (sd 0.6). A run with residual
near the penalty floor and bounded norm indicates an exact restriction; residual decreasing only with growing norm
indicates a border (approximate) solution.

## Round 935 calibration
| n | q | truth | starts | best residuals (norm) | file |
|---|---|---|---|---|---|
| 3 | 6 | exists (Q = 6) | 6 | all 2.45e-06 (4.24) | (printed run) |
| 3 | 7 | impossible (Q = 6), border subrank 7 | 10 | 7.75e-02 (77.4), then 1.00 (4.2) | r935_n3q7.txt |
| 4 | 9 | exists (induced matching) | 6 | all 2.82e-03 (8.3) | r935_n4q9.txt |
The n = 3 cases behave as expected (exact solution found for q = 6; for q = 7 only a large-norm approximate solution, the
border signature). For n = 4, q = 9 the runs stall at residual 2.8e-03, so the method is not yet reliable at n = 4 (too few
iterations, or the penalty biases the solution): calibration incomplete; the q = 10 run was not attempted.
Next (936): raise max_nfev, use lam schedule (1e-4 then 1e-8 restart from the solution), and reach residual < 1e-8 for
n = 4, q = 9 before running q = 10.

## Round 936
Two-phase schedule (experiments/s22/r936_numsub.py: lam = 1e-3, then restart from the solution with lam2 = 1e-10, max_nfev
2000 per phase):
- calibration n = 4, q = 9 (seed 11, r936_n4q9.txt): 4 starts: one exact solution (residual 3.0e-10, norm 5.20 = sqrt(27),
  the norm of the induced-matching restriction), one border-type run (residual 5.4e-05, norm 14.0), two runs at residual 1.00
  (one diagonal entry lost). The method now finds the known q = 9 restriction.
- n = 4, q = 10 (seed 12, r936_n4q10.txt; 4 starts finished before the time limit, summary line cut by the timeout): three runs
  at residual 1.00 with norm 5.20 (they found a q = 9 restriction and lost the tenth diagonal entry) and one run at residual
  1.9e-04 with norm 37.2 (border-type: small residual only at large norm).
So far no bounded-norm solution for q = 10, in 4 starts; the border-type run is the expected signature of border subrank
12 > Q. Each start takes about 2 minutes; more starts (and more varied initialisations, e.g. near the 9-solution with a
random tenth row) are needed before calling this evidence.

## Round 937
experiments/s22/r937_near9.py (seed 937, 400 s; induced matching of size 9 found by SAT, printed in r937_near9.txt; 'near'
starts = that restriction with a random tenth row plus noise 0.05; two-phase LM, max_nfev 1500 per phase): only 2 starts
finished (about 4 minutes each): one 'near' start drifted to residual 2.35e-03 at norm 209 (border-type: the tenth diagonal
entry is approached only by blowing up the norm), one random start stuck at residual 1.00 (norm 14.0). Cumulative q = 10
over rounds 936-937: 6 starts, 0 bounded exact, 2 border-type, 4 stuck at residual 1.
The drift of the near-9 start towards large norm is consistent with the 9-restriction extending only in the border sense
(border subrank 12). The method is too slow for a statistically meaningful count (about 15 starts per round at best with
max_nfev reduced); round 938 uses max_nfev 300 per phase to get more starts.

## Round 938: item 23 closed
r938_near9.py (max_nfev 300 per phase, seed 938, 420 s; r938_near9.txt): 10 starts: 9 stuck at residual 1.00 (one diagonal
entry lost; norms 5.2-26.6), 1 near start border-type (residual 3.27e-03, norm 137.5). Cumulative q = 10 over rounds
936-938: 16 starts, 0 bounded exact, 3 border-type, 13 stuck at residual 1. The exact alternative 'fix the nine
induced-matching rows and search the tenth' is already impossible (F115: the off-diagonal span of the 9-matching is the
seven unused entries). Numerical evidence only (consistent with Q(<4,4,4>) = 9 over R, not a proof): item 23 closed (F125).

## Auditor revision (2026-12-05, second AI audit, run 51)

No statement changed. (1) Round 935 table, row n = 4, q = 9: the output r935_n4q9.txt has five starts at 2.82e-03 and
one at 3.25e-03 (norm 9.15), not "all". (2) The 9-cell induced matching of r937_near9.txt and the statement that it
cannot be extended by a tenth row were checked exactly; the second holds over every field (the conditions with two
matching rows already force the tenth rows to vanish). Details: audits/AUDIT_Q444_NUMERICAL_CLAUDE.md.
Verdict: second AI audit: no gap found (numerical evidence only, as the file says).
