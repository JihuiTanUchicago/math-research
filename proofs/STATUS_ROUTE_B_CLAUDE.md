# Route B to NP-hardness of order-3 subrank: status (round 770)

Goal. C642: Q(T_Z) = nu_ind(Z) for tight supports Z in which every value lies in at most two cells. With R136
(nu_ind is NP-hard on such supports) this gives NP-hardness of order-3 subrank. Route B proves C642 by induction on the
number d of a-values: if Q(Z) = d use Lemma F, if Q(Z) < d use Lemma K to delete an a-group without lowering Q.

## Proved (all PENDING AUDIT)
- Lemma F (C676): Q(T_Z) = d implies a perfect induced matching. Full proof in proofs/LEMMA_F_PROOF_CLAUDE.md (R172,
  assembled from R149, R154, R158, R164-R171; gaps G1-G3 closed in round 758; tightness used only through two parity
  obstructions). Independent exhaustive checks: d <= 5 (R160), d = 6 (R173, complete census). Rule RC5 checked on
  4221758 (d = 5), 3092170 (d = 6) and 827074 (d = 7) reduced solutions.
- Lemma K partial results: R150 (for fixed B, C a zero A-column exists iff the group matrices are dependent), R151
  (codimension-one normal form of the hard case), R159 (Laplace deletion), Lemma K' (diagonal group matrices imply a
  deletable group). Useful reformulation (round 760, given Lemma F): codimension-one Lemma K is equivalent to
  "Q(Z) = d - 1 implies nu_ind(Z) >= d - 1".

## Remaining gap: Lemma K (C698)
If Q(Z) = r < d, some a-group can be deleted without lowering Q. Equivalent forms: some optimal restriction has a
zero A-column; for fixed (B, C), the group matrices M_p are dependent (R150). Correct codimension-one normal form
(F096): with R the r groups other than q (A_R invertible) and K = support of the circuit, M_p + N_p M_q = D_p with the D_p
independent diagonal matrices.
Strongest data: no failure in 12152 + 357 F2 checks (C698); the deletable group lies in the circuit {q} u K in 864 of
868 hard codimension-one cases; local absorption radius <= 2 in all data (C716, codimension 1 and 2).

## Failed approaches for Lemma K (one line each)
- F067 pure-cell substitution in non-full restrictions; F068 one-sided (B-only or C-only) modification; F069 bounded
  row moves (98.8%); F083 zero-pattern relaxation of general restrictions; F087 radius-0 absorption; F088 private
  values do not force radius 0; F092 generic pattern relaxation vacuous; F093 merging p and q (4-cell groups break
  Lemma F); F094 image-level deletion (also based on the wrong normal form); F095 |K| >= 2 pattern rules; F096 the
  normal form A = [I | N] is not WLOG (withdrew the |K| = 1 certifications of rounds 763, 766); F097 the deletable group
  can lie outside the circuit.
- Lemma F attempts that did not work, for reference: F070-F091 (read-off rules, local moves, greedy rules V3 and the
  all-non-degenerate rule, which were superseded by the uniform rule RC5).

## Route A (L*, C665, Proposition R145) re-evaluated
L* is a cell-deletion lemma around centres: Q(Z) <= max over neighbours y of a centre z of Q(Z_y). It is equivalent to
C642 on the class containing the R136 instances (R145). Lemma F does not apply to it directly: L* never reaches a full
restriction, and its deletions are of single cells around a centre, while Lemma F's machinery describes full
restrictions (diagonal group matrices). The only bridge is the same as for route B: a deletion lemma for non-full
restrictions. So both routes need the same missing ingredient, and route B has the advantage that the full case is now
proved.
Data from round 770 (experiments/s22/r770_anycoord.py, r770_a.txt, r770_b.txt; hard codimension-one F2 cases): an
a-group is deletable in all 365 cases, while a b-value is deletable only in 199 and a c-value in 316; the a-coordinate
(the one with d = r + 1 values) is the right one to delete in.

