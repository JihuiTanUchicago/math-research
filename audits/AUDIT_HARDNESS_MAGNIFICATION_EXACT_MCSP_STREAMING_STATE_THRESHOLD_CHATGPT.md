# Audit of proofs/HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md

## Pass 1 (2026-12-14, run 227, second AI audit)
Audited file: blob f8b8cf8512, repository HEAD a5c2cf7 (last commit of the file: fe606f7). Scope: the whole file (69 lines), read line by line; Sections 2 to 5 rederived; Section 6 compared with the corrected Section 3 of proofs/HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md (only that paragraph of the round-33 note was read; the note itself is not audited, row 31). NOT checked: Section 1 (quotations of McKay-Murray-Williams and Cheraghchi-Hirahara-Myrisiotis-Yoshida; a fetch of the ECCC page was attempted and refused in the scheduled session) and the Lupanov bound (1+o(1)) 2^k/k, used as a classical theorem.

Findings by section:
- Section 1: not audited (literature). Internal arithmetic only: N poly(s) = N^(1+o(1)) at s = 2^sqrt(m) is correct.
- Section 2, bound (1): OK. In a trimmed circuit with j gates the depth-first traversal from the output discovers each of the other j - 1 gates through exactly one of the 2j ordered slots; the remaining j + 1 slots are references to an input, a constant or an already discovered gate, ceil(log(m+j+2)) bits each; 2j discovery bits and O(1) type bits per gate. The code is decodable by replaying the traversal (encoder and decoder implemented, test T1), so the number of functions with exactly j gates is at most 2^((j+1) ceil(log(m+j+2)) + O(j)). (2) follows since log(m+S+2) = (1+o(1)) log s.
- Section 3: OK. 2^k is between s/(2L^2) and s/L^2, t = Theta(L^3), 2^d < 2t, P = 2^(k+d) = Theta(s log s) = o(N), t 2^k = (1-o(1)) s log s; size t(1+o(1))2^k/k + O(2^d) <= s once eta dominates the Lupanov error and O(L^3/s). Distinct tuples give distinct functions; the table is P-periodic and a window of length >= P at a known position determines it. Remark: the o(1) terms are of order log log s/log s, so the capacity t 2^k/(s log s) is 0.46 at s = 2^64 and 0.97 at s = 2^2000 with a Lupanov error 3 log k/k (test T2); the statements are asymptotic only (MINOR 1).
- Section 4: OK. For each cut the splice map is injective on A x A, so at most |E_m(S)| ordered pairs have a splice of complexity <= S; at most N |E_m(S)| edges; alpha >= v^2/(v+2e) gives log|C| >= (2 - gamma - o(1)) s log s. The off-diagonal splices have complexity > S, slightly more than the NO condition >= S (MINOR 2: complexity <= S - 1 in the edge rule would suffice). Equality lower bound, the upper bound log|E_m(s)| + O(1) for every partition, and the two-flag protocol at the midpoint for S > 2s + 4 are correct; the transition window S = 2s + o(s) is left open, as the note says.
- Section 5: OK. Distinct configurations on C at every cut in [P, N-P]; width of an oblivious read-once branching program in lexicographic order; the representative automaton with |E_m(s)| + 1 states per cut (new representative = a function of the old one, the position and the new bit; test T4); the O(s log s + m) workspace algorithm. The limits stated (no time bound, no general branching program bound) are stated correctly.
- Section 6: OK as far as checked. In the corrected test (agreement with the majority H(x) at least 1/20 of the approximate count) a strong-majority list has true agreement >= 1/16 and (0.99/1.01)/16 > 1/20; a passing list has true agreement >= (0.99/1.01)/20 > 1/32; (31/32)^(64(L+1)) < 2^(-L). The unanimous version space is indeed a counterexample to the earlier 'disagree' predicate. The rest of the round-33 note was not read.

MINOR list: 1, 2 above. No GAP, no ERROR.

Tests: python3 audits/scripts/audit_streaming_state_pass1.py (5 s). Output:
T1 depth-first code: 540 random circuits (m in 2,3,5; j <= 12, with sharing): j-1 discoveries, length (j+1)W + 6j, decoded function equal
   (log2 s, bound / (s log s)) with m = (log2 s)^2: [(10, 1.616), (20, 1.3), (50, 1.12), (200, 1.03), (1000, 1.006)]
T2 Section 3: (log2 s, k, t, d, size/s with Lupanov error 3 log k/k and eta = 4 log k/k, t 2^k/(s log s), P/(s log s)):
    (64, 52, 119595, 17, 0.7462, 0.4562, 0.5)
    (100, 86, 987872, 20, 0.8583, 0.6029, 0.64)
    (400, 382, 91144921, 27, 0.9715, 0.8692, 1.28)
    (2000, 1978, 8112625704, 33, 0.9941, 0.9671, 1.024)
    (100000, 99966, 1716261430759323, 51, 0.9998, 0.999, 1.311)
   toy selector family: periodic with period 2^(k+d); every window of length P at a known position recovers the table
T3 splice injectivity for every cut in [P, N-P] (N = 32, P = 4, 16 tables): OK
   alpha(G) >= v^2/(v+2e): min-degree greedy on 300 random graphs: OK
   exponent (4): 2(1-o) - (gamma+o) >= 2 - gamma - 3o: OK
   midpoint splice = multiplexer on the top address bit: 2s + 4 gates
T4 Section 5: representative automaton (|E| + 1 states per cut) accepts exactly E: 200 random classes, all 256 inputs
all tests passed
Caveats: no circuit complexity is computed anywhere: the equality embedding was not run end to end even at toy size (it needs exact circuit complexities of all functions of 4 or 5 variables); T3 and T4 test the combinatorial steps with arbitrary classes in place of 'complexity <= s'. T2 uses an assumed explicit Lupanov error term.

Verdict: second AI audit: no gap found (Sections 2 to 6), conditional on the classical Lupanov bound; Section 1 (literature) not audited. Two MINOR, recorded in the auditor revision of the proof file.
