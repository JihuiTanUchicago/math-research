# Independent review of R229 (characteristic-p term-rank bound)

Reviewed: `proofs/CHARP_TERM_RANK_CLAUDE.md` (round 970), registry row R229, `experiments/s25/r970_charp.py`,
Lemma 2.1 of `papers/term_rank_char2.tex`. Date: 2026-12-05.

## Verdict

**Correct.** The theorem and its proof are valid as stated: for odd d >= 3 and char F = p > 0,
Q(T) <= BQ(T) <= min_f nu^{(p)}_f(supp T). I found no mathematical gap. The required fixes below are about
presentation, and one check description is misleading. None of them affects validity.

## Detailed check

### (a) Free action and invariance of the product
Take phi: [q] -> [n] with fibres F_1, ..., F_r of sizes m_1, ..., m_r, and G_phi = prod_j Sym(F_j), so that
phi o g = phi for g in G_phi. Let g act by (sigma_2, ..., sigma_d) -> (sigma_2 o g, ..., sigma_d o g).
- Product: prod_i X[phi(i), sigma_2(g(i)), ..., sigma_d(g(i))]. Substitute i = g^{-1}(j) and use phi(g^{-1}(j)) = phi(j).
  The result is prod_j X[phi(j), sigma_2(j), ..., sigma_d(j)], so **every element of an orbit has the same product**
  (not just the same multiset of factors). Correct.
- Sign: prod_{k=2..d} sgn(sigma_k o g) = sgn(g)^{d-1} prod sgn(sigma_k), and sgn(g)^{d-1} = 1 because d-1 is even. Correct.
- Freeness: sigma_2 o g = sigma_2 forces g = id, because sigma_2 is a bijection. Correct.
So every orbit has |G_phi| = prod m_j! elements with equal signed products, and N(phi) = (prod m_j!) * R(phi), where R(phi)
is the sum over orbit representatives. This is an identity of integer polynomials in the entries of X, so it holds in
every commutative ring. In characteristic p, prod m_j! = 0 iff some m_j >= p. Correct.
For even d the same computation gives the factor sum_g sgn(g), which is 0 as soon as some fibre has size >= 2. This
recovers the even-d statement (only injective phi survive) and agrees with R227.

### (b) Combining with Cauchy-Binet in factors 2..d
Here is the clean form of the argument. Put Y = (I x A_2 x ... x A_d) T, of format n_1 x q x ... x q. Then
Det(<q>) = Det((A_1 x I x ... x I) Y) = sum_phi prod_i A_1[i, phi(i)] Det(Y_phi), with Y_phi[i, ...] = Y[phi(i), ...].
Next, Y_phi = (I x A_2 x ... x A_d) T_phi with T_phi[i, ...] = T[phi(i), ...], because composing with phi in factor 1
commutes with acting in the other factors. Lemma 2.1 (factor k >= 2, valid over every field and for every d) gives
Det(Y_phi) = sum_J prod_{k>=2} det A_k[:, J_k] * Det(T_phi[:, J_2, ..., J_d]).
Now Det(T_phi[:, J]) is exactly N(phi) for X = T[:, J], so by (a) it vanishes in F unless every fibre of phi has size < p.
Therefore
1 = Det(<q>) = sum_{phi: fibres < p} sum_J prod_i A_1[i, phi(i)] prod_k det A_k[:, J_k] Det(T_phi[J]),
and some Det(T_phi[J]) with all fibres < p is nonzero. Then some (sigma_2, ..., sigma_d) gives a nonzero product. Its q
cells (phi(i), J_2[sigma_2(i)], ..., J_d[sigma_d(i)]) lie in supp T, are pairwise distinct in coordinates 2..d (each
sigma_k is a bijection onto the q distinct elements of J_k), and use each coordinate-1 value at most p-1 times. So
nu^{(p)}_1 >= q. Two points about the rings involved:
- The step "a sum is 1, so some summand is nonzero" needs only that the sum lives in an abelian group.
- The vanishing step needs only that the ring has characteristic p. Both hold over F and over F[eps] or F(eps).
The derivation is valid. The displayed formula in the proof file is correct but leaves N_J(phi) undefined. See fix 1.

### (c) Border version
Suppose BQ(T) >= q, i.e. (A_1(eps) x ... x A_d(eps)) T = eps^h <q> + eps^{h+1} W(eps) with A_k over F[eps]. (Laurent
entries can be cleared by multiplying by a power of eps.) Det is homogeneous of degree q, so the left side has
Det = eps^{hq}(1 + eps * (...)), which is nonzero in F[eps]. The identity of (b) is a polynomial identity over Z, so it
holds over F[eps]. The coefficients Det(T_phi[J]) lie in F, and those with a fibre >= p vanish because F[eps] has
characteristic p. So some Det(T_phi[J]) with fibres < p is nonzero. Valid. The file states this step in one line;
fix 2 asks for it to be written out.

### (d) Choice of f
Permuting the tensor factors is a linear isomorphism that preserves Q and BQ, and it permutes the coordinates of the
support. Cayley's first hyperdeterminant can be taken with the unsigned factor in any position. So the bound holds for
each f, and therefore for the minimum over f. Valid.
Remark: for odd d the unsigned factor is necessary, because the fully signed sum vanishes identically. This is why f is
distinguished.

