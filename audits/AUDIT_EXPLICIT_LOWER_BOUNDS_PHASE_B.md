# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md (LB05 = Theorem M, LB06, LB07)

## Pass 1, 2026-12-04 (run 12)

- Audited blob: 5dff670aa4ba3bff678b4827ca80e0e96488221d (HEAD 1aae836),
  before the auditor's appended remarks.
- Scope: every line read; LB05, LB06, LB07 rederived by hand step by step;
  table and witnesses recomputed. NOT in scope: the historical source of
  Theorem M (sources/claude-session/NOTES.md §6bd was not opened), the
  sentence on graph cubics (no argument is given in the file), the Z3 runs,
  the randomized lifting statistics, the cited paper; the author's
  EXPLICIT_LOWER_BOUNDS_PHASE_B_AUDIT.md was not read (independence).
- Verdict: **second AI audit: no gap found.** Remarks only.

### Findings by statement

- **LB05 (Theorem M)**. OK. A_iB_i=z(a_iG_i+b_iF_i)+F_iG_i because
  (za_i)(zb_i)=0. Γ(T)=Π(1+τa_iG_i)(1+τb_iF_i) by Lemmas 2, 3 of R010
  (valid on all of E^+, so for cubics). A term of γ_j with index sets
  D, S, U equals Π_D(a_ib_i) · Π_D P_i · Π_S(single factor). With Q_0=0,
  γ_d applied to Σ_D P_i=Σ_{S∪U} P_i gives Π_D P_i=Σ_{|J|=d, J⊆S∪U} Π_J P_i
  (γ_k(P_i)=0 for k ≥ 2). j > t iff d > u, so each J meets S and is killed
  by a single factor (F_i²=G_i²=0). Interface: h_γ(T) is basis independent
  (Lemma B1 of BASIC_IDENTITIES.md, degree ≥ 2).
  Test: product formula against the definition (20 random); nontrivial
  planted decompositions of zT of length 3 with Q_0=0 (F_1=G_2+F_3,
  F_2=G_1+F_3, G_3=G_1+G_2), dim W=12: γ_4(T)=0 in 12 of 12 while γ_3(T)≠0
  in 12 of 12; negative control without the relation: γ_4(T)≠0 in 4 of 12.
- **LB06**. OK. Same expansion with Q_0: surviving summands need J⊆U,
  so d−ℓ ≤ u, ℓ ≥ d−u=j−t ≥ 1. Corollary uses only the definition of
  h_γ as a maximum (remark added). Test: planted length 3 with
  Q_0=δG_1≠0, dim W=13, γ_4(T) in the ideal in 10 of 10 (γ_4(T)≠0 in 9);
  unrelated T of the same shape lies outside the same ideal in 8 of 10.
- **LB07**. OK. Checked: translation by a sends A_s to A_{s+2a};
  averaging over the odd group; coefficient g(u)+g(v)+g(w) (including the
  diagonal case through h_ss γ_2(A_s)); the six differences
  2(a−d), 2(b−c), 2(a−c), 2(b−d), 2(a−b), 2(c−d); AP iff classes
  {[0],[q],[2q]} (r=±3s or s=±3r give the progressions b−(c−b), b, c,
  c+(c−b) and 2a−d, a, d, 2d−a; when 3q=0 the classes are not distinct, so
  no division by 3 is needed); all nonzero classes get g=0 (needs at least
  4 classes, n ≥ 9); edge [1],[2] and a non-edge exist in the doubling
  graph. Tests: the AP criterion by enumeration of all 4-sets for odd
  n=5..27; membership by elimination for odd n=5..15: in the image for
  5, 7, not for 9, 11, 13, 15 (the file reports up to 19).
- **Table and witnesses**. All four witness lists multiply out; the XOR10
  identity XOR8+x_8x_9(x_0x_1+x_2x_3+x_4x_5+x_6x_7) holds; h_γ values
  reproduced. Lower bounds in the table come from R010 (h_γ=2) and the
  n=7 exhaustion (reproduced, see the Phase A audit).

### Tests

Command: `python3 audits/scripts/audit_lb_phase_ab.py`; final line
`ALL PASS` (lines "LB05", "LB06", "LB07", "witness phase B").

### For a later pass

Exhaustive check of σ(zT) ≥ 2 for a cubic T with h_γ(T)=2 in dim W=6 (needs
C); LB06 with t=2 and a Q_0 of height 2; the graph-cubic sentence against
the historical notes.

## Pass 2, 2026-12-18 (run 275)

- Audited blob: cd394498abf086c8477cbb7b84374e5890e25248 (the file with the
  pass 1 auditor section; last research commit of the repository: ef94e26,
  2026-12-15; the proof text is unchanged since pass 1).
- Scope: all 103 lines reread; LB05, LB06, LB07 rederived by hand again;
  new tests with angles not used in pass 1 (below). NOT in scope, as in
  pass 1: the historical source of Theorem M, the graph-cubic sentence, the
  Z3 runs and lifting statistics, the cited paper. The four bitmask
  witnesses and the table were NOT recomputed in this pass (done in pass 1).
- Verdict: **second AI audit: no gap found.** No GAP, no ERROR, no MINOR;
  the proof file is not modified.

### Findings by statement

