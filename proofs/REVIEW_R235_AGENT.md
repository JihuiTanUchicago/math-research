# Independent review of R235 (FPT of Q(T) >= k over R and C)

Source: proofs/FPT_INFINITE_FIELDS_CLAUDE.md, Round 987; THEOREM_REGISTRY.md row R235.
Script: experiments/s26/review_r235/proj_test.py.

**Verdict: correct, with minor corrections (none affects the theorem).** The one real imprecision is that the
lemma says "generic (outside one proper Zariski-closed set)", but the proof only shows sequential genericity.
The algorithm only needs the sequential form. The deterministic family is not spelled out in the file, so a
self-contained construction and proof is given below (section (c)).

## (a) Projection lemma

Witness form (order 3): Q(T) >= k iff there are A (k x n1), B (k x n2), C (k x n3) with (A,B,C).T = <k>.
With A, B fixed, put v_ij = T(a_i, b_j, .). A matching C exists iff, for each l, v_ll is not in the span of
{v_ij : (i,j) != (l,l)}. This condition depends only on the linear relations among the v_ij, so a map that is
injective on U = span{v_ij} (dim r <= k^2) preserves it. To build C' on pi_3(U), take functionals that agree
with C on U and extend them arbitrarily.

Order of quantifiers: checked, and correct as written. pi_3 must avoid a set that depends on (T, A, B). C' then
depends on pi_3. In factor 1 the vectors are w_jl = T(., b_j, pi_3^T c'_l), and these depend on pi_3, so the
good set for pi_1 depends on pi_3. pi_1 is drawn independently of pi_3, so conditional Schwartz-Zippel applies.
Factor 2 works the same way given (pi_3, pi_1).

Count per factor: for factor f the vectors are T(a^(1)_{i_1}, ..., ., ..., a^(d)_{i_d}), with one index for
each of the other d-1 factors. That is k^{d-1} vectors, so dim <= k^{d-1} = m. Correct. If n_f <= m, use the
identity.

**Correction 1 (wording).** "Generic, outside one proper Zariski-closed set" for the d-tuple is not what the
proof shows. Either state the lemma sequentially, or add a joint argument like this one:
- Choose an r-row set I with M = pi_3[I,:] U_basis invertible.
- Set c'_l = (c_l U_basis) M^{-1} on the rows in I and 0 on the other rows. Then pi_3^T c'_l is rational in
  pi_3 with denominator det M.
- So det(M)^r times the factor-1 injectivity minor is a polynomial in (pi_1, pi_3), and it is nonzero.
- Iterate over the remaining factors. The product of these polynomials is a nonzero polynomial in all the
  entries.

Over R the event "Q_R >= k" is semialgebraic, not Zariski-open. The polynomial argument is what gives genericity.

## (b) Schwartz-Zippel

Injectivity of pi_f on U (dim r <= m) is implied by the nonvanishing of one fixed r x r minor of pi_f U_basis.
Pick a minor that is not identically zero; one exists because some pi maps U_basis onto e_1..e_r. That minor is
a polynomial of degree r <= m in the entries of pi_f.

Each step fails with probability <= m/N given the earlier steps, so all d steps fail with probability <= dm/N.
The stated N = 2 d k^{d-1} m = 2 d m^2 gives failure <= 1/(2m) <= 1/2. That is valid but more than needed:
**N = 2dm already suffices** (correction 2, cosmetic). The error is one-sided because restriction never
increases Q.

## (c) Deterministic family: self-contained construction

**Claim.** Let F be any field and 1 <= r <= m <= n. Define V_t in F^{m x n} by V_t[i,j] = t^{i(j-1)}
(i = 1..m, j = 1..n). For every r-dimensional subspace U of F^n, all but at most D = (n-1)m(m+1)/2 values of
t in F make V_t injective on U. So any D+1 distinct field elements (for example t = 0, 1, ..., D) contain a
good t.

**Proof.**
1. It suffices to show that the first r rows V' of V_t are injective on U. Let B (n x r) be a basis of U and
   p(t) = det(V' B).
2. Cauchy-Binet: p(t) = sum over r-sets S of det V'[:,S] * det B[S,:].
3. For S = {s_1 < ... < s_r}, V'[:,S] has entries x_j^i with x_j = t^{s_j - 1}. So its determinant is
   prod_j x_j * prod_{a<b}(x_b - x_a). Each factor x_b - x_a equals t^{s_a - 1}(t^{s_b - s_a} - 1).
   Hence the lowest-degree monomial of det V'[:,S] is +-t^{L(S)}, with
   L(S) = sum_i (r - i + 1)(s_i - 1). Every coefficient r - i + 1 is >= 1.
4. Let S* be the greedy (lexicographically first) basis among the rows of B. Matroid Gale-optimality gives
   s*_i <= s_i for all i, for every S with det B[S,:] != 0.
5. Because all coefficients are positive, L(S) > L(S*) for every such S != S*. So the coefficient of
   t^{L(S*)} in p is +-det B[S*,:] != 0, and p is a nonzero polynomial.
6. deg p <= max_S sum_i i (s_i - 1) <= (n-1) r(r+1)/2 <= D.

**Using exponent i-1 instead of i is a trap.** With exponents i-1 the weight of the last index is 0, and ties
can occur.

**Algorithm.** Enumerate all (D+1)^d tuples. By the sequential argument some tuple works. Cost:
(n m^2)^{O(d)} * f(k,d) * poly(bit size). That is FPT at fixed d, as claimed.

**Bit size of V_t entries.** At most m(n-1) log2(D+1) bits each, which is polynomial.

**Citation.** A. Gabizon, R. Raz, "Deterministic extractors for affine sources over large fields", FOCS 2005;
Combinatorica 28(4) (2008) 415-440. Their paper uses matrices with entries alpha^{ij} for this
rank-preserving property. I did not verify their exact lemma number or constant, so cite them as "cf." and
include the proof above. The same idea appears as "rank condensers" (Forbes-Shpilka 2012).

**Exact test.** For m <= 4 and n <= 9, random and sparse subspaces: at most 2 bad t among 0..D.

## (d) Bounded sentence

Renegar, "On the computational complexity and geometry of the first-order theory of the reals, Part I",
J. Symbolic Comput. 13(3) (1992) 255-299, Thm 1.1. For an existential sentence with n_v variables, s
polynomials of degree <= D and integer coefficients of bit length L, the cost is:
- (sD)^{O(n_v)} arithmetic operations;
- L (log L)(log log L)(sD)^{O(n_v)} bit operations.

Here, over R: n_v = d k m = d k^d, s = k^d equations, D = d. So the cost is
L' polylog(L') * 2^{O(d k^d log(dk))}.

Over C: split into real and imaginary parts, giving 2 d k^d real variables and 2 k^d equations, then apply
Renegar. Alternatively, it is a Nullstellensatz feasibility question for an equations-only system.

Clear denominators first; this does not change Q. The claim is correct.

## (e) Bit sizes

Clear denominators of T first by multiplying by the lcm, which has at most L bits. Each projected entry is a
sum of at most prod n_f terms, each a T entry times d entries of the pi_f. So:
- randomised: bits <= L + d log2 N + sum_f log2 n_f;
- deterministic: bits <= L + d m(n-1) log2(D+1) + d log2 n.

There are m^d entries. Matches the claim up to wording: "input bit size" must mean total size, because of the
lcm.

## (f) Literature (short search)

No FPT result for subrank over R or C was found. Nearby work:
- tensor rank / CP decomposition FPT: Yang, arXiv:2405.11699 (finite fields);
- Bhargava-Shringi, ICALP 2025 (deterministic FPT tensor decomposition).

The projection/kernel idea is standard in the rank setting. R235 looks new for subrank, which is consistent
with R234's review.

## (g) Numeric sanity checks (proj_test.py)

1. **Exact integer tests on rank-k tensors.** T = sum_i a_i (x) ... with independent sparse integer factors,
   embedded in n^d. Projected with integer pi in {1..N} to m = k^{d-1}, Q(T') >= k iff every factor stays
   independent. Results for (k,d,n) = (2,3,7), (3,3,12), (2,4,10), (3,3,9): 0/40 failures each.
2. **Vandermonde family:** see (c).
3. **Real, Levenberg-Marquardt-type search (trf).** T = G.(<2> (+) random 5x5x5 block), n = 7, projected to
   4x4x4: a witness was found in 4/4 cases (residual ~1e-15). This is not discriminating, because generic real
   4x4x4 tensors probably already have Q >= 2. Negative control: the real 2x2x2 complex-multiplication tensor
   (Q_R = 1), embedded and projected the same way, gave best residual 0.707 (no witness), as expected.

## Corrections to apply

1. State the lemma sequentially, or add the Cramer joint-genericity argument from (a).
2. N = 2dm is enough. The stated N is valid but loose.
3. Replace the vague "Gabizon-Raz / Vandermonde-type families" with the explicit V_t[i,j] = t^{i(j-1)}, its
   bound D = (n-1)m(m+1)/2, and the proof above. Cite G-R as "cf.".
4. "Input bit size" should mean total size, after clearing a common denominator.
