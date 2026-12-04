# Referee report: Theorem `thm:mmn` (papers/subrank_complexity.tex, Section 4)

Claims under review:
- **R211**: Q(<n,n,n>) <= n^2 - n for n >= 3 over every field.
- **R212**: Q(<3,3,3>) = 6 over every field. The lower bound comes from an induced matching of size 6.

Scripts are in `/tmp/revmmn/` (`matching.py`, `dieud.c`, `search7.c`, `steps.py`, `steps2.py`, `step4.py`). Every number below is copied from the program output.

## Overall verdict

The upper-bound proof (Steps 1-4) is correct over every field. The lower bound is correct. **No false step was found.** The report raises two minor issues, both about citations or presentation:

1. The Dieudonné citation for the equality case should be made precise (see Step 3).
2. The appeal to Dieudonné in Step 2 is not needed (see Step 2).

There is one out-of-scope note. The theorem statement also says that the border subrank of <3,3,3> is ceil(27/4) = 7. The proof does not address this. It needs an explicit citation: Strassen for the lower bound and Kopparty-Moshkovitz-Zuiddam for the upper bound, with the field hypotheses checked.

## Set-up (the x_i, z_j, beta reformulation)

**Verdict: checked, no issue.** A restriction (A⊗B⊗C)T = <r> is the same as having rows x_i of A, rows z_j of B, and beta = C with beta(T(x_i,z_j)) = delta_ij e_i. Writing M(x,y) = sum_G x_G y_G^T = X Y^T gives <n,n,n> up to a transposition on factors, and subrank does not change under that.

- R(Phi)_{ij} = sum_G x_{i,G}^T Phi z_{j,G} = x_i^T diag(Phi,...,Phi) z_j.
- On V, the row space of beta, write Phi = sum_k c_k beta_k. Then R(Phi) = diag(c_1,...,c_r). So t_i = c_i, and these are linearly independent.
- beta is onto, so dim V = r.

## Step 1: det Phi divides t_1...t_r on V

**Verdict: checked, no issue.**

- **Block minors.** Take an r×r minor of the block-diagonal matrix. If some block has more chosen rows than chosen columns, those rows are supported on too few columns, so the minor is 0. Otherwise the minor is ± the product of the s_G×s_G minors of Phi.
- **Some block is full.** We have sum s_G = r = n^2-n+1 > n(n-1) and s_G <= n, so some s_G = n.
- **Conclusion.** Cauchy-Binet holds as an identity of polynomials, so det R(Phi) = det(Phi)·P(Phi) in F[Phi_rs]. Composing with the linear parametrisation of V keeps the identity. This is a statement about formal polynomials, so it is valid over finite fields too.

Random tests (polynomial divisibility along random lines Phi0 + t·Phi1):

| case | non-divisible / trials |
|---|---|
| n=3, r=7, F_5 (sympy) | 0 / 30 |
| n=3, r=7, F_2 (sympy) | 0 / 30 |
| control n=3, r=6, F_7 | 30 / 30 (divisibility fails, as expected below the threshold) |
| n=4, r=13, F_10007 (interpolation) | 0 / 5 |
| control n=4, r=12, F_10007 | 3 / 3 |

## Step 2: det|_V is a nonzero product of n linear forms

**Verdict: checked, no issue. Presentation could be improved.**

Dieudonné's bound gives an invertible matrix in V (dim V = n^2-n+1 > n^2-n). So det|_V is nonzero as a function, hence also as a polynomial.

This appeal to Dieudonné is not needed. Step 1 already gives t_1...t_r = det|_V · P|_V. The t_i are independent linear forms, so their product is a nonzero polynomial, and therefore det|_V ≠ 0 as a polynomial.

The factorisation follows from unique factorisation: a homogeneous degree-n divisor of a product of linear forms is c·ℓ_1...ℓ_n. Each ℓ_k is in fact proportional to some t_i.

## Step 3: all ℓ_k are proportional (equality case of Dieudonné)

**Verdict: mathematically correct over every field. Citation gap, fixable.**

**Each W_k is singular of dimension n^2-n.** det|_V = c ∏ℓ vanishes pointwise on W_k = V ∩ {ℓ_k = 0}, so every matrix in W_k is singular. Its dimension is r-1 = n^2-n.

