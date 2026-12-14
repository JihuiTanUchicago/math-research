# Audit of proofs/CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF_CHATGPT.md

## Pass 1 (2026-12-14, run 225, second AI audit)
Audited file: blob 6eca5d88e8, repository HEAD 0d8f201. Scope: Sections 1 to 4 completely, read line by line, every step rederived; Section 5 (commentary) and the reference list not audited. Upstream results used as audited: affine host counting (CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md Sections 2, 3; row 26c-34h), R258 OR transfer (row 26c-27). External sources NOT opened: Stevens-de Zeeuw Corollary 14 (dichotomy: c0 k collinear points or c1 k^(8/7) lines), Blasiok-Meierhoefer Corollary 5.

Findings by section:
- Section 2, parameters: OK. q^2 = Theta(2^t) = Theta(n^tau) = o(m) for tau < 1/2, b tends to infinity; N >= theta q^2/2 >= 2^t once theta A^2/2 >= 1.
- Section 2, host at polynomial size (R = q, M = q^2 points, k = floor(q/2)): the counting was redone in this regime. Rich case: a clique not inside the rich line l has a point x outside l joined to at least c0 k points of l through distinct lines; Pr[Bin(q, theta) >= c0 q/2 - 1] = 2^(-Omega(q)) provided theta < c0/2 (MINOR 1: this is what 'small absolute theta' must mean); the union over at most M^3 choices is q^6 2^(-Omega(q)). A line carrying two points of a clique is retained and nonvertical. Non-rich case: free points determine pairwise distinct lines (the latest of four or three points would lie on a line of two earlier ones), so at least max(binom(j,2), c1 k^(8/7)) lines must be retained; candidates <= binom(k,j) M^j (k^2 q)^(k-j); max_j [j log M - (lambda/2) binom(j,2)] <= (log M)^2/lambda + (log M)/2 + lambda/16; the exponent is <= -(lambda/2) c1 k^(8/7) + O(log^2 M + k log(k q)), which tends to minus infinity faster than log k. No gap. CONDITIONAL on the cited dichotomy being valid for k-sets of F_q^2 with k = floor(q/2), q prime: here k is of order q, not polylogarithmic in q as in the earlier hosts, so the size condition of Corollary 14 (the note says k = o(q^(7/6))) is used in a new range. This is the point that needs a human with the paper.
- Section 2, blow-up: OK. No edge inside a group, so a k-clique uses k groups, pairwise on retained lines; its groups form a k-clique of the group graph, hence lie on one retained line; blocks are edge-disjoint because two lines share at most one group. The restricted function is OR of N copies of h on disjoint variables: this is the hypothesis of R258 (not of R257, whose blocks share at most one vertex). MINOR 2: R258 gives L_mon(h) - floor(log N), valid for every t <= floor(log N); 'L_mon(h) - t' should be read so (difference O(1) here).
- Section 3, lemma: OK. Pr[colourful] = (L)_k0 b^k0/(r)_k0 (placements of the k0 vertices into distinct slots are equally likely); >= (L)_k0/L^k0 >= k0!/k0^k0 >= e^(-k0); J = ceil(e^k0 (k0 ln r + 1)) samples leave a fixed set uncovered with probability <= exp(-k0 ln r - 1), so the union bound over at most r^k0 sets is < 1; size J S + J - 1.
- Section 3, restriction: OK. One padding vertex in each of k - k0 reserved groups; a k-clique contains at most k - k0 padding vertices and no isolated vertex, hence an active k0-clique; L = q - k + k0 >= k0.
- Section 3, parameters: OK. r >= r0 and x^(1/2-delta)/(log x)^2 eventually increasing give k0 <= r^(1/2-delta)/(log r)^2, the hypothesis of Corollary 5 as quoted in the earlier notes (R^(Omega(delta^2 k))); log J = O(k0 + log(k0 ln r)) is negligible against Omega_delta(k0 log r).
- Section 4: OK. r0 = Theta(m/q) = Theta(n^((1-tau)/2)); k0 = n^(min(tau/2, (1-tau)(1/2-delta)/2) - o(1)); outer padding as in the earlier rounds; the three comparisons of exponents are correct (new > max(1/4 - tau/2, 1/8) exactly on 1/4 < tau < 1/2).

MINOR list: 1. theta < c0/2 is needed in the rich-line estimate. 2. R258 (OR of disjoint copies) is the transfer actually used, with loss floor(log N).

Tests: python3 audits/scripts/audit_multipartite_blowup_pass1.py (0.2 s). Output:
T1 colour coding: Pr[colourful] = (L)_k0 b^k0/(r)_k0 >= (L)_k0/L^k0 >= k0!/k0^k0 >= e^-k0 on 13 exact cases; J = ceil(e^k0 (k0 ln r + 1)) partitions suffice (union bound) for k0 < 60
T2 padding inside a block: h restricted equals the k0-clique function of the active groups on 9820 graphs (five parameter sets, three exhaustive)
T3 blow-up over F_5 (b = 2, 50 vertices): 7 thinned hosts with the triangle property; blocks edge-disjoint; CLIQUE(k) = OR of the block functions for k = 3, 4 on 84 random graphs
T4: max_j [ j log M - (lambda/2) binom(j,2) ] <= (log M)^2/lambda + (log M)/2 + lambda/16: OK
T4: with c1 = 1, lambda = 4: the bound on the exponent of the non-rich count becomes negative from q = 2^44
T4: with c1 = 1, lambda = 20: the bound on the exponent of the non-rich count becomes negative from q = 2^4
T5 exponents: min(tau/2, (1-tau)/4) > max(1/4 - tau/2, 1/8) exactly for 1/4 < tau < 1/2; for tau <= 1/4 the disjoint-block exponent is at least as large
all tests passed
Caveats: T3 uses q = 5 and hosts selected by brute force for the triangle property (k = 3, not floor(q/2) = 2); it tests the blow-up logic only, not the probabilistic host theorem, which is asymptotic and was checked by hand. The T4 thresholds are illustrative (c1 is unknown). No simulation of the host at k = floor(q/2) was attempted.

Verdict: second AI audit: no gap found (Sections 1 to 4), CONDITIONAL on Stevens-de Zeeuw Corollary 14 in the range k of order q and on Blasiok-Meierhoefer Corollary 5 (neither opened). Two MINOR, recorded in the auditor revision of the proof file.
