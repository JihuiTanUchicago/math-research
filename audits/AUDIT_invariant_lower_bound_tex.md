# Audit of papers/invariant_lower_bound.tex and proofs/INVARIANT_LOWER_BOUND.md (R037, R038, R039)

## Pass 1, 2026-12-11 (second AI audit, run 160; checklist item 28 and one file of row 26c-5)

- Audited blobs (before the auditor edits): papers/invariant_lower_bound.tex 0df33aae9c;
  proofs/INVARIANT_LOWER_BOUND.md a58a2f5c17 (not edited). HEAD 3461595.
- Scope: both files read completely, line by line. Every statement of the manuscript (Definition 1,
  Theorem 2, Lemmas 3, 4, Proposition 5, Lemmas 6, 7, Theorem 8, the two paragraphs and the table of
  Section 6, Remarks 1 to 4) rederived by hand; the note compared with it round by round (343 to 354).
  NOT checked: the cited papers (Katz-Tao, Green-Ruzsa, Lemm, Tao arXiv:2511.15135); the SAT searches of
  rounds 345, 349, 350 (negative or inconclusive, no claim rests on them); that the decomposition LB34 is
  H-invariant (author script r359.py rerun only, output identical to r359_results.txt).
- Auditor: a Claude session of the same model family as the author; not an independent human review.

### Findings, manuscript

| Part | Check | Finding |
|---|---|---|
| Section 1 | A^2 = 0 in characteristic 2, mu well defined on Lambda^2 E, sigma = half the least rank of a lift (normal form of an alternating form). tau_d fixes Q_C; H_g has order p and moves every variable outside group g (l_k(d) != 0 by pairwise independence). | OK |
| Section 1, comparisons | "sigma(Q_C) >= p (restrict to one variable)": the restriction is x times p disjoint monomials (three labels injective on a line), but the bound then needs Theorem M (LB05), not cited. p^2/6: LB11 is written for lambda = 2, its proof uses only that C is MDS. LB34 count: p >= 5. | MINOR (missing citation; annotated) |
| Step 1 | Only E_12 x E_34, E_13 x E_24, E_14 x E_23 reach multidegree (1,1,1,1); each block is a submatrix of the matrix of the lift, so rank T^(k) <= rank H; R <= 3 rank H, hence (1/2) rank H >= R/6 and 1/18 = (1/6)(1/3). | OK |
| Step 2 | x_{k,u} = sum_r zeta^{-ru} v_{k,r} because p = 1 in K; eigenvalue zeta^{-r nu_k t}; invariants = support on the plane; coefficient of Q_C equal to zeta^{-a tau(r)} on the plane and 0 off it; block structure; rank T^(k) = sum of block ranks. All confirmed numerically (test F). | OK |
| Lemma 3 (forms) | Rederived; the case theta' = 0 (tau = 0 on the plane) is covered by the same computation. Numerically: the map (f1, f2) is a bijection of the plane for all six pairs (test F). A code with two dependent forms makes the test fail, as it should. | OK |
| Lemma 4 (ineq) | Rederived: kernel of m -> sum m_r s_1(r) has dimension >= |J| - dim S; its image under m -> sum m_r e_tau(r) is injective and lies in Y; disjoint coordinate supports give a direct sum. Uses s_2(r), s_3(r) only for r in P, so the index sets r_k(P) are right. | OK |
| Proposition 5 | Sum over the p^2 translates; each line of class k is counted p |r_k(P)| times. | OK |
| Lemma 6 (pts) | Triangle: each r_k takes two values, tau three; fewer than 9^m/(2p) colliding pairs for some multiplier; (1/2)(3/2)^m >= (1/3) p^{1 - log_3 2}. Constructed for every prime below 200 (test P1). | OK |
| Lemma 7 (types) | Type class bounds standard. The step |E_N| >= p/|E|^{N_0} is asserted without proof: proof supplied (note 1 in the .tex; M(N+N_0)/M(N) <= e^{N_0 h}). Silent uses of h_k <= h and h > 0. | MINOR (missing step, supplied) |
| Theorem 8 (sd) | Follows from Lemma 7, Proposition 5 and (2). Wording: a statement about a family of codes that are reductions of one rational configuration. With the cardinality definition of SD the last sentence is unconditional (uniform weights); the quoted equivalence is needed only for the entropy definition. | MINOR (wording; annotated) |
| Abstract | "any number below 2 - 1/SD" was stated without the condition that the body states. | MINOR (parenthesis added) |
| "Which exponent" | The listed normalized slopes depend on the assignment of the three small slopes to 0, 1, infinity. Auditor values: 1/2, -1, -1, 2 (lambda = 2); 2/3, -2, -1/2, 3/2 (lambda = 3). All in the orbit of 1 - lambda, exact for lambda = 2..8 (test P2); the conclusion SD_lambda for all four subgroups stands. | MINOR (convention) |
| Table | Entropies and ratios 1.8505, 1.8798, 1.8930 reproduced from the integer weights (test P3); target injective on the three supports. The weights sum to 10000, 9998, 10005, not 10^4. 2 - 1/1.77898 = 1.43788. | MINOR (wording corrected, original kept in a comment) |
| Remark 1 | Six points: 3, 3, 3, 6 values; constant 1/24 = (1/6)(1/2)(1/2). Needs p >= 7 (x - y takes four values mod 5); trivial for p = 3, 5. | MINOR (annotated) |
| Remarks 2 to 4 | |P| <= |r_1(P)||r_2(P)| and |P| <= p give ratio <= sqrt p. Two classes: product set, tau injective because values < s^2 <= p. Averaging over H_g: p odd, rank at most p times. | OK |
| Build | pdflatex twice, output directory outside the repository: 6 pages, no error, before and after the auditor edits. | OK |

