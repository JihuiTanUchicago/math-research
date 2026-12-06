# Average-case negation-limited lower bounds (queue item 54)

## 1. Lemma AV (round 1134): exponential-loss transfers stop at (1/2) log n
Setting. A transfer theorem of loss c^t (c > 1) says: if a monotone f is (1/2 + delta)-hard for monotone circuits of
size s and depth d under a distribution D (no such circuit agrees with f on more than a 1/2 + delta fraction), then f is
(1/2 + c^t delta)-hard for circuits of the same size and depth with t NOT gates. Rossman's transfer (Holley coupling,
product distributions, balanced f) has c^t replaced by 2^(t+1) - 1.
Lemma AV. Under the uniform distribution no transfer of loss c^t can certify hardness (agreement < 1) for
t >= (1/2 + o(1)) log2 n / log2 c, for any monotone f.
Proof. By O'Donnell-Wimmer (FOCS 2009, as cited by Rossman) every monotone f has agreement 1/2 + Omega(log n / sqrt n)
with some function in mNC1, so the best possible delta for size poly(n) and depth O(log n) is Omega(log n / sqrt n); the
transferred bound 1/2 + c^t delta is >= 1 as soon as c^t >= sqrt n / O(log n), i.e. t >= (1/2) log2 n / log2 c - O(log log n / log c). []
So Rossman's (1/2 - eps) log n is the limit of exponential-loss transfers (c = 2), and going beyond needs a transfer with
loss c^t for c -> 1, i.e. subexponential in t, or a non-transfer argument. Lemma D0 (worst case) has no loss at all, which
motivates looking for an average-case analogue.
## 2. Obstacle for an average-case Lemma D0 (round 1134)
Lemma D0 case A uses B(h, 0) = 1 and monotonicity to get B(h, y) = 1 for ALL y; under a product distribution the zero
assignment of the other half has exponentially small probability, and replacing 0 by a typical zero-of-g assignment z
loses monotonicity (B(h, y) >= B(h, z) only for y >= z). Case B fixes the other half to 0, again an exponentially
unlikely event, so errors measured under D cannot be controlled after conditioning. Any average-case version must
replace the all-zero point by a distributional statement (e.g. a p-biased random restriction that keeps g's hardness on
the free half and sends the other half to "0 with high probability" for g), which is the task of the next rounds.
Bearing: direct (route definition and a barrier for the existing method).

## 3. Round 1135: the distribution is the lever (Lemmas AV2, AV3; C1135)

