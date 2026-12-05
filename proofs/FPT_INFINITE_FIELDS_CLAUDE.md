# Queue item 36 (from round 987): parameterized subrank over infinite fields

## Round 987: generic projection to format k^{d-1} preserves Q >= k (R235)
Lemma (generic projection). Let F be an infinite field, T a d-tensor over F and k >= 1, m = k^{d-1}. If Q(T) >= k, then
for generic linear maps pi_f: F^{n_f} -> F^{min(m, n_f)} (outside a proper Zariski-closed set that depends on T and on a
chosen witness) Q((pi_1 x ... x pi_d)T) >= k. Conversely Q((pi_1 x ... x pi_d)T) <= Q(T) always (restriction).
Proof. Order 3 for notation. A witness (A, B, C) gives vectors v_ij = T(x_i, y_j, .) in F^{n_3} (k^2 of them) spanning U,
and the witness condition (diagonal values independent modulo the off-diagonal span) is preserved by any linear map
injective on U; maps F^{n_3} -> F^{min(k^2, n_3)} injective on a fixed subspace of dimension <= k^2 form a nonempty
Zariski-open set. After choosing pi_3 in it, T' = (1 x 1 x pi_3)T has a witness (A, B, C') with C' = C pi_3^+ on U; now
apply the same argument in factor 1 to the k^2 vectors T'(., y_j, c'_l), with the witness fixed as a function of pi_3,
and then in factor 2. For order d use the k^{d-1} vectors of the other factors.
Theorem (R235). Over R and over C (inputs rational), deciding Q(T) >= k for d-tensors is fixed-parameter tractable in k at
every fixed order d: (i) randomised: choose pi_f with entries uniform in {1, ..., N}, N = 2 d k^{d-1} m; by Schwartz-Zippel
(each injectivity condition is the non-vanishing of a polynomial of degree <= m in the entries of pi_f) all d steps succeed
with probability >= 1/2 if Q(T) >= k, and the answer is never wrong when Q(T) < k (restriction); the projected tensor has
format at most m x ... x m with entries of bit size bounded by the input bit size plus O(d log(n N)), and Q >= k for it is
an existential sentence in at most d k m variables with k^d equations of degree d, decided in time
f(k, d) poly(bit size) (Renegar, Part I; over C via real and imaginary parts, or Basu-Pollack-Roy). (ii) Deterministic:
use an explicit one-parameter family of linear maps F^n -> F^m of which all but poly(n, m) members are injective on any
given m-dimensional subspace (Gabizon-Raz rank extractors / Vandermonde-type families); enumerating poly(n, m) members in
each of the d factors gives time f(k, d) poly(n, bit size)^{O(d)}.
Remarks. (1) Over finite fields F_q the same projection argument works with random pi (a uniformly random linear map to
F^m is injective on a fixed m-dimensional subspace with probability prod_{i>=1}(1 - q^{-i}) >= 0.28), giving another
randomised proof of R234; derandomisation over small fields uses R234's eps-biased argument instead. (2) Over Q the
reduction is the same but the bounded instance asks for rational points (decidability unknown in general). (3) R235
supersedes the XP bounds R232, R233 over R. (4) The lemma also yields a kernel-like statement: for infinite F, Q(T) >= k
iff Q of a generic projection of format k^{d-1} x ... x k^{d-1} is >= k.
Status: new, PENDING AUDIT; to be reviewed independently (genericity bookkeeping, Schwartz-Zippel degrees, the explicit
deterministic family and its citation, complexity of the bounded existential sentence over C).
