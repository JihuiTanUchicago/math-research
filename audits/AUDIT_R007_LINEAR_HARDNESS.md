# Audit of proofs/R007_LINEAR_HARDNESS.md (R007)

## Pass 1, 2026-11-30 (run 10, second AI audit)

- File: proofs/R007_LINEAR_HARDNESS.md, blob 809069afae (last modifying
  commit 1c1715f) before the auditor note; blob after the note recorded in
  STATUS.md.
- Scope: the whole file read line by line (sections 1 to 5), independently
  of proofs/R007_LINEAR_HARDNESS_AUDIT.md (read only afterwards, for the
  remark at the end). Interfaces checked against the statements actually
  proved in HALF_DIMENSION.md (final theorem, R004) and
  R006_SHARP_FORCING.md (section 3 statement and section 7).
- Verdict: **second AI audit: no gap found.** No statement changed; four
  reading notes appended to the proof file.

### Findings by part

| Part | Claim | Check | Finding |
|---|---|---|---|
| §1 field | Tower of extensions T^2+T+a with Tr(a)=1 gives F_{2^l}, l a power of two in (4s, 8s] | T^2+T+a irreducible iff Tr(a)=1; a power of two lies in (4s,8s]; implemented (T1) | OK |
| §1 anchor | P_a has rank 2 rank M_a = 2l for a != 0 | bipartite form with matrix M_a; T2 checks all 15 nonzero elements of B for s=2, l=16 | OK |
| Thm 1 | sigma(Q_Z)=s, decomposition unique up to symplectic change | R004 with t=s: H=T_0 has rank 2s, support B with ranks 2l>8s, exactly the hypothesis. Unique lift; factors of an s-decomposition independent and spanning B; two isomorphisms H -> B pulling T_0 back to Omega differ by a symplectic map. Alternative argument (R001 on the difference lift, contractions of rank <= 4r <= 8s inside B) also correct | OK |
| Lemma 2 | sum H_j w_j = 0 forces w_j = 0 if all nonzero combinations have rank > 2d | Koszul: kernel of multiplication by s_k on Lambda^2 of the quotient is s_k wedge (quotient); hence H'_k in S wedge Z, rank <= 2e <= 2d. T3: exhaustive for dim 6, d=1,2; rank exactly 2d is a counterexample, so the hypothesis is needed | OK |
| §2 | clause holds iff the two 2x2 matrices have rank <= 1 for some w | det(1,a;b,w)=w+ab, det(1,w;g,0)=wg. T4: exhaustive over all 1652 formulas with m <= 2 on 3 variables, all points of A | OK |
| §3 sizes | dim X = 12s+2+2l, k <= 4s+8s+2s+4l <= 42s | l <= 8s | OK |
| Ideal criterion | monomials of I_4(U) contain a y- or z-anchor pair, two outputs, or a listed monomial generator | U = (monomial generators) + D + yZ + zZ, D made of output quadratics; ideal is bigraded (anchor, local), so componentwise reasoning is legitimate | OK |
| Thm 3 lower bound | projection to Z kills U | yes: every generator contains a non-anchor variable | OK |
| Thm 3 forward | listed five correction terms lie in the ideal | T5: exact membership test on the FULL construction: all 368 satisfying points of all 1-clause formulas (s=2, l=16, 58 variables) and two 2-clause formulas with shared variables (s=4, l=32, 114 variables, 20 points); negative controls (a forbidden term y a_0 added to F_0) rejected | OK |
| Reverse 1 | restriction to Z gives an exact s-decomposition of Q_Z | the projection kills I_4(U); symplectic change applied to the full factors preserves the sum | OK (padding with zero products implicit: note 1) |
| Reverse 2 | anchor-local mixing vanishes | (3,1) component of target and ideal is zero for local x other than y,z; Lemma 2 with d=2s, 2l>4s | OK |
| Reverse 3 | local parts equal A_i, B_i mod U_0 and y,z terms | (2,2) component without y,z of the ideal is U_0 tensor Lambda^2 Z; P_i, R_i independent | OK |
| Reverse 4 | table of guard monomials | expansion rederived by hand (cross terms y u z v' and z u' y v give yz(u v' + u' v); squares of y, z vanish); T6: the four coefficients agree with the claim in 200 random trials with u, u', v, v' over all local variables; membership/non-membership by the criterion | OK |
| Reverse 5 | yz-coefficient lies in C_0 + D | projection to outputs and y,z maps U into D; the (2 outputs, y, z) part of the ideal of D is yzD | OK |
| §4 | sigma(Qhat) = t (YES) or t+1 (NO) | R006 radical-only with A = basis of U (independent), a = s, r = k, probes for t_+; YES needs the equivalence at t-1 >= k, i.e. s >= 1 (note 2); Theta increasing in t | OK |
| §4 NP | certificate of t pairs when t <= C(n,4) | yes | OK |
| §5 | transfer 2^{max_{j<=86m} g(j)} m^{O(1)} | unused variables discarded, so input size is poly(m) | OK |