No GAP, no ERROR. Verdict: second AI audit: no gap found (Theorems 2 and 8 as stated in the body; the
lambda = 2 exponent 1.4378 and the ceiling 2 - 6/11 are conditional on the cited papers).

### Findings, note (proofs/INVARIANT_LOWER_BOUND.md)

| Part | Check | Finding |
|---|---|---|
| R037 Steps 1 to 4 | Special case lambda = 2, g = 1 of the manuscript; signs agree (tau = -(r_2 + r_4) on the plane, so zeta^{-a tau} = zeta^{a(r_2+r_4)}; third class indexed by -(i+2j)). | OK |
| R037 Step 5 | Base-7 digits in the six-point set: the three small forms have at most 3^k values, b - a has 6^k values of absolute value < 7^k/2. Confirmed for k <= 3 (test P8). (1/12) p^{1+log_7 2}. | OK |
| Addendum 344 | Random multipliers: 1/24 p^{1+log_6 2}; general exponent 2 - log m_0/log g_0. | OK |
| Round 345 | Problem (star star) and the "linear bound only" paragraph are a description and a sketch, not a claim. Slice rank of 1_Pi equal to p: group tensor of Z_p, diagonalizable over K. "Limit of symmetrization" correct. | OK (no theorem claimed) |
| R038 | Same proof as the manuscript. | OK |
| Round 348 | Both configurations verified (10 and 7 points, sizes 4,4,4 and 3,3,3; constants 1/30, 1/28) (test P6). | OK |
| Round 349 | Table: author script rerun, identical; not independent. Descent: phi(T) has rank <= d rank_K T (expand both factors in an F_2-basis of K_0); phi(Q) = Q since phi(1) = 1. | OK |
| R039 | Proof is for the cardinality definition of SD written in round 351 (one point per target value; M^n <= p^{1/alpha}; cost >= p^{2-1/alpha}/(2|E|)). Round 352 says Tao's definition is the entropy one and quotes the equivalence: consistent, but round 351 calls the cardinality form "the notation of Tao". Slope map r -> r/(r-1) after division by lambda sends lambda - 1 to 1 - lambda. | OK (reading note) |
| Round 352 | Seven points: weights sum to 1000; entropies 0.978822, 0.979999, 0.979999, 1.802650, ratio 1.83944, same for every lambda >= 3 (test P7); for lambda = 2 two target values coincide. | OK |
| Rounds 353, 354 | As the table and Lemma 7 of the manuscript. | OK |

