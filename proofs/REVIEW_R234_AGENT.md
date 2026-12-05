# Referee report: R234 (subrank over F_q is FPT at fixed order)

Reviewed: THEOREM_REGISTRY.md row R234; proofs/PARAMETERIZED_SUBRANK_CLAUDE.md, "Round 985"; OPEN_PROBLEMS.md C658
(rounds 856, 983, 985); registry rows R141 and R210.

Verdict: CORRECT. There is no mathematical gap. Three things need fixing in the presentation: the definition of
eps-bias over F_q, the citation for F_q (and prime powers), and the meaning of "poly(n)" (its exponent is O(d)).

## (a) Probability argument and sequential conditioning

Fix a witness (A_1*, ..., A_d*). Write m_j = k n_j.

- Step j. Fix A_1, ..., A_{j-1} with (A_1, ..., A_{j-1}, A_j*, ..., A_d*) a witness. The set
  S_j = {A_j : (A_1, ..., A_{j-1}, A_j, A_{j+1}*, ..., A_d*) T = <k>}
  is the solution set of A_j M_j = U. Here M_j is the n_j x k^{d-1} flattening of the partially restricted tensor, and U
  is the flattening of <k>. It contains A_j*, so it is nonempty. Its codimension is c_j = k rank(M_j) <= k min(n_j, k^{d-1}) <= k^d.
  Hence Pr_{A_j uniform}[A_j in S_j] = q^{-c_j} >= q^{-k^d}.
- Chaining. Draw A_1, ..., A_{d-1} independently and uniformly. Let E_j be the event A_j in S_j(A_1, ..., A_{j-1}).
  Each S_j depends only on earlier draws, so
  Pr[E_1 and ... and E_{d-1}] = E[1_{E_1} ... 1_{E_{d-2}} Pr[E_{d-1} | A_1..A_{d-2}]] >= ... >= q^{-(d-1)k^d}.
  The conditioning is legitimate: on E_1 and ... and E_{j-1} the tuple (A_1, ..., A_{j-1}, A_j*, ...) is again a witness,
  so the step-j bound applies to every such prefix. The argument is sound.
- One-sidedness. A tuple is accepted only if the last-factor test produces an explicit A_d. So there are no false
  positives.

## (b) Last-factor criterion (any d)

Given A_1, ..., A_{d-1} with rows a^j_i, put v_{i_1...i_{d-1}} = T(a^1_{i_1}, ..., a^{d-1}_{i_{d-1}}, .) in F_q^{n_d}.
The rows alpha_l of A_d must satisfy alpha_l(v_{i_1..i_{d-1}}) = [i_1 = ... = i_{d-1} = l]. For each l this is a
linear system. It is solvable iff v_{l..l} is not in the span of all the other vectors (the off-diagonal ones and the
other diagonal ones). Requiring this for every l is equivalent to: the k diagonal vectors are linearly independent
modulo the span of the off-diagonal vectors. The criterion is correct for every d. Two remarks:

- It decides "some A_d exists", not "A_d* works". That is what the chaining needs.
- It runs in time poly(k^{d-1}, n_d).

## (c) Derandomisation over F_q

Definition to state explicitly. Let q = p^s and omega = e^{2 pi i/p}. For a in F_q^m, x in F_q^m, put
chi_a(x) = omega^{Tr_{F_q/F_p}(a.x)}. A distribution D on F_q^m is eps-biased if |E_D chi_a(x)| <= eps for every a != 0.

Fourier bound (correct). Let Mx = b be consistent with c independent rows. Then
1[Mx=b] = q^{-c} sum_{u in F_q^c} chi_{M^T u}(x) omega^{-Tr(u.b)}, and M^T u != 0 for u != 0. So
|Pr_D[Mx=b] - q^{-c}| <= q^{-c}(q^c - 1) eps < eps.
With eps = q^{-k^d}/2 every step-j event has positive probability under D, so D meets S_j. The chaining is then
deterministic. The supports D_j are fixed in advance. Some A_1 in D_1 meets S_1. For that A_1, some A_2 in D_2 meets
S_2(A_1). And so on. Enumerating D_1 x ... x D_{d-1} is therefore complete.

Constructions and citations:
- F_2: Alon, Goldreich, Hastad, Peralta, "Simple constructions of almost k-wise independent random variables", Random
  Struct. Alg. 3 (1992). Size O(m^2/eps^2) or O(m/eps)^2 up to logs. Also Naor-Naor (STOC 1990 / SICOMP 1993).
