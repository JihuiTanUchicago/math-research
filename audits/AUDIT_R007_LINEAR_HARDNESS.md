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