Lemma AV2 (Rossman's transfer read as a negation count). Let mu be a product distribution and f monotone and balanced
under mu. If every monotone circuit of size s and depth d agrees with f on at most a 1/2 + delta fraction, then by
Rossman's lemma every circuit of size s and depth d with t NOT gates agrees on at most 1/2 + (2^(t+1) - 1) delta, which is
< 1 for t <= log2(1/delta) - 2. So average-case hardness against t = log2(1/delta) - O(1) NOT gates follows from monotone
correlation delta under ANY product distribution; Lemma AV only caps delta >= Omega(log n / sqrt n) under the UNIFORM
distribution (O'Donnell-Wimmer), whence Rossman's (1/2 - eps) log n.
Lemma AV3 (universal cap under product distributions). For every product distribution mu with marginals p_i in (0,1) and
every monotone f, sum_i Cov_mu(f, x_i) >= Var_mu(f) * min_i ... precisely: by the Efron-Stein/Poincare inequality for
product measures, Var(f) <= sum_i E[Var_i(f)], and for monotone Boolean f, E[Var_i(f)] = p_i (1 - p_i) Inf_i(f) and
Cov(f, x_i) = p_i (1 - p_i) Inf_i(f), so sum_i Cov(f, x_i) >= Var(f). For balanced f some i has
Cov(f, x_i) >= 1/(4n). Hence (with a monotone balancing of x_i, e.g. h = x_i OR T or x_i AND T with T a monotone
function of the remaining variables chosen to make h balanced, which changes the covariance by a controllable amount)
delta >= Omega(1/n) up to the balancing correction: no product distribution can push the transfer beyond
t = log2 n + O(1), consistent with Fischer's log2(n + 1). The window between Rossman's (1/2) log2 n and log2 n is open.
Open problem C1135. Find a monotone f in NP, balanced under some product distribution mu (biased marginals allowed),
whose correlation with monotone NC1 (or monotone circuits of size poly(n)) under mu is n^(-1 + o(1)) (or any
n^(-c), c > 1/2). By Lemma AV2 this gives average-case NC1 lower bounds against (c - o(1)) log2 n NOT gates, beyond
Rossman's 1/2. Heuristic support: under strongly biased product measures and f = OR_N o g with each copy rarely 1
(P[g = 1] ~ ln 2 / N), a small monotone circuit approximates f only through detecting g = 1 events with false-positive
rate <= 1/N; if g has superpolynomially many minterms each carrying a 1/#minterms share of the mass, any poly-size
monotone DNF-like detector covers a poly/#minterms fraction, suggesting tiny correlation; the single-variable cap of
AV3 then becomes the binding constraint, not O'Donnell-Wimmer.
Bearing: direct (reformulates the average-case negation frontier as a monotone correlation problem under biased
product measures, with caps 1/2 (uniform, AV) and 1 (any product measure, AV3)).
## Auditor revision (2026-12-06, second AI audit, run 63)

Scope: Sections 1, 2 (round 1134; blob 05f20e47f3, commit b61a7a1). Second AI audit: no gap found in Lemma AV given the
cited theorem (O'Donnell-Wimmer, not read by the auditor; used in the form: every monotone f on n variables agrees on
a 1/2 + Omega(log n / sqrt n) fraction of inputs with a constant or with a monotone majority on a subset of the
variables). No statement was changed. Notes.
1. MINOR (hypothesis). The lemma is about classes that contain the constants and the monotone majorities, for instance
   size poly(n) and depth O(log n) (Valiant's monotone formulas for majority), as the proof says; the statement should
   carry this. For a smaller class (size s, depth d below what majority needs) the best delta can be smaller and the
   count changes: with constants and single variables only, the guaranteed agreement is 1/2 + Omega(log n / n)
   (Kahn-Kalai-Linial), which caps exponential-loss transfers at about log2 n / log2 c instead of half of it.
2. The arithmetic: 1/2 + c^t delta >= 1 iff c^t >= 1/(2 delta) = O(sqrt n / log n), i.e.
   t >= ((1/2) log2 n - log2 log2 n + O(1)) / log2 c. As stated.
3. "Rossman's transfer has loss 2^(t+1) - 1" and "Rossman's (1/2 - eps) log n" are quoted; not checked.
4. Section 2 describes an obstacle and makes no claim to audit; its reading of Lemma D0 (cases A and B fix the other
   half to the all-zero assignment) agrees with proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 9 as audited in run 62.

## 4. Round 1136: the balancing gap closed (Lemma AV4) and the amplification picture

Lemma AV4. Let mu be a product measure, f monotone with E_mu f = 1/2, and h any Boolean function. Then
P_mu[f = h] = 1/2 + 2 Cov_mu(f, h). In particular, with h = x_i (monotone, unbalanced allowed),
max_i P[f = x_i] - 1/2 = 2 max_i Cov(f, x_i) >= 2 Var(f)/n = 1/(2n) (Lemma AV3), so every balanced monotone f has
monotone-correlation delta >= 1/(2n) under every product measure, and Rossman's transfer (Lemma AV2) can never certify
more than t <= log2(1/delta) - 1 <= log2 n NOT gates.
Proof. P[f = h] = P[f = 1, h = 1] + P[f = 0, h = 0] = 1 - E f - E h + 2 E[f h] = 1/2 - E h + 2 (E f E h + Cov) = 1/2 + 2 Cov,
using E f = 1/2. Rossman's lemma is stated for agreement with monotone circuits, not necessarily balanced ones, so the
balancing gap of AV3 disappears. []
Refinements. Under the p-biased measure with p = n^(-a), the p-biased KKL/Talagrand theorem gives
max_i Inf_i >= c Var(f) log n / (n p log(1/p)), hence max_i Cov(f, x_i) = p(1-p) max Inf_i >= c' log n / (n log(1/p)) =
Omega(1/(a n)): the single-variable cap stays at about 1/n for polynomially small p (versus O'Donnell-Wimmer's
log n / sqrt n at p = 1/2).
Amplification picture (literature via web search). O'Donnell's monotone hardness amplification (Construction g(f,...,f)
with a monotone combining function) reaches 1/2 + n^(-1/2 + alpha), and he proved that this form cannot go beyond
1/2 + 1/k (k the combining function's input length; a KKL argument); Healy-Vadhan-Viola pass 1/n only with
non-monotone tools (derandomisation, nondeterminism). Rossman's 1/2 + n^(-1/2 + eps) for mSAC^1 under the uniform
measure comes from O'Donnell's amplification of his k-CYCLE bound on Erdos-Renyi graphs. So C1135 is equivalent, within
this method, to monotone amplification against mNC1 under a biased product measure from 1/poly to n^(-c), c > 1/2: the
uniform obstruction (O'Donnell-Wimmer) is absent there, the KKL barrier 1/k remains and matches the cap of AV4. The
technical quantity is the expected bias (noise sensitivity) of monotone combining functions under p-biased measures,
where monotone functions can have total influence up to about sqrt(n / (p (1 - p))) instead of sqrt(n).
Bearing: direct (sharpens C1135 into a concrete amplification question; caps settled: 1/2 under uniform, 1 under any
product measure).

## 5. Round 1137: p-biased expected bias, first computation and the right regime

Definition. For a monotone C on k inputs, a bias p in (0,1) and gamma in (0,1), let a random restriction rho leave each
coordinate free with probability gamma and otherwise fix it to 1 with probability p (0 otherwise), and put
ExpBias_{gamma,p}(C) = E_rho max(P_p[C|rho = 1], P_p[C|rho = 0]). In O'Donnell's amplification (inner function
delta-hard, gamma = 2 delta) the amplified advantage is governed by ExpBias_{gamma}(C) - 1/2 = eta: small eta at small
gamma (C highly noise sensitive) means strong amplification; the KKL barrier says eta >= Omega(1/k) under the uniform
measure; its p-biased form (p-biased KKL) gives eta >= Omega(1/(k log(1/p)))-type bounds, so the barrier allows
advantage about 1/k, i.e. about log2 k NOT gates via Lemma AV2: with k = n / polylog(n) this is log2 n - O(log log n),
no obstruction to c close to 1.
Computation (experiments/s36/r1137_expbias.py, output r1137_out.txt; the run was cut at 540 s by the exact dictionary
DP): Tribes(b, w) at the balancing p, gamma = 0.1: (b, w, k) = (4, 2, 8): p = 0.3989, eta = 0.43037; (8, 3, 24):
p = 0.4362, eta = 0.40803; (16, 4, 64): p = 0.4538, eta = 0.38856; (32, 5, 160): p = 0.4637, eta = 0.37118.
At gamma = 0.1 and k <= 160 the restriction fixes most coordinates and eta stays near 0.4 with slow decay; the
amplification regime needs k >> 1/gamma^(Theta(1)) (gamma = 1/poly), out of reach of exact small computations;
the next step is analytic (p-biased noise sensitivity of Tribes / Talagrand-type DNFs) plus Monte Carlo at large k.
Bearing: calibration (regime identified; no amplification statement yet).

## 6. Round 1138: Monte Carlo for p-biased Tribes (negative evidence)

experiments/s36/r1138_tribes_mc.py (output r1138_out.txt) and r1138b_tribes_const.py (output r1138b_out.txt), Monte Carlo
with 20000 / 40000 samples (std error <= 0.0035 / 0.0025), Tribes(b, w) at its balancing p.
(1) Small gamma (0.05, 0.01; w from 0.5/gamma to 4/gamma; k up to 51200): eta stays between 0.37 and 0.49 and depends on
b (blocks) but hardly on w (hence on p): gamma = 0.05: eta = 0.4475, 0.4235, 0.4044, 0.3812 for b = 8, 32, 128, 512 at
w = 10, and 0.4523, 0.4292, 0.4025, 0.3777 at w = 80 (p from 0.97 to 0.92); gamma = 0.01: eta between 0.4757 and 0.4911.
Empirically eta ~ 1/2 - Theta(gamma log b): one Tribes layer only removes about gamma per doubling of b, at every bias.
(2) Constant gamma (the final stage after noise pre-amplification): gamma = 0.6, w = 8: eta = 0.1295, 0.0832, 0.0542,
0.0372 for b = 16, 128, 1024, 8192 (k up to 65536), i.e. eta ~ b^(-0.2); w = 16: 0.1217, 0.0745, 0.0447 (b up to 1024);
strongly biased towards 0 (w = 2, p down to 0.009) is worse (eta saturates near 0.105); gamma = 0.3: decay exponents
about 0.1 in b.
Reading. Biasing the measure does not make Tribes a better combiner: the decay exponent in k at constant gamma stays far
below 1/2, and small p (towards 0) hurts. This is evidence (not a proof) that the biased-measure route of C1135 needs a
different combining function (Talagrand-type random monotone DNF, iterated compositions), and that single-layer
symmetric combiners do not exploit the larger total influence available under p-biased measures.
Bearing: calibration (negative evidence for the simplest candidate).

## 7. Round 1139: item 54 closed
No combining function with p-biased expected-bias decay exponent > 1/2 was found: Tribes is bias-insensitive
(Section 6); the Talagrand-type random monotone DNF and iterated RecMaj-then-Tribes compositions were not computed
(nested Monte Carlo too costly within the round budget). Item 54 is closed with Lemmas AV-AV4 (caps: 1/2 under the
uniform measure, log2 n under any product measure), C1135 (open: biased-measure monotone amplification to n^(-c),
c > 1/2) and the Tribes evidence. Bearing: direct (frontier of Rossman-type average-case arguments located).

## Auditor revision (2026-12-06, second AI audit, run 64)

Scope: Sections 3 to 7 (rounds 1135 to 1139; blob ac477968b3, commit 70d35d3). Second AI audit: no gap found in Lemmas
AV2, AV3, AV4 (AV2 conditional on Rossman's transfer lemma, quoted, not read by the auditor). No statement was changed.
Tests: audits/scripts/audit_r1135_r1141_avg_regions.py (modes av, eb). Notes.
1. AV2 arithmetic: (2^(t+1) - 1) delta < 1/2 iff 2^(t+1) < 1 + 1/(2 delta); t <= log2(1/delta) - 2 suffices. As stated.
2. AV3. MINOR (wording): the first sentence breaks off ("* min_i ... precisely:"); the statement proved is
   sum_i Cov_mu(f, x_i) >= Var_mu(f) for every monotone f and every product measure. Each step checked by hand and in
   exact arithmetic on 3000 random pairs (f, mu), n <= 6: Cov(f, x_i) = p_i (1 - p_i) Inf_i(f) (Inf_i = probability
   over the other coordinates that x_i is pivotal), sum Cov >= Var (equality for a dictator). The balancing remark at
   the end of AV3 is superseded by AV4.
3. AV4: identity P[f = h] = 1 - E f - E h + 2 E f E h + 2 Cov(f, h) checked for arbitrary h. The exact cap is slightly
   better than stated: the transfer certifies agreement < 1 only if 2^(t+1) < 1 + 1/(2 delta) <= n + 1, i.e.
   t < log2(n + 1) - 1. Hypothesis to carry: the class contains the single variables (true for every size and depth).
4. Refinement (p-biased KKL/Talagrand) and the literature paragraph of Section 4 are quoted; not checked beyond the
   derivation max Cov >= c (1 - p) Var log n / (n log(1/p)) from the quoted inequality and the example OR_n at
   p = ln 2 / n (Cov = p (1 - p) / 2 ~ 0.35 / n, consistent). The bound I(f) <= (1/2) sqrt(n / (p (1 - p))) for
   monotone f follows from Cauchy-Schwarz applied to Cov(f, sum x_i) (checked numerically).
5. Sections 5, 6 (computations, no proof claims). Exact values recomputed by an independent implementation: Tribes(4,2),
   (8,3), (16,4) at gamma = 0.1: eta = 0.43037, 0.40803, 0.38856, as in the file; (32,5) not re-run. Two Monte Carlo
   entries of Section 6 compared with exact values: gamma = 0.05, b = 8, w = 10: exact 0.44863 (file 0.4475, within the
   stated standard error); gamma = 0.6, w = 8, b = 16: exact 0.12933 (file 0.1295). The other entries, the fitted
   exponents and "eta >= Omega(1/(k log(1/p)))-type bounds" (a heuristic, no statement) were not checked.

