# Audit of proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md (R231, R232, R233)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 49

- Audited blob: e9a46177cd before the auditor revision (last commit touching the file: cd78dd3; HEAD 02910f7).
- Scope: the whole file (157 lines) read line by line. Proofs checked step by step: the witness characterisation of
  Step 1, R231 (a), (b), (c) and the complex variant, the corrected proof of R232, the finite-field remark of round 976,
  the projection lemma and R233. Read as records only: the plan, the literature paragraphs, round 977 (numerical run,
  declared inconclusive by the author). Not read: experiments/s25, proofs/REVIEW_R231_AGENT.md, REVIEW_R232, REVIEW_R233
  (the audit is independent of them). Not verified: the content of the cited theorems (Grigoriev-Pasechnik 2005,
  Theorem 1.2 and Corollary 1.6; de Silva-Lim 2008; the arXiv numbers), no access to the sources in this run.
- Script: audits/scripts/audit_r231_r233_r234.py (modes char, hyper, r231, r232, r233; standard library, exact
  arithmetic over Q and F_2).

### Findings

Witness characterisation (Step 1; any field): OK. C with C v_ij = delta_ij e_i exists iff the classes of v_11, ..., v_kk
in U / W are independent (define C on U / W, extend). Consequences n_3 >= r + 2 and the cases n_3 = 2, 3: OK. The
remark on n_3 >= 4 is correct: if rank(v_11, v_12, v_21, v_22) = 4 at one complex point, some 4-minor is a nonzero
polynomial in (x, y), hence nonzero at a real point. C over R has Q_R = 1: OK (r = 0 forced, zero divisors needed).

R231 (a): OK. Delta is multiplied by (det g_1 det g_2 det g_3)^2 (verified exactly on 1500 tensors). The
self-contained argument is complete: two distinct roots in P^1(R); a zero slice at a root makes the two slices
proportional, so det(s S_1 + t S_2) is a multiple of a square and Delta = 0; dependent left (or right) vectors give a
pencil of rank <= 1 and Delta = 0. Converse: Delta(<2>) = 1.

R231 (b): OK. The third-factor slices of (A x B x C)T are A M(C_k) B^T, so the binary form is f_{A,B} on the row
space of C (dependent rows give discriminant 0). A real quadratic form is indefinite iff it has discriminant > 0 on
some plane.

R231 (c): OK. The expansion of det(A M B^T) is correct and multilinear in the four rows; coordinate rows give the
minors. Spaces of semidefinite forms have dimension <= 1: the argument (K u -K = P forces K to contain a line) is
complete. The multilinear lemma is correct over an infinite field: with a base point z, F(z) != 0, each one-argument
change stays on the line of F(z) as long as the previous value is nonzero; the good set is open, nonempty (it contains
z) and dense. MINOR: the lemma uses that the field is infinite; this holds in both uses (R, algebraically closed) and
is the reason why the finite-field remark of round 976 has no linear-algebra form. Converse direction and the final
statement (dim L >= 2, or one indefinite generator): OK. Complex variant: OK for characteristic != 2 (a form of rank
>= 2 has a plane with nonzero discriminant; two independent squares add to a form of rank 2).

R232, first proof (infinitesimals): superseded by the author; not audited beyond noting that the file already marks
it as replaced.

R232, corrected proof: the reduction to Grigoriev-Pasechnik is OK. Checked: rank(all) = rank(off) + k iff witness;
the disjunction over r = 0, ..., n_3 - k of "all (r+1)-minors of the off-diagonal block vanish and some (r+k)-minor of
the full matrix is nonzero" is equivalent to it (385 random matrices, 0 mismatches); Z(p_r(Q')) nonempty iff F_r = 0
and G_r > 0 somewhere; degree of p_r at most 4 n_3 + 2; Q' has m + 1 = k^2 n_3 + 1 quadratic components in
N + 1 variables. The theorem therefore rests on the cited statement (sampling for Z(p(Q(X))) in (dN)^{O(m)}
operations with a bit-size bound for integer input). The abstract of the cited paper states the operation count; the
theorem and corollary numbers and the bit-size clause were NOT checked against the source in this audit. Status
wording: R232 (and hence R233) is conditional on that citation as far as this audit goes.

