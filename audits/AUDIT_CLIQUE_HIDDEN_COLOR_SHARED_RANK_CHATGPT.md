# Audit of proofs/CLIQUE_HIDDEN_COLOR_SHARED_RANK_CHATGPT.md

## Pass 1 (2026-12-14, run 224, second AI audit)
Audited file: blob 391adaa3ac, repository HEAD 23a437d. Scope: Sections 1 to 5 completely, read line by line and rederived; Section 6 (status, literature) not audited. Upstream notes used as audited: nested cuts and alternating decomposition (rows 26c-34c, 26c-34f), fractional dual (26c-34g), graphic rank (26c-34m).

Findings by section:
- Section 1 (shared inversion): OK. C_j increases with x because H_j is anti-monotone; sum of ranks = L - r, so [r >= a] is the De Morgan dual of a threshold of monotone bits in the missing-edge variables. Fibre identity: if u, v are connected in H_j the added edge changes nothing (r^{+} = a); otherwise C_j drops by exactly one (r^{+} = a - 1). r^{j,+uv} is again a potential of the same kind. Alternating sum: at r = a, B_i = 1 for i < a, B_a = H_a, B_i = 0 for i > a; sum of A_i (i >= 1) is a. NOT count ceil(log2(L+1)) from the nested-cut theorem with L + 1 fibres.
- MINOR: the extra input [C_j >= k] of F_j (monotone in x) is outside the literal input list of the theorem; harmless.
- Section 2: OK. F_j = 0 gives a partition into at most k-1 independent sets. Lambda_s(F) <= L. Distributional inequality: L+1 terms B_i against alpha, L terms A_i against beta. Signed bound: <mu,F> <= L by weak duality; <mu,CLIQUE> = <mu,F> - mu(U) <= L + mu_-(U), U = {CLIQUE = 0, F = 1}.
- Section 3: OK. Some class has two vertices since m >= k; P contains a k-clique; uniformity of the added edge from invariance and transitivity on pairs; H_1 = complement gives components = classes on N. beta = 0 from N <= P; alpha >= 1/m from 1 <= m alpha. Complete multipartite graphs: with at most k-1 parts F_1 = 0, with at least k parts CLIQUE = 1; so none lies in U.
- Section 4: OK. Means and gap recomputed; independence over w (disjoint edge pairs); V bounds both variances; Bernstein with summands in [0,1]: a^2/(2(V + a/3)) >= Delta^2/(32(V + Delta)) at a = Delta/4. Low noise: V <= 2b, Delta_b >= b/4 - 1 >= b/8 for b >= 8; exponent >= b/6144. Constant q: exponent of order b^2 (1-q)^4/m. MINOR as in the revision.
- Section 5: OK. Delta_b >= b d0^2 - 2 d0 >= D when b d0 >= 4; the window has length Delta_b/2 >= 2h (or >= 1 when h = 1 and b d0^2 >= 4), hence contains a multiple of h; l = O(c/d0^2 + 1). Dyadic family: t = least power of two above max satisfies max < t <= 2(max+1) <= min_same <= m - 2.

Tests: python3 audits/scripts/audit_hidden_color_dimcount3_pass1.py (4 s), part A. Output:
A1 m=5 k=3 features=complement, cnn>=1: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on 1024 graphs; L=8; F rejects 16 of 388 negatives
A1 m=5 k=4 features=cnn>=1, cnn>=2: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on 1024 graphs; L=8; F rejects 46 of 958 negatives
A1 m=5 k=3 features=complement: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on 1024 graphs; L=4; F rejects 16 of 388 negatives
A3 m=5 k=3: 15 partitions (uniform law); added edge uniform (1/10 each); F_1(N)=0, F_1(P)=1 always; sum_i (E_P B_i - E_N B_i) = 7/6 >= 1; max_i = 1 >= 1/m = 1/5
A1 m=5 k=4 features=complement: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on 1024 graphs; L=4; F rejects 41 of 958 negatives
A3 m=5 k=4: 25 partitions (uniform law); added edge uniform (1/10 each); F_1(N)=0, F_1(P)=1 always; sum_i (E_P B_i - E_N B_i) = 8/5 >= 1; max_i = 1 >= 1/m = 1/5
A1 m=6 k=3 features=complement: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on 32768 graphs; L=5; F rejects 32 of 5789 negatives
A3 m=6 k=3: 31 partitions (uniform law); added edge uniform (1/15 each); F_1(N)=0, F_1(P)=1 always; sum_i (E_P B_i - E_N B_i) = 232/217 >= 1; max_i = 1 >= 1/m = 1/6
A4 formulas: mu_in - mu_out = Delta_b, variances <= V, Bernstein constant, deviation >= Delta_b/4 at the nearest integer threshold, low-noise bounds: OK on the grid b<40, c<8, q in {0,...,19}/20
A4 experiment c=3 b=40 q=0.2 t=29: exact recovery in 2 of 20 trials (Delta_b=24.0; stated bound on failure 1.93e+04, vacuous when > 1)
A4 experiment c=4 b=30 q=0.3 t=29: exact recovery in 0 of 20 trials (Delta_b=13.3; stated bound on failure 2.53e+04, vacuous when > 1)
A4 experiment c=2 b=100 q=0.1 t=54: exact recovery in 20 of 20 trials (Delta_b=88.3; stated bound on failure 6.78e+03, vacuous when > 1)
A5 grid: for b*d0 >= 4 and b*d0^2 >= 4 always Delta_b >= D and a positive multiple of h <= m lies in the window (66864 cases tested; 1231 failures outside this range, as expected for small b)
A5 dyadic family: least power of two above the cross maximum is <= 2(max+1) <= same-class minimum: OK for max < 300
Caveats: A1 is exhaustive only for m = 5 (and m = 6 with one feature graph); polynomial size bounds are checked by hand only. The A4 experiments are outside the range where the stated probability bound is below 1; they show that exact recovery is an asymptotic statement (2 of 20 and 0 of 20 at m = 120), not a contradiction.

Verdict: second AI audit: no gap found (Sections 1 to 5). Four MINOR, recorded in the auditor revision of the proof file.