### Tests run

```
$ python3 audits/scripts/audit_r007.py
T1 ok: tower [(1, '0b1'), (2, '0b10'), (4, '0b1000'), (8, '0b10000000')] degree 16
T2 ok: all 15 nonzero elements of B have rank 32
T3 ok: Lemma 2 exhaustive for dim 6, d = 1, 2; hypothesis rank > 2d needed
T4 ok: section 2 equivalence on 1652 formulas with m <= 2 over 3 variables
T5 ok: forward certificate verified for 368 satisfying points over all 1-clause formulas (full construction, dim X = 58, 53 negative controls rejected, 0.5s)
T6 ok: the four table coefficients of step 4 equal the claimed coordinates (200 random trials)
T5 ok: forward certificate verified for 20 satisfying points over two 2-clause formulas with shared variables (full construction, dim X = 114, 3 negative controls rejected, 0.3s)
all tests passed in 1.3s
```

T1 also checks irreducibility of each T^2+T+a by exhaustive root search at
degrees <= 8, and field axioms and Frobenius of order 16 on random elements.

### Not tested

Reverse soundness (Theorem 3 on unsatisfiable formulas) is not machine
checked: it is a statement about all s-tuples of quadratics in 58 or more
variables. The forcing step (section 4) with actual probes was not run (R006
was audited separately, item 22a).

### Remark on the research session's audit file

proofs/R007_LINEAR_HARDNESS_AUDIT.md says a faithful one-clause instance
needs l >= 8 (so that 2l > 8s). With s = 2 the strict inequality needs
l >= 9, and the file's choice (a power of two in (4s, 8s]) gives l = 16,
58 variables. This is a slip in that note, not in the proof. The note's
claim that no computation was run is superseded for the forward direction by
T5 above.

### What a later pass should look at

A machine check of reverse soundness on a reduced model (anchor already
normalized, steps 4 and 5 only, small output space); the forcing step run
end to end for m = 1 with R029 probes (dimension is moderate).

## Pass 2, 2026-12-18 (run 272, second AI audit)

- Audited blob: b6f1e4ea3e (pass 1 text plus the auditor note; no change by
  the research session since pass 1). HEAD abd7315.
- Scope: sections 1 to 5 reread line by line and rederived (Theorem 1 with
  both arguments, Lemma 2, section 2, the forward and the five reverse steps
  of Theorem 3, section 4 against the statement and section 7 of
  R006_SHARP_FORCING.md, section 5). New angle (suggested by pass 1): the
  ideal I_4(U) computed exactly on the real relative construction and a
  reduced model of reverse steps 4 and 5. NOT done: reverse soundness on the
  full construction (all s-tuples of quadratics); steps 1 and 2 by machine
  (the anchor is replaced by a 4-dimensional stand-in in the script); the
  forcing step with actual probes; an unsatisfiable formula (needs s >= 4,
  50 local variables, not attempted in the time box).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Part | Check in this pass | Finding |
