# Audit of proofs/HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md

## Pass 1 (2026-12-14, run 227, second AI audit)
Audited file: blob 8158e61c38, repository HEAD a501068 (last commit of the file: fe606f7; it already contains the round-35 correction of Section 3). Scope: the whole file (73 lines), read line by line; Sections 2, 3 and 4 rederived; Section 5 is a summary. NOT checked: Section 1 (quotations of Oliveira-Pich-Santhanam Theorem 1.4, Lemma 4.1, Corollary 4.3, Proposition 4.4; the 5m majority circuit), the 'round-32 partial-function synthesis lemma' (lower bound Omega(s log s), used only for the word 'optimal'), the standard facts on BPP^NP approximate counting with a fixed random tape and PH in P/poly under NP in P/poly. The gate accounting of Section 3 (universal evaluator, N^(1+3 beta) poly(m)) was checked for orders of magnitude only.

Findings by section:
- Section 2, Lemma: OK. If every address had disagreement < 1/16, then for l = smallest odd integer >= m the majority of l independent samples errs at a fixed address with probability <= (2 sqrt(p(1-p)))^l <= (sqrt(15)/8)^l < 2^(-m) (exact binomial tails checked for m < 400), so some list has majority equal to f everywhere; size l s + 5l <= (m+1) S/(10m) + 5(m+1) < S for large m, contradicting complexity >= S. Multisets and |V| = 1 are covered.
- Section 2, greedy: OK. Chosen address: true count <= approx/0.99 <= 1.01 (15/16)|V|/0.99 <= (31/32)|V|; (31/32)^64 < 1/2, so 2^L (31/32)^(64(L+1)) < 1. A YES input keeps its own circuit in every version space. T = O(L) = O(s log(m+s)) = O_beta(S).
- Section 3, list and batching: OK. The same union bound gives a list whose majority H equals every strong majority; H(x) != f(x) then implies that at least 1/16 of the version space disagrees with f(x); no mismatch means a circuit of size < S for f.
- Section 3, verification predicate (corrected in round 35): OK. A strong-majority list has agreement with H(x) >= 1/16 at every x (else the opposite bit is a strong majority), (0.99/1.01)/16 > 1/20; a passing list has true agreement >= (0.99/1.01)/20 > 1/32, and at a mismatch the agreeing survivors are exactly those eliminated. Quantifier count Pi_2 for the verification and Sigma_3 for prefix extension is correct given P^NP inside Sigma_2 and Pi_2.
- Section 4, sparse synthesis: OK. b = ceil(m/floor(log h)) blocks, all minterms of a block by a prefix tree in O(2^floor(log h)) <= O(h) gates, at most h terms of b - 1 ANDs, h - 1 ORs: O(m + h(1 + m/log h)).
- Section 4, counting: OK. log2 of the number of descriptions is (2 beta + o(1)) S m, log2 binom(N, d) >= d (m - log d) = (16(1 - beta) - o(1)) S m. The difference is positive for every beta < 8/9, so beta < 1/2 is not needed at this step (MINOR 1).
- Section 4, probes: OK. For fixed h positions of an ordered sample without replacement the probability to fall in T_j is (q)_h/(N)_h <= (q/N)^h; binom(d,h)(q/N)^h <= (e d q/(hN))^h <= 4^(-h); union over J <= 2^h. On the good event |D cap T_j| <= h - 1 and the indicator of D cap T_j is a YES table agreeing with f_D on T_j. q = Theta_beta(N/m) and J = 2^(Theta_beta(S/m)) follow.
- Section 4, consequences: OK. An oracle depending only on f|T_j that accepts every YES table accepts f_D; the zero table gives the same answers; the adaptive and randomized versions follow by fixing the all-accept transcript (the bound J must hold for the probes on that transcript, as stated).
- Section 5: summary, consistent with the above; the remark that a cardinality threshold of size O(N) separates sparse NO from the zero table is correct.

MINOR list: 1 above; 2. Section 1 leaves two conventions for NO (L(f) > S, or L(f) >= S); both work with the strict bound l s + 5l < S, and Section 4 produces L(f_D) > S, so nothing depends on the choice.

Tests: python3 audits/scripts/audit_antichecker_batching_pass1.py (1 s). Output:
T1 Chernoff: exact tail of Bin(l, 1/16) at l/2 <= (sqrt(15)/8)^l and N * tail < 1 for m < 400; (1.01/.99)(15/16) <= 31/32; (31/32)^64 < 1/2
   toy version spaces: dichotomy of the lemma and greedy anti-checker on 200 random instances
T2 agreement test: (.99/1.01)/16 > 1/20, (.99/1.01)/20 > 1/32; unanimous space refutes the old predicate; strong-majority lists found on 100 toy spaces, agreement >= 1/16 everywhere
T3 sparse synthesis: 300 random supports (m <= 10): function correct, gates <= m + 5hb; max gates/(m + h(1 + m/log h)) = 1.70
   hypergeometric tail <= binom(d,h)(q/N)^h <= (e d q/(hN))^h on 400 random parameters; <= 4^-h in the 21 cases with q <= hN/(4ed)
   counting: 16 (m - beta m - 5) - (2 beta m + 6) > m for beta in (0.1, 0.3, 0.49), m >= 200
all tests passed
Caveats: the toy version spaces are arbitrary sets of truth tables, not circuit classes; the dichotomy test of T1 uses the pointwise majority of V, which is weaker than the sampled majority of the lemma (the sampled statement is covered by the exact binomial computation). In T3 the gates of the sparse circuit are counted by formula and the function is evaluated from its definition; no gate list is simulated.

Verdict: second AI audit: no gap found (Sections 2 to 4), conditional on the cited OPS statements and on standard approximate counting, not opened. Two MINOR, recorded in the auditor revision of the proof file.
