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