- F_p, p prime: Azar, Motwani, Naor, "Approximating probability distributions using small sample spaces",
  Combinatorica 18 (1998) 151-171. Gives explicit eps-biased spaces over Z_p of size poly(m, log p, 1/eps). Their bias
  notion (distance of a.x from uniform) differs from the character definition by at most a factor q, which can be
  absorbed into eps.
- Prime powers q = p^s: no separate construction is needed. Identify F_q^m with F_p^{sm} as an F_p-space. Every
  character chi_a is the F_p-character x -> omega^{L_a(x)} with L_a = Tr(a.x) a nonzero F_p-linear form. So an
  eps-biased set over F_p^{sm} is eps-biased over F_q^m in the sense above. Alternatively, the AGHP powering
  construction works verbatim over F_q (x_i = Tr(alpha^i beta) style, field F_{q^t}).
  The proof text cites "Alon-Goldreich-Hastad-Peralta and its F_q versions". Replace this with AGHP (F_2) plus AMN (Z_p)
  plus this reduction.

Bound. |D_j| = poly(k n_j) q^{O(k^d)}. The total time is
prod_j |D_j| poly(k^{d-1}, n) = q^{O(d k^d)} (kn)^{O(d)}.
This is f(k, q, d) n^{O(d)}. That is FPT in k (and q) at each fixed d, so the claim stands. Two corrections to the
wording:
- Write "n^{O(d)}" or "poly(n) with exponent depending only on d" instead of a bare poly(n).
- Note arithmetic cost polylog(q) if q is part of the input.

## (d) Consistency with the repository

- R141 / Proposition prop:fixedk give XP bounds of the form n^{O(qr^3)} and (n_1 n_2 n_3)^{k^2} q^{3k^3}. R234
  strictly improves them over F_q.
- R210 is W[1]-hardness at unbounded order for sparse support-list input. It is consistent with R234, because the
  q^{(d-1)k^d} factor is not FPT when d grows (and the input models differ).
- C658: the round-985 update ("FPT over every finite field at every fixed order; open over R, Q, C") is accurate.
  Recommended addition: dependence on q is q^{O(k^d)}. So over growing fields, or over Q/R/C, the question remains
  open, as stated.

## (e) Literature

A quick search found no prior statement of FPT for subrank. However, the close analogue for tensor rank over finite
fields is known and should be cited:
- J. Yang, "Fixed-parameter tractability of canonical polyadic decomposition over finite fields", arXiv:2405.11699
  (2024). FPT in R and |F|, extends to order D.
- Follow-up faster rank algorithms over finite fields: arXiv:2411.14676 and arXiv:2502.12390.
- arXiv:2401.06857: rank <= 4 over a fixed finite field is in polynomial time.

The random-completion-of-affine-subspaces argument is elementary and standard in spirit (as in hitting sets for
affine subspaces / MinRank-style guessing). Calling it "new" is reasonable only as a statement about subrank; it should
not be claimed as a new technique. The search was not exhaustive.

## (f) Empirical test (experiments/s26/review_r234/)

- prob_test.py, F_2, d = 3, random T:
  - k = 2, n = 3 (4 tensors): the exact fraction of (A_1, A_2) pairs that extend is 0.045-0.067 (bound 2^{-16}). The
    minimum over 40 witnesses of Pr[random A_1 completes (A_2*, A_3*)] is 2^{-6}. Here the codimension is
    k n_1 = 6 < k^3.
  - k = 2, n = 4 (4 tensors): the pair fraction is 0.21-0.29. The minimum of Pr[A_1 completes] is exactly 2^{-8} = 2^{-k^3}.
    So the step bound is attained (tight) and never violated.
  - k = 3, n = 3, random T: no witnesses (Q < 3).
- prob_test_k3.py, planted T = (G_1, G_2, G_3)<3> (3 cases, one with a rank-one perturbation): the pair fraction is
  6/2^18 (bound 2^{-54}). Pr[A_1 completes] = 2^{-9}, which is the full codimension k n_1 = 9.

All observations agree with the theory. The bound q^{-k^d} per step is tight when n_j >= k^{d-1}.

## Requested corrections

1. Define eps-bias over F_q via trace characters and include the two-line Fourier bound.
2. Cite AMN (Combinatorica 1998) for Z_p and give the F_q -> F_p^{s m} reduction. Drop the vague "F_q versions".
3. State the running time as q^{O(d k^d)} n^{O(d)}, which is FPT for each fixed d.
4. Optional: replace codim <= k^d by codim = k rank(M_j) <= k min(n_j, k^{d-1}).
5. Cite Yang (arXiv:2405.11699) and the follow-ups as the rank analogue.