### (e) Sharpness example E_3 over F_3
supp E_3 = {000, 011, 101, 110}. Any two of these cells share a coordinate, so nu = 1. Example: 000 and 011 differ in
coordinates 2 and 3 and repeat the first-coordinate value 0 twice (2 <= p-1 = 2), so nu^{(3)}_1 = 2. By symmetry
nu^{(3)}_f = 2 for every f, and 2 is also an upper bound because each coordinate has only 2 values. The term-rank paper
(Theorem on intersecting supports) gives Q = 2 over F_3, since alpha beta gamma delta = 1 is a nonzero square and
char != 2. The SAT model below also confirms Q = 2 over F_3 and Q = 1 over F_2. So the bound is attained, while nu = 1
is violated in characteristic 3. Correct.

## Computations (scratch: /home/claude/scratch)

| Check | Script | Result |
|---|---|---|
| Rerun of r970 identity, p = 3 (2 x 60 samples), p = 5 (30), p = 2 (30) | experiments/s25/r970_charp.py | 0 mismatches |
| Divisibility over Z: prod m_j! divides N(phi), d = 3 and 5, q = 3, n = 2 (forces fibres of size 2 and 3) | r229_ident.py | 0 failures |
| Even-d control: N(phi) = 0 over Z for non-injective phi, d = 4 | r229_ident.py | 0 failures (544 phi-tests in total) |
| Full composite identity (general A_1..A_d, sum over phi with fibres < p and J): (p,d,q) = (3,3,3), (2,3,2), (3,5,3), (2,5,2) | r229_ident.py | 52 instances, 0 mismatches |
| Q vs min_f nu^{(p)}_f, SAT restriction model, random sparse supports and coefficients | r229_q2.py | 0 violations |
| E_3: Q over F_3 and over F_2 | r229_e3.py | Q = 2 (F_3) and Q = 1 (F_2); bound values 2 and 1 |

Details of the Q comparison:
- **p = 3, n = 2:** 400 tensors, 0 violations. 18 cases have nu = 1 < bound 2; in 2 of them Q = 2 (E_3-type).
- **p = 3, n = 3:** 800 tensors, 0 violations. The bound was <= 2 in about 400 of them, so Q >= bound + 1 was a real
  test there; all of these tests were UNSAT.
- **p = 3, n = 4:** 54 tensors, 0 violations, but 24 of the tests timed out at 15 s and are unresolved.
- **p = 2, n = 3:** 300 tensors, 0 violations.
- **p = 5, n = 2:** 300 tensors, 0 violations.
- **p = 5, n = 3:** the run hit the time limit before printing, so there is no data.
- **Tightness:** the bound is often attained, but not always. For example, nu = bound = 2 with Q < 2 occurred.

## Literature

- **Glynn, "The modular counterparts of Cayley's hyperdeterminants", Bull. Austral. Math. Soc. 57 (1998).** I could
  read only the abstract; fetching the full text needs approval, which I did not get. The abstract defines a p-modular
  invariant det_p of hypercubic arrays over a field of characteristic p. It is multiplicative and is interpreted through
  counting projections modulo p, and it comes from a point-count criterion involving a (p-1)-th power. This is a
  different, GL-multiplicative invariant. Nothing in the abstract states a subrank or term-rank bound. A link to the
  "multiplicity <= p-1" phenomenon is plausible but unverified, so it should stay "possibly related".
- **Amanov-Yeliussizov, arXiv:2107.08864** (slice rank and Cayley's first hyperdeterminant) remains the closest source
  for the char-0 / even-d invariance.
- I found no prior statement of Q <= nu^{(p)}_f. This is a limited search (a few queries).

## Required fixes

1. **Define N_J(phi) in the proof file.** Write N_J(phi) := Det(T_phi[:, J_2, ..., J_d]) with
   T_phi[i, ...] = T[phi(i), ...]. Also state the order of the argument: first expand factor 1 with phi on
   Y = (I x A_2 x ... x A_d) T, then apply Lemma 2.1 to each Y_phi. Then the displayed identity is self-contained.
2. **Write out the border step.** State the definition of BQ with A_k over F[eps], the homogeneity giving
   Det = eps^{hq}(1 + O(eps)) != 0, and that the identity holds over F[eps] (characteristic p) while Det(T_phi[J]) lies
   in F.
3. **Correct the description of the checks.** The p = 5 check in r970_charp.py is vacuous: q <= 3 < 5, so no phi is
   ever excluded. Say so, or replace it with the p = 3, q = 3 and the d = 5 checks above. The meaningful exclusions are
   p = 2 (q = 2, 3) and p = 3 (q = 3).
4. **Optional remark.** The inequality also holds for even d, because nu <= nu^{(p)}_f and R227 gives Q <= BQ <= nu for
   even d over every field. So R229 could be stated for all d >= 3, with odd d as the new case.
5. **Literature line.** Keep Glynn as "abstract only; different (multiplicative) invariant; relation unverified".
6. **Sharpness wording.** Say "attained (Q = 2 = min_f nu^{(3)}_f), while the characteristic-2 bound nu = 1 fails over
   F_3". The current "attained where the characteristic-2 bound fails" can be misread. Also mention that the
   coefficients are all 1.

Status recommendation: R229 can move from PENDING AUDIT to "independently reviewed: correct (fixes 1-3 are
presentational)".
