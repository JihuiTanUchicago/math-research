# Audit of proofs/FPT_INFINITE_FIELDS_CLAUDE.md (R235)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 50

- Audited blob: c4344504f3 before the auditor revision (last commit touching the file: a372a35; HEAD 8c3186a).
- Scope: the whole file (47 lines) read line by line: the generic projection lemma, Theorem R235 (i), (ii),
  Remarks (1) to (4), and the corrections of the independent review folded into the file. Not read:
  proofs/REVIEW_R235_AGENT.md itself, the versions lem:proj / thm:fptR in papers/subrank_complexity.tex (still
  in row 26c-5), the cited sources (Renegar 1992, Basu-Pollack-Roy, Gabizon-Raz).
- Script: audits/scripts/audit_r228_r229_r230_r235.py, modes vdm and proj.
- Verdict: second AI audit: no gap found. Conditional on the cited decision procedure for the existential theory
  of the reals (not read). One MINOR (a constant in the exponent of f(k, d)).

### Lemma (generic projection)

1. Witness condition. For fixed A, B (rows x_i, y_j) put v_ij = T(x_i, y_j, .). A matrix C with
   (A x B x C)T = <k> exists iff there are functionals c_l with c_l(v_ij) = [i = j = l], iff every linear relation
   sum a_ij v_ij = 0 has a_ll = 0 for all l; this is the stated "diagonal values independent modulo the
   off-diagonal span". The set of relations is unchanged by a linear map injective on U = span(v_ij). OK.
2. dim U <= min(k^2, n_3), and the maps F^{n_3} -> F^{min(k^2, n_3)} injective on U are the non-vanishing set of
   one maximal minor of (pi restricted to a basis of U): nonempty (a left inverse on U exists), Zariski open. OK.
3. Sequential form. After pi_3, the triple (A, B, C') is a witness for T' = (1 x 1 x pi_3)T; the k^2 vectors
   T'(., y_j, c'_l) are defined from it, and step 1 applies in factor 1 with the roles exchanged, then in
   factor 2. The exceptional set of pi_1 depends on pi_3 and on the chosen C'; this is what the statement says
   ("depends on T and on a chosen witness") and all that the algorithm uses, because pi_1 is drawn
   independently of pi_3. OK.
4. Order d: k^{d-1} vectors per factor, m = k^{d-1}. OK. Converse (restriction is transitive). OK.
5. Over R the witness is real and the same polynomials apply. OK.

### Theorem R235

1. (i) Each step needs one fixed r x r minor, r <= m, of pi_f B (B a basis of the relevant subspace) to be
   nonzero: a polynomial of degree r in the entries of pi_f, not identically zero. Schwartz-Zippel with entries
   in {1, ..., N}: failure <= m / N per step, <= d m / N in total (union bound over the d sequential steps, each
   conditional on the earlier ones). N = 2 d m suffices (review); the original N = 2 d k^{d-1} m is larger, also
   fine. One-sided error by the converse. OK.
2. Bounded instance: unknowns are the three (d) matrices of format k x m, that is d k m = d k^d variables;
   k^d equations of degree d. OK.
3. MINOR (constant). With k^d equations of degree d in d k^d variables the bound (number of polynomials times
   degree)^{O(variables)} is 2^{O(d k^d (d log k + log d))}, not the stated 2^{O(d k^d log(dk))}. The stated
   exponent is reached if the equations are first merged into one equation (sum of squares, degree 2d), which
   is legitimate over R: (2d)^{O(d k^d)}. Either way f depends on k and d only; the theorem is not affected.
   Annotated in the auditor revision of the proof file.
4. (ii) Family V_t[i][j] = t^{i(j-1)}, i = 1..m, j = 1..n. Rederived: for a basis B (n x r) of the subspace,
   det(V_t[1..r] B) = sum_S det V_t[1..r, S] det B[S] (Cauchy-Binet), and with x_j = t^{s_j - 1},
   det V_t[1..r, S] = prod_j x_j * prod_{j < j'} (x_j' - x_j). For s_1 < ... < s_r its lowest term is
   +- t^{w(S)}, w(S) = sum_j (r - j + 1)(s_j - 1), and its degree is sum_j j (s_j - 1) <= (n - 1) r (r + 1)/2
   <= D. If G is the lexicographically first basis (greedy), then g_j <= s_j for every basis S and all j (Gale),
   so w(G) < w(S) for S != G because all weights r - j + 1 are positive: the coefficient of t^{w(G)} is
   +- det B[G] != 0. Hence a nonzero polynomial of degree <= D, at most D bad t; a good t exists in
   {0, ..., D} when the field has more than D elements (characteristic 0 here). The remark that exponents
   (i - 1)(j - 1) would give a zero weight, hence possible ties, is correct. OK.