Finite-field remark (round 976, odd q): OK, same argument as (a); not registered.

Projection lemma (round 978; any field): OK. dim U <= min(k^2, n_3) = m; a coordinate projection injective on U keeps
independence modulo W because W and the diagonal vectors lie in U. Converse: T[:, :, S] is a restriction of T.
Confirmed over F_2 (k = 2, m = 4): on 610 tensors of formats 3 x 3 x 5, 3 x 3 x 6, 2 x 3 x 6, 2 x 2 x 6 every witness
(about 69,000) is kept by some S and no projection creates one; 160 of the tensors have Q = 1.

R233: OK given R232 (at most C(n_3, m) instances with third dimension m <= k^2). The three-factor form quoted in the
registry row follows by applying the lemma to one factor after the other (each application is to a restriction of the
previous tensor): OK; not tested numerically.

### Tests (python3 audits/scripts/audit_r231_r233_r234.py <mode>)

- char (0.7 s): witness condition against the definition (A x B x C)T = <2> with complete search over C, over F_2,
  for every (x_1, x_2, y_1, y_2): 60 tensors 2 x 2 x 3 and 12 tensors 2 x 3 x 4, 0 pointwise mismatches.
- hyper (30 s): 1500 integer 2 x 2 x 2 tensors; transformation law exact on all; 833 with Delta a positive square:
  the two rational roots give rank-one slices and an explicit witness, verified by the characterisation; 328 with
  Delta <= 0: no witness with entries in {-2, ..., 2} (every third tensor searched).
- r231 (14 s): 104 tensors (70 random sparse with entries 0, +-1 in six formats up to 3 x 3 x 4; C over R, W, padded
  2 x 2 x 3 blocks under random integer changes of basis; rank-one flattenings). Criterion computed exactly (rank of
  the span of minors; semidefiniteness by principal minors). Criterion false (39 tensors, dim L = 0 or 1): no witness
  with entries in {-1, 0, 1} and every f_{A,B} with such rows semidefinite. Criterion true (65 tensors, dim L from 1 to
  9): an explicit integer witness for 60, an explicit restriction with Delta > 0 for the other 5. No disagreement.
- r232 (0.1 s), r233 (2 s): as quoted above.

Outputs (run 49):
```
char F2 2x2x3: 60 tensors, all (x1,x2,y1,y2): pointwise mismatches 0; Q>=2 for 53
char F2 2x3x4: 12 tensors, all (x1,x2,y1,y2): pointwise mismatches 0; Q>=2 for 12
hyper: 1500 tensors; Delta > 0: 1172 (square: 833, explicit witness verified for each); Delta <= 0: 328, no witness in {-2..2} for every third; transformation law exact on all
r231 ('C/R', False, 1, ...) 12   ('W', False, 1, ...) 8   ('flat', False, 0, ...) 6   ('pad', False, 1, ...) 5   ('pad', True, 1, 'Delta>0 certificate') 3
r231 ('sparse', False, 0) 6   ('sparse', False, 1) 2   ('sparse', True, 1, 'Delta>0 certificate') 2   ('sparse', True, d, 'witness') 6, 7, 25, 3, 6, 3, 1, 9 for d = 1, 2, 3, 4, 5, 6, 7, 9
r232 encoding: 385 matrices, witnesses 174, mismatches 0
r233 lemma F2 3x3x5: 60 + 150 tensors, 3x3x6: 40 + 150, 2x3x6: 60, 2x2x6: 150; Q>=2 for 60, 107, 40, 99, 60, 84; every witness kept by some S, none created
```

### Verdict

Second AI audit: no gap found. R231: complete and elementary. R232, R233: correct reductions; they depend on the
cited sampling theorem of Grigoriev-Pasechnik, whose exact statement (numbering, bit-size clause) this audit did not
check against the source. One MINOR (infinite field in the multilinear lemma) recorded as an auditor note in the proof
file; no statement changed.

A later pass should: check the Grigoriev-Pasechnik statement against the paper; audit Proposition prop:thr2, Lemma
lem:proj and Theorem thm:fptR of papers/subrank_complexity.tex against this file.