## Decision and next targets
Push route B. Next targets, in order:
1. A computer certificate of C642 for d = 4 over every field: corrected codimension-one pattern system (r768_sys.py)
   plus CEGAR with exact checks restricted to the circuit groups (round 767: the circuit subsystem alone is infeasible in
   10 of 12 tested cases), with the single-Rabinowitsch Groebner check. At d = 4 only Q = 3 with nu_ind = 2 matters:
   nu_ind >= 2 on all 266930 sampled tight connected d = 4 supports (nu_ind = 2: 1454, 3: 202076, 4: 63400), so Q <= 2
   needs nothing and Q = 4 is Lemma F.
2. A structural lemma for codimension one in terms of the circuit and its neighbours (radius <= 1 by F097 and C716),
   analogous to R154 + R166 for Lemma F.

Round 770 attempt at target 1: corrected CEGAR (experiments/s22/r770_cegar.py: r768_sys.py pattern system, exact
Groebner check of the circuit subsystem with single Rabinowitsch variable, blocking the exact circuit pattern with its
SDR) did not finish a single d = 4 support in 9 minutes on either core: the circuit patterns are too many for
exact-pattern blocking. Needed: blocking by small cores (per circuit group p: the pair (p, q) with target diagonal,
cores as in r765_core.py) or explicit rules.

Round 771 (experiments/s22/r771_cegar.py, r771_pair.py; r771_a.txt, r771_b.txt): per-pair exact checks with greedy
cores. For each circuit group p the pair subsystem (cells of p and q, M_p + N M_q off-diagonal zero, (i_p, i_p) entry
nonzero) is checked by Groebner (single Rabinowitsch variable) and an infeasible pattern is generalized to a core clause.
Result on the first d = 4 supports: |K| = 1 systems become unsatisfiable (one needed 36 cores, 431 s), so the pair
checks capture the |K| = 1 obstruction; |K| = 2 systems pass all pair checks and the joint circuit check (q, p_1, p_2;
20 s limit) times out (five such systems in 15 minutes). Next: before the joint check, add the eliminated "virtual pair"
(N_2 M_{p_1} - N_1 M_{p_2} = N_2 D_1 - N_1 D_2, a 4-cell family with diagonal target, q eliminated) as a further
pair-type exact check with cores; it is necessary and much smaller than the joint system.

Round 772 (experiments/s22/r772_cegar.py, r772_pair.py; r772_a.txt, r772_b.txt): added the virtual-pair check
(q eliminated: N_2 M_{p_1} - N_1 M_{p_2} has zero off-diagonal part) with cores, and raised the joint limit to 90 s.
In 18 minutes on two cores: |K| = 1 systems again unsatisfiable (35 cores, 413 s); the |K| = 2 systems pass the pair
checks, the virtual check blocks only rarely (1 core in 4 virtual checks), and the joint check (q, p_1, p_2) still times
out at 90 s (three systems). sympy's Groebner basis is the bottleneck for the joint circuit system (about 36 coordinates);
installing a faster system (Singular) was not permitted in this environment, so the joint step needs either a structural
reduction (e.g. use the pair structure already known: by R154-type reasoning each pair's 4 cells give constrained
shapes) or a smarter elimination (solve the linear part in the c-vectors first for fixed b-patterns).

Round 773: what are the |K| = 2 joint systems that time out? (experiments/s22/r773_dump.py dumps them as
r773_dump_0.pkl, r773_dump_1.pkl; r773_num.py, r773_num2.py: numeric search over complex points with all pattern-nonzero
coordinates written as exp(w), so they stay nonzero, and the diagonal targets normalized to 1 and exp(u).)
- dump 1 (circuit groups 1, 3, q = 0; 20 unknowns): residual 2e-14 only with a diagonal entry 2e-16 and coordinate
  ratio 2.7e5: the solutions degenerate (the required nonzero diagonal entry tends to 0), which suggests infeasibility.
- dump 0 (circuit 1, 2, q = 0): with normalized diagonals the residual reaches 2e-15 with the smaller diagonal 0.021 and
  coordinate ratio 1.6e4: inconclusive (possibly a solution, possibly a path to a point at infinity).
So the timeouts are not obviously feasible; the next step is an exact decision for these two systems (long Groebner run in
the background, or an exact rational point near the numeric one).
