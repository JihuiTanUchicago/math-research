# Audit of proofs/CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md

## Pass 1 (2026-12-14, run 225, second AI audit)
Audited file: blob c20217fba6, repository HEAD 0d8f201. Scope: Sections 1 to 5 completely, read line by line and every step rederived; Section 6 (status, literature paragraph) not audited. Upstream definitions used as audited: Lambda_s, its LP dual and d_s (round 3, row 26c-34g). External inputs NOT opened: the statement that the classical pair of Blasiok-Meierhoefer (uniform bare k-clique against G(R,p)) has small one-sided discrepancy d_s(P,N) <= eps (the hypothesis of Section 1; see (A1) to (A3) of row 26c-34k); Turan's theorem and Hoeffding's inequality (standard).

Findings by section:
- Section 1: OK. Conditionally on phi with U_phi <= b, F o phi is a monotone function of at most b of the r inputs (phi uses no negation); its minterm DNF has at most binom(b, b/2) terms, hence fewer than b 2^b gates (if F o phi = 0 the difference is 0 <= eps since d_s >= 0). Averaging gives Delta <= eps Pr[U <= b] + Pr[U > b]. D = E_phi sum over copied outputs of (E_N x_j - E_P x_j) >= a E[V], and V >= U >= b+1 on {U > b}. The consequence needs eps < 1 (MINOR 1). b = floor(log s - 2 log log s) satisfies b 2^b <= s/log s <= s. Weighted sums: <nu,F> <= 0 and -<nu,W> >= 0 for nu a nonnegative sum of delta_x - delta_y with x <= y; Delta_i - eps >= Delta_i (1 - eps/Delta_0); -<mu,W> = sum of the n coordinate tests <= n. Hence <mu,F> <= n(1-eps)/(a(b+1)(1-eps/Delta_0)).
- Section 2: OK. D = a z exactly; expected number of missing edges of N OR M is (1-p) z; a K_k-free graph misses at least r - ex(R,K_k) >= R^2/(2(k-1)) - R/2 edges (checked against exact Turan numbers for R < 60). MINOR 2: the last sentence, Omega(R^2/log R), needs a bounded below and alpha = Omega(log R) in addition to alpha = Theta(k), k = o(R); both hold in the regime of rounds 5 and 6 (alpha = L^(1+eta), R = L^(2+3 eta)), but not for bounded alpha (for alpha = k = 4, R = 10^6 the ratio to R^2/log R is 1e-4 and tends to 0).
- Section 3: OK. u is nondecreasing (nested prefixes of a random permutation). Psi = 1 - T_w + H lies in [0,1], equals 1 below w and u(W) from w on. For P_i the hypothesis 'supported on F = 1' is used exactly once (F = Psi = 1 below w); for N_i exchangeability gives E F = E u(W). <mu,1> = 0 because every P_i - N_i has mass zero. -<mu,T_w> = sum c_i (1 - l_i) = C - sum c_i l_i. The violated-threshold statement uses no feasibility at all: lambda <= 2E + <mu,H>, and H is a combination of T_0, ..., T_r of mass <= 1 with <mu,T_0> = 0.
- Section 4: OK. P_theta is supported on graphs with a k-clique; N_theta = G(R, p + (1-p) theta). With w = ceil((1+theta_max) r/2) both deviations are ((1-theta_max)/2 - o(1)) r, uniformly in theta <= theta_max. The example: C = 0, objective E_{N_theta} F - E_{N_0} F; a correction gamma(delta_1 - delta_0) needs gamma >= max_j <mu,T_j> >= lambda - 2E and costs gamma in the objective. Corollary for fully exchangeable mu: <mu,F> = <mu,u(W)> and u(W) is a nonnegative combination of T_0, ..., T_r (MINOR 3: 'convex combination' is exact only when F is nonconstant, u(0) = 0, u(r) = 1; in general the mass is u(r) <= 1 and T_0 = 1 may occur; the conclusion <mu,F> <= 0 is unaffected because the constant 1 is a test).
- Section 5: OK. H = T u is a [0,1]-valued monotone function of the weight vector; its superlevel sets are upsets of a product of chains with at most Q minimal elements (in fact an antichain, much smaller); the proof of Section 3 goes through with T in place of T_w (P_i: F = Psi = 1 on T = 0; N_i: Psi = u on T = 1). MINOR 4: the first bound 1 + E uses T as a test, so T must be nonzero or the constraint must be read as trivially true for T = 0.

