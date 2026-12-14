# Audit of proofs/HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md

## Pass 1 (2026-12-14, run 229, second AI audit)
Audited file: blob db0049d0ac, repository HEAD 7c14aa7 (last commit of the file: 5c1ca05). Scope: the whole file (96 lines, ChatGPT round 36), read line by line; Sections 2 to 6 rederived; Section 1 is literature and Section 7 a research decision. NOT checked: the quotations of MMW, CHMY and the two Li preprints in Section 1 (web fetch refused in run 227, not retried); the round-35 counting bound for e_S (audited in run 227, row 31c); the round-33 sparse synthesis lemma (file ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION, Section 4, audited in run 227, row 31d; used as a black box in Section 5); the claim that parity-SAT of circuits is ParityP-complete (standard); the one-work-tape time accounting of Sections 4 and 6 beyond a reading (no Turing machine was simulated).

Findings by section:
- Section 2, minimum weight lemma: OK. With x_N in a monomial of top degree, q = x_N q_1 + q_0 with q_1 nonzero of degree exactly d - 1 in N - 1 variables; each of the >= 2^(N-d) points with q_1 = 1 gives exactly one point of the support of q. Exhaustive for N = 4 (T1).
- Section 2, bound (1): OK. The fiber of c = Psi(y) is the support of F_c, has degree <= sum deg p_i, contains y, and lies in the set accepted by D, hence in the non-NO set {L <= S - 1}, a subset of E_S. Constant outputs contribute a factor 1. The three consequences (affine synopses, b d >= N - e_S, deterministic adaptive polynomial queries along one accepting transcript) follow; in the adaptive case the fiber of the transcript is exactly the set of inputs following it, because the queries are functions of the earlier answers. The warning about randomized transcripts is correct. Tested on 5220 fibers of random maps, equality attained 1611 times (T2).
- Section 3, degree <= M + 1: OK. In the multilinear polynomial in the raw inputs and the formal z_i, substituting z_i by a product of two affine forms raises the degree by at most one, because z_i occurs to the first power. The B2 normal form f = (x + c)(y + b) + bc + d for the 8 non-affine gates is verified for all 16 gates (T3).
- Section 3, (2), (3), (4): OK. (2): b - 1 extra ANDs give a circuit for F_c with M + b - 1 ANDs. (3): M + 1 >= N - e_S. (4): the frozen circuit has M non-affine gates, the conjunction has sum b_j + 1 inputs, hence sum b_j more ANDs and degree <= M + sum b_j + 1; the support is inside the accepted set of the original circuit by induction over the oracle gates in topological order. Simulated directly on 1930 transcripts of random oracle circuits (T4).
- Section 4, fingerprint: OK. H_alpha(x) - H_alpha(y) is a nonzero polynomial in alpha of degree <= N - 1; the false accept probability of any table outside E_s is at most |E_s|(N - 1)/2^k <= eps/8 with the stated k (the note claims eps/2: slack). The setup failure is at most eps/2 with 2k ln(2/eps) samples, so the total one-sided error is below eps. Exact collision counts over GF(64), N = 8, all pairs: maximum 7 = N - 1 (T5).
- Section 4, NP^ParityP: OK. Addition in F_(2^k) is coordinatewise XOR, so bit j of H_alpha(TT(C)) is the parity over addresses i of C(i) AND bit_j(alpha^(N-1-i)); the exponent has m bits. k parity queries after guessing C; s is given in unary. The alpha = 1 remark is correct (coordinate 0 is the parity of the number of satisfying assignments) and is correctly limited to the verifier with a supplied circuit. The averaging remark (one alpha for fixed distributions P, Q) is correct.
- Section 5: OK conditional on the round-33 lemma. A rank-r map has r independent columns spanning the image, so every image vector has a preimage of weight <= r <= h, which is a table of size <= s; a decoder accepting all YES accepts the whole image. One-sided error with probability 1 on a finite cube gives 'almost every seed accepts all YES', hence Pr[reject x] <= Pr[rank > h]. Tested on 300 random maps (T6). See MINOR 1 for the hypothesis.
- Section 6: OK. If a in [P, N - P] the suffix of g covers every residue mod P, so the splice repeats its first block only if g = f. Exhaustive for four pairs (N, P), 46904 splices; outside the cut range 9376 splices do pass the test, so the range is needed (T7). The O(N + P) one-tape procedure is plausible as described (not simulated); P must be known, as the note says.

