# Independent review of R233 (round 978, proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md)

Verdict: CORRECT, both the lemma (any field) and the theorem (over R, fixed k, rational input, polynomial bit time).
There is no gap. Two small points should be written into the proof (sections 2 and 4). There is also a stronger corollary
(section 5): with it the theorem no longer needs R232, only the existential theory of the reals in a fixed number of variables.

## 1. (a) Witness characterisation and injective maps
Q_F(T) >= k means there are x_1..x_k in F^{n_1}, y_1..y_k in F^{n_2}, c_1..c_k in (F^{n_3})^* with
c_a(v_ij) = delta_ij delta_ia, where v_ij = T(x_i, y_j, .). (=>) If sum_a lambda_a v_aa lies in W = span{v_ij : i != j},
then applying c_b gives lambda_b = 0. (<=) If the v_aa are independent modulo W, pick functionals on F^{n_3} that vanish on W
and are dual to the v_aa. This is correct over every field (same as the R232 review, section 1).
Injective map: let P be linear on F^{n_3} and injective on U = span{v_ij}. Suppose sum lambda_a P v_aa = P w with w in W.
Then P(sum lambda_a v_aa - w) = 0, the argument lies in U, so sum lambda_a v_aa = w is in W, and hence lambda = 0.
For T' = (id x id x P)T the vectors are v'_ij = P v_ij. So the same x, y is a witness for T'. Correct.

## 2. (b) The lemma (row selection)
dim U <= k^2 (there are k^2 vectors) and dim U <= n_3, so dim U <= m = min(k^2, n_3). A basis matrix B (n_3 x dim U) has full
column rank. So some dim U rows are independent, and the coordinate projection to those rows is injective on U.
Enlarging the row set keeps it injective. Correct.
Point to add: if U = 0 then k must be 0, because the v_aa are independent modulo W. For k >= 1 the argument is
non-degenerate. Nothing breaks.
"If" direction: T[:,:,S] = (id x id x pi_S)T, where pi_S is the coordinate projection, so it is a restriction and Q does not
increase. Correct.

## 3. (c) Counting and bit sizes
There are C(n_3, m) <= n_3^{k^2} subsets, which is polynomial for fixed k. Each T[:,:,S] is a sub-array of T, so its bit size
is at most that of T. Correct.

## 4. (d) Combination with R232
R232 (as corrected in REVIEW_R232_AGENT.md) works with n = k(n_1+n_2) (+ O(1) auxiliary) variables, m' = k^2 * m <= k^4
quadratic forms and degree d <= m <= k^2. The Grigoriev-Pasechnik cost is (dn)^{O(m')} = (n_1+n_2)^{O(k^4)}, with the same bound
on bit growth times the input bit size. The cost is polynomial for each fixed k. Taking the OR over the <= n_3^{k^2} projections
gives the theorem. Correct.
Point to add: the exponent is O(k^4), so the algorithm is XP, not FPT. Section 5 removes the dependence on n_1 and n_2
from the exponent as well.

## 5. Stronger corollary (worth recording)
Subrank is invariant under permuting the three factors. So the lemma can be applied to factor 3, then to factor 1, then to
factor 2: Q_F(T) >= k iff some coordinate subtensor T[S_1, S_2, S_3] with |S_f| = min(k^2, n_f) has Q_F >= k.
For fixed k each such subtensor has constant size (at most k^2 x k^2 x k^2). The question "Q_R >= k" for it is an
existential sentence with O(k^3) variables and polynomials of constant degree. Rational coefficients come from T.
Renegar / Basu-Pollack-Roy decide such a sentence in time polynomial in the bit size when the number of variables is fixed.
There are <= (n_1 n_2 n_3)^{k^2} subtensors. This gives the R233 theorem without R232 or Grigoriev-Pasechnik.
Over a finite field it gives a trivial polynomial algorithm (brute force on a constant-size tensor).
Over Q, the per-subtensor question is a fixed-size existential question over Q. That is a "Hilbert 10 over Q"-type question,
so this route does not give decidability of fixed-k Q_Q.

## 6. (e) Exact sanity tests (SAT, existing routine r229_q2.Q_at_least)
Scripts: experiments/s25/review_r233/r233_proj.py and r233_more.py. Each test compares Q_p(T) >= k with the OR over all
projections.

| test | field | k | formats | tensors | Q>=k true / false | mismatches |
|---|---|---|---|---|---|---|
| third-factor lemma | F_2 | 2 | n1,n2 in {2,3}, n3 in {5,6}, m=4 (random sparse + sums of 1-3 rank-ones) | 40 + 300 | 31/9, 205/95 | 0 |
| third-factor lemma | F_3 | 2 | same | 25 | 17/8 | 0 |
| third-factor lemma | F_2 | 3 | 3x3x10, m=9 | 30 | 24/6 | 0 |
| third-factor lemma | F_3 | 3 | 3x3x10, m=9 | 4 | 3/1 | 0 |
| 3-factor corollary (sec. 5) | F_2 | 2 | 5x5x5 vs all 4x4x4 coordinate subtensors | 40 | 38/2 | 0 |
| 3-factor corollary (sec. 5) | F_3 | 2 | same | 20 | 19/1 | 0 |

## 7. (f) Literature
A short web search found no statement of this reduction and no fixed-k algorithm for subrank. The search terms were subrank
complexity, fixed k, NP-hard. The hits were tensor-rank hardness papers (e.g. arXiv 1611.01559, 2401.06857) and asymptotic
results. The argument is elementary: witnesses live in a bounded-dimensional subspace, and a coordinate projection is
injective on it. It is probably folklore-level. Cite it as "elementary; no reference found" rather than as new.