- **LB05.** OK. Points rechecked by hand: γ_k(a_iG_i)=0 for k ≥ 2 (every
  monomial contains a factor of a_i twice after expansion in a basis
  containing a_i, or directly: Lemma 2 of R010); γ_k(F_iG_i)=0 for k ≥ 2
  because Γ(F_iG_i)=Π_m(1+τ mG_i) over the monomials m of F_i and G_i²=0;
  hence γ_d(Σ_D P_i)=Π_D P_i; j=2d+s, t=d+s+u give j−t=d−u; for j > t every
  d-subset J of S∪U meets S, and the single factor a_iG_i or b_iF_i kills
  P_i=F_iG_i. Calibration family: γ_m(T) is the top monomial, γ_2(zT)=0.
- **LB05 at t = 1 (item left by pass 1).** This case needs no computation:
  if zT=(za+F)(zb+G) then FG=0, T=aG+bF and
  γ_2(T)=γ_2(aG)+γ_2(bF)+(aG)(bF)=ab·FG=0. Sample confirmation with the
  exact single-product decider of run 274 (n=7, dim W=6): of 3000 random
  cubics T, 1572 have γ_2(T)≠0 and none of them gives a single product zT;
  the other 1428 have γ_2(T)=0 and ALL of them are single products (the
  converse is not claimed by the file; recorded as an observation only).
- **LB06.** OK. γ_d(Q_0+Σ_{S∪U}P_i)=Σ_ℓ γ_ℓ(Q_0) e_{d−ℓ}(P_i: i∈S∪U) by
  multiplicativity of Γ; surviving terms have J⊆U, so d−ℓ ≤ u and
  ℓ ≥ j−t ≥ 1. Corollary rederived (take j=h_γ(T) if t < h_γ(T)−h_γ(Q_0)).
- **LB07.** OK. Rederived: AP {a,a+d',a+2d',a+3d'} has sign classes
  [0],[2d'],[4d'], distinct exactly when 3d'≠0, which is also the condition
  for four distinct labels; with (n−1)/2 ≥ 4 nonzero classes any two classes
  r, r' have two further classes p, q, so g(r)=g(r') and then g=0 on nonzero
  classes; the doubling graph has the edge [1],[2] ([1]≠[2] since 3≠0 mod n for n ≥ 5) and a non-edge (degree ≤ 2 on
  ≥ 4 vertices).

### Tests (new in pass 2)

`python3 audits/scripts/audit_lb_phase_b_pass2.py` (3 s), γ_j computed from
the definition (elementary symmetric function of the monomials), output:

```
A. LB05, t = 2, dim W = 9: gamma_3(T) = 0 in 300 of 300 kernel lifts (297 outside the trivial syzygies; kernel dim 11..36, trivial part 3..3); control (Q_0 != 0): gamma_3 != 0 in 139 of 296
A. LB05, t = 3, dim W = 12: gamma_4(T) = 0 in 60 of 60 kernel lifts (60 outside the trivial syzygies; kernel dim 18..66, trivial part 6..6); control (Q_0 != 0): gamma_4 != 0 in 33 of 60
B. LB06, t = 2, h_gamma(Q_0) = 2, dim W = 14: gamma_4(T) in (gamma_2(Q_0)) in 6 of 6, gamma_3(T) in (Q_0, gamma_2(Q_0)) in 6 of 6
   codimension of the ideal in degree 12: [4], in degree 9: [230, 262, 298, 310]; control (T unrelated to Q_0) outside the ideal: degree 12 in 6 of 6, degree 9 in 6 of 6
C. LB07, Q_AP(n) in the pair-sum-colour image: n=5: yes, n=7: yes, n=9: no, n=11: no, n=13: no, n=15: no, n=17: no, n=19: no, n=21: no, n=23: no
ALL PASS
```

A: the decompositions are not planted by a formula: F_i are random forms of
rank ≤ 4, (G_i) is a random vector of the full kernel of (G_i)↦ΣF_iG_i
(trivial syzygies G_i=Σ_j s_ij F_j, s symmetric, would give only t products
l_jF_j), a_i, b_i random. Control: G_1 replaced by G_1+e with F_1e≠0, so
γ_{t+1} changes by γ_t(T)·a_1e, one top-degree coefficient, expected nonzero
about half of the time. B: the case suggested by pass 1 (t=2, Q_0 of height
2); both ideals are proper (codimensions printed), so the membership is not
vacuous; expected control rate in degree 12 is 15/16. C: plain elimination
without symmetry reduction; pass 1 stopped at n=15, the file at 19; now
through 23.

`gcc -O2 -o t1 audits/scripts/audit_lb_phase_b_pass2_t1.c && ./t1` (21 s),
output quoted under "LB05 at t = 1". The split 1572 / 1428 is 2.7 standard
deviations from the exact expectation 1497 / 1503 (γ_2 is a hyperbolic
quadratic form in the 20 coefficients); attributed to the xorshift generator
of the reused file, not investigated, irrelevant to the two exact counts.

### For a later pass

Nothing specific for LB05 to LB07. Still unchecked by any auditor run: the
historical source of Theorem M, the graph-cubic sentence. Observation worth
a research look, not an audit item: in dim W=6, σ(zT) ≤ 1 held for every
sampled T with γ_2(T)=0.
