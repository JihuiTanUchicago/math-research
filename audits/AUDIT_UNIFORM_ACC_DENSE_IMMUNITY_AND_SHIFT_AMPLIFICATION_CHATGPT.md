# Audit of proofs/UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md

## Pass 1 (2026-12-15, run 245, second AI audit)

Audited file: blob 08bc35e6f0, repository HEAD 98eb4de (last commit of the file: 83115f9). Scope: the whole file
(100 lines, ChatGPT round 77), read line by line. Audited as proofs and rederived by hand: Section 2 (Lemma A
and the closure costs), Section 3 (Theorem B: density, representation, immunity; Corollary), Section 4 (Lemma C,
restriction, leakage), Section 5 (density amplification and its two extensions). NOT audited: Section 1
(literature), the sentence "quadratic trace-one extension tower gives polynomial time as in R74" (R74 not
opened), Sections 6, 7 (the author's computations were not rerun; independent tests were written). No cited
paper was opened: Beck-Li Theorem 5.2 is taken as quoted and was confirmed only on small cases (test T3).

Verdict: second AI audit: gap repaired, in the last sentence of Section 5 (a side remark that is not in the
status table). Everything else: second AI audit: no gap found, conditional on Beck-Li Theorem 5.2. One GAP
(repaired by a bracketed note and the Auditor revision), no ERROR, five MINOR.

Findings by section.

- Section 2, Lemma A: OK. At v = 0 all (3^t - 1)/2 directions are orthogonal, at v != 0 exactly
  (3^(t-1) - 1)/2; the two counts differ by 3^(t-1), odd, and the constant makes the second count even
  (test T1a, all v, t <= 6). Product of t indicators = [(Q_1, ..., Q_t) = 0], so at most (3^t - 1)/2 + 1
  indicators of F_3-combinations, same degree (test T1b with random quadratics). OR: 1 + prod (1 + F_i), each
  factor has S + 1 terms. MINOR 4: the stated bound 1 + (S+1)^t (3^t + 1) is correct, loose by a factor 2.
- Section 3, density: OK. a_m = (1/3) sum_j ((1 + omega^j)/2)^m and |(1 + omega)/2| = 1/2 (test T2, exact,
  m <= 60). MINOR 3: the bound holds for m = 2, 3 as well (105/128).
- Section 3, representation: OK. A = 1 + [u_1 = 0][u_2 = 0] is 4 affine tests plus a constant; B has degree 3
  over F_2 in the literals x_j = [x_j - 1 = 0 mod 3]; products of at most 4 affine tests are converted by
  Lemma A; O((m+1)^3) tests.
- Section 3, immunity: OK given Theorem 5.2. Product hitting: fix the other blocks to slice points, the
  restricted polynomial has degree <= d and vanishes on a slice, hence on the whole first cube; repeat. For
  p = 2 the U blocks (r = 3) are used, for odd p the V blocks (r = 2), so p is always coprime to r, also for
  p = 3. Tests T3 (80 cases, hitting and sharpness, including composite r = 4, 6), T4 (slice products), T4b
  (Theorem B directly at m = 4, n = 20, p = 2, 3, 5, 7).
- Corollary: OK (multilinear reduction does not raise the degree; a nonempty cylinder has a nonzero
  indicator). MINOR 5: for odd p the bound is ceil(m/2).
- Section 4, Lemma C: OK. P' = P prod z_j vanishes on the zero slice of u + k variables, is nonzero, and
  r(d + k) < u + k follows from u > r d + (r-1)^2 >= r d + (r-1) k. Test T5 (34 cases, every residue).
  Restriction statement: OK. MINOR 6: the product argument is applied with a different residue per block.
- Section 4, leakage: OK. u = 3d + 5 > 3d + 4 (and > 2d + 1 for r = 2); every fiber on which P is not
  identically zero contains a point with P != 0 and F = 0, and has at most 2^(2u) or 2^(3u) points. Test T6.
- Section 5, main reduction: OK. Bias of (Tr(a b^i))_i: the character sum is Tr(a q(b)) with q of degree
  <= n - 1, so the bias is at most (n-1)/2^h (test T7a, exact at h = 8, n = 10: equality). Parseval:
  E (p - delta')^2 = sum over nonzero characters of |hat 1_E|^2 |hat T|^2 <= eps^2 delta'(1 - delta').
  Chebyshev with threshold delta/2, then E[missing] <= 4 eps^2/delta^2 + (1 - delta/2)^t0 (test T7b, exact
  rationals, random, subcube and Hamming-ball sets). Transfer: Pr[A + T = y + t_i] >= Pr[A = y] Pr[T = t_i]
  >= n^k 2^(-2h) / 2^n with 2^(2h) = poly(n). MINOR 2: the informal hypothesis is read as "some accepted
  point has mass >= n^k / 2^n, for all large n and every family"; the family H is nonuniform (the tuple is
  existential), which the hypothesis ("every family") permits.
- Section 5, inverse-polylog extension: OK (t0 polylog, closure quasi-polynomial, eps <= n^-2 still enough,
  loss still polynomial).
- Section 5, last sentence (unrestricted ACC, inverse-polynomial density, "epsilon superpolynomially small
  (O(log^2 n) seed)"): GAP. The step does not follow: with a seed of Theta(log^2 n) bits each shift has
  probability 2^(-Theta(log^2 n)), so the point mass obtained is n^k 2^(-Theta(log^2 n)) / 2^n < 2^-n for
  every fixed k and large n (test T8); this is weaker than the uniform distribution and the loss is not a
  "fixed polynomial factor". Repair (complete): for density delta >= n^-c with c fixed, eps <= n^-c / 7
  gives 4 eps^2 / delta^2 <= 1/12; take 2^h >= 7 n^(c+1), seed 2h = O(c log n), t0 = ceil(2 ln(4) n^c)
  shifts (polynomially many, OR closure of unrestricted ACC is polynomial), loss 2^(-2h) = n^(-O(c)),
  compensated by a larger k. The sampler obtained depends on c, not on delta or the circuit. One sampler for
  all c needs a hypothesis with superpolynomial point mass. The sentence is labelled "only a conditional
  observation" by the author and no row of the status table depends on it.

Tests. `python3 audits/scripts/audit_dense_immunity_shift_amplification_pass1.py` (22 s), last line
`ALL TESTS PASSED`. Selected output:

    T1a Lemma A holds for every v in F_3^t, t = 1..6
    T3 80 cases (p,r) incl. composite r = 4, 6, n = 2..9: no nonzero polynomial of degree < ceil(n/r) vanishes on the zero slice, and one of degree ceil(n/r) does
    T4 p=2 r=3, 2 blocks of 7 bits: 106 monomials of degree <= 2 independent on the slice product
    T4 p=3 r=2, 3 blocks of 5 bits: 121 monomials of degree <= 2 independent on the slice product
    T4b m = 4, n = 20: density of F = 827904/2^20 = 0.7896; degree <= 1 polynomials over F_2, F_3, F_5, F_7 vanishing on F = 0 are zero (bound ceil(4/3) = 2)
    T5 Lemma C: 34 cases (p, r, d, a) at u = r d + (r-1)^2 + 1: full column rank on every residue slice
    T7a GF(2^8), n = 10: max character bias of (Tr(a b^i))_i = 9/256 <= (n-1)/2^h = 9/256
    T7b Parseval bound, Chebyshev bound and E[missing fraction] <= 4 eps^2/delta^2 + (1-delta/2)^t0: 9 sets, t0 in {1,2,5,10,20}, exact rationals
    T8 k = 50: with h = (log2 n)^2 the guaranteed point mass n^k 2^(-2h) / 2^n is below the uniform mass 2^-n for all n >= 2^26

Limits of the tests: T4b reaches only degree 1; T6 is a weak test (degree 1, two blocks); nothing asymptotic
is tested.

What a later pass should look at: Beck-Li Theorem 5.2 against the paper (a human with the PDF; note the
warning in Section 1 about Theorem 3.4); the field construction of R74; Theorem B at m = 7 (degree 2, p = 2)
through the product structure; whether rounds 75, 76 use the amplification with the parameters of the
repaired sentence.