5. Deterministic enumeration: the good t of a later factor depends on the earlier ones, so all (D + 1)^d
   tuples are tried; "yes" iff some tuple gives a bounded instance with Q >= k. Correct in both directions
   (converse of the lemma for "no"). Bit sizes of (4) of the review paragraph: OK.
6. Remarks: (1) the probability that a uniform linear map to F_q^m is injective on a fixed subspace of
   dimension r <= m is prod_{i = m-r+1..m} (1 - q^{-i}) >= prod_{i >= 1} (1 - 2^{-i}) = 0.288...; over d steps
   the success probability is at least 0.288^d, a constant for fixed d (the file does not say this explicitly).
   OK. (2), (3), (4): OK as stated.

### Tests

    python3 audits/scripts/audit_r228_r229_r230_r235.py vdm
    F101, n = 5, m = 2: 59 subspaces, largest number of bad t = 8, bound D = 12, D < p: True
    F101, n = 5, m = 3: 57 subspaces, largest number of bad t = 11, bound D = 24, D < p: True
    F211, n = 6, m = 3: 58 subspaces, largest number of bad t = 12, bound D = 30, D < p: True
    F499, n = 7, m = 3: 60 subspaces, largest number of bad t = 10, bound D = 36, D < p: True
    F499, n = 6, m = 4: 59 subspaces, largest number of bad t = 9, bound D = 50, D < p: True

(all t of the prime field tried; subspaces: coordinate, sparse 0/1, random.)

    python3 audits/scripts/audit_r228_r229_r230_r235.py proj
    random maps, k = 2, format about 6^3 -> 4 x 4 x 4 over F_32003: 30 trials, non-injective steps 0, final witness check failed 0
    vandermonde maps, k = 2, format about 6^3 -> 4 x 4 x 4 over F_32003: 30 trials, non-injective steps 0, final witness check failed 0

(the proof executed: planted witness, projection of factor 3, new witness rows solved from the projected
vectors, then factors 1 and 2; the final triple is checked by multiplying out.)

Limits: a large prime field stands in for an infinite field; k = 2, d = 3 only; no test of the decision
procedure for the bounded instance.

### For a later pass

- lem:proj and thm:fptR of papers/subrank_complexity.tex against this file.
- The exact statement of the cited decision procedure (bit-size dependence, the reduction of the complex case).

## Pass 2: 2026-12-20, run 307

- Audited blob: 5f10cbb80b (the pass 1 text plus the auditor revision of run 50; 55 lines). Proof file not changed
  in this pass.
- Angle: items left by pass 1: lem:proj and thm:fptR of papers/subrank_complexity.tex (blob 5aa5dd0c88, lines 67 to
  79) against this file; the lemma executed beyond k = 2, d = 3; Remark (1) and the converse tested exactly.
- Scope: whole file reread line by line; the two manuscript statements and their proofs read completely. Not read:
  Renegar 1992, Basu-Pollack-Roy, Gabizon-Raz (no fetch possible in this run; the statement used from Renegar,
  decision of an existential sentence with s polynomials of degree <= D in N variables and integer coefficients of
  bit size L in time poly(L) (sD)^{O(N)}, is quoted from the auditor's memory of Theorem 1.1 and is not verified
  against the source). REVIEW_R235_AGENT.md not read.
- Script: audits/scripts/audit_r235_pass2.py.

### Findings

Lemma (generic projection), rederived: for the factor being projected, the k^{d-1} vectors obtained by contracting
the other factors with the current witness span U, dim U <= min(k^{d-1}, n_f); the witness condition is a statement
about the linear relations among these vectors, so it is preserved by a map injective on U, and the new rows are the
old functionals transported to pi(U) and extended. The next factor uses the tensor already projected and the witness
already updated. OK. Order d: OK (tested at d = 4).

lem:proj of the manuscript against this file: the manuscript adds the coordinate-subtensor form over every field
(some min(mu, n_d) coordinates are injective on U because a basis matrix of U has dim U independent rows): OK, this
is R233's projection lemma. The infinite-field clause is the sequential form of this file (order pi_d, pi_1, ...,
pi_{d-1}, each exceptional set depending on the previous choices). Same hypotheses, same conclusion. OK.

