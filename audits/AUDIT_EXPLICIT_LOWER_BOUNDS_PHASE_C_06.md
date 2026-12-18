# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md (LB22, LB23, LB24)

## Pass 1, 2026-12-04 (run 15, checklist item 24c-5)

Audited blob: ae02d832a3 (last commit touching the file: 286e843; HEAD at
audit time 2c42f4e). Scope: the whole file, line by line; all finite data
of LB23 and LB24 recomputed independently (C for the 10,795 planes,
Python for the exceptional plane and the slices). NOT in scope: the SAT
runs mentioned in the last section (UNKNOWN, nothing rests on them); the
repository scripts phase_c6_*.py and pilot.py were not read and not run;
author-family *_AUDIT.md files not read. Inputs from earlier audited
items: LB05 = Theorem M (sigma(zT) >= h_gamma(T)), LB10, R010.

### Findings

- LB22: OK. From Q = AB + DE + FG and gamma_2(Q) = 0: QAB = AB(DE + FG)
  = DEFG; hence QAB is killed by A, B (as a multiple of AB) and by D, E,
  F, G. Extension to B orthogonal to A by B = B_0 + (B + B_0) and
  linearity: checked. K_J depends only on J (a change of basis of a plane
  over F_2 fixes A wedge B). The two necessary conditions follow.
- LB23, enumeration: OK, reproduced exactly. dim K_J: 2 for 574 planes,
  4 for 2,750 (total 3,324 below 6); 7,471 planes with dim >= 6, of which
  7,470 fail Q in mu(Lambda^2 K_J); the survivor is span(f_0, f_1) with
  dim K_J = 46, rank of mu on Lambda^2 K_J equal to 376, fiber dimension
  1035 - 376 = 659. Full histogram in the output below.
