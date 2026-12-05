# Independent review of R226 (round 956): Q(T) <= nu(supp T) in characteristic 2

Reviewed: section "Round 956: C598 holds in characteristic 2 (R226)" of proofs/TERM_RANK_F2_CLAUDE.md.

## Verdict: CORRECT

The proof is complete and correct over every field of characteristic 2. Nothing in it needs F = F2. No required fixes.
Two places are worded loosely (listed under "Minor wording" below). There is also one extension that comes for free
(border subrank).

## Point-by-point check

Notation: P(S) = sum_{sigma,tau in S_q} prod_i S[i, sigma(i), tau(i)] for a q x q x q tensor S.

**(a) Involution for non-injective phi (first factor).** Fix phi: [q] -> [n1] with phi(i) = phi(i') for some i != i'.
Choose this pair canonically, e.g. the lexicographically smallest one, so it depends only on phi. Define
iota(sigma, tau) = (sigma o (i i'), tau o (i i')).
- *Product preserved:* the new product has factor X[phi(i), sigma(i'), tau(i')] at position i and factor
  X[phi(i'), sigma(i), tau(i)] at position i'. All other factors are unchanged. Since phi(i) = phi(i'), these are the
  same two factors with their positions swapped, so the product is unchanged (the field is commutative).
- *Involution:* (i i') is its own inverse, so iota o iota = id.
- *Fixed-point free:* sigma o (i i') sends i to sigma(i'), which differs from sigma(i) because sigma is injective.
- So the terms of N(phi) split into pairs of equal terms. Each pair contributes 2x = 0, hence N(phi) = 0 in
  characteristic 2. (In characteristic != 2 the pairs add, even with Cayley's signs, because sgn(sigma) sgn(tau) is
  unchanged. Remark (2) is correct.)

**(b) Reordering the first index.** Let phi be injective with image J = {j_1 < ... < j_q}, and write
phi(i) = j_{pi(i)}. Re-index k = pi(i):
prod_i X[j_{pi(i)}, sigma(i), tau(i)] = prod_k X[j_k, sigma pi^{-1}(k), tau pi^{-1}(k)].
The map (sigma, tau) -> (sigma pi^{-1}, tau pi^{-1}) is a bijection of S_q x S_q, so N(phi) = P(X[J,:,:]). This holds in
every characteristic. Summing prod_i A[i, phi(i)] over the q! bijections [q] -> J gives per A[:, J], which equals
det A[:, J] in characteristic 2. Correct.

**(c) Second and third factors.** Let Y[i,k,l] = sum_j B[k,j] X[i,j,l]. Then
P(Y) = sum_tau sum_{psi: [q] -> [n2]} (prod_i X[i, psi(i), tau(i)]) * (sum_sigma prod_i B[sigma(i), psi(i)]).
The inner sum is the permanent of the q x q matrix whose i-th column is B[:, psi(i)].
- *psi not injective (repeated columns):* a matrix with two equal columns has det = 0 in any characteristic. Since
  per = det in characteristic 2, the term vanishes. This is the right argument, and it does not need a separate
  involution.
- *psi injective with image J2:* det of a column permutation of B[:, J2] is +-det B[:, J2], which equals det B[:, J2]
  in characteristic 2. Factor it out and re-index as in (b): the remaining sum over (bijections psi, tau) is
  P(X[:, J2, :]).
- The third factor is the same after swapping the roles of sigma and tau (P is symmetric in factors 2 and 3).
Correct. (Minor wording: the text says "Cauchy-Binet for det gives the claim". What is actually used is just
"columns permuted means det changes by a sign, and signs are 1". The full Cauchy-Binet formula is not needed.)

**(d) Combining the three factors.** (A x B x C)T = (A x I x I) (I x B x I) (I x I x C) T.
1. Apply the first-factor lemma to X = (I x B x C)T, which has format n1 x q x q. Restriction to rows J1 commutes with
   acting on factors 2 and 3, so X[J1,:,:] = (I x B x C)(T[J1,:,:]).
2. Apply the second-factor lemma to (I x I x C) T[J1,:,:], which has format q x n2 x q.
3. Then apply the third-factor lemma.
Each lemma is stated for exactly the format that occurs at its step, so applying them in sequence is legitimate. If
some n_f < q, the sum is empty and equals 0. This is consistent: then <q> is not a restriction of T.

**(e) Deduction.** Suppose Q(T) >= q, i.e. (A x B x C)T = <q> for some q x n_f matrices. Then P(<q>) = 1, because only
sigma = tau = id survive. So some summand det A[:,J1] det B[:,J2] det C[:,J3] P(T[J1,J2,J3]) is nonzero, and hence
P(T[J1,J2,J3]) != 0. Then some single product prod_i T[j1_i, j2_{sigma(i)}, j3_{tau(i)}] is nonzero, so all q of its
factors are nonzero (a field has no zero divisors). The q cells (j1_i, j2_{sigma(i)}, j3_{tau(i)}) have distinct first
coordinates (J1 is a set), distinct second coordinates (sigma is a bijection) and distinct third coordinates (tau is a
bijection). So nu(supp T) >= q. Correct.

**(f) F2 versus characteristic 2.** The argument uses only: commutativity, 1 + 1 = 0, per = det, det(equal columns) = 0,
and the absence of zero divisors. All of these hold in every field of characteristic 2, finite or infinite. Nothing
needs F = F2. The theorem holds as stated.

**Remark (3)** (full case) also follows directly: P((A x B x C)<n>) = det A det B det C P(<n>).

## Free strengthenings (optional to record)

1. *Border subrank.* Suppose (A(e) x B(e) x C(e)) T = e^h <q> + e^{h+1} R(e) over F[e]. The identity holds over the
   characteristic-2 field F(e), and the left side has P = e^{hq} (1 + O(e)), which is nonzero. So some P(T[J]) != 0 as
   before. Hence border subrank <= nu(supp T) in characteristic 2.
2. *Sharper invariant.* The proof actually gives Q(T) <= pq(T) := max{q : P(T[J1,J2,J3]) != 0 for some q-subsets}
   <= nu(supp T). It also gives Q(T) <= min over (g1,g2,g3) in GL x GL x GL of nu(supp (g1 x g2 x g3)T), since Q is a
   GL-invariant. In the random samples below, pq = nu in every case, so this sharpening was not separated numerically.
3. *Scope of Remark (1).* "Contains R224" is accurate for R224(b) and its extension to characteristic 2. R224(a) is a
   statement over arbitrary fields, and R226 does not contain it.

## Independent computations (scratch files in /home/claude/scratch, each run under 9 minutes)

| Check | Script | Instances | Result |
|---|---|---|---|
| Cauchy-Binet identity P((AxBxC)T) = sum det det det P(T[J]), over F2 | rev226_cb.py (two seeds) | 899 per seed, formats (3,3,3;q=2) through (4,4,4;q=4) and (5,4,3;q=3); dense and sparse T; 30% of matrices with a forced repeated column | 0 mismatches |
| same identity over F4 (pairs a0 + a1 w, w^2 = w + 1) | rev226_cb.py | 899 per seed | 0 mismatches |
| control: same identity over F3 | rev226_cb.py | 899 per seed | about 50% mismatches (as expected: the identity is specific to characteristic 2) |
| SAT encoder sanity (F2, F4): Q(<3>) = 3; Q(even cube) = 1 | rev226_q_lib.py | - | passed |
| exact Q by SAT versus nu, random tensors (F2: (3,3,3),(3,3,4),(4,4,3),(4,4,4); F4: (3,3,3),(3,3,4)) | rev226_q.py (2 seeds) | 6 (slow: q up to 4) | Q <= pq <= nu in all; e.g. (nu, Q) = (3, 2) and (3, 3) occur |
| violation test "Q >= nu + 1" by SAT, sparse random tensors with nu in {1, 2}; F2 formats up to 5x5x5, F4 up to 4x4x4 | rev226_q2.py (seeds 31-33) | 281 tensors: 155 F2 (all decided), 126 F4 (93 decided, 33 timeouts at 25 s, all q = 3 over F4) | 0 violations; also 0 violations of Q <= pq |

The SAT encoding writes the field entries of A, B, C as bits (two bits per entry for F4) and encodes
(A x B x C)T = <q> as GF(2) polynomial equations. Monomials are Tseitin AND variables and parities are XOR chains;
the solvers are CaDiCaL and Glucose (pysat).

## Literature

- **Amanov-Yeliussizov, "Tensor slice rank and Cayley's first hyperdeterminant", arXiv:2107.08864**
  (https://arxiv.org/abs/2107.08864, full text read via https://ar5iv.labs.arxiv.org/html/2107.08864).
  - They define Det(T) = sum over sigma_2..sigma_d of sign * prod_i T[i, sigma_2(i), ..., sigma_d(i)] for every order d.
  - Prop. 3.6 (multiplicativity, "classical, due to Cayley") is stated only for even d, with square matrices.
  - Remark 3.4 says that for odd d the slice characterization holds with skew-symmetry replaced by symmetry in
    direction 1. This is exactly the defect that disappears in characteristic 2.
  - Sec. 3.5.2 reduces odd d to even d by a diagonal embedding. Sec. 3.3 has a minor summation formula for
    Det(X + Y) (even d).
  - Thm 1.1: oprank < n implies Det = 0 (any characteristic); for even d, srank < n implies Det = 0. Thm 1.2: in
    characteristic p, prank(T) < n/(p - 1) implies Det = 0. For p = 2 and d = 3 this says: P(T) != 0 implies slice
    rank sr(T) = n.
  - I found no mention of characteristic 2 specifically, the rectangular (Cauchy-Binet) version, subrank, matchings,
    term rank, or supports/transversals.
  - So the paper is closely related: its Thm 1.2 at p = 2 is a "P != 0 implies full rank" statement, a lower bound on
    slice rank. R226 instead runs Cauchy-Binet to get an upper bound on subrank by a support invariant. That
    direction and the rectangular char-2 identity do not appear in it.
- **Amanov, "Group and algebra hyperdeterminant", arXiv:2603.14378** (https://arxiv.org/abs/2603.14378). Says the odd-d
  sum "trivially vanishes" (their fully signed convention) and restricts to even d. No characteristic 2, no subrank.
- **Wikipedia, Hyperdeterminant** (https://en.wikipedia.org/wiki/Hyperdeterminant). Says the first hyperdeterminant is
  defined for even order only, with "variations" in odd dimensions. No characteristic-2 remark.
- **Searches for term-rank or matching bounds on subrank and slice rank.** Queries such as "subrank bounded by matching
  number of support characteristic 2" and "term rank tensor subrank slice rank support hypergraph matching" returned:
  - Christandl-Vrana-Zuiddam style support-functional papers, e.g. https://arxiv.org/abs/1905.03148 (asymptotic
    induced matching number).
  - https://arxiv.org/abs/2104.01130 (symmetric subrank).
  - https://arxiv.org/abs/2002.09472 (geometric rank).
  - https://arxiv.org/abs/2604.01386 (Alman-Li-Pratt, edge of the asymptotic spectrum, 2026).
  None states Q <= nu(supp) or a char-2 Cauchy-Binet identity for the odd-order hyperdeterminant. The known
  support-type upper bounds are via vertex covers (slice rank <= cover number tau >= nu) or via entropy/support
  functionals, both weaker than nu for one-shot subrank.
- **Conclusion on novelty.** Neither R226 nor the rectangular char-2 identity was found in the literature searched.
  - The ingredients are classical: per = det mod 2, Cayley's first hyperdeterminant, and its symmetric behaviour in
    direction 1 for odd order. The argument is a direct analogue of "rank <= term rank via det expansion".
  - The statement should be described as "not found in the literature checked", not as certainly new.
  - The closest published result is Amanov-Yeliussizov Thm 1.2 at p = 2, which should be cited.

## Minor wording (optional)

- Lemma proof, second factor: replace "Cauchy-Binet for det gives the claim" with "det of a column permutation of
  B[:, J2] equals det B[:, J2] in characteristic 2; re-indexing as in the first factor gives det B[:, J2] P(X[:, J2, :])".
- In the involution step, say that the transposed pair (i, i') is chosen canonically from phi (e.g. the smallest pair).
- Remark (4) can now be updated: the full text was checked (see Literature above).