MINOR list:
1. Section 5: the sentence 'With s/m -> infinity and log s -> infinity' is not a sufficient hypothesis for 'log h = (1 - o(1)) log s' or even for the bound <= s: for s = m log2 m one gets h = c log2(m) log2(s) and h m/log2 h = c s log2 s/log2 h, with log2 s/log2 h unbounded (T6 control). What is needed is log m = o(log s), or at least log h = Omega(log s); it holds at s = ceil(2^sqrt(m)), the only place where the note uses it (log2 h/log2 s = 0.67, 0.87, 0.99 at m = 100, 1600, 10^6).
2. Section 4: 'at least 2^k/(2k) for all sufficiently large k' holds for every k >= 1 (checked by the Moebius formula for k <= 200); 'modular squaring and polynomial gcd' means Rabin's test, which also needs the prime divisors of k (trivial); the test was implemented and compared with brute force for degree <= 10.
3. Section 4: 'O(k + m + s) = O(k)' uses k >= D_s >= log2 |E_s| = Omega(s), true because all functions of floor(log2 s) variables have size <= s for large s (Lupanov), but not stated.
4. Interface with round 37 (row 31e, MINOR 2 there): the 'version for polynomial summaries' quoted in round 37 Section 3 is not stated in this note; it does follow from (1) applied to the stacked l summaries (total degree < N - e_S gives a NO table in the fiber of the zero table). No such sentence exists here, so round 37 should be read as deriving it.
5. Section 2: the remark 'use the sharper |E_(S-1)|' is the exact statement (non-NO means L <= S - 1); (1) as displayed is the weaker form.

Tests: python3 audits/scripts/audit_terminal_fingerprint_pass1.py (5 s). Output:
T1 weight >= 2^(N-deg) for all 65535 nonzero functions on 4 bits
T2 (1): 5220 fibers of 1500 random maps satisfy |fiber| >= 2^(N - sum deg); equality in 1611
T3 B2 normal form (16 gates); degree <= M + 1 on 1500 random B2 DAGs (M up to 12); (2) fibers >= 2^(N-M-b)
T4 (4): 1930 frozen-transcript indicators: support inside the accepted set, size >= 2^(N - M - sum b_j - 1)
T5 Rabin test = brute force for all monic polynomials of degree <= 10; #irreducibles >= 2^k/(2k) for ALL 1 <= k <= 200
   GF(64), N = 8: Horner = sum x_i alpha^(N-1-i); coordinate bits are parities; max collisions over all pairs = 7 <= N - 1
   one-sided test with arbitrary YES sets E: exact false-accept count <= |E|(N-1) for every non-member (worst ratio 1.00); members always pass
   k = D_s + m + ceil(log2(2/eps)) + 2 gives false accept <= eps/8; 2k ln(2/eps) samples give setup failure <= eps/2
T6 300 random linear maps (N <= 10): every image vector has a preimage of Hamming weight <= rank
   h = c s log2(s)/m at s = 2^sqrt(m): log2(h)/log2(s) (c = 1): [0.668, 0.784, 0.867, 0.934, 0.99]
   control s = m log2 m, m = 2^20: h m/log2 h = 2.7 c s (unbounded: s/m -> infinity alone is not enough)
   control s = m log2 m, m = 2^1000: h m/log2 h = 50.6 c s (unbounded: s/m -> infinity alone is not enough)
   control s = m log2 m, m = 2^1000000: h m/log2 h = 25086.3 c s (unbounded: s/m -> infinity alone is not enough)
T7 46904 splices at cuts in [P, N-P] of distinct period-P tables: none repeats its first block; outside the range 9376 splices do (range needed)
all tests passed
Caveats: the fingerprint tests use arbitrary small sets in place of E_s (no real circuit complexities were computed); one field (GF(64)); the oracle circuits of T4 are random with arity <= 3; no one-tape machine was simulated.

Verdict: second AI audit: no gap found (Sections 2 to 6), conditional on the round-33 sparse synthesis lemma and the round-35 counting bound. Five MINOR, recorded in the auditor revision of the proof file.
