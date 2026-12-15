# Audit of proofs/MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md

## Pass 1 (2026-12-15, run 243, second AI audit)

Audited file: blob 067822a646, repository HEAD fd8affc (last commit of the file: 3cc5632). Scope: the whole file
(123 lines, ChatGPT round 17), read line by line. Audited as proofs and rederived by hand: Section 2 (parameters,
hypotheses of the cited theorem, the size of the core), Section 3 (block-diagonal matrix, AND form of R258,
budget, choice of H, upper bounds), Section 4 (minimax pair, telescoping witness, correction, dualisation,
Lambda_s bound). Interfaces read: registry row R258 (row 26c-27 of the checklist), round 3
(proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md Sections 1, 2: definition of Lambda_s and its LP dual, row
26c-34g), round 18 (row 31ab), which leans on Section 4 of this note.
Cited and NOT read (no network; a fetch was refused in run 242): Cavalar, Fabris, Mukhopadhyay, Srinivasan,
Yehudayoff, arXiv 2512.19515: Theorem 4.3 with Definition 4.2 (used in the form L_mon(h_M) >=
(c d/(k sqrt(t0)))^(sqrt(t0)/(b log r)) for a full-row-rank k x r matrix with code distance > d > 2k and dual
distance > t0), Corollary 4.15 (explicit code), Lemma 4.1 (rank circuits). Section 5 (comparison with the
literature) not audited.

Verdict: second AI audit: no gap found (Sections 1 to 4), conditional on Theorem 4.3 of arXiv 2512.19515 in the
quoted form and on R258. No GAP, no ERROR, seven MINOR (remarks only; no statement changed). Consequence for row
31ab: the last paragraph of Section 4 of round 18 ("by the same minimax and telescoping argument as round 17")
now rests on an audited argument; see the note under Section 4 below.

Findings by section.

- Section 2: OK. With a = (L U H)^2, m = C (L U H)^3 ceil(log a), ell = ceil(log m): m <= 2^ell, so m distinct
  evaluation points exist; m > a; log a = 2(log L + log U + log H) = Theta(U) because H <= U = Theta(log L);
  ell = (3/2) log a + log ceil(log a) + O_C(1), so ell/log a -> 3/2; d/(k sqrt(t0)) =
  (m - a - 1)/(ell a sqrt(a - 1)) -> 2C/3; d > 2k because m/(ell a) = Theta(sqrt(a)); r = ell m =
  Theta(a^(3/2) (log a)^2) = Theta(L^3 U^5 H^3); log r = Theta(U); sqrt(a)/log r = L U H/Theta(U) = Theta(L H),
  which is omega(log n). Test S2 (C = 100).
  The code: the Reed-Solomon code of dimension a and length m over F_(2^ell) has distance m - a + 1; its binary
  expansion has dimension ell a, distance >= m - a + 1, and its dual is the expansion (in the trace-dual basis)
  of the dual Reed-Solomon-type code, distance >= a + 1. So "dist >= m - a, dual dist >= a" holds with one unit
  of slack on each side, and d = m - a - 1, t0 = a - 1 are strict lower bounds. Brute force on ten small cases
  (test S1).
  MINOR 1: Corollary 4.15 was not read; the two distances used are classical and were checked directly, so the
  note needs the citation only for the explicitness of the field arithmetic.
  MINOR 2: the convergence ell/log a -> 3/2 is slow (1.51 at L = 2^1000, 2.07 at L = 2^6); d/(k sqrt(t0))
  increases to 2C/3 from below (48.8 at L = 64 for C = 100). How large C must be is fixed by the unread constant
  c of the citation.
- Section 3: OK. Block-diagonal rank: the selected columns have rank Bk iff every block has rank k (test S3,
  with a loop column). M has rank k (generator matrix), so h_M(1) = 1, h_M(0) = 0 for k >= 1 and the bases have
  weight Bk. AND form of R258 by circuit duality: as in rows 31aa, 31ab (tested there). B = floor(n/r) >= n/(2r)
  once r <= n, so floor(log B) >= log n - log r - 2 and log r = 3 log L + 5 log U + 3 log H + O_C(1) with
  log L = log log n + o(1), log U = log log log n + o(1). H = max(1, 2^min(floor(d/6), floor(log U))): H <= U,
  3 log H <= d/2, H -> infinity when d does (test S2). Depth O(log^2 r + log B) = O(log n).
  MINOR 3: the registry row R258 has "- floor(log2 N)" where the note writes "- T"; immaterial (same remark as
  rows 31aa, 31ab).
  MINOR 4: for C = 100 the constant C_0 is about 14.3 (test S2), and r <= n already holds at L = 64; the theorem
  is asymptotic (it needs 3 log H + C_0 <= d(n), that is d(n) >= 2 C_0 with the stated choice of H).