|---|---|---|
| Theorem 1, alternative argument | difference lift K in ker mu inside Lambda^2 B, rank 2r <= 4s; K^sharp(x ^ y) has rank <= 4r <= 8s < 2l and lies in B, hence is 0; decomposables span the dual, so K = 0 | OK |
| Lemma 2 | H'_k in s_k ^ Z + S'_k ^ Z = S ^ Z, rank <= 2e | OK |
| k and t | dim U <= 4s + 4s + 2s + 4l <= 42s; t = k + s <= 86m | OK |
| Step 2 | the only generators of positive anchor degree are yZ, zZ | OK (I2) |
| Step 3 | generators are homogeneous for (anchor degree, y degree, z degree); the component is U_0 tensor Lambda^2 Z | OK (I3, exact) |
| Step 4 | anchor-free expansion recomputed; only the "never" entries and the two restricted entries are used, and they need the necessary direction of the criterion only | OK (I1, I4, exact) |
| Step 5 | projection sends U into D; yz-coefficient in C_0 + D | OK (I5, R1, R2) |
| Section 4 against R006 | R006 with s_R006 = 0, A_i = basis of U (independent), a = this file's s, r = k; sigma_U of R006 section 3 is the sigma_U of this file; budgets t - 1 >= k, t, t + 1 with probes for t + 1 | OK |

No GAP, no ERROR. No change to the proof file.

### Tests

`python3 audits/scripts/audit_r007_pass2.py` (1 s, seeded):

```
[x1 v x2 v x3] dim U = 24, 30 variables, dim I_4(U) = 7767 of 27405
  I1 criterion (support on pattern monomials): True; pattern monomials 12678, of which in the ideal 7590
  I2 (3 anchor, 1 local not y,z) part of the ideal has dimension 0 (claim 0)
  I3 (2 anchor, 2 local, no y,z) part: dim 72, U_0 (x) Lambda^2 Z' has dim 72, equal: True
  I4 table of step 4, all 16 (block, output) pairs, exact membership as claimed: True
  I5 (2 outputs, y, z) part of the ideal of D: dim 4, yz D has dim 4, equal: True
  R1 exhaustive slice: 256 tuples, membership in the ideal iff sum u_i v'_i in C_0 + D: True; 7 tuples in the ideal (satisfying assignments of the clause: 7)
  R2 sampled general tuples: 4000 trials, 1106 with E in the ideal, conclusions of steps 4, 5 hold in all of them: True
[x1 v x1 v x2] dim U = 23, 30 variables, dim I_4(U) = 7509 of 27405
  I1 criterion (support on pattern monomials): True; pattern monomials 12678, of which in the ideal 7074
  I2 (3 anchor, 1 local not y,z) part of the ideal has dimension 0 (claim 0)
  I3 (2 anchor, 2 local, no y,z) part: dim 66, U_0 (x) Lambda^2 Z' has dim 66, equal: True
  I4 table of step 4, all 16 (block, output) pairs, exact membership as claimed: True
  I5 (2 outputs, y, z) part of the ideal of D: dim 3, yz D has dim 3, equal: True
  R1 exhaustive slice: 256 tuples, membership in the ideal iff sum u_i v'_i in C_0 + D: True; 3 tuples in the ideal (satisfying assignments of the clause: 3)
  R2 sampled general tuples: 4000 trials, 1088 with E in the ideal, conclusions of steps 4, 5 hold in all of them: True
ALL OK
```

What the script does: s = 2 (one clause, two formulas, one with a repeated
literal so that D is not spanned by monomials), 24 local variables, y, z
and a 4-dimensional stand-in for Z. I_4(U) is the span of all products of
a basis element of U with a quadratic monomial, in echelon form; every
membership statement is then exact. R1 and R2 test the anchor-free
condition of step 4 with the factors already in the normal form reached
after step 3. R2 is sampled around valid tuples (perturbation of at most
three coefficients, guard coefficients and the scalars alpha_i, beta_i
included), not exhaustive. Both formulas are satisfiable; the test checks
that membership forces the conclusions of steps 4 and 5, not that an
unsatisfiable formula has no solution.

### Verdict

second AI audit: no gap found (pass 2; conditional on the cited theorem
through R006, unconditional with R029 at dimension O(m^2)).

### For a later pass

The same exact ideal computation on an unsatisfiable formula, for example
(x) and (not x) with s = 4: split the ideal by non-output multidegree to
keep the linear algebra small, and search the normal-form tuples by
solving the bilinear system block by block. Steps 1 and 2 on a real anchor
(l = 16) by machine. Forcing end to end for m = 1.
