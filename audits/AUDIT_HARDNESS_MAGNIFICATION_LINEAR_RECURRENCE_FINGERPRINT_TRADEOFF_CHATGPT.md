# Audit of proofs/HARDNESS_MAGNIFICATION_LINEAR_RECURRENCE_FINGERPRINT_TRADEOFF_CHATGPT.md

## Pass 1 (2026-12-14, run 228, second AI audit)
Audited file: blob 7fbcfb5501, repository HEAD 151380e (last commit of the file: 738043f). Scope: the whole file (73 lines, ChatGPT round 37), read line by line; Sections 1 to 4 rederived; Section 5 is a research decision. NOT checked: the Lupanov upper bound (1 + o(1)) 2^k/k (classical, used as a black box in Section 1); the counting bound D_s = (1 + o(1)) s log2 s of round 35 (proofs/HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md, audited in run 227); the round-36 note (proofs/HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md, 96 lines, never audited, row 31): only its field degree k = D_s + m + ceil(log2(2/epsilon)) + 2 was compared with the quotation here (consistent), and the root-bound collision estimate was rederived; the one-sentence 'version for polynomial summaries' of Section 3 (no proof in this file, refers to round 36); the cited papers.

Findings by section:
- Section 1, Lemma (contiguous easy subspace): OK given Lupanov. With L = log2 s, k = floor(L - 2 log2 L), Q = 2^k lies in (s/(2L^2), s/L^2], t = floor((1 - eta) s k/Q) = Theta(L^3), the t block functions cost t (1 + o(1)) Q/k <= (1 - eta)(1 + o(1)) s, the selection tree O(t) = o(s) and the guard O(m) = o(s) (s/m -> infinity), so eta -> 0 can be chosen with total <= s. The support is exactly the last tQ coordinates of the lexicographic order (last t blocks of the last P coordinates, P = 2^ceil(log2 t) Q < 2tQ = o(N)); D = tQ = (1 - o(1)) s log2 s. The convergence is slow: k/L = 0.5, 0.69, 0.81, 0.89 at L = 16, 32, 64, 128 (test T1).
- Section 2, Theorem: OK. z_N = z_const + sum_i T^(N-1-i) v x_i; if the first linear dependence among v, Tv, ... occurs at step r then all later powers stay in the span, so W is spanned by the columns of the last r coordinates, r = dim W <= min(b, N). Bits on the last r <= D coordinates and zero elsewhere form a YES table, so every reachable state is reached by a YES input and a decoder accepting all YES accepts everything. The averaged form with delta is immediate. The hypothesis b <= D is used only through r <= b.
- Section 2, matching constant: OK conditional on rounds 35, 36: lower b > D = (1 - o(1)) s log2 s, upper D_s + m + O(1) = (1 + o(1)) s log2 s since m = o(s).
- Section 2, periodic transitions: OK. With M the product over one period and u_l the p propagated input vectors, the reachable space is spanned by M^j u_l, and by Cayley-Hamilton the last min(b, N/p) blocks suffice; bp <= D gives the obstruction. A time-varying recurrence can fail (negative control in T2), as the note says.
- Section 3, bound (1): OK. l b <= N - e_S - 1 gives a common kernel of size >= 2^(N - l b) > |E_S|, hence a table of complexity > S (a NO) with the summaries of the zero table for the l chosen list positions; error >= l/R. epsilon < 1 forces R > floor((N - e_S - 1)/b), then R >= (1 - o(1)) N/(epsilon b). The nonuniform version and the support bound (u < l/epsilon implies the l largest weights exceed epsilon) are correct.
- Section 3, matching upper bound: OK conditional on D_s >= e_s. Collision with some YES for one alpha: <= |E_s| (N - 1)/2^b <= 2^(-lambda); at least ceil(eps R) bad among R independent: <= binom(R, ceil(eps R)) 2^(-lambda ceil(eps R)) <= 2^(R - lambda eps R) <= 2^(-lambda eps R/2) when lambda eps >= 2; with R >= 4(N + 1)/(lambda eps) the union over 2^N tables is < 1. Every non-YES table then has at most ceil(eps R) - 1 < eps R bad seeds. R = O_theta(N/(eps b)), log2 R = log2(N/b) + O(1), and at s = 2^sqrt(m): m - sqrt(m) - 0.5 log2 m + O(1).
- Section 4, bilinear obstruction: OK. B(a_i, a_j) = delta_ij a_i forces the nonzero a_i to be linearly independent (apply B(., a_j) to a relation), so at most b nonzero columns; conversely B can be defined on the independent columns and extended by zero. Confirmed exhaustively as an equivalence for all b x N matrices with b <= 3, N <= 5 (T4). Horner with alpha != 0 needs b >= N. The last paragraph (sparse NO against coordinate projections) is hedged and claims nothing.
- Section 5: no theorem.

MINOR list: 1. Section 2: the theorem is stated with b <= D; what the proof uses is r = dim W <= D (the note says so one sentence later), and no assumption r <= N is needed since W is spanned by N columns. 2. Section 3: the 'version for polynomial summaries' has no proof in this file; it should be read as a pointer to round 36, not as a result of this note. 3. Section 1: the leading constant is reached slowly (D/(s log2 s) is about k/L = 1 - 2 log2 L/L); not an error, the lemma is asymptotic.

Tests: python3 audits/scripts/audit_linear_recurrence_fingerprint_pass1.py (2 s). Output:
T1 L, k, t/L^3, D/(s log2 s), P/(tQ):
   16 8 0.5 0.5 1.0
   32 22 0.688 0.6875 1.455
   64 52 0.812 0.8125 1.231
   128 114 0.891 0.8906 1.123
   256 240 0.938 0.9375 1.067
   1024 1004 0.98 0.9805 1.02
   4096 4072 0.994 0.9941 1.006
   toy guarded multiplexer: table = arbitrary bits on the last tQ coordinates, zero elsewhere
T2 time-invariant: last r columns span the reachable space, 3000 random recurrences (incl. identity, nilpotent, v = 0)
   periodic (period p | N): last min(b, N/p) blocks span everything, 2000 random recurrences
   negative control (time-varying, b = 1): last coordinate spans nothing, reachable space has dimension 1
T3 bound (1): common kernel of l stacked maps contains a table outside E_S, 320 toy families
   Horner fingerprint over GF(64), N = 8: colliding alphas <= |E|(N-1) = 21 for every non-YES table; worst seen 20
   seed list: exact tail of Bin(R, 2^-lambda) at ceil(eps R) times 2^N < 1 for R = ceil(4(N+1)/(lambda eps)), 5 parameter sets
   support bound: u < l/eps implies the l largest weights exceed eps (uniform weights are the extremal case)
T4 bilinear obstruction: B exists iff the nonzero columns are linearly independent, all 5960 matrices (b <= 3, N <= 5)
all tests passed
Caveats: T1 takes eta = 0 and does not simulate Lupanov circuits (gate counts are not checked by machine, only the addressing of the guarded multiplexer); the Horner test is one field (GF(64), N = 8) with YES sets of three tables; T3 toy families use arbitrary sets in place of E_S.

Verdict: second AI audit: no gap found (Sections 1 to 4), conditional on Lupanov, on the round-35 counting bound and on the round-36 fingerprint statement. Three MINOR, recorded in the auditor revision of the proof file.