MINOR list (none changes a conclusion): 1. eps < 1 in the displayed consequence of Section 1. 2. the Omega(R^2/log R) sentence of Section 2 needs alpha = Omega(log R). 3. 'convex combination' in the corollary of Section 4. 4. T = 0 in Section 5.

Tests: python3 audits/scripts/audit_noise_signed_exchangeability_pass1.py (5 s, exact rational arithmetic). Output:
S1 size: b=1: largest minterm DNF has 0 gates <= b 2^b = 2
S1 size: b=2: largest minterm DNF has 1 gates <= b 2^b = 8
S1 size: b=3: largest minterm DNF has 5 gates <= b 2^b = 24
S1 size: b=4: largest minterm DNF has 11 gates <= b 2^b = 64
S1: Delta <= eps + (1-eps) Pr[U>b], D >= a E[V] >= a(b+1) Pr[U>b] and the consequence: OK on 900 exact cases (r = n = 4, b = 1, 2, 3, dependent maps)
S2: r - ex(R,K_k) >= R^2/(2(k-1)) - R/2 for all 2 <= k <= R < 60 (Turan numbers computed exactly)
S2: D = a z, E missing = (1-p) z, Turan step and final bound: OK on 40 exact cases (R = 5, k = 3, correlated masks)
S2 regime L=50: alpha=61 k=976 R=4496 p=0.7555 a=0.7084 bound/(R^2/log R)=0.0049
S2 regime L=200: alpha=261 k=4176 R=88556 p=0.9161 a=0.9139 bound/(R^2/log R)=0.0071
S2 regime L=1000: alpha=1413 k=22608 R=2818383 p=0.9792 a=0.9791 bound/(R^2/log R)=0.0077
S2 outside the regime (R=1e6, alpha=k=4): bound/(R^2/log R) = 1.15e-04 (small: alpha = Omega(log R) is needed)
S3 (r = 5, one group): key inequality |<mu,F> + <mu,T> - <mu,H>| <= E, -<mu,T> = sum c_i (1 - l_i), level decomposition with threshold DNFs (largest antichain 1 <= Q = 6), bounds 1 + E and 2E, violated test when lambda > 2E (0 cases): OK on 710 exact signed combinations
S3 separated (r = 6, zero-sum coefficients): lambda > 2E in 66 cases, each with a weight threshold of integral >= lambda - 2E; 406 cases with E = 0, objective after the extremal correction <= 0
S5 (r = 6, groups 3 + 3): ... (largest antichain 4 <= Q = 16) ...: OK on 442 exact signed combinations
S5 (r = 5, groups 2 + 2 + 1): ... (largest antichain 5 <= Q = 18) ...: OK on 434 exact signed combinations
S4: R=40 k=6 p=0.97 theta_max=0.5: r=780, cutoff w=585; exact leakage <= 1.018e-43 for theta in [0, theta_max] (Hoeffding bound respected at each theta)
all tests passed
Caveats: in the S1 test eps is the exact maximum over monotone functions of at most b of the 4 inputs (the only tests the proof uses), not d_s for a circuit class; the tests are on cubes of dimension 4 to 6 and R = 5; in the S5 runs the case lambda > 2E did not occur (it is covered for one group by 'S3 separated'). The asymptotic statements were checked by hand only.

Verdict: second AI audit: no gap found (Sections 1 to 5). Four MINOR, recorded in the auditor revision of the proof file. The application to the classical pair is conditional on its small one-sided discrepancy (Blasiok-Meierhoefer, not opened).
