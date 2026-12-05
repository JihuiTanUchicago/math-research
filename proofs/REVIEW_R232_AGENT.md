# Independent review of R232 (round 976, proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md)

Verdict: CORRECT as a theorem. The written proof has a fixable gap in step (b)/(c): it cites a version of
Grigoriev-Pasechnik that is not stated in the paper, and it does not justify bit complexity. Infinitesimals are not
needed. A proof that avoids them goes through with Grigoriev-Pasechnik Theorem 1.2 and Corollary 1.6 over D = Z.
Replace the BPR Ch. 13 step with the argument in section 3 below.

## 1. Witness characterisation (a): correct, both directions
Q_R(T) >= k means there are A (k x n_1), B (k x n_2), C (k x n_3) with (A x B x C)T = <k>, i.e.
sum_l C_{c l} T(x_a, y_b, e_l) = delta_ab delta_bc, with x_a, y_b the rows of A and B. Write v_ab = T(x_a, y_b, .). Then the
condition reads C v_ab = delta_ab e_a.
- (=>) Suppose sum_a lambda_a v_aa lies in W = span{v_ab : a != b}. Applying C kills W and gives (lambda_a)_a = 0. So the
  v_aa are independent modulo W.
- (<=) If the v_aa are independent modulo W, then for each a there is a linear functional on R^{n_3} that vanishes on W and
  on v_bb for b != a, and equals 1 on v_aa. These k functionals are the rows of C.
Semialgebraic form: since rank(all columns) <= rank(off-diagonal columns) + k always holds, the condition is equivalent to
OR_{r=0}^{n_3-k} [ all (r+1)-minors of the off-diagonal n_3 x (k^2-k) matrix vanish AND some (r+k)-minor of the full
n_3 x k^2 matrix is nonzero ].
That is n_3-k+1 conjunctions of equations and one inequation. Each is a fixed polynomial in Y in R^m, m = k^2 n_3, of
degree <= n_3.

## 2. What Grigoriev-Pasechnik actually proves (b)
Source: D. Grigoriev, D. V. Pasechnik, "Polynomial-time computing over quadratic maps I: sampling in real algebraic sets",
Comput. Complexity 14 (2005) 20-52, arXiv cs/0403008 (v3). I read the statements through WebFetch, because a direct
PDF download was blocked.
- Theorem 1.2: Q = (Q_1..Q_k) in D[X_1..X_n]^k has deg Q_j <= 2 (not necessarily homogeneous), p is in D[Y_1..Y_k],
  deg p <= d, and D is a computable subring of a real closed field K. Then sampling points meeting every connected
  component of Z(p(Q(X)), K^n) are computed in (dn)^{O(k)} arithmetic operations in D. "When D = Z, the coefficients of
  u(T) and the intermediate polynomial data will be bounded by (dn)^{O(k)} times the bitsize of the input data p, Q."
- Corollary 1.6: emptiness of Z(p(Q(X)), K^n) is decided within the same bound.
- Unbounded Z is handled internally (Section 5). Infinitesimals appear only inside the algorithm. The input p has
  coefficients in D. The paper defines sign conditions and Thom encodings but states NO corollary for semialgebraic sets
  or sign conditions. Theorem 1.10 does allow F in D[eps][Y], but it concerns limits of rational images, not
  sign-condition sampling.
The round-976 step runs GP over R<eps> with p in Z[eps][Y] and then applies the BPR Ch. 13 reduction. That is plausible,
but it is not a stated result. Its bit complexity is also not covered: the bitsize clause holds only for D = Z, and an
operation count in D = Z[eps] does not by itself bound eps-degrees polynomially.

## 3. Repair (no infinitesimals), which gives (b) and (c)
Scale T to integer entries (this does not change Q_R). Add one variable t and the quadratic coordinate s = t^2, so that
Q'(x, y, t) = (Phi(x, y), t^2) in Z[x, y, t]^{m+1}. For each r, let F_r be the sum of squares of the (r+1)-minors of the
off-diagonal block, and let G_r be the sum of squares of the (r+k)-minors of the full matrix, both as polynomials in Y.
Put
  p_r(Y, s) = F_r(Y) + (s * G_r(Y) - 1)^2  in Z[Y, s],  deg p_r <= 4 n_3 + 2.
Then Q_R(T) >= k iff Z(p_r(Q'(X, t))) is nonempty for some r. Here G_r(Y) != 0 iff s G_r = 1 is solvable with s = t^2 >= 0,
because G_r >= 0. Apply Corollary 1.6 with D = Z, n = k(n_1+n_2)+1, k_GP = k^2 n_3 + 1 and d = 4n_3+2. That costs
(dn)^{O(k^2 n_3)} arithmetic operations on integers of bitsize (dn)^{O(k^2 n_3)} * L, by the Theorem 1.2 bitsize clause,
where L is the input bitsize. There are at most n_3 values of r. So the decision takes polynomial bit time for fixed k and
n_3. Citation to use: Grigoriev-Pasechnik 2005, Theorem 1.2 (bitsize clause for D = Z) together with Corollary 1.6.
Optional cross-check: Barvinok 1993 (feasibility of a fixed number of quadratic equations, n^{O(k^2)}) would cover only the
case p = sum of squares with homogeneous Q, which is the predecessor [2] in GP. It does not directly cover the inequation.

## 4. Literature (d)
A web search found no complexity result for real subrank. Biaggi-Draisma-Eggleston (arXiv:2503.17273) study real subrank
of small formats, typical values only. The tensor rank complexity papers (Hastad; Hillar-Lim 0911.1393;
Schaefer-Stefankovic 1612.04338; Shitov) do not treat subrank. I found nothing that contradicts R232 or anticipates it.
The search was brief, so the novelty claim stays modest. The statement is a routine application of GP.

## 5. Minor remarks on the text
- "degrees (<= n_3)": correct for the minors. The composite p_r has degree O(n_3), which is still fixed.
- "Time N^{O(k^2 n_3)}": fine. State it as a bit-complexity bound via the D = Z clause.
- Change the status line "cited from the abstract": after the repair, cite Thm 1.2 and Cor 1.6 by number.
