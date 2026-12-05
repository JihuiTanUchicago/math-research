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