- LB23, exceptional plane: OK. f_0, f_1 contain only monomials with
  exactly one x variable; A' = x0(y0+y1), B' = x0(y0+y1+w0+w2), Q' as
  stated, A'B' = 0, gamma_3 of the cubic of Q' is the top monomial
  (sigma(Q') = 3 by Theorem M). Pairing-one case: sigma(Q') <= 2,
  contradiction. Orthogonal case: an isotropic pair extends to a
  symplectic basis with Q = AC + BD + FG; after y1 -> y0, w2 -> w0 both
  A, B vanish, Q'' = x0[y0 w0 (z0 + z1) + y2 z2 w1], gamma_2 of the
  bracket is y0 y2 z0 z2 w0 w1 + y0 y2 z1 z2 w0 w1, nonzero, so
  sigma(Q'') >= 2 against sigma(Q'') <= 1. Checked by hand and by machine.
- Corollary: OK (in an extension of U by at most four directions a
  six-dimensional support meets U in dimension >= 2; rank bound 14 - 2).
- LB24: OK. The hand argument is complete for group x and only sketched
  for the other groups; the 28 values of gamma_3 were recomputed (top
  monomial exactly for the 16 functionals of odd weight). A uniform
  argument for all groups (every nonzero word of the code has weight
  three) was appended to the proof file as an auditor remark. Among the
  255 nonzero elements of U exactly one, f_0 + f_1, is killed by one of
  the 16 projections (the all-ones slice of group w): reproduced.

No GAP or ERROR. One remark appended to the proof file ("Auditor
revision": no statement changed).

### Tests

`/tmp/a56` (same program as for C_05, lines T4) and
`python3 audits/scripts/audit_lb_phase_c_05_06.py`. Output:

```
T4 survivor plane a=1 b=2 dim K_J=46 rank mu(Lambda^2 K_J)=376 fiber dim=659
T4 dim K_J histogram: 2:574 4:2750 6:3906 8:1900 10:686 12:378 14:214 16:146 18:79 20:54 22:28 24:28 26:25 28:5 30:3 32:3 34:8 38:3 40:4 46:1 ; planes with dim>=6: 7471 ; Q not in mu(Lambda^2 K_J): 7470 ; survivors: 1
f0, f1 only x-cross terms: True
A' = x0y0 + x0y1
B' = x0y0 + x0y1 + x0w0 + x0w2
Q' = x0y0z0w0 + x0y2z2w1 + x0y1z1w2
A'B' = 0
A'' = 0 ; B'' = 0
Q'' = x0y0z0w0 + x0y0z1w0 + x0y2z2w1
gamma_2 of the cubic of Q'' = y0y2z0z2w0w1 + y0y2z1z2w0w1
gamma_3 of the cubic of Q' = y0y1y2z0z1z2w0w1w2
projections with gamma_3 = top monomial: 16 of 28; exactly those with wt(c) odd: True
nonzero elements of U killed by one of the 16 projections: {3: [(3, 7)]}
```

### Not checked / for a later pass

- No positive control for the LB22 test (a planted rank-six lift of a
  form with gamma_2 = 0, for which S in K_J and Q in mu(Lambda^2 K_J)
  must hold); the agreement of two independent implementations on every
  count is the only evidence that the K_J routine is right.
- LB22 applied to planes NOT inside U (the "global" use) is untested.

Verdict: second AI audit: no gap found.

## Pass 2, 2026-12-18 (run 278, checklist item 24c-6, re-audit rule (b))

Audited blob: 76738374f9 (file unchanged since the auditor revision of pass 1).
Scope: the whole file (90 lines) reread line by line; LB22, the two
symplectic cases of the exceptional plane, the Corollary (both the
"extension by four directions" form and the rank bound 12) and LB24 with
its consequence rederived by hand. New machine angles, chosen from the
"not checked" list of pass 1. NOT redone: the enumeration of the 10,795
planes and the 255 vectors of U (reproduced in pass 1). Not in scope: the
SAT remarks of the last section; repository scripts phase_c6_*.py.

### Findings

- LB22: OK. Inputs checked again: gamma_2(AB) = 0 for quadrics A, B and
  gamma_2 of a sum is the sum of pairwise products plus the gamma_2 of the
  terms, so gamma_2(AB + DE + FG) = ABDE + ABFG + DEFG; A^2 = 0 for a
  quadric over F_2. A symplectic basis of S for the inverse form of H puts
  H in the form A^B + D^E + F^G (over F_2 the standard matrix is its own
  inverse). Positive control now exists (T1): planted rank-six lifts of
  quartics with gamma_2 = 0 at n = 12; Q A B C = 0 on all 216 basis triples,
  S inside K_J and Q in mu(Lambda^2 K_J) on 100 random planes J of S per
  family, with a routine written from the statement. Negative control
  (T2): for generic rank-six lifts (gamma_2 != 0) the trilinear identity
  fails (288 basis triples in 4 instances) and no plane passes; for planes
  not inside S no test passes. So the K_J test can both accept and reject.
  Limit of the control: in family 2 (form not divisible by a variable)
  Q A B = 0 for every plane, so K_J is everything and the test is vacuous
  there; the informative cases are the 69 planes of family 1 with
  dim K_J in {24, 26, 32}.
- LB23, orthogonal case of the exceptional plane: OK, and now confirmed
  WITHOUT Theorem M (T3): in the 8 variables of Q'' the kernel of
  F -> F Q'' on quadrics has dimension 16; for none of its 65,535 nonzero
  elements F is Q'' in F.Lambda^2; hence Q'' is not a product of two
  quadrics. (Control: a genuine product is found by the same test.)
  The pairing-one case still rests on Theorem M (sigma(Q') = 3, LB05);
  an exhaustive test of sigma(Q') >= 3 in 10 variables was not attempted.
- Corollary: OK. Both directions of "Equivalently" hold (dim(S cap U) >= 2
  iff U + S is an extension of U by at most four directions). Rank loss at
  most 2 per kernel dimension: also sampled (T4, 2961 random alternating
  matrices, loss in {0, 2}).
- LB24 and its consequence: OK (nothing new; the auditor remark of pass 1
  was reread and is correct: two distinct codewords agree in exactly one
  coordinate).

No GAP, no ERROR, no MINOR. Proof file not modified.

### Tests

`python3 audits/scripts/audit_lb_phase_c_06_pass2.py` (7 s). Output:

```
T3 dim ker(F -> F Q'') on quadrics: 16
T3 quadrics F with F Q'' = 0 tested: 65535 ; Q'' in F.Lambda^2: 0 (0 means sigma(Q'') >= 2)
T3 control (a product): dim kernel 22 ; product found by the same test: True
T4 rank loss under a quotient by a line, histogram: {0: 2502, 2: 459} max 2
T1/T2 family 1 {'inst': 4, 'g2zero': 4, 'tri_fail': 0, 'planes': 100, 'S_in_K': 100, 'Q_in': 100, 'outJ': 24, 'outJ_S_in_K': 0, 'outJ_Qin': 0} dim K_J histogram {24: 23, 26: 42, 32: 4, 66: 31}
T1/T2 family 2 {'inst': 4, 'g2zero': 4, 'tri_fail': 0, 'planes': 100, 'S_in_K': 100, 'Q_in': 100, 'outJ': 24, 'outJ_S_in_K': 0, 'outJ_Qin': 0} dim K_J histogram {66: 100}
T1/T2 family 3 {'inst': 4, 'g2zero': 0, 'tri_fail': 288, 'planes': 100, 'S_in_K': 0, 'Q_in': 0, 'outJ': 24, 'outJ_S_in_K': 0, 'outJ_Qin': 0} dim K_J histogram {2: 24, 4: 48, 6: 28}
```

### For a later pass

- A planted form with gamma_2 = 0, strength three, NOT divisible by a
  variable and with Q A B != 0 for some plane (none of the two families
  has all three properties).
- sigma(Q') >= 3 independently of Theorem M.

Verdict: second AI audit: no gap found.