thm:fptR of the manuscript against this file: N = 2 d mu (the corrected constant of the review paragraph), family
V_t = (t^{i(j-1)}), weight w(S) = sum_j (rho - j + 1)(s_j - 1), degree bound (n - 1) rho (rho + 1)/2, enumeration of
all tuples in {0, ..., (n - 1) mu (mu + 1)/2}^d, bit size L + O(d mu n log(n mu)) (this file: L + d m (n - 1)
log(D + 1) + d log n, the same order). All consistent. MINOR (count, immaterial): the manuscript says "d r^d
variables and r^d equations" also for C; after splitting into real and imaginary parts the sentence has 2 d r^d real
variables and 2 r^d equations. f(r, d) changes by a constant in the exponent only. Not edited (no statement is
affected); recorded here for the author.
"Deterministically, over a field of characteristic 0" in the manuscript: needed only so that {0, ..., D} has D + 1
distinct elements; consistent with the theorem (R and C).

Remark (1): the number of linear maps F_q^n -> F_q^m injective on a fixed r-dimensional subspace is
q^{mn} prod_{i = m-r+1}^{m} (1 - q^{-i}); confirmed exhaustively (below). OK.

### Tests

```
$ python3 audits/scripts/audit_r235_pass2.py inj
F_2, n = 4, m = 2, r = 2: injective maps 96 of 256, formula 96, density 0.3750 (>= 0.2887: True)
F_2, n = 4, m = 3, r = 2: injective maps 2688 of 4096, formula 2688, density 0.6562 (>= 0.2887: True)
F_2, n = 3, m = 3, r = 3: injective maps 168 of 512, formula 168, density 0.3281 (>= 0.2887: True)
F_3, n = 3, m = 2, r = 2: injective maps 432 of 729, formula 432, density 0.5926 (>= 0.2887: True)
F_3, n = 3, m = 2, r = 1: injective maps 648 of 729, formula 648, density 0.8889 (>= 0.2887: True)
F_2, n = 5, m = 2, r = 2: injective maps 384 of 1024, formula 384, density 0.3750 (>= 0.2887: True)
$ python3 audits/scripts/audit_r235_pass2.py neg
converse over F_2: 150 random 3 x 3 x 3 tensors projected to 2 x 2 x 2, projected Q >= 2 in 14 cases, violations of Q(projection) <= Q(T): 0
$ python3 audits/scripts/audit_r235_pass2.py proj
random maps, k = 2, d = 3, format 7^3 -> at most 4 per factor over F_32003: 20 trials, dim U in [4, 4], non-injective steps 0, final witness check failed 0
vandermonde maps, k = 2, d = 3, format 7^3 -> at most 4 per factor over F_32003: 20 trials, dim U in [4, 4], non-injective steps 0, final witness check failed 0
random maps, k = 3, d = 3, format 11^3 -> at most 9 per factor over F_32003: 4 trials, dim U in [9, 9], non-injective steps 0, final witness check failed 0
vandermonde maps, k = 3, d = 3, format 11^3 -> at most 9 per factor over F_32003: 4 trials, dim U in [9, 9], non-injective steps 0, final witness check failed 0
random maps, k = 2, d = 4, format 9^4 -> at most 8 per factor over F_32003: 4 trials, dim U in [8, 8], non-injective steps 0, final witness check failed 0
vandermonde maps, k = 2, d = 4, format 9^4 -> at most 8 per factor over F_32003: 4 trials, dim U in [8, 8], non-injective steps 0, final witness check failed 0
```
In mode proj the planted tensor is <k> on the first k coordinates plus random cells outside [k]^d, so the
off-diagonal vectors are nonzero and dim U = k^{d-1} at every step (the extremal case of the lemma; pass 1 used
k = 2, d = 3 only). Limits: a prime field of size 32003 stands in for an infinite field; few trials at k = 3 and at
d = 4; random entries are drawn from {1, ..., N} reduced modulo P; the decision procedure for the bounded instance is
not executed.

### Verdict

Second AI audit: no gap found, conditional (as in pass 1) on the cited decision procedure for the existential theory
of the reals. Item of pass 1 closed: lem:proj and thm:fptR of the manuscript agree with this file (one immaterial
MINOR on a variable count over C). Item still open: the exact statement of Renegar's theorem against the source.