- Section 4: OK. Minimax: the class M_s on r variables is finite and contains the constants; if no pair (P, N)
  has max_g (E_P g - E_N g) <= eta, von Neumann gives a mixture D of tests with E_D g(x) - E_D g(y) > eta for
  all positive x and negative y; with theta the midpoint between min over positives and max over negatives, a
  sample of O((r + 1)/eta^2) tests has empirical mean on the correct side of theta for all 2^r inputs (Hoeffding
  and a union bound); a monotone threshold of the sample is a monotone circuit of size O(r n^20) n^c plus a
  sorting network, polynomial in n, against L_mon(h_M^d) = L_mon(h_M) = n^omega(1). Telescoping: <P_i - N_i, g>
  is an average over the earlier blocks of E_P g' - E_N g' for a restriction g' of g (a monotone circuit of size
  <= s on r variables), so <nu0, g> <= B eta; N_i <= P_(i+1) coordinatewise under the obvious coupling, so
  <nu0, g> >= <P_1, g> - <N_B, g> >= -1; F^d = 1 on the support of every P_i and 0 on that of every N_i (later
  blocks are zero and h_M^d(0) = 0), so <nu0, F^d> = B. Correction: a nonconstant monotone g has
  g(1) - g(0) = 1, a constant g integrates the mass-zero nu0 to 0; hence <nu, g> in [-1, 0] and the objective is
  (B - B eta)/(1 + B eta). Dualisation: <mu, g> = -mass(nu) + <nu, g^d> = <nu, g^d>, and g^d has the same
  monotone size. The constraints -1 <= <mu, g> <= 0 for all g in M_s are exactly those of the LP dual of round 3
  (Section 2 there). Test S4 (exact rationals, 12 instances; eta there is the exact maximum over the test set and
  all its restrictions).
  MINOR 5: "s = n^c large enough for the LP basis" means s >= n (round 3, Section 1); the minimax margin is
  strictly larger than eta, which the sampling step uses with eta/2 on each side.
  MINOR 6: the padding bits are fixed to 0 in nu and hence to 1 in mu; F_n ignores them, so nothing changes.
  Note for row 31ab: the argument of this section uses of the inner function only (a) a monotone lower bound
  n^omega(1) for every restriction g' that the telescoping meets and (b) the product structure of the inputs on
  which nu0 lives. Round 18 transports the witness by its two reduction sentences (checked in run 242), so its
  paragraph holds under the same conditions as this section.
- Section 5 (not audited as mathematics). MINOR 7: the arXiv identifiers of Kardes and Andrades are given here
  as 2612.00464 and 2611.41792; LITERATURE.md line 472 and the registry note of round 1139 give 2612.00464 to
  Andrades. Known inconsistency (audits/AUDIT_CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md), not resolved: no
  network. It does not touch Sections 1 to 4.

Tests run.

Command: python3 audits/scripts/audit_matroid_negation_tradeoff_pass1.py (1 s, standard library). Output:

