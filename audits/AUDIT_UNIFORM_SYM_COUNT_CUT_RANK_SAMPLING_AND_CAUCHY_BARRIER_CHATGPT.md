# Audit of proofs/UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md (ChatGPT round 74)

## Pass 1 (2026-12-15, run 258, checklist row 31bg)

Audited blob: 06e620c8e3 (before the auditor revision), HEAD 345c92e. Last commit of the file: 838b8ca.
Scope: whole file (140 lines) read line by line. Audited step by step: Sections 2, 3, 4, 5. Not audited:
Section 1 (literature; no paper opened: the fetch of arXiv:1306.3004 was refused, PROVENANCE_REQUIRED), the
JavaScript tests of Section 6 (not in the repository; replaced by an independent Python script), the Decision.
Round 73 was not reread (only its definition line for "live incidence" located, not checked).

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. Lemma B (and with it the samplers of
Section 3 and Theorem C) is conditional on Reingold, Steinke, Vadhan, Theorem 7.1, as quoted.

Findings by statement.

- Section 2, coefficient flattening: K = Z_A Coef Z_B^T with invertible zeta matrices. OK (tested, T1).
- Lemma A: every column is a rational combination of r independent columns, so a row is determined by its r
  entries there; at most (M+1)^r rows. The states "distinct residual functions" give a well-defined layered
  read-once program in the order pi, width = max over the prefix cuts. OK (T1: number of distinct rows =
  number of distinct projections on r independent columns, 200 cuts).
- Converse for width, affine rank <= 2, restriction = submatrix, subadditivity: OK.
- Residue version: rows mod p_j take at most p_j^(r_j) values, CRT on [0, M] needs product > M. OK
  (reasoning only).
- Lemma B: arithmetic of the seed bound with w = 2^floor(u^(1/4)), epsilon = 1/(6w): sqrt(u) log^3(u)
  O(u^(1/4)) = O(u^(3/4) log^3 u). OK given the quoted theorem. Scalar error <= sqrt(w) epsilon. OK.
  Primitives: powering small-bias bits Tr(a b^i) with bias <= (u-1)/2^m (T5b, bound attained), tower
  X^2 + X + c irreducible iff Tr(c) = 1 (T5c). The theorem itself and its running time: NOT checked.
  MINOR 1 (status wording), MINOR 2 (size of "eventually", T6).
- Section 3 examples (block sums, products of r0 affine sums: 2^r0 rank-one terms): OK.
- Theorem C. Mask: a l + b over a binary field with threshold rho q is exactly pairwise independent with
  marginal rho (T5a, exhaustive over GF(16)); E|J| = n rho; E[edges inside J] <= n^(2-delta) rho^2 <=
  n^(-delta0/3) for rho = Theta(n^(-1+delta0/3)); Chebyshev for |J|. On an independent J the restriction of
  R is affine in the free variables (no monomial has two free variables), rank(C|b) <= rank(P|b) + 2, the
  entries of C|b are integers in [0, 2^L], Lemma A applies to C|b (integer matrix: real rank = rational
  rank). Point mass 2^(-O(log n)) 2^(-(n-u)) 2^(-s(u)). OK (T4; control with edges inside J). MINOR 3.
- Theorem D (i): 1/(i+j) mod p with p > 2n is a Cauchy matrix with distinct nodes; the partial-fraction
  argument is complete; integer determinant nonzero since it is nonzero mod p; fixing coordinates leaves
  the free cross coefficients unchanged. OK (T2, over Q).
- Theorem D (ii): the difference of two residuals has suffix-linear part K (a - a')^T M with M of full row
  rank, nonzero. OK (T2: exactly 2^floor(u/2) distinct residuals, brute force with random fixed bits).
- Theorem D (iii): random q x q subrectangle of the balanced cut, expectation (4+o(1)) n^(-delta0/3) < 1;
  the mixed second difference at 0 is the coefficient of x_i x_j; second differences are row and column
  operations on a submatrix of the evaluation matrix of P. OK (T3; control: with all cross terms in R the
  cut rank of P is 2). MINOR 4.
- Negative control: all coefficients positive, so C(x) < C(1^n) for x != 1^n. OK (T2).
- MINOR 5: the live-incidence comparison rests on a round-73 definition not checked here.

A later pass should look at: Reingold, Steinke, Vadhan Theorem 7.1 and Appendix C with web access (exact
seed, error notion, time); the round-73 transfer in which this sampler would be used.

Tests. Command: python3 audits/scripts/audit_uniform_sym_count_cut_rank_cauchy_pass1.py (about 1.5 s). Output:

```
T1 Lemma A: 200 cuts: distinct rows = distinct projections on r independent columns; coefficient flattening rank = evaluation rank; rank <= 6
T2 Theorem D: 72 cross matrices of full rank floor(u/2) over Q; 43 restricted counts with exactly 2^floor(u/2) distinct residuals at the balanced cut; all-ones is the unique maximum (n <= 12)
T3 Theorem D (iii): 30 random residuals avoiding a q x q rectangle: mixed second differences of P equal K a_ij and rank K(P) >= q; control (R = all 16 cross terms): rank K(P) = 2
T4 Theorem C: 180 cuts with rank(C|b) <= rank(P|b) + 2 and rank(R|b) <= 2 on an independent J; control with edges inside J: rank(R|b) > 2 in 53 of 60
T5a mask: affine a*l+b over GF(16), threshold T in {1,2,4,8,16}: marginals T/16 and pair probabilities (T/16)^2 exactly, all 120 label pairs
T5b small bias: bits Tr(a b^i), i < 6, over GF(64): largest bias over the 63 nonempty characters = 0.0781 <= (u-1)/2^m = 0.0781
T5c tower: over GF(16), X^2+X+c has no root iff Tr(c) = 1 (all 16 c); a basis element of trace one exists
T6 with all constants 1 the quoted seed bound drops below u only for u >= 2^80 (ratio at 2^40: 127.6, at 2^100: 0.060); with u = n^(1/3) this is n >= 2^240
all assertions passed, 1.3 s
```