No GAP, no ERROR. Verdict: second AI audit: no gap found.

### Tests (standard library only)

F. `python3 audits/scripts/audit_invariant_lb_fourier.py` (10 s). For p = 3, 5, 7, lambda = 2, 3, 4,
every g, and one code not of the form (a, b, a+b, a+lambda b): three random H_g-invariant tensors over
F_2 with sum Q_C (Q_C split by rows plus orbit sums of random sparse tensors). Checks: Lemma 3; Fourier
coefficients of Q_C (arithmetic in F_4, F_16, F_8); support of the invariant tensors on the plane;
F_2-rank of each flattening = sum of the K-ranks of its p Fourier blocks; Lemma 4 on 4000 random
tau-injective sets per instance (subsets of a transversal, full lines, small sets) with the true block
ranks; Proposition 5; cost >= (1/3) p^{2 - log_3 2}. Output ends with `ALL CHECKS PASSED`; costs found
between p^2 and 2 p^2 (for instance p = 7: 49 to 84; p = 3: 12 to 21).

P. `python3 audits/scripts/audit_invariant_lb_points.py` (1 s). Output:
```
(1) Lemma pts: all primes < 200, lambda 2..5, g 1..4: least (found ratio)/(claimed bound) = 1.166
(2) lambda 2 normalized target slopes for g = 1..4: ['1/2', '-1', '-1', '2'] in orbit of 1-lambda: True
(2) lambda 3 normalized target slopes for g = 1..4: ['2/3', '-2', '-1/2', '3/2'] in orbit of 1-lambda: True
    (same for lambda = 4..8)
(3) lambda 3 grid 4x3 sum of weights 10000 points 12 target injective True H: [1.036725, 1.036632, 1.037052] 1.919157 ratio 1.85059 exponent 1.45963
(3) lambda 4 grid 5x4 sum of weights 9998 points 18 target injective True H: [1.289389, 1.289891, 1.28917] 2.424858 ratio 1.87989 exponent 1.46805
(3) lambda 5 grid 5x5 sum of weights 10005 points 25 target injective True H: [1.447563, 1.447563, 1.448118] 2.741369 ratio 1.89306 exponent 1.47175
(4) |E_{N+N0}| <= |E|^{N0} |E_N| and <= e^{N0 h} |E_N|: 4400 cases, violations 0
(5) six points: sizes of x, y, x+y, x-y: [3, 3, 3, 6] ; x-y distinct mod p for p >= 7: True ; mod 5: 4
(6) lambda 2 points 10 sizes of i, j, i+lam j, target: [4, 4, 4, 10] exponent 1.3979 constant 1/30
(6) lambda 3 points 7 sizes of i, j, i+lam j, target: [3, 3, 3, 7] exponent 1.4354 constant 1/28
(7) lambda 3 entropies [0.978822, 0.979999, 0.979999] target 1.80265 ratio 1.83944 exponent 1.45636
(8) k 3 p 347 sizes of i, j, i+2j, i+j mod p: [27, 27, 27, 216]
ALL CHECKS PASSED
```

### Repair made

papers/invariant_lower_bound.tex: one parenthesis added in the abstract; "integers over 10^4" reworded
(original kept in a comment); a comment block of six notes after \end{document} (with the missing step
of Lemma 7). proofs/INVARIANT_LOWER_BOUND.md: not touched.

### For a later pass

The cited statements with web access (definition of SD in Tao's paper: entropy or cardinality; whether
Lemm's 1.77898 is a set or a weighted configuration; the Green-Ruzsa equivalence). A solution of (star)
of cost below p^2 for a test of Lemma 4 nearer to equality (the cost 30 at p = 7 of r353). Whether LB34
is H_1-invariant as Section 1 says.