```
S1 ell = 2, m = 3, a = 1: [r, k] = [6, 2], dist = 3 (note uses >= m - a = 2), dual dist 2 (note uses >= a = 1)
S1 ell = 2, m = 4, a = 2: [r, k] = [8, 4], dist = 4 (note uses >= m - a = 2), dual dist 4 (note uses >= a = 2)
S1 ell = 3, m = 5, a = 2: [r, k] = [15, 6], dist = 5 (note uses >= m - a = 3), dual dist 4 (note uses >= a = 2)
S1 ell = 3, m = 7, a = 3: [r, k] = [21, 9], dist = 6 (note uses >= m - a = 4), dual dist 4 (note uses >= a = 3)
S1 ell = 3, m = 8, a = 2: [r, k] = [24, 6], dist = 8 (note uses >= m - a = 6), dual dist 4 (note uses >= a = 2)
S1 ell = 3, m = 8, a = 3: [r, k] = [24, 9], dist = 8 (note uses >= m - a = 5), dual dist 4 (note uses >= a = 3)
S1 ell = 4, m = 9, a = 2: [r, k] = [36, 8], dist = 9 (note uses >= m - a = 7), dual dist 4 (note uses >= a = 2)
S1 ell = 4, m = 11, a = 3: [r, k] = [44, 12], dist = 11 (note uses >= m - a = 8), dual dist 4 (note uses >= a = 3)
S1 ell = 4, m = 16, a = 2: [r, k] = [64, 8], dist = 16 (note uses >= m - a = 14), dual dist 4 (note uses >= a = 2)
S1 ell = 4, m = 12, a = 4: [r, k] = [48, 16], dist = 12 (note uses >= m - a = 8), dual dist 6 (note uses >= a = 4)
S2 C = 100, H = ceil(log2(U + 1)), n = 2^L - 1
   L = 2^6: U = 7, H = 3, ell/log2 a = 2.069, d/(k sqrt t0) = 48.84 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1843, sqrt(a)/(log2 r)/(L H) = 0.147, r <= n: True, C_0 needed <= 14.33
   L = 2^8: U = 9, H = 4, ell/log2 a = 1.936, d/(k sqrt t0) = 52.94 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1700, sqrt(a)/(log2 r)/(L H) = 0.159, r <= n: True, C_0 needed <= 14.01
   L = 2^10: U = 11, H = 4, ell/log2 a = 1.876, d/(k sqrt t0) = 53.45 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1486, sqrt(a)/(log2 r)/(L H) = 0.172, r <= n: True, C_0 needed <= 13.40
   L = 2^12: U = 13, H = 4, ell/log2 a = 1.836, d/(k sqrt t0) = 55.38 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1385, sqrt(a)/(log2 r)/(L H) = 0.183, r <= n: True, C_0 needed <= 13.09
   L = 2^16: U = 17, H = 5, ell/log2 a = 1.785, d/(k sqrt t0) = 56.25 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1246, sqrt(a)/(log2 r)/(L H) = 0.198, r <= n: True, C_0 needed <= 13.04
   L = 2^20: U = 21, H = 5, ell/log2 a = 1.741, d/(k sqrt t0) = 58.06 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 1139, sqrt(a)/(log2 r)/(L H) = 0.212, r <= n: True, C_0 needed <= 13.43
   L = 2^30: U = 31, H = 5, ell/log2 a = 1.677, d/(k sqrt t0) = 60.00 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 976, sqrt(a)/(log2 r)/(L H) = 0.235, r <= n: True, C_0 needed <= 12.51
   L = 2^40: U = 41, H = 6, ell/log2 a = 1.648, d/(k sqrt t0) = 60.76 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 902, sqrt(a)/(log2 r)/(L H) = 0.249, r <= n: True, C_0 needed <= 12.65
   L = 2^60: U = 61, H = 6, ell/log2 a = 1.605, d/(k sqrt t0) = 62.73 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 816, sqrt(a)/(log2 r)/(L H) = 0.269, r <= n: True, C_0 needed <= 12.72
   L = 2^100: U = 101, H = 7, ell/log2 a = 1.567, d/(k sqrt t0) = 63.85 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 736, sqrt(a)/(log2 r)/(L H) = 0.288, r <= n: True, C_0 needed <= 12.37
   L = 2^200: U = 201, H = 8, ell/log2 a = 1.538, d/(k sqrt t0) = 65.12 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 677, sqrt(a)/(log2 r)/(L H) = 0.306, r <= n: True, C_0 needed <= 11.79
   L = 2^400: U = 401, H = 9, ell/log2 a = 1.520, d/(k sqrt t0) = 65.81 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 642, sqrt(a)/(log2 r)/(L H) = 0.318, r <= n: True, C_0 needed <= 12.28
   L = 2^1000: U = 1001, H = 10, ell/log2 a = 1.509, d/(k sqrt t0) = 66.29 (2C/3 = 66.67), r/(L^3 U^5 H^3) = 619, sqrt(a)/(log2 r)/(L H) = 0.326, r <= n: True, C_0 needed <= 12.22
   largest constant C_0 needed on this grid: 14.33
   H = max(1, 2^min(floor(d/6), floor(log2 U))): H <= U and 3 log2 H <= d/2 for d < 200, U < 70
S3 block-diagonal matrix with a loop: full row rank iff every block spans, 8768 inputs of 40 random matrices
S4 telescoping witness: mass 0, <nu0, OR f> = B, -1 <= <nu0, g> <= B eta, corrected nu and mu = -C_* nu in [-1, 0], objective (B - B eta)/(1 + B eta): 12 instances, 756 tests, exact
ALL PASSED
```

What a later pass should look at: Theorem 4.3 and Definition 4.2 of arXiv 2512.19515 against the form quoted
above (in particular whether the theorem has further side conditions on t0, d, k besides d > 2k); a human
reader with access to the source is needed for that.
