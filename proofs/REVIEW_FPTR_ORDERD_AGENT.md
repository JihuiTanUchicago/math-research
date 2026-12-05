# Referee report: order-d witness description, Lemma lem:proj, Theorem thm:fptR

File: papers/subrank_complexity.tex, Section 3 (lines 57, 67-79), abstract (line 13), introduction (line 17).

Verdict: correct. No required fixes. Two optional wording changes are listed at the end.

## (a) Witness criterion (line 57)
The entry of (A_1⊗...⊗A_d)T at (i_1,...,i_d) is <a^d_{i_d}, v_{i_1...i_{d-1}}>. So it equals the unit tensor <r> exactly when row l of A_d vanishes on all r^{d-1} vectors except v_{l...l}, where it takes the value 1. Such rows exist iff the r diagonal vectors are linearly independent modulo W = span of the other r^{d-1} - r vectors. A linear map pi on the last factor sends every v to pi(v), keeping A_1..A_{d-1}. If pi is injective on U, it keeps independence modulo W. Correct.

## (b) Lemma lem:proj (lines 67-72)
- Number of vectors: r^{d-1} = mu. Correct.
- dim U <= min(mu, n_d). A basis matrix (n_d x dim U) has dim U independent rows. Pad those to min(mu, n_d) coordinates and the coordinate projection is injective on U. So the set of injective maps is a nonempty Zariski-open subset of Hom(F^{n_d}, F^{min(mu,n_d)}). Correct.
- Successive genericity: the closed set for pi_d depends on a witness of T. The closed set for pi_1 depends on a witness of pi_d T, and so on. The statement "each outside a proper Zariski-closed set depending on the previous choices" is accurate. The "if" direction holds because projections are restrictions.
- Permutation invariance: to project factor f, apply the criterion with f as the distinguished factor. This is valid because Q is invariant under permuting the factors. Correct.

## (c) Theorem thm:fptR (lines 74-79)
- Randomised: the condition for factor f is that the rho x rho minor det(pi[[rho],:] B) is nonzero, where rho <= min(mu, n_f) <= mu. This is a nonzero polynomial of degree rho <= mu in the entries of pi. Conditional failure per step is <= mu/N, so total failure is <= d mu/N = 1/2 with N = 2 d mu. The error is one-sided. Correct.
- Deterministic: V_t[[rho],S] is the generalised Vandermonde matrix (x_j^i) with x_j = t^{s_j - 1}. Its determinant is prod x_j prod_{j<k}(x_k - x_j). The lowest exponent is sum_j (s_j - 1) + sum_{j<k}(s_j - 1) = sum_j (rho-j+1)(s_j-1) = w(S), with coefficient ±1. The highest exponent is sum_j j(s_j - 1) <= (n-1) rho(rho+1)/2. I checked both symbolically for every S with (n,rho) = (5,2), (6,3), (7,4).
- The greedy (lex-first) basis S* is componentwise minimal among bases (Gale). The weights rho-j+1 are positive, so S* is the unique minimiser of w. The coefficient of t^{w(S*)} is ±det B[S*,:] != 0, and every other S-term starts at a higher exponent. So the polynomial is nonzero of degree <= (n-1)mu(mu+1)/2. The set {0,...,(n-1)mu(mu+1)/2} has more points than the polynomial has roots. At t=0 we have 0^0 = 1, which does no harm.
- Enumeration over d-tuples: ((n-1)mu(mu+1)/2 + 1)^d = (n mu^2)^{O(d)} = n^{O(d)} r^{O(d^2)}. This is polynomial in n^d times f(r,d). Correct.
- Bit size: one factor entry is t^{j(i-1)} with t <= n mu^2 and exponent <= mu(n-1), so O(mu n log(n mu)) bits. A product of d such entries gives O(d mu n log(n mu)). The sum of at most n^d terms adds d log n bits, which is absorbed. Total: L + O(d mu n log(n mu)). Correct.
- Sentence: the unknowns A_f are r x mu, giving d r mu = d r^d variables. The conditions (A_1⊗...⊗A_d)T' = <r> give r^d multilinear equations of degree d. Over C, splitting into real and imaginary parts doubles both counts. Renegar Part I, Theorem 1.1 (general decision bound, of which existential sentences are a special case) gives time polynomial in the bit size for a fixed number of variables, equations and degree. The coefficient count r^{d(d-1)} per equation is absorbed into f(r,d). Correct.

## (d) Abstract and introduction
- Abstract item (2): "FPT over finite fields (time q^{O(dr^d)}(rn)^{O(d)}) and over R and C (by projection to format r^{d-1} x ... x r^{d-1})". This matches Proposition prop:fpt and the "at most mu" in Lemma lem:proj / Theorem thm:fptR.
- Introduction: "fixed-parameter tractability at fixed order over finite fields, R and C". Consistent.

No inconsistencies found.

## Optional (not required)
1. Line 78. V_t has mu rows. When n_f < mu this projects factor f to dimension mu > n_f, which does not match the lemma's dimension min(mu, n_f). The format bound "at most mu" is still true, so nothing is wrong. For uniformity, replace
   `let $V_t=(t^{i(j-1)})_{i\le\mu,\,j\le n}$.`
   with
   `let $V_t=(t^{i(j-1)})_{i\le\min(\mu,n_f),\,j\le n_f}$ in factor $f$.`
   The degree bound (n-1)rho(rho+1)/2 with n = max n_f still holds.
2. Line 80. "NP-hardness ... requires thresholds growing with the input" implicitly assumes P != NP. Optional replacement:
   `Hence, at fixed order and unless P${}={}$NP, NP-hardness of subrank over $\mathbb F_q$, $\mathbb R$ or $\mathbb C$ requires thresholds growing with the input.`
