# Audit of proofs/MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md

## Pass 1 (2026-12-14, run 226, second AI audit)
Audited file: blob 341ff189b5, repository HEAD 61c525d. Scope: Sections 1 to 4 completely, read line by line, every step rederived. The note presents itself as a reproof with explicit accounting of Kardes, arXiv:2612.00464v1, Theorem 5.2 and Lemma 5.1; that paper was NOT opened, so the attribution and the agreement of the statements were not checked. The proof in the note is self-contained and needs no external statement.

Findings by section:
- Section 1, statement: OK. n > 2^c gives t = ceil(log2 n) - c >= 1 and K = ceil(n/2^c) <= 2^t.
- Section 2, wrapper: OK. F = Thr_(b+1) OR (Thr_a AND f) equals F_(a,b) and is monotone; size s + 2(n+1)^2 + 2 with the prefix recurrence for all thresholds; dual rail at most doubles it, giving B = 2s + 4(n+1)^2 + 4 (a NOT gate becomes a swap of the two rails).
- Section 2, pseudo-complement: OK. h_i(y) = F(0,y) OR [|y| >= b] is monotone, and F(0,y) <= h_i(y) <= F(1,y) because (1,y) has weight >= b + 1 when |y| >= b. If F(x) = 0, every substituted port is at most the true negative literal (x_i = 1: h_i <= F(1,y) = F(x) = 0), so the monotone dual-rail DAG outputs at most F(x) = 0; if F(x) = 1, every substituted port is at least the true one (x_i = 0: h_i >= F(0,y) = 1), so the output is 1.
- Section 2, recursion: OK. h_i is 0 below weight a, f(0,y) on a <= |y| <= b - 1 and 1 from b on, that is the strip (a, b - 1) of f|_(x_i = 0) on m - 1 bits (b - 1 <= m - 1), and Thr_a(y) when d = 1. With size(0) <= 2(n+1)^2 <= B and size(d) <= B + n size(d-1) the bound B sum_(j<=d) n^j follows; restrictions do not increase s.
- Section 3, assembly: OK. With a_1 = 1 and a_(K+1) = n + 1: on block j0 the terms j < j0 are killed by the complemented boundary, the terms j > j0 by H_j = 0, and the term j0 equals f; weight 0 gives 0 = f(0^n). The K - 1 boundaries are nested.
- Section 3, nested inverter: OK. If z_m = 0 then b0 = 1, the high side is 0 and w_i = z_i; if z_m = 1 then b0 = 0, the low side is 1 and w_i = z_(m+i); the two recovery formulas are correct in both cases; one inverter of half length is shared. Gates 4(m-1) + 1 per level, total < 4 * 2^ell <= 8K; exactly ell = ceil(log2 K) <= t NOT gates. The strips are monotone, so the whole circuit has at most t NOT gates, and its size is at most K B sum_(j<=D) n^j + 2(n+1)^2 + 8K + 2K = C(n, c, s).
- Section 4: OK. L(f) <= L_(<=t)(f) <= C(n, c, L(f)) = n^(O_c(1)) (L(f) + 1); the three formulations (i) to (iii) are the same statement about a polynomial bound; a bounded deficit c(n) <= c is covered by monotonicity in the budget. The remarks on NP and P/poly are standard and correctly hedged (the hypothesis is NP not in P/poly, not P != NP). The window c(n) tending to infinity is correctly left open: the compiler costs n^(2^c).

MINOR list: none. (Reading note: the 'B' of Section 1 is a size parameter, unrelated to milestone B.)

Tests: python3 audits/scripts/audit_bprime_constant_deficit_pass1.py (0.8 s). Output:
T1 Section 2: pseudo-complement substitution in a dual-rail circuit with NOT gates reproduces F_(a,b) on 734 (f, a, b) triples, n <= 6; sandwich and the identity h_i = strip of width d-1 verified; negative control fails as expected; gate recurrence OK
T2 Section 3: nested inverter correct on all nested inputs of length 2^ell - 1, ell <= 8; exactly ell NOT gates; gates = sum of 4(m-1)+1 < 4 * 2^ell
T3 Section 3: end-to-end compiler (strips + nested inverter) reproduces f on 28 random monotone functions, 3 <= n <= 7, c = 1, 2, with ell <= t NOT gates; K <= 2^t and inverter < 8K for n < 5000, c <= 5; C(n,c,s) <= 40 n^(2^c+3) (s+1) on the sampled values
all tests passed
Caveats: the circuits with NOT gates used in T1, T3 are Shannon expansions of random monotone functions (one circuit shape); the test evaluates the compiled circuit semantically and does not build a gate list, so the size formula is checked through its recurrences only.

Verdict: second AI audit: no gap found (Sections 1 to 4). Attribution to Kardes Theorem 5.2 not checked (paper not opened).