**Literature on the equality case (linear subspaces of M_n(F), F arbitrary):**
- arXiv:2409.19631 (de Seguins Pazzis) quotes Dieudonné's Théorème 1 as follows. If an *affine* subspace of M_n(F) contains no invertible matrix, then its dimension is at most n^2-n. If equality holds, then either the nullspaces have a common nonzero vector, or the same is true of the transposes, or n = |F| = 2 and the space is equivalent to the upper-triangular matrices of trace 1.
- The exception is affine, not linear, and occurs only for n = 2. So for linear subspaces with n >= 3 the equality case holds over every field, including F_2.
- The paper cites arXiv:1004.0298 for "the statement over arbitrary fields". According to its abstract and statements, that paper covers the Flanders/Atkinson-Lloyd range over all fields. It covers the n(n-1) equality case only indirectly, through its Theorem 4(a). Its one F_2 exception, (n,r,#K) = (3,2,2), is at dimension nr-r+1 = 5, not 6, so it does not affect the argument.
- **Recommendation:** cite Dieudonné's Théorème 1 directly, or Theorem 1.1 of arXiv:2409.19631, which states it with the exact field hypothesis.

**Exhaustive check over F_2, n=3 (`dieud.c`):**
- It enumerated 788035 six-dimensional subspaces of M_3(F_2) (= [9,3]_2) and 43435 seven-dimensional ones.
- Singular 7-dimensional subspaces: 0.
- Singular 6-dimensional subspaces: 14. Of these, 7 have a common kernel vector, 7 have a common left-kernel vector, and 0 have neither. This confirms both the bound and the equality case in the smallest-field case.

**Intersection dimensions:**
- {Phi u = 0} ∩ {Phi u' = 0} with u, u' independent: n(n-2).
- {Phi u = 0} ∩ {w^T Phi = 0}: (n-1)^2 = n^2-2n+1.
- Two distinct hyperplanes of V meet in dimension n^2-n-1, which is greater than n^2-2n+1 exactly when n > 2.

Correct. Since W has dimension n^2-n and is contained in {Phi : Phi u = 0}, the two are equal. In particular {Phi : Phi u = 0} ⊆ V.

## Step 4: adjugate contradiction

**Verdict: checked, no issue.**

**The coefficient of t vanishes.** det(Phi0 + tA) = c·ℓ(A)^n t^n is an identity of polynomials in t, and n >= 2. So the coefficient of t is 0. That coefficient equals tr(adj(Phi0) A), which is a polynomial identity valid over any commutative ring.

**Form of the adjugate.** Suppose rank Phi0 = n-1, ker = <u> and image = v^perp. Then Phi0·adj = 0 and adj·Phi0 = 0, and adj ≠ 0, so adj = λ u v^T. Such a Phi0 exists and lies in W.

**Conclusion.** v^T A u = 0 for all v, so Au = 0. Then A ∈ {Phi : Phi u = 0} = W, a contradiction. The transpose case is symmetric.

**Random tests (`step4.py`).** Three things were checked: the identity coeff_t = tr(adj(Phi0) A), the proportionality adj ∝ u v^T, and the kernel/image conditions. They held in 15/15 trials for each of (n,p) = (3,2), (3,3), (3,5), (4,2), (4,3).

## Lower bound: induced matching of size 6 for <3,3,3>

**Verdict: checked, no issue.** Output of `matching.py`:

- The cells generated from the listed (i,j,k) triples are exactly 00,00,00 / 01,11,10 / 10,02,21 / 12,21,11 / 21,12,22 / 22,20,02, matching the paper.
- All 6 are support cells (ij, jk, ki).
- Each coordinate takes 6 distinct values.
- Among the 27 support cells, those with all three coordinates in the used sets are exactly the 6 matching cells. 21 other cells were checked.
- The 9×9×9 tensor restricted to the used coordinates, ordered by the matching, equals the unit tensor <6>. The entries are integers 0/1, so this holds over every field.

So Q(<3,3,3>) >= 6 over every field.

## Independent computational test of the upper bound (n=3, F_2)

**Verdict: consistent with R212 over F_2.**

`search7.c` runs an exhaustive search for a restriction <3,3,3> -> <7> over F_2, in the formulation K = V^perp. This K is a 2-dimensional subspace of M_3(F_2). The search looks for 7 pairs (X_i, Z_i) such that:
- X_i Z_j^T ∈ K for i ≠ j, and
- the products X_i Z_i^T are independent modulo K.

How the search is reduced:
- It uses the 17 orbits of K under (g,h): K ↦ gKh^T. The orbit sizes sum to 43435.
- It enumerates cliques in increasing order of pair index.
- It prunes with a rank test.

Sanity check: with target 6 and K equal to the three unused output coordinates (E_01, E_10, E_21 in the X Z^T convention), the search finds a solution after 7 nodes.

Full run for target 7: **0 solutions in all 17 K-orbits.** Between 13.6M and 47.1M nodes were explored per orbit, in 3m19s total. So Q(<3,3,3>) <= 6 over F_2, which agrees with the theorem and is independent of the proof.

## Summary table

| Step | Verdict |
|---|---|
| Reformulation / pencil R(Phi) | checked, no issue |
| Step 1 (Cauchy-Binet divisibility) | checked, no issue (plus random tests) |
| Step 2 (det|_V ≠ 0, factorisation) | checked; the Dieudonné appeal is redundant |
| Step 3 (Dieudonné equality case) | correct over all fields; fixable citation gap (cite Dieudonné Thm 1 / arXiv:2409.19631 Thm 1.1); F_2, n=3 verified exhaustively |
| Step 4 (adjugate) | checked, no issue |
| Lower bound (induced matching, 6) | checked, no issue |
| Q(<3,3,3>) <= 6 over F_2 by brute force | confirmed (no <7>) |
| "border subrank = 7" in the statement | not proved in the proof; needs explicit citations (out of scope of this review) |
