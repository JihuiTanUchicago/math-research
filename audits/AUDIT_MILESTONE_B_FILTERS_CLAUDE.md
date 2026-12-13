# Audit of proofs/MILESTONE_B_FILTERS_CLAUDE.md

## Pass 1: 2026-12-06 (run 65)

Audited: Sections 1 to 6 (rounds 1145 to 1147: Lemmas BAT, CS2, OBS, SCALE, Sections 3 and 5, Lemma TS, C1147), blob
5510231d19 (commit 3cd4f5a), read completely. Interface: the dual bound Lambda_s >= (Delta - alpha)/(alpha + beta) of
CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md is used as quoted (not audited; the weaker consequence K >= (Delta + beta)
/(alpha + beta) of criterion (2) of the rank-budget note was rederived). Not audited: Section 7 (round 1148, pushed
during the run), the WL part of Lemma TS (declared unwritten by the file), the planting simulation of Section 4, the
quoted literature (GGKS, CFI, Dvorak, Curticapean-Dell-Marx, Luks).

### Findings

- Lemma BAT: OK. Incomplete: the slice statistics of Lemma SL (auditor, in the proof file) are missing from the battery.
- Lemma CS2: OK (needs d >= 1, m even). MINOR: exact passing of (a) to (e) needs the girth condition on both laws.
- Lemma OBS: OK.
- Lemma SCALE: not a proof (rate 1/m asserted). MINOR wording ("Lambda_s = O(m)").
- Section 5: Shrikhande / rook parameters OK. By Lemma SL (i) every pair of this type (two fixed graphs with equal edge
  numbers, randomly relabelled) needs general-circuit indistinguishability of the two isomorphism classes.
- Section 6: construction and table OK (independent implementation: degrees 4N - 10, edges 2N(4N - 10), clique numbers
  6/5 and 10/9). ERROR: "Lemma OBS is not violated" is false. Counterexample: the two graphs lie on one slice and are
  separated by a polynomial-time decoder (complement codegrees 4 / 2 give the classes; parity of the labels), hence by
  a polynomial-size monotone circuit (negated inputs replaced by thresholds on the slice): d_s(P, N) = 1, the dual
  witness is void, C1147 has a negative answer for every size exponent above a fixed constant. Not repairable for
  pairs living on one slice.
- New: Lemma SL (g1), (g2) and consequence (ii): a milestone-B witness that does not itself prove a general circuit
  lower bound must spread its edge counts over at least Delta n / (2 (log log n)^C) weights.

### Tests

    python3 audits/scripts/audit_r1142_r1147_chains_filters.py ts      (0.3 s)
    K3,3: m=24, degree 14, edges 168 in both; decoder correct on 6/6 even, 6/6 odd relabelled copies; clique numbers 6 / 5
    Petersen: m=40, degree 30, edges 600 in both; decoder correct on 6/6 even, 6/6 odd relabelled copies; clique numbers 10 / 9
    random cubic N=12: m=48, degree 38, edges 912 in both; decoder correct on 6/6 even, 6/6 odd relabelled copies
    random cubic N=20: m=80, degree 70, edges 2800 in both; decoder correct on 6/6 even, 6/6 odd relabelled copies
    random cubic N=30: m=120, degree 110, edges 6600 in both; decoder correct on 6/6 even, 6/6 odd relabelled copies
    experiments/s40/r1147_out.txt: stored output agrees with the table of Section 6 (script not re-run).

### Verdict

Second AI audit: Lemmas BAT, CS2, OBS no gap found; Section 6 (Lemma TS, C1147): ERROR, candidate refuted (Lemma SL in
the 'Auditor revision (run 65)' of the proof file). Never PROVEN: Lemma SL is an auditor statement of the same AI
family and needs its own check (it is the classical slice argument; the size bound O(n^2 log n) uses AKS thresholds,
any polynomial threshold circuit suffices).

### For a later pass

Section 7 (Lemmas TW, DEL, HYB) and later rounds; an explicit gate count of the monotone separator; whether (g2) can
be sharpened when the edge-count law is broad but concentrated (mass outside W weights <= delta gives 2 W eps + 2 delta).

## Audit pass 2026-12-06 (run 66): Sections 7 to 12 (rounds 1148 to 1153)

Audited blob: d817482e71 (commit 0773978, HEAD 6e2b7db). Scope: Section 7 (Lemmas TW, DEL, HYB), Section 8 (F152
consequences), Section 9 (Lemma DC), Section 10 (Lemmas PN, SLS, Corollary F154), Section 11 (Lemmas SAND, BB2, ASM,
SLS-b, corollary), Section 12 (Theorem BAND = R262, size-deficit corollary). Read completely. NOT checked: the
literature attributions (Kardes Thm 5.2, Fischer / Beals-Nishino-Tanaka inverter size, R255 itself: audited in run 61),
the Fischer inverter was not implemented, the calibration computation r1149 and the triangle sd computation r1150 were
not re-run, the "neutrality in expectation" paragraph of Section 10 is declared heuristic by the file and was only read.

### Findings

- Lemma TW: OK. The flip of x_uv in the classes of u and v preserves agreement on every shared variable and changes
  both parities (B simple). Lemma DEL: OK (K(B, c) and K(B, c + e_v) are EQUAL outside class(v)). Lemma HYB: OK
  (E g(P^(-C)) = E g(N^(-C)) because the two graphs with the edges at one class removed are isomorphic).
- Section 8: OK. MINOR: "decidable by Gaussian elimination" presupposes the decoding of the relabelled graph (run 65).
- Section 9, Lemma DC: arithmetic OK; MINOR / heuristic: (i) advantage = shift / sd without a local limit argument,
  (ii) the chain P_{i+1} = N_i + ab does not keep a G(m, p) background. Triangle shift rederived by hand:
  -(k-2) - (m-k)p^2 - (m-2)p^2 + 2[(k-2)p + (m-k)p^2] = -(k-2)(1-p)^2 up to O(p^2) terms. Var of the triangle count
  ~ (m^4/2) p^5 (1-p): agrees. Not used later (superseded by F154).
- Lemma PN: OK (coefficient of x_aw x_bw is [ab in H]). Lemma SLS: OK (direct from g_w; MINOR wording "(g1)").
- Corollary F154: OK. (b) max slice mass of Bin(n, p) is >= 1.13 / m (mode mass). MINOR: "almost surely".
- Lemma SAND: OK. Lemma BB2: OK (types (1,1), (1,0), (0,0) on both slices; only (1,0) is ambiguous). Lemma ASM: OK at
  function level; NOT-gate count quoted from Fischer. Corollary (a): arithmetic OK with R255 (n/b <= c m / (log m)^4.5).
  Corollary (b): MINOR, the hard band has width 2^(g+1), not 2^(g - O(1)) (mode nots). Lemma SLS-b: OK.
- Theorem BAND: OK, see the test. Size recursion gives an extra factor (1 + 1/n). Corollary: MINOR, b = 2^(g+1).
  (b), (c) of the corollary: arithmetic OK.

### Tests

    python3 audits/scripts/audit_r1148_r1153_bands.py tw      (0.2 s)
    K33 / Petersen / cubic12 / cubic16: TW flip map is an isomorphism and DEL holds as labelled equality: 6 / 6 trials each
    python3 audits/scripts/audit_r1148_r1153_bands.py band    (2.4 s)
    {'two_sided': 53, 'funcs': 120, 'sand': 960, 'bands': 3360, 'band_fail': 0, 'mono_fail': 0, 'bb2': 840, 'bb2_obstructed': 134, 'asm': 360}
    python3 audits/scripts/audit_r1148_r1153_bands.py nots
    n = 10^6, g = 4: (b, ceil(log2(n/b+1)), log2 n - g) = (8, 17, 15.93), (16, 16, 15.93), (32, 15, 15.93)
    python3 audits/scripts/audit_r1148_r1153_bands.py mass
    m * max mass = 1.13 (p = 0.5), 1.88 (p = 0.9), 5.68 (p = 0.99), m = 50 to 400
    Author scripts re-run, outputs identical to the stored ones: experiments/s40/r1148_cfi_checks.py (75 s),
    s41/r1151_neutral_gadgets.py (1 s), s41/r1152_band_blackbox.py (3 s), s41/r1153_band_construction.py (3 s).

A first version of the band test used only minterm DNFs and plain decision trees; for these D_v <= f everywhere, the
BB2 obstruction never occurs and BAND is trivial. The final version adds mixed OR/AND-form Shannon trees with DNF or
CNF leaves, which give genuine two-sided slack (53 of 120 functions).

### Verdict

Second AI audit: no gap found in Lemmas TW, DEL, HYB, PN, SLS, SAND, BB2, ASM, SLS-b, Corollary F154 and Theorem BAND
(R262); two constants corrected by annotation (2^(g+1)). Lemma DC is a heuristic budget, not a proof. Never PROVEN.

### For a later pass

Kardes (Thm 5.2, Section 5) against Theorem BAND when the source is available; an explicit sorted-chain inverter with
ceil(log2(L + 1)) NOT gates for Lemma ASM; whether the (n+1)^(b-1) factor can be lowered (the n restricted copies share
most of their structure); later rounds of Section 13 onward.

## Audit pass 2026-12-06 (run 67): Sections 13 to 19 (rounds 1154 to 1160)

Audited blob: 3ce03b9bbb (commit 60f0888, HEAD a55a88e at the start, 2bea423 at the end). Scope: Section 13 (Lemma RL),
14 (Lemma SLB = R263), 15 (Lemmas PAD, CNT, F155), 16 (Lemma DEG, F156), 17 (Theorem SNC = R264), 18 (Theorem CF =
R265), 19 (Theorem MSC, Lemmas DSL, SL-DEG). Read completely, every lemma rederived by hand before the tests.
NOT checked: R258 itself (taken from the registry row), Tardos / de Rezende-Vinyals / Cavalar-Kumar-Rossman bounds,
the cost formula quoted from ChatGPT round 16, Fischer's inverter (not implemented), the author's scripts r1154 to
r1160 (only r1154 was read, not re-run), Section 20 (round 1161, pushed during the run).

### Findings

- Lemma RL: GAP, repaired. The off-band choice "G = 1 above slice w + 1" is inadmissible for t >= w + 2 (G = f on
  the band). With f = up(u) and t >= w + 2 the generators G(x + e_j), j in J \ u, are 1 at u and 0 at v; a gluing
  exists. Repair: f = up(u) OR strict-up(v). MINOR: w >= 1 needed.
- Section 13 last paragraph: ERROR (remark): "g >= log2 log2 log2 n - O(1)" must read "g >= log2 log2 n + omega(1)".
- Lemma SLB: OK. Number of strips ceil((n+1)/b) <= 2^t; ASM with K strips needs ceil(log2 K) <= t NOT gates.
  MINOR: b <= 2r + 1 false for N = 2^k - 1 (b <= 3r). Instance arithmetic OK (exp(v^(1/3 - o(1))), r ~ v^2 / 2).
- Lemma PAD: OK. Lemma CNT: conclusion OK, derivation of "max < min" had a gap (pairs u subset v not covered, and
  the pairwise condition for u not in v alone does not imply it); repaired by using two functions. Delta_s formula:
  (w+1)_s - (w)_s = s (w)_(s-1): OK. Asymptotics 1/(e rho ln(1/rho)): OK.
- Lemma DEG: ERROR in scope. False for merely monotone simulators (f = Th_k: all D_v constant); true with the
  sandwich. F156 stands for sandwich simulators.
- Theorem SNC: OK. Theorem CF: OK ((1) Fischer on the x-block quoted; (2), (3) checked).
- Theorem MSC: ERROR as stated (general poset), counterexample with n = 2; true for the order generated by
  comparable points; proof written out in the proof file. R264 (a) unaffected.
- Lemma DSL: OK; MINOR size. Lemma SL-DEG: OK.

### Tests

    python3 audits/scripts/audit_r1154_r1160_strips.py        (15 s, all modes)
    rl: f = up(u): gluing exists False (t = w+1), True (t = w+2, w+3); f = up(u) or strict-up(v): False for
        t = w+1, w+2, w+3; for (n, w) = (6, 2), (7, 2), (7, 3), J = all coordinates except k, l
    slb: strips <= 2^t and r < b <= 3r always; b <= 2r+1 fails in 138 cases, e.g. (N, r, b) = (3, 2, 6); N in {3, 7, 15, 31, 63}
    cnt: averaging bounds 99.0, 47.6, 11.9, 999.0, 256.8, 25.7; small cases 5.0, 5.0, 3.3, 3.5
    cnt: adversarial counts: 3000 random instances consistent with the proof
    cnt: n=4 w=2: 16384 families, 5684 satisfy the pairwise condition, 114 of these violate max < min
         (n=4 w=1: 0 of 97; n=5 w=3, sample: 530 of 27093)
    cnt2: n=4 w=2 t=3: families with a valid (F, theta) for every monotone f and every monotone G that violate max < min: 0
    deg: f = Th_k, n = 5, k = 1..5: every D_v (max extension below, min above) is constant: True
    deg: with the sandwich, g_i = x_i in 1452 cases
    snc: max number of breakpoints by t (bound 2^t - 1): (1, 1), (2, 3), (3, 5), (4, 5), (5, 6)
    msc counterexample (chain 00 < 01 < 10 < 11, q_1 = x2): cell positions [1, 3] -> NOT convex
    msc repaired (componentwise order on block weights, every relation witnessed): 1493644 triples, 0 violations
    dsl: 15 random circuits with negated literals, 723 (circuit, degree sequence) cells: C' = h on the cell, C' monotone, g as claimed

### Verdict

Second AI audit: no gap found in R263 (Lemma SLB), Lemma PAD, R264 (Theorem SNC), R265 (Theorem CF), Lemmas DSL and
SL-DEG. Second AI audit: gap repaired in Lemma RL (new adversarial function for t >= w + 2) and Lemma CNT (two
functions instead of one). Lemma DEG and Theorem MSC are false as stated; corrected statements (sandwich simulators;
order generated by comparable points) are in 'Auditor revision (run 67)' of the proof file. Never PROVEN.

### For a later pass

Section 20 (Lemma BR, R266); where OPEN_PROBLEMS (note on C1159), the registry note on R264 and JOINT_MILESTONE_B.md
quote Theorem MSC, check that only the chain case or the corrected order is used; R258 (Lemma D0) from scratch;
a lower bound model for strip simulators with merely monotone slice simulators plus thresholds (Lemma DEG does not
cover it).

## Audit pass 2026-12-06 (run 68): Sections 20 to 26 (rounds 1161 to 1167)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 709 to 941 of commit 84637e0 (blob 03dc0ec), read completely.
Also read (not audited): Sections 1, 2 of proofs/MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md, to check the
inspection claim of Section 26; statement of Theorem SNC (R264, audited in run 67). The ChatGPT premises of Sections
21 to 26 are taken as given, as the author does. Author scripts: only experiments/s41/r1164_unbalanced.py was re-run
(output reproduced exactly, 195/200, 200/200, 120/120, 80/80); the others were not re-run.

Findings by statement.
- Lemma BR (Section 20): OK. A k-clique (k >= 2) in G1 + F with no V1-V2 edge lies in V1 or in V2; F is K_k-free.
- R266: OK given Cavalar-Kumar-Rossman (quoted, not checked against the paper). MINOR: the theorem covers band starts
  w <= t(m - m1, k - 1); "every middle position" is slightly more than is proved (bands starting between
  t(m - m1, k - 1) and t(m, k - 1) are not covered). Consequences (a), (b), (c) rechecked (2^t bands by SNC (a);
  t <= log2 n - log2 b).
- Lemma WB (Section 21): OK (rederived: g(Y) = 1 iff |X| >= w - 1, g(X) = 1 iff |X| >= w + b + 1). The constant
  8 (b + 2) / r is 1/((p1 - p0) |H_u|) times the number of weights.
- Lemma IMP: OK as a conditional statement (i), (ii), (iii).
- Lemma CW1 (a), (b): OK. (c): ERROR in the range (p1 instead of p0), and the "1 - o(1)" was not proved. Corrected
  and proved with failure probability m^(-omega(1)) (auditor Lemma EXT, greedy exposure).
- Lemma FI: OK for independent labels. MINOR: the "verbatim transfer to forest probes" is empty for large probes
  (a forest has fewer than m pairs).
- Lemma UNB: OK ("(b) unchanged" means e uniform on the giant-part pairs).
- Lemma TR: ERROR in the first sentence (maxterms of CLIQUE_k are not all complete multipartite: C5 join K_{k-3}).
  F158 restated as auditor Lemma TR' (K_k-freeness forbids independence on the pairs of any k-set, for every host
  law); what is not settled is stated in the revision.
- Lemma SP: OK (Beta integral bound, independence of e and X given pi).
- Claim GR, partial proof: incident bound false by a constant (corrected); the stated coverage "stars, matchings,
  bounded-degree-sum graphs" is wrong for matchings and bounded-degree graphs; the summary in Section 25 understates
  the uncovered range. REPAIRED: auditor Lemma GR-ind proves E[e(S)/(1 + cut(S))] <= C(alpha) for every graph in the
  independent-label model (shift identity, one dominant vertex, star-forest lower tail). Open: exact size |S| = alpha m.
- Lemma GR-dense: OK (identity, McDiarmid with sum d^2 <= 2 b m, b exp(-c b/m) = o(1) for C alpha^2 (1-alpha)^2 > 2).
  The identity E[X/(d - X + 1)] is correct but not used in the proof.
- Section 25 computation and "Interpretation": heuristic, labelled as such; not audited.
- Theorem SPR-CW (R267): steps (i), (ii), (iii) OK (McDiarmid constant is weaker than necessary, fine); the
  equipartition is handled by conditioning (probability of exact sizes >= (m + 1)^(-(k-1))). Inspection claim about
  the ChatGPT proof: confirmed for 2a, 2b, 2c. GAP in Consequence (d): additive term Pr[f(X + e) = 0] must be
  O(1/n); repaired by Lemma EXT.

Tests: python3 audits/scripts/audit_r1161_r1167_clique_witness.py <mode>, modes tr cw sp gr gr2 ext (about 3 minutes
in all, mode gr is the slow one). Output:
```
== tr
k=3: C5 join K_0 on 5 vertices: K_k-free=True, edge-maximal=True, complete multipartite=False
k=4: C5 join K_1 on 6 vertices: K_k-free=True, edge-maximal=True, complete multipartite=False
k=5: C5 join K_2 on 7 vertices: K_k-free=True, edge-maximal=True, complete multipartite=False
== cw
m=40 k=5 p in [0.1,0.9]: log_(1/p1) m = 35.0, log_(1/p0) m = 1.60, first moment at p0 = 1e-06, Pr[f(X+e)=1] = 166/300
m=60 k=6 p in [0.1,0.9]: log_(1/p1) m = 38.9, log_(1/p0) m = 1.78, first moment at p0 = 2.07e-10, Pr[f(X+e)=1] = 130/300
m=60 k=6 p in [0.6,0.9]: log_(1/p1) m = 38.9, log_(1/p0) m = 8.02, first moment at p0 = 16.2, Pr[f(X+e)=1] = 295/300
== sp
alpha=1/2: triangle edge contribution = 1/6 = 0.1667; claimed bound alpha^2/((1-alpha)(d_u+d_v+1)) = 0.1000; repaired 2 alpha^2/((1-alpha)(d_u+d_v)) = 0.2500
alpha=1/3: triangle edge contribution = 5/81 = 0.0617; claimed bound alpha^2/((1-alpha)(d_u+d_v+1)) = 0.0333; repaired 2 alpha^2/((1-alpha)(d_u+d_v)) = 0.0833
== gr
alpha=0.5 n=2: max E[e(S)/(1+cut(S))] = 0.2500 (alpha/(1-alpha) = 1.000) at |B| = 1
alpha=0.5 n=3: max E[e(S)/(1+cut(S))] = 0.5000 (alpha/(1-alpha) = 1.000) at |B| = 3
alpha=0.5 n=4: max E[e(S)/(1+cut(S))] = 0.6375 (alpha/(1-alpha) = 1.000) at |B| = 6
alpha=0.5 n=5: max E[e(S)/(1+cut(S))] = 0.6786 (alpha/(1-alpha) = 1.000) at |B| = 10
alpha=0.5 n=6: max E[e(S)/(1+cut(S))] = 0.6786 (alpha/(1-alpha) = 1.000) at |B| = 10
alpha=0.3 n=2: max E[e(S)/(1+cut(S))] = 0.0900 (alpha/(1-alpha) = 0.429) at |B| = 1
alpha=0.3 n=3: max E[e(S)/(1+cut(S))] = 0.1440 (alpha/(1-alpha) = 0.429) at |B| = 3
alpha=0.3 n=4: max E[e(S)/(1+cut(S))] = 0.1582 (alpha/(1-alpha) = 0.429) at |B| = 6
alpha=0.3 n=5: max E[e(S)/(1+cut(S))] = 0.1726 (alpha/(1-alpha) = 0.429) at |B| = 4
alpha=0.3 n=6: max E[e(S)/(1+cut(S))] = 0.1882 (alpha/(1-alpha) = 0.429) at |B| = 6
alpha=0.7 n=2: max E[e(S)/(1+cut(S))] = 0.4900 (alpha/(1-alpha) = 2.333) at |B| = 1
alpha=0.7 n=3: max E[e(S)/(1+cut(S))] = 1.1760 (alpha/(1-alpha) = 2.333) at |B| = 3
alpha=0.7 n=4: max E[e(S)/(1+cut(S))] = 1.8022 (alpha/(1-alpha) = 2.333) at |B| = 6
alpha=0.7 n=5: max E[e(S)/(1+cut(S))] = 2.2641 (alpha/(1-alpha) = 2.333) at |B| = 10
alpha=0.7 n=6: max E[e(S)/(1+cut(S))] = 2.3170 (alpha/(1-alpha) = 2.333) at |B| = 13
step 1 identity: max |lhs - rhs| over 300 random graphs = 1.78e-15
step 2 pointwise bound W <= 2 + K + sum d_v 1[D_v, E'_v]: max violation = 0.000 (must be <= 0)
== gr2
m = 200, alpha = 0.5, independent labels, 4000 samples (bound of GR-dense: alpha/(1-alpha) = 1)
  matching of 5                          |B| =     5  E[e/(1+cut)] ~ 0.482
  perfect matching                       |B| =   100  E[e/(1+cut)] ~ 0.498
  union of 8 perfect matchings (circulant) |B| =   800  E[e/(1+cut)] ~ 0.499
  clique on 12                           |B| =    66  E[e/(1+cut)] ~ 0.500
  clique on 30                           |B| =   435  E[e/(1+cut)] ~ 0.502
  20 disjoint K_5                        |B| =   200  E[e/(1+cut)] ~ 0.499
  K_{3,150}                              |B| =   450  E[e/(1+cut)] ~ 0.493
  5 disjoint stars K_{1,30}              |B| =   150  E[e/(1+cut)] ~ 0.498
  K_6 plus perfect matching on the rest  |B| =   112  E[e/(1+cut)] ~ 0.496
== ext
giant part alpha=1/2, m=60 k=4 p in [0.5,0.75]: s p0^(k-1) = 1.9; Pr[f(X+e)=1] = 299/300; greedy succeeds 288/300
giant part alpha=1/2, m=120 k=4 p in [0.5,0.75]: s p0^(k-1) = 3.8; Pr[f(X+e)=1] = 300/300; greedy succeeds 300/300
giant part alpha=1/2, m=240 k=4 p in [0.5,0.75]: s p0^(k-1) = 7.5; Pr[f(X+e)=1] = 120/120; greedy succeeds 120/120
giant part alpha=1/2, m=90 k=5 p in [0.6,0.85]: s p0^(k-1) = 1.9; Pr[f(X+e)=1] = 299/300; greedy succeeds 293/300
giant part alpha=1/2, m=180 k=5 p in [0.6,0.85]: s p0^(k-1) = 3.9; Pr[f(X+e)=1] = 120/120; greedy succeeds 120/120
```
Note: mode ext gives 299/300 at (m, k) = (60, 4) where the author's run gives 195/200; pooled 6/500, compatible with
a failure probability near 1 percent at that size (both parts must contain a common neighbour).

Verdict. Sections 20, 21: second AI audit: no gap found. Section 22 (Lemma CW1 (c)): ERROR corrected, gap repaired.
Section 23 (Lemma TR, F158): ERROR, statement restricted and replaced by Lemma TR'. Sections 24, 25 (Claim GR):
second AI audit: gap repaired in the independent-label model; exact-size model OPEN. Section 26 (R267): second AI
audit: gap repaired (Lemma EXT). Everything rests on the unaudited ChatGPT round-24 theorem.
What a later pass should look at: (1) Lemma GR-ind is new auditor mathematics and has had no second reading: redo
Step 3 (the dyadic sum and the star-forest domination) from scratch; (2) the ChatGPT round-24 note itself (row
26c-34); (3) Cavalar-Kumar-Rossman range k <= m1^(1/3 - o(1)) against the paper.

## Pass of run 69 (2026-12-06): Sections 27 to 34 (rounds 1168 to 1175)

Audited blob: b76c8f8ab4 (git hash-object of proofs/MILESTONE_B_FILTERS_CLAUDE.md before the auditor revision of this
run; HEAD 0380cd9). Scope: Sections 27 to 34 read completely. NOT in scope: the ChatGPT notes of rounds 25 to 29 (the
'CW' column of the table in Section 27 was not checked against them), the computations r1170, r1171, r1174 (not
re-run), Section 30 'Other surfaces'.

Findings by statement.
- Lemma ID (27): OK.
- Lemma NP (27): OK. Formula confirmed by Monte Carlo; the constant separation is a statement for large q (at q = 4:
  0.328 against 0.325).
- Lemma MED (27): MINOR. Needs independent labels; 'spread' unnecessary (|B| >= C m log n suffices); and only the
  availability step extends: the R267 bound for medium probes is O((w + log C)/(Delta min |B_j|)), not O(1/n).
- Lemma CD, F159 (28): OK as a proof sketch. Window computation redone; simulation reproduced independently.
- Lemma ALPHA (29): OK (expectations). Inequality verified algebraically and for q <= 1000.
- Lemma COMP (30): statement OK; MINOR: wrong normalisation of Inf_j and of the Russo-Margulis line (the correct
  relation gives the conclusion without the factor 1/(1 - p1)).
- Lemma KC (31): OK; C_r < 3 proved by the auditor (C_r <= C_(q-1) < (1 + alpha)/alpha), table reproduced.
- Theorem CC = R268 (32): GAP in step (ii) (concentration and error term valid for bounded clique size only; void for
  r growing with k), false constant in step (iii) (max term <= 2 avg). Repaired: auditor Lemma UE and Theorem CC' in
  the proof file. Sharpened: union bound over clique sizes, so no restriction on L and the bound is O(log log n / n);
  as stated (log L with L = n^c) the bound was O(log n / n), above the B-scale.
- Corollary / Lemma PC / Conjecture PC (33): corollary conditional (three conditions, one unstated); ERROR in
  Conjecture PC: clique number must be chromatic number (C5 join K_(k-3)).
- Lemma SUB, Lemma CL, Theorem MS = R269 (34): OK. ERROR in the interpretation 'constant-depth polynomial-size circuits
  over saturating primitives are at the B-scale' (the bound is O(log n / n) for polynomial fan-in).

Tests (python3 audits/scripts/audit_r1168_r1175_host_domination.py MODE; total about 12 s):
```
== kc
max C_r over q in 2..200, 300, 500, 1000, 10 values of alpha in [0.5, 0.999], 1 <= r <= q-1: 2.996004 at (q, r, alpha) = (1000, 999, 0.5)
number of (q, alpha) where the max over r is NOT at r = q-1: 0
violations of 'small-small expectation >= e expectation' (Lemma ALPHA, alpha >= 1/2): 0
q = 4: ['2.20', '2.00', '1.75', '1.63']
q = 10: ['2.64', '2.36', '2.02', '1.86']
q = 30: ['2.87', '2.56', '2.17', '1.98']
limit (1 + alpha)/alpha at r = q-1, q -> infinity: alpha = 0.5 gives 3; C_{q-1} at q = 10^6, alpha = 0.5: 2.999996
alpha = 0.4, q = 5, r = q-1: e / small-small = 1.500 (formula (1-alpha)/alpha = 1.5)
== np
q =    4: formula 0.3281, Monte Carlo (independent labels) 0.3273, c0^3 = 0.3250
q =   10: formula 0.4275, Monte Carlo (independent labels) 0.4281, c0^3 = 0.3811
q = 1000: formula 0.4993, Monte Carlo (independent labels) 0.5002, c0^3 = 0.4215
== comp
d/dp E g = 1.909094; sum_j Pr[j pivotal] = 1.909094; sum_j E[g(X+j) - g(X)] = 0.763638 = (1-p) x pivotal sum = 0.763638
== pc
C5, k = 3 (clique number 2 = k-1, chromatic number 3 = k): mean embeddings created by a giant pair = 77.5, by an absent host pair = 0.0  (C_P = infinite)
wheel W5 = C5 join K1, k = 4 (clique number 3 = k-1, chromatic number 4 = k): mean embeddings created by a giant pair = 12.6, by an absent host pair = 0.0  (C_P = infinite)
== cd
balanced m = 400 k = 5 p = 0.6: mean max host codegree 100.8, mean codegree of e 108.2, Pr[e exceeds the host max] = 0.750, held-out advantage of the fitted threshold = 0.600
giant    m = 400 k = 5 p = 0.6: mean max host codegree 125.5, mean codegree of e 70.6, Pr[e exceeds the host max] = 0.000, held-out advantage of the fitted threshold = 0.000
== cc
m = 64, k = 6, alpha = 0.5, p = 0.7, clique sizes r + 2 = 3..5 (R = 3 sizes), C* = 2.20
   r = 1: Delta_e / avg_absent-host Delta = 1.07 (Lemma KC: 1.05);  max_j Delta_j / avg = 2.27
   r = 2: Delta_e / avg_absent-host Delta = 1.36 (Lemma KC: 1.29);  max_j Delta_j / avg = 4.20
   r = 3: Delta_e / avg_absent-host Delta = 2.46 (Lemma KC: 2.20);  max_j Delta_j / avg = 7.68
   K = 1 (q |H| = 13.3): Pr[sprinkled gain >= Delta_e for ALL sizes simultaneously] = 0.639
   K = 2 (q |H| = 26.6): Pr[sprinkled gain >= Delta_e for ALL sizes simultaneously] = 0.922
   K = 4 (q |H| = 53.2): Pr[sprinkled gain >= Delta_e for ALL sizes simultaneously] = 0.999
   K = 8 (q |H| = 106.4): Pr[sprinkled gain >= Delta_e for ALL sizes simultaneously] = 1.000
m = 96, k = 6: 1.06, 1.33, 2.29; max 2.17, 4.06, 7.63; 0.670, 0.938, 1.000, 1.000
```
Limits of the tests: mode cc is at sizes where k = 6 is far above (1 - eps) log_{1/p0} m; it checks the mechanism
(simultaneous domination, the false constant 2), not Lemma UE, which is a Chernoff plus union bound argument with no
machine check.

Verdict. Sections 27 to 31, 34: second AI audit: no gap found in the proved statements (MINOR points annotated; two
interpretive sentences wrong: medium probes in 27, 'B-scale' in 34). Section 32 (R268): second AI audit: gap repaired
(Lemma UE, Theorem CC'). Section 33: Conjecture PC (C1174) false as stated, corrected wording given.
What a later pass should look at: (1) Lemma UE and Theorem CC' are new auditor mathematics without a second reading:
redo the Chernoff constants and the density-shift substitution; (2) the 'CW' column of the table of Section 27 against
the ChatGPT notes of rounds 25 to 29 (row 26c-34); (3) a composition theorem for medium probes at the scale 1/n does
not exist; (4) Remark (2) of Theorem CC' (independent labels) is not written out.


## Pass of run 70 (2026-12-06): Sections 35 to 41 (rounds 1176 to 1182)

Audited: proofs/MILESTONE_B_FILTERS_CLAUDE.md, blob ba99350 (last modified by a6ebe84, HEAD af4bc68), lines 1319 to
1343 and 1449 to 1629, read completely. Registry rows R270, R271; OPEN_PROBLEMS notes on C1179; FAILED_APPROACHES F164.
Not audited: experiments r1178, r1179, r1180, r1181_pattern_sup, r1181_pattern_climb (not re-run); ChatGPT rounds 23,
26 (Section 36 takes them as given).

Findings by statement.

- Section 35, Lemma HYB: MINOR. Heuristic; inequality not well formed; "restricted witness is a giant-part instance"
  is false in detail. Unused later.
- Section 35, Lemma RC: OK. Exact probability Pr[W compatible] E p^(C(k,2)-1) / |G_pi|. Mode rc (m = 12, k = 4):
  Monte Carlo 0.00304, exact 0.00306, bound 0.163.
- Section 36, F161: OK. Lemma CF-sparse: conditional (conditioning step unproved, as stated); McDiarmid step redone,
  constant off ((1 + c')^2 instead of 2), conclusion E D_B = O(d ln(1 + K_B)) follows.
- Section 37, Lemma LR: MINOR. One star does not determine the label when p is unknown and p1 (1 - alpha) >
  p0 (1 - x). Lemma SC: MINOR, factor (1 - p) on the wrong side in the second identity.
- Section 38, reduction: OK. F163: overclaim; "any OR of clique indicators is identically 1" is false for fixed vertex
  sets (probability <= M p1^(C(l,2))).
- Section 39, Lemma GATE: first order, conditional; algebra OK (mediant). ERROR in "(< 3 by Lemma KC for chromatic
  number <= k - 1)": KC is for cliques; contradicted by Section 40.
- Section 40, Lemma BR (R270): OK, rederived and confirmed by exact enumeration.
  ERROR in Consequence (2) / last sentence of (1): the count circuit of P_N has size n^(N + k - 2), not n^(O(N));
  for k -> infinity (the only regime where the B-target can hold) it is superpolynomial and larger than CLIQUE_k's
  n^(k/2). No cap on (*) at polynomial size follows. Same wrong sentence in registry row R270, OPEN_PROBLEMS note
  (round 1181), FAILED_APPROACHES (F164).
- New: auditor Lemma LD: C_P <= h q^2 / ((1 - alpha)^2 (q - 1)(q + 2 - D)), D = max over edges of d(a) + d(b), valid
  for D <= q + 1; so C_P <= 4 (1 + alpha)/(1 - alpha) for D <= q/2 + 2 and any pattern size. Proof in the proof file
  ('Auditor revision (run 70)', item 6).
- Section 41, Lemma UBP (R271): OK. "(*)_s": GAP ((a) "size-s count circuits only use patterns of size
  O(log s / log n)" unproved; (b) alpha/x >= k - 2 is not constant, so (*)_s gives the B-target only for
  k = polyloglog(n); (c) the motivation is void by the error in Section 40). Recommendation: keep (*).

Tests. audits/scripts/audit_r1176_r1182_pattern_constants.py

    $ python3 audits/scripts/audit_r1176_r1182_pattern_constants.py br
    k alpha N |P| e(P)  exact C_P   BR lower   UBP upper h x^-|P|
    4 1/2 1 6 7 1.488 0.0446 2.56e+03
    4 1/2 2 8 11 1.545 0.0568 4.1e+04
    4 1/2 3 10 15 1.778 0.0833 6.55e+05
    4 1/2 4 12 19 2.260 0.1316 1.05e+07
    5 1/2 1 8 13 1.863 0.0137 1.12e+06
    5 1/2 2 10 19 1.947 0.0281 4.03e+07
    $ python3 audits/scripts/audit_r1176_r1182_pattern_constants.py ld
    Lemma LD checked on 269 random patterns (vacuous for 77 ); max exact/bound = 0.568
    max exact C_P seen per q: {3: 2.714, 4: 1.789, 5: 2.333, 6: 1.227, 8: 1.011}
    all graphs on <= 5 vertices, q = 8 alpha = 1/2 : max C_P = 1.0000  (1+alpha)/(1-alpha) = 3.00
    (same value 1.0000 for q = 8, 12, 20 and alpha = 1/2, 3/4)
    $ python3 audits/scripts/audit_r1176_r1182_pattern_constants.py rc
    Monte Carlo 0.00304  exact 0.00306  bound k^2 p^(C(k,2)-1)/(alpha^2 n) = 0.16298

(The maxima "per q" in mode ld include alpha = 1/4, outside the note's range alpha >= 1/2.) Mode size prints the
exponents N + k - 2 against k/2.

Limits. Lemma LD is new auditor mathematics, checked only by the enumeration above (patterns on <= 6 vertices). The
statement "no polynomial-size test with a large constant follows from R270" is about what is proved, not a proof of
(*): cheaper tests with the bridge mechanism are not excluded (rooted counting of P_N costs about m^(k-2), still
n^(Omega(k))).

Verdict. Lemma RC, F161, the reduction of Section 38, Lemma BR (R270 first sentence), Lemma UBP (R271 first sentence):
second AI audit: no gap found. Consequences of R270 and the target (*)_s of R271: second AI audit: OPEN GAP / ERROR
as described (the claimed limitation of route (a) is not established; (*) stands as the target). Lemmas HYB,
CF-sparse, GATE, F163: heuristic or conditional, not theorems.
What a later pass should look at: (1) Lemma LD, a second reading; (2) whether a monotone circuit of size n^(o(k))
realises the bridge amplification (would refute (*)); (3) re-run r1180 with an independent implementation;
(4) Lemma CF-sparse conditioning step.

### Addendum of run 70: Section 42 (round 1183, R272), pushed during the run

Audited: blob 174064a (commit dfc3f93), lines of Section 42, read completely.
- (a) first-order DNF formula: MINOR (alpha^2 misplaced; the formula is at fixed p, the witness average is
  O(C_P/(Delta h n)), consistent with Lemma COMP).
- (b) regime correction of R270: OK, same conclusion as the auditor's (found independently); "not reachable" should
  read "not exhibited".
- (c) Lemma SPARSE: second AI audit: gap repaired. Proof correct when 1 - alpha_d^2 - 1/(q - d) > 0; statement false
  otherwise (single edge, alpha = 1/2, q = 2, d = 1). Auditor Lemma SPARSE': C_P <= 4/(1 - 1/(q - d)) <= 8 for all
  alpha in (0, 1), d <= q/2, q - d >= 2.

    $ python3 audits/scripts/audit_r1176_r1182_pattern_constants.py sp
    Lemma SPARSE holds on 195 random patterns with d <= q/2 and positive denominator; max exact/bound = 0.762; denominator <= 0 (statement void) in 102 cases
    auditor SPARSE' (C_P <= 4/(1 - 1/(q-d)) <= 8) holds on 274 patterns; max exact/bound = 0.524; max C_P = 1.000
    alpha=1/2 q=2 d=1: denominator -0.4444, bound VOID; single edge has C_P = 1.000
    alpha=1/2 q=8 d=4: denominator 0.3056, bound 4.182; single edge has C_P = 1.000
    alpha=9/10 q=8 d=4: denominator -0.1475, bound VOID; single edge has C_P = 1.000
    alpha=9/10 q=20 d=10: denominator 0.0025, bound 84.222; single edge has C_P = 1.000
    alpha=99/100 q=60 d=30: denominator -0.0233, bound VOID; single edge has C_P = 1.000

- (d): first-order assessment, not a theorem.
Later pass: SPARSE' second reading; is C_P <= 1 whenever d <= q/2 (observed on all samples)?

## Pass of run 71 (2026-12-06): Sections 43 to 48 (rounds 1184 to 1189)

Audited: blob e926d4cf6d (commit a4a4352 at HEAD; the sections were last changed by commits 42a0d2b to b25ac0d), lines of
Sections 43 to 48 read completely. Section 49 (round 1190, Lemma HD, R279) arrived during the run: NOT audited.
Not rerun: experiments/s41/r1186 and r1187 (numpy simulations); r1188 rerun (stdout identical to r1188_out.txt);
r1189 not rerun, but its maxima for <= 5 vertices were reproduced by an independent implementation.

Findings by lemma.
- Section 43, Lemma SF (R273). Formula for Inf_i: OK (given the labelling of V(K), core and petal events are
  independent). Host-domination consequence: GAP. The proof freezes L and applies SPARSE' 'conditional on L', but the
  endpoints of a core direction lie in V(K), so at fixed L a direction is giant or host deterministically; SPARSE'
  must move an endpoint label, which changes L and the weights 1 - prod(1 - pi_j(L)), Pr[K | L] prod_(l != j)
  (1 - pi_l(L)). Repair (auditor Lemma SF' in the proof file): coupling / first-present-petal argument for core
  directions; free-endpoint recolouring for petal pairs with an endpoint outside V(K); constant 2(1 + alpha)/alpha.
  Still open: petals with a pair inside V(K); there per-direction domination is false (double star, script mode sf),
  although the averaged ratio in that example is < 3. second AI audit: gap repaired in part, OPEN GAP for petal pairs
  inside the core. SF' is a hand proof, not machine-checked.
- Section 43, closing summary and Theorem CT60: conditional statement; not re-audited in detail because R275 makes its
  hypothesis false (the note says so itself).
- Section 44, Lemma JH (R274). (a) OK (Harris). (b) ERROR in the constant: e^(-Delta) is the wrong direction of
  1 - y <= e^(-y); counterexample D = x_1 OR (x_1 AND x_j). Repaired with kappa_j = min_t prod_near (1 - Pr[B_s | A_t^j])
  >= (1 - Delta_j)_+, or e^(-2 Delta_j) if all conditional probabilities are <= 1/2. The far-term step is correct in
  the second version given in the proof. (c) follows with omega/(kappa - pi). 'Reading' paragraph (recursive spread
  decomposition): a plan, not a result.
- Section 45, Lemma LCT (R275, F165). Lower bound on the discrepancy: OK, with Pr[p in W] = min(1, c p0/(q Delta)).
  Host side: the last line of the proof is not a computation; by Russo avg_H Inf <= 1/(Delta |H|), attained up to a
  constant, so the stated O(1/(q Delta m^2)) is too small by q; failure factor of (*) is of order m/q. The simulated
  host influences (5.2e-07 etc.) are underestimates by about 20 (exact via Russo for m = 1000: jump of E g_v about 0.75
  over Delta = 0.2, |H| about 3.3e5, so about 1.1e-05). MINOR; F165 stands: second AI audit: no gap found for the
  refutation of (*) on the giant-part witness.
- Section 46, Lemma GRAM (R276). (a) OK. (b) MINOR / false as written: mu must be supported on parts adjacent to a
  (counterexample: p_ac = p_bc = 1, p_ab = 0). SPW criterion eps <= p(1 - 1/q): OK. K_r ratio (eps/p)^r q/(q - r): OK;
  '< 1' needs q >= 3 or eps < p/2. Numbers checked by hand: 0.25^2 * 0.7 * 1200 = 52.5 and 0.25 * 0.6 * 0.525 * 1200
  = 94.5 (means; reported maxima 71.4 and 112.2 are consistent), first moment 210^4 * 0.25^8 * 0.6^6 = 1.38e+03.
- Section 47, Lemma DOM (R277): OK. Checked the injection and ran 902 random rooted patterns (<= 4 extras, q in 3..6):
  0 violations, bound attained (ratio/bound = 1.000). Consequence (1) is limited to rooted pattern counts with
  d_u <= q/2. The auditor tried to break SPW with other cheap monotone local tests (iterated degree thresholds into
  the common neighbourhood, reference-vertex guesses of the parts) and found none; this is not a proof of anything.
- Section 48, Lemma UNI (R278): OK; needs rho <= 1 for the second inequality. Independent exact C_P: same maxima
  (q = 4: 1.000, 0.568, 0.528, 0.550; q = 6: 1.000, 0.524, 0.479; rho = 0.8: 1.000, 0.926, 1.043, 1.715).

Tests.

    $ python3 audits/scripts/audit_r1184_r1189_spw.py all
    JH (a): violations 0
    JH (b) as stated (e^-Delta): violations 1647 of 14118 host directions
       largest violation 0.0920: terms [[1, 4, 6], [0, 6], [0], [0, 1]] probs ['1/2', '3/4', '1/2', '3/4', '1/4', '1/2', '0'] direction 1
    JH (b) corrected (prod(1-y) and (1-Delta)_+): violations 0
    JH (b) with e^(-2 Delta) when all y <= 1/2: violations 0 of 9222
    explicit: D = x1 OR (x1 AND xj), p = 1/2: influence of j = 0, stated bound = w e^-1 cr = 0.0920
    UNI q=4 wa=0.3 rho=0.5: 2 vertices: max C_P = 1.000; degree <= q/2: 1 graphs, violations of first bound 0, max C_P/bound 0.136
    UNI q=4 wa=0.3 rho=0.5: 3 vertices: max C_P = 0.568; degree <= q/2: 4 graphs, violations of first bound 0, max C_P/bound 0.087
    UNI q=4 wa=0.3 rho=0.5: 4 vertices: max C_P = 0.528; degree <= q/2: 15 graphs, violations of first bound 0, max C_P/bound 0.072
    UNI q=4 wa=0.3 rho=0.5: 5 vertices: max C_P = 0.550; degree <= q/2: 72 graphs, violations of first bound 0, max C_P/bound 0.071
    UNI q=6 wa=0.3 rho=0.5: 2 vertices: max C_P = 1.000; degree <= q/2: 1 graphs, violations of first bound 0, max C_P/bound 0.142
    UNI q=6 wa=0.3 rho=0.5: 3 vertices: max C_P = 0.524; degree <= q/2: 4 graphs, violations of first bound 0, max C_P/bound 0.087
    UNI q=6 wa=0.3 rho=0.5: 4 vertices: max C_P = 0.479; degree <= q/2: 38 graphs, violations of first bound 0, max C_P/bound 0.074
    UNI q=4 wa=0.3 rho=0.8: 2 vertices: max C_P = 1.000; degree <= q/2: 1 graphs, violations of first bound 0, max C_P/bound 0.179
    UNI q=4 wa=0.3 rho=0.8: 3 vertices: max C_P = 0.926; degree <= q/2: 4 graphs, violations of first bound 0, max C_P/bound 0.140
    UNI q=4 wa=0.3 rho=0.8: 4 vertices: max C_P = 1.043; degree <= q/2: 15 graphs, violations of first bound 0, max C_P/bound 0.114
    UNI q=4 wa=0.3 rho=0.8: 5 vertices: max C_P = 1.715; degree <= q/2: 72 graphs, violations of first bound 0, max C_P/bound 0.111
    UNI rho=2 (outside SPW range), star K_{1,3}, q=6: C_P = 1.234, second bound 2 max(1,1/rho)/(wa(1-wa)) = 9.524, first bound = 3.567
    DOM: 902 rooted patterns with d_u <= q/2: violations 0, max (ratio/bound) 1.000; max planted/host ratio seen with d_u > q/2: inf
    DOM remark: K_r count ratio (eps/p)^r q/(q-r) at eps = p/2, q = 2, r = 1 equals 1.0 (not < 1: needs q >= 3 or eps < p/2)
    GRAM (b) as stated: mu = delta_b satisfies sum_b mu_b p_bd >= p_ad for d = a, b, c: True
       but host edges at v in a go only to part c: within-a codegree G_aa = 0.333 > G_ac = 0.000 (test fires on the planted pair only)
       with mu restricted to parts b with p_ab > 0 (here only c): p_cd >= p_ad fails at d = c: False
    SF double star r= 1: direction ab alone: (G/alpha^2)/(H/h) =      1.549 ; all directions:  1.365
    SF double star r= 5: direction ab alone: (G/alpha^2)/(H/h) =      7.478 ; all directions:  2.491
    SF double star r=10: direction ab alone: (G/alpha^2)/(H/h) =     44.589 ; all directions:  2.947
    SF double star r=20: direction ab alone: (G/alpha^2)/(H/h) =   1421.223 ; all directions:  2.979
    SF double star r=40: direction ab alone: (G/alpha^2)/(H/h) = 1406372.846 ; all directions:  2.929

    $ (cd experiments/s41 && python3 r1188_rooted_patterns.py | diff - r1188_out.txt)     # no difference in stdout

Verdict. R275, R277, R278, R276(a), R274(a): second AI audit: no gap found. R274(b), R276(b): second AI audit: gap
repaired (statements corrected). R273: second AI audit: OPEN GAP (repaired except for petal pairs inside the core).
What a later pass should look at: (1) Section 49 (Lemma HD) and later rounds; (2) machine check of auditor Lemma SF'
on a small exact model; (3) a proof or counterexample for sunflowers with petal pairs inside V(K); (4) SPW against
tests that are not pattern counts (the only evidence so far is first order).

## Pass of run 72 (2026-12-06): Sections 49 to 56 (rounds 1190 to 1197)

Audited state: blob d031fd90f8 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (HEAD 7144aa5, before the auditor revision of
run 72). Scope: Sections 49 (HD, R279), 50 (SP2, R280, gated pairs), 51 (SUB2, MS2, R281), 54 (DNF-SPW, R282),
55 (LAM, R283), 56 (GRP, R284) read line by line; Sections 52, 53 (computations) read only, scripts not rerun.
Not reread: Theorem MS (Section 34) under MS2; Lemma JH under R282 (audited in run 71).

Findings.
- Lemma HD (R279): OK. Conditional law of a neighbour x of u given all other labels: part 0 excluded (u is in part 0),
  uniform on the dense parts not used by the other neighbours of x, at least q - (deg x - 1) >= q/2 + 1 of them. The
  product (1 - 2/q)^(d_u) follows by conditioning on events of the other vertices. Host transfer and symmetry as in DOM.
  Extension of UNI after the proof: correct, constant (norm/(w_a (1 - w_a))) rho^(d_b - 2) (1 - 2/q)^(-(d_b - 1)).
- Lemma SP2 (R280): GAP in the proof, repaired. The author bounds the point mass of Bin(h1, p) + Bin(h2, rho p) given p
  by the maximal point mass of one summand and then applies the Beta integral, which is valid for a FIXED point only;
  the integral of the supremum is of order h^(-1/2). Auditor Lemma PM (written in the proof file): for independent
  Bernoulli(c_i p), rho <= c_i <= 1, int_0^1 Pr[S = k] dp <= min(1/k, 1/(rho (h - k))) <= (1 + rho)/(rho h), by
  k Pr[S = k] <= d/dp Pr[S >= k] and (h - k) Pr[S = k] <= (1/rho) d/dp Pr[S >= k + 1]. So SP2 is proved with constant
  4 instead of 2; exact grid: constant 1 suffices in all 13176 cases (stated constant true numerically, unproved).
- Gated-pair tests (Section 50): MINOR (independence over S and ideal gate assumed in the displayed formula; the O(1/n)
  conclusion needs only Pr[exactly one] <= 1).
- SUB2 / MS2 (R281): the rates and the shift were rederived: OK. Scope limit: Theorem MS not reread.
- Theorem DNF-SPW (R282): read only; inherits kappa of run 71 and the 1 + o(1) below.
- Lemma LAM (R283): OK; MINOR: 1 + o(1) from |G_a| and n_beta in the iid-label limit; rho <= 1.
- Lemma GRP (R284): OK; MINOR: the (1 - p_j) factor goes in the favourable direction in the Russo step, and reappears
  as C_g <= C_UNI/(1 - p1) for singleton groups.

Tests (audits/scripts/audit_r1190_r1197_spw.py, about 1 minute in total):

    $ for m in hd sp2 sup; do python3 audit_r1190_r1197_spw.py $m; done
    HD: 503 patterns, max d_u 5, 0 violations, max (ratio/bound) = 0.8000
    SP2: 13176 cases (rho, h1, h2 <= 12, k): auditor bound min(1/k, 1/(rho(h-k))) holds, max ratio 0.9600
         max of I*rho*(h+2)/2 = 0.7500 at (Fraction(1, 1), 0, 1, 0) (<= 1 means the stated constant 2/(rho(h+2)) holds on the grid)
         max of I*rho*(h+1)   = 1.0000
    h =    4: int max_j Pr[Bin(h,p)=j] dp = 0.5021, 1/(h+1) = 0.2000, ratio 2.5
    h =   16: int max_j Pr[Bin(h,p)=j] dp = 0.2858, 1/(h+1) = 0.0588, ratio 4.9
    h =   64: int max_j Pr[Bin(h,p)=j] dp = 0.1505, 1/(h+1) = 0.0154, ratio 9.8
    h =  256: int max_j Pr[Bin(h,p)=j] dp = 0.0769, 1/(h+1) = 0.0039, ratio 19.8

Verdict. R279, R281 (steps specific to SPW), R283, R284: second AI audit: no gap found. R280: second AI audit: gap
repaired (constant 4, Lemma PM). R282: not independently rederived.
What a later pass should look at: (1) rounds after 1197 (Section 57 on); (2) a proof of the constant 1/(rho (h + 1))
in Lemma PM; (3) the SPW analogue of Claim GR (numerical only); (4) Theorem MS (Section 34) reread against MS2;
(5) R282 rederived from JH with the label-dependent weights; (6) STATUS_ROUTE_B_CLAUDE.md and JOINT_MILESTONE_B.md.

## Pass of run 73 (2026-12-06): Sections 57 to 63 (rounds 1198 to 1204)
Audited text: blob d6645fa58c of proofs/MILESTONE_B_FILTERS_CLAUDE.md before the auditor revision of run 73 (HEAD 509391a).
Scope: Sections 57 (REC, R285), 58 (ADD, R286), 59 (F166), 60 (F167, C1201), 61 to 63 (VTW computations) read line by
line. Section 64 (round 1205) arrived during the run: NOT audited. Simulations r1199, r1203 and the searches r1202,
r1204 were not rerun (numpy unavailable); the six circulant examples quoted in the text were recomputed.

Findings.
- Lemma REC (R285): GAP, open. Claim: C(level l) <= C(level l+1) / kappa_l, kappa_l >= 1 - Delta_l - pi_l, hence
  disc <= C_UNI prod_l (1 - Delta_l - pi_l)^(-1) Lambda_top / (Delta n_beta). The proof drops the label-weight factor
  omega_l of JH (c) ('absorbed'). Example E2: D = OR of all pairs inside V0 (|V0| = r), L = 1. Terms are distinct
  single pairs: no near terms, so Delta = Pi = 0, kappa = 1; C_edge = 1. Exact C(level 0) (planted creation rate over
  Russo-weighted host pivotal rate, the smaller of the two possible readings of the host rate): see output below;
  it grows like 1.5^r. Reason: w(L) = Pr[D = 0 | L] is largest when V0 lies in the sparse part, where V0 has no host
  pair at all. So the recursion step is false; with omega_l restored one gets R282 for L = 1 and nothing written for
  L >= 2 (core creations, where the planted pair lies in the core S and a link must already be satisfied, are not
  treated by the proof). The final inequality is not refuted by E2 (n disc = O(1) there). Not repaired: I see no
  argument that gives the final inequality without omega.
- Lemma ADD (R286): ERROR. (1) Counterexample E1, D = [deg_W(u) >= t] OR [deg_W(v) >= t] OR x_uv as a one-level
  hierarchy (top core empty, links = terms). Planted side: the pair uv, u, v sparse, both gates off: n disc >=
  1 - 2 Pr[Bin(h, a0(p1)) >= t], a0 = (1 - w_a) rho p. Host pivotal directions: uv with a dense endpoint whose gate
  is off (<= 2 (1 - w_a) Pr[Bin(h, a1(p0)) < t], a1 = w_a rho p + (1 - w_a - w) p), or a pair uw / vw with
  deg_(W - w) = t - 1 exactly (2h pairs, each <= w_a Pr[Bin(h-1, a0(p1)) >= t-1] + (1 - w_a) Pr[Bin(h-1, a1(p0)) <=
  t-1]). Err: non-pivotal planted creations, bounded by ALL planted creations of star terms with multiplicity,
  2h C(h-1, t-1) a0(p1)^(t-1), plus uv created while a gate is on. All bounds are monotone in p, so they hold on the
  whole interval. Term constants: C_edge = 1; C_star <= norm/(rho w_a (1 - w_a)) (leave the centre sparse and move
  the leaf; each planted labelling maps to host labellings of weight ratio (1 - w_a)/w_a and Russo weight rho).
  Output below: for h = 200 and 400 the inequality of ADD fails by many orders of magnitude even with the constant
  C_UNI/(1 - p1). For rho = 1/2 the multiplicity term makes Err exponentially large and the inequality is void, not
  violated: the Lemma has no content in either regime for gated DNFs. (2) The Russo identity for the pivotal count is
  false (non-monotone count; two sibling pairs: integral of sum_j piv = 1, Lambda^piv(1) = 0). Correct: sum_j beta_j
  piv_l(j) <= d Lambda_l / dp, i.e. LAM / GRP. What survives: disc <= sum_l (planted pivotal creation rates).
- Section 59 (F166), Section 60 (F167, C1201): no error found in the negative statements; they are heuristic
  ('cannot be proved by any argument that ...' is an opinion, not a theorem). F166 already invalidates ADD, which
  the text does not say. MINOR on creation versus pivotal in the posterior-odds formula.
- Section 61: twin statement correct (simpler proof noted); 'probability bounded below' unproved (candidate only).
- Sections 61 to 63: quoted circulants recomputed, all agree (output below).

Tests. python3 audits/scripts/audit_r1198_r1204_spw.py rec
E2: q=4 w_a=3/10 rho=1/2 p=3/5; C_UNI=19.05; C_edge=1; Delta=Pi=0
  r= 2  n*disc=1.0000e+00  n*host=1.0000e+00  C(level 0)=     1.000  omega=2.500e+00
  r= 3  n*disc=1.9290e+00  n*host=1.1779e+00  C(level 0)=     1.638  omega=1.562e+01
  r= 4  n*disc=1.7926e+00  n*host=6.8279e-01  C(level 0)=     2.625  omega=2.441e+02
  r= 5  n*disc=1.0804e+00  n*host=2.6127e-01  C(level 0)=     4.135  omega=3.815e+03
  r= 6  n*disc=4.8967e-01  n*host=7.6053e-02  C(level 0)=     6.438  omega=1.490e+05
  r= 7  n*disc=1.8464e-01  n*host=1.8489e-02  C(level 0)=     9.986  omega=1.455e+07
  r= 8  n*disc=6.2430e-02  n*host=4.0237e-03  C(level 0)=    15.515  omega=3.553e+09
  r= 9  n*disc=1.9977e-02  n*host=8.2768e-04  C(level 0)=    24.136  omega=8.674e+11
  r=10  n*disc=6.2651e-03  n*host=1.6773e-04  C(level 0)=    37.352  omega=5.294e+14
  r=11  n*disc=1.9629e-03  n*host=3.4392e-05  C(level 0)=    57.076  omega=8.078e+17
  r=12  n*disc=6.1958e-04  n*host=7.2188e-06  C(level 0)=    85.829  omega=3.081e+21
  r=13  n*disc=1.9747e-04  n*host=1.5524e-06  C(level 0)=   127.202  omega=1.175e+25
  r=14  n*disc=6.3516e-05  n*host=3.4066e-07  C(level 0)=   186.452  omega=1.121e+29

python3 audits/scripts/audit_r1198_r1204_spw.py add
E1: q=4 w_a=3/10 rho=1/10 p in [11/20,13/20]; C_edge=1, C_star<=19.50, generous constant C_UNI/(1-p1)=272.1
  h= 50 t= 7: n*disc >= 0.985555;  n*host_piv <= 2.137e+00;  n*Err <= 1.242e+01;  C*host+Err <= 5.939e+02;  ADD violated: False
  h=100 t=15: n*disc >= 0.999905;  n*host_piv <= 6.801e-02;  n*Err <= 1.239e+00;  C*host+Err <= 1.974e+01;  ADD violated: False
  h=200 t=30: n*disc >= 1.000000;  n*host_piv <= 1.100e-04;  n*Err <= 2.971e-02;  C*host+Err <= 5.965e-02;  ADD violated: True
  h=400 t=60: n*disc >= 1.000000;  n*host_piv <= 3.341e-10;  n*Err <= 1.204e-05;  C*host+Err <= 1.213e-05;  ADD violated: True

python3 audits/scripts/audit_r1198_r1204_spw.py vtw
  C_17([1, 2, 3, 4, 5, 8]): omega=6, k=7, K_k-saturated=True, codegree margin=0, triangle margin=0
  C_18([1, 2, 4, 5, 6, 7, 9]): omega=6, k=7, K_k-saturated=True, codegree margin=0, triangle margin=1
  C_13([1, 2, 3, 5]): omega=4, k=5, K_k-saturated=True, codegree margin=0, triangle margin=-2
  C_31([1, 2, 3, 4, 6, 8, 12, 14, 15]): omega=5, k=6, K_k-saturated=True, codegree margin=1, triangle margin=0
  C_33([2, 3, 4, 6, 7, 10, 11, 12, 14, 16]): omega=6, k=7, K_k-saturated=True, codegree margin=1, triangle margin=3
  C_35([2, 5, 6, 7, 8, 9, 11, 13, 15, 16, 17]): omega=7, k=8, K_k-saturated=True, codegree margin=3, triangle margin=12

Verdict. R285: second AI audit: OPEN GAP (recursion step false; final bound unproved). R286: second AI audit: ERROR
(false as stated; counterexample E1). F166, F167, C1201, VTW examples: second AI audit: no gap found within the scope
above.
What a later pass should look at: (1) Section 64 and later rounds (VTW, cyclotomic hosts: recompute the quoted hosts
with mode vtw extended to Paley-type graphs); (2) whether any later text uses R285 / R286 as proved; (3) an honest
replacement of ADD (absolute bounds on the planted side for label-gated configurations); (4) items left from run 72.


## Audit pass 2026-12-06 (run 74): Sections 64 to 69 (rounds 1205 to 1210, cyclotomic VTW hosts)
Audited blob: 7306c97c898d (HEAD 1497fa1 at the start of the run). Scope: Sections 64 to 69 read completely; these are
computations plus short reasoning, no numbered lemma. Method: independent recomputation from the definitions (own
Cayley-graph construction, own clique code in C, own rooted K_r counts), without reading experiments/s41/r1205..r1210.
Also read: the round 1205 to 1210 entries of STATUS_ROUTE_B_CLAUDE.md and JOINT_MILESTONE_B.md (they agree with the note
and do not overstate; R285 / R286 are not used as proved).

Findings by section.
- Section 64 (r1205). OK for the quoted hosts: p = 61, d = 6: k = 15, margins 1, 30; p = 97: k = 20, margins 2, 106;
  p = 71, d = 5, four of five classes: k = 15, margins 3, 97, all five omissions (isomorphic). Reasoning (automorphisms
  x -> a x, complement = GP(p, 6)) OK. MINOR: the cited sqrt(p) bounds are for cliques of GP(p, 6), not for w(H_p);
  replaced by the Hoffman bound (revision item 3). NOT rerun: the totals 224 / 64.
- Section 65 (r1206). OK: all 32 rooted counts (r = 1..4 at p = 61, 97, 109, 157) agree exactly. The 'towards a proof'
  paragraph is a heuristic; sharpened by auditor Lemma CM (codegree margin = max_(e != 0) (e,e) - (0,0) - 2, proved,
  checked on 27 hosts).
- Section 66 (r1207). OK: w = 14, 16, 19, 20 and common-neighbourhood cliques 13, 14, 18, 19 at p = 61, 73, 97, 109
  (73 not saturated). First-moment formula checked by hand: N_H B^(k-2) p_d^(C(k,2)-1) >= 1 iff
  B >= p_d^(-(k+1)/2) N_H^(-1/(k-2)) exactly, since (C(k,2) - 1)/(k - 2) = (k + 1)/2. X is K_k-free because blobs are
  independent and w(H) = k - 1. OK.
- Section 67 (r1208). OK: all 15 rows of the two-class table agree (with the smallest primitive root). MINOR: the class
  named as saturated depends on the primitive root (revision item 4). Symmetry breaking w = 2 + max over class
  representatives is valid (vertex-transitive, subgroup of d-th powers fixes 0 and is transitive on each class).
- Section 68 (r1209, F168). OK: w, saturation, both margins agree at q = 25, 49, 121 (seven hosts). Added: closed form
  of the codegree margin -(d - 2)(r + 1)/d - 1 from Lemma CM and uniform cyclotomy (quoted), verified also at
  q = 121, d = 12 and q = 169. The 'Reason (heuristic)' paragraph is thereby made precise for the codegree.
- Section 69 (r1210). OK: all 17 completed hosts agree (w, saturation, signs and the quoted margins); the count
  5 + 5 + 5 + 2 = 17 is right. Codegree margins of the six d = 6 timeouts given by Lemma CM (revision item 1).
MINOR (wording): rooted-triangle versus rooted-edge naming; margins are one-sided (revision item 5).

Tests run (gcc -O2 -o mc audits/scripts/audit_r1205_r1210_clique.c; then
python3 audits/scripts/audit_r1205_r1210_cyclotomic.py ./mc <mode> 100; total under one minute).

mode rooted:
61 {'nonedge': [41, 684, 6163, 33521], 'edgemax': [42, 714, 6502, 35349], 'margin': [1, 30, 339, 1828]}
97 {'nonedge': [65, 1747, 25871, 237207], 'edgemax': [67, 1853, 28168, 264169], 'margin': [2, 106, 2297, 26962]}
109 {'nonedge': [75, 2291, 37945, 383293], 'edgemax': [77, 2433, 41978, 444582], 'margin': [2, 142, 4033, 61289]}
157 {'nonedge': [105, 4600, 112540, 1734220], 'edgemax': [111, 5124, 131494, 2114070], 'margin': [6, 524, 18954, 379850]}

mode single:
p 37 d 6 w 9 2sqrt(p) 12.2 {'nonedge': [27, 281], 'edgemax': [25, 238], 'margin': [-2, -43], 'cn_clique': 8, 'saturated': True}
p 61 d 6 w 14 2sqrt(p) 15.6 {'nonedge': [41, 684], 'edgemax': [42, 714], 'margin': [1, 30], 'cn_clique': 13, 'saturated': True}
p 73 d 6 w 16 2sqrt(p) 17.1 {'nonedge': [51, 1048], 'edgemax': [50, 1003], 'margin': [-1, -45], 'cn_clique': 14, 'saturated': False}
p 97 d 6 w 19 2sqrt(p) 19.7 {'nonedge': [65, 1747], 'edgemax': [67, 1853], 'margin': [2, 106], 'cn_clique': 18, 'saturated': True}
p 109 d 6 w 20 2sqrt(p) 20.9 {'nonedge': [75, 2291], 'edgemax': [77, 2433], 'margin': [2, 142], 'cn_clique': 19, 'saturated': True}
p 157 d 6 w 26 2sqrt(p) 25.1 {'nonedge': [105, 4600], 'edgemax': [111, 5124], 'margin': [6, 524], 'cn_clique': 24, 'saturated': False}
p 41 d 4 w 10 2sqrt(p) 12.8 {'nonedge': [21, 166], 'edgemax': [23, 190], 'margin': [2, 24], 'cn_clique': 8, 'saturated': False}
p 73 d 4 w 11 2sqrt(p) 17.1 {'nonedge': [42, 623], 'edgemax': [41, 594], 'margin': [-1, -29], 'cn_clique': 10, 'saturated': True}
p 89 d 4 w 13 2sqrt(p) 18.9 {'nonedge': [48, 856], 'edgemax': [51, 961], 'margin': [3, 105], 'cn_clique': 12, 'saturated': True}
p 97 d 4 w 15 2sqrt(p) 19.7 {'nonedge': [51, 998], 'edgemax': [55, 1135], 'margin': [4, 137], 'cn_clique': 13, 'saturated': False}
p 113 d 4 w 13 2sqrt(p) 21.3 {'nonedge': [66, 1549], 'edgemax': [63, 1411], 'margin': [-3, -138], 'cn_clique': 11, 'saturated': False}
p 137 d 4 w 10 2sqrt(p) 23.4 {'nonedge': [81, 2338], 'edgemax': [75, 1978], 'margin': [-6, -360], 'cn_clique': 9, 'saturated': True}
p 193 d 4 w 14 2sqrt(p) 27.8 {'nonedge': [111, 4474], 'edgemax': [109, 4316], 'margin': [-2, -158], 'cn_clique': 13, 'saturated': True}
p 233 d 4 w 19 2sqrt(p) 30.5 {'nonedge': [126, 6049], 'edgemax': [133, 6685], 'margin': [7, 636], 'cn_clique': 18, 'saturated': True}
p 241 d 4 w 13 2sqrt(p) 31.0 {'nonedge': [141, 7181], 'edgemax': [133, 6356], 'margin': [-8, -825], 'cn_clique': 12, 'saturated': True}
p 257 d 4 w 19 2sqrt(p) 32.1 {'nonedge': [144, 7690], 'edgemax': [147, 8017], 'margin': [3, 327], 'cn_clique': 17, 'saturated': False}
p 281 d 4 w 21 2sqrt(p) 33.5 {'nonedge': [156, 9106], 'edgemax': [161, 9673], 'margin': [5, 567], 'cn_clique': 18, 'saturated': False}

mode double:
p 61 omit [0, 1] k 8 {0: False, 1: True}
p 61 omit [0, 2] k 11 {0: False, 2: False}
p 61 omit [0, 3] k 9 {0: False, 3: False}
p 73 omit [0, 1] k 13 {0: False, 1: True}
p 73 omit [0, 2] k 10 {0: False, 2: False}
p 73 omit [0, 3] k 9 {0: False, 3: False}
p 97 omit [0, 1] k 11 {0: True, 1: True}
p 97 omit [0, 2] k 12 {0: False, 2: True}
p 97 omit [0, 3] k 9 {0: True, 3: True}
p 109 omit [0, 1] k 13 {0: False, 1: True}
p 109 omit [0, 2] k 11 {0: False, 2: False}
p 109 omit [0, 3] k 10 {0: True, 3: True}
p 157 omit [0, 1] k 13 {0: False, 1: True}
p 157 omit [0, 2] k 14 {0: False, 2: False}
p 157 omit [0, 3] k 12 {0: True, 3: True}

mode p71:
p 71 d 5 omit 0 w 14 {'nonedge': [43, 735], 'edgemax': [46, 832], 'margin': [3, 97], 'cn_clique': 13, 'saturated': True}
p 71 d 5 omit 1 w 14 {'nonedge': [43, 735], 'edgemax': [46, 832], 'margin': [3, 97], 'cn_clique': 13, 'saturated': True}
p 71 d 5 omit 2 w 14 {'nonedge': [43, 735], 'edgemax': [46, 832], 'margin': [3, 97], 'cn_clique': 13, 'saturated': True}
p 71 d 5 omit 3 w 14 {'nonedge': [43, 735], 'edgemax': [46, 832], 'margin': [3, 97], 'cn_clique': 13, 'saturated': True}
p 71 d 5 omit 4 w 14 {'nonedge': [43, 735], 'edgemax': [46, 832], 'margin': [3, 97], 'cn_clique': 13, 'saturated': True}

mode square:
q 25 d 3 w 5 {'nonedge': [12, 36], 'edgemax': [9, 18], 'margin': [-3, -18], 'cn_clique': 3, 'saturated': False} predicted codegree margin -3
q 25 d 6 w 5 {'nonedge': [20, 150], 'edgemax': [15, 75], 'margin': [-5, -75], 'cn_clique': 4, 'saturated': True} predicted codegree margin -5
q 49 d 4 w 7 {'nonedge': [30, 300], 'edgemax': [25, 200], 'margin': [-5, -100], 'cn_clique': 5, 'saturated': False} predicted codegree margin -5
q 49 d 8 w 7 {'nonedge': [42, 735], 'edgemax': [35, 490], 'margin': [-7, -245], 'cn_clique': 6, 'saturated': True} predicted codegree margin -7
q 121 d 3 w 11 {'nonedge': [56, 966], 'edgemax': [51, 792], 'margin': [-5, -174], 'cn_clique': 7, 'saturated': False} predicted codegree margin -5
q 121 d 4 w 11 {'nonedge': [72, 1828], 'edgemax': [65, 1471], 'margin': [-7, -357], 'cn_clique': 8, 'saturated': False} predicted codegree margin -7
q 121 d 6 w 11 {'nonedge': [90, 3240], 'edgemax': [81, 2592], 'margin': [-9, -648], 'cn_clique': 9, 'saturated': False} predicted codegree margin -9
q 121 d 12 w 11 {'nonedge': [110, 5445], 'edgemax': [99, 4356], 'margin': [-11, -1089], 'cn_clique': 10, 'saturated': True} predicted codegree margin -11
q 169 d 7 w None {'nonedge': [132, 7260], 'edgemax': [121, 6050], 'margin': [-11, -1210]} predicted codegree margin -11
q 169 d 14 w None {'nonedge': [156, 11154], 'edgemax': [143, 9295], 'margin': [-13, -1859]} predicted codegree margin -13

mode cm:
p 37 d 6 diag cyclotomic numbers [2, 0, 2, 0, 0, 1] non-edge codegree 27 edge codegrees by class [24, 23, 23, 25, 23] margin -2 = max(e,e) - (0,0) - 2 = -2
p 61 d 6 diag cyclotomic numbers [0, 2, 0, 2, 2, 3] non-edge codegree 41 edge codegrees by class [42, 41, 41, 39, 41] margin 1 = max(e,e) - (0,0) - 2 = 1
p 73 d 6 diag cyclotomic numbers [2, 0, 2, 2, 3, 2] non-edge codegree 51 edge codegrees by class [49, 50, 49, 49, 47] margin -1 = max(e,e) - (0,0) - 2 = -1
p 97 d 6 diag cyclotomic numbers [0, 4, 1, 4, 4, 2] non-edge codegree 65 edge codegrees by class [65, 67, 67, 64, 67] margin 2 = max(e,e) - (0,0) - 2 = 2
p 109 d 6 diag cyclotomic numbers [2, 6, 4, 3, 2, 0] non-edge codegree 75 edge codegrees by class [71, 73, 74, 75, 77] margin 2 = max(e,e) - (0,0) - 2 = 2
p 157 d 6 diag cyclotomic numbers [0, 8, 6, 5, 4, 2] non-edge codegree 105 edge codegrees by class [105, 107, 108, 109, 111] margin 6 = max(e,e) - (0,0) - 2 = 6
p 181 d 6 diag cyclotomic numbers [2, 6, 2, 6, 6, 7] non-edge codegree 123 edge codegrees by class [126, 125, 125, 121, 125] margin 3 = max(e,e) - (0,0) - 2 = 3
p 193 d 6 diag cyclotomic numbers [6, 4, 5, 4, 4, 8] non-edge codegree 135 edge codegrees by class [135, 131, 131, 132, 131] margin 0 = max(e,e) - (0,0) - 2 = 0
p 229 d 6 diag cyclotomic numbers [12, 8, 6, 5, 4, 2] non-edge codegree 165 edge codegrees by class [153, 155, 156, 157, 159] margin -6 = max(e,e) - (0,0) - 2 = -6
p 241 d 6 diag cyclotomic numbers [6, 6, 5, 6, 6, 10] non-edge codegree 167 edge codegrees by class [169, 165, 165, 164, 165] margin 2 = max(e,e) - (0,0) - 2 = 2
p 277 d 6 diag cyclotomic numbers [0, 6, 8, 9, 10, 12] non-edge codegree 185 edge codegrees by class [195, 193, 192, 191, 189] margin 10 = max(e,e) - (0,0) - 2 = 10
p 313 d 6 diag cyclotomic numbers [12, 6, 11, 6, 6, 10] non-edge codegree 221 edge codegrees by class [217, 213, 213, 218, 213] margin -3 = max(e,e) - (0,0) - 2 = -3
p 41 d 4 diag cyclotomic numbers [0, 2, 3, 4] non-edge codegree 21 edge codegrees by class [23, 22, 21] margin 2 = max(e,e) - (0,0) - 2 = 2
p 73 d 4 diag cyclotomic numbers [5, 2, 4, 6] non-edge codegree 42 edge codegrees by class [41, 39, 37] margin -1 = max(e,e) - (0,0) - 2 = -1
p 89 d 4 diag cyclotomic numbers [3, 4, 6, 8] non-edge codegree 48 edge codegrees by class [51, 49, 47] margin 3 = max(e,e) - (0,0) - 2 = 3
p 97 d 4 diag cyclotomic numbers [2, 8, 7, 6] non-edge codegree 51 edge codegrees by class [53, 54, 55] margin 4 = max(e,e) - (0,0) - 2 = 4
p 113 d 4 diag cyclotomic numbers [9, 4, 6, 8] non-edge codegree 66 edge codegrees by class [63, 61, 59] margin -3 = max(e,e) - (0,0) - 2 = -3
p 137 d 4 diag cyclotomic numbers [12, 6, 7, 8] non-edge codegree 81 edge codegrees by class [75, 74, 73] margin -6 = max(e,e) - (0,0) - 2 = -6
p 193 d 4 diag cyclotomic numbers [14, 8, 11, 14] non-edge codegree 111 edge codegrees by class [109, 106, 103] margin -2 = max(e,e) - (0,0) - 2 = -2
p 233 d 4 diag cyclotomic numbers [9, 18, 16, 14] non-edge codegree 126 edge codegrees by class [129, 131, 133] margin 7 = max(e,e) - (0,0) - 2 = 7
p 241 d 4 diag cyclotomic numbers [20, 12, 13, 14] non-edge codegree 141 edge codegrees by class [133, 132, 131] margin -8 = max(e,e) - (0,0) - 2 = -8
p 257 d 4 diag cyclotomic numbers [15, 12, 16, 20] non-edge codegree 144 edge codegrees by class [147, 143, 139] margin 3 = max(e,e) - (0,0) - 2 = 3
p 281 d 4 diag cyclotomic numbers [15, 22, 18, 14] non-edge codegree 156 edge codegrees by class [153, 157, 161] margin 5 = max(e,e) - (0,0) - 2 = 5
p 313 d 4 diag cyclotomic numbers [14, 24, 21, 18] non-edge codegree 171 edge codegrees by class [173, 176, 179] margin 8 = max(e,e) - (0,0) - 2 = 8
p 71 d 5 diag cyclotomic numbers [0, 2, 2, 4, 5] non-edge codegree 43 edge codegrees by class [46, 45, 43, 43] margin 3 = max(e,e) - (0,0) - 2 = 3
p 101 d 5 diag cyclotomic numbers [0, 6, 4, 6, 3] non-edge codegree 61 edge codegrees by class [62, 65, 63, 65] margin 4 = max(e,e) - (0,0) - 2 = 4
p 131 d 5 diag cyclotomic numbers [6, 4, 8, 2, 5] non-edge codegree 85 edge codegrees by class [82, 79, 85, 81] margin 0 = max(e,e) - (0,0) - 2 = 0

Verdict. Sections 64 to 69: second AI audit: no gap found (computations reproduced; five MINOR remarks added to the
proof file as 'Auditor revision, run 74'; the totals 224 / 64 not rerun).
What a later pass should look at: (1) Section 70 (round 1211, R287 Lemma VLAM) and later; (2) the totals 224 / 64 of
Section 64; (3) the Baumert-Mills-Ward formula quoted in revision item 2 against the source (sign convention), and a
proof that w = r in square order; (4) r1203-type optimised tests if they are run on cyclotomic blow-ups.

## Audit pass 2026-12-06 (run 74, second part): Section 70 (round 1211, Lemma VLAM, R287)
Audited blob: the version of commit c5d4ce7 (Section 70 as added by round 1211). Scope: Section 70 complete.
Lemma VLAM, rederivation. Model: balanced uniformly random labels l: [m] -> V(H), N = |H|, X has each pair uv with
l(u) l(v) in E(H) independently with probability p; planted pair e uniform among the n_pl pairs of planted type.
(1) D(X + e) - D(X) <= #{t : e in T_t, T_t - e subset of X}: union bound, D monotone. OK.
(2) Pr[e = ab, T - ab in X] = E[ 1[l(a) l(b) planted type] / n_pl * p^(|T|-1) 1[labels map T - ab into E(H)] ]
    = p^(|T|-1) / C(m,2) * avg_{x in non-edge orbital} hom(P - ab; 0, x) / N^(v-2) * (1 + O(v^2 N/m)),
    using vertex-transitivity for a -> 0 and n_pl = Pr[planted type] C(m,2) (deterministic for balanced labels).
(3) Russo for lambda(p) = sum_t p^|T_t| Pr[labels map T_t into E(H)]: d lambda/dp = sum_t sum_{ab in T_t} p^(|T|-1)
    (deg/N) avg_{x in N(0)} hom(P - ab; 0, x) / N^(v-2) (1 + O(v^2 N/m)); n_H = (deg/N) C(m,2) (1 + O(N/m)).
(4) Hence sum over ab in T_t of (2) = C_P(H) * (term t of d lambda/dp) / n_H up to the factor in (1 + O(v^2 N/m)); sum
    over t, average over p uniform on [p0, p1]: disc <= C (lambda(p1) - lambda(p0)) / (Delta n_H). OK.
Findings: Lemma VLAM: OK up to MINOR (missing 1 + o(1) factor in the statement; 'injective' slip; denominator is the
average over all neighbours; patterns with hom(P, H) = 0 excluded). Remark on fixed labels: OK (trivial).
Computation: reproduced for four of the five hosts.

python3 audits/scripts/audit_r1211_vlam.py 61 6 89 4 97 6 109 6   (about two minutes)
  p 61 d 6 pattern ((0, 1), (0, 2)) C_P = 1.0000
  p 61 d 6 pattern ((0, 1), (0, 2), (1, 2)) C_P = 1.0049
  p 61 d 6 pattern ((0, 1), (0, 2), (0, 3)) C_P = 1.0000
  p 61 d 6 pattern ((0, 1), (0, 2), (1, 3)) C_P = 1.0000
  p 61 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2)) C_P = 1.0037
  p 61 d 6 pattern ((0, 1), (0, 2), (1, 3), (2, 3)) C_P = 0.9928
  p 61 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)) C_P = 1.0030
  p 61 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)) C_P = 1.0124
p 61 d 6 max C_P = 1.0124 at ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))  max rooted ratio non-edge / best edge class = 1.0000
  p 89 d 4 pattern ((0, 1), (0, 2)) C_P = 1.0000
  p 89 d 4 pattern ((0, 1), (0, 2), (1, 2)) C_P = 0.9796
  p 89 d 4 pattern ((0, 1), (0, 2), (0, 3)) C_P = 1.0000
  p 89 d 4 pattern ((0, 1), (0, 2), (1, 3)) C_P = 1.0000
  p 89 d 4 pattern ((0, 1), (0, 2), (0, 3), (1, 2)) C_P = 0.9847
  p 89 d 4 pattern ((0, 1), (0, 2), (1, 3), (2, 3)) C_P = 0.9908
  p 89 d 4 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)) C_P = 0.9718
  p 89 d 4 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)) C_P = 0.9596
p 89 d 4 max C_P = 1.0000 at ((0, 1), (0, 2))  max rooted ratio non-edge / best edge class = 1.0000
  p 97 d 6 pattern ((0, 1), (0, 2)) C_P = 1.0000
  p 97 d 6 pattern ((0, 1), (0, 2), (1, 2)) C_P = 0.9848
  p 97 d 6 pattern ((0, 1), (0, 2), (0, 3)) C_P = 1.0000
  p 97 d 6 pattern ((0, 1), (0, 2), (1, 3)) C_P = 1.0000
  p 97 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2)) C_P = 0.9886
  p 97 d 6 pattern ((0, 1), (0, 2), (1, 3), (2, 3)) C_P = 0.9952
  p 97 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)) C_P = 0.9800
  p 97 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)) C_P = 0.9725
p 97 d 6 max C_P = 1.0000 at ((0, 1), (0, 2))  max rooted ratio non-edge / best edge class = 1.0000
  p 109 d 6 pattern ((0, 1), (0, 2)) C_P = 1.0000
  p 109 d 6 pattern ((0, 1), (0, 2), (1, 2)) C_P = 1.0135
  p 109 d 6 pattern ((0, 1), (0, 2), (0, 3)) C_P = 1.0000
  p 109 d 6 pattern ((0, 1), (0, 2), (1, 3)) C_P = 1.0000
  p 109 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2)) C_P = 1.0101
  p 109 d 6 pattern ((0, 1), (0, 2), (1, 3), (2, 3)) C_P = 0.9940
  p 109 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)) C_P = 1.0126
  p 109 d 6 pattern ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)) C_P = 1.0206
p 109 d 6 max C_P = 1.0206 at ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))  max rooted ratio non-edge / best edge class = 1.0000

Verdict. Section 70 (R287): second AI audit: no gap found (three MINOR points recorded in the proof file).
What a later pass should look at: p = 233 constants; C_P(H) for patterns on 5 and more vertices and near K_(k-1)
(where the non-edge / edge ratio of rooted clique counts can be large); sections after 70.

## Audit pass 2026-12-06 (run 75): Sections 71 to 78 (rounds 1212 to 1219; R288 VGRP, R289 JHV, R290 LW, R291 SFV, Theorem CT63)
Audited blob: ac5e8a05b7 (proof file before the auditor revision of run 75; HEAD 7af845c).
Scope: Sections 74 to 78 read line by line, every lemma rederived and tested; Section 72 (CT63) read for logic;
Sections 71, 73 and the computations r1212 to r1216 read, NOT rerun (only the way r1215 computes Lambda was read in the
script; r1219 was read completely and its rho_pet recomputed).
Model used: host H vertex-transitive on N labels, balanced uniformly random labels (blob size B, m = N B), X has each
pair with adjacent labels independently with probability p; planted pair uniform among pairs of non-adjacent distinct
labels. Creation = E(X) = 0 and E(X + j) = 1.

Findings by lemma.
- VGRP (R288): OK. D(X + e) - D(X) <= #groups created by e; sum over host pairs of creation probabilities
  = sum (1 - p) Pr[pivotal] <= d Lambda / dp given L (L does not depend on p); integrate. MINOR: C_g is a sup over p;
  the bound is with Lambda(p1) - Lambda(p0); r1215 / r1216 report the p-average of Lambda instead (factor about 1.17
  for triangle cores), so the constants read off the proxies are about 15 per cent too large.
- JHV (R289): OK given JH (b) (audit-71 form). Planted side by Harris given L; host side JH (b); w(L) >= prod (1 - p1^e_t)
  by Harris; the ratio of averaged cr_j is a mediant of the C_P. MINOR: kappa_g <= 1 - p (factor of the term t
  itself), so kappa - pi cannot be close to 1.
- LW (R290): (a) OK. (b) GAP: the factorisation E[w'' cr_j | type] = E[w''] E[cr_j | type] (1 + o(1)) is false
  (example below: factor 1/(1 - p) for every B). Repaired with the extra factor e^(2 |V_j| lambda_*) by a coupling of
  balanced completions plus Harris. The stated final bound is not violated by the example. (b) is void for common-core
  groups (N_j = g). (c) follows with the corrected factor.
- SFV (R291): (a) OK (edge-disjoint events are independent given L). (b) ERROR: position-level bound rho_pet(H) is
  false; counterexample below on three of the four hosts tested; repaired with the factor (1 - q)^(-|Z_i|) (auditor
  Lemma SFV' in the proof file). (c) OK with worst-case rho_cod and independent petal labels; averaged rho_cod not
  refuted for s = 1. (d) to be read with the corrected (b); group-level violation of (d) not decided. Outline on
  nested sunflowers: not a proof; depth-independence not established.
- CT63: conditional; sketch. The transfer of R268 / R269 to VTW ('verbatim') was not verified and is a hidden third
  hypothesis.
- Sections 71, 73, 75: computations, not rerun; no logical step depends on them.

Why the cancellation fails (both lemmas). Balanced labels are a sample without replacement. A function of the labels
of ALL remaining vertices (w'' or F_i) can see the count vector of the labels already used: if every remaining vertex
carries a term whose compatibility depends on its label, the number of compatible terms is a deterministic function of
the labels of the conditioned vertices. Conditioning on the type of j changes that number by a bounded amount, hence
the weight by a bounded FACTOR, independent of m.

Tests (python3, standard library).
python3 audits/scripts/audit_r1215_r1219_vtw_groups.py sfvc      (limit B -> infinity, p1 = 0.6; n = size of the three small families)
  p=61 d=6 n=0: rho_pet=1.2564  limiting exact ratio at j=(c0,z): 1.0075
  p=61 d=6 n=200: rho_pet=1.2564  limiting exact ratio at j=(c0,z): 1.1890
  p=61 d=6 n=1000: rho_pet=1.2564  limiting exact ratio at j=(c0,z): 1.1628
  p=61 d=6 n=5000: rho_pet=1.2564  limiting exact ratio at j=(c0,z): 1.1628
  p=89 d=4 n=0: rho_pet=1.1315  limiting exact ratio at j=(c0,z): 0.9670
  p=89 d=4 n=200: rho_pet=1.1315  limiting exact ratio at j=(c0,z): 1.1879
  p=89 d=4 n=1000: rho_pet=1.1315  limiting exact ratio at j=(c0,z): 1.2316
  p=89 d=4 n=5000: rho_pet=1.1315  limiting exact ratio at j=(c0,z): 1.2316
  p=97 d=6 n=0: rho_pet=1.1572  limiting exact ratio at j=(c0,z): 0.9770
  p=97 d=6 n=200: rho_pet=1.1572  limiting exact ratio at j=(c0,z): 1.1922
  p=97 d=6 n=1000: rho_pet=1.1572  limiting exact ratio at j=(c0,z): 1.2004
  p=97 d=6 n=5000: rho_pet=1.1572  limiting exact ratio at j=(c0,z): 1.1964
  p=109 d=6 n=0: rho_pet=1.2535  limiting exact ratio at j=(c0,z): 1.0154
  p=109 d=6 n=200: rho_pet=1.2535  limiting exact ratio at j=(c0,z): 1.4588
  p=109 d=6 n=1000: rho_pet=1.2535  limiting exact ratio at j=(c0,z): 1.5101
  p=109 d=6 n=5000: rho_pet=1.2535  limiting exact ratio at j=(c0,z): 1.5101
  (rho_pet agrees with r1219_out.txt: 1.2564, 1.1315, 1.1572, 1.2535. Derivation of the limit: the named vertices
  (core, z, 3n family vertices) have iid uniform labels as B -> infinity; given them, the single-edge petals {w c2}
  with compatible label number B deg - 2 - [label(z) ~ label(c2)] - #(family vertices with label ~ label(c2)).)
python3 audits/scripts/audit_r1215_r1219_vtw_groups.py sfv       (exact at finite B, no small families; variant one = other petals {w c2}, two = {w c1, w c2})
  p=61 d=6 variant=one B=20: rho_pet(max over cores)=1.2564  exact ratio=1.0080  ratio if F cancelled=1.0027  max over cores of exact conditional ratio=1.4890
  p=61 d=6 variant=one B=2000: rho_pet(max over cores)=1.2564  exact ratio=1.0075  ratio if F cancelled=1.0015  max over cores of exact conditional ratio=1.4881
  p=89 d=4 variant=one B=2000: rho_pet(max over cores)=1.1315  exact ratio=0.9670  ratio if F cancelled=0.9752  max over cores of exact conditional ratio=1.2857
  p=97 d=6 variant=one B=2000: rho_pet(max over cores)=1.1572  exact ratio=0.9770  ratio if F cancelled=0.9827  max over cores of exact conditional ratio=1.2950
  p=109 d=6 variant=one B=20: rho_pet(max over cores)=1.2535  exact ratio=1.0157  ratio if F cancelled=1.0098  max over cores of exact conditional ratio=1.5106
  p=109 d=6 variant=one B=2000: rho_pet(max over cores)=1.2535  exact ratio=1.0154  ratio if F cancelled=1.0091  max over cores of exact conditional ratio=1.5101
  (variant two: exact ratios 0.9972, 0.9544, 0.9776, 0.9997 at B = 2000; conditional maxima 1.3982, 1.2250, 1.2415, 1.4028.)
python3 audits/scripts/audit_r1215_r1219_vtw_groups.py lw        (p = 1/2)
  p=61 d=6 B=5: [E w'' cr | planted]/[E w'' cr | host] divided by the cr ratio = 1.9988 (claimed 1 + O(1/m)); cr ratio = 1.0040
  p=61 d=6 B=50: ... = 1.9938; cr ratio = 1.0004
  p=61 d=6 B=5000: ... = 1.9932; cr ratio = 1.0000
  p=97 d=6 B=5: ... = 2.0248;  B=50: 2.0216;  B=5000: 2.0213
python3 audits/scripts/audit_r1215_r1219_vtw_groups.py core      (SFV (c), s = 1, iid labels)
  p=61 d=6: C_pat(K)=1.0049; bound with average rho_cod=1.0098; with worst-case rho_cod=1.0564; exact ratio, petal on (c0,c1): 1.0092; petal on (c0,c2): 1.0014
  p=89 d=4: C_pat(K)=0.9796; bound with average rho_cod=0.9796; with worst-case rho_cod=1.0004; exact ratio, petal on (c0,c1): 0.9585; petal on (c0,c2): 0.9752
  p=97 d=6: C_pat(K)=0.9848; bound with average rho_cod=0.9848; with worst-case rho_cod=1.0002; exact ratio, petal on (c0,c1): 0.9696; petal on (c0,c2): 0.9827
  p=109 d=6: C_pat(K)=1.0135; bound with average rho_cod=1.0272; with worst-case rho_cod=1.0706; exact ratio, petal on (c0,c1): 1.0265; petal on (c0,c2): 1.0091
  p=233 d=4: C_pat(K)=0.9618; bound with average rho_cod=0.9618; with worst-case rho_cod=0.9618; exact ratio, petal on (c0,c1): 0.9250; petal on (c0,c2): 0.9612
python3 audits/scripts/audit_r1215_r1219_vtw_groups.py conc
  max of G(a)/(rho G(b)) over random a <= rho b: 0.999885370228631

Limits of this pass. The counterexample to SFV (b) is exact in the limit B -> infinity with n fixed; no finite-B
computation with the three small families was made (it needs a contingency-table sum). The repairs (SFV', corrected
LW (b)) are short coupling arguments written by the auditor and have not been read by anyone else.

Verdict. R288, R289: second AI audit: no gap found. R290: second AI audit: gap repaired (part (b), weaker constant).
R291: second AI audit: ERROR in part (b) (counterexample), repaired with the factor (1 - q)^(-|Z_i|); (d) holds in the
corrected form only. CT63: conditional, with an unverified transfer step.
What a later pass should look at: (1) reread SFV' and the corrected LW (b); (2) a finite-B exact check of the sfvc
design; (3) whether the GROUP constant of a sunflower can exceed max(rho_pet, C_pat max(1, rho_cod)); (4) the transfer
of R268 / R269 to VTW used by CT63; (5) rerun r1215 / r1216 with Lambda(p1) - Lambda(p0); (6) sections after 78.

## Audit pass 2026-12-06 (run 75, addendum): Section 79 (round 1220, Lemma DEC, R292) and the twin-transfer test of CT63 / Section 71
Audited version: Section 79 as added by commit ccdb95b. Scope: Section 79 complete; Theorem CT63 (Section 72) and the
bearing of Section 71 tested by an explicit monotone function. Section 80 (round 1221, R293) arrived later: not audited.

Twin transfer (auditor Proposition TT, item 7 of the addendum in the proof file). Finding: ERROR in the bearing of
Section 71 and the conclusion of CT63 is false for blob size B >> polyloglog: f(X) = OR_u' (x_(u'v) AND
[codeg(u, u') >= theta]) has discrepancy about ((a' - a)/Delta) B / C(m, 2), a factor of order B above the average
host influence 1/(Delta n_H). Proof in the proof file (Chernoff for the twin certificate; B planted-type pairs
(u', v) complete the certificate when (u, v) is of planted type). Check of the proof by simulation:
python3 audits/scripts/audit_vtw_twin_transfer.py 17 1,2,3,4,5,8 30 960 5
  host C_17(...) deg 12, codegrees of distinct label pairs [7, 8, 9]; B 30, m 510, n_pl 30600, n_H 91800
  samples 960, fraction with (u, v) of planted type 0.224
  theta 57 (0.16 deg B): disc >= 9.906e-06;  Delta n_H disc >= 0.182;  C(m,2) disc >= 1.286
  theta 64 (0.18 deg B): disc >= 1.862e-05;  Delta n_H disc >= 0.342;  C(m,2) disc >= 2.417
  theta 72 (0.20 deg B): disc >= 2.591e-05;  Delta n_H disc >= 0.476;  C(m,2) disc >= 3.362
  theta 79 (0.22 deg B): disc >= 2.665e-05;  Delta n_H disc >= 0.489;  C(m,2) disc >= 3.460
python3 audits/scripts/audit_vtw_twin_transfer.py 17 1,2,3,4,5,8 60 480 4
  samples 480, fraction with (u, v) of planted type 0.192
  theta 115 (0.16 deg B): C(m,2) disc >= 3.308;  theta 129: 4.202;  theta 144 (0.20): 2.937;  theta 158: 5.352
python3 audits/scripts/audit_vtw_twin_transfer.py 17 1,2,3,4,5,8 120 240 3
  samples 240, fraction with (u, v) of planted type 0.275
  theta 230 (0.16 deg B): C(m,2) disc >= 15.700;  theta 259: 29.258;  theta 288 (0.20): 28.638;  theta 316: 32.461
  (Delta n_H disc >= 2.217, 4.132, 4.045, 4.585.)
(thresholds 0.12 and 0.14 give about 0: every vertex is certified at most p.) The values are lower bounds (only flips
through (u', v) are counted), noisy (each contributing sample adds B / n_pl), and grow faster than linearly at these
sizes because the certification window opens as B grows; the proved asymptotic slope for this host is about 0.35 B.
Not done: a run on the cyclotomic hosts (H_61 needs B of several hundred, m > 30000, for the certificate to
concentrate; the proof covers them, r = 42/50).

Lemma DEC (R292).
- (a) OK given the quoted inequality (source not read). Algebra: Lambda^2 <= 2 l (Lambda + Delta) gives
  Lambda <= l + sqrt(l^2 + 2 l Delta) <= 2 l + sqrt(2 l Delta). Brute force:
  python3 audits/scripts/audit_r1220_dec.py 1
  4000 random families: max of log Pr[none] + Lambda^2/(2(Lambda+Delta)) = -0.0002 (<= 0 required); max of Lambda - 2 l - sqrt(2 l Delta) = -0.0004 (<= 0 required)
- (b) OK.
- (c) GAP, open: 'pointwise in (L, p)' is not available for VGRP in L (C_g(H) is a ratio of label averages); the
  restriction to {delta >= delta0} is a label event. Valid with C^(delta0) in place of max_g C_g(H) (see item 8).

Verdict. R292: second AI audit: OPEN GAP in (c); (a), (b) no gap found. Section 71 bearing and CT63: second AI audit:
ERROR (Proposition TT). What a later pass should look at: Proposition TT reread by someone else (it decides whether
VTW with polylog-size hosts is a witness at all); a run on H_61 with large B; Section 80 (R293) and later.

## Audit pass 2026-12-06 (run 76): Sections 80 to 85 (rounds 1221 to 1226; R293 SPG, R294 BT, R295 SLC, Proposition EC, C1225, R296 HYB)
Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 7d1d302 (Sections 80 to 85 as of that commit).
Scope: Sections 80, 83 (Lemma BT and bearing), 84, 85 read line by line and rederived; Sections 81, 82 and the
computations of 83 and 85 read only (scripts r1222, r1223, r1223b, r1224, r1226 NOT rerun; F169 heuristic not checked;
literature statements of Section 84 not checked against the papers; hypothesis (S) not examined).

Findings.
- Lemma SPG (R293) (a): OK. Checked: collapsing U1 never increases mu_U for |U| >= |U1|, U != U1 (terms are removed,
  the new term U1 does not contain U), and decreases mu_U for U inside U1 because mu_(U1) >= theta_s >= 1.
- SPG (b): OK after two clarifications (MINOR): union bound over all collapse steps with the telescoping events
  {D^(j) = 1, D^(j-1) = 0}; at most S - 1 collapses in total. Janson step: link sets nonempty unless U is itself a
  term (then the collapse does not change the function); Delta_link <= mu_U 2^w theta_(s+1) uses mu_(U+W) < theta_(s+1)
  at the time of the collapse, which holds by (a)'s monotonicity; 2 (1 + 2^w theta) <= 2^(w+2) theta; exp(-C/4) =
  delta/(4wS). The form exp(-mu^2/(2(mu + Delta))) with ordered-pair Delta is weaker than the standard one. No
  numerical test: with the thresholds of the lemma a collapse needs mu_U >= 2^w * 4 log(4wS/delta), out of reach of
  brute force; a test with lowered thresholds would not test the lemma.
- SPG (c): OK (log(4/3) < 1).
- SPG consequence 'Hence, with R288': GAP, OPEN. The grouping depends on (L, p); R288 needs one decomposition.
  Same family as R292 (c). Details in the proof file, Auditor revision (run 76), item 1.
- Section 81: MINOR ('about N/2 of each type' should be N pairs of each of about N/2 types). Conjecture, not audited.
- Section 82: identities omega(H) = 1 + omega(N(0)) and the saturation criterion: OK. Numbers not rerun.
- Lemma BT (R294): OK. Corollary exponent (k + 1)/2: OK. Bearing overstated (MINOR): Turan host T(N, k-1) satisfies
  the BT requirement with B = 1 (checked by hand: (N/(k-1))^(k-2) cliques through each non-edge inside a part, none
  through an edge); excluded only by a twin argument on parts.
- Lemma SLC (R295): OK. Test: mode slc, 20000 random nested chains on cubes of dimension 2 to 4, T <= 6.
- Sections 84 / 85 scale: ERROR. n = vertices there, n = variables in the definition of milestone B and of the
  B-target. Correct per-slice target: (log n)^(o(1)) / C(n, 2). Auditor Lemma EW: max_theta advantage of edge-count
  thresholds >= (E e(Y) - E e(X)) / N. For the planted clique this is C(k,2)(1 - E p)/N, Theta(log^2 n) times the
  target: C1225 is false at the milestone-B scale, and as written it only reaches (1/2) log2 N negations.
- Proposition EC: OK in its own notation; exact bound C(k,2)/(Delta (C(n,2) + 1)) for the mixture.
- Lemma HYB (R296): identity and bound OK; 'polynomial slack' ERROR (artefact of the scale); at the right scale the
  hypothesis needs C_n < 1.
- k values of r1226 (26, 29, 31) and the first-order prediction 2 C(k,2)(1 - p)/(Delta (n - 1)) = 7.33, 4.57, 2.62:
  recomputed by hand, agree with the quoted 7.23, 4.54, 2.65.

Tests run.
  python3 audits/scripts/audit_r1225_r1226_slice_scale.py slc
    SLC: 20000 random instances, sum_i |E_Y m_i - E_X m_i| >= |Pr_Y[f=1] - Pr_X[f=1]| always; min slack -1.1e-16
  python3 audits/scripts/audit_r1225_r1226_slice_scale.py ec      (3 s; exact binomial tails, Simpson in p)
    n=100 k=21 N=4950  theta/N=0.55: adv=1.994e-01  N*adv=987.12   n*adv=19.942
    n=200 k=23 N=19900 theta/N=0.55: adv=5.795e-02  N*adv=1153.17  n*adv=11.590
    n=400 k=26 N=79800 theta/N=0.55: adv=1.840e-02  N*adv=1468.48  n*adv=7.361   (prediction 1.833e-02)
    sum_theta adv = K(1 - E p) = 94.5, 113.9, 146.2 (Lemma EW)

Verdict. R293: (a) to (c) second AI audit: no gap found; consequence with R288: second AI audit: OPEN GAP.
R294: second AI audit: no gap found (bearing overstated). R295 Lemma SLC: second AI audit: no gap found; per-slice
target and C1225: second AI audit: ERROR (scale; counterexample edge-count threshold at the milestone-B scale).
R296: second AI audit: ERROR in the conclusion (no slack at the milestone-B scale); identity no gap found.
What a later pass should look at: whether the research session intends C1225 at the (1/2) log2 N level (then it is
not refuted, but it is not milestone B); Lemma EW against every later witness (compute E e(Y) - E e(X) first);
the Turan example and a near-twin form of Proposition TT; rerun r1223 / r1224 with another seed.

## Audit pass 2026-12-06 (run 77): Sections 86 to 94 (rounds 1227 to 1234; R297 DPC, R298 MM / DM, R299 NOC, R300 RDOM, (SPR))
Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 17f5173 (Sections 86 to 93 read at 8020291, Section 94
read after the pull). Scope: every lemma and its proof read line by line and rederived; conjectures attacked;
computations r1227, r1231, r1232, r1234 NOT rerun. Verdict of the pass: no ERROR; one gap (application of RDOM in
Section 93) already closed by the author in Section 94; five MINOR points. The findings are written out in the proof
file, section 'Auditor revision (run 77)', items 1 to 6; they are not repeated here.
Findings by lemma (one line each).
- DPC (a), (b), (c): OK. (b): M = sup over p (MINOR). (c): equality cases occur (max lhs - rhs = 3e-17).
- MM (a), (b), (c): OK. DM: OK for v = 3 exactly; sketch otherwise.
- NOC (a), (b), (c): OK. Bearing: MINOR overstatement, R_3 same order as the second-order term (triangle count).
- Section 91 constant 4 instead of 2 (MINOR). Section 92 (1) omitted term of the same order as Section 91 (MINOR).
- RDOM: OK. (SPR) joint form: GAP (false for edge thresholds with independent Z; the count-matched coupling leaves the
  hypothesis X'_p ~ G(n, p + delta)); marginal form (Section 94): OK, and equal to the best possible use of RDOM.
A mistake of the auditor during this pass, recorded for later runs: a first estimate 'the marginal (SPR) is false
asymptotically by degree-tail counts' was wrong (it compared k^3 / n^(3/2) with tau Delta / n instead of k^3 / sqrt n
with tau Delta); the exact computation of mode deg shows the mean shift is absorbed by about (1 - p)^2 k^3 z / (4 sigma)
extra pairs, which tends to 0. The annotation was corrected before the commit.
Tests (cd audits/scripts; python3 audit_r1228_r1233_matched_pair.py <mode>):
  dpc : 60 random DNFs on 5 vertices; max(lhs - rhs): (a) -6.723e-03 (b) -5.031e-02 (c) 2.776e-17 over 566 triples
  dm  : triangles shift/k^3 = 0.0596 ... 0.0682, cherries 0.0848 ... 0.0975 (n = 10^3 ... 10^6, k = 20, 40, 80)
  noc : n=100000 k=40: second = 3299.80, third (R_3) = 900.32, exact = 4200.12, R_3/second = 0.273 (assert exact identity)
  pred: n=1000: 6459 (constant 2), 3229 (constant 4); n=100000: 3415, 1708; text: 1680-3160
  tilt: n=5 k=3: ratio 3.7273 at M = 3, TV 0.01132; n=5 k=4: ratio 4.0 at M = 6, TV 0.01599; n=6 k=3: ratio 8.0, TV 0.00629
  edge: N * defect = 271.5 (n=100, k=21), 594.9 (200, 23), 1349.9 (400, 26); defect * n / k = 0.26
  deg : N * shift / n = 1094.6 (n=1000, k=30), 2644.2 (10^4, 39), 5104.9 (10^5, 48); absorbing dN* at n = 10^5:
        15.4 (z=0.5), 33.2 (1.0), 51.6 (1.5), 71.0 (2.0), 112.2 (3.0), 157.4 (4.0)
A later pass should look at: Proposition DM for a graph with v = 4 (exact formula by number of vertices in K); rerun
r1234 without the independence approximation (max degree, small n by simulation); the lower side of RDOM / (SPR).

## Audit pass 2026-12-06 (run 77, addendum): Section 95 (round 1235, Lemma SDNF, R301)
Audited text: Section 95 as of commit 72d5031. Scope: lemma, proof, both corollaries, remarks; read line by line and
rederived. Verdict: second AI audit: no gap found; two MINOR points (direction of the displayed chain in Corollary 1;
a parenthetical example that is not one), written in the proof file, 'Auditor revision (run 77)', item 7.
Checked in particular: p' + (1 - p') q_2 = p, so W + Z ~ G(n, p) with rate exactly q_2 on absent pairs; C_1(W) is a set
of absent pairs; Harris is applied to decreasing events in the product measure of the vertex indicators; for a uniform
k-set the product bound fails already for two disjoint pairs (q_4 < q_2^2), as remark (ii) says.
Test: python3 audit_r1228_r1233_matched_pair.py sdnf
  sdnf: 80 random DNFs on 5 vertices: max(lhs - rhs) = 1.110e-16; max Harris violation = 3.331e-16; largest lhs = 0.0502
A later pass should look at: whether Lemma SLC and hypothesis (S) are restated for the binomial-planting witness.

## Audit pass 2026-12-06 (run 78): Sections 96 to 102 (rounds 1236 to 1242: R302 SMON, F173, R303 VB, R304 SXC, F174, R305 RCH, r1241, R306 STAR)
Audited text: Sections 96 to 102 as of commit 9f13f44 (Section 102 was pushed during the run and is included). Scope: every
lemma and proof read line by line and rederived; readings and heuristics checked for orders of magnitude by hand;
computations r1236, r1238 not rerun (numpy / scipy not available), four values of r1238 and five rows of r1241 recomputed
independently. Verdict: second AI audit: no gap found for R302, R303 (a), R304, R305 and for R306 (a), (b), (c) first
clause; one ERROR (comparison clause of R306 (c)), three MINOR points. Annotations and 'Auditor revision (run 78)' in the
proof file.
Findings by lemma.
- SMON (R302): OK. Case split on a minimal completion inside E(K) - W; Harris for decreasing events in the vertex
  indicators; second line is the union bound with Pr[F subset of E(K)] = (kappa/n)^(v(F)).
- F173: OK (reading; per deficit-j vertex the union bound gives a lambda^j / j! against the Poisson tail).
- VB (R303): (a) corrected form OK: F' = sum_v E Delta_v (Russo, vertex indicators), G' = 2 s (1 - p') sum_e Inf_e at
  q(s) = p' + (1 - p') s^2. (b): MINOR, the display predates the correction (factor (1 - p'), meaning of I^K); superseded
  by SXC (b).
- Section 98: values of F - G and Pr_random for maxdeg >= 4, maxdeg >= 5, triangle, K4 at n = 6 reproduced. Reading (i)
  is not general: CH_v <= 0 for submodular m.
- SXC (R304): (a), (b) OK; (c) is a definition of J_abs plus E C(|S_v|, 2) = C(n - 1, 2) s^2 (1 - p')^2, OK.
- F174 (1): MINOR constants ((1 - p)^2 counted twice in J_abs; factor 1/2 missing in the signed term). Orders OK by hand.
- RCH (R305): OK (VB + SXC + Russo; delta = tau Delta / N gives total 2 tau / N in RDOM).
- Section 101: rows reproduced; MINOR: heuristic needs the factor (1 - 1/allowance) and the actual z.
- STAR (R306): (a) OK (mixture (1 - a) mu_p' + a mu_q1, mean p; remainder (1/2) Var(Q) sup |phi''|). (b) OK
  (E|D_j h| <= E[h | x_j = 1] + E[h | x_j = 0] <= E[h]/(q(1 - q))). (c) first clause OK. (c) 'i.e.' clause: ERROR as stated:
  sup over [p', q1] replaced by phi'(p); phi' can vary by n^Theta(1) on [p', q1]. Counterexample g = AND of the whole
  star. Restricted statement: true when phi' varies by a bounded factor on [p', q1]. Missing in general:
  sup_[p', q1] phi' <= C (1 + phi'(p)).
Tests (cd audits/scripts; python3 audit_r1236_r1241_star_identities.py <mode>):
  exact (13 s): n = 5, 15 monotone functions (degree, triangle, K4, edge count, 6 random up-sets, a random CNF), (a, p') =
        (0.5, 0.2) and (0.3, 0.35): SMON lhs <= line 1 <= line 2 in all 30 cases (for example triangle: +0.154387, 0.327103,
        0.888144; edges >= 5: -0.014209, 0.260257, 3.834013); SXC (a) asserted for two orderings of every star;
        max errors: vbF=4.34e-10, vbG=6.72e-10, vbint=9.22e-12, sxcb=8.77e-15, bin=2.31e-13, rch=9.22e-12
  n6 (2 s): maxdeg>=4 F-G=+0.042251 Pr_random=0.3739; maxdeg>=5 +0.065176, 0.0578; triangle +0.110051, 0.6134;
        K4 +0.302794, 0.0497 (equal to Section 98)
  deg (0.2 s): ratios 266.9, 674.8, 760.4, 592.2, 382.9 at thresholds 63, 576, 5590, 55328, 551194 (equal to r1241);
        n = 10^6: z = 2.401, kappa^3 (1 - p)^2 z / (4 Delta sigma) = 452.5, times (1 - 1/allowance) = 370.2
  star (0.4 s): n=1000 kappa=30: max R1 = 4.995e+06 at B=20 th=979 (N|defect|=1.037e-245, phi'(p)=7.613e-257);
        max R2 = 0.002474 at B=0 th=576; max R3 = 0.02717 (R1: literal clause, R2: against 1 + Delta I, R3: proved bound);
        n=200: R1 = 5166, R2 = 0.002954, R3 = 0.02709. Cases with phi within 1e-11 of float cancellation are skipped
        (OR-like functions: not tested).
A later pass should look at: Lemma STAR for OR-like functions (phi near 1, needs exact complements); whether
sup_[p', q1] phi' <= C (1 + phi'(p)) can fail with N |defect| of order 1; the max-degree orders of F174 by an exact
computation; r1236 and r1238 with numpy if available.

## Pass of run 79 (2026-12-06): Sections 103 to 107 (rounds 1243 to 1247)
Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 7459bb02 (lines 4079 to 4201 before the auditor revision).
Scope: read completely: Sections 103 to 107. Not rerun: author scripts r1244 to r1247 (numpy / mpmath); the M = 6
exhaustive maxima (0.6292, 0.4263), the random DNF/CNF values of r1246, the values of r1247 and the F175 maxima of the
ill-posed form were NOT recomputed. Section 103 (a) (orders of triangle counts and codegrees) checked by hand only.
Literature statements (LV1, Talagrand level-2 lemma, O'Donnell Theorem 10.18) were NOT checked against sources.
Findings.
- Section 103, D2S (R307): OK as a conditional statement. Arithmetic: Lemma STAR (a) gives |defect| <= (1/2) a^3 (1 - a)
  (1 - p')^2 sup |phi''|, N a^3 = kappa^3 / (2n), sup |phi''| <= C phi' sqrt(M log)/(q(1-q)): constant kappa^3 (1-p')^2 / (4 q(1-q)
  sqrt n). Window restriction of run 78 present. (a): orders rederived by hand (T_v has sd n p^2 sqrt(n p (1-p)); shift
  kappa (1-p) n p^2; clique-specific part kappa^2). MINOR: registry row of R307 prints sqrt(log(e/phi')) with C1243''.
- Section 104 (F175, C1243'): OK. Maxima M = 2..5 reproduced; AND formula R = (M-1)(1-q)/sqrt(M L) checked by hand.
- Section 105 (F176, C1243''): OK. MINOR 1: '0.4590 at M = 100, theta = 50' is the C1243'' value; the C1243' value is 0.9702
  (author's grid) / 1.0004. MINOR 2: M/phi'^2 ~ 2 pi sigma^2 e^(z^2), not sigma^2 e^(z^2)/(2 pi). Pinsker step OK
  (KL >= 2 (x - q)^2). Bound on the logarithm for R307: 1 + log^+(n/phi'^2) <= 1 + log n + 2 log^+(1/phi'): OK.
- Section 106, Lemma FD2 (R308): OK (E_{q+t} chi_S = (t/sigma)^|S| by independence). Equivalence with the signed level-2
  inequality: OK. F177: the chain as written is valid and gives order M, but the EXPLANATION is an ERROR: for thresholds
  the level-2 coefficients are equal and Cauchy-Schwarz is an equality; the loss sqrt(M) is in sum ghat(i)^2 <= W_1^2
  (equality only when one coordinate carries the level-1 mass). With W^1 = sum ghat(i)^2 the route gives
  |phi''| sigma^2 <= 2 sqrt(K_T) M sqrt(W^1 log(e/W^1)); for equal ghat(i) this is the C1243'' form with log(M/(sigma^2 phi'^2)).
  General loss factor: sqrt(M sum Inf_i^2)/sum Inf_i in [1, sqrt M]. MINOR wording: '0.4447, 0.4480 ... below the
  exhaustive maximum 0.4263 only slightly above it' should read 'slightly above the exhaustive maximum 0.4263'.
- Section 107, Theorem PL1 (R309): OK conditional on LV1. (i) h_i in {0,1}; (ii) d/dq mu_q(h_i) = (1/sigma) sum_j hhat_i(j);
  (iii) Cauchy-Schwarz over M - 1 terms, LV1 on m = M - 1 bits; (iv) F(x) = x sqrt(1 - log x) concave on (0, 1], Inf_i in
  [0, 1], phi'/M <= 1; (v) sigma^2 K_q <= lambda (1 - lambda) K_q <= C_0 (1 - lambda). For phi' <= 1 the constant sqrt(C_0)
  suffices (the file says 2 sqrt(C_0): not wrong). C_0 >= 1 necessarily (slices), C_0 <= 2e if Theorem 10.18 is as recalled.
  The 'Open' sentence: PL1 + LV1 already imply the conclusion of D2S as stated (the stated condition has sqrt(log n)).
Tests (cd audits/scripts; python3 audit_r1243_r1247_second_derivative.py <mode>):
  exact (6 s): FD2 (expansion, phi', phi'') and the pivot formula hold exactly in 906 cases (M = 5; 302 monotone functions,
        q = 1/7, 1/2, 5/6; Fractions)
  exh:  M=2: C1243' 0.4088, C1243'' 0.3023, PL1 ratio 0.3531; M=3: 0.5319, 0.3722, 0.4499; M=4: 0.5866, 0.4016, 0.4971;
        M=5: 0.6142 (AND, q = 0.380), 0.4171 (counts (0,5,10,10,5,1), q = 0.680), 0.5253   (197-point grid of r1244)
  lv1 (2 s): sup of min(q,1-q) W_1/(mu^2 log(e/mu)) over ALL Boolean h: 0.3176 (m=1), 0.4236 (2), 0.4871 (3), 0.5301 (4),
        attained by single points (AND type)
  slice: slices [Bin(m, 1/2) = k]: 0.8034 (m=100), 0.9717 (10^4), 0.9954 (10^6); AND of m bits at q = 1/2: -> 1/(2 ln 2)
  thr:  C1243' at M=400 th=200 q=0.44: 1.1698; maxima over q (step 0.001), (C1243', C1243'', PL1 ratio):
        M=100 th=50: 1.0004, 0.4590, 0.5914; M=400 th=200: 1.1698, 0.4790, 0.6398; M=400 th=300: 1.0848, 0.4905, 0.6827;
        M=400 th=100: 1.0749, 0.4903, 0.6827; M=1600 th=800: 1.3067, 0.4894, 0.6695; M=6400 th=3200: 1.4335, 0.4947, 0.6866;
        M=25600 th=12800: 1.4431 (grid too coarse there), 0.4973, 0.6961.
        Gaussian range M=6400 th=3200 q=0.48: z=3.203, M/phi'^2=40873, 2 pi s^2 e^(z^2)=44640, s^2 e^(z^2)/(2 pi)=1131
  tal:  thresholds, T = |sum_2|/(M sqrt(W^1 log(e/W^1))): 1.7550 (M=100), 1.3905 (400), 0.8367 (1600), 0.6064 (6400),
        0.5433 (25600), 0.5163 (102400); the F177 chain quotient U times sqrt(M): 1.77, 1.40, 1.13, 1.12, 0.94, 1.30
        (so U ~ 1/sqrt(M): the chain is loose by sqrt(M) for thresholds, at the level-1 step)
Verdict: second AI audit: no gap found for R308 and R309 (R309 conditional on LV1); R307 conditional as stated, and
reducible to LV1 (item 5 of the Auditor revision in the proof file); F177 explanation false (corrected by annotation).
A later pass should look at: LV1 and the q-biased Talagrand lemma in the literature (exact dependence on min(q,1-q));
rerun r1244 (M = 6), r1246, r1247 if numpy is available; a direct numerical test of the PL1-based D2S bound on
single-star families with phi' in the sharp window.

## Pass of run 79, second part (2026-12-06): Section 108 (round 1248: Lemma WR, Theorem SST, R310)
Audited version: Section 108 as of commit 9350406c (pushed by the author during run 79). Scope: read completely. Not rerun:
r1248_star_defect.py (mpmath); its n = 3000 rows were not recomputed. LV1 is taken as a hypothesis.
Findings.
- Lemma WR: OK. u = log(eM/phi') >= 1; PL1 gives |u'| <= C sqrt(M u)/sigma^2, hence |(sqrt u)'| <= C sqrt(M)/(2 sigma_*^2); window
  length (1 - p') kappa/n; |sqrt u(q) - sqrt u(p)| <= eta; u(q) >= u(p) - 2 eta sqrt(u(p)) - eta^2 in both cases
  (sqrt u(p) >= eta: square; sqrt u(p) < eta: the right side is < 0 < 1 <= u(q)). phi' > 0 on (0,1) unless g is constant.
- Theorem SST (i): OK. sup [x sqrt(log(eM/x))] by monotonicity on (0, M]; (1 + eps) x sqrt(log(eM/((1 + eps) x))) <=
  (1 + eps) x sqrt(log(eM/x)); sigma_*^2 = p(1 - p)(1 + o(1)); o(1) depends on n, kappa, K, p', C only.
- Theorem SST (ii): MINOR. Correct bound: C kappa^3 (1 - p')^2 e M e^(3 eta^2) n^(-K/2) sqrt((K/2) log n) / (4 sigma_*^2 sqrt n);
  the printed form (no K, no (1 - p')^2 / 4) needs K <= 32/(1 - p')^4. The sentence 'the log factor is then at most
  sqrt(log(eM) + u)' should be replaced by the monotonicity argument (log(eM/sup phi') is not bounded above, but
  x sqrt(log(eM/x)) is increasing).
- 'Hence' clause: OK. Case (i): quotient by phi'(p) is at most c kappa^3 sqrt((K + 2) log n)/sqrt n <= tau Delta. Case (ii):
  at most c kappa^3 sqrt(K log n) n^(1/2 - K/2) <= c n^(2 - K/2) sqrt(K) / log n <= tau for large n.
- Agreement with item 5 of the run 79 revision (same reduction, found independently) and with the run 78 counterexample
  (falls under (ii)).
Tests (cd audits/scripts; python3 audit_r1248_window_regularity.py; 13 s; decimal, 70 digits; closed forms for phi', phi''):
  n=200 kappa=10 p'=0.5 (232 cases): max N|defect|/core = 25.09 at (2,174); max sup phi'/phi'(p) = 1076 at (20,156);
        max C_obs = 0.6552; WR with C_obs: max slack -4.7e-11 (<= 0 required); STAR (a) quotient <= 1
  n=200 kappa=30 p'=0.25 (201 cases): 4.205e+09 at (5,123); 3.846e+12 at (5,123); C_obs 0.6548; slack -1.2e-11; <= 1
  n=1000 kappa=10 p'=0.5 (251 cases): 3.348 at (1,686); 38.59 at (1,686); C_obs 0.6766; slack -1.0e-08; <= 1
  n=1000 kappa=30 p'=0.25 (211 cases): 1.848e+05 at (5,414); 5.132e+07 at (5,414); C_obs 0.6259; slack -1.6e-08; <= 1
  (all eight values of r1248 for these parameters reproduced; sup over a 33-point grid of the window plus p)
Verdict: second AI audit: no gap found (R310, conditional on LV1); one MINOR constant.
A later pass should look at: LV1 in the literature; whether tau >= n^(2 - K/2) is compatible with the tau used in RCH
(Section 100) for a fixed K; the n = 3000 rows.

## Pass of run 80 (2026-12-07): Sections 109 to 114 (rounds 1249 to 1254: R311 MV3, R312 RV, F178, R313 MONL, F179, C1252, R314 CID, R315 PLK, F180)
Audited text: Sections 109 to 114 as of commit 4fe3bfeb (lines 4323 to 4521 of proofs/MILESTONE_B_FILTERS_CLAUDE.md), read line
by line. Not in scope: later entries of STATUS_ROUTE_B_CLAUDE.md and JOINT_MILESTONE_B.md; the literature statements of Sections
111 and 114 (Rossman, robust sunflowers, CCC 2025) and the 'pequalnp recheck'; LVk as a hypothesis (not derived here).
Findings.
- Lemma EXP: OK. E_{mu_q} chi_S = prod (q_e - p)/sigma; a single-edge component is vertex-disjoint from the rest, hence
  independent with mean 0; moment bound proved in Section 110 (2|A| + |V(S - A)| >= v): OK. Cherry and triangle moments
  rederived by hand (a^3 - a^4; a^3 - 3a^5 + 2a^6): OK. Verified numerically (n = 5, all 1024 edge sets).
- Theorem MV3 (a): OK. Cherries at v sum to (sigma^2 / 2) phi_v'' (mixed second derivatives are ghat({e,f})/sigma^2); PL1 on the
  n - 1 star bits conditionally on y; F(x) = x sqrt(log(eM/x)) concave increasing on (0, M] (F' >= 1/2, F'' < 0); Jensen twice;
  constant (1/2)(1 - p')^2 a^3 N = (1 - p')^2 kappa^3 / (4n): OK. Wording: phi_v is the acceptance probability as a function of
  the star density, not a 'density derivative'.
- Theorem MV3 (b): OK. ghat(S + e) = sigma hhat_e(S) (g = g_0 + (p + sigma chi_e) h_e), checked numerically; each triangle from
  its 3 edges; the n - 2 closing cherries are distinct level-2 sets; Cauchy-Schwarz, LV2, Jensen for x log(e/x).
- Last sentence of MV3: MINOR, the restriction I >= n^(-K) is unnecessary (revision item 1).
- Lemma RV: OK. Counting bound n^(v-2) C(E_v, k-1) v! is generous but valid; constants match B_v(p). MINOR: the proof of
  sum_e Inf_e log^s(e/Inf_e) <= I (log(eN/I) + s)^s was only sketched ('absorbed'); complete proof by concavity of
  x (log(e/x) + s)^s (revision item 2). Uniformity paragraph (v_0 ~ c log n / log log n): OK as an order statement, given
  K_k = exp(O(k log k)).
- Section 111, U-expansion: OK (Mobius form and Fourier form at p' agree; L_1 = 0; first bracket is the Taylor remainder),
  verified numerically. MINOR: sup over [p', p] against one density (revision item 3, closed by Lemma WR at M = N). MINOR: end
  of the gap interval.
- F178: OK in substance. MINOR: the forced constraint is Pr <= 1/n + tau(1 + Delta I)/N; the table uses N Pr <= 1 (revision
  item 4). Table reproduced exactly; corrected values given.
- Lemma MONL (a), (b): OK. (c): OK with a MINOR (sign; exponent 0 as printed), revision item 5.
- F179, C1252: no mathematical claim beyond MONL (b); the 'equivalent up to low-layer bounds' sentence uses item 3.
- Lemma CID: OK. Exact missing set spanning V' forces all pairs of X_t outside V' to be present; B_v analysis: d <= v and d > v
  cases checked by hand; B_v = 1 from v_1(p') on (v_1 = 2 for p' <= 0.5, 8 for 0.75, 34 for 0.9). First display is an equality.
- Lemma PLK: OK (independence not even needed). F180 (b): arithmetic OK and reproduced; a statement about one error balance.
Tests (cd audits/scripts; python3 audit_r1249_r1254_vertex_layers.py; 3 s; standard library):
  exp (n = 5; 11 monotone functions: triangle, K4, edges >= 5, max degree >= 3, 6 random DNFs, AND of all pairs; (p', a) =
      (0.3, 0.1), (0.5, 0.3), (0.25, 0.02)): |defect - series| <= 1e-16 relative to values 1e-8 .. 1e-2; m(S) on sets with a
      single-edge component <= 1.3e-17; max |m(S)| / ((2(1-p'))^|S| a^v) = 0.2450; D_2 by star second differences against the
      Fourier cherries: relative error <= 2.7e-6 (finite differences); pivot identity exact. (D_2 + D_3)/defect at a = 0.02:
      1.034 (triangle), 0.745 (K4), 1.032, 1.036; at a = 0.3: 2.00 (triangle), 0.79 (K4).
  uexp (p' = 0.3, a = 0.07): Mobius against Fourier <= 3e-14; sum_v L_v = planted probability; defect = bracket + sum_{v >= 3} L_v;
      max |Dpsi(U)| / 2^|U| = 0.554.
  jensen: max ratio 0.9911 over 20000 random vectors (N in {3, 10, 50, 300}, s in {0.5, ..., 15}); plain form violated 4037 times.
  monl: 300 triples (x = 3..12, p', a): max |sum_{v >= 3} L_v| / (C(x,3) a^3) = 0.9928; signed sum never above Pr[>= 3].
  cid: exact law of v(F(W)) for x = 3, 4, 5, p' = 0.25, 0.5, 0.8: bound holds in all cases.
  cidv0: all 32 values of r1253 reproduced.
  f178: t = 17, 23, 35, 54, 73 and 10, 13, 19, 29, 39; author ratios reproduced to 4 digits; forced-constraint ratios 0.4154 ..
      0.3829 and 0.2970 .. 0.2471; Pr[Bin(n, t/n) >= t] in [0.516, 0.543].
  f180: 10.17, 11.58, 12.98, 14.37 at l = 1 for both p (author: 10.2, 11.6, 13.0, 14.4).
  Author scripts: r1254 rerun, output identical; r1251, r1253 need mpmath (absent), r1249, r1250 need numpy (absent).
Verdict: second AI audit: no gap found (R311, R312 conditional on LV1 / LV2 / LVk; R313, R314, R315); five MINOR points, written
into the proof file (run 80 revision).
A later pass should look at: LVk with explicit K_k in the literature (p-biased); the n = 6 tables of r1249 / r1250; whether the
K4 ratio (D_2 + D_3)/defect really tends to 1 (0.745 at a = 0.02, n = 5: slow); Rossman / CCC 2025 statements as quoted; the
missing-set against U-layer comparison left open in Section 113 (item 68).


## Pass of run 81 (2026-12-07): Sections 115 to 121 (rounds 1255 to 1261: R316 DNFH, R317 CNFH, R318 ADH, C1257, F181, C1258, R319 ANC, C1259, R320 SQR, R321 ULR)
Audited version: Sections 115 to 121 as of commit e13e6b4 (last commit touching the proof file at audit time). Read completely,
line by line (lines 4565 to 4718 of that version), together with Sections 109 to 114 for the notation. Not audited: the registry
bearing statements, the literature remarks, rows of r1256 other than the first, C1258 / C1259 / C1261 (conjectures).

Findings by lemma.
- Lemma DNFH (R316), Section 115: OK. Rederived: missing set spans exactly V' forces all pairs of T outside E(V') into W; at
  least (m - v)/2 of them; Stirling at m = 2v/ln(1/p'). B'_v <= C_p^v needs C_p >= 1, true (C_p >= e). All ten quoted B'_v agree.
- Lemma CNFH (R317), Section 116: OK. (a) branching: every minimal repair is a leaf (the set built along pairs of E(U) is a
  repair inside U); count verified by brute force on 6 vertices (300 CNFs, 2100 (CNF, v) tests, 0 violations; the count never
  exceeded w^v). (b), (c) follow. v_0 = 13 for the first row reproduced.
- Lemma ADH (R318), Section 117: OK; MINOR: the factor 2 is unnecessary.
- F181 / C1257, Section 118: counterexample OK (weight a (n - m) given U = U0). ERROR in the side claim 'the minimal repairs
  are U0 + {w}, total n a^(m + 1) = 1.39e-130': the minimal repairs are the minimal sets {w} + Nbar(w); brute force on n = 7,
  |U0| = 3 (163 failing W, the repair notion checked against D(W + E(U)) for all U); true expected weight 4.80e-11 in that row.
  The qualitative conclusion (small, consistent with C1258) stands.
- Lemma ANC (R319), Section 119: OK (150 exact instances, bound attained). Statement is for fixed U.
- Lemma SQR (R320), Section 120: OK. MINOR: kappa^r should be kappa^r / r!; 'equivalent' loses the rate; H_v versus B_v.
- Lemma ULR (R321), Section 121: (a) OK. (b) GAP: the middle inequality is false (n = 3 example, ratio 2) and the pointwise
  bound 2^|K| is false from |K| = 28 (f = 1[|U| >= 2]); the final display fails at n = 40, a = 1, v_0 = 20, p' = 1e-4.
  Repaired by auditor Lemma ULR' (exact truncation identity, |T_v| <= 2^v C(k, v)), giving the constant
  min((6 max(1, kappa))^(v_0), e^(4 kappa)); the author's display is then true for (6 max(1, kappa))^(v_0) <= e^(3 kappa/2).
  The consequence (conditional two-sided marginal (SPR) from the level-k inequalities and a bound on Pr[B']) stands with (*').

Tests. Command: python3 audits/scripts/audit_r1255_r1261_repairs.py (standard library, 0.7 s). Output:
```
== DNFH (Section 115) ==
p'=0.5 v=3: B'_v=10.6066 quoted=10.6066 Stirling=15.6498 C_p=4.0806 OK
p'=0.5 v=5: B'_v=96.6875 quoted=96.6875 Stirling=201.847 C_p=4.0806 OK
p'=0.5 v=10: B'_v=32013.7 quoted=32013.7 Stirling=161475 C_p=4.0806 OK
p'=0.5 v=20: B'_v=4.89446e+09 quoted=4.89446e+09 Stirling=1.46146e+11 C_p=4.0806 OK
p'=0.5 v=40: B'_v=1.60662e+20 quoted=1.60662e+20 Stirling=1.69302e+23 C_p=4.0806 OK
p'=0.25 v=3: B'_v=2.5 quoted=2.5 Stirling=5.53303 C_p=2.8854 OK
p'=0.25 v=5: B'_v=7.875 quoted=7.875 Stirling=35.6819 C_p=2.8854 OK
p'=0.25 v=10: B'_v=180.426 quoted=180.426 Stirling=5046.09 C_p=2.8854 OK
p'=0.25 v=20: B'_v=131461 quoted=131461 Stirling=1.4272e+08 C_p=2.8854 OK
p'=0.25 v=40: B'_v=9.77772e+10 quoted=9.77772e+10 Stirling=1.61459e+17 C_p=2.8854 OK
exact check on 2408 (term, V') pairs: Pr <= p'^|T - E(V')| and |T - E(V')| >= (m - v)/2 hold; max ratio 1.0000
== CNFH (Section 116) ==
2100 (CNF, v) tests on 6 vertices: violations of #minimal repairs(|U| <= v) <= 2 w^v: 0; largest count / w^v above 1: 0; every minimal repair is a leaf of the branching tree
least v_0 (p' = 0.5, n = 1e6, eps = 1/2, kappa = 105): 13 (quoted 13)
== ADH (Section 117) ==
2000 tests: sum over minimal repairs with |U| >= v_0 of a^|U| <= sum_(r >= v_0/s) (L_* a)^r (factor 2 not needed); max ratio 0.1094
== F181 (Section 118): minimal repairs of D = OR_w AND_(u in U0) x_uw ==
163 failing W: minimal repairs = minimal sets among {w} + nonneighbours(w); they differ from {U0 + w} in 163 cases
  p'    n     m   quoted n a^(m+1)   E[sum_w a^(1+X_w); D fails]   size-2 part   N * size-2 part
  0.5   1e6   30  1.39e-130 (log10 = -129.9)      4.798e-11      4.795e-11      23.97
  0.5   1e9   45  0 (log10 = -322.5)      4.943e-18      4.943e-18      2.472
  0.5   1e12  60  0 (log10 = -603.0)      3.576e-25      3.576e-25      0.1788
  0.25  1e6   15  7.58e-65 (log10 = -64.1)      7.199e-11      7.192e-11      35.96
  0.25  1e9   23  1.11e-164 (log10 = -164.0)      3.79e-18      3.79e-18      1.895
  0.25  1e12  30  2.98e-301 (log10 = -300.5)      5.364e-25      5.364e-25      0.2682
== ANC (Section 119) ==
150 exact tests: E[1[D^U fails] #cheap] <= c (1 - p'^sigma)^c <= min(c, 1/(e p'^sigma)); max ratio 1.0000
== ULR (Section 121) and SQR (Section 120) ==
monotone functions on 4 points: 168; ULR (a) and the truncation identity hold for all
  |sum_(|U| >= v) Df(U)| > #unions of size >= v (middle term of ULR (b), pointwise): 26 cases, e.g. minimal repairs [[0, 1, 2], [0, 1, 3], [0, 2, 3]], v_0 = 4: sum = -2, #unions = 1
  violations of 2^|K| on 4 points: 0; of the auditor bound 2^v C(k, v): 0
  random monotone f on 7 points: |T| <= 2^v C(k, v) holds, max ratio 0.0714
  f = 1[|U| >= 2]: least |K| with |T| > 2^|K|: k = 28 at v_0 = 15: |T| = 271158500 > 2^k = 268435456
  n = 3, g = 'has an edge', v_0 = 3, a = 1/10, p' = 1/2: |L_3| = 1/4000 > middle term = 1/8000 (ratio 2)
  n = 40, a = 1, v_0 = 20, p' = 1e-4, g = 'has an edge': |sum L_v| = 1.179e+12 > (1+3a)^(n/2) Pr[B']^(1/2) = 1.057e+12: True
  n = 1e+06, kappa = 105.0: v_0 = 5: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 22.1  against 3 kappa / 2 = 157.5
  n = 1e+06, kappa = 105.0: v_0 = 10: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 38.8  against 3 kappa / 2 = 157.5
  n = 1e+06, kappa = 105.0: v_0 = 20: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 66.2  against 3 kappa / 2 = 157.5
  n = 1e+12, kappa = 219.0: v_0 = 5: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 25.7  against 3 kappa / 2 = 328.5
  n = 1e+12, kappa = 219.0: v_0 = 10: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 45.9  against 3 kappa / 2 = 328.5
  n = 1e+12, kappa = 219.0: v_0 = 20: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 80.2  against 3 kappa / 2 = 328.5
  n = 1e+06, kappa = 41.45: v_0 = 5: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 17.6  against 3 kappa / 2 = 62.2
  n = 1e+06, kappa = 41.45: v_0 = 10: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 30.1  against 3 kappa / 2 = 62.2
  n = 1e+06, kappa = 41.45: v_0 = 20: ln(2^v0 sqrt(E C(|K|, v0)^2)) = 49.5  against 3 kappa / 2 = 62.2
```
Verdict: R316 to R320: second AI audit: no gap found. R321: second AI audit: gap repaired. F181: confirmed, with an ERROR in the
quoted repair cost. Revision written into the proof file (run 81 revision, four bracketed annotations).
A later pass should look at: Lemma ULR' reread by a different route (generating function of T_v); whether B' (union of minimal
repairs) can be bounded for DNFs / CNFs by R316 / R317 as the author suggests (unions of several small repairs); rows of r1256.

### Run 81, second part: Section 122 (round 1262, Lemma ANCs, R322), version of commit 3a69585
Read completely (22 lines). Lemma ANCs: OK (rederived; maximal disjoint subfamily Q, |A_s| <= |Q| s n^(s-1), independence over
the disjoint free sets F(S), each anchored term complete with probability >= p'^f). Test: python3
audits/scripts/audit_r1255_r1261_repairs.py ancs -> '120 exact tests on 5 vertices (|X| = 1, s <= 3): E[1[D^X fails] #A_s] <=
s n^(s-1) / (e p'^f); max ratio 0.8907'. MINOR: 'beaten by n^(-1/2) per step' is true for s = 1 only (annotated). The paragraphs
'Use for C1261' and 'Needed' are heuristics (fixed X versus random X), not audited as proofs.
Verdict: R322: second AI audit: no gap found.

## Pass of run 82 (2026-12-07): Sections 123 to 128 (rounds 1263 to 1268), version of commit 76646b5
Scope: Sections 123 to 128 read completely (142 lines): R323 (KFD), R324 (LOC), R325 (CT68), F182, R326 (KFD'), C1265, R327 (LIN),
R328 (LINB), R329 (PDB). Not audited: Section 129 (round 1269, F183, C1269), pushed during the run. Not recomputed: the
quantitative comparison of the low layers with the allowance inside CT68 (taken from the run 80 pass).
Findings by statement.
- Section 123, definition of B': MINOR turning into an ERROR downstream. The text says '(Section 121)' but the union is over all
  V(F_t(W)) inside E(K), not over minimal repairs. B'(121) inside B'(123) (checked on 60 random DNFs, strict in 49 of 180 cases).
- R323 (KFD): OK. Given (K, omega): failure decreasing, union increasing in W'; Harris.
- R324 (LOC): OK for the probability bound; MINOR: threshold of (*') is n^(-4 - o(1)), so v_0 > (4 + o(1)) / eps.
- R325 (CT68): OK as an assembly of R311 / R312 (under (H1)), PL1 / WR at M = N, auditor Lemma ULR' and (H2).
- F182: the counterexample to C1263 is correct (expectation Theta(1)). ERROR in the sentence 'the true Pr[B'] <= Pr[triangle-free]'
  for B'(123): on {both endpoints of e0 in K, e0 absent} B'(123) holds with probability 1 - o(1), so Pr[B'(123)] >= (1 - p') a^2
  (1 - o(1)); the sentence is true for B'(121), v_0 >= 3. MINOR: the condition for the union factor is 'at least v_0 vertices of K
  on a pair of E(K) missing from omega', not 'omega not complete'.
- R326 (KFD'): OK. C1265: ERROR (false as stated): same D, same event, a family of triangles inside K has S_T empty and
  D_omega has no terms; expectation >= (1 - p') a^2 (1 - o(1)) for every v_0. A correct replacement must keep minimality of the
  repairs (a decreasing event in W').
- R327 (LIN): OK (exact factorisation; e_r <= m^r / r!; p'^|t_out| <= c_s p'^|t|).
- R328 (LINB): displayed bounds OK (first one under A <= 1, D nonempty; rederived with the sets J_t = V(t) cap K). GAP in the
  deduction of (H2): Pr[|K| >= sqrt(mu/2)] at mu near 8 kappa^2 is exp(-0.386 kappa), not exp(-Omega(log^2 n)). Repaired by
  splitting at mu* = n^(1/8): (*') for v_0 >= 5, kappa = n^(o(1)).
- R329 (PDB): extraction (|T'| >= |T| / (1 + C_s d)), forcing, far terms, Janson (Delta <= C_s d mu_far / 2), counting: OK.
  Same GAP in the deduction, same repair: (*') for v_1 >= 5.
Tests: python3 audits/scripts/audit_r1263_r1268_dnf_union.py (modes defs, kfd, lin, tail; about 50 s). Output:
```
== definitions of B' (Sections 121 and 123) ==
60 random DNFs x v0 in (2,3,4): B'(121) inside B'(123) violated 0 times; strictly smaller in 49 cases
kernel example D = x_e0 AND OR(other pairs), n = 5, a = 1/10, p' = 1/2, v0 = 3: Pr[B'(121)] = 1.101e-05, Pr[B'(123)] = 1.055e-03
kernel example D = x_e0 AND OR(other pairs), n = 5, a = 1/10, p' = 1/2, v0 = 4: Pr[B'(121)] = 7.227e-07, Pr[B'(123)] = 1.108e-04
  n = 1e+04, kappa = ln n: a^2 (1 - p') = 4.242e-07  against n^(-4) = 1.0e-16
  n = 1e+06, kappa = ln n: a^2 (1 - p') = 9.543e-11  against n^(-4) = 1.0e-24
== second regime of LINB at mu = 8 kappa^2: Pr[|K| >= sqrt(mu/2)] = Pr[|K| >= 2 kappa] ==
n = 1e+06, kappa = 1 ln n =    13.8: ln Pr[|K| >= 2 kappa] =      -7.6 =  -0.55 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 5.3)
n = 1e+06, kappa = 3 ln n =    41.4: ln Pr[|K| >= 2 kappa] =     -18.5 =  -1.34 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 16.0)
n = 1e+06, kappa = 10 ln n =   138.2: ln Pr[|K| >= 2 kappa] =     -56.9 =  -4.12 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 53.4)
n = 1e+06, kappa = 12 ln n =   165.8: ln Pr[|K| >= 2 kappa] =     -67.5 =  -4.88 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 64.0)
n = 1e+09, kappa = 1 ln n =    20.7: ln Pr[|K| >= 2 kappa] =     -10.5 =  -0.51 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 8.0)
n = 1e+09, kappa = 3 ln n =    62.2: ln Pr[|K| >= 2 kappa] =     -27.1 =  -1.31 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 24.0)
n = 1e+09, kappa = 10 ln n =   207.2: ln Pr[|K| >= 2 kappa] =     -83.7 =  -4.04 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 80.1)
n = 1e+09, kappa = 12 ln n =   248.7: ln Pr[|K| >= 2 kappa] =     -99.8 =  -4.82 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 96.1)
n = 1e+12, kappa = 1 ln n =    27.6: ln Pr[|K| >= 2 kappa] =     -13.5 =  -0.49 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 10.7)
n = 1e+12, kappa = 3 ln n =    82.9: ln Pr[|K| >= 2 kappa] =     -35.0 =  -1.27 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 32.0)
n = 1e+12, kappa = 10 ln n =   276.3: ln Pr[|K| >= 2 kappa] =    -110.4 =  -3.99 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 106.7)
n = 1e+12, kappa = 12 ln n =   331.6: ln Pr[|K| >= 2 kappa] =    -132.2 =  -4.78 ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = 128.1)
repaired split at mu* = n^(1/2), v0 = 8, s = 4: first regime a (a C_s mu*)^(v0-1); second regime: tail Pr[|K| >= sqrt(mu*/2)] and mu*^r e^(-mu*/2)
n = 1e+06, kappa = 3 ln n = 41.4: ln(first) =  -1.44 ln n; sqrt(mu*/2) = 22.4; ln(tail) = -0.00 ln n; ln(mu*^2 e^(-mu*/2)) = -35.2 ln n
n = 1e+09, kappa = 3 ln n = 62.2: ln(first) =  -2.30 ln n; sqrt(mu*/2) = 125.7; ln(tail) = -1.34 ln n; ln(mu*^2 e^(-mu*/2)) = -762.0 ln n
n = 1e+12, kappa = 3 ln n = 82.9: ln(first) =  -2.77 ln n; sqrt(mu*/2) = 707.1; ln(tail) = -32.48 ln n; ln(mu*^2 e^(-mu*/2)) = -18094.6 ln n
n = 1e+24, kappa = 3 ln n = 165.8: ln(first) =  -3.53 ln n; sqrt(mu*/2) = 707106.8; ln(tail) = -641715.91 ln n; ln(mu*^2 e^(-mu*/2)) = -9047801705.3 ln n
== Lemma KFD (Section 123) and Lemma KFD' (Section 125) ==
98188 conditional tests (K, omega): KFD violated 0; KFD' (union bound over minimal families) violated 0; largest Harris loss factor 4.00
== Lemma LIN (Section 126) ==
360 tests (random linear DNFs, 5 vertices): exact factorisation fails 0 times; displayed bound violated 0 times; max Pr[B'] / bound = 0.9962
```
Note on the last block: the repaired split is an asymptotic statement; the table shows where it starts to bite for the more
generous split n^(1/2), v_0 = 8 (tail below n^(-4) from n = 1e12, first-regime bound tends to n^(-4.5) only slowly because of
the factor (C_s kappa)^7).
Verdict: R323, R324, R326, R327: second AI audit: no gap found. R325: conditional; assembly: no gap found. R328, R329: second AI
audit: gap repaired (deduction of (H2); displayed bounds unchanged). C1265: false as stated. F182: confirmed, one sentence wrong.
Revision written into the proof file (run 82 revision, six bracketed annotations).
A later pass should look at: Section 129; a full write-up of the spanning-tree count of LINB with explicit constants; whether
the corrected C1265 (minimal repairs) is what the author's kernel iteration (C1269) uses; CT68 low layers versus half allowance.

### Run 82, second part: Sections 129 and 130 (rounds 1269, 1270; F183, C1269, R330 Lemma KER1), version of commit caba9ae
Read completely (42 lines). Lemma KER1: OK (rederived; structure of minimal repairs on {e absent}; the threshold can be
floor(v_0/2) - 1). Test: python3 audits/scripts/audit_r1263_r1268_dnf_union.py ker1 -> '2166464 failing (D, W, K): violations of
'B'(D) = B'(D^e) on e present' or of the containment on e absent: 0; of the cardinality bound: 0' (19 s). MINOR: F182's DNF is
covered by KER1 directly, not via PDB (annotated). Section 129 and 'Many kernels': failed attempt and plan, arithmetic checked,
nothing to audit as a proof.
Verdict: R330: second AI audit: no gap found.

## Pass of run 83 (2026-12-07): Sections 131 to 136 (rounds 1271 to 1276; R331 to R336, C1276)
Audited version: blob 9e96ad54df before the auditor revision (HEAD 0c70fd9; last author commit on the file 43d60b7). Scope: Sections
131 (with its correction paragraph), 132, 133, 134, 135, 136, read completely; Sections 121, 123, 125 to 130 and the run 82 revision
re-read for the definitions (B' of Section 121, heavy / light, D^P, (*') threshold n^(-4 - o(1))). Not read in this pass:
STATUS_ROUTE_B_CLAUDE.md, JOINT_MILESTONE_B.md entries of these rounds.

Findings by statement.
- R331 Lemma HVY (Section 131, restricted form). Steps (1), (3), (4): OK (Janson for D^P with mu(D^P) >= sum_{h in P} mu'_h;
  average over P; spanning trees with Lambda_max <= R). Step (2): GAP. The witness of a single-pair repair at an absent heavy
  pair h is a term t with t - h inside W; t may contain other heavy pairs (present), so the LIGHT residual D'_h need not be
  satisfied. Example D = (h1 or h2) and (g1 or g2), d = 1: all pairs heavy, all light residuals empty, bound of the proof = 0,
  true probability 3/160000 (a = 1/10, p' = 1/2, 5 vertices). The statement survives: repaired by auditor Lemma ENC (encoding
  W -> W + G, G a union of minimal missing sets; at most N(k, q) preimages by a branching reconstruction), which gives
  Pr[B'_{v_0}(D)] <= C(q, v_0, p') a^(v_0) for every monotone DNF with terms of at most q pairs, any size, any pair-degree.
- R332 Lemma MH (Section 132). (a): OK (rederived; a 2-set containing an absent heavy pair with failing residual is not a repair,
  so |U| >= 3 in kind (ii)). (b): split OK; first term: GAP at the interface (full residual R_h against the light residual of
  R331 / R333), repaired by Lemma ENC. Calibration: ERROR, eta_h >= 1 - p' for triangle pairs of F182's DNF (every term through
  h contains e0); exact 91/128 on 5 vertices. No registered statement uses it.
- R333 Lemma CLU (Section 133): OK with the BK inequality (MINOR: a union bound gives mu'_h, the cap at 1 needs BK). Distinct
  heavy pairs have distinct witnesses (a witness has one heavy pair); later members: at most q |S| earlier light pairs, d terms each.
- R334 Lemma TRUNC (Section 134): OK. Containment rederived (off LONG a minimal repair of D inside K completes a short term and
  is a minimal repair of D_short); bound: three cases rederived.
- R335 Theorem PDB' (Section 135): proof is a sketch. Step (1) OK. Step (2) checked for consistency (cost per vertex max(A,
  q d v_0 a); components a^c A^(v' - c) <= a max(a, A)^(v' - 1)). Step (3): MINOR, tail threshold must be n^(1/32); C is n^(o(1)).
- R336 Theorem PDB'' (Section 136): GAP, repaired: 'd |Z|^2 <= mu/2' false for eps < 1/4 with |K| <= n^(1/8) (use n^(eps/3));
  first-regime bound with mu* = n^(1/2) is n^(-1 - (v_0 - 1)/2): needs v_0 >= 8, not 6.
- C1276: follows from auditor Corollary ENC' (support n^(o(1)), polynomial size) plus R334; flagged as an AI argument that goes
  beyond a repair and needs an independent reader.

Tests. Command: python3 audits/scripts/audit_r1271_r1276_heavy_pairs.py (standard library, about 3 s). Output:
```
dec: 400 random hypergraphs (5..9 points, rank <= 3, |G| <= k <= 5): 745 valid sets in total, missed by the branching procedure: 0; largest number of valid sets for one hypergraph: 21
hvy: D = (h1 or h2) and (g1 or g2), d = 1 (all four pairs heavy, all light residuals empty, R = 0): Pr[D(W) = 0, union of kind (i) repairs >= 4] = 3/160000 = 1.875e-05 > 0 (a = 1/10; a^4 = 1e-4); step (2) of Section 131 bounds it by C prod nu_h = 0
eta: F182's DNF on 5 vertices, e0 = {0,1}, triangle pair h = {2,3}: eta_h = 91/128 (formula (1 - p') + p'(1 - p'^2)^(n-2) = 91/128); eta_h >= 1 - p' = 1/2 for every n: NOT exponentially small
exp: exponents of n (o(1) terms dropped), a = n^-1, split mu* = n^delta, A = n^(delta - 1): first-regime bound a A^(v0-1) = n^(-1 - (1 - delta)(v0 - 1)); threshold of (*'): n^-4
     R335, mu* = n^(1/8): v0 = 5: -9/2, v0 = 6: -43/8, v0 = 7: -25/4, v0 = 8: -57/8; smallest v0 with exponent < -4: 5
     R336, mu* = n^(1/2): v0 = 5: -3, v0 = 6: -7/2, v0 = 7: -4, v0 = 8: -9/2; smallest v0 with exponent < -4: 8
     R336 far terms: d |Z|^2 = n^(1/2 - eps + 2 kexp) with |K| <= n^kexp must be <= mu/2 for mu >= n^(1/2): needs kexp < eps/2; the text takes kexp = 1/8:
       eps = 1/10: exponent of d |Z|^2 = 13/20 (> 1/2)
       eps = 1/5: exponent of d |Z|^2 = 11/20 (> 1/2)
       eps = 1/4: exponent of d |Z|^2 = 1/2 (<= 1/2)
       eps = 1/3: exponent of d |Z|^2 = 5/12 (<= 1/2)
     R335 far terms: d (|K| + s v0)^2 with |K| < n^(1/16) is d n^(1/8)(1 + o(1)) > n^(1/8)/2 for every d >= 1: the tail threshold must be lowered (n^(1/32) works for d, s = n^(o(1)))
enc: 120 exact tests (random DNFs on 5 vertices, v0 = 2, 3, 4): minimal repair not of the form V(minimal missing set): 0; union bound violated: 0 (largest Pr[B'] / bound = 1.000); decoding count above 2^(k(k+q+1)): 0
unif: random width-3 DNFs on 12 variables, p = 1/2; max over 6 DNFs of S_k = E[#valid G with |G| = k; D = 0]  (k = 1: bound w (1-p)/p = 3)
       1 terms: S_1 = 0.500, S_2 = 0.375, S_3 = 0.125
       2 terms: S_1 = 0.750, S_2 = 0.688, S_3 = 0.375
       4 terms: S_1 = 0.867, S_2 = 1.125, S_3 = 0.992
       8 terms: S_1 = 0.891, S_2 = 1.355, S_3 = 1.426
      16 terms: S_1 = 0.256, S_2 = 0.610, S_3 = 0.922
      32 terms: S_1 = 0.172, S_2 = 0.422, S_3 = 0.623
      64 terms: S_1 = 0.014, S_2 = 0.062, S_3 = 0.163
     128 terms: S_1 = 0.008, S_2 = 0.038, S_3 = 0.112
```
Verdict: R331: second AI audit: gap repaired. R332: (a) no gap found; (b) gap repaired; calibration sentence false. R333: second
AI audit: no gap found (with BK). R334: second AI audit: no gap found. R335: no gap found in the checked parts (sketch); two
constants corrected. R336: second AI audit: gap repaired (v_0 >= 8; tail n^(eps/3)). Revision written into the proof file (run 83
revision, eight bracketed annotations).
A later pass should look at: Lemma ENC and Corollary ENC' once more from scratch by a different route (for example a direct
induction on k), and an exact test of ENC' with the size-restricted sets (at most b pairs per missing set) on 6 vertices; step (2)
of Section 135 if the author keeps PDB' / PDB''; whether the author's later rounds use R336 with v_0 = 6.

### Run 83, second part: Sections 137 and 138 (rounds 1277, 1278; F185, C1277, F186, C1278), version of commit 49f30a8
Read completely (33 lines). No registered lemma. F185: OK (arithmetic rederived; MINOR: expectation >= 1 is not probability
bounded away from 0). Calibration of 137: OK (|t cap E(K)| <= C(j_0 - 1, 2)). F186: OK (counterexample to C1277 confirmed by hand;
non-minimal families). Recursion paragraph of 138: the inequality Pr[kind (ii), union >= v] <= sum_h a^2 Pr[B'_{v/2 - 2}(D^h)] does
not follow (many heavy pairs can share the union; K-dependence of the two factors): annotated, part of a conjecture. No test run
(nothing finite is claimed). Verdict: F185, F186: second AI audit: no gap found; C1277 false (as the author says); C1278 open, its
supporting inequality unjustified as written.

## Pass of run 84 (2026-12-07): Sections 139 to 144 (rounds 1279 to 1284; R337 to R341, F187, F188)

Audited version: Sections as of commit f2f4bf5 (last author commit on the file; `git log -1 -- proofs/MILESTONE_B_FILTERS_CLAUDE.md`).
Scope: lines 5352 to 5591, read completely. Definitions used from earlier sections were re-read: Lemma SLC and hypothesis (S)
(Section 84), (SPR) and Lemma RDOM (Section 93), Lemma RCH (Section 100), B'_{v_0} and auditor Lemma ULR' (Section 121), CT68
(Section 124), auditor Lemma ENC / Theorem ENC (run 83 revision). Not re-audited: those earlier results themselves; Section 100's
claim that (SPR) holds for max degree; the cited literature (BCOST, Amano-Maruoka, Fischer: not read).

Findings by statement.
- Section 139, Lemma SLS (R337): OK. Step 1 rederived case by case (a* = b; first difference with a*_i = 0 < b_i; first
  difference with a*_k = 1 > b_k, where g_k^b = 0 kills E_b and every T_i^b, i > k, and for i < k with b_i = 1 the prefix agrees
  and g_i^b = 1 - a*_i = 0). Step 2: [K >= 2r] = [R >= r]; [K >= 2r + 1] = [R >= r + 1] or ([R >= r] and C_{b^(r)}). Monotone
  circuits because b is a constant vector. Size: 3s + O(t^2) suffices (all g_j^b for one b are wires of one circuit). Interface with
  SLC: matches (nested, f = J mod 2, T <= 2^(t+1)). Edge cases tested: negation as output gate, t = 0, negations feeding negations.
- Section 140, Lemma ENC-m (R338): OK as a corollary of the auditor's Theorem ENC with k = v_0 C(j - 1, 2) (the constant
  N(k, q) does not involve the number of terms). The reduction of B'_{v_0} to B'_{v_0, < j} plus L_j: OK. C1279: conjecture (refuted
  by the author in 141; confirmed).
- Section 141, F187: OK, and pointwise it is stronger than stated (Pr[B'] ~ c/n against an allowance O(1/n^2)).
  Lemma FM (R339): implication OK. Remark (a): ERROR (mixed conventions: left side averaged over the mixture, right side with the
  central-density influence). With one convention the ratio is >= 2 c (2 kappa)^(v_0) / (v_0! tau Delta), unbounded for
  kappa = Theta(log n). Remark (b): OK given ENC / ENC' (E[C(|K|, v_0) | V(G) inside K] <= C (1 + kappa)^(v_0); the product is
  n^(-v_0 + o(1)) against tau/(2N), so v_0 >= 3). MINOR: factor (1 - p') in the first paragraph.
- Section 142, CT68' (R341): OK as a conditional statement (first inequality of ULR'). Lemma RMI (R340): OK; the map
  (W, U) -> (e, S) is well defined since some pair of E(U) - W flips g; the bound counts each (W, U) at least once.
  'Reading for (H2')': the averaged bound C kappa^u / (Delta N) is correct for the left side.
- Section 143, F188: OK at the level of orders of magnitude (not a rigorous proof: 'Pr[maxdeg = d - 2] and Pr[maxdeg = d - 1] are
  comparable' and E[#top ; maxdeg = d - 1] >= c I(g)/n are supported by the Monte Carlo and by standard facts about the maximum
  degree of G(n, 1/2), not proved in the file). Consequence (a), second half: ERROR, same as 141 (a).
- Section 144: the truncated Moebius formula is ULR' with v = v_0: OK. Heuristic mechanism: ERROR (Moebius transform of an OR has
  full support; mu_f({x, y, z}) = -1). MINOR: 'factor >= 7'.

Tests (commands and outputs).
  python3 audits/scripts/audit_r1279_r1284_slices_repairs.py all        (0.5 s)
    sls: circuits 400 (K non-constant in 400) inputs 10068 violations 0
    rmi: functions 42 cases 504 violations 0; max lhs/bound for u >= 2: 1.0000; max |lhs - bound| at u = 2: 4.44e-16
    moeb (1): f(U) = [x in U, U - x meets S]: mu(x + S') = (-1)^(|S'|+1) for every nonempty S' in S; tail_v0 = (-1)^v0 C(|S| - 1, v0 - 2); mismatches 0
    moeb (1): |U| = 3 = 1 + r_x + 1, r_x = 1: mu_f({x, y, z}) = -1 (the aimed lemma of Section 144 says 0)
    moeb (2): max degree >= 4, W = star {04, 05, 06}, K = {0,1,2,3}: nonzero Moebius coefficients: {(0, 1): 1, (0, 2): 1, (0, 3): 1, (0, 1, 2): -1, (0, 1, 3): -1, (0, 2, 3): -1, (0, 1, 2, 3): 1}
    moeb (2): tail v0 = 3: -2 (formula -2); tail v0 = 4: 1 (formula 1)
    moeb (3): deficit 2: mu(x + S') = (-1)^|S'| (|S'| - 1) for |S'| >= 2: True
    thr (v0 = 3, kappa = log n, Delta = 0.1, tau = 1; lower bound of left side / upper bound of right side of (**)):
      n = 1e3: pointwise 4.305e+03, averaged 2.191e+03;  n = 1e4: 1.040e+04, 5.207e+03;
      n = 1e5: 2.034e+04, 1.017e+04;                     n = 1e6: 3.516e+04, 1.758e+04   (author's mixed reading: 5.8e3 down to 1.4e2)
    (thr uses the i.i.d. approximation Pr[absent pairs cover a 3-set] = 1/2 on {|W| = theta - 1}; this is a numerical
    illustration of the inequality in the revision, not an exact computation.)
  Author scripts rerun: r1279 ('circuits 300 inputs 8736 violations 0'), r1281 (same numbers as the text), r1282 (same table),
  r1283 (ratio/n 0.14, 0.112, 0.125, 0.0698), r1284 at n = 100, v_0 = 5, 30000 samples (N E[tail] = -56.27, se 56.2, N E|tail| = 797.8).
  Not rerun: r1284 at v_0 = 3 and at n = 200.

Verdict: R337, R338, R340: second AI audit: no gap found. R339: implication no gap found, remark (a) false as stated (ERROR).
R341: no gap found (conditional; its hypothesis is false at kappa = Theta(log n)). Section 144 heuristic: ERROR (unregistered).
A later pass should look at: a rigorous version of F188 (two-point comparability of the maximum-degree law); whether item 71 uses
the corrected Moebius coefficients; Lemma SLS against the Amano-Maruoka paper if a human can read it (possible folklore).

## Pass of run 85 (2026-12-07): Sections 145 to 151 (rounds 1285 to 1291; R342 to R346)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 5634 to 5872 as of commit f59f916 (last author commit touching the file).
Scope: all seven sections read completely, line by line. Registry rows R342 to R346 and OPEN_PROBLEMS entries C1282 to C1288
read. Not audited: FAILED_APPROACHES F189 beyond its summary in Section 151; the cited papers (not read).

Findings by statement.
- R342 Lemma CSV (Section 145). (a) OK: f = [x in U] phi(U cap Abar) on disjoint coordinates, so mu_f(x + V) = mu_phi(V) and 0
  elsewhere; mu_phi(V) = (-1)^(|V|-r) C(|V|-1, r-1) rederived (induction on |V| with Pascal); tail = A(m, r, v_0 - 1).
  (b) OK ((1-1)^(j-1) = 0 needs j >= 2, hence s >= 2). (c) OK (Abel; the stated bound includes the harmless extra term w_m).
  Examples A(8, r, 4), A(8, r, 6) reproduced. Application paragraph: heuristic, labelled so; superseded by Section 146.
- R343 Lemma GEO (Section 146). (a) OK. (b) OK: inclusion-exclusion over S, geometric sum valid because c_x <= m_x, expansion
  lambda^c = prod (1 + (lambda - 1)[a in U]), |T| <= |S| + sum |V_x|. (c) OK. Computation (A): ERROR in two data values
  (float lgamma; see revision item 1). Application paragraph: the 'non-geometric correction O(kappa^2 / n)' is not the right
  order; replaced by the finite-difference identity (revision item 2). The statement that the Hermite-type corrections are of
  relative order 1 / log n is the auditor's reading of the numbers and of the Gaussian approximation, not a proof.
- R344 Lemma GEO-Phi (Section 147). OK (c_T >= 0 integers; each factor lambda^(c_T) - 1 = O(|lambda - 1|) with a constant depending on
  c_T; families with union S have >= ceil(|S|/t) members). Triangle application: f(U) = [Phi(U) >= theta - #tri(W)] with
  monomials V(M), |V(M)| in {2, 3}: OK. 'ratio 1 + O(1/n^2)': not supported (revision item 3).
- R345 Lemma COMP (Section 148). OK (multilinear expansion, separate summation; exponent to be read as max(0, .)).
- Section 149: computation reproduced (s = 2). The decomposition on {Z(W) = s - 1} is correct; the rest is heuristic.
  Citations Friedgut-Kalai 1996, Bourgain-Kalai, Razborov, Alon-Boppana: consistent with the auditor's memory, not checked.
- R346 Lemma LAT (Section 150). (a) formula OK (GEO (a) holds for complex lambda; l = 0 term vanishes); 'no cancellation' is
  true for the largest coset, not for each coset (MINOR). (b) OK. 'Consequence for C1287': heuristic; see revision item 3.
- Section 151: identity [2(E+e) + X >= 2t+1] = [E+e >= t+1] OR ([E+e >= t] AND X) OK; 'by R345' needs the direct computation of
  revision item 4 (ii) (linked thresholds). Computation reproduced. Choice of direction: an opinion, not audited as mathematics.

Tests (python3 audits/scripts/audit_r1285_r1291_signed_tail.py, 6 s, output):
    csv: (a) brute force |K| <= 7: 378 tails, mismatches 0
    csv: A(8,r,4) = [-35, 85, -55, 1, 1, 1, 1, 1]  A(8,r,6) = [-21, 99, -181, 155, -55, 1, 1, 1]
    csv: (b) sum_r A = 0 for m < 40, 2 <= s < 15: True
    csv: s = 1 (v_0 = 2 in (a)): sum_r A(m,r,1) = [1, 2, 3, 4, 5, 6] (= m, not 0: (b) and (c) need s >= 2, i.e. v_0 >= 3)
    fd: finite-difference identity and binomial moments: 1040 cases, mismatches 0
    geo: (b) valuation >= v_0 - 2k: 504 cases, violations 0, exponent attained in 404
    geo: (c) unweighted sum of tails, v_0 > 2k: 171 cases, nonzero 0
    geo: (a) exact rationals: True
    phi: R344 valuation >= ceil(v_0/t) - 1 and zero at lambda = 1 for v_0 > t: 240 cases, violations 0, attained 163
    comp: R345 valuation >= ceil(v_0/t) - k, zero at lambda = 1 for v_0 > kt: 180 cases, violations 0, attained 98
    dep: linked thresholds (r, r - 1) of Section 151: 240 cases, valuation below ceil(v_0/t) - 2 in 0; min slack 0
    lat: (a) filter formula matches direct coset sums (m <= 14, q <= 5): True
    lat: m=10, s=6, q=2 coset sums: [-1376, 1376]  max|A| = 1001
    lat: min / max of max|coset|/max|A| over the range: 0.425 at (m,s,q)=(14, 14, 3), 2.387
    lat: single cosets with sum exactly 0: 26, e.g. [(2, 2, 3, 3), (2, 2, 4, 3), (2, 2, 4, 4), (2, 2, 5, 3), (2, 2, 5, 4), (2, 2, 5, 5)]
    lat: (m,s,q) with ALL coset sums 0: []
    rho: exact rational recomputation of r1286 (A) (same model: m ~ Bin(k-1,1/2), k ~ Poisson(ln n), w_r = P[Bin(n-1,1/2) = d-r])
    rho: n=1000 d=549 lambda-1=0.2124: v0=5: rho=0.001401 (+)  v0=7: rho=1.287e-07 (+) | fixed m=8: E A/E|A| = 0.001932 (v0=5), 1.959e-07 (v0=7); /eps^(v0-2): 0.2016, 0.0004532; kappa^2/n = 0.0477
    rho: n=10000 d=5186 lambda-1=0.07684: v0=5: rho=0.0001184 (+)  v0=7: rho=5.347e-08 (+) | fixed m=8: E A/E|A| = 0.0001287 (v0=5), 3.952e-08 (v0=7); /eps^(v0-2): 0.2835, 0.01475; kappa^2/n = 0.00848
    rho: n=100000 d=50675 lambda-1=0.02733: v0=5: rho=7.165e-06 (+)  v0=7: rho=5.946e-10 (+) | fixed m=8: E A/E|A| = 6.491e-06 (v0=5), 3.806e-10 (v0=7); /eps^(v0-2): 0.318, 0.02497; kappa^2/n = 0.00133
    rho: n=1000000 d=502377 lambda-1=0.009549: v0=5: rho=3.744e-07 (+)  v0=7: rho=4.376e-12 (+) | fixed m=8: E A/E|A| = 2.917e-07 (v0=5), 2.475e-12 (v0=7); /eps^(v0-2): 0.335, 0.03117; kappa^2/n = 0.000191
    osc: m=10 s=6 eps=0.1: oscillating weights E A = 275.2 (E|A| = 2756); geometric lambda = 1 + 2 eps: 0.07548
    osc: m=10 s=6 eps=0.01: oscillating weights E A = 27.52 (E|A| = 2756); geometric lambda = 1 + 2 eps: 6.797e-07
    osc: m=8 s=4 eps=0.1: oscillating weights E A = 17.6 (E|A| = 179.6); geometric lambda = 1 + 2 eps: 0.6591
    osc: m=8 s=4 eps=0.01: oscillating weights E A = 1.76 (E|A| = 180); geometric lambda = 1 + 2 eps: 0.0005691
Author scripts rerun: r1285 (1295 cases, 0 mismatches), r1286 (same output as the text, including the two wrong values),
r1287 with arguments '40 3000' (same numbers as the text; default 4000 samples gives -2.34 (15.6) / 148.6, 18.91 (39) / 305.6,
-59.28 (41) / 270.3; part (B) same exponents), r1288 with default 3000 samples (AND: -9.36 (11.7) / 98.8, -27.3 (17.9) / 110.5;
OR: -14.04 (11.6) / 100.9, -34.06 (23.9) / 160.4; the text quotes a 2500-sample run, not rerun), r1289 '100 30000 5 2' (same as
the text; s = 4 not rerun), r1290 (same), r1291 '100 12000 5' (same).

Verdict: R342 to R346: second AI audit: no gap found. ERROR in data (Section 146 table, v_0 = 7 at n = 1e5, 1e6). Heuristic
applications: one over-pessimistic reading corrected (no kappa^2 / n term), one missing hypothesis stated (higher differences of
the threshold law, not only consecutive ratios).
A later pass should look at: whether rounds 1292, 1293 use 'ratios 1 + o(1)' (C1288) where higher differences are needed; a proof
of 'differences of order j of the binomial law near the top are O((log n / n)^(j/2)) relative' (would make part (i) of C1284
rigorous); the 2500-sample run of r1288; the literature attribution (Sah-Sawhney / Berkowitz) with network access.

## Pass of run 86 (2026-12-07): Sections 152 to 159 (rounds 1292 to 1299; R347 to R352)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 5933 to 6198 at commit 79b49c1 (Sections 152 to 159; last author commit
touching them: 79b49c1, round 1299). Section 160 (round 1300, commit af6a442) arrived during the run: not audited.
Scope: every lemma statement and proof read line by line and rederived; the computations compared with reruns where cheap; the
heuristic paragraphs and conjectures C1289 to C1292 read but not audited as proofs (they are not claimed as proofs).

Findings by lemma.
- R347 Lemma ACT (a): OK. Inactive gates are constants on the Boolean lattice of K. (b): OK. On {A(W, K) = A} the thresholds of the
  active gates range over r_i in [1, Phi_i(K)] (gate i = [Phi_i >= r_i] with Phi_i(empty) = 0 is non-constant iff 1 <= r_i <= Phi_i(K)),
  which is the range of Lemma COMP with R_i = max Phi_i (admissible by the run 85 remark); the hypothesis 'geometric given the inactive
  values' is part of the statement. (c): ERROR in the last display, Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j. Counterexamples and
  exact numbers: see the output below (actc) and item 1 of the run 86 revision in the proof file. Repaired for degree-threshold gates
  at pairwise distinct vertices by auditor Lemma ACT' (complete proof in the proof file). OPEN for general vertex-local gates. The first
  display of (c) (sum over j of Pr[|A| = j] O(eps^(ceil(v_0/t) - j))) is (b) summed over A; for j > ceil(v_0/t) it is weaker than the
  trivial bound.
- R348 Lemma ONE: OK. MINOR: misprint in the generating function (sign of the lambda^(-Phi) term and the constant); sum |beta_j| <= k.
- R349 Lemma DIFF: OK. It is the auditor identity of run 85 with j shifted by one; the author's proof (Newton's forward formula plus
  derivatives of Lemma GEO (a) at lambda = 1) is a second, independent derivation and was checked: (1/j!) d^j/d lambda^j of
  sum_{i >= s} C(m, i) (lambda - 1)^(i-1) at 1 is C(m, j + 1) [j + 1 >= s]. Consequences (a), (b): OK. (c): OK as a conditional
  statement (constants depend on m). 'Corner term' paragraph: MINOR wording (annotation in Section 154); its conclusion ('window
  artifacts, paid back in a real joint law') is heuristic.
- Section 155 (definition, C1291): MINOR (d_g = r(W) only for the edge count).
- R350 Lemma SPLIT: OK (three cases; |R| <= 2 x 2^(v_0) C(|K|, v_0) by ULR').
- R351 Lemma LOCPAT: OK (on Const, F = H_l(G) as functions on subsets of K; off Const, R = Tail(F)).
- R352 Lemma REM: OK. Interface with R340 (RMI) checked: RMI counts all repairs of size u (not only minimal ones), with K
  independent of W, and I = sum_e Pr[e pivotal]; REM uses it for minimal repairs of size < j_0 inside K, which is a sub-count.
  Second bound: constant depends on j_0 (stated in the final display, not in the intermediate one).

Tests run. Command: python3 audits/scripts/audit_r1292_r1299_active_split.py (act about 40 s, the rest about 65 s). Output:
    act: R347 (b) valuation >= ceil(v_0/t) - |A| with inactive gates frozen: 240 cases, violations 0, attained 69
    actc: n=5 a=0.4 d=3 brute force: P[one active]=0.135680 P[two vertices active]=0.046690 (formula 0.135680, 0.046690); ratio P2/P1^2 = 2.536; same vertex, levels d and d+1: P[both active]=0.031040, ratio to P1^2 = 1.69
    actc: n=100 kappa=6.0 d=50: P[one active]=0.013526 P[two active]=0.00026413 ratio P2/P1^2=1.444 | same vertex, levels d and d+1: P[both active]=0.009514 = 52 P1^2 | k=5: k P1=0.0676, C(k,2) P1^2=0.00183, C(k,2) P2=0.00264 | k=10: k P1=0.1353, C(k,2) P1^2=0.00823, C(k,2) P2=0.01189 | k=20: k P1=0.2705, C(k,2) P1^2=0.03476, C(k,2) P2=0.05019 | k=40: k P1=0.5410, C(k,2) P1^2=0.14270, C(k,2) P2=0.20603
    actc:    ACT' j=1: exact 0.013526 <= 0.028366 <= 0.066855: True
    actc:    ACT' j=2: exact 0.00026413 <= 0.0012299 <= 0.0059564: True
    actc: n=1000 kappa=6.0 d=500: P[one active]=0.00045135 P[two active]=3.1424e-07 ratio P2/P1^2=1.543
    actc:    ACT' j=1: exact 0.00045135 <= 0.00090719 <= 0.0021189: True
    actc:    ACT' j=2: exact 3.1424e-07 <= 1.2574e-06 <= 5.8759e-06: True
    actc: n=1000 kappa=2.0 d=500: P[one active]=5.0416e-05 P[two active]=7.6078e-09 ratio P2/P1^2=2.993
    actc:    ACT' j=1: exact 5.0416e-05 <= 0.0001008 <= 0.0003027: True
    actc:    ACT' j=2: exact 7.6078e-09 <= 2.7972e-08 <= 1.6322e-07: True
    actc: n=1000 kappa=20.0 d=500: P[one active]=0.0047285 P[two active]=2.5188e-05 ratio P2/P1^2=1.127
    actc:    ACT' j=1: exact 0.0047285 <= 0.01008 <= 0.021189: True
    actc:    ACT' j=2: exact 2.5188e-05 <= 0.00011703 <= 0.00049374: True
    one: window sum = (lam^(M+1) - lam^(c-Phi))/(lam-1): mismatches 0; text formula at Phi=1,c=6,M=12,lam=7/5: 18.3590 vs direct 184.9831
    one: R348 valuation >= ceil(v_0/t) - 1 for k in {1,2,4,6} gates of one statistic: 180 cases, violations 0, attained 43
    diff: R349 identity on 300 random integer instances: mismatches 0; valuations for r^D lam^(r-1), (m,s)=(10,4),(12,6), D=0,1,2: [3, 2, 1, 5, 4, 3]
    split: R350 on 400 random (F_loc, F_glob, v_0): violations 0; R351 on 400 random (H, L, G): violations 0 (Const failed in 264; max |R| / (2^v0 C(|K|,v0)) = 0.083); ULR' bound for 400 arbitrary Boolean h: violations 0
    rem: n=5 kappa=1.0 parts=['triangle 012']: sum I = 0.7500, j_0 = 4, Pr[NC] = 0.01900, R352 bound = 0.15000, ok = True
    rem: n=5 kappa=1.0 parts=['edge 01', '01 and 23']: sum I = 2.0000, j_0 = 5, Pr[NC] = 0.03000, R352 bound = 5.26000, ok = True
    rem: n=5 kappa=1.0 parts=all five: sum I = 4.8125, j_0 = 5, Pr[NC] = 0.05462, R352 bound = 12.65688, ok = True
    rem: n=5 kappa=2.5 parts=['triangle 012']: sum I = 0.7500, j_0 = 4, Pr[NC] = 0.15625, R352 bound = 2.20312, ok = True
    rem: n=5 kappa=2.5 parts=['edge 01', '01 and 23']: sum I = 2.0000, j_0 = 5, Pr[NC] = 0.18750, R352 bound = 195.71875, ok = True
    rem: n=5 kappa=2.5 parts=all five: sum I = 4.8125, j_0 = 5, Pr[NC] = 0.33008, R352 bound = 470.94824, ok = True
Author scripts rerun: experiments/s41/r1293_rank_loss.py (default cases; exponents as in the text), r1294_corner.py (as in the text;
it also prints a third case, theta = 2B - 3, exponents 1.016 and 2.014, not quoted in the text). r1296_split.py: no output within
100 s, not rerun. r1292, r1295, r1297, r1299: not rerun (Monte Carlo; the exact values of the actc mode reproduce the activity
probabilities of the r1292 table: k P1 and C(k, 2) P2 are 0.068 / 0.0026, 0.135 / 0.0119, 0.27 / 0.050 (union bounds) against the
measured 0.065 / 0.0025, 0.123 / 0.011, 0.237 / 0.038).

Verdict: R347 (a), (b), R348, R349, R350, R351, R352: second AI audit: no gap found. R347 (c): second AI audit: gap repaired for
degree-threshold gates at distinct vertices (auditor Lemma ACT'); second AI audit: OPEN GAP for general vertex-local gates.
A later pass should look at: Section 160 onward (R353 DISJ, F190, C1293); whether later rounds use the product bound of R347 (c)
for gates that are not degree thresholds at distinct vertices; a joint anti-concentration statement for several count statistics
(what a general ACT' needs); r1296 with a longer time limit.

## Pass of run 87 (2026-12-07): Sections 160 to 164 (rounds 1300 to 1304; R353 to R357)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 160 to 164 at HEAD 41af475 (author commits af6a442 to 6db57ef, rounds
1300 to 1304; the last author commit touching the file, 10dcada, concerns Section 167). Sections 165 to 167 (rounds 1305 to 1307,
R358, R359, F191, C1295, C1296): not audited.
Scope: every statement and proof read line by line and rederived by hand before running anything; exact tests written
independently of experiments/s41/r1300..r1304 (none of the author scripts was rerun). Literature pointers (Petrov, de Boor,
Abramowitz-Stegun 6.4.11) not opened; the polygamma series psi^(k)(u) = (-1)^(k+1) k! sum_i (u + i)^(-(k+1)) was used directly.

Findings by lemma.
- R353 Lemma DISJ: OK. Pivotality for an OR over disjoint supports factorises; third display is REM's first bound summed
  (kappa^u <= max(1, kappa)^(j_0)). F190: OK as a refutation of C1292 (i). C1293: a conjecture, read only.
- R354 Lemma DIFF-Phi: OK (Newton forward formula, hockey stick, degree count). R > max Phi is necessary. Corollary constant: OK
  (exact formula for the tail of an arbitrary F in item 2 of the run 87 revision; maximum 1 + sum_u C(k,u) C(k-u-1, v_0-u-1)).
  Lemma SUB: OK; the 'Hence ... O((1 + |z|)^C sigma_S^(-(ceil(v_0/2) - 1)))' sentence rests on computation (B) (j <= 4) at that
  point of the file and becomes a proof only with R356.
- R355 Proposition EDGE: OK given LLT', and OK unconditionally with R356 (Section 163). Three reading notes (item 4 of the
  revision): position of the window; meaning of e^(-z^2/2) / sigma; large |z|. The averaging over K: E[C(|K|, v_0) C(|K|, 2)^(j+1)]
  is a moment of a binomial variable of mean kappa, <= C(v_0, j) max(1, kappa)^(v_0 + 2j + 2); for the series in j the reduction to
  |K| <= L of Section 164 is what makes it rigorous (Section 162 alone is loose here: MINOR, closed by Section 164).
- R356 Lemma BIN-DIFF: statement OK; proof: GAP (small), repaired. Step (ii) bound of |H'| false for j > sigma (1 + |z|);
  polygamma bound not uniform in m; Cauchy radius off by a factor 2; step (iv) justified by the wrong property. All four corrected
  in item 3 of the revision; the final inequality is the stated one. LLT' of Section 162 with C_j = C^j would be false (the
  sqrt(j) is necessary): with general C_j it is not contradicted.
- R357 Proposition DEG-EDGE: large-|K| reduction OK (Chernoff (e kappa / L)^L; natural logarithm). (a): OK. (b): OK (f(U) = [x in U]
  [m(U) >= r] with r >= 1 when the gate is not already 1; R349 gives j >= v_0 - 2; allowance by Russo). (c): OK, two notes (missing
  (1 + |z|)^C in the ratio; the polylog threshold is fixed by sigma_S^2 >= 2 L^2 and the series in j).
- Closing summary of item 72: consistent with the sections.

Tests run. Command: python3 audits/scripts/audit_r1300_r1304_count_thresholds.py (about 205 s, almost all in bindiff). Output
(edge and deg tables abridged to M = 400 and M = 25600; bigk abridged):
    disj: 300 random OR's of 2..4 monotone functions on disjoint supports, exact: violations 0; max of sum I(L_i) prod q / I(L) = 0.9205 (<= 1)
    diffphi: 243 (instance, v_0) pairs with t in {1,2,3}, integer c_T in [1,3]: identity and the vanishing of Tail(C(Phi,j+1)) for j < ceil(v_0/t) - 1 (368 cases): violations 0
    diffphi: control with R = 3 <= max Phi = 6: lhs -5, rhs 5 (differ: hypothesis R > max Phi is used)
    mob: |Tail_v0(f)| / (2^v0 C(k,v0) max|f|) over 4000 random f, k <= 6: max 0.8750 (<= 1); extremal sign pattern at k = 6, v0 = 3: Tail = 50, bound 160, exact maximum 1 + sum_u C(k,u) C(k-u-1, v0-u-1) = 50
    bindiff: M = 64, p' = 1/2, sigma = 4.00, j <= 4: C_eff = 0.389 at (z, j) = (0.0, 2); without sqrt(j): 1.073 at (0.0, 4)
    bindiff: M = 400, p' = 1/2, sigma = 10.00, j <= 25: C_eff = 0.501 at (z, j) = (2.5, 1); without sqrt(j): 2.911 at (0.0, 24)
    bindiff: M = 1600, p' = 1/2, sigma = 20.00, j <= 100: C_eff = 0.637 at (z, j) = (5.0, 1); without sqrt(j): 5.600 at (-0.05, 99)
    bindiff: M = 300, p' = 1/3, sigma = 8.16, j <= 16: C_eff = 0.470 at (z, j) = (0.0, 14); without sqrt(j): 2.265 at (0.0, 15)
    bindiff: M = 900, p' = 1/3, sigma = 14.14, j <= 50: C_eff = 0.582 at (z, j) = (-3.54, 1); without sqrt(j): 4.096 at (0.0, 50)
    bindiff: M = 1000, p' = 1/10, sigma = 9.49, j <= 22: C_eff = 0.503 at (z, j) = (-2.32, 1); without sqrt(j): 2.721 at (0.0, 22)
    bindiff: M = 1000, p' = 9/10, sigma = 9.49, j <= 22: C_eff = 0.526 at (z, j) = (2.32, 1); without sqrt(j): 2.832 at (0.0, 22)
    hprime: M = 400, z = 0, j = sigma^2/4 = 25: |H'(x+j)| ~ 0.2557, (1+|z|)/sigma = 0.1000, ratio 2.56
    hprime: M = 25600, z = 0, j = sigma^2/4 = 1600: |H'(x+j)| ~ 0.2514, (1+|z|)/sigma = 0.0125, ratio 20.11
    edge: exact E[Tail_v0 | K, E(K) absent] / ( Pr[B = theta] sigma^-(ceil(v0/2)-1) ), |K| = 6, p' = 1/2
      M =    400 z = 0: v0=3:    -44.023  v0=4:    -33.283  v0=5:    -59.382  v0=6:    +27.126
      M =    400 z = 3: v0=3:  +1431.254  v0=4:  +1139.096  v0=5:  +5809.401  v0=6:  +1170.680
      M =  25600 z = 0: v0=3:     -7.613  v0=4:     -6.238  v0=5:   -192.116  v0=6:    -13.867
      M =  25600 z = 1: v0=3:   +104.222  v0=4:    +44.258  v0=5:    -39.963  v0=6:     -9.639
      M =  25600 z = 3: v0=3:   +383.470  v0=4:   +192.140  v0=5:  +1933.961  v0=6:   +212.722
    deg: exact E[Tail_v0 | x in K, 5 absent K-neighbours] / ( Pr[B = d] sigma^-(v0-2) ), p' = 1/2
      M =    400 z = 0: v0=3:     -2.377  v0=4:     -8.992  v0=5:     +3.748  v0=6:     +2.330
      M =  25600 z = 0: v0=3:     -0.312  v0=4:     -9.984  v0=5:     +0.506  v0=6:     +2.989
      M =  25600 z = 3: v0=3:    +32.608  v0=4:    +85.799  v0=5:    +95.129  v0=6:    +30.606
    bigk: n = 10000, kappa = 9.21, L = 69: Pr[|K|>=L] = 1.93e-36 (n^-5 = 1.0e-20); E[2^6 C(|K|,6) 1] = 1.50e-26; tau/N scale n^-2 = 1e-08
    bigk: n = 1000000, kappa = 41.45, L = 307: Pr[|K|>=L] = 5.63e-154 (n^-5 = 1.0e-30); E[2^6 C(|K|,6) 1] = 4.00e-140
Limits of the tests: bindiff covers M <= 1600 only (constant C(p') observed, not proved to stay below 0.64); the edge and deg
tables use one fixed K-pattern (|K| = 6, all pairs of E(K) absent) and p' = 1/2; the average over K and the comparison with the
allowance were checked by hand only. Proposition DEG-EDGE (c) has no numerical test.

Verdict: R353, R354, R355, R357: second AI audit: no gap found. R356: second AI audit: gap repaired (proof steps; statement
unchanged).
A later pass should look at: Sections 165 to 167 (R358 CHF, R359 MESO, F191, C1295, C1296; Section 167 was corrected twice by the
author after posting: read the final text); a numerical test of DEG-EDGE (c) with |S| of intermediate size; BIN-DIFF for p'
depending on n is not claimed and would need C(p') explicit.


## Pass of run 88 (2026-12-07): Sections 165 to 169 (rounds 1305 to 1309; R358 to R361)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 165 to 169 at HEAD 6b71b3a (author commits for rounds 1305 to 1309, last
one 164f3f3; Section 167 in its final form after the author's corrections d18ac9b, 10dcada). Sections 170, 171 (rounds 1310, 1311:
computations, C1298, C1299): read once, NOT audited, scripts not rerun.
Scope: every statement and proof of Sections 165, 167, 168, 169 read line by line and rederived by hand before running anything.
Section 166 (Monte Carlo of the characteristic function) read, not rerun (numpy). Author scripts r1308, r1309 read, not rerun
(numpy); their content was recomputed independently in the standard library (exactly where possible). Literature (Gilmer-Kopparty,
Sah-Sawhney, Berkowitz, MacWilliams, Lidl-Niederreiter) not opened; the alternating-matrix rank formula was checked by brute force
for m <= 6.

Findings by statement.
- F191 (matching conditioning gives a comb): OK (qualitative; not tested).
- R358, Lemma CHF: OK. Fourier inversion on the lattice, Delta^j <-> (e^(-i theta) - 1)^j, |e^(-i theta) - 1| = 2 |sin(theta/2)| <=
  min(|theta|, 2); the Gaussian part is extended to the whole line; the Gamma integral is correct; outer part <= 2^j eps.
  Test (mode chf): Bin(M, 1/2) with c sigma^2 = M/8, theta_0 = pi: ratio to the bound 0.995 (M = 50), 0.9994 (M = 400), j <= 8:
  the bound is essentially sharp. MINOR: the sentence after the lemma needs max w >= c / sigma.
- Reduction and C1295 (Section 165): MINOR. 'linear' is right for triangles (one vertex in K: coefficient X_ku X_kw on the pair uw),
  wrong for H with >= 4 vertices (K4: cubic terms). C1295 is a conjecture, superseded by C1296.
- R359, Lemma MESO, two displayed bounds: OK. First: (F - G)(Phi - c) - (F - G)(-c) = Pr[-c < Z <= Phi - c] - (G(Phi - c) - G(-c)),
  a window of length Phi(U) in [0, X]; truncated Moebius bound for real h: |Tail(h)| <= (1 + sum_(j < v_0) C(k, j) C(k-j-1, v_0-1-j))
  sup |h| <= 2^(v_0) C(k, v_0) sup |h| (mode tmb: closed formula checked against Moebius inversion, inequality for k <= 40).
  Second: Taylor with remainder at order ceil(v_0/t); gives one term, the displayed sum is larger. OK.
- R359, 'Fourier form of the window error': GAP, repaired. The display is false: the discrete kernel sum_(a < y <= a+l) e^(-i theta y)
  and the continuous kernel int_a^(a+l) e^(-i theta y) dy differ by up to l |theta| / 2, and g-hat is not supported in [-pi, pi].
  Counterexamples (mode win): Fejer lattice law (right side exactly 0, left side 4.3e-3); Bin(M, 1/2) against its Gaussian
  (left side 48 to 190 times the displayed right side). Corrected inequality with two more terms proved in the Auditor revision;
  in the application the extra terms are X / (2 pi sigma_T^2), negligible. C1296 (i), (ii) unchanged.
- Section 167, allowance: MINOR. I(g) is of order N n p'^2 / sigma_T, not N / sigma_T (conservative).
- R360, Lemma DEC1: ERROR in the statement, repaired. The cross term of Q(y_1, y_2) - Q(y_1', y_2) is sum_u y_2,u a_u, not twice it
  (Q sums over u < w). Counterexample to the display: n = 3, p' = 1/2, theta = pi/2, |phi|^2 = 0.78125 > D = 0.75 (exact). For
  n = 4, 5, 6 the displayed bound was not violated on the grid tested, but it has no proof. Correct bound D'(theta) =
  E prod |q + p' e^(i theta a_u)| (auditor Lemma DEC1'), which also allows terms linear in the star of v (needed for the conditioned
  count: the original hypothesis 'L linear in pairs not touching v' does not cover the claimed application). Consequences:
  reading (c) (vacuous at pi, largest rate at pi/2) is an artefact of the wrong factor; the table column pi/2 is in addition a
  Monte Carlo artefact (exact -log D / n = 0.310, 0.328, 0.337, not 1.456, 3.803, 4.917: the event y_1 = y_1' has probability
  2^(-|A|)); readings (a), (b) were numerical at 8 values of theta and are replaced by the proved rate of auditor Lemma DEC1'':
  D'(theta) <= exp(-p'q m/4) + exp(-p'q |B| (1 - exp(-2 (p'q)^2 m theta^2 / pi^2))) for |theta| <= pi. Hence C1296 (ii) holds on all
  of [n^(-1+delta), pi]; C1297 (b) is void; C1297 (a) (the range [theta_1, n^(-1+delta)]) and C1296 (i) remain open.
- R361, Lemma PAR: OK. Gauss sum: |E_y (-1)^(Q + l)|^2 = E_h [h in rad] (-1)^(Q(h) + l(h)) 2^(-rank) and Q + l is additive on the
  radical; rank distribution by MacWilliams' formula. Tests (mode par): formula = brute force for m <= 6; exact constant
  sup_m 2^(m/2) E 2^(-rank/2) = 1.6460 (m <= 300); E(-1)^T for n = 3..7 by direct enumeration of all graphs (no reduction):
  0.75, 0.5, 0.21875, 0.0898438, 0.0247803, equal to the author's values (n = 8 not recomputed). MINOR: wording of the comparison
  with 2^(-(n-1)/2). The 'Consequence for C1297 (b)' paragraph is superseded (no window near pi is needed).

Tests run. Command: python3 audits/scripts/audit_r1305_r1309_fourier_triangle.py all (about 45 s, of which par 40 s). Output:
    chf: Lemma CHF for X = Bin(M, 1/2): |phi(theta)| = |cos(theta/2)|^M <= exp(-M theta^2 / 8) on [-pi, pi]
         (c sigma^2 = M/8, theta_0 = pi, eps = 0): bound Gamma((j+1)/2) / (2 pi (M/8)^((j+1)/2))
         M = 50: max over j <= 8 of (max_x |Delta^j w|) / bound = 0.9950  (must be <= 1)
         M = 400: max over j <= 8 of (max_x |Delta^j w|) / bound = 0.9994  (must be <= 1)
         int |t|^0 exp(-a t^2) dt: numeric 0.92145488, Gamma((j+1)/2) a^(-(j+1)/2) = 0.92145488
         int |t|^1 exp(-a t^2) dt: numeric 0.27027027, Gamma((j+1)/2) a^(-(j+1)/2) = 0.27027027
         int |t|^2 exp(-a t^2) dt: numeric 0.12452093, Gamma((j+1)/2) a^(-(j+1)/2) = 0.12452093
         int |t|^5 exp(-a t^2) dt: numeric 0.03948433, Gamma((j+1)/2) a^(-(j+1)/2) = 0.03948433
    tmb: tail(h) = sum_{|U| >= v0} mu_h(U) for REAL h on subsets of K: sup over |h| <= 1 equals
         1 + sum_{j < v0} C(k, j) C(k - j - 1, v0 - 1 - j); compare with 2^v0 C(k, v0)
         violations for 1 <= v0 <= k <= 40: 0
         k = 6, v0 = 2: Moebius tail -2.6034784746, closed formula -2.6034784746
         k = 6, v0 = 4: Moebius tail -3.7762312734, closed formula -3.7762312734
    win: Fourier form of the window error (Section 167), as stated:
         sup |Pr[a < Z <= a+l] - (G(a+l) - G(a))| <= (1/2pi)[X int_{|th|<=th1} |phi - ghat| + pi int_{th1<=|th|<=pi} (|phi| + |ghat|)/|th|]
         (1) Fejer law: sum_y G'(y) = 0.999997, phi(0.5) = 0.500000 (ghat = 0.5), phi(1) = 0.000002 (ghat = 0)
             a = -1, l = 1, theta_1 = pi: left side = |G'(0) - int_-1^0 G'| = 0.004334; stated right side = 0
         (2) Bin(400, 1/2) vs Gaussian, X = 5, theta_1 = pi: left side 5.970e-03; stated right side 1.246e-04; corrected right side (two more terms) 8.082e-03; X / (2 pi sigma^2) = 7.958e-03
         (2) Bin(1600, 1/2) vs Gaussian, X = 10, theta_1 = pi: left side 2.972e-03; stated right side 3.116e-05; corrected right side (two more terms) 4.010e-03; X / (2 pi sigma^2) = 3.979e-03
         (2) Bin(6400, 1/2) vs Gaussian, X = 20, theta_1 = pi: left side 1.484e-03; stated right side 7.792e-06; corrected right side (two more terms) 1.997e-03; X / (2 pi sigma^2) = 1.989e-03
    dec: Lemma DEC1 (R360), exact enumeration. stated: |phi|^2 <= E prod |q + p e^(2 i theta a_u)|;
         auditor: |phi|^2 <= E prod |q + p e^(i theta a_u)| (each triangle through v is counted once in Q)
         n = 3, |A| = 1, p' = 1/2, perturbation none: stated bound violated at 25/48 grid points (worst theta = 1.5708: |phi|^2 = 0.781250 > D_stated = 0.750000); corrected bound violated at 0/48
         n = 4, |A| = 1, p' = 1/2, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 4, |A| = 2, p' = 1/2, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 5, |A| = 2, p' = 1/2, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 5, |A| = 2, p' = 1/3, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 6, |A| = 2, p' = 1/2, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 6, |A| = 3, p' = 1/2, perturbation none: stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 5, |A| = 2, p' = 1/2, perturbation random (pairs off v and star of v): stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 6, |A| = 3, p' = 1/2, perturbation random (pairs off v and star of v): stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 6, |A| = 2, p' = 2/3, perturbation random (pairs off v and star of v): stated bound violated at 0/48 grid points; corrected bound violated at 0/48
         n = 3, theta = 1.5708: |phi|^2 = 0.781250, D_stated = 0.750000, D_corrected = 0.926777
         n = 3, theta = 3.1416: |phi|^2 = 0.562500, D_stated = 1.000000, D_corrected = 0.750000
    rate: corrected D(theta) = E prod_{u in B} |q + p e^(i theta a_u)| at p' = 1/2 (Monte Carlo, 2000 samples) against the
          auditor bound exp(-pq m/4) + exp(-pq |B| (1 - exp(-2 (pq)^2 m theta^2 / pi^2))); columns: theta, -log D / n, -log bound / n
          n = 30: 0.03: 0.000 / -0.0116; 0.1: 0.002 / -0.0115; 0.3: 0.017 / -0.0102; 1: 0.126 / 0.0013; 1.05: 0.135 / 0.0023; 1.57: 0.217 / 0.0128; 2: 0.201 / 0.0190; 3: 0.317 / 0.0254; 3.14: 2.652 / 0.0257   bound holds: True
          n = 60: 0.03: 0.000 / -0.0025; 0.1: 0.004 / -0.0021; 0.3: 0.030 / 0.0009; 1: 0.176 / 0.0223; 1.05: 0.187 / 0.0233; 1.57: 0.820 / 0.0291; 2: 0.209 / 0.0299; 3: 0.287 / 0.0301; 3.14: 3.833 / 0.0301   bound holds: True
          n = 120: 0.03: 0.001 / -0.0001; 0.1: 0.008 / 0.0007; 0.3: 0.049 / 0.0076; 1: 0.245 / 0.0306; 1.05: 0.844 / 0.0307; 1.57: 2.007 / 0.0307; 2: 0.214 / 0.0307; 3: 0.240 / 0.0307; 3.14: 5.173 / 0.0307   bound holds: True
          exact small cases (n = 5, 6; p' = 1/2, 1/3, 2/3): max D_corrected / bound = 0.5463 (must be <= 1)
    par: Lemma PAR (R361)
         m = 2: brute-force rank counts {0: 1, 2: 1}; formula agrees: True
         m = 3: brute-force rank counts {0: 1, 2: 7}; formula agrees: True
         m = 4: brute-force rank counts {0: 1, 2: 35, 4: 28}; formula agrees: True
         m = 5: brute-force rank counts {0: 1, 2: 155, 4: 868}; formula agrees: True
         m = 6: brute-force rank counts {0: 1, 2: 651, 4: 18228, 6: 13888}; formula agrees: True
         C(m) = 2^(m/2) E 2^(-rank/2), exact from the formula: m=1: 1.4142, m=2: 1.5000, m=3: 1.5910, m=4: 1.5938, m=5: 1.6324, m=9: 1.6452, m=10: 1.6230, m=19: 1.6460, m=20: 1.6234, m=79: 1.6460, m=80: 1.6234, m=299: 1.6460, m=300: 1.6234
         sup over m <= 300: 1.6460 at m = 53
         n = 3: E(-1)^T = 0.7500000 (direct, all 2^3 graphs); E 2^(-rank/2) for m = 2: 0.7500000; 2^(-(n-1)/2) = 0.5000
         n = 4: E(-1)^T = 0.5000000 (direct, all 2^6 graphs); E 2^(-rank/2) for m = 3: 0.5625000; 2^(-(n-1)/2) = 0.3536
         n = 5: E(-1)^T = 0.2187500 (direct, all 2^10 graphs); E 2^(-rank/2) for m = 4: 0.3984375; 2^(-(n-1)/2) = 0.2500
         n = 6: E(-1)^T = 0.0898438 (direct, all 2^15 graphs); E 2^(-rank/2) for m = 5: 0.2885742; 2^(-(n-1)/2) = 0.1768
         n = 7: E(-1)^T = 0.0247803 (direct, all 2^21 graphs); E 2^(-rank/2) for m = 6: 0.2020111; 2^(-(n-1)/2) = 0.1250
Limits of the tests: the Monte Carlo rows of mode rate (2000 samples) underestimate D' when it is dominated by rare events
(y_1 close to y_1'), like the author's script; the proof of DEC1'' does not depend on them, and the exact check covers n <= 6 only.
DEC1'' was derived and checked by the auditor alone (same model family as the author): it should be reread by a later pass.

Verdict: R358, R361: second AI audit: no gap found. R359: second AI audit: gap repaired (Fourier form of the window error; the
lemma proper has no gap). R360: second AI audit: gap repaired (ERROR in the stated bound, corrected by DEC1'; rate proved by DEC1'').
A later pass should look at: DEC1' / DEC1'' by an independent route (a different pass, without reading the auditor proof);
whether rounds after 1311 use the factor 2 theta or the 'window near pi'; Sections 170, 171 (C1298, C1299) if they become lemmas;
C1296 (i) and C1297 (a) are open conjectures, not audited as statements.

## Pass of run 89 (2026-12-07): Sections 172 to 178 (rounds 1312 to 1318; R362 to R367)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 172 to 178 as of commit f748fb0 (read completely, line by line).
Not audited: Section 179 (round 1319, F192), pushed during the run. Not rerun: experiments/s41/r1312_g4.py (Monte Carlo, G4);
the table of Section 172 is taken as reported. Rerun: experiments/s41/r1315_mdiff.py ('MDIFF identity on 12 random instances:
True ; low-order tails nonzero: 0', 0.2 s). No paper was opened (citations checked against memory only).

Findings by item.
- Section 172 (computation G4, C1299 refined): heuristic and conjecture; nothing to check beyond consistency with BAL. OK as a
  record; not a statement.
- Section 173, Lemma BAL (R362): OK. Moebius transform of [|V| >= r] on an m-set is (-1)^(m - r) C(m - 1, r - 1) (r >= 1); product
  over disjoint coordinates; per-set DIFF. MINOR: needs r_i >= 1 (else terms with V_i empty, weight Pr[r_i <= 0]; bound unchanged);
  leading order sigma^(-max(k, v_0 - 1)); 'polylog' = (C log n)^(C v_0) through BIN-DIFF on its window.
- Section 174, Lemma CUM (R363): unperturbed case OK (N = C(m, 3), D = 3 (m - 3), sigma^2 >= c m^4, r^(r-2) / r! <= e^r / r^2,
  absolute convergence gives the identity for log phi on the disc). Perturbed case: GAP, repaired: the factor A^2 = (log n)^2 is
  dropped, so the written argument gives only |theta| <= c / (m (log n)^3). Repair by redistribution (auditor Lemma CUM'): valid
  for |theta| <= c / m, which is stronger than the statement; variance lower bound by the first-order projection. Consequence: the
  open window (C1300) shrinks to c / n <= |theta| <= C sqrt(log n) / n.
- Section 175, Lemma TAU (R364): OK for the slice count; 'nothing else' not rechecked inside CT68 (scope). Lemma MDIFF (R365): OK
  (Newton in each coordinate, hockey stick, degree count). Theorem CTC (R366): sketch; OK as a reduction; MINOR on hypotheses:
  (J) conditional on the pattern; 4^|S| in (A); constants of (J) not uniform in j.
- Section 176 (classification, C1302): discussion. MINOR: Hamiltonicity is NP-complete.
- Section 177 (C1303): discussion. MINOR: logarithm of the encoding count is k^2 log q, not k log q.
- Section 178, Lemma QENC (R367): OK given auditor Corollary ENC' (explicit in k, so growing j_0 is allowed). MINOR: (**) is
  n^(-3 + o(1)) at v_0 = 3; the statement is vacuous numerically for n <= 10^1000 in the cases computed.

Tests: python3 audits/scripts/audit_r1312_r1318_bal_cum_mdiff_qenc.py all   (about 1.5 s; output, the qenc rows for n = 1e12,
1e30, 1e100 omitted, long lines cut):
    bal: Lemma BAL (R362), exact identity
       classes (3, 3): identity for all v0, 3 random integer weight families: True
       classes (2, 4): identity for all v0, 3 random integer weight families: True
       classes (2, 2, 2): identity for all v0, 3 random integer weight families: True
       classes (1, 2, 3): identity for all v0, 3 random integer weight families: True
       with mass W0_i on r_i <= 0: stated formula (V_i nonempty only) holds: False; with the terms V_i = empty, weight W0_i: True
    mdiff: Lemma MDIFF (R365), exact identity, independent implementation
       k = 2, monomials of size <= 3 with coefficients 1 or 2, |K| = 6, 6 instances: identity True; low-order tails tested 0, nonzero 0
       k = 3, monomials of size <= 2 with coefficients 1 or 2, |K| = 6, 4 instances: identity True; low-order tails tested 0, nonzero 0
       k = 2, monomials of size <= 2 with coefficients 1 or 2, |K| = 7, 6 instances: identity True; low-order tails tested 6, nonzero 0
    cum: Lemma CUM (R363)
       m = 4, a_max = 0: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 1: 2: 0.625 / 32; 3: 0.938 / 768; 4: 1.7 / 3.28e+04; 5: 3.05 / 2.05e+06; 6: 1.39 / 1.7e+08; 7: 32.2 / 1.76e+10; 8: 241 / 2.2e+12; all hold: True
          Var = 0.6250 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 0.3750: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
       m = 4, a_max = 3: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 11/2: 2: 10.1 / 968; 3: 10.7 / 1.28e+05; 4: 28.9 / 3e+07; 5: 237 / 1.03e+10; 6: 614 / 4.7e+12; 7: 5.51e+03 / 2.68e+15; 8: 1.01e+05 / 1.84e+18; all hold: True
          Var = 10.1250 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 9.8750: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
       m = 5, a_max = 0: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 1: 2: 2.03 / 140; 3: 4.57 / 5.88e+03; 4: 13.7 / 4.39e+05; 5: 46.5 / 4.8e+07; 6: 142 / 6.97e+09; 7: 66.1 / 1.27e+12; 8: 5.52e+03 / 2.76e+14; all hold: True
          Var = 2.0312 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 1.4062: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
       m = 5, a_max = 3: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 4: 2: 13.5 / 2.24e+03; 3: 23.9 / 3.76e+05; 4: 20.4 / 1.12e+08; 5: 178 / 4.92e+10; 6: 2.24e+03 / 2.85e+13; 7: 1.94e+04 / 2.07e+16; 8: 7.09e+04 / 1.81e+19; all hold: True
          Var = 13.5312 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 12.9062: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
       m = 6, a_max = 0: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 1: 2: 5 / 400; 3: 15 / 2.4e+04; 4: 62 / 2.56e+06; 5: 306 / 4e+08; 6: 1.56e+03 / 8.29e+10; 7: 6.11e+03 / 2.15e+13; 8: 2.06e+04 / 6.71e+15; all hold: True
          Var = 5.0000 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 3.7500: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
       m = 6, a_max = 3: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = 13/4: 2: 31 / 4.22e+03; 3: 77.6 / 8.24e+05; 4: 190 / 2.86e+08; 5: 416 / 1.45e+11; 6: 1.83e+04 / 9.77e+13; 7: 2.46e+05 / 8.24e+16; 8: 1.7e+06 / 8.35e+19; all hold: True
          Var = 31.0000 >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = 29.7500: True
          displayed inequality holds for m * theta up to 3.000 (whole grid, m theta <= 3)
    qenc: Lemma QENC (R367), arithmetic of the two terms of ENC' (natural logarithms / log n = exponents of n)
       n = 1e6, s = (log n)^2, L = n^(log log n), v0 = 3: delta = 0.719, j0 = 14, first term n^(-1.30), encoding count n^(4.16e+04), second term n^(4.16e+04)
       n = 1e6, s = (log n)^2, L = n^(log log n), v0 = 5: delta = 0.719, j0 = 14, first term n^(-1.30), encoding count n^(1.16e+05), second term n^(1.16e+05)
       n = 1e6, s = 8, L = n^5, v0 = 3: delta = 0.490, j0 = 14, first term n^(-2.14), encoding count n^(1.61e+04), second term n^(1.61e+04)
       n = 1e6, s = 8, L = n^5, v0 = 5: delta = 0.490, j0 = 14, first term n^(-2.14), encoding count n^(4.47e+04), second term n^(4.47e+04)
       n = 1e1000, s = (log n)^2, L = n^(log log n), v0 = 3: delta = 0.011, j0 = 12, first term n^(-4.13), encoding count n^(366), second term n^(363)
       n = 1e1000, s = (log n)^2, L = n^(log log n), v0 = 5: delta = 0.011, j0 = 12, first term n^(-4.13), encoding count n^(1.02e+03), second term n^(1.01e+03)
       n = 1e1000, s = 8, L = n^5, v0 = 3: delta = 0.005, j0 = 10, first term n^(-4.95), encoding count n^(20.6), second term n^(17.6)
       n = 1e1000, s = 8, L = n^5, v0 = 5: delta = 0.005, j0 = 10, first term n^(-4.95), encoding count n^(57.2), second term n^(52.2)
       n = 1e100000, s = (log n)^2, L = n^(log log n), v0 = 3: delta = 0.000, j0 = 17, first term n^(-4.65), encoding count n^(27.8), second term n^(24.8)
       n = 1e100000, s = (log n)^2, L = n^(log log n), v0 = 5: delta = 0.000, j0 = 17, first term n^(-4.65), encoding count n^(77.2), second term n^(72.2)
       n = 1e100000, s = 8, L = n^5, v0 = 3: delta = 0.000, j0 = 10, first term n^(-5.00), encoding count n^(0.206), second term n^(-2.79)
       n = 1e100000, s = 8, L = n^5, v0 = 5: delta = 0.000, j0 = 10, first term n^(-5.00), encoding count n^(0.572), second term n^(-4.43)
       the factor exp(O(v0^2 j0^4 log s)) is n^(o(1)) only asymptotically; (log log n)^5 / log n at n = 1e6, 1e30, 1e1000: 9.04, 19.7, 12.1
Limits of the tests: the cumulant checks cover m <= 6 at p' = 1/2 only and say nothing about the constant c(p'); the QENC rows
only evaluate the formula of ENC', they do not test ENC' itself. Lemma CUM' was derived by the auditor alone.

Verdict: R362, R364 (slice count), R365, R367 (conditional on ENC'): second AI audit: no gap found. R363: second AI audit: gap
repaired (perturbed case; auditor Lemma CUM'). R366: second AI audit: no gap found in the reduction (sketch; hypotheses to be read
as in item 3 of the run 89 revision).
A later pass should look at: Section 179 (F192) and later rounds; Lemma CUM' and the cited cumulant bound against the source
(Feray, Meliot, Nikeghbali, Theorem 9.8: exact constant and the D + 1); auditor Corollary ENC' itself (run 83), on which R367 and
C1303 now rest, by an independent route (small exhaustive check of Pr[B'] against the bound is impossible at the vacuous range:
check the proof instead); whether later rounds use CTC with the unconditional (J).

## Pass of run 89, second part (2026-12-07): Section 179 (round 1319) and a second pass on auditor Lemma ENC / ENC' (run 83)

Audited text: Section 179 as of commit 838e05d; the run 83 revision, Section 135, item 1 (Definitions, Fact 1, Lemma ENC, Theorem ENC,
Corollary ENC' (c)), reread line by line. Angle: different from run 83 (which derived the lemma): here the proof's decoder is executed.
Findings.
- Section 179 (F192): a comparison of two asymptotic conditions; the vertex-based count is declared a sketch by the author and is
  not audited. MINOR: 'it needs j_0 s = o(log n), i.e. L = n^(o(1))' is not right: with j_0 >= 5 the condition fails for every L when
  s = Theta(log n). The conclusion (no gain at that support) is unaffected.
- Lemma ENC: OK. Checked: F_t(W) = t cap G for t inside W' and not inside G otherwise; (1) G meets every term of E; (2) G is a union
  of traces minimal among traces; invariant G_0 = G cap X; Phase A guess nonempty and disjoint from X; Phase B: B = t* cap G_0 is
  nonempty, the family {t in E : t cap G_0 inside B} is determined by (E, G_0, B), contains t*, and each member meets G - G_0 by
  minimality of F; at most k steps with at most 2^k min(2^q, (q + 1)^k) + 1 choices; Pr[W] = rho^|G| Pr[W'].
- Theorem ENC: OK (Fact 1; at most v_0 minimal repairs with union >= v_0 vertices; Pr[V(G) inside K] <= a^(v_0) by independence
  of K and W, which is the definition of K used throughout: independent vertex marks of probability a).
- Corollary ENC': OK. Off the event that some term has >= j_0 support vertices in K (probability <= L C(s, j_0) a^(j_0) <=
  L (e s a)^(j_0)), a minimal repair inside K is V(F_t) inside V(t) cap K, so it has < j_0 vertices and F_t has <= C(j_0 - 1, 2)
  pairs; G has <= k = v_0 b pairs and Lemma ENC applies with this k (the bound is explicit in k and q, no constant depends on j_0).
Tests: python3 audits/scripts/audit_enc_decoder.py   (0.2 s)
    enc: decoder of auditor Lemma ENC run with the true G as oracle, 5 vertices (10 pairs), all W with D(W) = 0
       random DNF 0: 4 terms, q = 2, k = 4: pairs (W, G) = 1600, assertion violations = 0, transcript collisions = 0, max steps = 4 (<= k), max preimages of one W' = 3, N(k, q) = 2.68e+08, E[|Val_k| ; D = 0] = 1.5625
       random DNF 1: 5 terms, q = 3, k = 2: pairs (W, G) = 1424, assertion violations = 0, transcript collisions = 0, max steps = 2 (<= k), max preimages of one W' = 6, N(k, q) = 4.1e+03, E[|Val_k| ; D = 0] = 1.3906
       random DNF 2: 2 terms, q = 1, k = 3: pairs (W, G) = 768, assertion violations = 0, transcript collisions = 0, max steps = 2 (<= k), max preimages of one W' = 1, N(k, q) = 3.28e+04, E[|Val_k| ; D = 0] = 0.7500
       random DNF 3: 12 terms, q = 4, k = 3: pairs (W, G) = 1888, assertion violations = 0, transcript collisions = 0, max steps = 3 (<= k), max preimages of one W' = 8, N(k, q) = 1.68e+07, E[|Val_k| ; D = 0] = 1.8438
       random DNF 4: 3 terms, q = 4, k = 2: pairs (W, G) = 1584, assertion violations = 0, transcript collisions = 0, max steps = 2 (<= k), max preimages of one W' = 10, N(k, q) = 1.64e+04, E[|Val_k| ; D = 0] = 1.5469
       random DNF 5: 4 terms, q = 2, k = 3: pairs (W, G) = 1280, assertion violations = 0, transcript collisions = 0, max steps = 3 (<= k), max preimages of one W' = 3, N(k, q) = 2.62e+05, E[|Val_k| ; D = 0] = 1.2500
       random DNF 6: 3 terms, q = 2, k = 4: pairs (W, G) = 1152, assertion violations = 0, transcript collisions = 0, max steps = 2 (<= k), max preimages of one W' = 3, N(k, q) = 2.68e+08, E[|Val_k| ; D = 0] = 1.1250
       random DNF 7: 9 terms, q = 2, k = 4: pairs (W, G) = 1968, assertion violations = 0, transcript collisions = 0, max steps = 4 (<= k), max preimages of one W' = 9, N(k, q) = 2.68e+08, E[|Val_k| ; D = 0] = 1.9219
       random DNF 8: 4 terms, q = 3, k = 3: pairs (W, G) = 2144, assertion violations = 0, transcript collisions = 0, max steps = 3 (<= k), max preimages of one W' = 11, N(k, q) = 2.1e+06, E[|Val_k| ; D = 0] = 2.0938
       random DNF 9: 9 terms, q = 4, k = 5: pairs (W, G) = 2120, assertion violations = 0, transcript collisions = 0, max steps = 4 (<= k), max preimages of one W' = 15, N(k, q) = 1.13e+15, E[|Val_k| ; D = 0] = 2.0703
       all triangles: 10 terms, q = 3, k = 4: pairs (W, G) = 10180, assertion violations = 0, transcript collisions = 0, max steps = 4 (<= k), max preimages of one W' = 42, N(k, q) = 4.29e+09, E[|Val_k| ; D = 0] = 9.9414
       all 4-cliques: 5 terms, q = 6, k = 5: pairs (W, G) = 6572, assertion violations = 0, transcript collisions = 0, max steps = 3 (<= k), max preimages of one W' = 452, N(k, q) = 1.15e+18, E[|Val_k| ; D = 0] = 6.4180
       all checks passed: True
Limits: 5 vertices only; the test confirms the logic of the decoder (completeness and injectivity), not the size of the bound,
which is far from attained. ENC and ENC' remain AI arguments audited twice by the same model family.
Verdict: Section 179: nothing to verify beyond arithmetic (one MINOR). Lemma ENC, Theorem ENC, Corollary ENC': second AI audit
(second pass): no gap found.
A later pass should look at: nothing specific for ENC; a human reader should check Phase B of the decoder.

## Pass of run 90 (2026-12-07): Sections 180 to 184 (rounds 1320 to 1324; F193, F194, C1305, C1306; item 74 closed)

Audited text: Sections 180 to 184 as of commit 5774803 (last author commit touching them). No new R-numbered result: two
heuristic negative findings (F193, F194), two conjectures (C1305, C1306), three computations, one synthesis. Read line by line; the
three scripts read and rerun; two auditor scripts written. Sections 185, 186 (rounds 1325, 1326) arrived during the run: see the
second part if present, otherwise not audited.

Findings.
- Section 180 (F193, C1305): MINOR. (i) The argument shows that the classical error analysis gives no bound below a constant at
  density 1/2 (the discarded term is true with probability between 2^(-C(2l, 2)) and 2^(-C(l+1, 2))); this bounds the change from
  above, it is not a lower bound on the error of every clique-indicator approximator. F193 is correct as 'the classical analysis
  fails'. (ii) p' is used for the sunflower size and for the density. Parameter count checked: (k / n)^(l+1) <= N^(-c-1) needs
  l + 1 >= 2c + 2 up to polylog; m <= l! (p')^l = (log n)^(O(c)). The quoted robust-sunflower bound was NOT checked against the
  source (no literature access used in this run).
- Section 181 (F194, C1306): OK, reproduced independently (own implementation with explicit pair lists): mean active 1.990 at
  n = m = 60 (author 2.017), 2.990 at n = m = 120 (author 3.293). Sanity estimate: Pr[gate active] is about E[reach] / (sigma sqrt(2 pi))
  with E[reach] about (kappa / 2)^2 / 4 and sigma about n / (4 sqrt 2), which gives 2.4 at n = 60. Remark: (A) (E C^|S| = O(1))
  fails already at m = n: E 2^|S| = 71.5, E 4^|S| = 1.9e5 (n = 60); 595, 2.4e7 (n = 120). The identity 'gate i satisfied iff
  Phi_{P_i}(U) >= r_i' and the count 2^|K| of patterns are correct. C1306 is a conjecture; not audited as a statement.
- Section 182: ERROR in the reading of the computation (data reproduced exactly: the m = 40 line is seed 1, the m = 400 line is
  seed 2, the v_0 = 7 line of Section 183 is seed 3; the seed fixes the random circuit and the samples together).
  (a) Ten seeds (1 to 8, 1322, 1323), 12000 samples each:
        m = 40,  v_0 = 5: pooled N E[tail] = -12.2 (se 13.8), mean N E|tail| = 683,  pooled ratio 0.018 (noise 0.020), chi^2 of z = 15.9 / 10, max |z| = 3.0
        m = 400, v_0 = 5: pooled -25.0 (se 29.4), 1347, ratio 0.019 (noise 0.022), chi^2 = 8.6 / 10, max |z| = 1.6
        m = 40,  v_0 = 7: pooled 79.6 (se 64.9), 1713, ratio 0.046 (noise 0.038), chi^2 = 7.7 / 10, max |z| = 1.8
      mean of the per-seed ratios |E| / E|.|: 0.052, 0.052, 0.079 (this statistic is biased upward by noise, of the order of the noise level).
  (b) The two original circuits with fresh samples (circuit, thresholds and T as in the author's run; sample generator reseeded):
        seed-1 circuit, m = 40:  14 runs of 12000: N E[tail] = -28.7 (se 11.4, 2.5 se), ratio 0.041 (noise 0.016), 13 of 14 negative
        seed-2 circuit, m = 400: 32 runs of 12000: N E[tail] = -31.2 (se 16.4, 1.9 se), ratio 0.023 (noise 0.012), 21 of 32 negative
  So the signed tails of the two circuits agree within errors; the difference of the ratios is 0.018 (se 0.020). The quoted contrast
  (0.163 against 0.029) is a fluctuation: the first value is 3 times the fresh-sample estimate for the same circuit. Moreover with
  |K| >= 5 there are >= 32 patterns, so m = 400 has at most 12.5 gates per pattern: the test is not in the mean-field regime.
  What survives: a signed tail of about -30 / N for both circuits, 2 to 4 percent of the absolute tail, of borderline significance
  (2.5 se and 1.9 se). Whether this is polylog / N cannot be read at one value of n ((ln 40)^3 = 50).
  The identity used for the tail in the script was rederived: sum_{i=j}^{v_0-1} (-1)^(i-j) C(k-j, i-j) = (-1)^(v_0-1-j) C(k-j-1, v_0-1-j). OK.
- Section 183: the chain is stated conditionally (CTC under (J), (A); QENC; C1306) and is consistent with the audited statements of
  R364 to R367 and with the run 89 window for C1300. The sentences on the intermediate regime inherit the error above (annotated).
  CTC is not used with the unconditional (J) anywhere in Sections 180 to 184.
- Section 184: r1324 reproduced exactly (1570, 1396, 1088). MINOR: 'of order C(k, 2) / Delta' is an upper bound with decreasing
  ratio (0.75, 0.47, 0.27); independent-degree approximation not justified; threshold grid step 5 at n = 16000. (ii) checked by hand:
  3 p^2 delta C(n, 3) = p^2 (1 - p) C(k, 2)(n - 2) for delta = C(k, 2)(1 - p) / C(n, 2); residual C(k, 3)(1 - p^3); spread of the triangle
  count of order n^2. (i), (iv) are quoted or heuristic; not verified.

Tests (commands and outputs).
    cd experiments/s41; python3 r1324_maxdeg_test.py      (29 s; identical to the text)
    for s in 1 2 3 4 5 6 7 8 1322 1323: python3 r1322_majmaj_tail.py 40 40 12000 s 5 > DIR/a_s.txt; ... 40 400 12000 s 5 > DIR/b_s.txt; ... 40 40 12000 s 7 > DIR/c_s.txt
    python3 audits/scripts/audit_r1320_r1324_pool_active.py pool DIR      (the three pooled lines of (a))
    python3 audits/scripts/audit_r1322_same_circuit_fresh_samples.py 40 40 12000 1 5 q   (q = 101..106, 201..208)   -> (b), first line
    python3 audits/scripts/audit_r1322_same_circuit_fresh_samples.py 40 400 12000 2 5 q  (q = 201..208, 301..306, 311..316, 321..326, 331..336)   -> (b), second line
    python3 audits/scripts/audit_r1320_r1324_pool_active.py active   (1.4 s)
        n=60 m=60: mean active=1.990, mean/(ln n)^2=0.119, Pr[>=1]=0.637, max=12, E 2^|S|=71.5, E 4^|S|=1.92e+05
        n=120 m=120: mean active=2.990, mean/(ln n)^2=0.130, Pr[>=1]=0.725, max=16, E 2^|S|=595, E 4^|S|=2.43e+07
Limits: the standard errors are those printed by the author's script (the tail is heavy-tailed: binomial weights up to C(k-1, v_0-1));
pooled errors assume independent runs. r1321 itself was not rerun (independent implementation instead).
Verdict: Sections 180, 181, 184: second AI audit: no gap found (heuristics and computations; MINOR wording). Section 182 and its use
in Section 183: second AI audit: ERROR in the interpretation of the data (annotated in the proof file; no theorem affected).
A later pass should look at: whether the author withdraws the 'two regimes' reading in OPEN_PROBLEMS.md; a test of C1306 that
actually reaches the mean-field regime (m >> 2^|K|) and several n; the robust-sunflower bound against the source.

## Pass of run 90, second part (2026-12-07): Sections 185, 186 (rounds 1325, 1326; R368, R369)

Audited text: Sections 185 and 186 as of commit 6f2b144. Read line by line; both author scripts read and rerun (r1325: identical
table; r1326 with v_0 = 5 and 7: identical to the table where the script prints the case; the row NA = NB = 16 is not printed by
the script and was reproduced by the auditor implementation).

Findings.
- R368, Observation 185.1: ERROR (scaling). Claim: residual dominated by walks with all L vertices in K (order k^L), spread of order
  Delta L n^(L-1) p^(L-1), hence N adv = O(k^L n^(3-L) / Delta), geometric decrease in L, n^(-Omega(log n)) at L = log n.
  Refutation: density matching cancels the walks with one planted pair only; L-cycles with three consecutive vertices in K and
  L - 3 outside number about k^3 n^(L-3) / 2 and gain a factor (1 - p^2) / p^2; they dominate k^L when k << n. The spread is
  Delta dE/dp = Delta n^L p^(L-1) / 2 for the cycle count. So the proxy is Theta(k^3 / (Delta n)) for each fixed L. Exact computation
  (cycle part of tr(A^L); enumeration of the (L-1)!/2 cycles by the number of vertices in K):
        L = 3: proxy = 69.35, 26.67, 10.4, 4.06 at n = 200, 1000, 5000, 20000 (author: 69.3, 26.7, 10.4, 4.06); / (k^3/(Delta n)) = 0.28 to 0.30
        L = 4: 55.64, 20.4, 7.845, 3.05 (author, all closed walks: 55.1, 20.4, 7.84, 3.05); 0.22 to 0.23
        L = 5: 54.38, 20.28, 7.833, 3.049; 0.22 to 0.23       claimed order k^5 n^(-2) / Delta = 355, 40.8, 4.75, 0.607
        L = 6: 53.75, 20.23, 7.83, 3.048; 0.22 to 0.23        claimed order k^6 n^(-3) / Delta = 30.2, 0.858, 0.0247, 0.000911
  The ratio proxy / claimed order grows like n / k^2 (L = 5) and (n / k)^2 / k (L = 6): the O-bound is false for L >= 5. Conclusion for
  fixed L unaffected (proxy -> 0, below the edge-count scale). Not covered by the auditor either: the non-cycle closed walks for
  L >= 5, L growing with n, the passage from the mean-shift proxy to an actual threshold advantage.
- R369, Lemma AND2:
  * Statement and proof: OK. w(x, y) = sum_c b_C(c) b_A(theta_1 - x - c) b_B(theta_2 - y - c); the differences act on b_A, b_B;
    first bound by sup norms; second by sup b_C and Cauchy-Schwarz; s_A^(-(j_1+1)) s_B^(-(j_2+1)) <= s^(-J) and
    s_A^(-(j_1+1/2)) s_B^(-(j_2+1/2)) <= s^(-(J-1)); MDIFF with t = 2 kills 2J < v_0. The norm bounds follow from BIN-DIFF on
    |z| <= sigma / 4 and from the trivial bound 2^j max b outside, for j <= c sigma^2 / log sigma: this range and sigma >= 1 are
    hypotheses that the statement does not list (MINOR).
  * Reading, near-locked regime: GAP, repaired. For s = O(1) BIN-DIFF does not apply beyond j <= s^2 / 4 and the J-sum does not
    decay; with |K| <= L = O(log n) the constant is not polylogarithmic (terms up to C(Phi, j + 1) with Phi of order L^2).
    Repair: |sum_r w Tail| <= 2^(v_0) C(|K|, v_0) Pr[1 <= r_1 <= R_1] <= 2^(v_0) C(|K|, v_0) C(|K|, 2) sup b_(A+C)
    <= polylog / max(s_A, s_C) (sup of a convolution <= min of the sups; sup of a binomial pmf <= C / sigma). The MDIFF route keeps
    polylog constants when s >= C L^2: term ratio C Phi_max / s per unit of J.
  * Missing case s_A = 0 < s_B: MINOR, supplied (Leibniz rule; computation NA = 0, NB = NC: signed x s^2 = -10.6, -16.2, -7.83,
    -2.38 at NC = 64 to 4096 for v_0 = 5, decaying like the generic case).
  * Table, 'locked: decays': ERROR of generality. Moebius degree of min(Phi_1, Phi_2 - c) for P_1 = {0..6}, P_2 = {1..7}: 3 at
    c = 0 (identity min = C(m, 2) + m x_0 x_7), 8 at c = 1, 2; Tail_5 = 0, 35, 4; Tail_7 = 0, 0, 9. Locked with offset 1, v_0 = 5:
    signed x s_C -> 13.9 = 35 / sqrt(2 pi); offset 3: -34.7 (v_0 = 5), -16.7 (v_0 = 7); offset 1, v_0 = 7 decays (Tail_7 = 0).
  * Near-locked saturation confirmed up to NC = 262144: 4.12 (NA = NB = 4, v_0 = 5), -0.256 (v_0 = 7), -0.913 (NA = NB = 16, v_0 = 7),
    -3.98 (NA = NB = 16, v_0 = 5).
  * The terms with one gate already satisfied (r_1 <= 0 < r_2) and the allowance of the AND gate are not treated in the lemma;
    'C1282 holds for AND/OR of two edge-count thresholds in all overlap regimes' therefore also uses R357 for those terms and an
    allowance of order tau Delta / s_C that the text does not derive (not verified by the auditor).

Tests.
    cd experiments/s41; python3 r1325_closed_walks.py; python3 r1326_and2.py 5; python3 r1326_and2.py 7     (3 s each; as in the text)
    python3 audits/scripts/audit_r1325_r1326_walks_and2.py cycles      (output: the 16 lines summarized above)
    python3 audits/scripts/audit_r1325_r1326_walks_and2.py and2        (0.3 s)
        v_0 = 5: generic x s^2: -6.62, -5.85, -2.08, -0.571; locked c0=0 x s_C: -2.27, -0.766, -0.207, -0.0527, -0.0132, -0.00332;
                 locked c0=1: 4.61, 10.9, 13.1, 13.8, 13.9, 13.9; locked c0=3: -19.5, -30.1, -33.5, -34.4, -34.6, -34.7;
                 near-locked 4: -0.51, 2.58, 3.71, 4.02, 4.1, 4.12; near-locked 16: -4.83, -4.37, -4.09, -4.01, -3.98, -3.98
        v_0 = 7: generic: -4.14, -1.69, -0.604, -0.168; locked c0=0: -0.722, -0.149, -0.0356, ...; locked c0=1: -0.864, -0.162, ... (decays);
                 locked c0=3: -10.6, -14.8, -16.2, -16.6, -16.7, -16.7; near-locked 4: -0.996, -0.426, -0.297, -0.266, -0.258, -0.256;
                 near-locked 16: -1.06, -0.922, -0.913, -0.913, -0.913, -0.913; semi-locked: -6.61, -1.52, -1.18, -0.439
      (float binomial weights; NC = 256 to 262144 for the locked rows, 64 to 4096 for generic and semi-locked.)
Verdict: R368: second AI audit: ERROR in the stated scaling (corrected statement in the annotation; conclusion for fixed L stands).
R369: lemma: second AI audit: no gap found; Reading (near-locked regime, polylog constants): second AI audit: gap repaired.
A later pass should look at: the truncated Moebius bound of Section 164 as used in the repair (reread its proof); the allowance of
an AND gate; closed walks at L growing with n; whether the registry rows R368, R369 are corrected by the author.

## Pass of 2026-12-07, run 91: Sections 187 to 189 (rounds 1327 to 1329: R370 TAILF, R371 FLIP, Proposition FLIP vs SPR / F195)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 7330 to 7352 and 7370 to 7432 at commit 404239c (HEAD at audit time).
Scope: read completely, line by line. Context read: definition of L_v (Section 111), (SPR) and the run 77 note (Section 94),
Lemma RCH (Section 100), CT68 / CT68' (v_0 constant), C1282, Lemma TAU, Section 186 with the run 90 revision. Not reread: R357
(large-|K| bound; the remainder was recomputed directly instead), BIN-DIFF (R356), Rossman 2014 (citation unchecked).

Findings.
- Newton identity (Section 187): OK. sum_r w(r) [psi >= r] = sum_(r = 1..psi) w(r) and w(r) = sum_j (Delta^j w)(1) C(r - 1, j).
  MINOR: needs psi >= 0, so min(Phi_1, Phi_2 - c) must be clipped at 0 for c > 0 (the script clips).
- Lemma TAILF (R370): OK. Rederived: the inner sum is sum_(i >= m) (-1)^i C(a, i) with a = k - |V| >= 1, m = v_0 - |V| >= 1, equal to
  -sum_(i < m) (-1)^i C(a, i) = (-1)^m C(a - 1, m - 1). Valid for k >= v_0 (the lemma says k > v_0). Tested against the direct
  Moebius definition for k = 1..8, all 1 <= v_0 <= k.
- Corollary (two-level gate): OK. sum_(i < v_0) C(k, i) C(k - i - 1, v_0 - i - 1) <= C(k, v_0) (2^(v_0) - 1). MINOR: the O(k^4 / sigma)
  for the j >= 1 terms needs sigma >= C k^2 and the growth of C_j under control (as in run 89 point (iii)).
- Reading 'decays only for c = 0 (where Tail(psi) = 0 in the computed cases)': MINOR, not general. Moebius degree of
  min(Phi_1, Phi_2) is 3 (7-sets), 5 (6-sets), 8 (halves), 2 (K, K); the tail at c = 0 is 0 only when this degree is below v_0. The
  section's table has 8 (6-sets, v_0 = 5), -30 and -66 (halves). Agrees with run 90 (offset 0 artefact).
- Computation of Section 187: all printed tails and the growth sequence 16, 325, 2030, 7938, 23760 reproduced with the author's
  script; MINOR: '15 of 24' is 19 of 24 (independent recount); 'degree about v_0' is pre-asymptotic, the true order is k^(v_0 - 1).
- Lemma FLIP (R371): OK for constant v_0. Interface checked: L_v = a^v sum_(|U| = v) Dpsi(U), psi(U) = Pr_W[g(W + E(U))], so
  sum_(v >= v_0) L_v = E_K E_W Tail_(v_0)(f_W on subsets of K). MINOR: (i) '|K| <= v_0: empty' should be '<'; (ii) the remainder
  is E[B(|K|, v_0) 1{|K| >= T}] (computed: at most 2.8e-4 n^(-5) for n = 10^3 to 10^6, kappa = ln n or 3 ln n, v_0 = 5, 7); (iii) v_0
  must be constant (it is in CT68'; in C1252 it is c log n / log log n, where the bound would be a power of n).
- Corollary (C1282 from FLIP at tau polylog): OK.
- B values and 'order (2k)^(v_0 - 1) / (v_0 - 1)!': values reproduced; the order is asymptotic only (ratio 0.003 to 0.07 for
  v_0 = 7, k <= 64; 0.998 at k = 10^4).
- Proposition (FLIP vs SPR): sketch, OK given regularity of I_q (unproved hypothesis, stated). The algebra
  Pr[flip] = [E_planted(p') m - E_p m] + [E_p m - E_(p') m] is exact; p - p' = (1 - p') E C(|K|, 2) / N; Delta is the constant
  window width, so C(kappa, 2) I / N is within polylog (1 + Delta I) / N. Typo: (1 - p) for (1 - p'). Additions (auditor):
  (a) Pr[m(W + E(K)) = 1, m(W + Z) = 0] <= Pr[flip] for every Z >= 0 by monotonicity, so FLIP implies the joint form with the
  influence allowance, no regularity; (b) Pr[flip] >= 0 gives the lower side of the marginal (SPR) at polylog allowance.
- Section 189 computation: reproduced on other seeds (below). 'Russo: F_rand ~ M I / N' checked: one uniformly random absent pair
  flips with probability sum_e Pr[e absent, pivotal] / ((1 - p) N) = I / N up to the fluctuation of the number of absent pairs.
- No GAP, no ERROR.

Tests.
    python3 audits/scripts/audit_r1327_r1329_tailf_flip.py        (0.5 s)
        (1) TAILF, k = 1..8, 1 <= v0 < k, 5 random f each: True | boundary case k = v0: True
        (2) B values as printed in Section 188; B <= C(k,v0) 2^v0 for 1 <= v0 <= k <= 80: True; ratio to (2k)^(v0-1)/(v0-1)! at k = 10^4: 0.9998, 0.9992, 0.9982
        (3) 7581 monotone functions on 5 points: no constant f with nonzero tail; max |Tail| = 1, 4, 9, 11, 6 for v0 = 1..5 (B = 2, 10, 32, 50, 32);
            with f = 0 on |V| <= 1: 1, 1, 9, 11, 6
        (4) FLIP on graph functions (7 vertices, threshold of random monotone terms): 2003 cases, 611 flips; nonzero tail without flip: 0;
            |Tail| > B: 0; max |Tail| / B = 0.500
        (5) j = 0 tail nonzero in 19 of 24 cases; c = 0: v0 = 5: 0, 8, -30, 0; v0 = 7: 0, 0, -66, 0; Moebius degrees 3, 5, 8, 2
        (6) sum_(i<7) C(k,i) C(k-i-1,6-i) / k^6 = 0.0237, 0.0664, 0.0828, 0.0873 at k = 16, 64, 256, 1024 (limit 0.0889)
        (7) E[B 1{|K| >= T}] n^5 <= 2.83e-4 in the 12 cases n = 10^3, 10^4, 10^6, kappa = ln n, 3 ln n, v0 = 5, 7
    python3 experiments/s41/r1327_min_counts.py 1 1               (author's script; all printed values of Section 187 reproduced)
    python3 experiments/s41/r1328_flip_bound.py                   (reproduced: max |Tail| 155, 125 against B = 770)
    python3 experiments/s41/r1329_flip_stress.py 100 4000 {11,12,13}   (7 s each)
        R (a) 1.35, 1.35, 1.23; (b) 1.34, 1.46, 1.62; (c) 1.31, 1.50, 1.51; (d) 1.13, 1.33, 1.30; (e) 1
    python3 experiments/s41/r1329_flip_stress.py 200 3000 {11,12}      (34 s each)
        R (a) 1.40, 1.31; (b) 1.52, 1.35; (c) 1.46, 1.40; (d) 1.39, 1.11; (e) 1
    Not rerun: n = 400, 800.
Verdict: R370, R371: second AI audit: no gap found. Proposition FLIP vs SPR (R372 / F195): sketch, second AI audit: no gap found
given the stated regularity hypothesis. Ten MINOR, annotated.
A later pass should look at: R357 as quoted for the large-|K| event; whether the regularity of I_q can fail for polynomial-size
circuits in a way that separates FLIP from (SPR) (sharp thresholds); an adversarial statistic for C1308 (clique-like counts of
size about log n, quasi-polynomial) at small n; registry rows R370 to R372.



## Pass of run 92 (2026-12-07): Sections 190 to 196 (rounds 1330 to 1336)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 7453 to 7784 as of commit 7e1d637 (last commit touching the file).
Scope: read completely, line by line: Lemma NEWTON (R373) and corollary, C1309; Section 191 (R374); Lemma INC (R375), F196,
C1310; Section 193 (R376) and synthesis; Lemma NEWTON' (R377); Lemma STAR (R378), F197; Lemma VJUNTA (R379), F198,
Observation 196.1. Not audited: the cited literature (quoted from memory of the standard statements only), C1282 / C1306 /
C1307 as quoted, the Monte Carlo of Sections 190 and 193 part B (not rerun: numpy absent).

Findings by item.
- R373 NEWTON: OK for vertex-symmetric m (the author's own correction R377 covers the rest). Moebius coefficient of a symmetric
  function is Delta^u a(0); Newton's formula; the TAILF form agrees (checked exactly in part A).
  Corollary, second bullet: MINOR (constants O_u for u up to log n; Taylor route through the first bullet gives the claim).
- R374 Observation 191.1: argument, no gap found in the count-form analysis (mu_extra formula, sigma_s, order of the terms
  rederived). MINOR: the final exponent is n^(1 - ceil(v_0/2)), not n^(2 - ceil(v_0/2)) (conservative misprint; table slope
  agrees with the corrected exponent). Detection form: no gap found (lower bound exp(-O(n^2)) by (s-1)-partite graphs).
- R375 INC: OK (coefficients rederived; gamma_1 = (-1)^(v_0 - 1) C(k - 1, v_0 - 1); exact on 200 random sequences; all printed
  values reproduced). ERROR in the literature paragraph: threshold width 'at least about 1 / log n' for polynomial-size
  monotone properties is false (edge majority: width Theta(1/n)); Friedgut-Kalai is an upper bound. No downstream use.
  C1310 arithmetic (s_m >= k N^(1/v_0); v_0 >= 4 for scale sqrt(n)): OK.
- R376: Part A reproduced with decimal arithmetic at n = 1e3, 1e4, 1e5 (38 / 1.58 / 0.0461; 27.9 / 0.49 / 8.98e-4;
  19.9 / 0.0952 / 1.01e-4). MINOR: 'v_0 = 3 not decaying' against its own column; 'scale above k N^(1/v_0) at large n' holds
  only beyond about n = 1e30 (ratio 0.062, 0.053, 0.047 at 1e3..1e5).
- R377 NEWTON': OK. Brute force (part A). MINOR on Self-critique 2 (density matching is by rate in Sections 95, 96).
- R378 STAR: OK for fixed p'. MINOR: rho(2) = 1 fails under a mixture with mean normalisation (0.724 in part C); needs I > 0.
  Calibration reproduced (rho(k) = 2.405, 1.583, 1.244; fitted s 13.7, 34.9, 96.3 from rho(k) alone, text: 14, 37, 99).
- R379 VJUNTA: identity OK (brute force, part D). GAP in steps 2, 3 (coefficient bound not justified), repaired by auditor
  Lemma VJUNTA' (complete proof in the proof file): |err| <= sum_{u=v_0}^{min(s,k)} C(k,u) 2^(u-1) C(s,u) / C(n,u), sharp on the
  grid, no factor 2^s. The author's stated bound is true on the grid (ratio <= 3.3e-5).
- F198: MINOR wording. Observation 196.1: GAP in the Friedgut-Kalai inference (valid for I = o(log n) only).
- Section 196 table reproduced at n = 200 and 1000 (0.778, 0.0174, 1.2e-10, 4.37e-50; 1.58, 1.21e-17, 3.25e-62, 1.01e-287).

Tests run.
    python3 audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py        (about 15 s)
    A: NEWTON' exact for a random non-symmetric m, n = 5, p' = 1/2 and 1/3, k = 3..5, all 1 <= v0 < k
    B: gamma (v0 = 5, k = 16) = [1365, -4459, 4901, -1819]; increment form exact on 200 sequences; examples 0, 1, 4901, -0.7147, -0.4698
    C: rho(2) = 1 in G(4, p) for p = 1/2, 1/3, 7/10; mixture {3/10, 7/10}: 0.7241
    D: identity exact; stated bound ratio <= 3.3e-05; VJUNTA' ratio = 1
    E: tables of Sections 193, 195, 196 as above
    F: Section 191, v0 = 5: 0.117, 0.00543, 0.000253 (s = 4); 0.119, 0.00545, 0.000253 (s = 5); 0.112, 0.00543, 0.000253 (s = 6)
Verdict: R373, R375, R377, R378: second AI audit: no gap found. R379: second AI audit: gap repaired (Lemma VJUNTA').
R374, R376: observations, computations reproduced in part, no gap found beyond the MINOR items. One ERROR (literature
sentence, Section 192), one GAP in a heuristic (Observation 196.1), seven MINOR; nine annotations.
A later pass should look at: whether later rounds quote the false width sentence or Observation 196.1 with 'polylog';
whether the author adopts VJUNTA'; rerun r1330 and r1333 B on other seeds when numpy is available; local limit law for
subgraph counts at precision below 1/N (Self-critique 1 of Section 191) is unproved and used by R374.

## Pass of run 93 (2026-12-07): Sections 197 to 204 (rounds 1337 to 1343), Section 205 read

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 18c08b8 (Sections 197 to 204); Section 205 (commit 5776043,
status table, no new mathematics) arrived during the run and was read. Scripts of the author read: r1340_vspec.py,
r1342_layers.py, r1343_dnf_window.py. mpmath is not installed in this run; numpy is.

Scope actually checked.
- Line by line: Lemma PROJ (199), Lemma VSPEC and Corollary CS (200), F199, C1312 (200, 201), Lemma LAYERS and C1313 (202),
  the relations of Section 203, the chain of Section 204.
- Read for consistency only, tables NOT recomputed: Sections 197 (R380), 198 (R381), computation of 199, parts A and B of 201,
  DNF columns of 203. These are model computations (Poisson / Gaussian), stated as observations.
- Not checked: the claim of Section 201 (1) that no weak-detection regime is useful (it rests on T of order N / tau from R295,
  not reopened); items (i), (ii) of Section 202 (transfer of PL1/WR and RV to fixed-size weights), stated as a sketch.

Findings by statement.
- Lemma PROJ (R382): OK. m-hat({e}) = sqrt(p q) d_e mu, so the level-one weight is p q sum (d_e mu)^2; Russo's formula holds
  for every function; Cauchy-Schwarz over N pairs. The consequence divides the STAR formula by sigma: the constant
  sqrt((1 - p)/p) N^(-1/2) is right. No monotonicity is needed for the variance bound.
- Lemma VSPEC (R383): OK. chi_e = r on a planted pair; Pr[V(S) inside V_i] = [i]_v / [n]_v; interpolation of [i]_v.
  Spans v = 1 do not occur. Verified exactly for arbitrary real and arbitrary Boolean functions on 5 vertices.
- Corollary CS: Cauchy-Schwarz step OK (sum over S spanning v vertices of r^(2|S|) <= C(n, v) p^(-C(v,2))).
  MINOR: 'log T_v is convex' is false in the last two or three layers; exact identity T_v = C(k, v) / sqrt(E #K_v), so
  T_k^2 = 1 / E #K_k; interior maximum exceeds the end points by at most e^1.6 on the grid tested. The asymptotics of
  T_(v_0) and T_k and the table are right (k = int(c log_(1/p) n)).
- C1312 (200, 201): GAP in the constant: the lower limit omega - C of the sum must depend on C' (on k / t), because T_v contains
  C(k, v). Repaired by Lemma LAYERS'.
- Section 201 (a): MINOR, 'iff' should be 'if'.
- Lemma LAYERS (R385): ERROR in the statement for fixed epsilon > 0. v_c <= t - 1 for every k >= t (T_t >= sqrt(n)), so the
  window has at least k - t + 1 layers, of order epsilon log n at k = (1 + epsilon) t; the lemma claims O(log log n).
  Counterexample from the author's own table: p = 1/2, n = 1e12, t = 73, k = 81: window 66..81, 16 layers; and at
  n = 1e96, k = 688 = 1.1 t: 71 layers, log log n = 5.4. Step 2 of the sketch: the expansion of log T_v is off by a term of
  order v ln k (MINOR; conclusion for k = t + O(1) right, and even O(1)). Repair: auditor Lemma LAYERS' (complete proof in the
  Auditor revision of run 93 in the proof file): t - C_1(p, epsilon) <= v_c <= t - 1, C_1 = ceil(2 (1 + epsilon) ln 4 / ln(1/p)) + 7.
  Proof ingredients: T_v^2 = C(k, v)^2 / E_v; log-concavity of E_v; b^(t-1) >= n^2 / t^2 from E_t <= 1/n; E_(t-1) > 1/n.
- C1313, Section 203 (C1313 + LAYERS implies C1252 at the B' scale), Section 204 chain, Section 205 summary: valid as written
  only for k <= t + O(log log n); for k up to (1 + epsilon) t the window must be v > t - C_1. Since k = t suffices for the
  route (Section 201 (b)), nothing downstream breaks.
- R386: MINOR, 0.652 / 0.633 are artefacts of the Poisson model at s = k (true value 1).
- R381: MINOR, three notations for the small parameter; (rk/n)^j is the one that follows from Lambda(i).
- R380, R384: no finding in the hand statements.

Tests (python3 audits/scripts/audit_r1337_r1343_proj_vspec_layers.py, about 7 s):

```
vspec: 270 cases (6 functions x 3 values of p x all v0 <= k <= 5), max |direct - formula| = 0 (exact arithmetic)
vspec: Cauchy-Schwarz c_v^2 <= C(n,v) W_v p^(-C(v,2)) for all v: True
proj: Var >= p q sum (d_e mu)^2 >= p q mu'^2 / N holds exactly in 24 cases (n = 5); Russo checked; min Var / last = 1.119
window: n=1e+04 k=23 v_c=18 s=23: Lambda(0)=2.606e-07 Lambda(k)=1.0562; Poisson a(k)=0.6522, window mass (Poisson model)=0.6522; with a(i) = 1 for i >= s: 1.0000
window: n=1e+04 k=23 v_c=18 s=22: Lambda(0)=2.519e-03 Lambda(k)=24.2475; Poisson a(k)=1.0000, window mass (Poisson model)=0.9974; with a(i) = 1 for i >= s: 0.9974
window: n=1e+06 k=35 v_c=30 s=35: Lambda(0)=7.459e-10 Lambda(k)=1.0020; Poisson a(k)=0.6329, window mass (Poisson model)=0.6329; with a(i) = 1 for i >= s: 1.0000
window: n=1e+06 k=35 v_c=30 s=34: Lambda(0)=4.485e-04 Lambda(k)=35.0698; Poisson a(k)=1.0000, window mass (Poisson model)=0.9996; with a(i) = 1 for i >= s: 0.9996
tv: identity T_v = C(k,v) / sqrt(E #K_v): mismatches = 0
tv: second differences of log T_v (negative = not convex), last layers:
   n=1e+06 p=0.5 k=39: second difference negative at v = [36, 37]
   n=1e+06 p=0.5 k=29: second difference negative at v = [26, 27]
   n=1e+09 p=0.6 k=60: second difference negative at v = [56, 57, 58]
tv: max over a grid of log(max_v T_v / max(T_v0, T_k)) = 1.5849 at (p, n, k, v0, argmax) = (0.8, 1000, 39, 4, 36)
```

Part 'layers' reproduces the seven rows of the table of Section 202 exactly (t, 'decreasing up to', v_c) and prints t - v_c
and k - v_c for p = 0.5, 0.6, n = 1e6 .. 1e96, epsilon = 0 .. 0.5: t - v_c is between 5 and 14 in all 50 rows, k - v_c is
k - t plus that (for example p = 0.5, n = 1e96: t = 625; epsilon = 0: v_c = 619; epsilon = 0.1: k = 688, v_c = 617;
epsilon = 0.5: k = 938, v_c = 613). Part 'tv' reproduces the seven rows of the table of Section 200.
Pitfall met: lgamma(n + 1) - lgamma(n - v + 1) loses all precision for n >= 1e12; use sum of log(n - j).

Verdict. R382, R383: second AI audit: no gap found. R385: second AI audit: gap repaired (statement false for fixed
epsilon > 0; Lemma LAYERS'). R380, R381, R384, R386: observations, hand statements no gap found, model tables not recomputed.
One ERROR, one GAP (constant in C1312), five MINOR. A later pass should look at: items (i), (ii) of Section 202 (do PL1/WR and
RV really transfer to fixed-size weights with density matching: this is the unchecked part of R385); the weak-detection claim
of Section 201; the tables of 197, 198, 199, 201 with a decimal reimplementation.

## Pass of run 94 (2026-12-07): Sections 206 to 211 (rounds 1345 to 1350), Section 212 read

Audited text: Sections 206 to 211 as of commit 6655b93; Section 212 as of commit e785353 (arrived during the run, one reading).
Scope: every lemma statement and proof line of R387 to R394 read; WERR, MU, the identities of PROD and steps 1, 3 of CROSS
rederived; CROSS step 2, 4 and the consequences of Sections 209, 210 checked for what they actually bound. Not done: tables
of Sections 207, 210, 212 (mpmath), the literature paragraphs, conjectures C1314 to C1316 themselves.

Findings by lemma.
- WERR (R387): OK. MINOR: constant B(k,5) - 1; eps_0 under the matched null. F200: MINOR, upper bound only.
- CIDW (R388): ERROR (withdrawn by the author in Section 211). The n = 7 table does not violate the displayed inequality
  (B_v >= 1, right side >= L (k - v_c) = 36 > 4.41); an explicit family does at finite parameters: D = OR of all pairs in Y,
  c_v(D) = (1 - p)^C(y,2) (-1)^v (v - 1) C(y, v) exactly; p = 0.02, n = 1e10, k = 13, v_c = 8, y = 30: 1.75e4 against 435
  in units of [k]_9/[n]_9. No violation by this family for fixed p, n to infinity. Substitute on a small vertex set: VJUNTA'.
- PROD (R389): OK. MINOR: factor (1 - p) by conditioning on L; exponent v_0 + 1 rather than v_0 + 2.
- CROSS (R390): GAP, open. G1 max_L (counterexample to usefulness: D = [X], L = E(K) minus a perfect matching of X);
  G2 (SM) is pointwise, tails need the l1 norm; j' ranges over [theta' - r, theta']; G3 constants of (LL); G4 low-order link
  tails at v_0 = 5 for r >= 1 (conclusion polylog/N, not o(polylog/N)); G5 Corollary CS unavailable under conditioning.
  Corrected form of the reduction written in the Auditor revision (use v_0 = v_c + 1; needs (i), (ii), (iii) there).
- SMD (R391): model computation OK. Outside the model: r = 1 proved in the annotation (pivotal pairs, first moment);
  r >= 2 open.
- CIDW' (R392): probability bounds OK; window conclusions fall with CIDW. MINOR: link weights.
- MU (R393): OK (exact tests). ERROR in the reading of the table: |window| <= H1 + U2 is false (three disjoint pairs on
  6 vertices: 0 against 1/8). First display of C1316 is a theorem (= CIDU-P (a)).
- CIDU-P (R394): OK as a model statement; first table row checked by hand.

Tests (python3 audits/scripts/audit_r1345_r1350_werr_cross_mu.py, 32 s):

```
T1  Section 206 table
   n=1e+04 k=23 (file 23) v_c=18 (file 18) B(k,v_c+1)=3.23e+09 N=5.00e+07 B(k,5)=1.28e+05  sum_(5..v_c) T_v * N/(ln n)^8 = 0.355
   n=1e+06 k=35 (file 35) v_c=30 (file 30) B(k,v_c+1)=8.89e+13 N=5.00e+11 B(k,5)=7.88e+05  sum_(5..v_c) T_v * N/(ln n)^8 = 0.618
   n=1e+09 k=54 (file 54) v_c=48 (file 48) B(k,v_c+1)=1.47e+21 N=5.00e+17 B(k,5)=4.87e+06  sum_(5..v_c) T_v * N/(ln n)^8 = 0.081
   n=1e+12 k=73 (file 73) v_c=67 (file 67) B(k,v_c+1)=3.86e+27 N=5.00e+23 B(k,5)=1.69e+07  sum_(5..v_c) T_v * N/(ln n)^8 = 0.0294
T2  Lemma WERR, 6 vertices, k = 6, p = 1/2, v_c = 5 (window = layer 6, middle = layer 5)
   q=0.2: eps_0=0.2025 eps_k=0.0000 window=+0.0386 layer5=-0.0579 bound=1706.726  TAILF step exact: True  density step: True
   q=0.002: eps_0=0.0019 eps_k=0.0000 window=+0.0117 layer5=-0.0183 bound=19.031  TAILF step exact: True  density step: True
   q=0.002: eps_0=0.0020 eps_k=0.0000 window=-0.0052 layer5=+0.0066 bound=19.589  TAILF step exact: True  density step: True
   q=0.2: eps_0=0.2014 eps_k=0.0000 window=-0.0483 layer5=+0.0186 bound=1697.560  TAILF step exact: True  density step: True
   q=0.02: eps_0=0.0197 eps_k=0.0000 window=+0.0335 layer5=-0.0029 bound=173.507  TAILF step exact: True  density step: True
   q=0.02: eps_0=0.0208 eps_k=0.0000 window=+0.0359 layer5=-0.0417 bound=183.400  TAILF step exact: True  density step: True
   failures: 0
T3  Lemma MU (asserted inside), window via MU = window via profile, |window| <= FAM, and |window| <= H1 + U2 ?
   3 disjoint edges       L=3 v_c=5: window=+0.12500 (profile +0.12500, equal: True) A=0.1250 H1=0.0000 U2=0.0000 FAM=0.1250  |win|<=FAM: True  |win|<=H1+U2: False
   3 triangles in a ring  L=3 v_c=5: window=+0.38672 (profile +0.38672, equal: True) A=0.3867 H1=0.0000 U2=0.0000 FAM=0.3867  |win|<=FAM: True  |win|<=H1+U2: False
   3 disjoint edges       L=3 v_c=4: window=+0.12500 (profile +0.12500, equal: True) A=0.1250 H1=0.0000 U2=0.0000 FAM=0.1250  |win|<=FAM: True  |win|<=H1+U2: False
   random 3-cliques       L=3 v_c=5: window=+0.32812 (profile +0.32812, equal: True) A=0.3281 H1=0.0000 U2=0.0000 FAM=0.3281  |win|<=FAM: True  |win|<=H1+U2: False
   random 3-cliques       L=3 v_c=5: window=+0.38672 (profile +0.38672, equal: True) A=0.3867 H1=0.0000 U2=0.0000 FAM=0.3867  |win|<=FAM: True  |win|<=H1+U2: False
   random 2-cliques       L=8 v_c=4: window=+0.00781 (profile +0.00781, equal: True) A=0.0391 H1=0.0000 U2=0.0000 FAM=0.5547  |win|<=FAM: True  |win|<=H1+U2: False
   random 2-cliques       L=3 v_c=5: window=+0.00000 (profile +0.00000, equal: True) A=0.0000 H1=0.0000 U2=0.0000 FAM=0.0000  |win|<=FAM: True  |win|<=H1+U2: True
   random 4-cliques       L=8 v_c=5: window=-0.32056 (profile -0.32056, equal: True) A=0.4802 H1=0.0000 U2=1.4467 FAM=3.4648  |win|<=FAM: True  |win|<=H1+U2: True
T4  Lemma CIDW (stated inequality) for D = OR of all pairs inside Y
   c_v brute force = closed form (v = 2..5): True ['352947/500000', '-117649/125000', '352947/1000000', '0']
   p=0.02 n=1e+10 k=t=13 v_c=8 y=30 L=435: |window| / ([k]_(v_c+1)/[n]_(v_c+1)) = 1.746e+04; CIDW bound / (same) = 435; violated: True
   p=0.02 n=1e+08 k=t=11 v_c=7 y=30 L=435: |window| / ([k]_(v_c+1)/[n]_(v_c+1)) = 6249; CIDW bound / (same) = 435; violated: True
   p=0.05 n=1e+10 k=t=17 v_c=12 y=22 L=231: |window| / ([k]_(v_c+1)/[n]_(v_c+1)) = 42.66; CIDW bound / (same) = 231; violated: False
   p=0.5 n=1e+06 k=t=35 v_c=30 y=40 L=780: |window| / ([k]_(v_c+1)/[n]_(v_c+1)) = 1.29e-225; CIDW bound / (same) = 780; violated: False
   Section 211 table, row 12 x K_4, v_c = 4, k = n = 7: stated bound >= L (k - v_c) = 36 > 4.408 (B_v >= 1): not violated
T5  Lemma CROSS: link identity and dG
   failures: 0
T6  Lemma SMD, model h = 1 - exp(-L [j]_e/[M]_e), n = 1e3, e = 28, j = M/2, h(j) = 1/2
   relative differences r = 1, 2: 7.77e-05, 2.36e-09 (file: 7.8e-5, 2.4e-9); e/j = 1.12e-04
```

Author's scripts rerun: experiments/s41/r1347_product.py (six rows; the five rows of the file reproduced to the printed
digits) and experiments/s41/r1350_regroup.py (six rows reproduced: -4.4082, -0.4448, +0.0439, -1.4954, -1.2930, -3.2862).

Verdict. R387, R389, R393, R394: second AI audit: no gap found. R388: ERROR confirmed, with a counterexample to the
displayed inequality itself. R390 and the consequence registered under R392: second AI audit: OPEN GAP. R391: proved
in the model and for r = 1. A later pass should look at: the asymptotic status of the displayed CIDW inequality at
fixed p; whether the author rewrites CROSS with E_L and v_0 = v_c + 1; tables of 207, 210, 212 with Decimal; the
factor Pr[D(W) = 0] in CIDU-P (b) outside the model.

## Pass of run 95 (2026-12-07): Sections 213 to 219 (rounds 1352 to 1358)

Audited text: Sections 213 to 219 as of commit 06b7a7a (blob before the auditor revision of run 95). Section 220 (round 1359,
commit 239cf08) arrived during the run: not audited.
Scope: every line of the seven sections read. CIDU-S rederived step by step; the plucking error of R396, PREC, PREC1 and
the Alon-Boppana accounting of Section 219 rederived by hand. Not done: the literature statements (Amano-Maruoka, Rossman
2014 / 2015, Jukna, Cavalar-Kumar-Rossman, Guo et al.) were not checked against sources; the unions-of-sunflowers
'Extension' of Section 213 is a sketch and was only read; Section 215's consistency claims about OPEN_PROBLEMS and
DEPENDENCY_GRAPH were not checked file by file.

Findings by lemma.
- CIDU-S (R395): GAP, repaired; statement unchanged.
  Step 2: Pr[K cap Y = Q] <= [k]_q/[n]_q <= (k/n)^q, exact inequality. Step 3: OK (pairs of Y outside E(Q) present).
  Step 4: independence given W on E(Y): OK (disjoint pair sets); jointly Pr[Q u R subset K] <= (k/n)^(q + m), so no
  approximation is involved (conditioning on Q alone would give (k - q)/(n - c) > k/n for q = 0; the joint form avoids it).
  Step 5: GAP. psi_q(r) is summed over r >= 1, but a family of step 1 may contain terms with r = 0 (all C(P,2) + cP pairs
  outside E(Y) present; then V_t = C_Y inside Q). There are Bin(L, p^(C(P,2) + cP)) such terms and each doubles the
  number of families. Explicit excess (exact rationals, lower bound for the family count from the branch 'core pair
  absent, Y inside K'), c = 2, P = 1: L = 12, n = 1e6, k = 20, v_c = 2, p = 4/5: ratio 1.17; L = 20, p = 1/2, v_c = 3:
  5.68; L = 40: 328. Repair: all V_t contain C_Y. Case A, some term has V_t = C_Y: f_W(U) = [C_Y subset U] for U in K,
  mu_W = point mass at C_Y, window sum = [C_Y subset K][|C_Y| > v_c] <= [C_Y subset Q][q > v_c]; for q > v_c the stated
  tail runs over all m >= 0 and its z^0 coefficient is 1. Case B, no such term: CIDU-P (a) with families of terms with
  r >= 1, as written. Alternative repair: multiply the q-th summand by exp(psi_q(0)); numerically invisible in the table.
  Exact test: E_(W,K) |window| <= right side in 155 cases (c <= 3, P <= 2, L <= 5, n <= 9, p in {1/2, 3/4, 9/10}).
  Table: reproduced to the printed digit with Decimal arithmetic. MINOR: independent-model column printed for c = 1.
  Over-claim: 'D-part essentially settled for polynomial-size approximators' (one sunflower, disjoint petals, L <= n).
- R396: ERROR in the count of petals. From p^(C(c,2)) (1 - 2^(-e))^r <= 1/N: r >= (ln N - C(c,2) ln 2)/(-ln(1 - 2^(-e))).
  The text and r1353_pluck_error.py have + C(c,2) ln 2. Corrected values in the annotation; for (l, c) = (16, 8) and
  (20, 10) at n = 1e4 the answer is 0 petals (2^(-28), 2^(-45) <= 1/N = 2e-8). The Observation's necessity claim holds
  only for cores with C(c,2) < log2 N. Formula of the error itself: OK (disjoint petals, disjoint pair sets).
- Synthesis (214) and closing summary (215): the statuses 'R390 kept (sketch)', 'R391 kept', 'one composition layer is
  harmless' contradict audit run 94 (OPEN GAP). Annotated; no registry change beyond the note already appended in run 94.
- PREC (R397): OK. Interface checked: R337 gives T = 2^(t+1) - 1 nested monotone slices of size (2t + 1) s + O(t^2);
  f = sum (-1)^(i+1) m_i; E_Y f - E_X f >= 1 - 2 eta. MINOR: size bound is (S - a t^2)/(2t + 1). Table: all twelve
  entries reproduced.
- R398: literature placement, not checked.
- R399: arithmetic OK (eps = 2 delta at S = delta/eps_gate). The hypothesis is one-sided: needs PREC1 and Y = N + K_k.
- Section 219 accounting: OK. Positive side: [X] and [Y] against [X u Y] has no error on lone cliques; dropping costs
  <= (k/n)^(l+1) per term. Negative side: plucking error <= (C(l,2)/(k-1))^p (exhaustive on five small cases); number of
  plucks <= m^2 per AND gate. Final approximator: OK. MINOR: eps < 1 only from n near 1e31 for the stated l, p, k.
- F203, PREC1 (R400): OK.

Tests. python3 audits/scripts/audit_r1352_r1358_sunflower_prec.py (7 s):
  T1  155 cases, statement holds; largest (E #all-term families)/(right side) among them 0.282.
  T1b ratios 0.98, 1.17, 5.68, 327.81 (family count of the proof against the stated right side).
  T2  -58.0 -57.9 -57.8 / -151.5 -151.4 -151.2 / -385.2 -385.1 -384.9 / -729.8 -729.7 -729.5; with exp(psi_q(0)): same.
  T3  author 5.9e2 1.8e3 9.2e7 2.5e8 6.3e16 1.5e17 1.8e29 3.7e29 2.2e45 3.8e45; exact 5.4e2 1.7e3 5.7e7 2.1e8 1.7e16
      9.9e16 0 1.7e29 0 1.0e45.
  T4  t = 21 17 7 10 2 1 (n = 1e6), 57 37 17 13 3 1 (n = 1e12).
  T5  plucking bound holds in five cases (equality for an empty core); ln(m^2 (k/n)^(l+1)) = 128, 240, 257, 12, -540 at
      n = 1e6, 1e12, 1e20, 1e30, 1e40.

Verdict. R395: second AI audit: gap repaired. R396: ERROR in the count and table (conclusion for classical plucking
unaffected). R397, R400, F203: second AI audit: no gap found. R399: no gap found in the arithmetic, valid through PREC1 only.
R398: not audited (literature).

## Pass of run 96 (2026-12-07): Sections 220 to 226 (rounds 1359 to 1365)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 42fd324 (last author commit touching the file), Sections 220,
221, 222, 223, 224, 225, 226 (lines 8821 to 9133 before the annotations), read completely. The author's scripts need mpmath
(absent here) and were read, not run; everything below is from an independent script.

Findings.
- Section 220, F204: OK. a(x) is the exact advantage of one term. By hand: row 1 and the edge count of row 3. Other entries
  not recomputed.
- Lemma HARRIS (R402): OK. V' = X_t cap K, |V'| >= 2; E_(t,V') increasing, {A(N) = 0} decreasing, K independent of N.
  MINOR: 'independent' = pairwise disjoint pair sets; P[A(N) = 0] = prod (1 - p_t) <= exp(-mu).
- Section 221 'too strong' paragraph: withdrawn by the author in 222 (a). The replacement (edge-count floor a_0, ceiling
  log2(1/a_0) - 1 for dominated laws) is a correct limit of the method.
- Lemma HARRIS-S (R403): OK. Conditional Harris given the core clique; conditional weights <= those of g;
  G_core(c) = p^(C(c,2)) g(c). Valid for all p.
- F205: OK for the quoted cases. MINOR: r >= (2 ln n - C(c,2) ln(1/p))/p^e; cores with C(c,2) >= k - 1 need no petals.
- Lemma COMP (R404): (i) OK. (ii) ERROR (marginal density of every pair under Y_d is p + (d* - d) + d d*/(1 - p) > p for
  d < d*: no negative edge-count or degree-count advantage at first order); the author corrects this in 224. (iii) edge
  count at d = d*: phi(0) C(k,2)^2 (1 - p)/(N sd), 2.6e-3 at n = 200 (matches the author's table (A)).
- Lemma SIGN (R405): (i) OK as an identity. MINOR: script uses the normal approximation, text says exact; one sign
  exception in table (A); proof sketch wrong about pairs sharing a vertex. (ii): pre-asymptotic (see FLOOR).
- Lemma TWODIR (R406): ERROR, slice count. T = 2^(t+1) - 1 (R337, PREC), so 1 - 2 eta <= 2^t max adv^+ + (2^t - 1) max adv^-.
  The table's ceiling log2(1/eps) - 1 already uses the right count.
- Lemma FLOOR (R406): ERROR, order of neg(d). Table reproduced (T3, T4); Monte Carlo on true graphs at n = 200 agrees with
  the independent-degree model (T4). In the same model for larger n (T6) the matched min-degree advantage follows
  k^3 ln n/n^2, not k^2 sqrt(ln n)/n^(3/2). Derivation: shifts s_v = -delta on n - k vertices and b - delta' on k vertices
  with sum 0 at d = d*; expected number of vertices below theta changes by (sum s_v^2) f'(theta)/2 = k b^2 f'/2 > 0, with
  f' = f z/sd, f = (1 - Q) z/sd; adv = -x e^(-x) k b^2 z^2/(2 n sd^2) with x = n (1 - Q). Valid when b z << sd, i.e.
  n >> k^2 log n; the author's regime (n <= 800, k about 2 log2 n) has b z/sd between 2.7 and 3.9.
  Consequences: F207, the cap 1.5 log2 n, 'the two regimes merge', the necessity of C1319: unsupported for large n.
  MINOR: per-vertex drop is k(k-1)(1-p)/n.
- Lemma MDW (R407): table reproduced (T5). (i) OK for the model. (ii) ERROR of attribution: a(k) - a(0) >= 0; layers 1 to 4
  are +5.78e-3 at n = 800, layers >= 5 are -4.4e-4, and adv = -4.48e-3 because a(0) - null = -9.82e-3.
- Not audited: literature statements; pequalnp recheck; counting column of table (C); Section 220 table beyond two entries;
  last column of the Section 221 table beyond the entry 882.

Tests. python3 audits/scripts/audit_r1359_r1365_harris_floor.py (about 25 s; numpy, scipy). Output:

    T1  HARRIS: 240 random families on 5 vertices, bound holds; largest adv/bound = 1.000
    T1  independent form: 48 cases hold; largest adv/(max g / e) = 0.803
    T1b HARRIS-S: 60 sunflower cases on 6 vertices hold; largest adv/bound = 0.238
    T2  n k l | max g | g/e | index a of the largest term of g(l) | G_core(c = l/2)
        1e+06  8  4 | 1.76e-08 | 6.48e-09 | a = 2 (share 0.988) | 5.60e-11
        1e+06 16  8 | 4.24e-08 | 1.56e-08 | a = 2 (share 0.999) | 1.44e-13
        1e+06 32  8 | 6.78e-08 | 2.49e-08 | a = 2 (share 1.000) | 6.91e-11
        1e+06 32 16 | 2.91e-07 | 1.07e-07 | a = 2 (share 0.999) | 9.82e-19
        1e+09  8  4 | 1.25e-13 | 4.61e-14 | a = 2 (share 0.999) | 5.60e-17
        1e+09 16  8 | 1.07e-13 | 3.92e-14 | a = 2 (share 1.000) | 1.44e-21
        1e+09 32 16 | 4.53e-13 | 1.67e-13 | a = 2 (share 1.000) | 5.84e-30
        n = 1e+04, k = 32, x = k/2: largest term of g at a = 2; ln(term_a / term_2) = 0.0
        n = 1e+06, k = 64, x = k/2: largest term of g at a = 2; ln(term_a / term_2) = 0.0
        n = 1e+06, k = 100, x = k/2: largest term of g at a = 2; ln(term_a / term_2) = 0.0
    T3  n k delta | pos exact (threshold ceil(mean)) | pos normal approx (author) | a_0 formula phi(0) C(k,2)(1-p)/sd
        200 17 1.000 | 3.323e-01 | 3.333e-01 | 3.846e-01
        200 17 0.500 | 1.866e-01 | 1.869e-01 | 1.923e-01
        200 17 0.071 | 2.971e-02 | 2.971e-02 | 2.719e-02
        200 17 0.000 | 2.641e-03 | 2.638e-03 | 0.000e+00
        400 19 1.000 | 2.275e-01 | 2.277e-01 | 2.415e-01
        400 19 0.500 | 1.192e-01 | 1.193e-01 | 1.207e-01
        400 19 0.050 | 1.258e-02 | 1.258e-02 | 1.207e-02
        400 19 0.000 | 5.185e-04 | 5.180e-04 | 0.000e+00
        800 21 1.000 | 1.449e-01 | 1.449e-01 | 1.482e-01
        800 21 0.500 | 7.373e-02 | 7.374e-02 | 7.409e-02
        800 21 0.035 | 5.335e-03 | 5.335e-03 | 5.239e-03
        800 21 0.000 | 9.748e-05 | 9.741e-05 | 0.000e+00
    T4  independent-degree model: n k delta | neg | theta
        200 17 0.500 | 1.951e-02 | 81
        200 17 0.071 | 6.306e-02 | 81
        200 17 0.000 | 7.028e-02 | 81
        400 19 0.500 | 7.352e-03 | 171
        400 19 0.050 | 2.909e-02 | 171
        400 19 0.000 | 3.152e-02 | 171
        800 21 0.500 | 2.263e-03 | 356
        800 21 0.035 | 1.267e-02 | 357
        800 21 0.000 | 1.347e-02 | 357
        Monte Carlo true graphs n = 200, k = 17, matched, M = 30000: most negative adv = -0.0683 +- 0.0019 at theta = 81 (P_X[min deg >= theta] = 0.506)
          theta = 80: Monte Carlo adv -0.0650 +- 0.0018, P_X 0.643 | independent model adv -0.0633, P_X 0.640
          theta = 81: Monte Carlo adv -0.0683 +- 0.0019, P_X 0.506 | independent model adv -0.0703, P_X 0.500
          theta = 82: Monte Carlo adv -0.0668 +- 0.0019, P_X 0.354 | independent model adv -0.0674, P_X 0.348
    T5  n k theta | adv = a(k) - null | a(k) - a(0) | layer >= 5 tail | N * top window v_c = k-6 | v_c = k-4 | share of a(k)-a(0) in layers 1..4
        100 9 38 | -3.880e-02 | 3.278e-02 | -4.777e-03 | 9.716e+01 | 3.693e+00 | 1.146
        200 11 81 | -2.232e-02 | 1.872e-02 | -3.515e-03 | 1.263e+01 | 4.564e-01 | 1.188
        400 13 171 | -1.150e-02 | 1.056e-02 | -1.723e-03 | 8.910e-01 | 1.828e-02 | 1.163
        800 14 357 | -4.477e-03 | 5.340e-03 | -4.422e-04 | -8.826e-02 | -6.958e-04 | 1.083
    T6  matched law, model: n k | most negative adv | / (k^2 sqrt(ln n)/n^1.5) [FLOOR] | / (k^3 ln n/n^2) [second order] | most positive adv
        200 17 | -7.028e-02 | 0.299 | 0.108 | 0.0e+00
        800 21 | -1.347e-02 | 0.267 | 0.139 | 9.3e-15
        3200 25 | -2.136e-03 | 0.218 | 0.173 | 4.7e-14
        12800 29 | -2.902e-04 | 0.162 | 0.206 | 4.1e-13
        51200 33 | -3.483e-05 | 0.113 | 0.234 | 1.7e-12
        204800 37 | -3.791e-06 | 0.073 | 0.257 | 1.1e-11
        1000000 41 | -2.623e-07 | 0.042 | 0.275 | 8.3e-11

Verdict. R402, R403: second AI audit: no gap found. R404: (ii) ERROR (already corrected by the author); (iii) not refuted
asymptotically. R405: no gap found in (i); (ii) numerical, pre-asymptotic. R406: TWODIR ERROR in the slice count
(conclusions unaffected); FLOOR ERROR in the scaling law (counter-evidence in the author's model up to n = 1e6).
R407: (i) reproduced; (ii) ERROR of attribution; the absorption claim is second AI audit: OPEN GAP.

### Run 96, second part: Section 227 (round 1366, Lemma DC1, R408)

Audited text: Section 227 as of commit 9dab437, read completely; experiments/s41/r1366_degcorr.py read (not run: its
statistics need 60000 matrix products; the auditor's script is independent).

Findings.
- Law Yc: OK. r and s make the clique degree mean, the non-clique degree mean and the edge mean equal to the null ones
  (exact, U1). E #K_k reproduced (U2). Script implements the stated law (forced K, cross deletions with r, additions with s).
- Table, edge count: ERROR of reading. Exact advantage (U3) 4.5e-4, 1.5e-4, 4.1e-5 against table entries -0.0024, +0.0031,
  -0.0074. The estimator 'max over theta of |.|' has a selection bias of about 2.5 standard errors (U4: 'full' against 'split').
- Min, max degree at n = 200: confirmed by a split-sample estimate (U4, M = 150000).
- Mechanism and scaling: the independent-degree model reproduces both (U5) and gives 0.29 k^2 ln n/n^2 for n = 200 to 12800.
  Self-critique 2 ('too small by itself') is wrong; 'same size at n = 400, 800' is not supported.
- Not checked: max and min codegree, local and global triangle counts (no independent measurement).

Tests. python3 audits/scripts/audit_r1366_degcorr_edgecount.py 150000 (about 70 s). Output:

    U1/U2 n k | clique deg mean - (n-1)p | non-clique deg mean - (n-1)p | edge mean - Np | E #K_k
        100 10 | 0 | 0 | 0 | 0.492
        200 12 | 0 | 0 | 0 | 0.0828
        400 14 | 0 | 0 | 0 | 0.00988
        800 15 | 0 | 0 | 0 | 0.581
    U3  n k | exact max |adv| of the edge count under Yc (sign) | Monte Carlo entry of the table
        200 12 | 4.51e-04 (+, theta - mean = -1.0 sd) | -0.0024 +- 0.0008
        400 14 | 1.48e-04 (+, theta - mean = -1.0 sd) | +0.0031 +- 0.0011
        800 15 | 4.12e-05 (-, theta - mean = +1.0 sd) | -0.0074 +- 0.0019
    U4  n = 200, k = 12, M = 150000, coupled
        mindeg  full +0.0065 +- 0.0008 | split +0.0063 +- 0.0011
        maxdeg  full -0.0043 +- 0.0008 | split -0.0040 +- 0.0011
        edges   full +0.0014 +- 0.0006 | split +0.0009 +- 0.0008
    U5  n k | model min-degree adv | model max-degree adv | k^2 ln n / n^2
        200 12 | +5.49e-03 | -4.51e-03 | 1.91e-02
        400 14 | +2.07e-03 | -1.77e-03 | 7.34e-03
        800 15 | +6.57e-04 | -5.80e-04 | 2.35e-03
        3200 19 | +8.10e-05 | -7.53e-05 | 2.85e-04
        12800 22 | +8.10e-06 | -7.77e-06 | 2.79e-05

Verdict. R408: law and separation: second AI audit: no gap found. Reading of the residual floor: ERROR for the edge count
and for the sizes at n = 400, 800 (replaced by the exact and model values above); codegree and triangle rows unverified.


## Pass of run 97 (2026-12-07): Sections 228 to 231 (rounds 1367 to 1370)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 228 to 231 as of commit 9321bbf (rounds 1367 to 1370: R409 to
R412, F208 to F211, C1319', C1320, C1320'). Read completely, with the author scripts r1367_moments.py, r1367_null_control.py,
r1367_yc2.py, r1368_qsf_accounting.py, r1369_vertex_accounting.py, r1370_clique_family.py, r1370_small_mc.py (read, not run:
mpmath is absent; r1367_moments.py is imported by the audit script).

Findings by statement.

- Section 228 (1), null control: OK as a calibration (Y is exactly G(n,p)); agrees with the run 96 finding that the
  threshold-max estimator has a noise level of several quoted standard errors. Table not re-run.
- Lemma MOM (R409). Yc-side formulas (triangles, sum deg^2, sum codeg^2) checked by reading: OK.
  ERROR 1: the null value of sum codeg^2 is computed with probability p instead of p^2 for common neighbours inside K
  (V2a: exhaustive 11.25, 26.25 on 5, 6 vertices; script 12.75, 28.125). Corrected shifts -3337, -9055, -20898 (V2b), that is
  -0.0024 and -0.0008 sd, not -0.0146 and -0.0057.
  ERROR 2: null variance of the triangle count lacks the factor 2 on the covariance term (V1, exhaustive). Triangle shifts
  +0.0068, +0.0027, +0.0008 sd. 'The R408 residual +0.0044 is exactly this mean shift' is not supported (0.4 x 0.0068 = 2.7e-3,
  noise level 1.5e-3 to 4e-3).
  ERROR 3 (reading): 'sum deg^2 matched to 0.0013 sd, extremes not explained by a global shift'. The edge-orthogonal part
  D = sum deg^2 - 4E^2/n is shifted by -0.037 sd (n = 200) and -0.017 sd (n = 400) (V3): reduced degree dispersion of the
  clique vertices, the mechanism of the run 96 annotation.
- Yc2 and F208: not re-run. sigma formula checked; order-of-magnitude estimate of the tilt effect on the minimum degree
  (1e-2) agrees with the table. Attribution to the tilt remains unisolated.
- Lemma QSF-ACC (R410): OPEN GAP. The AND-gate step is false: [K_A][K_A'] is not [K_(A u A')], and a discarded pair loses
  {K_A and K_A'}. Exact example V4 (adv(m) = 0.100 against stated right side 0.036 with L = 1; true charge 0.303). At
  threshold density one AND gate of two disjoint edges has closure charge 1.6e-2, 0.15, 4.0e-3, 1.1e-2 (V4). The literal
  inequality with the lemma's own L is not contradicted by the example (its right side exceeds 1 there); what fails is the
  proof, and the bound read with the actual term count. What would be needed: the advantage of the closure loss
  (Y minus X), or approximators without closure error. Also MINOR: L^2 beta pluck charge after AND gates; non-uniform set sizes.
  The union bound adv(A~) <= L max (P_Y - P_X)[K_x] and the pluck charge beta per pluck: OK.
- Corollary OBST: exponent misprint (V5a); l = 2 case unproved as stated (S up to about target/p allowed by the bound).
- Section 230 (1), (2): OK (r >= ln(1/beta)/q petals; Erdos-Rado; l(l+1) > (k-1) ln n).
- OBST-V (R411): lower bound on L OK. Consequence: wrong direction in -ln(1-q) versus q and the -1 (V5c); repaired with
  constants for l >= 3 (annotation); false for l = 2 and small S (V5b). Fitting condition misprint (factor 1/2).
- HARRIS-AND (R411): Harris step OK; the event must be {some pair present} n {no kept union clique present}.
- C1320: arithmetic OK; lacks the closure term and the approximator side.
- CLQF (R412): OK. Rows recomputed (V6a), Computation 2 repeated (V7). F211 summary: boundary (ln n)^3/(ln l)^2 is
  (ln n)^2.15, 2.23, 2.30 at n = 2^64, 2^256, 2^1024 (boundary script); window of l covered by neither OBST-V nor CLQF (V6b),
  closed for S = n^(ln n) by S q_Y > 1.
- Section 230 table: one row reproduced (V8). Sections 229 tables: not recomputed.

Tests. python3 audits/scripts/audit_r1367_r1370_moments_accounting.py (about 5 minutes). Output:

    V1  n | exact Var(#triangles), p = 1/2 | author C(n,3)(p^3-p^6)+C(n,2)C(n-2,2)(p^5-p^6) | with factor 2 on the second term
        5 | 2.031250 | 1.562500 | 2.031250
        6 | 5.000000 | 3.593750 | 5.000000
    V2a n | exhaustive E sum codeg^2 under G(n,1/2) | closed form | author's null moments(n,k=3,p,p,inside=p)['cod2']
        5 | 11.2500 | 11.2500 | 12.7500
        6 | 26.2500 | 26.2500 | 28.1250
    V2b n k | author's cod2 shift | corrected shift (Yc - true null) | author's implied null sd | corrected shift in sd | triangle shift, author's sd, corrected sd
        200 12 | -20126 | -3337 | 1.38e+06 | -0.0024 | +23.9, +0.0096, +0.0068
        400 14 | -64269 | -9055 | 1.13e+07 | -0.0008 | +38.5, +0.0039, +0.0027
        800 15 | -158251 | -20898 | - | - | +46.6, +0.0012, +0.0008
    V3  n k | shift of sum deg^2 | exact shift of D | Monte Carlo null sd of sum deg^2 and of D | shift of D in its null sd
        200 12 | -37.0 | -36.6 | 28034, 982 | -0.0373  (against sum deg^2: -0.0013)
        400 14 | -48.6 | -48.4 | 114382, 2812 | -0.0172  (against sum deg^2: -0.0004)
    V4  n = 6, k = 3, p = 1/2, m = [K_12] AND [K_34], l = 4, A~ = [K_1234], no pluck (S = 1, L = 1, beta = 0):
        adv(m) = 0.100000; adv(A~) = 0.031250; q_Y(4) = 0.004883; stated bound adv(A~) + q_Y = 0.036133
        true false-negative charge of the gate under Y: P_Y[K_12, K_34, not K_1234] = 0.303125
        closure charge of two disjoint edges at threshold density, p^2 (1 - p^4) (null part), and S allowed by target (ln n)^(-1/2):
          k = ln n, n = 2^64: p = 0.12703, charge = 1.613e-02, S <= 9.3
          k = (ln n)^2, n = 2^64: p = 0.95587, charge = 1.509e-01, S <= 1.0
          k = (ln n)^3, n = 2^64: p = 0.99898, charge = 4.049e-03, S <= 37.1
          k = (ln n)^2, n = 2^1024: p = 0.99719, charge = 1.114e-02, S <= 3.4
    V5a exponent 2c C(l,2) - C(l+1,2) | l((2c-1) l - (2c+1))/2 | author's l((2c-1/2) l - (2c+1/2))/2
        c=1 l=3: 0 | 0.0 | 3.0
        c=1 l=5: 5 | 5.0 | 12.5
        c=2 l=3: 6 | 6.0 | 9.0
        c=2 l=5: 25 | 25.0 | 32.5
    V5b OBST-V at l = 2, S = 2: S ln(1/beta)^2 p against target (beta = target/(8 S L), L = ln(1/beta)/p)
        n=1e+06 k=3: p=1e-06, S ln(1/beta)^2 p = 0.000877, target = 0.269
        n=1e+09 k=3: p=1e-09, S ln(1/beta)^2 p = 1.61e-06, target = 0.22
        n=1.84e+19 k=5: p=2.33e-10, S ln(1/beta)^2 p = 4.26e-07, target = 0.15
    V5c OBST-V constant when q is near 1: ln(1/beta)/(-ln(1-q)) - 1 against ln(1/beta)/q, ln(1/beta) = 2000
        q=0.01: 198997.3 against 200000.0
        q=0.5: 2884.4 against 4000.0
        q=0.9: 867.6 against 2222.2
        q=0.9986: 303.4 against 2002.8
    V6a k n l | u | max_b ln M_b | c      (author: 466, -0.70, 0.978 / 8.4e4, -0.69, 0.9997 / 68, +2.44 / 305, +12.1)
        44 2^64 6 | 466 | -0.70 | 0.9775
        1967 2^64 295 | 8.354e+04 | -0.69 | 0.9996
        1967 2^64 44 | 68 | +2.44 | 0.9804
        87300 2^64 295 | 305 | +12.05 | 0.9518
    V6b window of term sizes covered by neither OBST-V (disjoint family fits) nor CLQF (max_b ln M_b < 0); sqrt(k ln n) for comparison
        k = ln n: uncovered l = none; sqrt(k) = 7, sqrt(k ln n) = 44 (scan l < 44)
        k = (ln n)^1.5: uncovered l = none; sqrt(k) = 17, sqrt(k ln n) = 114 (scan l < 295)
        k = (ln n)^2: uncovered l = 39 to 188 (150 values); sqrt(k) = 44, sqrt(k ln n) = 295 (scan l < 1500)
        k = (ln n)^2.5: uncovered l = 98 to 1499 (1402 values); sqrt(k) = 114, sqrt(k ln n) = 762 (scan l < 1500)
        k = (ln n)^2, n = 2^256: uncovered l = 171 to 1059 (889 values); sqrt(k) = 177, sqrt(k ln n) = 2364 (scan l < 1500)
    V7  u = 11, l = 5, p = 1/2, M = 200000: b | P[some A > B with K_A | K_B] | Markov | author 0.212, 0.111, 0.105, 0.156, 0.361
        0 | 0.2074 | 0.451
        1 | 0.1113 | 0.205
        2 | 0.1039 | 0.164
        3 | 0.1584 | 0.219
        4 | 0.3646 | 0.438
        exact b = 4: 0.3635
    V8  Section 230 table, k = ln n, n = 2^64, l = 2: ln S_max = -37.1 (author -37.1)

python3 audits/scripts/audit_r1370_clqf_boundary.py (about 11 s). Output:

    n | largest k with a valid counterexample at l = floor(sqrt(k ln n)) | as a power of ln n | (ln n)^2 | (ln n)^3 | (ln n)^3/(ln l)^2
    2^64 | 3501 | (ln n)^2.15 | 1968 | 8.73e+04 | 2444
    2^256 | 1.029e+05 | (ln n)^2.23 | 3.149e+04 | 5.587e+06 | 7.994e+04
    2^1024 | 3.662e+06 | (ln n)^2.30 | 5.038e+05 | 3.576e+08 | 3.044e+06
    k = (ln n)^2.5, n = 2^64 (k = 13100): l | valid counterexample | max_b ln M_b | u
       762 | False | +18.21 | 4093
       1000 | False | +10.24 | 11383
       1500 | False | +1.92 | 89392
       1900 | False | +0.12 | 435870
       2100 | True | -0.46 | 947194
       3000 | True | -0.69 | 28468892
       6000 | True | -0.69 | 1470537761818

Verdict. R409: Yc moments second AI audit: no gap found; two null reference values ERROR (corrected). R410 QSF-ACC:
second AI audit: OPEN GAP (closure error at AND gates under the dominated law); OBST no gap found for l >= 3. R411 OBST-V:
second AI audit: gap repaired; HARRIS-AND Harris step no gap found. R412 CLQF: second AI audit: no gap found; F211 boundary
and coverage corrected. The obstruction results are unaffected by the gap; the positive targets C1320 and C1320' are.


## Pass of run 98 (2026-12-07): Sections 232 to 239 (rounds 1371 to 1378)

Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit f5ada03 (lines 9386 to 9667 before this run's
annotations). Scope: R413 (RANDF), F212, C1321; R414 (DIFF); R415 (TL) and the synthesis of item 79; R416 (SHAP);
R417 (SHF), F213; R418 (OWEN), F214; R419 (RO), C1322; R420 (PIS, dichotomy), F215, C1322'. Read line by line.

Findings by statement.

- R413 RANDF. Harris step: OK (given K_B the remaining edges are a product measure, the events 'K_A absent' are
  decreasing). b = 0: OK when q = p^C(l,2) < 0.79; MINOR: for l = 3 and p near 1 the stated m gives
  m (-ln(1 - q)) > ln(1/beta) (q = 0.87 at k = 1967, n = 2^64), repair: m = ln(1/beta)/(2 (-ln(1 - q))) or OBST-V.
  b >= 1: the author scanned part of the b range with mpmath (absent here, script not rerun). Completed: every b with an
  explicit Chernoff and union bound (V1): criterion holds for all b on the 8 table points, for all l = 4..699 at
  k = (ln n)^2, n = 2^64, for l = 3..41 at k = ln n, l = 3..264 at k = (ln n)^1.5, and on sampled l elsewhere. MINOR: the
  family does not fit (m > C(n,l)) for l within a few units of k when k <= (ln n)^1.5; CLQF with u = n covers these.
  Consequence: the window l = 39..188 (k = (ln n)^2, n = 2^64) that run 97 found covered by neither OBST-V nor CLQF is
  covered by RANDF. Verdict: second AI audit: no gap found (b >= 1 numerical).
- F212. OK with two wording corrections (MINOR): 'OR of 2l-cliques' should be 'OR of pairs of l-cliques' (the closure
  point of run 97; from here on the author charges the full event h != A~, so the closure loss is charged); 'Harris
  charge P_Y(A) P_Y(D)' is not Harris for the mixture Y.
- R414 DIFF. Telescoping identity: OK, rederived (m_(i-1) = R_i(h_i), m_i = R_i(A~_i), same R_i because gates below g_i
  are replaced in both). Row n = 24 of the table reproduced with the author's script (0.2488, 0.0219, P_X[g] = 0.2500).
  The input-advantage estimate (l k/n)^2/p is an order of magnitude only (0.15 against 0.015 measured at n = 120; the
  constant C(l,2) m q (1 - P)(1/p - 1)/(l^2/p) is about 0.1). Verdict: no gap found.
- R415 TL. (i) OK. (ii) MINOR, overstated: Delta_1 = a (1 - q)^(J-2) (1 - J q) to first order vanishes because
  J q = 1 on the instance (V3); q = 0.4 gives absolute sum 2.07 times the total.
- R416 SHAP. Efficiency: OK for every circuit (the hybrid with an arbitrary set of gates replaced by their final
  approximators is well defined, so the telescoping holds for every order, not only topological ones). Table
  arithmetic consistent (sums 0.0707 in all three columns; ratios 1.37, 1.81, 3.7). Verdict: no gap found.
- R417 SHF. (i), (ii): OK, brute force over all orders (V2). (iii): OK; needs a_j >= 0; equal-gate value
  a (1 - q)^(J-1) rederived by parts. Table arithmetic consistent. Verdict: no gap found.
- R418 OWEN. OK (V2). MINOR: 'R = AND (dual)' is not R417 (ii). Added: auditor's lemma W_j <= Ibar_j + 2 <= 3 (proof
  in the annotation; V4), answering the open question of the section.
- R419 RO. Numerical lemma; rows d = 2, 4 with all leaves signal recomputed by enumeration (V6): agree. Author script
  rerun: table reproduced. C1322 withdrawn by the author.
- R420 PIS. OK. Corollary OK and exact; MINOR: case (i) (all second derivatives <= 0 on [0, q]) forces R to be a flat OR
  (a minterm of size >= 2 gives a positive second derivative near t = 0); the dichotomy is relative to approximators 0.
- F215. Numbers confirmed (6.5, 62.7, 681.5, 8190.9; sum |phi| = 8.1e-3, 4.9e-3, 3.3e-3, 2.5e-3).
- C1322'. ERROR (false target): tribes counterexample, ratio w m/(2 (m - 1)) (V5). See the annotation for the first
  order computation; exact values 5.26, 21.1, 84.2, 337, 1347 for m = 20, w = 10 .. 2560.

Not audited: Monte Carlo tables of Sections 234 to 237 (only their internal arithmetic), rows n = 60, 120 of Section
233, consistency claims of Section 235.1.

Tests. python3 audits/scripts/audit_r1371_r1378_differential.py (6 s). Output:

    V1  RANDF: worst over ALL kernels b = 0..l-1 of ln(d_B w_b / ln(1/beta)) (< 0: no robust kernel); fits: ln m < ln C(n,l) - 1
        (ln n)^2  n=2^64 k=1967 l=295: ln|F|=1964.6 c=1.0039 worst=-0.693 (b=0) fits=True
        (ln n)^2  n=2^64 k=1967 l=590: ln|F|=7849.8 c=1.0011 worst=-0.693 (b=0) fits=True
        (ln n)^3  n=2^64 k=87300 l=1967: ln|F|=1972.7 c=1.0039 worst=-0.693 (b=0) fits=True
        (ln n)^3  n=2^64 k=87300 l=3935: ln|F|=7874.9 c=1.0011 worst=-0.693 (b=0) fits=True
        n^(1/4)   n=2^64 k=65536 l=1705: ln|F|=1974.2 c=1.0039 worst=-0.693 (b=0) fits=True
        n^(1/4)   n=2^64 k=65536 l=3410: ln|F|=7877.4 c=1.0011 worst=-0.693 (b=0) fits=True
        (ln n)^2  n=2^256 k=31486 l=2363: ln|F|=31466.5 c=1.0003 worst=-0.693 (b=0) fits=True
        (ln n)^2  n=2^256 k=31486 l=4727: ln|F|=125915.7 c=1.0001 worst=-0.693 (b=0) fits=True
        range ln n       n=2^64 k=44, l in [3, 43] (41 values): criterion fails at no l; family does not fit for l = [42, 43]; max worst = -0.692
        range (ln n)^1.5 n=2^64 k=295, l in [3, 294] (292 values): criterion fails at no l; family does not fit for l = (265, '...', 294); max worst = -0.445
        range (ln n)^2   n=2^64 k=1967, l in [3, 699] (697 values): criterion fails at [(3, 0, 0.17)]; family does not fit for l = []; max worst = 0.168
        range (ln n)^2.5 n=2^64 k=13100, l in [3, 2963] (81 values): criterion fails at [(3, 0, 0.69)]; family does not fit for l = []; max worst = 0.690
        range (ln n)^3   n=2^64 k=87300, l in [3, 4944] (82 values): criterion fails at [(3, 0, 1.07)]; family does not fit for l = []; max worst = 1.067
        range (ln n)^2   n=2^256 k=31486, l in [3, 4944] (82 values): criterion fails at [(3, 0, 0.57)]; family does not fit for l = []; max worst = 0.566
    V2  Shapley by all orders against closed forms (random correlated signed 'law differences' on {0,1}^J, J = 4)
        max |orders - closed form|: OR shape 5.6e-17, AND shape (approximators 1) 5.6e-17, OWEN (random monotone R) 3.1e-17
        AND of 4 independent gates, q = (.5,.5,.7,.7), a = (.05,.05,0,0): approximators 0: [0.00643 0.00643 0.00643 0.00643] ; approximators 1 (OR of complements): [ 0.02118  0.02118 -0.00832 -0.00832]
    V3  OR of J equal independent gates, first gate of a fixed order: Delta_1 = (q+a)(1-q-a)^(J-1) - q(1-q)^(J-1)
        J=4 q=0.25 a=0.06: exact -0.0036, first order a (1-q)^(J-2) (1 - J q) = +0.0000
        J=4 q=0.25 a=0.02: exact -0.0004, first order a (1-q)^(J-2) (1 - J q) = +0.0000
        J=4 q=0.15 a=0.06: exact +0.0114, first order a (1-q)^(J-2) (1 - J q) = +0.0173
        J=4 q=0.4 a=0.06: exact -0.0140, first order a (1-q)^(J-2) (1 - J q) = -0.0130
    V4  PIS identity, F215 (flat OR, one signal leaf a = 0.01, q = 1/2), and S_j = sum_(i != j) q_i Int t |d_ij R~(tq)| dt <= 2
        J=4: sum|phi|=8.125e-03, ratio to a Inf = 6.5, sum q Ibar = 0.9375
        J=8: sum|phi|=4.902e-03, ratio to a Inf = 62.7, sum q Ibar = 0.9961
        J=12: sum|phi|=3.328e-03, ratio to a Inf = 681.5, sum q Ibar = 0.9998
        J=16 (closed form): sum|phi|=2.500e-03, ratio = 8190.9
        60 random monotone R on 6 inputs, random q: max_j S_j = 0.5544 (bound 2)
    V5  tribes (OR of m ANDs of width w, read-once), leaves q; half of the tribes have every leaf at q (1 + delta):
        cross-check m=6 w=2 q=0.8 delta=0.01: brute force phi_signal=1.008237e-03 phi_null=-9.707182e-04; closed form 1.008237e-03 -9.707182e-04
        m  w  q | total | sum|phi| | max(a/q) | sum q Inf(q) | ratio sum|phi| / (max(a/q) max(1, sum q Inf)) | predicted w m/(2(m-1))
        20 10 0.93303 | 9.537e-12 | 5.263e-07 | 1.00e-07 | 1.907e-04 | 5.26 | 5.3   (check sum phi - total = 4.7e-18)
        20 40 0.98282 | 9.537e-12 | 5.263e-07 | 2.50e-08 | 7.629e-04 | 21.05 | 21.1   (check sum phi - total = -9.7e-17)
        20 160 0.99568 | 9.537e-12 | 5.263e-07 | 6.25e-09 | 3.052e-03 | 84.21 | 84.2   (check sum phi - total = 1.7e-16)
        20 640 0.99892 | 9.537e-12 | 5.263e-07 | 1.56e-09 | 1.221e-02 | 336.84 | 336.8   (check sum phi - total = -3.3e-16)
        20 2560 0.99973 | 9.537e-12 | 5.263e-07 | 3.91e-10 | 4.883e-02 | 1347.37 | 1347.4   (check sum phi - total = -1.7e-15)
        40 640 0.99784 | 6.704e-11 | 5.128e-07 | 1.56e-09 | 8.582e-02 | 328.20 | 328.2   (check sum phi - total = -2.3e-16)
    V6  alternating AND/OR trees (bottom AND), all leaves at q* with a = 0.01: total, sum a W / total, sum a sens / total, max W
        d=2: total=1.525e-02, sum a W/total=1.62, sum a sens/total=1.00, W=0.618, sum|phi|/total=1.00
        d=4: total=2.322e-02, sum a W/total=2.21, sum a sens/total=1.01, W=0.321

Author scripts rerun: experiments/s41/r1372_differential.py (row n = 24 reproduced), r1377_tree.py (table reproduced),
r1378_fanout.py (tables reproduced). Not run: r1371 (needs mpmath), r1373 to r1376 (arguments not recorded or Monte Carlo
time).

Verdict. R413: second AI audit: no gap found (two exceptions noted). R414, R416, R417, R418, R420: second AI audit: no
gap found. R415 (ii): overstated (MINOR). C1322': false, counterexample given. Added: W_j <= 3.


## Pass of run 99 (2026-12-07): Sections 240 to 246 (rounds 1379 to 1385)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md lines 9692 to 9926 at commit 0928abb (R421 to R428, F216, C1323, C1323',
C1324). Read completely. Method: every proved statement rederived by hand; exact tables recomputed with an independent
script (Decimal, no mpmath); identities and bounds tested by brute force.

Findings by lemma.
- Section 240 (1) (C1322' search). ERROR in the numerical conclusion. The instance R = x_5 OR (x_0 AND x_1), q = 0.98 is
  confirmed (charges -0.3137, -0.3137, +0.6663 times max a/q, ratio 1.2937). But 'C1322' holds with C = 2 on everything
  tested' fails inside the tested class: two disjoint ANDs of width 3, q = 0.99, signal on one AND: ratio 2.911; width 4,
  q = 0.995: 3.921; width 2, q = 0.99: 1.960. This is the tribes mechanism of run 98 (ratio w m/(2 (m - 1))). The later
  sections keep C1322' as 'open' (244.1, 245.3, OPEN_PROBLEMS lines 946, 947). No proved statement depends on it.
- Lemma RA (R421). OK. rho(x) = E_j[p^(-C(j,2))] - 1 with j hypergeometric: P_Y[K_S] = E[p^(C(x,2) - C(j,2))]. All 30
  table entries reproduced. (i) j = 2 domination: confirmed at k about ln n (ratio to C(x,2)(k/n)^2 (1/p - 1) within 4% up
  to x = 3k/4); it fails at n = 60, 120 (x = 4: 1.05 against 0.25), which the text does not claim. (ii) rests on R420 (i)
  (flat OR only, run 98) and on the mediant step. MINOR, repaired: the mediant bound a/q(OR) <= max_t rho_t is now proved
  for pairwise edge-disjoint terms (annotation); open for overlapping terms (no violation in 300 exact instances, n = 6).
- Section 241, F216, Lemma GROUP (R422). OK. sum q Inf for MAJ_J at 1/2 = J C(J-1,(J-1)/2)/2^J (0.5, 0.75, 0.9375,
  1.2305). Table reproduced by rerunning r1380_duplicates.py; the value 0.00201 for (J, m) = (2, 1) rederived by hand
  ((1/3)(P_Y[g]P_Y[h] - 1/4) with q_h = 1/2). Quotient-game property of the Owen value: standard. MINOR: the dummy
  property needs formal independence of R' from y_d (annotation).
- Lemma CORR (R423). Numerical, not rerun. MINOR: 'factors from 0.12 to 52' mixes two directions (true/independent is
  0.41 to 52).
- Lemma COUP (R424). OK. u_i(g) = g_i T_i(g_(-i)), T_i = Int_0^1 d_i R~(t g_(-i)) dt >= 0; sum_i u_i(g) = Int_0^1 (d/dt)
  R~(t g) dt = R(g) - R(0); phi'_i = E[u_i(g(Y)) - u_i(g(X))] for every coupling; sum_i |u_i(Y) - u_i(X)| <= 2 on the flip
  event. OR: phi_i^- <= E[g_i(X)(1/N_X - 1/N_Y)], sum = E[1{N_X >= 1}(1 - N_X/N_Y)] <= P[N_Y > N_X >= 1]. OK.
- Lemma WCOUP (R425). OK, including 'extra = 0 for supermodular remainders', 'extra <= E[(R(g(X)) - R(0)) 1 flip]' and
  'WCOUP implies COUP' (total + 2 extra <= E[1 flip (R(gY) + R(gX) - 2 R(0))]). Flip identity OK. First-order estimate
  2 q_f (1 - q_f) ln(1/(1 - q_f)) rho(l) = 0.3466 rho at q_f = 1/2: OK as a heuristic. MINOR: '1e-34 ... l <= 3k/4'.
- Section 244. Table arithmetic OK (WCOUP = total + 2 loss in all four rows; ratios 0.09, 0.19, 0.25, 0.23). For D = 2,
  total + 2 loss = P[flip] exactly (matches 0.0602). Monte Carlo not rerun.
- Lemma GCOUP (R427). OK (the proof of COUP never used monotonicity). Table reproduced to all digits. The thinning density
  d* = C(k,2)(1 - p)/N matches the edge density only to first order (exact: pi (1 - p)/(1 - pi)); effect: 5.10e-4 against
  5.04e-4 at n = 60, invisible from n = 10^6 on. P[flip] = 2 P[X = 1, Y = 0] + adv: OK.
- Lemma JH (R428). Min form OK: HARRIS (R402, audited in an earlier pass of this file) times Janson. Janson's constants are as in
  Alon-Spencer (ordered-pair Delta). GAP (repaired): the envelope max{e^(Delta/2 - 1), sqrt(Delta/e)} is correct but its
  first member dominates for every Delta > 1 (1.8e8 against 3.8 at Delta = 40), so neither 'grows like g(l) sqrt(Delta)' nor 'C1324 holds for
  Delta = O(polylog n)' follows from it (e^(Delta/2) is superpolynomial there). Repair: adv <= g(l) e^(Delta/2 - 1) for
  Delta <= 1 and adv <= g(l) sqrt(Delta/e) for Delta >= 1 (three-case proof in the annotation; checked on 200000 random
  (mu, Delta): sup of the ratio 1.0000). (3) bounded overlap: OK. Table: JH column reproduced from (mu, Delta) to 2e-4;
  g(3) = 0.2103, g(4) = 1.1492. Monte Carlo column not rerun (script needs arguments n M l ...; not recorded per row).

Tests. python3 audits/scripts/audit_r1379_r1385_coupling_jh.py (3.5 min). Output, abridged:
  V1 n=2^64 k=44: x=3 1.15E-34, x=33 2.02E-32, x=43 1.44E+35, x=44 2.66E+54; k=1967: x=1966 2.73E+5607, x=1967 5.03E+5626
  V2 n=2^64 k=44 x=3: dominated adv=2.35E-37; matched adv=1.21E-53 P[flip]=4.70E-37 ratio=3.88E+16
  V3 phi/max(a/q) = [-0.3137 -0.3137 0.6663], ratio 1.2937; tribes m=2 w=3 q=0.99: 2.911; m=2 w=4 q=0.995: 3.921
  V4 identities to 3e-16; max (sum|phi'| - 2 P[flip]) = -0.56; max (sum|phi'| - total - 2 extra) = 3e-16; supermodular
     remainders met 158, max extra 0; OR negative parts: max excess -0.19
  V5 HARRIS violated 0 of 300 (max adv/bound 0.985); Janson violated 0, 0; mediant on edge-disjoint families: excess 2e-14
     (rounding); overlapping: -2.8e-3
Author scripts: r1380_duplicates.py rerun (table reproduced). r1379_relative_adv.py, r1384_matched_flip.py need mpmath
(absent; replaced by V1, V2). r1381 to r1383, r1385 (Monte Carlo): not rerun.

Verdict. R421, R422, R424, R425, R427: second AI audit: no gap found (minor annotations). R428: second AI audit: gap
repaired (envelope). R423, R426: numerical, not rerun. C1322': false and violated at C = 2 inside the author's search
class; Sections 240, 244, 245 and OPEN_PROBLEMS should stop listing it as open.


## Pass of run 100 (2026-12-07): Sections 247 to 253 (rounds 1386 to 1392)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 247 to 253 at commit d0274ef (R429 to R435, F218, F219, C1325,
C1325', C1326, C1327). Read completely. Method: every proved statement rederived by hand; deterministic table columns
recomputed; inequalities tested by exact enumeration; Monte Carlo scripts rerun with fresh samples.

Findings by lemma.
- Lemma SM (R429). OK. Var(X) <= mu + Delta (Cov <= E[I_i I_j]; pairs sharing no edge are independent), Chebyshev, then
  R402. Table: mu, Delta, JH, g sqrt(Delta/e), g/e reproduced. MINOR: Delta/mu for l = 4, u = 8 is 0.128 (text 0.05) and
  for u = 12 is 0.282 (text 0.30). Exact for l = 3, u = 6: P_X = 0.1229, adv = 0.0176 (text 0.125, 0.017).
- Lemma CF (R429, numerical). Rerun (M = 8000): 0.013, 0.050, 0.024, 0.004, 0.000 (l = 3); 0.003, 0.020, 0.051 (l = 4);
  consistent with the table at se 0.008.
- Lemma MSF (R430). OK. (i) pair weight p^(2C(l,2) - C(c,2)), so within-sunflower Delta/mu = (m - 1) q_B; petals have
  disjoint new edge sets; (m - 1) q_B < m (-ln(1 - q_B)) < L1. (ii) OK once D_cross is defined (annotation); vacuous for
  the trivial decomposition. Deterministic entries (0.94 = 25 p^2, 0.41 = 56 p^3) reproduced; Monte Carlo rerun
  (M = 5000) consistent.
- Lemma LOD (R431). OK. Delta_B = sum_T P[T | K_B] D_B(T) <= mu_B M_B; exact intersections B' give M_B <= sum mu_(B').
  Recursion values 4.32e16, 7.51e67, 9.62e61 reproduced; D of the clique families reproduced in log space for the four
  rows where u is given (0.119, 258, 3.9e-4, 2.34e4); rows needing r1370's u to more digits not recomputed.
  MINOR (interface): hypothesis is kernel robustness (Section 233), stronger than disjoint-petal robustness (Section 230).
  The RANDF sentence ('dominated by the b = 0 term') was not checked.
- Lemma TRI (R432). OK. D(T) = sum over the three edges of (d_B - 1) p^2 < 3 L1. Top-level statement for general l: OK
  (q = p^(l-1)). Greedy table: deterministic columns reproduced by rerunning r1389 (M = 5000); MINOR: the bracketed mu0
  of rows 4 to 6 is a target (realised mu 1.62, 0.027, 0.098).
- Lemma L4 (R433). OK. Delta_B = p^8 sum deg (deg - 1) < 2 L1 mu_B; mu_B < max(2 L1, 4 L1^2). 399 random H_B on at most
  11 vertices with exact P[no member | K_B] and beta at the non-robustness boundary: no violation (max ratio 0.354).
  MINOR: table boundaries from Monte Carlo are off (exact: m = 140, 362, 1819; t = 90, 230, 1165); K_372 (p = 0.2) and
  K_(95,95) (p = 0.3) are robust.
- Section 252 (1). OK (Janson lower tail with Delta-bar = mu + Delta, t = mu/2); weaker than L4, as the text says.
- Proposition STARS (R434). OK, exact. Completed: kernels not containing B have P[no member | K_(B')] >= 1 - p. All
  table entries reproduced by rerunning r1391. D(T) = (r - 1) d p^5 + (d - 1) p^3.
- C1326. Construction part proved for fixed depth (annotation); l = 5 computed; product formula checked by exact
  enumeration on 7 vertices. Consequence: C1325 false for growing k. This is the main finding of the pass.
- Lemma GATE (R435). OK with sup over W = K cap B. Exact check: 80 families on n = 6, k = 3, no violation.
  Table: first term reproduced; second-order terms: author's bound omits leaf pairs and is cruder than needed; sharper
  leading-order estimate 1.5% (beta = 1e-3), negligible otherwise. Not an exact enumeration.
- Section 253, Part (2) and the last sentence of C1327: overclaim (GATE needs one common kernel). Annotated.

Tests. python3 audits/scripts/audit_r1386_r1392_overlap_gate.py (4 s). Output, abridged:
  T1 l=4 u=8 Delta/mu=0.128; l=4 u=12 Delta/mu=0.282; all other columns as in the text
  T2 P_X=0.1229 adv=0.0176
  T3 SM violated 0 of 60; max adv/(g mu P0) = 0.872
  T4 recursion 4.32e+16, 7.51e+67, 9.62e+61; D = 0.119, 258, 0.000391, 2.34e+04
  T5 instances 399, violations 0
  T6 p=0.3: m=140 (3.42), author m=137; t=90 (2.85), author t=95 P=6.13e-04; p=0.2: m=362 (3.03), author m=372
     P=7.75e-04; t=230; p=0.1: m=1819 (2.39), t=1165 (1.96)
  T7 beta=1e-3 p=0.3: mu_B/L1^2=0.937, D(T)/L1^2=1.066; l=5: d=849 r2=252 r1=73 vertices=1.56e+07 mu_B/L1^3=0.933;
     p=0.05: 1.000, 1.144; l=5 mu_B/L1^3=1.001 (1.69e+14 vertices)
  T8 80 families: violations 0, max adv/bound 0.731
  T9 second(x,c)/first: 1.49%, 1.39%, then < 1e-8; E[#K in V(H)] 1.5 to 2.9
  T10 exact 0.9999606383 = formula; 0.9801267190 = formula
Author scripts rerun: r1386 (M = 8000), r1387 (M = 5000), r1389 (M = 5000), r1391, r1392. Not rerun: r1388 (needs
mpmath; replaced by T4), r1390 (Monte Carlo; replaced by exact T6).

Verdict. R429 to R435: second AI audit: no gap found in the proved statements (minor annotations and numerical
corrections). C1325: false for growing k (construction of C1326 completed). Section 253 Part (2): not proved as written.


## Pass of run 100, second part (2026-12-07): Sections 254, 255 (rounds 1393, 1394)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 254 and 255 at commit 363794a (R436, R437, item 82 plan).
Read completely.

Findings.
- Section 254.1 (synthesis). Consistent with Sections 246 to 253 as written; uses the min form of JH. It predates the
  run-100 finding on C1326 / C1325 (annotation placed in 255.3).
- Lemma MK (R436, recorded as numerical). The inequality is a theorem: adv(A) = P[A(Y) = 1, A(N) = 0] under Y >= N, hence
  subadditive over ORs; with GATE per kernel. MINOR: the script's conditional advantage forces the kernel edge with K
  uniform; this is neither the conditional law given K_B nor the supremum over W, so the tabulated 'GATE sum' is a
  slight underestimate of the proved bound. Table arithmetic: g(4)/e = 0.423, 0.130 reproduced; adv(K_B) = 0.0068 per
  kernel at n = 60 (so GATE sum 0.0073 is plausible). Monte Carlo not rerun (advantages at noise level, as the author says).
- Lemma PIV (R437). GAP in the statement, repaired. Proof steps are right (V' = T cap K has at least two vertices, is
  pivotal, lies in K; union bound; [k]_a/[n]_a = C(k,a)/C(n,a)). But N_a is defined as the number of all pivotal a-sets;
  supersets of pivotal sets are pivotal, so the sum is E[number of pivotal subsets of K] >= 2^(k-2) x (a = 2 term).
  For the tabulated families it is 0.50, 0.62, 0.37 (u = 8, 10, 15), larger than JH. The claims 'contains R402',
  'within a factor 2', and the table hold for PIV' (pivotal sets inside a term, a <= l), which is what the proof yields
  and the script computes (for the full triangle family of a window every triple is pivotal when A(N) = 0:
  E N_3 = C(u,3) P[A(N) = 0] = 39.6, 60, 44.9 as tabulated). PIV'' (minimal pivotal sets) is valid and sharper.
- Item 82 plan: no mathematical claim to check; it should start from PIV' or PIV''.

Tests. python3 audits/scripts/audit_r1393_r1394_pivotal.py (5 s). Output:
  P1 120 families: order violations 0; restricted > HARRIS in 0; max bound/adv: minimal 1.12, restricted 1.58, all 1.95
  P2 u=8: adv=0.0350 minimal=0.0384 restricted=0.0470 all pivotal sets=0.496
     u=10: adv=0.0425 minimal=0.0524 restricted=0.0674 all pivotal sets=0.617
     u=15: adv=0.0232 minimal=0.0326 restricted=0.0470 all pivotal sets=0.369
  P3 60 families: violations 0, max adv/GATE sum 0.519

Verdict. R437: second AI audit: gap repaired (statement restricted to pivotal sets inside a term). R436: inequality
proved (was numerical); table not rerun.



## Pass of run 101 (2026-12-07): Sections 256 to 262 (rounds 1395 to 1401)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 256 to 262 at commit 0f94cf4 (R438 PAIR, R439 MIX, R440 NS2,
R441 PIVG, R442 TV, R443 COVER, R444 CAP; F221, F222; C1329, C1331). Read completely, with the author scripts
r1396_mix.py, r1399_switches.py, r1400_cover.py, r1401_capacity.py (read, not run: mpmath is absent; Monte Carlo tables of
Sections 259, 260, 261 were not rerun, only their arithmetic was checked).

Findings.
- Lemma PAIR (R438). OK. (i) pivotal pair = absent pivotal edge, Russo; (ii) a present pivotal edge lies in every present
  term; (iii) immediate. Table (a): entries equal (1 - p) R q (1 - p q)^(R-1) with q = 1 - beta; MINOR: the maximum over R
  is 1.03 at p = 0.3 (R = 3), above the quoted saturation 0.86 = (1 - p)/(e p), which is the large-R approximation.
- Lemma MIX (R439). OK (proof). Chebyshev step: mu P[A = 0] <= 1 + Delta/mu with Delta over ordered pairs (the convention
  of Section 248). ERROR in 'exact fact (ii)' (not used): E N_a = p^(-C(a,2)) E M_a is false; true:
  E N_a <= (1 - p^C(a,2)) p^(-C(a,2)) E M_a, equality for a = 2. MINOR (table): rows with l = k - 1 are truncation
  artefacts; true W = 10^66.6, 10^390, 10^2011.
- C1329 (conjecture, not audited as a proof). Note: for k >= ln n, n^(-c/k) >= e^(-c), so the content is in the polylog.
- NS2 (R440). OK (three displayed products exact; table reproduced, six rows). MINOR: remaining kernels need
  beta < 1 - p (kernel {x}: P[no term] = 1 - p(1 - prod) = 0.70, 0.80, 0.90), not p^3 < 1 - beta; 'depth j' off by one.
- Lemma PIVG (R441). OK. (i) minimal subset of K is globally minimal; union bound. (ii) PAIR for monomials with m edges.
  Table arithmetic checked (6.17 = 6 (1 - p)/p 0.248; pair parts).
- Lemma TV (R442). (i), (ii), identity Delta_i = E[c_(i-1) - c_i]: OK. (iii): ERROR as worded, repaired. PIVG's switching
  sets are on-switches; D_i is not monotone and can be switched off without any on-switch. Counterexample: n = 4, k = 2,
  m = e OR f, approximator e: P[c not constant] = (1 - p)/6 > (1 - p)^2/6. Repair: two-sided minimal switching sets.
- Section 260, consequence: 'any circuit computing CLIQUE has E|Pi_2| >= about n^2/k^2' does not follow (the weight can
  sit on larger sets) and is contradicted by Section 261 (E|Pi_2| = 0.78, n^2/k^2 = 16, adv 0.974).
- Section 261 table: column 'sum over gates' is 2 x E|Pi_2| by construction in the script; 'exactly half' is wrong when N
  contains no sampled K_4. Pi_4 in the script counts all later sets (not minimal ones).
- Lemma COVER (R443). Same defect as TV (iii); repaired form: on-switching sets for downward substeps, off-switching sets
  for upward substeps (from Delta_i <= P[on-switch] resp. P[off-switch]); as written it is correct for discard-only
  circuits. The 'trivial circuit' estimate kappa about 1/C(n,k): checked (the a = k - 1 term is k/n times the a = k term).
- Lemma CAP (R444) and F222: OPEN GAP. Not a proof: (a) inequality between pairs and unions in the wrong direction;
  (b) Harris in the wrong direction for increasing-and-decreasing events; (c) the count of overlapping unions is an upper
  bound for one family, used as a count across two families; (d) counterexample to the unconditional claim: f_1 = f_2.
  Proved replacement (Efron-Stein): E[#absent pairs whose addition changes D] = (1 - p) sum_e I_e(D) >= Var_X(D)/p for
  every event D, so two-sided kappa_2(D) >= ([k]_2/[n]_2) Var_X(D)/p; on-switching when D is monotone.
  Missing: a lower bound on Var_X(D) (or directly on on-switching pairs) for the discard error of a general AND gate;
  errors that are rare under X are not covered, so F222 does not close the per-gate covering route as claimed.
  Table of Section 262: reproduced.

Tests. python3 audits/scripts/audit_r1395_r1401_pivotal_cover.py (3 s). Output:
  T1 PAIR (R438): E N_2 = (1-p) dP/dp and E N_2 <= C(l,2)(1-p)P[A]/p, exact, 60 random triangle families x 3 densities
     violations 0; max E N_2 / bound = 1.000
  T2 MIX (R439), exact at n = 5, k = 3, l = 3 (Delta = ordered pairs of distinct terms sharing an edge)
     MIX violations (incl. corrected (ii) as inequality) 0; max adv/MIX = 0.229
     fact (ii) as an equality fails in 360 of 360 cases; e.g. |F|=8 p=0.2 a=3: E N_3=7.7778, p^-3 E M_3=8.1740, (1-p^3)p^-3 E M_3=8.1086
  T3 MIX table (b): W with the full a-sum (log space) against the sum truncated at a = 40
     n=2^64 k=44 l=43 (=k-1): log10 W truncated     16.9   full     66.6
     n=2^64 k=295 l=114: log10 W truncated    -14.4   full    -14.4
     n=2^64 k=1967 l=295: log10 W truncated    -12.6   full    -12.6
     n=2^256 k=177 l=176 (=k-1): log10 W truncated    -71.2   full    390.1
     n=2^256 k=2363 l=647: log10 W truncated    -70.4   full    -70.4
     n=2^256 k=31486 l=2363: log10 W truncated    -67.7   full    -67.7
     n=2^1024 k=709 l=708 (=k-1): log10 W truncated   -301.2   full   2011.4
     n=2^1024 k=18909 l=3663: log10 W truncated   -299.7   full   -299.7
     n=2^1024 k=503791 l=18909: log10 W truncated   -296.2   full   -296.2
  T4 NS2 (R440) table and the remaining kernels
     beta=0.001 p=0.3: L=849 D=252 R=73 V=1.56e+07 mu_B=307 ratio=0.933 exp=0.346; kernel {x}: P[no term]=0.7003 (1-p^3=0.973)
     beta=0.001 p=0.2: L=4313 D=860 R=169 V=6.27e+08 mu_B=321 ratio=0.974 exp=0.285; kernel {x}: P[no term]=0.8002 (1-p^3=0.992)
     beta=0.001 p=0.1: L=69074 D=6911 R=688 V=3.28e+11 mu_B=328 ratio=0.996 exp=0.219; kernel {x}: P[no term]=0.9001 (1-p^3=0.999)
     beta=1e-10 p=0.3: L=2831 D=841 R=244 V=5.81e+08 mu_B=11434 ratio=0.937 exp=0.463; kernel {x}: P[no term]=0.7000 (1-p^3=0.973)
     beta=1e-10 p=0.2: L=14379 D=2866 R=564 V=2.32e+10 mu_B=11900 ratio=0.975 exp=0.393; kernel {x}: P[no term]=0.8000 (1-p^3=0.992)
     beta=1e-10 p=0.1: L=230246 D=23014 R=2291 V=1.21e+13 mu_B=12140 ratio=0.994 exp=0.312; kernel {x}: P[no term]=0.9000 (1-p^3=0.999)
  T5 PIVG (R441)(i): P[E(Y)=1,E(N)=0] <= sum_a w_a E[#minimal on-switching a-sets], 40 random non-monotone events
     violations 0; max lhs/rhs = 0.981
  T6 TV (R442)(iii): counterexample with on-switching sets only (n = 4, k = 2, m = e OR f, approximator e)
     p=1/5: P[c not constant]=2/15  bound with on-switching pairs=8/75  with two-sided switching pairs=2/15
     p=1/2: P[c not constant]=1/12  bound with on-switching pairs=1/24  with two-sided switching pairs=1/12
  T7 TV / COVER, repaired forms, random telescopings m_0..m_S (each step up or down), exact:
     (a) P[c not constant] <= sum_a w_a E|Pi_a| with two-sided minimal switching sets of the D_i (distinct sets)
     (b) adv(m_0) - adv(m_S) <= sum_down P[D_i switched on] + sum_up P[D_i switched off]
     (c) number of switches <= 2 (alternations + 1)
     violations (a) 0, (b) 0, (c) 0; max lhs/rhs in (a) 0.960; the on-only form of (a) fails in 28 of 40 instances
  T8 Poincare form of CAP: E[#two-sided switching pairs of D] = (1-p) sum_e I_e(D) >= Var(D)/p, any event D; 60 events
     violations 0; min ratio E N_2(two-sided) / (Var/p) = 1.885
     g = f AND f (inputs on with probability 0.42 at p = 1/2): error D = g AND NOT A~ has 0 points, capacity 0
  T9 Section 262 table: w_2 as a power of n
     n=2^64 k=44: p=0.127 w2=10^-34.42=n^-1.79; 1/C(n,k)=n^-41.2
     n=2^64 k=1967: p=0.956 w2=10^-33.28=n^-1.73; 1/C(n,k)=n^-1674.9
     n=2^256 k=177: p=0.133 w2=10^-148.82=n^-1.93; 1/C(n,k)=n^-172.8
     n=2^256 k=31486: p=0.989 w2=10^-147.08=n^-1.91; 1/C(n,k)=n^-29825.6
     n=2^1024 k=709: p=0.135 w2=10^-610.00=n^-1.98; 1/C(n,k)=n^-703.4
     n=2^1024 k=503791: p=0.997 w2=10^-607.65=n^-1.97; 1/C(n,k)=n^-495181.4

Verdict. R438, R439, R441, R442 (i)(ii): second AI audit: no gap found. R440: no gap found (two wording corrections).
R442 (iii), R443: second AI audit: gap repaired (two-sided / direction-matched switching sets). R444, F222: second AI
audit: OPEN GAP (heuristic recorded as proved; proved replacement needs Var_X(D) of constant order).

## Pass of run 102 (2026-12-07): Sections 263 to 269 (rounds 1402 to 1408)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 263 to 269 as of commit 0d9f65b (file last modified by
round 1408 at audit time; Section 270, round 1409, arrived during the run and was NOT audited, only its Harris step was
read). Scope: every lemma statement and proof step of R445, R446, R448, R449, R450, R451 read line by line; R447 is a
record. Scripts of the author read: r1403_propagation.py (fully); the others not re-run (tables not reproduced, except
arithmetic spot checks listed below).

Findings by lemma.

- R445 DIST. (i) OK (identity). (ii) OK, exact by independence: P[uv in Pi_2] = (1-p)(1-(1-p^2)^(n-2)); table row
  n = 24, k = 5: 0.615 against 0.60 measured. MINOR: limit 1 - p needs n p^2 -> infinity (k >= 6). (iii) OK as a
  statement about union bounds. (iv) ERROR in the word 'bounded': lambda(s) = C(n-2,s-2) p^(C(s,2)-1) grows like
  n^((s-2)(1-(s+1)/(k-1))) (test A). Not used elsewhere. Interface (MINOR): DIST counts switched gates, C1331 / COVER
  count switched gate errors; triangle gates err only for l = 2; F223 is valid at level l + 1 for l + 3 < k.
- R446 PROP. (i) OK for triangle gates of the stated circuit; MINOR: false as a statement about every exact monotone
  circuit; K4 gates feed nothing in the circuit as written, and the script uses the criterion without forcing.
  MINOR: unweighted mass restricted to gates inside K, so the ratio is overstated against DIST's mass. F224 stands.
- R447 CON82. Record; consistent with run 101.
- R448 DROP3. (i), (ii) OK (test B). (iii) MINOR wording (M(W) in K, not W in K; 'responsible' is a definition).
  (iv) OK; spot check against the table: bound G (l+1) p^l gives 0.31 >= 0.22 (n = 32, k = 5, l = 3), 0.174, 0.070,
  0.038 against measured 0.175, 0.075, 0.040 (k = 5, l = 4; within sampling error, the bound is nearly tight).
- R449 CAPS. (i) OK (wording). (ii) recorded 'proved' but an 'about' statement; proved two-sided order by Russo and
  Poincare for this gate class (see annotation). (iv) / F225: rigorous for constant input probabilities.
- R450 TWO-OFF. (i), (ii) OK. (iii) first sentence OK; rederived in the sharper form V' = union of M(T_i) over the off
  inputs (if V' is a minimal on-switching set, every off input has a term completed inside V'; the union V'' of the
  corresponding M(T_i) turns all inputs on and A_g(X + E(V'')) <= A_g(X + E(V')) = 0, so V'' switches and V' = V'').
  ERROR: last clause of (iii) and the count of (iv) for d >= 3 (path counterexample; test C). Repaired: at most
  L^(r(X)) minimal sets; d = 2: L^2 [k]_(l+1)/[n]_(l+1). The 'Size' paragraph uses d = 2 and is not affected.
- R451 D2. (i) OK (union bound, independence of f_j1(X) from the switch of f_j2; test D: no violation). (ii) ERROR:
  Harris gives beta >= prod (1 - P_j), which bounds ln(1/beta) from above, not sum P_j. Counterexample: S copies of
  one gate (test D). (iii), (iv): OPEN GAP as worded. Replacements proved: (a) pairwise edge-disjoint gates;
  (b) Janson term Delta'; (c) pair part by Russo: <= 2 C(l,2) ([k]_2/[n]_2)(1-p)(1-beta)/p. Statement (iii) itself
  was not refuted (0 of 60 random families). Also: 'both inputs off' does not imply size > l (Setting), so the large
  part is not the part covered by R450 (iv). What is missing for a proof of (iii) in general: a bound of the form
  sum_(3 <= a <= l) ([k]_a/[n]_a) E N_a(C) <= o(1) (1 - beta) for an OR of overlapping AND gates (MIX for C itself).

Test run: python3 audits/scripts/audit_r1402_r1408_twooff_d2.py (30 s). Output:

```
A. DIST (iv): lambda(s) = C(n-2,s-2) p^(C(s,2)-1), p = C(n,k)^(-1/C(k,2))
  k=6 n=2e+01 p=0.4551  lambda(3)=4.56  lambda(4)=4.51  frac_2(tri)=0.542 vs 1-p=0.545
  k=6 n=1e+03 p=0.0979  lambda(3)=9.57  lambda(4)=4.48  frac_2(tri)=0.902 vs 1-p=0.902
  k=6 n=1e+06 p=0.0062  lambda(3)=38.1  lambda(4)=4.48  frac_2(tri)=0.994 vs 1-p=0.994
  k=6 n=1e+09 p=0.0004  lambda(3)=152  lambda(4)=4.48  frac_2(tri)=1.000 vs 1-p=1.000
  k=8 n=2e+01 p=0.6173  lambda(3)=8.38  lambda(4)=20.7  frac_2(tri)=0.383 vs 1-p=0.383
  k=8 n=1e+03 p=0.2031  lambda(3)=41.2  lambda(4)=172  frac_2(tri)=0.797 vs 1-p=0.797
  k=8 n=1e+06 p=0.0282  lambda(3)=795  lambda(4)=8.91e+03  frac_2(tri)=0.972 vs 1-p=0.972
  k=8 n=1e+09 p=0.0039  lambda(3)=1.54e+04  lambda(4)=4.62e+05  frac_2(tri)=0.996 vs 1-p=0.996
  k=12 n=2e+01 p=0.7990  lambda(3)=14  lambda(4)=75.2  frac_2(tri)=0.201 vs 1-p=0.201
  k=12 n=1e+03 p=0.3859  lambda(3)=149  lambda(4)=4.26e+03  frac_2(tri)=0.614 vs 1-p=0.614
  k=12 n=1e+06 p=0.1098  lambda(3)=1.21e+04  lambda(4)=7.98e+06  frac_2(tri)=0.890 vs 1-p=0.890
  k=12 n=1e+09 p=0.0313  lambda(3)=9.78e+05  lambda(4)=1.5e+10  frac_2(tri)=0.969 vs 1-p=0.969
B. DROP3: approximators as families of vertex sets
  (i),(ii) hold for k in 5..7, l in 2..4: True
C. TWO-OFF: minimal on-switching sets of D_g = AND_i A_i AND NOT A_g, n=6, l=3
  d=2: minimal sets 3236 (size>l: 1939); violations: ceil(a/l) 0, union-of-M form 0, 'inside T_i u T_j' 0, count<=L^off 0
  d=3: minimal sets 4013 (size>l: 2956); violations: ceil(a/l) 0, union-of-M form 0, 'inside T_i u T_j' 90, count<=L^off 0
    example (inputs, X mask, set): ([[(0, 1, 3)], [(0, 4, 5)], [(0, 2, 4), (1, 4)]], 4163, [0, 2, 3, 4, 5])
  explicit d=3: A_i = edges 01, 12, 23; X empty; A_g empty (union has 4 > l vertices);
    minimal switching set {0,1,2,3}, size 4 in (l,2l], contained in no T_i u T_j (3 vertices each)
D. D2 exact enumeration, n=6, k=3
  duplicates of one gate x1          S= 1 beta=0.9993 sumP=0.0007 ln(1/b)/(1-max)=0.0007 | small=0.00416 (i)-bound=0.00416 (iii)-bound=0.00416 large=0.00000
     (ii) claims sumP <= ln(1/beta)/(1-max): holds
  duplicates of one gate x5          S= 5 beta=0.9993 sumP=0.0036 ln(1/b)/(1-max)=0.0007 | small=0.00416 (i)-bound=0.02079 (iii)-bound=0.00416 large=0.00000
     (ii) claims sumP <= ln(1/beta)/(1-max): FAILS
  duplicates of one gate x20         S=20 beta=0.9993 sumP=0.0146 ln(1/b)/(1-max)=0.0007 | small=0.00416 (i)-bound=0.08316 (iii)-bound=0.00416 large=0.00000
     (ii) claims sumP <= ln(1/beta)/(1-max): FAILS
  5 mutually edge-disjoint gates     S= 5 beta=0.6240 sumP=0.4500 ln(1/b)/(1-max)=0.5182 | small=0.25005 (i)-bound=0.42000 (iii)-bound=0.48364 large=0.01680
     sumP <= ln(1/beta): True (exact product formula)
  60 random overlapping families: (i) violated 0, (ii) violated 10, statement (iii) violated 0, max small/(iii)-bound = 0.590
  repairs on the same families: sumP <= ln(1/beta) + Delta' (Janson) violated 0; E N_2(C) <= t (1-p)(1-beta)/p (Russo) violated 0
  'large => minimal size > l': gate AND(edge 01, edge 12), l=3, X empty, K={0,1,2}: both inputs off,
    switching set {0,1,2} has size 3 <= l. So 'both inputs off' does not imply size > l.
```

Verdict. R445 (i)-(iii), R446 (i) for triangle gates, R448, R449 (i), R450 (i)(ii): second AI audit: no gap found.
R450 (iii)(iv): second AI audit: gap repaired (valid for d = 2; general d with L^(r(X))). R451 (ii) to (iv): second AI
audit: OPEN GAP (wrong direction of Harris; proved under pairwise edge-disjoint gates or with the Janson term).


## Pass of run 103 (2026-12-07): Sections 270 to 277 (rounds 1409 to 1416)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 270 to 277 as of commit 93dc228 (last author commit touching them). Section 278 (round 1417, R460 OVL) arrived during the run: not audited.

Scope actually checked: every step of Lemmas D3 (R452), SHARE (R453), LEAF (R454), GAMMA (R455), NU and INF (R456), CON83 (i) (R457), EXP (R458), KILL (R459) and the argument of F227, read line by line and rederived by hand; exact enumeration tests below. NOT checked: the Monte Carlo tables (author scripts not re-run; only the 'bound' columns of the tables of Sections 270 and 272 were recomputed by hand for two or three rows), the conjectures C1337 to C1343, F226 beyond its use of Lemma NU, the asymptotic claim rho* = n^(-2+o(1))/p beyond what run 102 checked (pair term).

### Findings by lemma

- D3 (R452). OK for the statements (i) to (iv). MINOR (proof): 'by Harris lambda_h <= ln(1/(1 - P_h))/(1 - m)' is the wrong direction; under read-once the exact product gives it. Sharpening proved: P[f_t on, f'_t switches, all other gates of h off] = rho_(f'_t) P[AND_t on, others off], so the sum over t and the two leaves is <= 2 rho* P[exactly one gate of h on] <= 2 rho* P_h; at the outer level the same with independence, and at the output sum_j P_j <= ln(1/beta) by the exact product. Result: small-only <= 2^A rho* ln(1/beta), no (1 - m) factors. MINOR: (iv) as stated needs (1 - m)^(-A) = n^(o(1)) as well; with the sharpening it does not.
- SHARE (R453). (i), (ii) OK (case t in h_b checked). ERROR (constant) in (iii): 4 rho* nu, not 2 rho* nu; exact counterexample Test 1. GAP in (iii): output step with ln(1/beta) alone is not proved under sharing of h-gates (Janson term Delta_W, which grows with the outer fan-out); no counterexample to the constant-4 statement in Test 4. ERROR in (iv): nu <= 1/(1 - m) false (Test 3); correct nu <= 1 + mu + Delta/mu.
- LEAF (R454). (i), (ii) OK; case split exhaustive given output off in X; identity sum_ell P[ell on] P[partners on both sides] = E[number of shared leaves; AND_j on] OK. Constant: rho* (4 nu + nu_sh). Output step as in SHARE.
- GAMMA (R455). (i) to (iii) OK (conditional Harris verified by hand: f_far independent of the edges of T and of K; sum_T P[E_T] = nu_g P[g sw]). (iv) OK as an argument with witnesses; inherits constant and output step.
- NU (R456). OK. MINOR: 'gates on with constant probability have nu >= 1 + Omega(mu)' false for a single gate; true form given (nu >= 1 - m + mu/2 for gates of probability <= m, from x/(1 - e^(-x)) >= 1 + x/2).
- INF (R456). OK, all four steps.
- CON83 (R457). (i) OK with witnesses listed per gate (multiplicity). (ii) to (vi) are records.
- EXP (R458). OK. Negative association step verified by hand and in Test 7.
- KILL (R459). ERROR in (i): the re-weighted sum is E[C(Piv(X), t)] (t-sets of on singly-pivotal leaves), not E[number of minimal kill sets]; the inequality 'term_t <= rho*^t E[M_t]' fails for AND(a, b), t = 2 (Test 5). (ii) true but not the needed statement. Repair: Piv(X) <= size of every certificate <= W, so term_t <= rho*^t C(W, t)(1 - beta) and adv <= (1 - beta)((1 + rho*)^W - 1). The stated (iii) follows (C(W,t) <= W^t). Test 6.
- F227. Conclusion OK for l <= c k, c < 1. MINOR: the direct bound in the annotation (adv <= sum_ell min(P[ell off], m_ell^2 k^2/n^2)) is a sketch for the leaves of large support, not a complete proof; for l = k - 1, k = ln n the bound does not tend to 0.

### Tests

Command: python3 audits/scripts/audit_r1409_r1416_small_exp_kill.py (about 20 s). Output:

```
Test 1: C = AND(AND(e1,e2),AND(e3,e4)), disjoint edges, n = 8 (graph model, exact)
  k=3 p=0.3 small-only=0.008100  SHARE(iii) 2 rho nu ln(1/beta)/(1-m)=0.004469 (ratio 1.81)  4 rho ln(1/beta)=0.008133 (ratio 0.996)
  k=4 p=0.2 small-only=0.005486  SHARE(iii) 2 rho nu ln(1/beta)/(1-m)=0.002859 (ratio 1.92)  4 rho ln(1/beta)=0.005490 (ratio 0.999)
  k=5 p=0.5 small-only=0.089286  SHARE(iii) 2 rho nu ln(1/beta)/(1-m)=0.061465 (ratio 1.45)  4 rho ln(1/beta)=0.092198 (ratio 0.968)
Test 2: read-once depth 3, random q, r: small-only against 4 rho* ln(1/beta) and the stated bound
  max over 60 formulas of small-only / (4 rho* ln(1/beta)) = 0.4061 (must be <= 1)
Test 3: read-once h = OR of T independent gates of probability m: nu = T m/(1-(1-m)^T) against 1/(1-m)
  T=3 m=0.50 nu=1.714  1/(1-m)=2.000  1+mu=2.500
  T=10 m=0.30 nu=3.087  1/(1-m)=1.429  1+mu=4.000
  T=30 m=0.10 nu=3.133  1/(1-m)=1.111  1+mu=4.000
  T=100 m=0.05 nu=5.030  1/(1-m)=1.053  1+mu=6.000
Test 4: shared depth 3 (4 inner gates on 8 leaves, 3 h-gates of 2 inner gates, 3 outer gates): statement with constant 4
  max over 150 circuits of small-only / (4 rho* nu ln(1/beta)/(1-m)) = 0.2186
Test 5: KILL (i). lhs_t = sum_A P[A minimal jointly pivotal] prod q/(1-q);  piv_t = E[C(#on pivotal leaves, t)];  kill_t = E[# minimal kill sets of size t]
  AND(a,b), q=(0.3,0.6): lhs_2=0.1800 piv_2=0.1800 kill_2=0.0000   (lhs_1=0.3600 piv_1=0.3600 kill_1=0.3600)
  OR(a,b),  q=(0.3,0.6): lhs_2=0.0000 piv_2=0.0000 kill_2=0.1800
  200 random read-once formulas (3 to 7 leaves): lhs != piv in 0; lhs != kill in 200; lhs_t > kill_t (the inequality used in KILL (i)) in 110; #pivotal > smallest certificate in 0
Test 6: adv <= sum_t (EXP terms) <= (1-beta)((1+rho*)^W - 1), abstract model, random formulas
  violations: 0 of 100; max adv/bound = 0.534
Test 7: two leaves = OR of the 3 edges of vertex-disjoint triangles sets {0,1,2}, {3,4,5}, n = 8: P[both off, both switch] against P[both off] r_1 r_2
  k=3 p=0.3  P[both off, both switch]=0.00000  P[both off] r1 r2=0.00960  ok=True
  k=4 p=0.3  P[both off, both switch]=0.01513  P[both off] r1 r2=0.02941  ok=True
  k=5 p=0.5  P[both off, both switch]=0.00670  P[both off] r1 r2=0.00797  ok=True
  k=6 p=0.2  P[both off, both switch]=0.20597  P[both off] r1 r2=0.20898  ok=True
```

Models: Test 1 and Test 7 are exact in the graph model (G(n,p) on the listed edges, uniform k-set K). Tests 2, 4, 5, 6 use the abstract leaf model (independent leaves, independent switches), which is what the proofs use for disjoint supports apart from the common K; a violation there would be a counterexample to the proof, not necessarily to a graph statement.

### Verdict

second AI audit: gap repaired for R459 (KILL) (i); second AI audit: OPEN GAP for the output step of R453 (iii), R454 (iii), R455 (iv) under sharing (ln(1/beta) must read ln(1/beta) + Delta_W/2, and the constants must read 4 nu, 4 nu + nu_sh); second AI audit: no gap found for R452 (statements), R455 (i)-(iii), R456, R457 (i), R458.

A later pass should look at: Section 278 (R460 OVL: which correlation factor replaces negative association, and whether KILL is quoted with kill sets or with pivotal leaves); a graph-model exact test of SHARE with real shared h-gates; whether later rounds bound W for approximator layers.

## Pass of run 104 (2026-12-08): Sections 278 to 280 (rounds 1417 to 1419)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 278 (OVL, R460, C1344), 279 (CERT, R461), 280 (EXACT, R462) as of commit b67d0f3, read together with the author's corrections in Section 285 (R467 (i)).

Scope actually checked: every step of OVL (i) to (iv), CERT (i) to (iv), EXACT (i) to (iv), rederived by hand; conjecture C1344 (a) tested exactly. NOT checked: the author scripts r1417, r1418, r1419 (not re-run; five rows of the table of Section 278 recomputed exactly, P[no k-clique] re-sampled at three sizes of r1418); C1345, C1346; Sections 281 to 285 (R463 to R467).

### Findings by lemma

- OVL (R460) (i). OK: union bound over tuples of candidate sets; P[union inside K] = [k]_v/[n]_v. The description 'ell switches iff K contains some M_ell(T)' is correct (a missing edge is added iff both endpoints are in K).
- OVL (ii). OK with a precision: sigma_ell(X) = E[number of candidates inside K | X], so sigma_ell(X) = nu_ell(X) P[ell sw | X]; the product over ell in A must be averaged over X, which is legitimate because the leaves are independent in X; nu_ell is then E[sigma_ell]/P[ell sw]. MINOR: 'R <= (n/(k - |A| l))^o' is void for |A| l >= k. Proved instead: R <= ((n - l + 1)/(k - l + 1))^o for 2 <= a_i <= l <= k. Proof: list the vertices leaf by leaf; the v first occurrences receive in the product of the single-leaf weights factors (k - j)/(n - j) with indices forming a union of initial segments, whose m-th smallest index is at most m - 1, so their product is at least [k]_v/[n]_v; the o repeated occurrences contribute factors (k - j)/(n - j) >= (k - l + 1)/(n - l + 1), j <= l - 1. Test A: 40000 random tuples, max ratio 0.99.
- OVL (iii), in the corrected form of R467 (i). OK: P[A minimal jointly pivotal, all of A switch] = P[leaves outside A make A minimal jointly pivotal] P[A off] P[all switch | A off] = P[A m.j.p.] gamma_A prod r_ell, exact under edge-disjoint supports; re-weighting and |Piv(X)| <= W as in run 103.
- OVL (iv). OK (a_i >= 2, v <= k).
- C1344 (a). FALSE with an absolute constant (conjecture; counterexample is inside the hypotheses of OVL). Star of t leaves through one vertex w: gamma_A about (n/k)^(t-1) c^t. Test B (exact enumeration of the leaf, exact hypergeometric law of K): gamma_A^(1/t) = 7.4, 14.9, 19.4 (n = 1000, k = 7, t = 2, 3, 4), 58, 499, 933 (n = 10^5, k = 12, t = 2, 4, 6), 1.3e4, 5.9e4 (n = 10^7, k = 16, t = 4, 8). The author's Monte Carlo values at one shared vertex agree with the exact ones (1.15 / 1.13, 1.06 / 1.01, 1.48 / 1.44, 0.87 / 0.90, 2.72 / 1.95 with 6 events); disjoint rows: 0.19 / 0.25, 0.40 / 0.25 (25 events, about two standard errors), 0.42 / 0.38.
- CERT (R461) (i), (ii). OK. MINOR: 'about 1 - e^(-1)' for the advantage: it is P[no k-clique in X], limit e^(-1) at mu = 1 in the Poisson regime, 0.58 to 0.66 at the simulated sizes (test C).
- CERT (iii). GAP, not repaired: R460 (iii) is applied outside its hypothesis (leaves sharing edges) and with the conjectural C1344 (a), itself false with absolute C. Nothing beyond the trivial split by t is proved. I did not find a counterexample to the inequality with C allowed to be of order n/k; I did not try long.
- CERT (iv). First sentence OK; last sentence ('large W is not how detectors work either') contradicted by the cover detector (exact, t = 1).
- EXACT (R462) (i). OK in substance; false sentence 'E(A) lies inside E(K)' (only E(A) minus E(X) does), not needed.
- EXACT (ii). OK (V is not a clique of X because C(X) = 0, so |V cap K| >= 2; counts and probabilities correct).
- EXACT (iii). ERROR: 'the overlap terms are smaller' is false; j = 2 term about k^4/(2 n^2 p). Test D gives the exponents; test E the Monte Carlo confirmation on the cover detector (0.0275 against 2.3e-4). Correct conclusion: n^(-2+o(1)) p^(-1). The V = K estimate n^(-k + O(log log n)) itself is correct. Consequences not followed in this pass: R466 (a) quotes the false exponent; C1346 (a) and R463 treat the small-t channel of approximators (not affected by this error as far as read, since they bound it by the approximator's advantage), to be checked in the next pass.
- EXACT (iv). OK.

### Tests

Command: `python3 audits/scripts/audit_r1417_r1419_ovl_cert_exact.py` (5 s). Output:

```
A: 40000 tuples; max R / ((n-l+1)/(k-l+1))^o = 0.9905 (must be <= 1); author bound (n/(k-tl))^o applicable in 15294, violated in 0
B: exact gamma_A, t leaves sharing exactly one vertex (pairwise edge-disjoint), l = 3
   n k m t  p      P[sw&off]  gamma_A   gamma^(1/t)  (2/m)(n/k)
   24 5 4 2  0.3445 3.494e-02  1.132  1.064  2.4
   32 5 5 2  0.2948 3.186e-02  1.008  1.004  2.56
   32 6 4 2  0.4007 2.992e-02  1.44  1.2  2.667
   24 5 4 3  0.3445 3.494e-02  0.8954  0.9638  2.4
   32 6 4 3  0.4007 2.992e-02  1.954  1.25  2.667
   1000 7 3 2  0.1502 2.617e-06  54.72  7.397  95.24
   1000 7 3 3  0.1502 2.617e-06  3293  14.88  95.24
   1000 7 3 4  0.1502 2.617e-06  1.42e+05  19.41  95.24
   1000 7 4 3  0.1502 9.916e-06  1396  11.18  71.43
   100000 12 3 2  0.1669 9.201e-10  3371  58.06  5556
   100000 12 3 4  0.1669 9.201e-10  6.187e+10  498.7  5556
   100000 12 3 6  0.1669 9.201e-10  6.613e+17  933.4  5556
   100000 12 4 4  0.1669 3.450e-09  1.958e+10  374.1  4167
   10000000 16 3 4  0.1505 1.386e-13  3.121e+16  1.329e+04  4.167e+05
   10000000 16 3 8  0.1505 1.386e-13  1.471e+38  5.902e+04  4.167e+05
   disjoint: n=24 k=5 m=4 t=2: P[sw&off]=0.0349 joint=0.00031 gamma=0.252
   disjoint: n=32 k=5 m=5 t=2: P[sw&off]=0.0319 joint=0.00025 gamma=0.247
   disjoint: n=32 k=6 m=4 t=2: P[sw&off]=0.0299 joint=0.00034 gamma=0.384
C: n=16 k=5 p=0.432: P[no k-clique in X] = 0.624 (= adv of the trivial detector); e^-1 = 0.368, 1 - e^-1 = 0.632
C: n=24 k=5 p=0.344: P[no k-clique in X] = 0.582 (= adv of the trivial detector); e^-1 = 0.368, 1 - e^-1 = 0.632
C: n=24 k=6 p=0.455: P[no k-clique in X] = 0.664 (= adv of the trivial detector); e^-1 = 0.368, 1 - e^-1 = 0.632
D: terms of EXACT (ii), l = 3, t0 = floor(k/2), threshold p; exponents log_n(term)
   n=22026 k=10 p=0.1516: j=2: -0.98, j=3: -1.30, j=4: -1.48, j=5: -1.53, j=6: -1.44, j=7: -1.47, j=8: -1.83, j=9: -2.42, j=10: -3.24
      V = K term exponent -3.24; largest overlap term j=2 exponent -0.98
   n=1202604 k=14 p=0.1530: j=2: -1.17, j=3: -1.63, j=4: -1.98, j=5: -2.23, j=6: -2.38, j=7: -2.41, j=8: -2.49, j=9: -2.81, j=10: -3.29, j=11: -3.88, j=12: -4.57, j=13: -5.36, j=14: -6.28
      V = K term exponent -6.28; largest overlap term j=2 exponent -1.17
   n=485165195 k=20 p=0.1522: j=2: -1.35, j=3: -1.92, j=4: -2.43, j=5: -2.85, j=6: -3.20, j=7: -3.47, j=8: -3.66, j=9: -3.81, j=10: -4.11, j=11: -4.55, j=12: -5.08, j=13: -5.69, j=14: -6.34, j=15: -7.04, j=16: -7.79, j=17: -8.58, j=18: -9.42, j=19: -10.31, j=20: -11.29
      V = K term exponent -11.29; largest overlap term j=2 exponent -1.35
E: cover detector, n=100 k=5 p=0.1631, 6000 samples: P[C(X)=0] = 0.443; P[C(X)=0 and a t = 1 switch through a k-set V with one X-missing edge, lying in K] = 0.0275 (165 events)
   V = K term of EXACT (ii) at t0 = 1: P[Bin(10, 1-p) <= 3] = 2.32e-04; first-moment j = 2 term: 0.1128
```

Models: A exact arithmetic on falling factorials; B exact (enumeration of all graphs on the support, exact law of K cap supports); C, E Monte Carlo (seed fixed); D exact evaluation of the terms of EXACT (ii) with C(n-k, k-j) in place of the author's C(n, k-j).

### Verdict

R462 (iii): ERROR, second AI audit: gap repaired in the polynomial form n^(-2+o(1)) p^(-1). R461 (iii): second AI audit: OPEN GAP. C1344 (a): false with absolute C. R460, R461 (i)-(ii), R462 (i), (ii), (iv): second AI audit: no gap found.

A later pass should look at: Sections 281 to 285 (R463 FP: is the bound (1 + Delta/mu) mu rho(l) used with the right exponent; R464 RZ: the three-part split and the use of repaired R450; R465 PATH; R466 (a), which quotes the false n^(-k) exponent, and whether the hypothesis 'local false positives at most adv/4' survives a small-t channel of size n^(-2+o(1)); R467 (ii), which lists R461 as free of support hypotheses); a lower-bound proof (second moment) of the n^(-2+o(1)) rate for the cover detector, here only Monte Carlo.

Addendum to the pass of run 104: Section 281 (FP, R463), lighter scope. (i) OK (one-line monotonicity; holds for switching l-sets not inside K as well). (ii) NOT rederived: it quotes PIV (R437) and MIX (R439), audited in earlier passes; one table row recomputed by hand (64 bits, k = 44, l = 11: pair term C(11,2) [44]_2/[2^64]_2 / p, log10 = -32.68, as stated). (iv) MINOR: second-moment bound must read mu/(1 + mu + Delta/mu). C1347 not audited. Verdict for R463: second AI audit: no gap found in (i); (ii) to (iv) not fully audited.


## Pass of run 105 (2026-12-08): Sections 282 to 285 (rounds 1421 to 1424)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 0293f65 (last commit touching the file at audit time), Sections 282 (RZ, R464, F228, C1348), 283 (PATH, R465, F229), 284 (F230, C1349, SMALLC R466), 285 (CON84, R467), read completely. Also read for the interface: Section 268 (TWO-OFF, R450, with the repair of run 102), Section 281 (FP), Section 286 and the first part of 287 (only to see how the results are quoted; not audited). Not done: the Monte Carlo tables of Sections 283 and 284 were not re-run (author scripts r1422_path.py, r1423_nearexact.py not read); R463 (ii) was again not rederived.

### Findings by lemma

- RZ (i) (negative errors only at AND gates, positive only at OR gates): OK for the Setting as written (AND = unions of size <= l without plucking, OR = union then plucking). Remark: D_g includes kept unions.
- RZ (ii) (adv(C) <= adv(C~) + sum_AND P[D_g(Y)] + sum_g P[delta^+_g(X)]): OK. Rederived: C(X) = 0, C(Y) = 1 splits into C~(Y) = 0 (then a negative error at Y by induction), C~(Y) = 1 and C~(X) = 0 (adv(C~)), C~(X) = 1 and C(X) = 0 (a positive error at X). Brute force: 0 violations.
- RZ (iii): GAP, repaired. The capacity bound kappa_large <= L^2 [k]_(l+1)/[n]_(l+1) (repaired R450, fan-in 2) needs both input approximators to have at most L terms. The Setting plucks only at OR gates; an AND output has up to L^2 terms, and chains of AND gates give L^(2^j). Brute force shows AND outputs above L. Repair: pluck after every AND gate (or insert a one-input OR gate after it). AND gates then also make positive errors.
- RZ (iv): MINOR. Erdős-Rado applied to sets of size exactly l; terms have size <= l. L <= 2 (P-1)^l l!.
- Table of Section 282: all six rows reproduced (log2 L, log2 kappa_large, exponent of n).
- 'The Razborov part alone gives n^(0.44 k)' and its use in C1348, C1349, R467 and later 'Bearing' paragraphs: OPEN GAP. The table drops sum_g P[delta^+_g(X)]. Exact positive error of one plucking step with core Z and petals T_i under G(n,p): p^C(|Z|,2) prod_i (1 - p^(C(|T_i|,2) - C(|Z|,2))) (the petal completions are independent given the core clique because their new edges are disjoint; verified by enumeration). Erdős-Rado does not control |Z|. For |Z| <= 1, petals of size l = k/2, P <= k: error >= 1 - P p^C(l,2) = 1 - 10^(-192) at 64 bits. Requiring that step to err with probability at most 1/e forces P >= p^(-C(l,2)); with L = P^l l! the negative part L^2 [k]_(l+1)/[n]_(l+1) is below 1 only for l = O(sqrt(k)); best exponents n^2.78 (64 bits, l = 3), n^4.72 (256, l = 6), n^8.45 (1024, l = 11), n^15.76 (4096, l = 22), i.e. 0.30 to 0.42 times sqrt(k); at l = k/2 the bound is vacuous (n^-423 at 64 bits). What is missing for n^(Omega(k)): a plucking rule whose positive error under G(n,p) is small together with a term bound L with L^2 << (n/k)^(l+1) at l of order k, i.e. a robust-sunflower lemma for the planted law (C1329 type). This is the known difficulty of the average-case clique bound; it is not addressed in Sections 282 to 292. Caveat of the auditor's computation: it prices one worst-case step (core of at most one vertex) and uses the classical Erdős-Rado bound; a cleverer choice of which sunflower to pluck is not excluded, but is not in the file.
- F228: consistent with (iii); no claim to check beyond it.
- PATH (i): MINOR. 'so C~ is off on X + clique(M)' is false in general (the approximator of g is off, not that of the output); the conclusion used (no implication to C~ = 1, FP not applicable) stands. Brute force: graphs with D_g = 1 and C~ = 1 exist in about two thirds of random circuits.
- PATH (ii): descriptive ('of order' not derived); nothing depends on it. PATH (iii): OK (first moment); the statement on conditioning is a remark.
- F229, F230, C1349: computational records and a conjecture; tables not re-run. C1349's consequence 'n^(0.44 k - o(k))' inherits the OPEN GAP above.
- SMALLC (R466): inequality OK (case split on whether X + E(A) contains a k-clique; in the first case the X-missing edges of that k-set lie in E(A) minus E(X), inside E(K), at most t0 C(l,2) of them). MINOR: 'A inside K' should be 'leaves whose X-missing edges lie in E(K)'; first-term exponent already corrected by Section 287.
- CON84 (R467): record; (iii) annotated.

### Tests

Command: python3 audits/scripts/audit_r1421_r1424_rz_path_smallc.py (about 20 s). Output:

```
A. all graphs on 5 vertices; random circuits, 6 leaves, 12 gates
   l=3 L=3 P=2: violations of RZ (i)/(ii): 0; {'gates': 3600, 'plucks': 61, 'plucks_core_le1': 42, 'and_terms_max': 5, 'and_over_L': 3, 'no_sunflower': 0, 'neg_error_with_Capprox_on': 189, 'approx_constant_one': 9}
   l=3 L=4 P=3: violations of RZ (i)/(ii): 0; {'gates': 3600, 'plucks': 2, 'plucks_core_le1': 0, 'and_terms_max': 6, 'and_over_L': 2, 'no_sunflower': 4, 'neg_error_with_Capprox_on': 200, 'approx_constant_one': 0}
   l=3 L=6 P=3: violations of RZ (i)/(ii): 0; {'gates': 3600, 'plucks': 0, 'plucks_core_le1': 0, 'and_terms_max': 4, 'and_over_L': 0, 'no_sunflower': 0, 'neg_error_with_Capprox_on': 186, 'approx_constant_one': 0}
   l=4 L=5 P=3: violations of RZ (i)/(ii): 0; {'gates': 3600, 'plucks': 3, 'plucks_core_le1': 2, 'and_terms_max': 5, 'and_over_L': 0, 'no_sunflower': 1, 'neg_error_with_Capprox_on': 222, 'approx_constant_one': 0}
B. exact positive error of one plucking step (enumeration of the edges involved) against
   p^C(z,2) * prod_i (1 - p^(e_i)), e_i = C(|T_i|,2) - C(z,2)
   petals [{0, 1, 2}, {0, 3, 4}, {0, 5, 6}] core {0} p=0.14: enumeration 0.991791 formula 0.991791
   petals [{0, 1, 2}, {0, 3, 4}, {0, 5, 6}] core {0} p=0.40: enumeration 0.820026 formula 0.820026
   petals [{0, 1, 2}, {0, 1, 3}, {0, 1, 4}] core {0, 1} p=0.14: enumeration 0.131928 formula 0.131928
   petals [{0, 1, 2}, {0, 1, 3}, {0, 1, 4}] core {0, 1} p=0.40: enumeration 0.237082 formula 0.237082
   petals [{0, 1, 2}, {3, 4, 5}] core {} p=0.14: enumeration 0.994520 formula 0.994520
   petals [{0, 1, 2}, {3, 4, 5}] core {} p=0.40: enumeration 0.876096 formula 0.876096
   petals [{0, 1, 2, 3}, {0, 1, 2, 4}, {0, 1, 2, 5}] core {0, 1, 2} p=0.14: enumeration 0.002721 formula 0.002721
   petals [{0, 1, 2, 3}, {0, 1, 2, 4}, {0, 1, 2, 5}] core {0, 1, 2} p=0.40: enumeration 0.052482 formula 0.052482
C. Section 282 table (log2 L, log2 kappa_large, exponent of n) and the positive error of ONE
   plucking step with a core of at most one vertex and P petals of size l: (1 - p^C(l,2))^P
   bits 64 k 44 l 22 P 2: log2 L 69.9 log2 kappa -1216.8 S >= n^19.0 ; p=0.1450 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-193
   bits 64 k 44 l 22 P 44: log2 L 189.3 log2 kappa -978.1 S >= n^15.3 ; p=0.1450 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-192
   bits 256 k 177 l 88 P 2: log2 L 446.0 log2 kappa -21266.5 S >= n^83.1 ; p=0.1396 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-3273
   bits 256 k 177 l 88 P 177: log2 L 1102.5 log2 kappa -19953.6 S >= n^77.9 ; p=0.1396 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-3271
   bits 1024 k 710 l 355 P 2: log2 L 2500.8 log2 kappa -356328.0 S >= n^348.0 ; p=0.1372 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-54209
   bits 1024 k 710 l 355 P 710: log2 L 5862.6 log2 kappa -349604.6 S >= n^341.4 ; p=0.1372 ; 1 - (positive error of one such pluck) <= P p^C(l,2) = 10^-54206
   Same bound with P = p^(-C(l,2)) (one such pluck then has positive error about 1/e; a smaller
   error needs a larger P), L = P^l l!, S >= 1/(2 L^2 [k]_(l+1)/[n]_(l+1)), best l:
   bits 64 k 44: best l = 3 gives S >= n^2.78 (sqrt(k) = 6.6); l = 2,3,4,5,6: 2.52 2.78 2.33 0.91 -1.73; l = k/2 = 22 gives n^-423 (vacuous)
   bits 256 k 177: best l = 6 gives S >= n^4.72 (sqrt(k) = 13.3); l = 2,3,4,5,6: 2.86 3.66 4.28 4.66 4.72; l = k/2 = 88 gives n^-7392 (vacuous)
   bits 1024 k 710: best l = 11 gives S >= n^8.45 (sqrt(k) = 26.6); l = 2,3,4,5,6: 2.96 3.91 4.81 5.65 6.41; l = k/2 = 355 gives n^-124511 (vacuous)
   bits 4096 k 2839: best l = 22 gives S >= n^15.76 (sqrt(k) = 53.3); l = 2,3,4,5,6: 2.99 3.97 4.95 5.91 6.85; l = k/2 = 1419 gives n^-2005804 (vacuous)
```

Models: A exact (truth tables over all 1024 graphs on 5 vertices); B exact enumeration; C log-space floats with ln [n]_a = a ln n.

### Verdict

R464 (i), (ii), R465 (iii), R466 inequality: second AI audit: no gap found. R464 (iii): second AI audit: gap repaired (pluck after AND gates). The figure n^(0.44 k) for the Razborov part: second AI audit: OPEN GAP (positive plucking errors unpriced; n^(Theta(sqrt(k))) with the classical plucking).

A later pass should look at: Sections 286 to 292 (R468 CHAIN1: rederive (ii)-(iii), in particular 'small iff some vertex of W is uncovered' and the X-side case; R469 to R474; whether any of them uses kappa_large with l of order k), and whether the research session replaces the Erdős-Rado plucking by a robust-sunflower statement.


## Audit pass 2026-12-08 (run 106): Sections 286 to 288 (rounds 1425 to 1427: R468 CHAIN1, R469 TREE, R470 UNC, F231, C1350)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 286 to 288 as of commit f02e1f8 (last commit touching the file before this pass). Read completely, line by line. Not re-run: the Monte Carlo table of Section 286 (author's script), Part (0) of Section 287 (a record of audit run 104; checked only for consistency with that run). Scripts of experiments/s41 were read but not imported: all numbers below come from an independent implementation.

### Findings

Section 286, Lemma CHAIN1 (R468).
- (i) OK. Lexicographic triangles 012, 013, ... grow the prefix union by one vertex, so |W| = L2 + 1 exactly (L2 >= 3); earlier gates keep U_j, a clique of Y, so D = 0 there; later gates have an empty input approximator. The tree evaluator finds exactly one erring gate at Y in all cases tried.
- (ii) OK. D is monotone here (own approximator empty), the minimal switching set is unique (vertices covered by the X-missing edges of H), large iff it is all of W; the inclusion-exclusion over uncovered sets is correct. Confirmed by enumeration of all X-patterns inside K with an exhaustive search for the minimal planted set (k = 5, L2 = 3, 4; k = 6, L2 = 5; four digits).
- (iii) OK. Degrees: w has degree 2, vertices 0 and 1 degree L2, the others L2 - 1. Union bound sum_v p^deg = 0.0196 at L2 = 22, p = 0.14; exact P[large] = 0.9802 to 0.9804 for k = 12..44. Threshold p (mu = 1): 0.1450, 0.1396, 0.1368 at 64, 256, 1024 bits, consistent with '0.135 to 0.145'.
- (iv) MINOR (missing conditioning; false unconditionally), repaired by annotation. The j = 0 term of the sum is the expected number of k-cliques of X (about mu = 1), so unconditionally the canonical V differs from K with constant probability. Conditional on X having no k-clique (true on switches of exact detectors and in the Monte Carlo), other k-cliques of Y share >= 2 vertices with K and Harris gives the bound sum_(j >= 2) = 7.1e-16, 6.7e-72, 2.7e-301 (dominated by j = k - 1).
- 'Consequence for C1349': follows for the chain once (iv) is read conditionally.

Section 287, Lemma TREE (R469).
- Table: OK, all 13 rows reproduced to three digits by an independent tree evaluator (own minimal-switching search by increasing size; balanced pairing convention taken from the text of Section 284 / the author's script, the only shared convention).
- In these trees every approximator has at most one term, so D is monotone on erring gates and 'minimal switching set' is well defined. Checked in the evaluator (gates with D(Y) = 1 only).
- MINOR, annotated: 'which multiplies small probabilities' is a heuristic; the events are increasing, hence positively correlated, P[all small] >= product.

Section 288, Lemma UNC (R470), F231, C1350.
- (i) OK (union bound; includes the X-side event, harmless). (ii) OK (events on disjoint edge sets). (iii) qualitative, OK.
- Table: OK, six rows reproduced to three digits.
- ERROR (estimate), repaired by annotation: 'P[no such pair] is about exp(-C(L2,2) p^3)'. The section's own table contradicts it (k = 6, L2 = 5, p = 0.43: table 0.245, formula 0.45). Exact: P[large] = [(1-p)^L2 + L2 p (1-p)^(L2-1)] * P[no vertex of G(L2, p) has full degree]; proof: for the pair (a, b), w is covered iff aw or bw is missing, so all pairs cover w iff w has at most one X-neighbour in U; a vertex c of U is covered for a pair avoiding c only by a missing edge inside U (such a pair exists for L2 >= 3, also when w has one neighbour). Matches the enumeration to four digits in all 12 cells. Values: 0.151 (k = 44), 2.9e-5 (k = 177), 1.1e-21 (k = 710) against the text's 0.49, 3.4e-5, 6.8e-71. Conclusion 'share tends to 0' unchanged.
- F231, MINOR, annotated: 'expected number >> 1, so P[C(X) = 1] -> 1' needs more than a first moment; direct greedy argument supplied (an edge with k - 2 common neighbours of larger label).
- C1350: conjecture, not audited.

### Tests

Command: `python3 audits/scripts/audit_r1425_r1427_chain_trees_unc.py` (18 s). Output:

```
A. CHAIN1 (ii)-(iii): closed form vs enumeration of the tree
 chain k 5 L2 3 erring gates at Y: 1 enum large [0.6127, 0.7479, 0.8721, 0.9571] closed [0.6127, 0.7479, 0.8721, 0.9571]
 chain k 5 L2 4 erring gates at Y: 1 enum large [0.6698, 0.8046, 0.9126, 0.9744] closed [0.6698, 0.8046, 0.9126, 0.9744]
 chain k 6 L2 5 erring gates at Y: 1 enum large [0.7243, 0.8449, 0.932, 0.9792] closed [0.7243, 0.8449, 0.932, 0.9792]
 table rows of 286: (5,3,.43) 0.613 (5,3,.20) 0.911 (5,4,.34) 0.805 (6,5,.34) 0.845 (6,5,.135) 0.981 (44,22,.14) 0.9804
 k = 12..44, L2 = k/2, p = 0.14: [0.9802, 0.9804, 0.9804, 0.9804, 0.9804]
 1 - p^2 at p = 0.14: 0.9804  union bound sum_v p^deg (L2 = 22): 0.019600000000000027
B. threshold p (mu = 1) and extra k-cliques of Y sharing j vertices with K, k = ln n
 bits 64 k 44 p 0.145 1-p^2 0.979 | j=0 term 1.0 j=1 1.05e-16 | sum j>=2: 7.102e-16 (log_n -0.79) largest j>=2: [(43, '7.1e-16'), (42, '8.5e-31')]
 bits 256 k 177 p 0.1396 1-p^2 0.9805 | j=0 term 1.0 j=1 2.71e-73 | sum j>=2: 6.743e-72 (log_n -0.92) largest j>=2: [(176, '6.7e-72'), (175, '8.1e-143')]
 bits 1024 k 709 p 0.1368 1-p^2 0.9813 | j=0 term 1.0 j=1 2.80e-303 | sum j>=2: 2.715e-301 (log_n -0.98) largest j>=2: [(708, '2.7e-301'), (707, '0.0e+00')]
C. TREE table (Section 287), independent enumeration
  chain 5 3 [0.613, 0.748, 0.872, 0.957] erring gates at Y: 1
  chain 5 4 [0.67, 0.805, 0.913, 0.974] erring gates at Y: 1
  chain 6 5 [0.724, 0.845, 0.932, 0.979] erring gates at Y: 1
  balanced 5 3 [0.946, 0.983, 0.997, 1.0] erring gates at Y: 5
  balanced 5 4 [0.815, 0.917, 0.977, 0.997] erring gates at Y: 2
  balanced 6 3 [0.991, 0.998, 1.0, 1.0] erring gates at Y: 10
  balanced 6 4 [0.985, 0.998, 1.0, 1.0] erring gates at Y: 4
  balanced 6 5 [0.84, 0.937, 0.986, 0.999] erring gates at Y: 2
  drop3 5 3 [0.928, 0.972, 0.993, 0.999] erring gates at Y: 3
  drop3 5 4 [0.852, 0.938, 0.984, 0.998] erring gates at Y: 1
  drop3 6 3 [0.971, 0.991, 0.998, 1.0] erring gates at Y: 9
  drop3 6 4 [0.955, 0.986, 0.998, 1.0] erring gates at Y: 3
  drop3 6 5 [0.919, 0.974, 0.995, 1.0] erring gates at Y: 1
D. UNC / OR-chain (Section 288)
  OR-chain k 5 L2 3 enum (uncond.) [0.3652, 0.5355, 0.7308, 0.8962] cond. [0.365, 0.536, 0.731, 0.896]
     auditor closed form P[Bin(L2,p)<=1]*P[no full vertex] [0.3652, 0.5355, 0.7308, 0.8962] | text exp(-C(L2,2)p^3) [0.7878, 0.8888, 0.9594, 0.9918]
  OR-chain k 5 L2 4 enum (uncond.) [0.3186, 0.5026, 0.7165, 0.8936] cond. [0.319, 0.503, 0.716, 0.894]
     auditor closed form P[Bin(L2,p)<=1]*P[no full vertex] [0.3186, 0.5026, 0.7165, 0.8936] | text exp(-C(L2,2)p^3) [0.6206, 0.7899, 0.9204, 0.9837]
  OR-chain k 6 L2 5 enum (uncond.) [0.2447, 0.42, 0.6433, 0.8517] cond. [0.245, 0.42, 0.643, 0.852]
     auditor closed form P[Bin(L2,p)<=1]*P[no full vertex] [0.2447, 0.42, 0.6433, 0.8517] | text exp(-C(L2,2)p^3) [0.4515, 0.675, 0.8709, 0.9729]
  k 44 L2 22 p 0.145 closed form 1.507e-01 text 4.945e-01
  k 177 L2 88 p 0.139 closed form 2.899e-05 text 3.429e-05
  k 710 L2 355 p 0.137 closed form 1.103e-21 text 6.771e-71
```

Models: A, C, D exact (all X-patterns inside K, weights p^c (1-p)^(E-c)); B log-space floats with ln C(n, k) = k ln n - ln k!.

### Verdict

R468 (i) to (iii), R469 table, R470 (i), (ii): second AI audit: no gap found. R468 (iv): second AI audit: gap repaired (conditioning on X clique-free). R470 OR-chain asymptotics: ERROR in the estimate, second AI audit: gap repaired (exact formula); conclusions unchanged.

A later pass should look at: Sections 289 to 292 (R471 DENSE: the count p^(-d); R472 SHAPE: Janson direction and 'R_F >= n^(-o(1)) only for K_k minus O(1) edges'; R473 CORE numbers; R474 ONE: 'every certificate tree has a first discarded union' and the constant 1 - 3p^2 for leaves of size >= 3, compare with the chain value 1 - p^2 where the low-degree vertex has degree 2); whether R474 or R477 quote the OR-chain rate exp(-C(L2,2) p^3).


## Audit pass 2026-12-08 (run 107): Sections 289 to 292 (rounds 1428 to 1431: R471 DENSE, R472 SHAPE, R473 CORE, R474 ONE, F232, C1351 to C1354)

Audited text: Sections 289 to 292 as of commit 0293f65 (round 1431); HEAD at audit time 82e4d7c. Read completely, line by
line. Not re-run: the author scripts experiments/s41/r1428 to r1431 (only read: r1429 for the copy counts, r1428 for the
simulated density); the exact share columns of the table of Section 289 are NOT reproduced. Conjectures C1351 to C1354
were read as statements only.

### Findings

Section 289, Lemma DENSE (R471).
- First moment: OK. P[f_V(X) = 1] >= p^|F| for one certificate F inside V with |F| <= C(k,2) - d; summing over V gives
  C(n,k) p^(C(k,2) - d) = p^(-d) at threshold. d = (k-2)(k-3)/2 for the smallest certificate 2k - 3 (a 2-tree: each
  v_j, j >= 3, needs two edges to earlier vertices). For r >= 3 a pair (a, b) need not be an edge already used, so some
  minimal certificates have up to 3k - 6 edges; 'every minimal certificate has at most C(k,2) - d edges' then fails
  with this d, but the bound needs one certificate only. MINOR.
- MINOR (numbers): 'about 10^3 at k = 5 and 10^5 at k = 6 for the simulated p' is false for the simulated p (threshold
  p at n = 24, 32: 0.344, 0.295, 0.455, 0.401): p^(-d) = 24.5, 39.0, 112.6, 241.5. The quoted values are those of
  p = 0.14 (364, 1.3e5). Independent Monte Carlo, r = 2, n = 24, k = 5, 60 samples: P[C(X) = 1] = 1.00, mean count
  24.8 (first moment 24.5).
- Second moment: stated, not proved (the author says so). Part (1): with the corrected second moment (below) or Janson,
  'd = O(log(1/beta))' is a valid, weak consequence for detectors that omit d edges on EVERY k-set; a sparse subfamily
  of k-sets with omitted edges is outside the lemma. C1351 is a conjecture.

Section 290, Lemma SHAPE (R472).
- (i) OK: X inside Y, so C(Y) = 1, C(X) = 0 gives a minimal certificate in Y not in X; P[F in Y] - P[F in X] =
  p^|F| R_F exactly; formula over S and the bound [k]_|S|/[n]_|S| correct.
- (ii) OK: Janson for principal up-sets, exp(-mu + Delta/2) with Delta over ordered dependent pairs.
  Brute force (n = 5, k = 3, 300 random monotone DNFs, p in {0.2, 0.35, 0.5}): (i) and (ii) hold in every case.
- (iii) table: R column reproduced for K_k minus 1, minus 3, K_(k-1), K_(k/2), pendant (mu). MINOR: the mu entries
  2.47 / 6.61 (3.10 / 8.52) count C(k-1, d) copies (missing edges at one fixed vertex, see r1429_shapes.py line 17);
  all copies: 3.81 / 8.25 (5.05 / 10.76). The triangle-path row was not recomputed.
- ERROR: 'R_F is n^(-Omega(1)) unless F contains K_k minus O(1) edges' (also in the title and in the registry row) is
  not a theorem. Counterexample: F = K_(5 x k/2), complete (k/2)-partite with parts of size 5. A k-set with a_i
  vertices in part i misses sum C(a_i, 2) >= k/2 edges (convexity), so F contains no K_k minus fewer than k/2 edges.
  The C(5,2)^(k/2) sets S with two vertices per part each equal K with probability 1/C(n,k) and have
  e_F(S) = C(k,2) - k/2, so R_F >= 10^(k/2) p^(k/2) - 1: log10 = 3.55 (n = 2^64), 12.76 (n = 2^256). Parts of size 4:
  R = 10^(-1.33) = n^(-0.07). Also R = p^d = n^(-o(1)) for K_k minus d edges with any d = o(log n).
  These certificates have astronomically small mu (10^(-2790) for all copies), so they do not give a detector; the
  point is that 'max R_F over core-free certificates' is not small in general, and (iv), C1352 and the core-free term
  of R473 (i) need instead a bound on sum over core-free F of (P[F in Y] - P[F in X]). GAP, not repaired here:
  second AI audit: OPEN GAP.

Section 291, Lemma CORE (R473).
- Definition: the core k-set V of a certificate need not be unique; a choice rule is needed (MINOR).
- (i) union bound OK (if G_V(X) held, C(X) = 1). The bound of the core-free term rests on the failed general claim of
  Section 290: OPEN GAP as above.
- (ii) ERROR in the display 1 - beta >= mu_G^2/(mu_G + Delta_G) with Delta_G over dependent pairs only: E[N^2] also
  contains the independent pairs (up to mu_G^2). Counterexample (events E_V^(1), n = 6, k = 3): p = 0.3: exact
  P = 0.9199 < 0.9627; p = 0.5: display = 1.509. At the section's own parameters: 5577. Repaired:
  P >= 1/(1 + 1/mu_G + Delta_G/mu_G^2), so mu_G <= ((1 - beta)/beta)(1 + Delta_G/mu_G). With extensions the
  dependent pairs are those whose certificates share an edge (not 'share two vertices').
- (iii) correct conditionally on K with E(K) disjoint from the extensions; as a hypothesis over all K this means empty
  extensions. Prefactor to be corrected by 1/beta.
- (iv) table reproduced with independent code: p = 0.1450, 0.1396, 0.1372; log10 Delta_0/mu_0^2 = -15.15, -71.17,
  -300.56 (largest term j = k - 1); log10 mu_d = 0 / 3.75 / 7.19, 0 / 4.98 / 9.66, 0 / 6.20 / 12.10 (mu_d = exactly d
  missing edges); second moment 0.999821, 0.999990, 0.999999 (the correct form was used). The remark that Delta_0/mu_0^2
  bounds the ratio for every d is right: P[E_V | shared pattern]/P[E_V] <= p^(-C(j,2)).

Section 292, Lemma ONE (R474).
- (i) OK for a fixed tree with leaves of size <= L2. (ii) OK (degrees |T_1| - 1, |T_2| - 1, |W| - 1; for
  |W| > L2 + 1 the event is contained in 'some vertex uncovered'). (iii) OK: maximum over all sizes in [3, L2] and
  overlaps equals 3p^2 + (L2 - 2) p^(L2-3): 0.0591 (L2 = 8), 0.0588 (12, 22, 88, 355). Exact enumeration of the
  extremal configuration at L2 = 8, p = 0.14: 0.05362. Small L2, p >= 0.3: bound 0.54 and above, as stated.
- GAP (closed by the author later): the canonical tree is taken 'at Y' and may depend on X; (ii) needs H fixed.
  Section 294 (R476) chooses the tree from E(K) alone. Not audited in this pass.
- F232: OK (chain has one first discarded union; R468 (i), audited in run 106).

### Tests

Command: python3 audits/scripts/audit_r1428_r1431_dense_shape_core_one.py (7 s). Output:

```
== A. threshold density and SHAPE table (R472 (iii)) ==
n=2^64 k=44 p=0.1450 p^-1 (log10)=0.839  2 = ln-ratio check: ln(1/p)=1.931
  K_k-1 edge: log10 mu true 3.81 (author's count C(k-1,1): 2.47); R = p: -0.84
  K_k-3 edges at a vertex: true 8.25 (author's C(k-1,3): 6.61); R = p^3: -2.52
  K_(k-1): mu 18.44  R main term -16.79
  K_(k/2): mu 209.09  R main term -196.77
  pendant deg 2: mu 20.56
  K_(4 x 22) [min non-edges on any k-set = 22]: log10 R_F >= -1.33; log10 mu(all copies) = -1455.3
  K_(5 x 22) [min non-edges on any k-set = 22]: log10 R_F >= 3.55; log10 mu(all copies) = -2790.2
  K_(6 x 22) [min non-edges on any k-set = 22]: log10 R_F >= 7.43; log10 mu(all copies) = -4514.3
  K_(8 x 22) [min non-edges on any k-set = 22]: log10 R_F >= 13.39; log10 mu(all copies) = -9128.8
  CORE: log10 Delta0/mu0^2 = -15.15 (largest term j = 43: -15.15)
  log10 mu_d (exactly d missing): 0.00 / 3.75 / 7.19
  d=1: correct second moment 1/(1 + 1/mu + Delta/mu^2) = 0.999821; formula of (ii) mu^2/(mu + Delta) = 5577.0  (> 1: not a probability bound)
n=2^256 k=177 p=0.1396 p^-1 (log10)=0.855  2 = ln-ratio check: ln(1/p)=1.969
  K_k-1 edge: log10 mu true 5.05 (author's count C(k-1,1): 3.10); R = p: -0.86
  K_k-3 edges at a vertex: true 10.76 (author's C(k-1,3): 8.52); R = p^3: -2.57
  K_(k-1): mu 75.67  R main term -73.42
  K_(k/2): mu 3374.33  R main term -3322.28
  pendant deg 2: mu 79.55
  K_(4 x 88) [min non-edges on any k-set = 88]: log10 R_F >= -6.76; log10 mu(all copies) = -25497.3
  K_(5 x 88) [min non-edges on any k-set = 88]: log10 R_F >= 12.76; log10 mu(all copies) = -48234.2
  K_(6 x 88) [min non-edges on any k-set = 88]: log10 R_F >= 28.25; log10 mu(all copies) = -77524.1
  K_(8 x 88) [min non-edges on any k-set = 88]: log10 R_F >= 52.11; log10 mu(all copies) = -155758.8
  CORE: log10 Delta0/mu0^2 = -71.17 (largest term j = 176: -71.17)
  log10 mu_d (exactly d missing): 0.00 / 4.98 / 9.66
  d=1: correct second moment 1/(1 + 1/mu + Delta/mu^2) = 0.999990; formula of (ii) mu^2/(mu + Delta) = 95974.6  (> 1: not a probability bound)
n=2^1024 k=710 p=0.1372 p^-1 (log10)=0.863  2 = ln-ratio check: ln(1/p)=1.986
  K_k-1 edge: log10 mu true 6.26 (author's count C(k-1,1): 3.71); R = p: -0.86
  K_k-3 edges at a vertex: true 13.21 (author's C(k-1,3): 10.36); R = p^3: -2.59
  K_(k-1): mu 306.27  R main term -303.42
  K_(k/2): mu 54468.42  R main term -54256.21
  pendant deg 2: mu 311.93
  CORE: log10 Delta0/mu0^2 = -300.56 (largest term j = 709: -300.56)
  log10 mu_d (exactly d missing): 0.00 / 6.20 / 12.10
  d=1: correct second moment 1/(1 + 1/mu + Delta/mu^2) = 0.999999; formula of (ii) mu^2/(mu + Delta) = 1583141.0  (> 1: not a probability bound)
== B. brute force of SHAPE (i), (ii) on 5 vertices, k = 3 ==
300 random monotone DNFs: max(adv - sum_F p^|F| R_F) = 5.11e-15 (<= 0 expected); max(beta - exp(-mu + Delta/2)) = 0.00e+00 (<= 0 expected)
== C. CORE (ii): second moment on 6 vertices, k = 3, events E_V^(1) ==
p=0.1: exact P[some]=0.3323  mu=0.560  Delta(dep. pairs)=0.666  stated mu^2/(mu+Delta)=0.2558  correct mu^2/(mu+all pairs)=0.2268
p=0.3: exact P[some]=0.9199  mu=4.320  Delta(dep. pairs)=15.066  stated mu^2/(mu+Delta)=0.9627  correct mu^2/(mu+all pairs)=0.6499
p=0.5: exact P[some]=0.9977  mu=10.000  Delta(dep. pairs)=56.250  stated mu^2/(mu+Delta)=1.5094  correct mu^2/(mu+all pairs)=0.8602
== D. ONE (ii), (iii): exact P[small] against sum_v p^deg_H(v) ==
|T1|=3 |T2|=3 overlap=0 |W|=6 L2=5 p=0.14: exact P[small]=0.10378  union bound=0.11760
|T1|=3 |T2|=3 overlap=0 |W|=6 L2=5 p=0.43: exact P[small]=0.63480  union bound=1.10940
|T1|=3 |T2|=4 overlap=0 |W|=7 L2=6 p=0.14: exact P[small]=0.06342  union bound=0.06978
|T1|=3 |T2|=4 overlap=0 |W|=7 L2=6 p=0.43: exact P[small]=0.54603  union bound=0.87273
|T1|=3 |T2|=5 overlap=1 |W|=7 L2=6 p=0.14: exact P[small]=0.03794  union bound=0.04074
|T1|=3 |T2|=5 overlap=1 |W|=7 L2=6 p=0.43: exact P[small]=0.37975  union bound=0.51287
|T1|=3 |T2|=6 overlap=0 |W|=9 L2=8 p=0.14: exact P[small]=0.05362  union bound=0.05912
|T1|=3 |T2|=6 overlap=0 |W|=9 L2=8 p=0.43: exact P[small]=0.44486  union bound=0.64291
|T1|=4 |T2|=5 overlap=0 |W|=9 L2=8 p=0.14: exact P[small]=0.01257  union bound=0.01290
|T1|=4 |T2|=5 overlap=0 |W|=9 L2=8 p=0.43: exact P[small]=0.35991  union bound=0.48897
|T1|=3 |T2|=6 overlap=0 |W|=9 L2=7 p=0.14: exact P[small]=0.00276  union bound=0.05912
|T1|=3 |T2|=6 overlap=0 |W|=9 L2=7 p=0.43: exact P[small]=0.10899  union bound=0.64291
|T1|=4 |T2|=4 overlap=1 |W|=7 L2=5 p=0.14: exact P[small]=0.00036  union bound=0.01647
|T1|=4 |T2|=4 overlap=1 |W|=7 L2=5 p=0.43: exact P[small]=0.09300  union bound=0.48336
max over all (|T1|,|T2|,overlap) with sizes in [3, L2], |W| > L2 of sum_v p^deg (upper bound for every |W|):
  L2=8: max 0.0591 at (3, 6, 0);  3p^2 + (L2-2) p^(L2-3) = 0.0591
  L2=12: max 0.0588 at (3, 10, 0);  3p^2 + (L2-2) p^(L2-3) = 0.0588
  L2=22: max 0.0588 at (3, 20, 0);  3p^2 + (L2-2) p^(L2-3) = 0.0588
  L2=88: max 0.0588 at (3, 86, 0);  3p^2 + (L2-2) p^(L2-3) = 0.0588
  L2=355: max 0.0588 at (3, 353, 0);  3p^2 + (L2-2) p^(L2-3) = 0.0588
  L2=3 p=0.3: max union bound 0.540 at (3, 3, 0)
  L2=3 p=0.43: max union bound 1.109 at (3, 3, 0)
  L2=4 p=0.3: max union bound 0.540 at (3, 3, 0)
  L2=4 p=0.43: max union bound 1.109 at (3, 3, 0)
  L2=5 p=0.3: max union bound 0.540 at (3, 3, 0)
  L2=5 p=0.43: max union bound 1.109 at (3, 3, 0)
== E. DENSE: p^(-d) at the simulated densities; Monte Carlo of the r = 2 chain ==
k=5 n=24: p=0.344 d=3 p^-d=24.5   (at p = 0.14: 364)
k=5 n=32: p=0.295 d=3 p^-d=39.0   (at p = 0.14: 364)
k=6 n=24: p=0.455 d=6 p^-d=112.6   (at p = 0.14: 132810)
k=6 n=32: p=0.401 d=6 p^-d=241.5   (at p = 0.14: 132810)
r=2 chain, n=24, k=5, 60 samples: P[C(X)=1] = 1.00, mean count 24.8 (first moment C(n,k) p^(2k-3) = 24.5)
```

### Verdict

R471 first moment, R472 (i), (ii), R473 (iv) numbers, R474 (for an X-independent tree): second AI audit: no gap found.
R473 (ii): ERROR in the displayed inequality, second AI audit: gap repaired (correct second moment, factor 1/beta).
R472 general shape claim, consequence (iv), C1352, core-free term of R473 (i): ERROR in the claim, second AI audit:
OPEN GAP (weighted bound over core-free certificates missing).

A later pass should look at: Sections 293 to 295 (R475 CAND: independence of N(K) from X, second moment with the
factor checked against the corrected form above; R476 XS: is the tree really a function of E(K) alone and still a
certificate tree of C at Y; R477: each hypothesis against what is proved); the exact share columns of Section 289.

## Audit pass 2026-12-08 (run 107, second unit): Sections 293 to 295 (rounds 1432 to 1434: R475 CAND, R476 XS, R477 CHAIN85, C1355, C1356)

Audited text: Sections 293 to 295 as of commit e9a92f0 (round 1434); HEAD at audit time 34738dd. Read completely. Not
re-run: experiments/s41/r1432_cand.py, r1433_xside.py. Not rederived: the final inequality of R477 (R464, R450, the
Erdős-Rado pricing of run 105). C1356 read as a statement only.

### Findings

Section 293, Lemma CAND (R475).
- (i) OK. (iii) OK for a fixed leaf (K and X independent). (v) N* table reproduced (-50.38, -65.52, -196.77; -221.89,
  -294.15, -3322.28).
- (ii) GAP repaired: 'P[on] >= mu^2/(mu + Delta)' is false (triangles in G(6, 0.7): 1.268 > 0.9889); the conclusion
  P[off] <= (1 + Delta/mu)/mu is Chebyshev, valid for every mu > 0.
- (iv) ERROR as displayed, and OPEN GAP for C1355 / (H5). The set of leaves 'on the canonical tree' depends on K, and
  those leaves are exactly the ones with many terms inside K; the unconditional E_K[C(N_ell(K),2)] is not the right
  factor. Counterexample: leaf_V = OR of the C(14,3) = 364 triangles on the first 14 vertices of V, one leaf per k-set,
  used by the sub-detector of V. n = 2^64, k = 44, p = 0.145: mu = 1.110, Delta = 0.771, (1 + Delta/mu)/mu = 1.526,
  E_K[C(N(K),2)] <= 10^(-66.3): displayed bound over the tree <= 10^(-64.5). On the tree of K the leaf has N(K) = 364
  and P[off in X] >= (1 - p^3)^364 = 0.329 (Harris, decreasing events). Correct statement: sum over all leaves of the
  circuit (then >= 0.329 here: C(n,k) leaves, each contributing P[K = V] * 1 * P[off]).
  C1355: per-leaf bound 2 mu^(-eps/2) is n^(-Omega(1)) only for mu >= n^(Omega(1)); the example satisfies both
  conditions of C1355 with eps = 1/2. Replacement hypothesis (H5') written in the annotation.
  The step 'leaf on in X => X-side, already accounted for' is an assertion (author's self-critique 1).
- Bearing paragraph: 'candidate-rich leaves are already on in the null graph with overwhelming probability' holds for
  leaves with E_K[N(K)] >= 1 (mu >= 1/N*), not for leaves that are candidate-rich only on their own k-set.

Section 294, Lemma XS (R476).
- (i) ERROR in the minimum of |E(H)|: brute force over sizes in [3, L2], overlaps, |W| = L2 + 1 gives two disjoint
  balanced cliques: 121 / 1936 / 31506 (stated 193 / 3658 / 62131). Corrected log10 p^|E(H)|: -101.5, -1655.3,
  -27180.9. For |W| > L2 + 1 the minimum is larger (checked for L2 = 6, 8, 10 over all first discarded unions: the
  minimum is at |W| = L2 + 1). Gap repaired; 'astronomically rare' stands.
- (ii), (iii) OK. (iv) is a sum of the previous bounds; inherits the corrections (X-side exponent; (H5')).

Section 295, R477.
- Audit-run-105 record: consistent with audits/ (run 105).
- Chain: see the annotation ((a) to (e)). 1 - 3p^2 - 1/2 = 0.4369 / 0.4415 / 0.4435.
- Tables: consistent with Sections 286 to 294 as written (they inherit the errors noted in runs 106, 107).

### Tests

Command: python3 audits/scripts/audit_r1432_r1434_cand_xs.py (1 s). Output:

```
== A. N* table (R475 (v)) and XS table (R476 (i)) ==
n=2^64 k=44: log10 N* (l=3,4,k/2) = -50.38, -65.52, -196.77
   L2=22: stated min |E(H)| = 193 (log10 p^ = -161.8); true min over sizes in [3,L2], |W| = L2+1: 121 at (|T1|,|T2|,overlap) = (11, 12, 0) (log10 p^ = -101.5)
n=2^256 k=177: log10 N* (l=3,4,k/2) = -221.89, -294.15, -3322.28
   L2=88: stated min |E(H)| = 3658 (log10 p^ = -3127.6); true min over sizes in [3,L2], |W| = L2+1: 1936 at (|T1|,|T2|,overlap) = (44, 45, 0) (log10 p^ = -1655.3)
n=2^1024 k=710: log10 N* (l=3,4,k/2) = -913.62, -1216.44, -54256.21
   L2=355: stated min |E(H)| = 62131 (log10 p^ = -53601.8); true min over sizes in [3,L2], |W| = L2+1: 31506 at (|T1|,|T2|,overlap) = (178, 178, 0) (log10 p^ = -27180.9)
   L2=6: min |E(H)| over all first discarded unions: (9, 3, 4, 0); C(L2-2,2)+3 = 9
   L2=8: min |E(H)| over all first discarded unions: (16, 4, 5, 0); C(L2-2,2)+3 = 18
   L2=10: min |E(H)| over all first discarded unions: (25, 5, 6, 0); C(L2-2,2)+3 = 31
== B. CAND (ii): exact P[no triangle in G(6,p)] against the displays ==
p=0.3: exact P[on]=0.3539  mu=0.540 Delta=0.437  display mu^2/(mu+Delta)=0.2983  Chebyshev 1-(mu+Delta)/mu^2=-2.3519  exact P[off]=0.6461 <= (1+Delta/mu)/mu=3.3519
p=0.5: exact P[on]=0.8233  mu=2.500 Delta=5.625  display mu^2/(mu+Delta)=0.7692  Chebyshev 1-(mu+Delta)/mu^2=-0.3000  exact P[off]=0.1767 <= (1+Delta/mu)/mu=1.3000
p=0.7: exact P[on]=0.9889  mu=6.860 Delta=30.253  display mu^2/(mu+Delta)=1.2680  Chebyshev 1-(mu+Delta)/mu^2=0.2114  exact P[off]=0.0111 <= (1+Delta/mu)/mu=0.7886
== C. CAND (iv): leaf selected by K (size bias). leaf_V = OR of the triangles on the first m vertices of V ==
n=2^64, k=44, p=0.1450, m=14: N_total=364, mu=1.110 (>= 1), Delta=0.771, (1+Delta/mu)/mu=1.526
   unconditional E_K[C(N(K),2)] <= 10^-66.3; displayed bound for the <= k leaves of the tree <= 10^-64.5
   but for K = V: N(K) = 364 >= 2 with certainty and P[leaf off in X] >= (1-p^3)^N (Harris) = 0.329
   H5 of R477 for this leaf: E[C(N,2)] <= mu^(1-eps): yes; Delta/mu = 0.694 <= mu^(eps/2) = 1.026 (eps=1/2): True
   C1355 rate: 2 mu^(-eps/2) at mu = 2, eps = 1/2: 1.682 (not n^(-Omega(1)) unless mu >= n^(Omega(1)))
== D. R477 constant ==
n=2^64: 1 - 3p^2 - 1/2 = 0.4369
n=2^256: 1 - 3p^2 - 1/2 = 0.4415
n=2^1024: 1 - 3p^2 - 1/2 = 0.4435
```

### Verdict

R475 (i), (iii), (v), R476 (ii), (iii): second AI audit: no gap found. R475 (ii), R476 (i): second AI audit: gap
repaired (conclusions unchanged). R475 (iv) / C1355 / (H5) of R477: ERROR in the displayed bound, second AI audit:
OPEN GAP. R477: no gap found in the combination under corrected hypotheses; conditional on four unproved hypotheses.

A later pass should look at: Sections 296 to 300 (R478 LOCAL: 'no positive plucking errors'; R479 MIX0; R480 CUT: the
factor (1 + D) and whether it uses the second moment in the false form mu^2/(mu + Delta); R481 CORECUT; R482 SPREAD).


## Audit pass 2026-12-08 (run 108): Sections 296 to 300 (rounds 1435 to 1439: R478 LOCAL, R479 MIX0, R480 CUT, R481 CORECUT, R482 SPREAD, C1357 to C1361)

Audited text: Sections 296 to 300 as of commit 409ef66 (HEAD at audit time; the sections date from rounds 1435 to 1439).
Scope: every statement of the five sections read line by line. Author scripts r1435_qsum.py, r1436_hub.py re-run
(tables of Sections 296, 297 reproduced); r1437_cut.py (second half), r1438_corecut.py, r1439_spread.py import mpmath,
which is not available: their tables were recomputed independently in log space (all agree). Not checked: the
inclusion-exclusion of the 'star branch' in r1436_hub.py beyond re-running it; the independence behind the product bound
of R479 (ii) (taken from R474, audited in run 107).

### Findings

R478 LOCAL (Section 296).
- (i) MINOR. Two hypotheses are used and not stated. (a) 'W_g inside K' needs the top OR to select gate(K); a gate local
  to W not inside K can accept E(K cap W) unless gate(W) requires all of E(W) (exact core, H4). (b) 'at most one term
  inside K' is R474 (i), valid for AND-trees of single-candidate leaves; a vertex-local gate with an inner OR has many
  terms inside K and plucking can fire. The definition of vertex-local alone ('function of the edges inside W_g') does
  not exclude this. With (a), (b): OK.
- (ii) OK (gates above a first discarded union have an empty approximator on that branch, so D_g = 0 there).
- (iii) OK, table reproduced (24 rows; maximum 0.130).
- (iv) OK under exact cores (a gate local to W detects only k-sets inside W).

R479 MIX0 (Section 297).
- (i) OK (tautological). (ii), (iii): consistent with R474; the product bound needs the two events to depend on disjoint
  edge sets of X, which holds if 'small' depends only on X restricted to E(H) (as in R474 (ii)). Table reproduced; the
  arithmetic 3p^2 and 1 - min checked by hand. C1358 is a conjecture.

R480 CUT (Section 298).
- (i) OK for any set Q of nodes meeting every root-to-leaf path (Q depends on K only).
- (ii) ERROR (existence). The nodes 'whose union first reaches size >= s' do not form a cut with unions in [s, 2s].
  Counterexample: caterpillar certificate node_i = AND(node_(i-1), e_i). k = 44, s = 11: the minimal nodes with union
  >= s are one node, covering 10 of 946 leaves; taking instead the lowest node of union >= s on each path, 925 of 946
  paths give a node of union > 2s (up to 44). With the non-cut in (i): n = 6, k = 4, s = 3, p = 0.4, exact enumeration:
  beta = 0.9503 > 0.84. Characterisation: a cut with unions in [s, 2s - 2] exists iff no node of T(K) has a child of
  union < s and a child of union >= s (s-balanced). In general the cut of maximal nodes with union <= 2s has unions in
  [2, 2s], and (iv) gives only 1/N*_2 = n^(1.79), n^(1.93), n^(1.98).
  The inequality P_K[g in Q] <= mu_g N* is OK for cuts with unions in [s, 2s].
- (iii) OK with Delta over ordered pairs (Chebyshev). Wording: 'P[g on in X] <= p^(C(c,2))' in (vi) is about the family
  event, not the gate.
- (iv) OK given the cut; D must be the maximum over gates occurring in cuts (over all gates it is unbounded: x_e).
- (v) table OK (recomputed). (vi) OK qualitatively.
- Consequence: R480 as registered ('the first cut with unions in [s, 2s] gives ...') and C1359 hold only under the
  hypothesis of the section title. OPEN GAP for arbitrary monotone circuits: a certificate containing AND(g, x_e) with a
  large union at g has no such cut, and the counting argument then stops at about n^2.
- Remark (new, proved in the annotation): for every family of u-sets D >= mu C(u,2)/(C(n,2) p) - 1.

R481 CORECUT (Section 299). (i), (ii), (iii) OK; (iv) table recomputed, agrees. Inherits the cut hypothesis.

R482 SPREAD (Section 300).
- (i) OK (number of members meeting U in exactly a given j-set <= R^(-j)|F|; tested exactly on 6 vertices).
- (ii) table OK. GAP: Sigma(R) <= 1/2 gives P[off] <= 1/mu + 1/2 only; R480 (iv) needs P[off] <= (1 + D)/mu. And
  'D = O(1) for a near-random family' is false for mu above about n^2 (universal lower bound on D). Repaired with
  Janson's inequality, P[off] <= exp(-1/(2(1/mu + Sigma))), and the threshold Sigma <= 1/(4 ln(1/N*)): cost of a
  core-free spread piece <= 1.48 N*. R** differs from R* by at most 0.015 in log_n.
- (iii) ERROR in the display (min instead of max; counterexample x_e: core of size 2 with a perfectly spread
  restriction costs about k^2 (1 - p)/n^2). Corrected: S >= beta P[detected]/(m max(n^(-c_min(1 - o(1))), 1.48 N*)).
  C1361 already has the correct form.
- (iv) OK (maximal C with |F_C| >= R^(-|C|)|F| has an R-spread link).

### Tests

Command: python3 audits/scripts/audit_r1435_r1439_cut_spread.py (1 s). Output:

```
== A. tables ==
n=2^64 k=44 s=11 p=0.1450: log10 max N*_u = -148.32 at u=11; power of n: 7.70; N*_2 = n^-1.786
   core exponents c -> c=1: 0.91, c=2: 1.83, c=3: 2.75, c=7: 6.41, c=11: 10.09
   u=11: log_n R* (Sigma<=1/2) = 0.203 (dominant j=10); log_n(n/u) = 0.946; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 7.32e-04) = 0.218
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.882; mu of the complete family of u-sets = n^8.21
   u=22: log_n R* (Sigma<=1/2) = 0.439 (dominant j=21); log_n(n/u) = 0.930; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 7.32e-04) = 0.446
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.849; mu of the complete family of u-sets = n^10.85
n=2^256 k=177 s=44 p=0.1396: log10 max N*_u = -2485.58 at u=44; power of n: 32.25; N*_2 = n^-1.931
   core exponents c -> c=1: 0.97, c=2: 1.94, c=3: 2.91, c=14: 13.59, c=44: 42.75
   u=44: log_n R* (Sigma<=1/2) = 0.234 (dominant j=43); log_n(n/u) = 0.979; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 4.37e-05) = 0.235
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.954; mu of the complete family of u-sets = n^32.80
   u=88: log_n R* (Sigma<=1/2) = 0.477 (dominant j=87); log_n(n/u) = 0.975; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 4.37e-05) = 0.478
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.946; mu of the complete family of u-sets = n^43.79
n=2^1024 k=710 s=177 p=0.1372: log10 max N*_u = -40629.08 at u=177; power of n: 131.80; N*_2 = n^-1.979
   core exponents c -> c=1: 0.99, c=2: 1.98, c=3: 2.97, c=27: 26.75, c=177: 175.40
   u=177: log_n R* (Sigma<=1/2) = 0.245 (dominant j=176); log_n(n/u) = 0.993; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 2.67e-06) = 0.245
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.985; mu of the complete family of u-sets = n^132.36
   u=354: log_n R* (Sigma<=1/2) = 0.493 (dominant j=353); log_n(n/u) = 0.992; repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = 2.67e-06) = 0.493
        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^1.983; mu of the complete family of u-sets = n^176.70
== B. CUT (ii): caterpillar certificate ==
k=44, s=11: 946 leaves; minimal nodes with union >= s: 1 (union sizes [11]), leaves below them: 10 of 946; 'lowest on path' nodes: union sizes from 11 to 44 (925 paths with union > 2s)
k=12, s=3: 66 leaves; minimal nodes with union >= s: 1 (union sizes [3]), leaves below them: 2 of 66; 'lowest on path' nodes: union sizes from 3 to 12 (61 paths with union > 2s)
n=6, k=4, s=3, chain detector, p=0.3: beta = P[no K4] = 0.9900; the single 'first reaches s' node AND(01,02) has P[off] = 0.9100; (i) with this set would need beta <= 0.9100: False; with the leaves 03,12,13,23 added (a true cut): bound 3.7100
n=6, k=4, s=3, chain detector, p=0.4: beta = P[no K4] = 0.9503; the single 'first reaches s' node AND(01,02) has P[off] = 0.8400; (i) with this set would need beta <= 0.8400: False; with the leaves 03,12,13,23 added (a true cut): bound 3.2400
n=6, k=4, s=3, chain detector, p=0.5: beta = P[no K4] = 0.8431; the single 'first reaches s' node AND(01,02) has P[off] = 0.7500; (i) with this set would need beta <= 0.7500: False; with the leaves 03,12,13,23 added (a true cut): bound 2.7500
== C. triangle families on 6 vertices: exact P[off] against the bounds ==
180 (family, p) cases: violations of [P[off] <= (1+Delta/mu)/mu, P[off] <= exp(-mu^2/(2(mu+Delta))), Delta/mu <= mu Sigma(R), Delta/mu >= mu C(u,2)/(C(n,2) p) - p^(C(u,2)-1)]: 0; max P[off]/min(1, second moment) = 0.984; max P[off]/Janson = 0.992
second moment at Sigma(R) = 1/2: bound 1/mu + 1/2 >= 1/2 for every mu; Janson form at Sigma = eps, mu >= 1/eps: <= exp(-1/(4 eps))
```

Author scripts: python3 experiments/s41/r1435_qsum.py (1.4 s), python3 experiments/s41/r1436_hub.py (0.1 s): outputs
equal the tables of Sections 296, 297.

### Verdict

R478, R479 (i), R481, R482 (i), (iv): second AI audit: no gap found. R482 (ii), (iii): second AI audit: gap repaired.
R480 (ii), hence the unconditional reading of R480 (iv), (v), C1359 and everything downstream that uses the cut
Q_s(K): ERROR in the existence of the cut, second AI audit: OPEN GAP (the lemma is valid as a conditional statement
for s-balanced certificates).

A later pass should look at: Sections 301 to 305 (R483 PIECES: does it use the cut Q_s(K) and the min of R482 (iii);
R484 ANCHOR: 'anchor recursion would give n^(k/4)'; R485, R486: the literature claims about Rossman and
Cavalar-Kumar-Rossman need a human check against the papers).


## Audit pass 2026-12-08 (run 109): Sections 301 to 305 (rounds 1440 to 1444)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 7314a83 (the five sections were added in rounds
1440 to 1444). Scope: Section 301 (R483 PIECES, F233, C1362), 302 (R484 ANCHOR, F234, C1363), 303 (R485 CAL, F235),
304 (R486 SLICE-RECORD, F236), 305 (R487 SLICE-BREAK). Read completely; Section 298 (R480, with the run 108 notes)
re-read for the interface. Not checked: the conjectures C1362, C1363 beyond their statements; the Berkowitz slice
theorem quoted in R486 (i); the heuristic overlap estimate in R487 (iii); the second half of Rossman's paper and
the proofs of the cited papers (statements only, through one fetch).

### Findings

R483 PIECES
- (i) weighted averaging: OK (it is R480 (iv) with the union bound over pieces; inherits the cut hypothesis).
- (ii) ERROR. The bound P[g off in X] <= (1 + D_core) exp(-N p^(C(c,2)) q) mixes a second-moment factor with a
  Poisson exponent and is not a theorem. Counterexample with D_core the true Janson ratio: all 20 triangles on 6
  vertices (c = 3, q = 1): exact P[no triangle] exceeds the display at p = 0.7, 0.8, 0.9 (part C of the script).
  Asymptotically P[g off] >= (1-p)^(C(n,2)) while the display is exp(-Theta(n^3 p^3)): violated for n >= 157 /
  168 / 175 at the three densities of the section. Also: dependence through petals is not in D_core; q >= 1/2 does
  not follow from mu_pet >= 2 and Sigma <= 1/2.
  Repair (complete proof). Partition A_g into pieces with cores C_i, c_i >= 1; m_i = sum_(U in piece i)
  p^(C(|U|,2) - C(c_i,2)) >= m0; D = Delta/mu for the whole family. (1) g in Q(K) implies the node union U is in
  A_g and inside K, so K contains some C_i: P_K <= sum_i [k]_(c_i)/[n]_(c_i) = sum_i N*_(c_i) y_i,
  y_i = p^(C(c_i,2)). (2) mu = sum_i y_i m_i >= m0 Y, Y = sum y_i. (3) g off in X implies no member is a clique in
  X; Janson: P <= exp(-mu^2/(2(mu + Delta))) = exp(-mu/(2(1 + D))). (4) cost <= max_i N*_(c_i) * Y exp(-m0 Y/(2(1+D)))
  <= 2(1 + D) max_i N*_(c_i)/(e m0), since t exp(-a t) <= 1/(e a). Tested exactly (part D: 1600 cases on 6 vertices,
  c in {1,2}, u in {3,4}, k in {4,5}, four densities; largest cost/bound 0.302).
- (iii), (iv): constant e q/(1 + D_core) becomes e m0/(2(1 + D)); table reproduced (part A). N*_c is decreasing
  only for c below about k/2.
- F233: consistent with 1/N*_2 = n^1.79 .. 1.98; it is a statement about the reach of the argument. OK.

R484 ANCHOR
- (i) GAP, repaired by hypothesis: counterexample in part E. (ii) inherits R483; max over core sizes.
- (iii) F234: OK. (iv) arithmetic reproduced (part B); heuristic, not a proof (stated by the author).

R485 CAL, R486 SLICE-RECORD (literature; pages read on 2026-12-08)
- Rossman, monokclq.pdf: Theorem 1.2 'Monotone circuits of size O(n^(k/4)) cannot solve k-Clique w.h.p. on both
  G(n, p) and G(n, p+)', p+ = p + p^(1 + 1/k^2); 'Let k be a fixed but arbitrary integer >= 3'; Theorem 1.3 upper
  bound n^(k/4 + O(1)), depth 3k, for all q; single-threshold value conjectured. So: constant k, computing
  k-Clique on G(n,p) (not planted detection), two thresholds. MINOR (scope of R485 (i)).
- Cavalar-Kumar-Rossman (arXiv 2012.03883): worst-case size of CLIQUE, n^(Omega(k)), k <= n^(1/3 - o(1)). Does not
  cover average-case detectors. MINOR (attribution in Section 304 (1)).
- Blasiok-Meierhofer (arXiv 2501.09545): Theorem 1.3: G(n, n^(-2/(alpha-1))) versus a random isolated beta-clique,
  error 1/3, size >= n^(Omega(delta^2 alpha)) for alpha beta < n^(1 - delta)/log n. This is the reference that
  covers the planted setting at k = ln n. Venue CCC 2025 taken from the DROPS identifier LIPIcs.CCC.2025.4, not
  from the text of the paper.
- R486 (2) (use of monotonicity): consistent with the sections audited in runs 104 to 108. OK.

R487 SLICE-BREAK
- (i) OK (L_e = NOT x_e on the slice; shift formula rederived: -C(k,2)(M - m)/(m(M - C(k,2)))); (ii) OK, counts
  reproduced; two MINOR wordings. (iii) MINOR: P[detected] = 0 for slice circuits, so the argument stops at the
  Setting of R480, before the step named in the section. (iv) OK as a description.

### Tests

Command: python3 audits/scripts/audit_r1440_r1444_pieces_anchor_slice.py (about 2 s). Output:

```
A. Table R483 (iv): exponent x = log_n(1/N*_c), N*_c = [k]_c/([n]_c p^C(c,2)), p from C(n,k)p^C(k,2)=1
 bits 64 k 44 p 0.145 c [1, 2, 3, 4, 7] x [0.91, 1.79, 2.62, 3.4, 5.5] | N*_c decreasing for c < 23 (k/2 = 22.0)
 bits 256 k 177 p 0.140 c [1, 2, 3, 4, 13] x [0.97, 1.93, 2.88, 3.82, 11.76] | N*_c decreasing for c < 89 (k/2 = 88.5)
 bits 1024 k 710 p 0.137 c [1, 2, 3, 4, 27] x [0.99, 1.98, 2.96, 3.95, 25.77] | N*_c decreasing for c < 356 (k/2 = 355.0)
B. Table R484 (iv): anchor recursion
 bits 64 k 44 steps 11 x 10.69 k/4 = 11.00 first step exponent 1.83
 bits 256 k 177 steps 44 x 43.60 k/4 = 44.25 first step exponent 1.94
 bits 1024 k 710 steps 178 x 176.51 k/4 = 177.50 first step exponent 1.98
C. PIECES (ii): is P[no member clique] <= (1 + D_core) exp(-N p^C(c,2) q) ?  cores = all triangles (c = 3, empty petals, q = 1)
 triangle-free labelled graphs on 6 vertices: 5789 (known value 5789)
  p=0.30 exact P[off]=6.4608e-01  claimed (1+D)exp(-mu)=1.0548e+00 ok | safe Janson exp(-mu/(2(1+D)))=8.6142e-01 ok
  p=0.50 exact P[off]=1.7667e-01  claimed (1+D)exp(-mu)=2.6678e-01 ok | safe Janson exp(-mu/(2(1+D)))=6.8071e-01 ok
  p=0.70 exact P[off]=1.1123e-02  claimed (1+D)exp(-mu)=5.6746e-03 VIOLATED | safe Janson exp(-mu/(2(1+D)))=5.3046e-01 ok
  p=0.80 exact P[off]=9.4500e-04  claimed (1+D)exp(-mu)=2.4142e-04 VIOLATED | safe Janson exp(-mu/(2(1+D)))=4.6889e-01 ok
  p=0.90 exact P[off]=1.2492e-05  claimed (1+D)exp(-mu)=3.8596e-06 VIOLATED | safe Janson exp(-mu/(2(1+D)))=4.1504e-01 ok
  p=0.95 exact P[off]=1.7328e-07  claimed (1+D)exp(-mu)=3.2587e-07 ok | safe Janson exp(-mu/(2(1+D)))=3.9069e-01 ok
 asymptotic form at the section's densities: P[off] >= (1-p)^C(n,2) (empty graph); least n with (1+D)exp(-C(n,3)p^3) < (1-p)^C(n,2):
  p=0.145 n=157
  p=0.140 n=168
  p=0.137 n=175
D. Repaired PIECES: cost = P_K[K contains a member] * P[no member clique] <= 2(1+D)/(e m0) * max_i N*_(c_i), exact test, 6 vertices
 1600 exact tests, no violation; largest cost/bound = 0.302
E. ANCHOR (i): window-anchored families do not give an anchored AND (s = 2, window [2,4] for g1; h window [4,8])
 every set of size 2..4 accepted by g1 contains {1,2}: True ( 16 sets )
 h accepts the clique on {3,4,5,6,7} (size 5 in [4,8]): True ; it contains {1,2,3,4}: False
F. SLICE-BREAK (i),(ii): shift and certificate counts; C'(E(K)) for a slice circuit
  n=1000 k=6 1-m/M=0.864667 rel.shift=-1.92e-04 log_n C(M-1,m)=2.866e+04 ; an m-edge set can live on 369 vertices = 0.369 n
  n=1e+06 k=13 1-m/M=0.864665 rel.shift=-9.97e-10 log_n C(M-1,m)=1.435e+10 ; an m-edge set can live on 367880 vertices = 0.368 n
  n=1e+12 k=27 1-m/M=0.864665 rel.shift=-4.49e-21 log_n C(M-1,m)=7.173e+21 ; an m-edge set can live on 367879441172 vertices = 0.368 n
  below the slice every threshold literal T_m(x_-e) is 0: on the input E(K) (C(k,2) < m edges) C' equals the circuit with all negated literals set to 0
```

Author scripts r1440_anchor.py, r1441_anchor_rec.py, r1444_slice.py need mpmath (not installed); their tables were
recomputed independently in parts A, B, F.

### Verdict

R483 (ii): ERROR in the displayed bound; second AI audit: gap repaired (new constant, D of the whole family), still
conditional on the cut hypothesis of R480 (OPEN GAP of run 108). R484 (i): second AI audit: gap repaired (hypothesis
added). R485, R486: literature scope corrected, conclusions F235, F236 unchanged. R487: second AI audit: no gap
found (three MINOR).

A later pass should look at: Sections 306 to 310 (R488 onward: mixed certificates under G(n,m), theta_F, Janson on
the slice, 'C1368 vacuous'); whether later sections quote the constant 1/(e q) of R483 or Rossman's theorem for
k = ln n.


## Audit pass 2026-12-08 (run 109, second unit): Sections 306 to 310 (rounds 1445 to 1449)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 59201ea. Scope: Sections 306 (R488), 307 (R489),
308 (R490), 309 (R491), 310 (R492, F237), read completely. Checked by derivation and exact computation: R488 (i),
(ii), (v); R489 (i), (ii), the display of (iv); R490 (ii); R491 (i), the first claim of (iv), (v); R492 (1), (i).
Not checked (recorded as such): R490 (i), (iii), (iv); the extended Janson form and the 'polynomial loss' of R491
(iv); the normal approximation and Monte Carlo of R492 (ii); the conjectures C1365 to C1368.

### Findings

- R488 (i): OK (closed forms equal brute force for 40 random (F, N) at n = 6, k = 3, m = 5).
- R488 (ii): ERROR. Each factor of [M-f]_nu/[M-K2-f']_nu is bounded by (M-f-i)/(M-f-i-K2), which grows with i; the
  bound by the i = 0 factor is false. Counterexamples in part B (R = 22.75 > 20.09 by brute force). Correct:
  R(F,N) <= R(F, empty) exp(nu K2/(M - f - K2 - nu + 1)) for nu <= M - f - K2 (proof: same per-K computation,
  log(1 + K2/(a - K2)) <= K2/(a - K2) with a >= M - f - nu + 1). Gap repaired.
- R488 (iv), R489 (iv): GAP. R(F, empty) = 1.506 for a triangle at n = 12, k = 4, m = 20, while N*_3 = 0.65
  (0.73 in slice form): the cost of R480 is the excess R - 1, and (R0 e^x) - 1 = (R0 - 1) e^x + (e^x - 1) has an
  additive term of order nu K2/M. OPEN GAP as statements about the cut inequality; superseded by Section 310 (1)
  and F237 (the author's own correction: 'the quantity ... is the per-gate excess').
- R489 (i): OK (exact). (ii): OK with the corrected exponent. (iii): not re-run.
- R490 (ii): OK, exact; numbers of part D.
- R491 (i): OK after moving incompatible meeting indices into the dependent group (MINOR); exact test part E.
  (iv): Delta/mu <= (S-1)/2; the rest is a sketch. (v): factor 2.
- R492 (1): OK (trivial). (i): MINOR, constant of the shift is (1-p)^2 (1+2p), a 5 percent correction that is not
  of lower order; the variance bound is correct. F237: unchanged.

### Tests

Command: python3 audits/scripts/audit_r1445_r1449_mixed_slice.py (about 10 s). Output:

```
A. R488 (i): closed forms against brute force (n = 6, k = 3, m = 5)
 40 random (F, N): mismatches 0
B. R488 (ii): R(F,N) <= R(F,empty) exp(nu K2/(M - f - K2)) ?  F empty, N = all pairs not inside a w-set W
  n=6 k=3 w=3 nu=12: R=22.75  stated bound=20.09 VIOLATED | corrected bound exp(nu K2/(M-f-K2-nu+1))=4.311e+15 ok
  n=6 k=3 w=4 nu=9: R=4.55  stated bound=9.488 ok | corrected bound exp(nu K2/(M-f-K2-nu+1))=854.1 ok
  n=12 k=4 w=6 nu=51: R=550.1  stated bound=164 VIOLATED | corrected bound exp(nu K2/(M-f-K2-nu+1))=1.947e+13 ok
  n=12 k=4 w=8 nu=38: R=34.1  stated bound=44.7 ok | corrected bound exp(nu K2/(M-f-K2-nu+1))=2.019e+04 ok
  n=12 k=4 w=10 nu=21: R=4.732  stated bound=8.166 ok | corrected bound exp(nu K2/(M-f-K2-nu+1))=23.34 ok
  n=14 k=5 w=7 nu=70: R=1.911e+05  stated bound=5665 VIOLATED | corrected bound exp(nu K2/(M-f-K2-nu+1))=2.157e+25 ok
  brute force n=6,k=3,m=3,N=complement of a triangle: P_X=1/455, P_Y=1/20, R=22.75, stated bound exp(12*3/12)=20.09
  per-K factor [M-f]_nu/[M-f-K2]_nu against ((M-f)/(M-f-K2))^nu at n=12,k=4,f=0:
   nu=1: exact 1.1000  ((M)/(M-K2))^nu 1.1000
   nu=5: exact 1.6363  ((M)/(M-K2))^nu 1.6105
   nu=20: exact 9.7001  ((M)/(M-K2))^nu 6.7275
   nu=40: exact 394.6435  ((M)/(M-K2))^nu 45.2593
  global certificate (v) at p=e^-2: log R_max ~ (2 - k/(K2)) K2 > (1-p) K2 = exponent of (ii) at nu = M - m
C. R489 (iv): is the planted/null ratio of a clique piece at most N*_u ?  n=12,k=4,m=20, F a triangle, N empty
  R(F,empty)=1.5061 ; N*_3 = [k]_3/([n]_3 p^3) = 0.6534 (p = m/M) ; slice form P_K[V(F) in K]/P_X[F] = 0.7298 ; R - 1 = 0.5061
D. R490 (ii): C_X for two disjoint triangles sharing all s non-edges, n=200, p=e^-2 (exact slice formula of R489 (i))
  s=0: C_X=0.997  ((1-p)^-s=1)  after conditioning on the core: 0.99711
  s=10: C_X=4.27  ((1-p)^-s=4.28)  after conditioning on the core: 0.99711
  s=50: C_X=1.45e+03  ((1-p)^-s=1.44e+03)  after conditioning on the core: 0.99711
  s=200: C_X=4.97e+12  ((1-p)^-s=4.26e+12)  after conditioning on the core: 0.99712
  s=1000: C_X=8.26e+64  ((1-p)^-s=1.41e+63)  after conditioning on the core: 0.99714
E. R491 (i): P[no B_i] <= exp(-mu + Delta/(1-mu)) in the product space, incompatible meeting pairs included (exact, 10 pairs)
  2347 families, no violation, max P[none]/bound = 1.0000
 (v) near-duplicate family: Delta over i<j gives Lambda = (S-1)(1-p)^2/2: [3.36, 37.01, 373.45] ; the section's values are (S-1)(1-p)^2: [6.7, 74.0, 746.9]
F. R492 (i): exact mean shift of the triangle count on the slice and delta
  n=1000 k=7: exact shift 33.166, C(k,3)(1-p^3) = 34.913; delta (section) = 5.45e-02 = n^-0.42; with the Hoeffding slice variance C(n,3)p^3(1-p)^2(1+2p): 5.30e-02
  n=1e+06 k=14: exact shift 345.802, C(k,3)(1-p^3) = 363.098; delta (section) = 1.79e-05 = n^-0.79; with the Hoeffding slice variance C(n,3)p^3(1-p)^2(1+2p): 1.75e-05
  n=1e+12 k=28: exact shift 3112.235, C(k,3)(1-p^3) = 3267.880; delta (section) = 1.61e-13 = n^-1.07; with the Hoeffding slice variance C(n,3)p^3(1-p)^2(1+2p): 1.57e-13
  n=6 m=5: exact slice Var T = 0.3063 ; C(n,3)p^3(1-p^3) = 0.7133 ; G(n,p) Var = 1.2071
  n=6 m=7: exact slice Var T = 0.7101 ; C(n,3)p^3(1-p^3) = 1.8260 ; G(n,p) Var = 3.9508
  n=6 m=9: exact slice Var T = 0.9683 ; C(n,3)p^3(1-p^3) = 3.3869 ; G(n,p) Var = 8.9856
```

### Verdict

R488 (ii): second AI audit: gap repaired. R488 (iv), R489 (iv): second AI audit: OPEN GAP (superseded by Section
310 and F237). R489 (i)-(iii), R490 (ii), R491 (i), R492 (i): second AI audit: no gap found (MINOR items above).

A later pass should look at: Sections 311 to 315 (R493 to R497: approximators of a threshold literal, PTFs, the
planted slice sampler as a PRG, Razborov-Rudich numbers); R490 (i), (iii) and R491 (iv) if anything later uses them.

## Audit pass 2026-12-08 (run 110): Sections 311 to 315 (rounds 1450 to 1454)

Audited commit of the proof file: 2c51e09 (last author commit touching it; HEAD at audit time 2c51e09).
Scope: Sections 311 (R493, F238), 312 (R494, F239), 313 (R495), 314 (R496, F240), 315 (R497, F241), read line by
line. These sections are barrier notes: most statements are heuristic or rest on citations. Not opened: Razborov
1989, Razborov-Rudich, HILL, GGM, Yao, Razborov-Smolensky, the magnification papers. Not proved by the auditor:
R494 (b), (c); the Razborov-Rudich sketch of R496 (iii) beyond its arithmetic.

### Findings

- R493 (i), product space: OK (two-point argument per x_(-e); equality for the constant 1 when p <= 1/2).
- R493 (i), slice sentence: ERROR. The slice is an antichain; f = T_m(x_(-e)) is increasing and equals NOT x_e on
  the slice, error 0 (this is the threshold literal of (ii) of the same lemma). The transfer of R491 (iii) is an
  upper-bound tool. Corrected: increasing f with minterms of at most s edges has slice error at least
  min(p,1-p) - (1-p) s/m, p = m/M. Proof by the coupling (law given x_e = 1) = (law given x_e = 0) minus a uniform
  edge: a0 - a1 <= s/m. Gap repaired. (ii) and F238 stand for clique terms on l = o(n) vertices.
- R493 (iii): numbers reproduced with the author's script (0.344; 0.451; P_X[g] = 0.549, P_Y[g] = 0.983).
- R494 (a): OK (containment; degree-3 PTF equals g; depth remark). Numbers 0.308/0.335, 0.399/0.460 reproduced.
  (b) NOT-gate failure: by example only. (c): 'largeness' and 'constructivity' asserted, not proved. Both are
  labelled as such in the author's self-critique. The sentence on Razborov 1989 is context from memory.
- R495 (i): OK, exact identity C(M-K2, m-K2)/C(M,m) = [m]_K2/[M]_K2 (checked with integers). (ii): reproduced.
  (iii), (iv): withdrawn by Section 314; pointer annotation added (MINOR: the original had no in-place mark).
- R496 (i), (ii): reproduced. (iii): arithmetic OK (2^(O(N)) <= 2^(c (log s)^2) iff s >= 2^(Omega(sqrt N))).
  (iv): MINOR, the XOR lemma gives hardness of the t-sample XOR problem, not of one sample.
  (v): MINOR, error term O(k log k) not O(k). GAP: the padding embedding does not give the N-slice law
  (inner edge count fixed to m_n instead of hypergeometric). Repaired by resampling the inner count:
  S_(n,k) at advantage a - O(k^2/n) is at most S_(N,k) + O(N^2 + n^2 log n). Null side exact, planted side within
  O(k^2/n) in total variation (deleted clique edge; shift of the count law by about C(k,2)(1-p)).
- R497 (i): same repair. (ii): OPEN GAP (exact clique size k of the sub-instance is not guaranteed; a
  distinguisher for size exactly k need not work for other sizes). (iii): arithmetic from (ii) OK:
  N^(1+eps) n with N = n^(1/(1-delta)) is n^((2+eps-delta)/(1-delta)). 'never' covers two patterns only.
  F241 does not depend on (ii) being true.

### Tests

Command: python3 audits/scripts/audit_r1450_r1454_slice_barriers.py (about 10 s). Output:

```
A. R493 (i) on the slice
  M=10 m=4: increasing f = T_m(x_(-e)): slice error = 0  (claimed lower bound min(p,1-p) = 2/5)
    1200 random monotone DNFs of width <= s (s = 1, 2, 3): violations of a0 - a1 <= s/m: 0; of err >= min(p,1-p) - (1-p)s/m: 0; least slack 0.1262 (s=1, err=0.3762, bound=0.2500)
  M=15 m=5: increasing f = T_m(x_(-e)): slice error = 0  (claimed lower bound min(p,1-p) = 1/3)
    1200 random monotone DNFs of width <= s (s = 1, 2, 3): violations of a0 - a1 <= s/m: 0; of err >= min(p,1-p) - (1-p)s/m: 0; least slack 0.1287 (s=1, err=0.3287, bound=0.2000)
  M=15 m=7: increasing f = T_m(x_(-e)): slice error = 0  (claimed lower bound min(p,1-p) = 7/15)
    1200 random monotone DNFs of width <= s (s = 1, 2, 3): violations of a0 - a1 <= s/m: 0; of err >= min(p,1-p) - (1-p)s/m: 0; least slack 0.0557 (s=1, err=0.4462, bound=0.3905)
B. R495 (i),(ii) stretch; R496 (i),(ii) seed length and attack cost  (k = round(ln n), m = round(e^-2 M))
  n=8 k=3 m=9: #outputs/#seeds = 39/56 ; 1/E_X[cl_k] = 39/56 ; equal: True
  n=10 k=4 m=20: #outputs/#seeds = 19393/19380 ; 1/E_X[cl_k] = 19393/19380 ; equal: True
  n=12 k=4 m=20: #outputs/#seeds = 344162/72675 ; 1/E_X[cl_k] = 344162/72675 ; equal: True
  n=1e3 k=7: stretch     3.2 bits = 0.32 log2 n ; seed s = 2.856e+05 = 0.572 M ; log2 n^k = 70 = 0.21 (log2 s)^2
  n=1e6 k=14: stretch    19.9 bits = 1.00 log2 n ; seed s = 2.859e+11 = 0.572 M ; log2 n^k = 279 = 0.19 (log2 s)^2
  n=1e12 k=28: stretch    72.5 bits = 1.82 log2 n ; seed s = 2.859e+23 = 0.572 M ; log2 n^k = 1116 = 0.18 (log2 s)^2
  n=1e24 k=55: stretch   142.7 bits = 1.79 log2 n ; seed s = 2.859e+47 = 0.572 M ; log2 n^k = 4385 = 0.18 (log2 s)^2
C. R496 (v) / R497 (i): embedding an n-slice instance into N vertices
  N=5 n=3 m_N=4 m_n=1: TV(naive embedding, N-slice) = 2/21 = 0.0952 ; TV(repaired embedding, N-slice) = 0
  N=5 n=4 m_N=4 m_n=2: TV(naive embedding, N-slice) = 41/210 = 0.1952 ; TV(repaired embedding, N-slice) = 0
  N=6 n=4 m_N=5 m_n=2: TV(naive embedding, N-slice) = 157/1155 = 0.1359 ; TV(repaired embedding, N-slice) = 0
  N=6 n=4 m_N=7 m_n=3: TV(naive embedding, N-slice) = 3743/30030 = 0.1246 ; TV(repaired embedding, N-slice) = 0
  TV between the inner edge-count laws (null / planted, K inside A), N = n^2, and P[a clique edge is deleted]:
   n=1000 k=7: sd of the inner count = 241.8, shift about K2(1-p) = 18.2, TV = 3.00e-02, P[clique edge deleted] <= 3.00e-02; k^2/n = 4.9e-02
   n=10000 k=9: sd of the inner count = 2418.8, shift about K2(1-p) = 31.1, TV = 5.13e-03, P[clique edge deleted] <= 5.13e-03; k^2/n = 8.1e-03
   n=100000 k=12: sd of the inner count = 24188.7, shift about K2(1-p) = 57.1, TV = 9.41e-04, P[clique edge deleted] <= 9.41e-04; k^2/n = 1.4e-03
```

Author scripts: python3 experiments/s41/r1450_approx.py and r1451_dnf.py re-run (2 s each), outputs as quoted in
Sections 311, 312. r1452_stretch.py and r1453_params.py import mpmath (not installed); recomputed in part B.

### Verdict

R493 (i) slice: second AI audit: gap repaired (ERROR in the statement, corrected). R496 (v), R497 (i): second AI
audit: gap repaired. R497 (ii): second AI audit: OPEN GAP (no consequence for F241). R493 (product), R494 (a),
R495 (i)-(ii), R496 (i)-(iii): second AI audit: no gap found. R494 (b), (c): heuristic, not audited as proofs.

A later pass should look at: Sections 316 to 320 (R498 to R502: exact GF(2) character biases on the planted
slice, the l1-norm claim, the product-model character bound n^(-(2 - 4 delta)), the witness-pair bound
(1 - 2p^2)^t); whether any later section quotes R493 (i) on the slice or R497 (ii).

## Audit pass 2026-12-08 (run 110, second unit): Sections 316 to 318 (rounds 1455 to 1457)

Audited commit of the proof file: 2c51e09 (last author commit touching it). Scope: R498, R499, R500 with F242, F243,
read line by line. Not checked: Monte Carlo of R499 (ii); local-search values of R500 (ii); literature of 317 (a).

### Findings

- R498 (i): OK. Conditioning on W = K cap V(S): the edges of S inside K are those of S[W], the others are drawn
  without replacement from the M - K2 pairs outside E(K). Delta(edge) = 0 by hand: -K2/M + (M-K2)/M - 2(m-K2)/M
  = 1 - 2m/M. Brute force and quoted values reproduced.
- R498 (ii): OK (parity of the count is 1 when the planted clique is the only one). (iii): heuristic; reading note:
  with degree (log S)^h the bound is exp(k^(2/h)), polynomial or less for h >= 2; for h = 1 it would be
  quasi-polynomial, so 'no super-polynomial bound' needs 'for depth at least 2'.
- R499 (i): OK; reduced formula equals the general one; values reproduced. MINOR: scaling is (k/n)^3, annotated.
  (ii): Lucas step OK; Q_0 constant OK; Monte Carlo not re-run.
- R500 (i): OK (pointwise identity; flat spectrum of inner product). (ii): TV, best character, triangle parity
  reproduced exhaustively; TV is attained by [T >= 1] because the likelihood ratio is 1.9 T. (iii): heuristic.

### Tests

Command: python3 audits/scripts/audit_r1455_r1457_gf2_bias.py (1 s). Output:

```
A. R498 (i)
  brute force n=6 k=3 m=5, 7 shapes: mismatches 0
  n=100 k=5: edge +0.0e+00, 2-path +1.7e-04, 2-matching -7.2e-06, triangle +6.2e-05, 3-star +3.8e-04, 4-cycle +3.6e-04, K4 +8.9e-05
  n=1000 k=7: edge +0.0e+00, 2-path +6.2e-07, 2-matching -2.5e-09, triangle +2.8e-07, 3-star +1.4e-06, 4-cycle +1.3e-06, K4 +4.3e-07
B. R498 (ii): E_X[cl_k] = C(n,k)[m]_K2/[M]_K2
  n=40 k=4: 5.08e-01
  n=1000 k=7: 1.11e-01
  n=1000000 k=14: 1.04e-06
C. R499 (i): stars
  reduced formula = general formula for t = 1..5 at n=12, k=4, m=20: True
  n=10000 k=16: t=2: 1.0e-08, t=4: 3.2e-08, t=8: 4.2e-08, t=16: 1.4e-08, t=32: 3.7e-10
  n=10000 k=63: t=2: 7.1e-07, t=4: 2.2e-06, t=8: 2.9e-06, t=16: 9.6e-07, t=32: 2.4e-08
  n=1000000 k=63: t=2: 7.1e-13, t=4: 2.3e-12, t=8: 3.0e-12, t=16: 1.0e-12, t=32: 2.7e-14
D. R500 (ii): n = 7, k = 3, m = 6, exhaustive
  slice size 54264; TV(X,Y) = 0.541; P_X[T = 0] = 0.541; triangle-count parity advantage = 0.354
  best single character: advantage max_S |Delta(S)|/2 = 0.045, attained at |S| = 4
```

### Verdict

R498, R499 (i), R500 (i), (ii): second AI audit: no gap found. Heuristic items as listed.
A later pass should look at: Sections 319 to 323 (R501 to R505).

## Audit pass 2026-12-08 (run 111): Sections 319 to 328 (rounds 1458 to 1467: R501 to R510, C1375 to C1383)

Audited commit of the proof file: 9b8b682 (last author commit touching it). Scope: R501, R502, R503, R504, R505, R506,
R507, R508 (i), R509, R510, read line by line. Not checked: slice transfer of Section 319 (setting paragraph);
author experiments r1458 to r1467 not re-run (numbers recomputed independently where listed); R508 (ii)-(iii);
R509 (ii) beyond the count 29275; 3x4 grid, Petersen, random-graph values; literature.

### Findings

- R501 (i): OK. E_Y[chi_S] = E_K[(-1)^a q^(s-a)], terms with a = 0 cancel. MINOR: max over the two ranges of s, not a sum.
  (ii): single-edge values 4.15e-6, 6.76e-9, 4.33e-7 = 2(1-p)k(k-1)/(n(n-1)) reproduced; other shapes not recomputed.
  (iii): OK (Cauchy-Schwarz and Parseval; T empty contributes 0). (iv): OK (Dickson; squares are linear over GF(2); the
  form on the radical is additive). Sharper: l1-norm exactly 2^r. MINOR: r is the half-rank; title and Section 320
  quote the range loosely.
- R502 (i): OK, three values by hand and by brute force. (ii): OK. (iii): OK; quantified in the annotation (at most
  C(k,2) pairs lost; Markov 4(k/n)^2). (iv): inner-product value 0.7419 by hand; C1376 confirmed directly for all
  forms on 3 to 5 variables with all linear parts.
- R503 (i): OK (for fixed z the form in y has alternating matrix A_S; uniform bias 0 or 2^(-rank/2)). (ii): OK (Schur
  complement commutes with principal restriction; even ranks). MINOR: the P4 example satisfies the one-step
  inequality; first failures on 6 vertices (990 pairs). (iii): P4, P6, inner product, K8 values reproduced.
- R504 (i), (ii): OK. No fill iff the two outside neighbourhoods are linearly dependent (leaf or adjacent twins).
  (iii): counts 33861, NF 60 / 851 / 21768, good pivot for every graph: reproduced; C1377 extended to 7 vertices.
- R505 (i), (ii), (iii): OK (principal rank theorem holds for symmetric matrices over any field; cycles: path on
  rank(A) vertices is an induced forest with a perfect matching). (iv): certified counts 63, 1023, 29275 reproduced.
- R506 (i): ERROR (probability bound; triangle counterexample). (ii): GAP for r of order (n/k)^2 and above. REPAIRED:
  lemma SUB (nonsingular principal submatrices of every even order inside a nonsingular alternating matrix) and
  W_0 of order 2 r_0; adv <= (1 - 2p^2)^(r_0) + r_0 (k/n)^2 for all r >= r_0, assuming C1377. MINOR: ln against
  log2 in the title. (iii): reproduced at q = 2e^(-2); scope is the tested q.
- R507: OK (size-2 sets give q^2 (1-q)^(N-2)/2 per edge; r <= nu <= e; e = r iff matching).
- R508 (i): OK. (ii), (iii): not re-run.
- R509 (i): OK. NF certificate implies good matching (proved in the annotation of R510 (ii)); converse open.
- R510 (i): OK (mixture q^2 shift + (1 - q^2) identity is monotone in the tail function). (ii): ERROR in the clause
  on good matchings (counterexample: edges 01, 04, 05, 12, 13, 23, pivot (0,1)); 360 of 150630 such pairs fail on 6
  vertices; clause not used later. (iii): 2430 of 245760 and 'every graph has a (REC) pivot' reproduced.

### Tests

gcc -O2 -o /tmp/a111 audits/scripts/audit_r1458_r1462_rank_bias.c -lm && /tmp/a111 7 (62 s):

```
n=2 graphs=1 C1377 violations(grid 41 q)=0 max ratio=1.000000000000 NF=1 certified=1 no-good-pivot=0 bad pivots=0 of 1
n=3 graphs=7 C1377 violations(grid 41 q)=0 max ratio=1.000000000000 NF=7 certified=7 no-good-pivot=0 bad pivots=0 of 12
n=4 graphs=63 C1377 violations(grid 41 q)=0 max ratio=1.000000000000 NF=60 certified=63 no-good-pivot=0 bad pivots=0 of 192
n=5 graphs=1023 C1377 violations(grid 41 q)=0 max ratio=1.000000000000 NF=851 certified=1023 no-good-pivot=0 bad pivots=0 of 5120
n=6 graphs=32767 C1377 violations(grid 41 q)=0 max ratio=1.000000000000 NF=21768 certified=29275 no-good-pivot=0 bad pivots=990 of 245760
n=7 graphs=2097151 C1377 violations(grid 41 q)=0 max ratio=1.000000000000
```

python3 audits/scripts/audit_r1458_r1462_checks.py (2 s):

```
R501(i): 900 random S, |Delta| <= 2 min(P[a>=1], q^(s-C(k,2))) holds; max ratio 0.865
  single edge |Delta| = 2(1-p)k(k-1)/(n(n-1)) = 4.151e-06
  single edge |Delta| = 2(1-p)k(k-1)/(n(n-1)) = 6.755e-09
  single edge |Delta| = 2(1-p)k(k-1)/(n(n-1)) = 4.332e-07
R501(iii)/(iv): Fourier l1 norm of (-1)^P equals 2^r on 200 random quadratic forms (N=6): True
R502(i): pair values confirmed; (1-2p^2) at p=e^-2 = 0.96337, -ln = 0.03732, 1/that = 26.80
C1376 direct: N=3, 320 (form, linear part, p) triples, no violation, max ratio 1.000000
C1376 direct: N=4, 5120 (form, linear part, p) triples, no violation, max ratio 1.000000
C1376 direct: N=5, 163840 (form, linear part, p) triples, no violation, max ratio 1.000000
R503(iii) P4: exact |E_p| (max over linear parts if N<8) = 0.90859, coupling f(A) = 0.90859, target = 0.92808
R503(iii) P6: exact |E_p| (max over linear parts if N<8) = 0.85583, coupling f(A) = 0.85583, target = 0.89408
R503(iii) IP4: exact |E_p| (max over linear parts if N<8) = 0.86133, coupling f(A) = 0.86133, target = 0.86133
R503(iii) K8: exact |E_p| (max over linear parts if N<8) = 0.43691, coupling f(A) = 0.62196, target = 0.86133
```

python3 audits/scripts/audit_r1463_r1467_rec.py (66 s):

```
R506(i): n=100,k=10,r=2: P[t>=3] >= P[triangle in K] = 7.421e-04 > claimed bound (2r(k/n)^2)^3 = 6.400e-05; corrected C(2r,3)(k/n)^3 = 4.000e-03
  exact P[t>=3] = 7.421e-04
  lambda = 0.03732; ln(40)/lambda = 98.8; log2(40)/lambda = 142.6
6 vertices: graphs with a good matching: 29275; (REC) fails for 2430 of 245760 (graph,pivot) pairs; graphs without a (REC) pivot: 0
R510(ii): pivots that are pairs of a good matching: 150630 tested, (REC) fails for 360; first example: (633, [(0, 1), (0, 4), (0, 5), (1, 2), (1, 3), (2, 3)], (0, 1))
counterexample graph: rank 4; ranks on {0,1},{2,3},{0,1,2,3}: 2 2 4 (good matching (0,1),(2,3))
  q=0.30 j=1: P[X_A>=j]=0.357561  RHS of (REC)=0.366822  FAILS
  q=0.50 j=1: P[X_A>=j]=0.703125  RHS of (REC)=0.718750  FAILS
  q=0.70 j=1: P[X_A>=j]=0.925561  RHS of (REC)=0.934822  FAILS
  q=0.90 j=1: P[X_A>=j]=0.997029  RHS of (REC)=0.997758  FAILS
  (j = 2 lines: ok at every q; omitted here)
```

### Verdict

R506: second AI audit: gap repaired. R510 (ii): one false clause corrected by annotation. All other items in scope:
second AI audit: no gap found. C1376, C1377, C1381, C1382, C1383 remain conjectures (evidence only).
A later pass should look at: Sections 329 to 333 (R511 to R515: exact-weight injection, biased van der Corput
identity, cubic bias bound, activation bound, response function); prove or refute 'good matching implies NF
certificate'; R508 (ii) on 7 vertices.


## Audit pass 2026-12-08 (run 112): Sections 329 to 341 (rounds 1468 to 1480: R511 to R523, C1384 to C1389)

Audited commit of the proof file: 89ab333 (HEAD at audit time). Two units in one pass (329 to 333, 334 to 341).
Scope read line by line: Sections 329 to 341. Section 335 (summary and record of audit run 110) was compared with the
run log in audits/STATUS.md only. Conjectures C1384 to C1389, F244 and C1385/C1386 are evidence or heuristics and were
not audited as theorems. All fifteen author scripts of these sections were re-run (each under 125 s) and reproduce
the printed numbers; the random samples depend on the seeds in the scripts.

### Findings by lemma

- R511 (i) INJECT: OK. Rederived: X_(S0+u+v) = y + 1, the ranges of Xu, Xv, X0, the per-S0 difference
  q(1-q)([Xu >= j] + [Xv >= j] - 2[y >= j]) + (1-q)^2([X0 >= j] - [y >= j]) (uses 1 - q^2 = 2q(1-q) + (1-q)^2), and
  w(S0 - w) q(1-q) = w(S0)(1-q)^2. Exact rational test of the three-term decomposition: 3498 (pivot, q) cases.
  MINOR: sufficient, not equivalent (11430 pivots without injection against 2430 failing (REC) on 6 vertices).
  The 6-vertex claim holds for every tied rule pivot (53745 pivots, 0 Hall failures, max 2 bad sets).
- R511 (ii) BIASED-VDC: OK. Law of h, conditional law (uniform on supp h, p~ = p^2/(p^2+(1-p)^2) elsewhere), identity
  exact to 1.3e-15 on 60 random forms of degree <= 3 (N = 5 to 7, four values of p). 2p(1-p) = 0.234, p~ = 0.0239.
- R512 (i), (ii): OK. (M_h)_jk = sum_i c_ijk h_i rederived; conditioning argument correct (D_h C has degree <= 2).
  0 violations of (ii) on the 60 forms (smallest slack 1e-4); (i): 300 heterogeneous quadratic forms, 0 violations;
  883 good matchings, 0 violations of the product bound.
- R513 ACTIVATION: OK. Act values rederived by hand for the triangle parity (1 - p^3 + 9(p^2 - p^3) = 1.1400;
  4(1 - p^3) + 12(p^2 - p^3) = 4.180) and the whole K_6 table recomputed exactly. Asymptotic bound checked.
- R514 RESPONSE: OK. Identity, P[flip] = -E[G]/2, adv <= ||G||_2/2 verified exactly; K_7 computed exactly instead of
  by sampling: adv 0.7459, 0.1592, 0.1669; P[flip] 0.8481, 0.2040, 0.2201; ||G||_2/2 0.8610, 0.2740, 0.2930 (the
  Monte Carlo values of the table are within 0.001). F244 is a heuristic, recorded as such by the author.
- R515 CANON: (i) OK (rederived). (ii) reproduced. C1387: FALSE (author's F245, Section 340; reproduced).
- R516 HALL-CHECK: computation reproduced by re-running the author's script; my own matching code agrees on the
  6-vertex exhaustive part and on the explicit examples. MINOR: the Schur complements of 7- and 8-vertex graphs
  have order <= 6, so the induction is fully covered for these samples.
- R518 BAD-CHAR (i): OK, proof checked line by line; criterion tested with direct elimination (no use of the rank
  rule) on ALL pivots: 388880 (graph, pivot, S0) cases, 0 mismatches. 18540 bad sets reproduced.
- R519 SLOT-CHAR: OK, proof checked (omega well defined and symmetric); 0 mismatches on the same cases.
- R520 LEVEL-CHAR (i): GAP in the proof (second half), repaired; statement true (592192 cases). (ii) OK.
- R521 INDEG (i): partial proof completed by a new lemma (see the annotation): proves C1388 (b) for all pivots.
  (ii) reproduced; (iii) and 'C1388 (a)-(c) imply Hall' are not precise statements ((c) undefined). C1388 (a) is false
  (author, Section 340; the 8-vertex example with in-degree 3 confirmed).
- R522 PIVOT-CE: reproduced independently: both 9-vertex graphs have rank 8; all tied rule pivots fail Hall; Hall-good
  pivots 13/21 and 10/20; (REC) with exact rationals on q = i/20: 21/21 and 19/20; domination holds exactly (smallest
  exact tail gaps 57/256000000000 and 19/128000000000, so the float gaps -7e-16 are rounding).
- R523 MIN-FILL: (i) OK. (ii) ERROR: the script's fill is one-sided (created edges), the lemma's is two-sided; with the
  lemma's definition the F245 row is false (second graph, unique minimum-fill pivot (3,8), Hall fails). C1389 false
  under both counts on fresh samples (already refuted by the author in Section 342).

### Tests run

    python3 audits/scripts/audit_r1468_r1472_inject_canon.py      (9 s)
    {'graphs': 32767, 'rule_piv': 53745, 'rule_piv_bad': 14940, 'graph_some_rule_ok': 32767, 'graph_all_rule_ok': 32767,
     'all_piv': 245760, 'all_piv_hall_fail': 11430, 'maxbad': 2, 'graph_no_hall_pivot': 0, 'struct_viol': 0,
     'bad_iff_viol': 0, 'nec_viol': 0, 'schur_viol': 0, 'rec_fail_despite_hall': 0, 'rec_checked': 3498}
    graphs where no rule pivot works, per canonical map: {'u': 0, 'v': 0, 'uv': 0, 'uelse': 0, 'greedy': 0}

    python3 audits/scripts/audit_r1468_r1471_cubic_planted.py     (17 s, needs numpy for part C)
    A. 60 random forms: max |E^2 - vdC identity| = 1.33e-15; violations of R512 (ii): 0; smallest slack 0.0001
    B. 300 random heterogeneous quadratic forms: violations 0; good matchings tested 883, violations 0
    C. K_6, k=3: E_X=+0.9159 E_Y=-0.7173 adv=0.8166 P[flip]=0.8804 ||G||_2/2=0.8927 Act=1.1401
    C. K_6, k=4: E_Y=+0.6692 adv=0.1233 P[flip]=0.1500 ||G||_2/2=0.2316 Act=4.1801
    C. K_7, k=3: E_X=+0.8621 E_Y=-0.6298 adv=0.7459 P[flip]=0.8481 ||G||_2/2=0.8610 Act=1.1876
    C. K_7, k=4: E_Y=+0.5437 adv=0.1592 P[flip]=0.2040 ||G||_2/2=0.2740 Act=4.2751
    C. K_7, k=5: E_Y=+0.5283 adv=0.1669 P[flip]=0.2201 ||G||_2/2=0.2930 Act=10.2920

    python3 audits/scripts/audit_r1473_r1480_hall_structure.py    (15 s)
    A. graphs per order {6: 2521, 7: 150, 8: 40}; S_cases 388880, level_cases 592192, bad 41176, exc 5655;
       mismatch counts badchar, slotchar, levelgen, aud_lemma, exc_type_omega0, exc_not_badtype, fill, case2_slot_hit: all 0
    B. 6 vertices, all graphs, rule pivots: bad sets 18540; in-degree histogram {1: 49680, 2: 360}; Hall failures 0
    C. masks [396, ...]: rank 8, edges 21; rule pivots [(1,4),(1,6)] Hall [False, False]; Hall 13/21; (REC) 21/21;
       min-fill (3) pivots [(0,2)] Hall [True]
    C. masks [108, ...]: rank 8, edges 20; rule pivots [(3,8)] Hall [False]; Hall 10/20; (REC) 19/20;
       min-fill (3) pivots [(3,8)] Hall [False]
    C. 8-vertex example, pivot (0,4): rule pivot, slot {2,3,6} in-degree 3, capacity 1
    D. min-fill pivot fails Hall, two-sided / one-sided: 6 vertices (all) 0 / 0; 7 vertices (600) 0 / 0;
       8 vertices (300) 3 / 1; 9 vertices (120) 1 / 2; the two F245 graphs 1 / 0;
       pivots with one-sided fill 0 but with bad sets: 5400 on 6 vertices

    Author scripts re-run: experiments/s41/r1468_inject.py, r1468_cubic.py, r1469_cubicbound.py, r1470_planted_cubic.py,
    r1471_response.py, r1472_canon.py, r1473_hall.py, r1475_symp.py, r1476_slot.py, r1477_level.py, r1478_indeg.py,
    r1479_search.py, r1479_hall9.py, r1479_ce.py, r1480_rules.py: all outputs equal to the numbers in the text.

### Verdict

Second AI audit: gap repaired (R520 (i) proof; R521 (i) completed by a new lemma). R523 (ii): table valid only for
the one-sided fill count; C1387, C1388 (a), C1389 false (the author's own F245, F246). Everything else in Sections
329 to 341: second AI audit: no gap found. Not PROVEN: no independent human review.
A later pass should look at: which fill count r1481_minfill.py uses (Section 342 (i)); the heuristic F244; whether
the new lemma gives an in-degree or Hall statement for a structured pivot; the K_7 numbers are now exact.


## Audit pass 2026-12-08 (run 113): Sections 342 to 348 (rounds 1481 to 1487: R524 to R530, F246, F247, C1390 to C1393)

Audited commit of the proof file: 61a0677 (last commit touching it at audit time).
Scope read line by line: Sections 342 to 348. In Section 343 the record of audit run 111 was compared with the audit log
only. C1390, C1391, C1392, C1393 are conjectures and were not audited as theorems (C1393: exhaustive computation for
order at most 7 checked). All eight author scripts (r1481_minfill, r1482_recadv, r1483_cubicvdc, r1483_seeded, r1484_avg,
r1485_perU, r1486_tcoef, r1487_c1393.c) were re-run and reproduce the printed numbers (each under 230 s; the C program
needs the argument N).

### Findings by lemma

- R524 (i): numbers reproduced, also by an independent replay of the same sample (295, 261, 152 graphs; 0, 1, 5 failures).
  MINOR (same root as R523 (ii), run 112): the script's fill is one-sided (created edges) and the Hall check is skipped
  when it is 0. With the fill pairs of R523 (i): 691, 477, 222 graphs without a no-fill pivot, recursive failures 2, 3, 12;
  so '0 failures among 295 such 7-vertex graphs' is true only for the one-sided count. C1389 as stated fails at 7
  vertices: masks [50, 77, 82, 50, 13, 73, 38], unique minimum-fill pivot (2,6) (3 fill pairs), 7 bad sets, deficiency 1
  (cross-checked with the author's deficiency routine). Eight of the 1500 sampled 7-vertex graphs have a tied
  minimum-fill pivot that fails Hall. The shortcut is not justified by R523 (i): 2 first-step pivots creating no edge have
  positive deficiency in the 9-vertex sample; over all 300 graphs the one-sided rule fails 7 times (5 among the 152).
  Conclusion 'C1389 false' stands.
- R524 (ii): reproduced (11/20 Hall-good, (REC) 20/20 and 22/23 exactly on q = i/20). MINOR: the first example depends on
  the tie rule (pivots (1,3) and (5,7) tie at one-sided fill 2; (5,7) satisfies Hall and is the unique two-sided minimizer).
- R524 (iii): weight identity OK (w(T) = w(S0) ((1-q)/q)^|W|); 0.7293/0.2707 = 2.69 OK.
- C1390: ERROR in a side clause: 'This is (REC) itself' is false; C1390's inequality is sufficient, not equivalent.
  Exact form: P(X_A >= j) - RHS = -(1-q)^2 BAD_j + q(1-q) SUR_j + (1-q)^2 UP_j (0 mismatches in 39240 exact cases).
  Counterexample to the equivalence: masks [122, 93, 66, 3, 67, 1, 23], pivot (0,6), j = 1, q = 0.2707 (bad mass 0.11524,
  surplus mass inside bad sets 0.11144, (REC) slack +0.04888); 34 such cases of 39170. Nothing later uses the clause.
- R525: table reproduced. MINOR: nonzero entries are -q^8 (1-q); the objective is dominated by the top level j = rank/2,
  so the search is nearly flat (also the seeded search of Section 344: start -2 q^8 (1-q) for all four seeds).
- R526 (i): OK (P(x) + P(x + h) = D_h P(x); E[.]^2 = E_h[inner] <= E_h|inner|; E_X[(-1)^P G] = +-2 adv by R514).
  (ii): script re-run, numbers equal; adv 0.8166 and 0.1233 agree with the independent K_6 values of run 112 and
  (E)^2 = 4 adv^2 (2.6673, 0.0608, 0.8772). The bound column was not recomputed independently. (iii), C1391: heuristics.
- R527 (i): OK. Each term is at least q^2 P(Bin(r-1) >= j-1) + (1 - q^2) P(Bin(r-1) >= j) = P(Bin(r, q^2) >= j) by
  R510 (i) (the half-rank of A/uv is r - 1 for every edge uv), and a convex combination keeps the bound; the induction
  needs the averaged recursion for A and for all iterated Schur complements, which are again alternating of smaller order.
  (ii): reproduced; superseded by the exact polynomial check below.
- R528 (i): OK, rederived (four cases of S cap {u,v}; the q^2 terms cancel). (ii) reproduced; MINOR misprint in the
  example (edges are exactly 01, 04, 12); value -0.81 checked by hand.
- R529 (i): OK (exponents: A-term q^(|U|-1)(1-q)^(N-|U|+1), B-term q^(|U|-2)(1-q)^(N-|U|+2), both of total degree N).
  (ii) reproduced.
- R530: confirmed by an independent program that also computes the coefficients directly from Schur complements: equal
  tables and no negative coefficient on all labelled graphs with 2 to 7 vertices. c_(j,0) = c_(j,1) = 0 by hand.
  New samples: 29994 graphs on 8 vertices, 4000 on 9, 300 on 10, no negative coefficient. The local search mode of the
  program is uninformative (the ratio negative/positive part equals 1 at the many vanishing coefficients) and is not
  counted as evidence.

### Tests run

    gcc -O2 -o c1393 audits/scripts/audit_r1481_r1487_c1393.c
    ./c1393 exh 6
    exh N=6: graphs 32767; entries with direct table != formula table: 0; graphs with a negative coefficient: 0; minimum coefficient 0; zero coefficients with 1 <= m <= N-1, j <= rank/2: 262916 of 393855
    ./c1393 exh 7      (57 s)
    exh N=7: graphs 2097151; entries with direct table != formula table: 0; graphs with a negative coefficient: 0; minimum coefficient 0; zero coefficients with 1 <= m <= N-1, j <= rank/2: 23405922 of 35732466
    ./c1393 rand 8 30000 1 ; ./c1393 rand 9 4000 2 ; ./c1393 rand 10 300 5
    rand N=8: graphs 29994; table mismatches 0; graphs with a negative coefficient: 0; minimum coefficient 0
    rand N=9: graphs 4000; graphs with a negative coefficient: 0; minimum coefficient 0
    rand N=10: graphs 300; graphs with a negative coefficient: 0; minimum coefficient 0
    (exh 2 to 5: 1, 7, 63, 1023 graphs, 0 mismatches, 0 negative)

    python3 audits/scripts/audit_r1481_r1484_rec.py      (13 s)
    A. replay of the sample of r1481_minfill.py (seed 1481)
       N=7: 1500 graphs; without a pivot creating no edge (script count): 295; recursive failures as in the script: 0; same without the fill-0 shortcut: 0; over ALL graphs of the sample, no shortcut: 0
            two-sided fill (R523 (i)): without a no-fill pivot: 691; recursive failures among them: 2; over all graphs: 2; first-step pivots creating no edge but with positive Hall deficiency: 0
       N=8: 800 graphs; without a pivot creating no edge (script count): 261; recursive failures as in the script: 1; same without the fill-0 shortcut: 1; over ALL graphs of the sample, no shortcut: 1
            two-sided fill (R523 (i)): without a no-fill pivot: 477; recursive failures among them: 3; over all graphs: 3; first-step pivots creating no edge but with positive Hall deficiency: 0
       N=9: 300 graphs; without a pivot creating no edge (script count): 152; recursive failures as in the script: 5; same without the fill-0 shortcut: 5; over ALL graphs of the sample, no shortcut: 7
            two-sided fill (R523 (i)): without a no-fill pivot: 222; recursive failures among them: 12; over all graphs: 12; first-step pivots creating no edge but with positive Hall deficiency: 2
    B. explicit graphs of R524 (ii) and of the seeded search
       masks [498, 281, 408, 326, 327, 449, 57, 37, 63]: symmetric True, rank 8, edges 20; one-sided min fill 2 at [(1, 3), (5, 7)], deficiencies [1, 0]; two-sided min fill 5 at [(5, 7)], deficiencies [0]; Hall-good pivots 11/20; (REC) exact on q = i/20: 20/20
       masks [498, 337, 464, 448, 455, 385, 159, 381, 191]: symmetric True, rank 8, edges 23; one-sided min fill 1 at [(1, 4), (2, 4), (3, 6), (3, 7)], deficiencies [3, 0, 0, 0]; two-sided min fill 6 at [(0, 1), (0, 5), (1, 4), (2, 4)], deficiencies [1, 0, 3, 0]; Hall-good pivots 14/23; (REC) exact on q = i/20: 22/23
    C. (REC) at level j as a mass inequality, and the form of C1390
       (pivot, j, q) cases 39240; decomposition mismatches 0; cases where (REC) holds 39170; of these, cases where the bad mass exceeds the surplus mass inside bad sets (aggregate form of C1390 fails): 34
       first example (N, masks, pivot, j, q, bad mass, inside surplus mass, (REC) slack): (7, [122, 93, 66, 3, 67, 1, 23], (0, 6), 1, '2707/10000', 0.11524023126198293, 0.11144086354821661, 0.04888410462922219)

### Verdict

R526 (i), R527 (i), R528 (i), R529 (i), R530: second AI audit: no gap found. C1390: one false side clause annotated
(sufficient, not equivalent). R524 (i), (ii): counts valid for the one-sided fill and the tie rule of the script only;
conclusion (C1389 false) unchanged and now witnessed at 7 vertices. Not PROVEN: no independent human review.
A later pass should look at: Sections 349 onward (R531 closed form c = P1 + P2 - N_bad: the exhaustive tables of
audit_r1481_r1487_c1393.c can be reused to test it; R534 symplectic characterization of 4-drop edges has a proof);
the bound column of R526 (ii).


## Audit pass 2026-12-08 (run 113, second unit): Sections 349 to 352 (rounds 1488 to 1491: R531 to R534, F248, F249, C1394 to C1396)

Audited commit of the proof file: bc26378 (the first unit of this run; the research sections are unchanged since 0a7329e).
Scope read line by line: Sections 349 to 352. In Section 350 the record of audit run 112 was compared with the audit log
only. C1394, C1395, C1396 are conjectures, not audited as theorems.

### Findings by lemma

- R531 (i): OK. One-endpoint pairs give sum f(Z) cut(Z), no-endpoint pairs sum f(Z) e(complement); cut + e(complement)
  = |E| - e(Z). (ii): OK. The map (U, uv) -> (U - u, uv), (U - v, uv) is injective (U = Z + outside endpoint), and
  f = 1 on the images; unmatched pairs have r(Z) = r(Z + w) = 2j; the cases -1 / +1 of f(U - e) - g(U) are as stated
  because r(U - e) >= r(U) - 4. (iii): reproduced with own code and extended to N = 7 (C1394 holds there).
- R532 (i), (ii): author's programs re-run for N = 5, 6, 7; numbers equal (60 / 60, 12690 / 10380; 0 failures in 1127,
  72018, 7481069 cases). Not reimplemented. F248 is a record of (i).
- R533, 351.2: ERROR in the table and in the section title. Max b(U) at N = 6 is 8, not 2 (the author's program prints 8).
  b = 3, 4, 5, 6, 8 occur 3840, 4710, 2592, 420, 90 times at N = 6. Hand example with b = 3: edges 01, 02, 03, 05, 14, 23.
  Joint counts are a truncated window (b <= 4, I <= 6); 'b = 2 occurs only with I = 6' is false ((2,10): 1020 at N = 5,
  104040 at N = 6). Other columns confirmed. C1396 (a) false already at N = 6; 351.5 'which the data exclude' unfounded.
  C1396 (b) I >= 2b + 2 holds for order at most 7 (smallest I per b at N = 7: 4, 6, 11, 12, 16, 26, -, 44).
  351.3: OK (each left vertex spreads 1/I(U) on Im(U); load <= 1 is a fractional saturating matching; integrality).
- R534 (i), (ii), (iii): OK, checked line by line; exhaustive verification for order at most 7 (criterion for every pair
  u != v, (i), y_u(u) = 0, symmetry). Pfaffian remark: A^(-1)_uv = Pf(A_(U-u-v))/Pf(A), and Pf mod 2 counts perfect
  matchings: OK. 352.2: P4 checked by hand (b = 1, I = 4); k copies reproduced by the author's script (k <= 4).
  352.3: all rows but the Hall row reproduced with own code; the Hall row by re-running the author's program.
  MINOR: joint rows are a window (23733990 of 50273307 sets); b(U) = 8 occurs already at N = 6.

### Tests run

    gcc -O2 -o closed audits/scripts/audit_r1488_r1491_closed.c
    ./closed 5
    A. cases (graph,j,m) 11346; c != P1+P2-N_bad: 0; c != form (i): 0; c < 0: 0; N_bad > 0: 1127; N_bad > P1: 0; N_bad > P2: 827
    B. sets U with r(U) >= 4: 3108; with b(U) >= 1: 2250; b > I: 0; max b: 2; min I given b >= 1: 4; min I/b: 3.0000; max uniform load: 0.5000
       joint counts (b, I, number): (1,4,1080) (1,5,60) (1,15,60) (2,6,30) (2,10,1020)
    C. R534: pairs (U, u, v) 81840; mismatches: 0 / 0 / 0; 4-drop pairs 6600, of which edges 3300
    ./closed 6      (1 s)
    A. cases (graph,j,m) 551397; c != P1+P2-N_bad: 0; c != form (i): 0; c < 0: 0; N_bad > 0: 72018; N_bad > P1: 0; N_bad > P2: 53766
    B. sets U with r(U) >= 4: 413812; with b(U) >= 1: 264222; b > I: 0; max b: 8; min I given b >= 1: 4; min I/b: 3.0000; max uniform load: 0.7500
    C. R534: pairs (U, u, v) 7864080; mismatches: 0 / 0 / 0; 4-drop pairs 821340, of which edges 410670
    ./closed 7      (3 min 53 s; joint counts are printed only for I < 64)
    N=7 graphs 2097151
    A. cases (graph,j,m) 47643288; c != P1+P2-N_bad: 0; c != form (i): 0; c < 0: 0; N_bad > 0: 7481069; N_bad > P1: 0; N_bad > P2: 5175455
    B. sets U with r(U) >= 4: 85926036; with b(U) >= 1: 50273307; b > I: 0; max b: 8; min I given b >= 1: 4; min I/b: 3.0000; max uniform load: 1.0000
       joint counts (b, I, number): (1,4,19289970) (1,5,2907240) (1,6,165270) (1,7,56280) (1,8,840) (1,9,1470) (1,12,12600) (1,13,5040) (1,15,2743020) (1,16,13860) (1,18,10920) (1,20,15540) (1,21,54600) (1,22,15120) (1,23,3780) (1,24,12600) (1,25,15120) (1,27,1050) (1,28,7980) (1,29,17640) (1,31,2520) (1,32,13860) (1,33,12600) (1,34,7560) (1,35,33180) (1,36,3780) (1,37,2520) (1,38,6300) (1,39,25200) (1,40,67200) (1,41,27720) (1,42,7560) (1,44,3780) (1,45,5880) (1,46,20160) (1,47,25200) (1,48,13860) (1,49,6300) (1,50,12600) (1,51,5040) (1,52,83160) (1,53,5040) (1,54,11340) (1,55,13860) (1,56,5040) (1,57,15120) (1,58,7560) (1,59,5040) (1,61,3780) (1,62,5040) (1,63,3780) (2,6,1371510) (2,8,191100) (2,10,16507995) (2,12,173880) (2,13,7560) (2,14,10080) (2,16,7560) (2,18,1260) (2,24,83160) (2,25,7560) (2,26,20160) (2,27,10080) (2,28,420) (2,30,16380) (2,31,5040) (2,34,5460) (2,35,2520) (2,36,16380) (2,37,5040) (2,38,630) (2,39,2520) (2,40,5040) (2,41,2520) (2,42,99540) (2,43,2520) (2,44,7560) (2,45,6300) (2,46,3780) (2,48,5040) (2,49,5040) (2,50,2520) (2,52,12600) (2,53,5040) (2,54,171360) (2,56,7560) (2,58,5040) (2,59,7560) (2,60,12600) (2,61,10080) (2,62,31080) (2,63,1260) (3,11,1260) (3,12,221760) (3,14,172620) (3,15,10080) (3,16,3780) (3,18,327600) (3,19,1260) (3,20,2520) (3,21,1260) (3,22,163800) (3,24,163800) (3,27,12600) (3,28,10080) (3,31,5040) (3,32,2520) (3,33,5040) (3,36,840) (3,37,2520) (3,38,327600) (3,40,54600) (3,41,5460) (3,42,163800) (3,43,7560) (3,44,6300) (3,47,1260) (3,48,2100) (3,49,7560) (3,51,1680) (3,54,163800) (3,59,2520) (3,61,1260) (3,62,2520) (4,12,315) (4,15,5040) (4,16,3780) (4,17,2520) (4,18,327600) (4,20,40950) (4,21,2520) (4,22,330120) (4,23,2520) (4,24,81900) (4,28,327600) (4,29,6300) (4,30,163800) (4,33,5040) (4,38,327600) (4,41,2520) (4,44,204855) (4,47,5040) (4,48,1260) (4,49,2520) (4,52,163800) (4,54,163800) (4,60,13650) (5,16,1260) (5,18,1260) (5,22,163800) (5,23,1260) (5,24,166320) (5,25,1260) (5,28,409500) (5,31,1260) (5,42,163800) (5,52,245700) (5,54,1260) (5,60,32760) (6,26,1260) (6,30,163800) (6,56,630) (6,60,210) (6,62,27300) (8,44,40950)
    C. R534: pairs (U, u, v) 1409285472; mismatches of the 4-drop criterion or of the symmetry of omega: 0; mismatches of (i) / solvability: 0; y_u with nonzero u-coordinate: 0; 4-drop pairs 171096660, of which edges 85548330

    Author programs re-run: experiments/s41/r1488_closed.c (5, 6), r1489_map.c (5, 6), r1489_map2.c (5, 6, 7: 112 s),
    r1490_perU.c (5, 6, 7: 66 s; prints max b(U): 8 for N = 6), r1491_drop.py: outputs equal to the text except the
    N = 6 entry 'max b(U) = 2' of 351.2.

### Verdict

R531, R534: second AI audit: no gap found. 351.2: table and title corrected by annotation (max b(U) = 8 at N = 6);
no later statement depends on the false entry. R532 and the Hall row of 352.3: reproduced with the author's programs
only. C1394 (order <= 7, own code) and C1395 (order <= 7, author's code) remain conjectures in general.
A later pass should look at: Sections 353 to 356 (R535 to R537: N = 8 samples, EXT-HALL, J1-FORM, J1-CENSUS);
an independent implementation of the local Hall check of R532.


## Audit pass 2026-12-08 (run 114): Sections 353 to 356 (rounds 1492 to 1494: R535 to R537, F250 to F253, C1397)

Audited commit of the proof file: e58c092 (research text of these sections unchanged since 61a0677).
Scope read line by line: Sections 353, 354, 355; Section 356 (summary table) compared with the sections. C1394, C1397
are conjectures and 354.5 is a sketch: not audited as theorems.

### Findings by item

- 353.1: ERROR (descriptive sentence, no consequence). 'All tight images found at N = 7 have the same shape' is false.
  The author's program prints the first four tight images only. All 305760 tight images classified: 215040 with |Z| = 2
  and four contributing induced P4 (b = 1, I = 4); 90720 with |Z| = 3 and three contributing 5-sets with b = 2, I = 6.
  Example of the second type (checked by hand and by a separate Python computation): 0 adjacent to 1..6, 1 adjacent to
  2, 3, 4, image ({0,5,6}, 0, 1). Within the first type the pendant-star shape is not unique: edges 01, 12, 03, 04, 25,
  26 give load 1 on ({1,2}, 1, 0). The P4 computation (b = 1, I = 4, two images independent of t) is correct by hand.
- 353.2 (F251): OK. Star family, load k/4 for k = 1..5 with own code. Sample value 4/3: author's program, seed 1492.
- 353.3 (F250): OK. 99634 cases, 9 local Hall failures (j = 1, m = 3; deficiency 1 eight times, 4 once), with the
  author's program and with own implementation on the same sample. C1395 is false.
- 353.4 (R535): OK. 611568 cases, identity holds, N_bad <= P1 always, N_bad > P2 in 65161 (author's and own code).
- 353.5: reproduced with the author's program only. Remark: the oriented-edge images are the narrow family of R532 (i).
- 354.1 (R536 EXT-HALL): local columns of all five rows reproduced with the author's program (seed 1493 for the
  density rows, found by trial; p = 0.7 has 250598 cases). Extended column: row 1 confirmed with own implementation
  (0 failures in 99634 cases); density rows re-run with the author's program (0 failures in each).
  MINOR: candidate lists truncated at 2048 in the author's code (harmless direction).
- 354.2: four rows reproduced with the author's program (seed 1493, 20000 graphs per density).
- 354.3 J1-FORM: (a), (b), (c) rederived, no gap. (b) via the Schur complement M^T J M = a^T b + b^T a. MINOR wording
  in (c): the label must be nonzero and different from l. Exhaustive check against ranks, N <= 7: 0 mismatches.
- 355.1 star images: OK (proof checked; every star image is a P1 triple and S <= P1 for N <= 7).
- 355.2: table rows N = 5, 6, 7 and class counts reproduced with own code (N_bad and P1 from ranks); N = 8 row with
  the author's program (seed 1494). MINOR: class (2,3,2) also has 2743020 configurations at N = 7.
- 356: consistent with the sections (260000 + 80000 sampled graphs; proved items R531, R534, J1-FORM, star images).

### Tests run

    gcc -O2 -o j1hall audits/scripts/audit_r1492_r1494_j1_hall.c
    ./j1hall exh 7        (82 s)
    N=7 graphs 2097152 (including the empty graph)
    J1-FORM (a) mismatches (rank 2 vs complete 2/3-partite + isolated), over all vertex subsets: 0
    J1-FORM (b) mismatches N_bad(1,m) direct vs formula, over (graph, m): 0
    J1-FORM (c) mismatches P1(1,m) direct vs label-class formula, over (graph, m): 0
    star images that are not P1 triples: 0; (graph, m) with S > P1: 0
    census: (graph, m) cases with N_bad > 0: 4592807; N_bad > P1: 0; N_bad > S: 180607
    first star-bound failure: code 2519 m=2 N_bad=13 S=12 P1=36 edges: 01 02 03 05 12 13 14 23
    classes: (1,1,0) 16424100 / 1256640; (1,2,1) 32848200 / 3780840; (2,2,1) 2743020 / 1260; (2,3,2) 2743020 / 0; ...
    (exh 5: 1127 / 0 / 0; exh 6: 58206 / 0 / 390; all mismatch counters 0)
    ./j1hall samp 8 20000 1492 1      (25 s)
    N=8: graphs with rank > 0: 20000; (j,m) cases 611568; c(i) != P1+P2-N_bad: 0; N_bad > 0: 99634; N_bad > P1: 0; N_bad > P2: 65161; N_bad > P1+P2: 0
    local Hall: configurations without candidate 0; Hall failures 9; extended Hall tested on 99634 cases, failures 0
    (failing codes 264723080, 224580299, 69493503, 182259048, 250602512, 154656998, 226432576, 104775044 with
     deficiency 1, 96813853 with deficiency 4; extended matching saturates in each)
    ./j1hall hallexh 5 ; ./j1hall hallexh 6
    1127 and 72018 cases with N_bad > 0, 0 local Hall failures, 0 identity mismatches
    ./j1hall hallexh 7    (2 min 52 s)
    N=7: graphs with rank > 0: 2097151; (j,m) cases 47643288; c(i) != P1+P2-N_bad: 0; N_bad > 0: 7481069; N_bad > P1: 0; N_bad > P2: 5175455; N_bad > P1+P2: 0
    local Hall: configurations without candidate 0; Hall failures 0
    ./j1hall tight 7      (2 min)
    N=7: max uniform load 1.0000; tight images 305760
      215040 x |Z|=2: (4,1,4,P) (4,1,4,P) (4,1,4,P) (4,1,4,P)      first example code 125, image Z=0x6 z=1 w=0
      90720 x |Z|=3: (5,2,6) (5,2,6) (5,2,6)                        first example code 511, image Z=0x61 z=0 w=1
    ./j1hall star k, k = 1..5: max uniform load 0.25, 0.5, 0.75, 1, 1.25

    Author programs re-run (experiments/s41): r1492_hall8 8 20000 1492; r1492_closed8 8 20000 1492; r1492_load 6, 7,
    and 8 3000 1492; r1493_hall_ext 8 20000 1492 -1 1; r1493_hall_ext 8 60000 1493 p 0 and ... p 1 for p = 0.2, 0.3,
    0.5, 0.7; r1493_closed_p 8 20000 1493 p for p = 0.20, 0.25, 0.30, 0.35; r1494_j1 5, 6, 7 and 8 5000 1494 0.3.
    Every printed number of Sections 353 to 355 is reproduced, except that r1492_load 7 shows only four tight images
    (which is where the sentence of 353.1 comes from).

### Verdict

J1-FORM and the star-image lemma: second AI audit: no gap found. R535, R536, R537 computations: reproduced; F250,
R535 counts and row 1 of 354.1 also with independent code. 353.1: one false descriptive sentence annotated (no
consequence). Seeds missing from the text are recorded in the annotations.
A later pass should look at: Sections 357 onward (R538 to R541: exhaustive N = 8, 9 up to isomorphism, so the graph
generator and the isomorphism reduction are the interface to check; ONE-SWAP families C1399, C1400); an independent
implementation of the extended Hall family at densities other than 1/2.


## Audit pass 2026-12-08 (run 114, second unit): Section 357 (round 1495: R538, F254, C1398)

Audited commit of the proof file: f6b2921 (research text of Section 357 unchanged since b19d599).
Scope read line by line: Section 357 (357.1 to 357.5). C1398 is a conjecture, not audited as a theorem.

### Findings

- 357.1: OK. Reduction: an 8-vertex graph minus vertex 7 is isomorphic to an atlas graph; relabelling gives one of the
  1044 x 128 codes. Completeness of the atlas for 7 vertices checked independently (1044 distinct canonical codes, sum
  of 7!/|Aut| = 2097152 = 2^21). Table reproduced with own code and with the author's program. C1393 for N = 8 follows
  (c = P1 + P2 - N_bad >= 0); C1376 for order <= 8 uses R530 (run 113: no gap found).
  Extra: 185 local Hall failures among the 133632 representatives (j = 1, m = 3), extended family saturates in all.
- 357.2: tables OK (own code for N = 6, 7 and the representatives; author's program for N = 8). MINOR: leaf images =
  star images of R537 (bijection: W = Z - z + w), so the leaf column equals the S column of 355.2; the N = 8 totals
  are sums with repetitions.
- 357.3: the description of star-shaped P1 images (new leaf, second centre, third class) agrees with J1-FORM (c).
- 357.4: OK; same graph as the first failure of 355.2; criterion rederived and verified (N = 5, 6).

### Tests run

    python3 experiments/s41/r1495_n8codes.py n8codes.txt                       -> 133632
    python3 audits/scripts/audit_r1495_atlas_complete.py                       (about 1 min)
    atlas graphs on 7 vertices: 1044 distinct canonical codes: 1044 sum of orbit sizes: 2097152 2^21 = 2097152
    ./j1hall file 8 n8codes.txt                                                (about 2 min)
    N=8: graphs with rank > 0: 133631; (j,m) cases 3952107; c(i) != P1+P2-N_bad: 0; N_bad > 0: 654058; N_bad > P1: 0; N_bad > P2: 401461; N_bad > P1+P2: 0
    local Hall: configurations without candidate 0; Hall failures 185; extended Hall tested on 185 cases, failures 0
    ./j1hall exhfile 8 n8codes.txt
    census: (graph, m) cases with N_bad > 0: 333419; N_bad > P1: 0; N_bad > S: 46035
    split of P1(1,m) summed over graphs and m: star-shaped Z 35848676, bipartite Z 1412890, tripartite Z 7472082; leaf images 12179360; (graph, m) with leaf != S: 0; N_bad > leaf: 46035; N_bad > P1_star: 0
    ./j1hall exh 7
    split ...: star-shaped Z 276407040, bipartite Z 5752320, tripartite Z 44486400; leaf images 102560640; (graph, m) with leaf != S: 0; N_bad > leaf: 180607; N_bad > P1_star: 0
    ./j1hall exh 6
    split ...: star-shaped Z 2027520, bipartite Z 23040, tripartite Z 253440; leaf images 794880; (graph, m) with leaf != S: 0; N_bad > leaf: 390; N_bad > P1_star: 0
    python3 audits/scripts/audit_r1495_swap_criterion.py 5 ; ... 6
    N=5: (W, oriented uv, x) tested 14040, valid images 8400, mismatches with the criterion 0
    N=6: (W, oriented uv, x) tested 1614960, valid images 878880, mismatches with the criterion 0
    Author programs: r1495_closed_file 8 n8codes.txt (109 s) and r1495_leaf_file 8 n8codes.txt: numbers equal to the text.
    Not re-run: r1495_leaf.c (the N = 6, 7 rows were recomputed with own code only).

### Verdict

Section 357: second AI audit: no gap found. C1393 and C1394 hold for all graphs with 8 vertices (independent code).
A later pass should look at: Sections 358 onward (R539 N = 9 exhaustive: how r1497_n9codes.c / r1496_n9.c generate the
9-vertex classes; ONE-SWAP C1399, C1400; Section 360 girth-5 counterexamples, which decide the fate of C1394, C1398,
C1400; Section 361 PIVOT-LP).

## Audit pass 2026-12-08 (run 115): Sections 358 to 362.1 (rounds 1496 to 1500: R539 to R543, F255 to F259, C1399 to C1401)

Audited commit of the proof file: 243b23d (before the auditor annotations of this run).
Scope: read completely: Sections 358 to 362. Checked as proofs: Lemma 359.3, Lemma GIRTH5 (360.2), Lemma EXPAND and its
Corollary (362.1), F255 (358.4), the reduction argument of 358.1. Data: only what is listed under Tests. NOT audited:
exhaustive N = 9 runs (358.1, 359.1), rule tables (358.2), degree criterion (359.4), random table of 360.1, 360.4,
all of 361 (weighted deficits, certificate table, LP), 362.2 to 362.4. These belong to the pure Schur route, which
Section 363 supersedes; the conjectures C1394, C1399, C1400 they support are false (360.1).

### Findings

- 358.1 reduction: OK. Minimum-degree vertex deletion covers every 9-vertex graph. Run not reproduced.
- 358.4 F255: OK by hand (five images for six configurations under R1 to R3).
- 359.3: OK. Configuration at j = 1 iff a, b linearly independent over F2 (Schur complement a^T b + b^T a). The two
  candidates in the case a = {p}, b = {q} are valid P1 images with different Z.
- 360.1: OK. Counterexample confirmed from the definitions: N_bad = 132, P1 = 126, P2 = 40, c = 34 at (1, 2).
- 360.2 GIRTH5: OK, (i), (ii), (iii) rederived; regular case n d (d - 1)(3 - d) / 2.
- 360.3: OK for the three rows re-run. MINOR: seeds (n = 12: 3; n = 14, 16: 0; maximum degree 4) not in the text.
- 362.1 EXPAND: OK. Coefficient algebra checked; uniformity of O(q^3) over finitely many pivots gives the Corollary.
  Both F259 graphs have girth 5 and coefficients in {-1, -3}. MINOR: arguments of r1500_expand.py not recorded.

### Tests

    python3 audits/scripts/audit_r1496_r1500_girth5.py      (2 s)
    (a) N=10 graph: degrees [4, 5, 4, 4, 4, 4, 5, 4, 4, 2] N_bad 132 P1 126 P2 40 c 34 P1+P2-N_bad 34
        all (1,m): [(0, 0), (1, 0), (2, 34), (3, 184), (4, 116), (5, 8), (6, 0)] closed form agrees: True
    (b) Petersen: P1,P2,N_bad,c = 60 0 60 0
    (b) GIRTH5 formulas hold on 31 graphs: True ; graphs with c(1,2) < 0: 5
    (c) j=1 configurations tested: 13325 minimum number of one-swap candidates: 2
    (d) |E(B_e)| formula and coefficient 1-(d_u-2)(d_v-2) on 522 pivots of girth-5 graphs: True
    (d) exact j=1 margin: q^0, q^1 coefficients 0 and q^2 coefficient |E|-1-|E(B_e)| on 295 pivots: True
Author programs: python3 experiments/s41/r1498_n10cx.py (Nbad 132, P1 126; (1, 2, 34, 126, 40, 132));
python3 experiments/s41/r1498_tpoly.py (j = 1: (2, -1), (2, -9), (2, -19); minima -0.0000, -0.0156, -0.1111).
F259 graphs (lines 4, 9 of r1499_girth5_big.txt): girth 5; degrees 3 (8 vertices) and 4 (11); 3 (4) and 4 (16);
1 - (d_u - 2)(d_v - 2) between -3 and -1 on every edge (ad hoc script, not kept).

### Verdict

Sections 358 to 362.1, hand lemmas: second AI audit: no gap found. The data of the pure Schur route were not reproduced.

## Audit pass 2026-12-08 (run 115, second unit): Section 363 (round 1501: R544 MIXED-PIVOT, GOOD-EDGE, F260)

Audited commit of the proof file: 243b23d. Scope: 363.1 to 363.5 line by line; 363.6 and F260 not re-run; 363.4 (ii),
(iii) not rechecked (they quote R503 and R506, audited in run 111).

### Findings

- 363.2 GOOD-EDGE: OK. Rederived without R534. Case 1: a kernel vector with x_u = 1 expresses column u, then row u of
  the column-deleted matrix, through the others, so deleting u keeps the rank; deleting v costs at most 2. Case 2:
  A_(V') invertible; (A M)_uu = 1 gives a neighbour v with M_uv = 1; Jacobi: det A_(V' - u - v) = det A_(V') det M_({u,v})
  = M_uv^2 = 1. Isolated vertices do not change ranks.
- 363.3 MIXED-PIVOT: OK. (a) Schur complement entries depend only on x, y, u, v, so it commutes with restriction to
  S containing u, v; B alternating (B_xx = 2 A_xu A_xv = 0) of rank 2r - 2. (b) only monotonicity of the rank under
  principal submatrices. S' is q-random conditionally on D and on its complement. Binomial tail recursion and
  monotonicity in the number of trials are standard. Induction on |V| well founded.
- 363.4 (i): OK (decreasing function of a stochastically larger variable). (iv) and 363.5: remarks.
- No hypothesis is used that is not proved in the section; R534 is not needed.

### Tests

    gcc -O2 -o mp audits/scripts/audit_r1501_mixed_pivot.c
    ./mp exh 4 100 ; ./mp exh 5 100 ; ./mp exh 6 100 ; ./mp exh 7 100      (N = 7: about 6 minutes)
    N=4 D=100 graphs=64 positive_rank=63 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=3663
    N=5 D=100 graphs=1024 positive_rank=1023 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=16335
    N=6 D=100 graphs=32768 positive_rank=32767 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=1425402
    N=7 D=100 graphs=2097152 positive_rank=2097151 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=9754668
    ./mp rnd 12 20 3000 1 30 ; ./mp rnd 12 20 3000 2 12 ; ./mp rnd 14 10 500 3 20
    N=12 D=20 graphs=3000 positive_rank=3000 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=18183
    N=12 D=20 graphs=3000 positive_rank=3000 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=14155
    N=14 D=10 graphs=500 positive_rank=500 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=945
    ./mp edges 19 D $(sed -n 4p experiments/s41/r1499_girth5_big.txt), ./mp edges 20 D $(sed -n 9p ...), D = 8 and 10:
    N=19 D=8 graphs=1 positive_rank=1 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=0   (same for D = 10)
    N=20 D=8 graphs=1 positive_rank=1 no_good_edge=0 schur_fail=0 domination_fail=0 equality_cases=0   (same for D = 10)
The program checks, per graph: existence of a good edge; for every edge, that B is symmetric with zero diagonal and
rank 2r - 2 and (for N <= 9, or at the good edge) rank(A_S) = 2 + rank(B_(S - u - v)) for all S containing u, v; and
P(X_A >= j) >= P(Bin(r, q^2) >= j) at q = k/D in exact 128-bit integer arithmetic. The first four runs were made
with the first version of the program (tables for N <= 14); the edges mode was added afterwards and exh 5, rnd 12
re-run with identical output.

### Verdict

Section 363 (R544): second AI audit: no gap found. C1382 (hence C1377, C1376 through R503) is supported by a complete
short proof; this is the first unconditional general statement of the quadratic chain and deserves a human reader.
A later pass should look at: Section 364 (QUAD-THM assembles R503, R506, R544: check the constants of the repaired
R506 against the assembled statement), 365 (F262, K_6 triangle parity), 366 CUBIC-REDUCE (proved lemma), 368 SHIFT.

## Audit pass 2026-12-08, run 116: Sections 364 to 368 (rounds 1502 to 1505: R545 to R548)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit f50cef9 (rebased on e854ed2 before the edit).
Scope: lines 13339 to 13479 read completely. Sections 369 to 374 read only for their statements (not audited).
R501, R503, R506 (Sections 319 to 324) re-read for the interface with 364.1.

### Findings

| item | class | finding |
|---|---|---|
| 364.1 QUAD-THM, constant | MINOR | 0.0373 = -ln(1 - 2p^2) is a natural logarithm, not base 2 (base 2: 0.0538); 'log(4/eps)' is ln |
| 364.1 table, row R501 | MINOR | bound for rank 2r is 2^(r - 1) max abs Delta (l1-norm 2^r), not 2^(r/2 - 1); stated range of r is right |
| 364.1 explicit threshold | GAP, repaired | the ingredients give (2 - 4 delta) log2 n >= ln(2/eps)/lambda + log2(1/eps) + o(1); the displayed formula lacks log2(1/eps) and the o(1), so it is justified only for eps >= about 10^(-6); eps = 0.1 is fine (about 2^103 suffices for delta = 0.3) |
| 364.2 single monomial, disjoint monomials | OK | X_T ~ Bin(t, s^3) checked by hand |
| 364.4 C1402, 365.2 revised C1402, 365.3 C1403 | ERROR | false: counterexample C_m below (j = 2 from m = 2, j = 1 from m = 16 at s = 1/2) |
| 364.4 consequence (cubic null bias <= (1 - s^3/2)^nu) | ERROR | false for C_m, m >= 9 at p = 1/2, m >= 90 at p = e^(-2) |
| 365.1 K_5, K_6 | OK | all numbers reproduced |
| 365.5 (2) 'K_6 is the only structured case' | MINOR | e3 on 4 variables already violates the original C1402 at s = 1 (M_V = 0) |
| 365.4 single monomial remark | OK | a nonzero 3 x 3 alternating matrix has rank 2 |
| 366.1 CUBIC-REDUCE | OK as an implication | (a) verified entrywise; hypothesis (C1403 on fewer variables) false in general |
| 368.1 reduction to C1405 | OK as an implication | same caveat; example of 368.3 reproduced |
| 371 C1406, 373 C1407 (statements only) | ERROR | refuted by C_m for nu = m >= 16 at s = 1/2 (pure fibre: U = all vertices, R empty, q = 0, H complete tripartite) |

Counterexample. C_m = L_1 L_2 L_3 with L_1 = x_1 + ... + x_m, L_2 = y_1 + ... + y_m, L_3 = z_1 + ... + z_m (m^3
monomials x_a y_b z_c). nu(C_m) = m: the monomials x_i y_i z_i are pairwise disjoint and there are only 3m variables.
D_h C = h_1 L_2 L_3 + h_2 L_1 L_3 + h_3 L_1 L_2 + (degree <= 1), h_i = L_i(h), so M_T is a combination of the three
alternating matrices L_i ^ L_j and has rank <= 2: X_T <= 1 for all T. If T meets all blocks, the restrictions of the
three L_i to T are linearly independent and M_T restricted to T is zero iff h_1 = h_2 = h_3 = 0; if T misses block i,
then h_i = 0 and L_i restricted to T is zero, so the matrix is zero. Hence
P(X_T = 0) = 1 - (1 - a)^3 + (e - a)^3, a = (1 - s)^m, e = (1 + (1 - 2s)^m)/2, which is >= 1/8 for s <= 1/2, while
(1 - s^3)^m -> 0. Bias: P(L_i = 1) = pi = (1 - (1 - 2p)^m)/2, E_p[(-1)^C] = 1 - 2 pi^3 -> 3/4.

### Tests

audits/scripts/audit_r1503_product_counterexample.py (python3, 3 s):
    m = 1: n = 3, nu = 1, max_T X_T = 1, violations of the zero rule: 0 of 8 sets
    m = 2: n = 6, nu = 2, max_T X_T = 1, violations of the zero rule: 0 of 64 sets
    m = 3: n = 9, nu = 3, max_T X_T = 1, violations of the zero rule: 0 of 512 sets
    m = 4: n = 12, nu = 4, max_T X_T = 1, violations of the zero rule: 0 of 4096 sets
    s = 1/2: m = 16 (48 variables): P(X = 0) = 0.125034 > 0.118067
    s = 2/5: m = 32; s = 3/10: m = 76; s = 1/4: m = 133; s = 1/10: m = 2079
    p = 0.5: m = 9: 0.562500 > 0.559425;  p = 0.25: m = 22;  p = e^(-2): m = 90: 0.562500 > 0.560611

audits/scripts/audit_r1502_r1505_cubic.c (gcc -O2 -o /tmp/cub audit_r1502_r1505_cubic.c -lm; grid s = k/40):
    ./cub exh 4   960 pairs (C,Q): C1403 failures for s <= 1/2: 0; 16 pairs fail somewhere on (1/2, 1]
    ./cub exh 5   1047552 pairs (C,Q): 0 failures for s <= 1/2 (nu <= 1 there); CUBIC-REDUCE (a) mismatches 0   (15 s)
    ./cub exh 6   (Q = 0, all 1048575 cubics) nu = 2: 989527; failing at j = 1: 0; failing at j = 2: 3135, all with
                  no T of X_T >= 2; weak form E_T[2^(-X_T)] <= (1 - s^3/2)^2: 0 failures
    ./cub tri 5   K_5: 10 variables, 10 monomials, nu=2, X_V=2, max X_T=3; ratios >= 1 for all s
    ./cub tri 6   K_6: 15 variables, 20 monomials, nu=4, X_V=2, max X_T=5; min ratio s<=1/2: 6.59, 3.51, 2.49, 1.99;
                  s<=1: 1.00, 1.00, 0.00, 0.00
    ./cub mono "012 013 023 123"            e3: every pivot fails C1404 (min ratio 0.5 = 1 - s at s = 1/2)
    ./cub mono "356 234 014 125 467 256"    nu=2; C1405 fails for pivots 356, 125, 256 (125 at j = 3), holds for 234, 014, 467
    ./cub mono "024 025 034 035 124 125 134 135"   nu=2; C1402 min ratio 0.0000
    ./cub rnd 7 20000 1502 / rnd 8 20000 1503 / rnd 9 6000 1504 / rnd 10 3000 1505 / rnd 12 400 1506:
                  C1403 failures for s <= 1/2: 0 in 49400 random pairs (min ratio 1.000000); CUBIC-REDUCE (a)
                  mismatches 0; C1404 fails for 51368 of 499332 pivots; C1405 fails for 96400, and 517 pairs have no
                  C1405 pivot; pointwise (A) fails for about 5 percent of (T, pivot)
The random generator of the rnd mode is denser than the author's (1/16 to 6/16 of all triples, Q up to half of all
pairs), so the counts are not comparable with 366.2 and 368.2 line by line.

### Verdict

Sections 364 to 368: second AI audit: ERROR found in the conjectures (C1402 revised, C1403, and consequently C1406,
C1407 and the nu-based cubic bias bound are false); the proved implications (CUBIC-REDUCE, 368.1) have no gap; gap in
the explicit constant of QUAD-THM repaired. The quadratic theorem itself is not affected.
A later pass should look at: Sections 369 to 374 (R549 to R554): 370 E3-COUNTER and 371 Deletion Lemma are short hand
proofs; 372 ONE-MONOMIAL (read once in this run, looks correct, not audited); 373.1 fibre reduction ("entries at pairs
meeting R can only make Z smaller"); 374 NU2-EXHAUST (r1511_nu2.c: reproduce the maximum 1 with own code); and whether
the research session has replaced nu by a linearly invariant parameter.


## Audit pass 2026-12-08, run 117: Sections 369 to 378 (rounds 1506 to 1514: R549 to R557, F265 to F272, C1406, C1407, C1409)

Audited commit of the proof file: d0466b1e (last research commit touching it; Sections 369 to 378 are unchanged since
rounds 1506 to 1514). Scope: Sections 369 to 378 read completely, line by line. Sections 379 to 381 read for their
statements only (not audited).

### Findings by statement

- 369 (R549 PIVOT-RULES, F265): data section. r1506_bad.py re-run: all 8 pivots violate C1405, C1404 min ratio 1,
  C1403 min ratio 2.1167. OK. The rule table 369.1 was not reproduced. The guess of 369.3 (P(X >= 1 | D) = 1) is
  withdrawn by the author in 370.
- 370.1 (R550, F266): e3 on four variables. Rechecked by hand (every pair in two triples, M_T = 0 on the full set;
  P(X >= 1) = 4 s^3 (1 - s)); table correct. OK.
- 370.3 (C1406), 371.2, 371.3: C1406 for general nu was refuted in run 116 (it implies the j = 1 product bound).
  The data of 371.2 are reproduced with the author scripts (B = 3 and 33, no Hall failure). OK as data.
- 371.1 Deletion Lemma (R551): OK. MINOR: '384 of 384' is 36 (r1508_delinj.py) + 348 (r1508_dense.py).
- 372.1 ONE-MONOMIAL (R552): OK, each step checked (single set in the fibre, weights s^3 against s^2 (1 - s)).
- 372.2 (F268): r1509_canon.py re-run, same numbers. OK as data.
- 373.1 fibre reduction (R553): OK. The pure-fibre matrix is the submatrix of M_T on S = T cap U; H = monomials
  inside U; q_p = Q_p + number of r in R with r + p a monomial.
  ERROR (conjecture): C1407 is false for general nu: complete tripartite H on three blocks of m vertices, q = 0
  (the cubic C_m of run 116); first failure m = 16 at s = 1/2, 32 at 0.4, 76 at 0.3, 259 at 0.2, 2079 at 0.1.
- 373.2 (F269): r1510_fibre.py re-run (scipy available), table agrees. OK as data. 373.3 not reproduced.
- 374.1 (R554 NU2-EXHAUST): reproduced independently; the grid check is replaced by an exact certificate. OK.
- 374.2 (F270): the example is consistent. OK.
- 375.1 (F271): table confirmed by brute force (max X = 1). OK.
- 375.2 (C1409): ERROR (conjecture false). C_m: X_T <= 1, P(X_T = 1) = (1 - (1 - s)^m)^3
  - ((1 + (1 - 2s)^m)/2 - (1 - s)^m)^3; E[2^(-X)] = 1 - P(X = 1)/2 >= 9/16 - o(1). First failure of
  E[2^(-X)] <= (1 - s^3/2)^m: m = 9 at s = 1/2, 18 at 0.4, 43 at 0.3, 144 at 0.2, 1151 at 0.1.
  Derivation: M_T = t_1 [L_2 L_3] + t_2 [L_1 L_3] + t_3 [L_1 L_2] with t_i the parity of T in block i; on T the
  form L_i is nonzero iff T meets block i; if T misses block 1 then t_1 = 0 and the other two terms vanish on T.
  The hill climbing of 375.2, 375.3 (nu = 2, 3) was not reproduced and cannot detect this.
- 376.1: OK (rank of a principal submatrix). 376.3 (F272): (1 - s)/2 + s = (1 + s)/2, OK.
- 376.2, 377.1 (R556, R557): reproduced independently: 73312 profiles, 33780 polynomials, exact nonnegativity. OK.
- 377.2 Theorem (nu <= 2): no gap found as a computation; conditional on R512 (ii) (as the text says). Remark: the
  argument gives the exponent min(nu, 2) for every cubic.
- 378 summary: outcome (ii) (C1409 as the correct target) and the open problem 'C1409 for general nu' are wrong.

### Tests run

gcc -O2 -o nu2 audits/scripts/audit_r1511_r1514_nu2.c ; ./nu2 > profiles.txt        (27 s)
    Burnside class count: 4172
    classes 4172  pairs (H,q) 136708096  distinct (size,rank) profiles 73312
python3 audits/scripts/audit_r1511_r1514_cert.py profiles.txt                        (20 s)
    distinct polynomials g: 33780  distinct size profiles: 1705  distinct f: 1705
    g (C1409, nu=2) : identically zero 1  negative somewhere 0  undecided 0  max bisection depth 0
    f (C1407, nu=2) : identically zero 1  negative somewhere 0  undecided 0  max bisection depth 0
python3 audits/scripts/audit_r1512_c1409_counterexample.py                           (1 s)
    (a) F271: s=1/10 P(X>=1)=0.00838 E=0.995810; s=1/4 0.09766, 0.951172; s=1/2 0.43750, 0.781250; max X = 1
    (b) closed form = brute force for m = 1, 2, 3 at s = 1/10, 3/10, 1/2 (exact)
    s=1/2: C1409 fails from nu = m = 9 (E=0.564694 > bound 0.559425); C1407 (j=1) fails from m = 16
    s=2/5: 18 / 32;  s=3/10: 43 / 76;  s=1/5: 144 / 259;  s=1/10: 1151 / 2079
Author scripts re-run (experiments/s41): r1506_bad.py, r1507_e3.py, r1508_delinj.py, r1508_dense.py, r1509_canon.py,
r1510_fibre.py: outputs agree with the text.
The independent enumeration uses its own canonical form (minimum image under the 72 permutations), a rank table of
all 2^15 alternating 6 x 6 patterns, and a Bernstein-coefficient certificate in rational arithmetic (no sympy).

### Verdict

Sections 369 to 378: second AI audit: ERROR found in the conjectures (C1409 and C1407 are false for general nu;
true for nu <= 2). Proved lemmas (R551, R552, R553, 376.1) and the nu <= 2 computations (R554, R556, R557): second AI
audit: no gap found. Not checked: that the tight profile arises from the product case only; 369.1; 373.3; hill
climbing of 375.
A later pass should look at: Sections 379 to 381 (R558 JUNTA-VDC: a hand proof, the important one; 'heterogeneous
R544' of 379.3; R559 TRIRANK; R560 KRON and TRI-PLANT conditional on C1411; check that none of them uses C1409 beyond
nu <= 2, and that 'c = 1, no null-bias term' in 381.3 is justified); R512 (ii) is quoted by 377.2.

## Audit pass 2026-12-08, run 117, second unit: Section 379 (round 1515: R558 JUNTA-VDC, heterogeneous R544)

Audited commit of the proof file: 22dc86bb. Scope: Section 379 read completely; Lemma 380.2 rechecked by hand; the rest of
380 to 382 not audited.

### Findings

- 379.1: identity of R526 rederived (x, y independent p-biased, h = x + y; given h, x is uniform on supp h and
  Bernoulli(p_*) elsewhere). p_* = 0.02391 and 1 - 2 p_*^2 = 0.998856 at p = e^(-2): correct. OK.
- 379.2 JUNTA-VDC: OK. g_K depends only on the coordinates of the monomials meeting E(K); the product formula for
  F(x) F(x + h) needs K, K' independent; conditioning on x_J under a product measure; rank drops by at most 2|J|.
- 379.3 heterogeneous R544: MINOR (sketch). Complete argument by monotone coupling (rank of a principal submatrix is
  monotone in the index set; thin S down to a q_min-random subset). Written into the proof file.
- 379.3 constant: MINOR. |phi| <= 4, so the factor is 4, not 16 (the title has the sharper form, 381.3 the weaker).
- 379.4 and 380.3 (A): with c = 1 the bound gives adv(P) directly (R514), the null-bias term is not needed, and
  item 94 does not depend on the refuted C1409. Remark written into the proof file.
- 380.2 LOW-RANK-CUBIC: hand check only, OK (indicator expansion; adv is linear in (-1)^P).

### Tests run

python3 audits/scripts/audit_r1515_junta_vdc.py      (seed 1515, 2 s)
    T1 heterogeneous bias bound: 0 violations in 400 forms
    T1b conditional bias bound: 0 violations in 300 cases (244 with positive exponent)
    T2 heterogeneous domination: 0 violations in 657 tail comparisons
    T3 N=7 p=0.3000 c=1.0: lhs=0.313025 identity rhs=0.313025 |diff|=1.1e-16; violations (b) 0 (c) 0; max|phi|=4.000; 4 E_
    T3 N=7 p=0.1353 c=1.0: lhs=0.723103 identity rhs=0.723103 |diff|=2.2e-16; violations (b) 0 (c) 0; max|phi|=4.000; 4 E_
    T3 N=8 p=0.4000 c=0.3: lhs=0.0130869 identity rhs=0.0130869 |diff|=1.0e-17; violations (b) 0 (c) 0; max|phi|=1.690; 4 
    T3 N=8 p=0.2500 c=-1.0: lhs=0.587678 identity rhs=0.587678 |diff|=1.1e-16; violations (b) 0 (c) 0; max|phi|=4.000; 4 E
The final bound of T3 is vacuous on toy instances (J covers most coordinates), as the author says in 379.5; the
rank step is tested non-vacuously in T1b (244 cases with positive exponent).

### Verdict

Section 379: second AI audit: no gap found (conditional on R503, R514, R526, R544 as quoted; the heterogeneous step
completed by a coupling argument).
A later pass should look at: 380.1 (J_* for triangle parity; rank data), 381.1 KRON (entries of M_h on bipartite
edges; Sylvester statement in characteristic 2), 381.3 (arithmetic of the threshold, 1747 log(4/eps); it is
conditional on C1411), 382.1 BLOCK (b) (rank formula with ker (H_B + I)^2), and later sections.

## Audit pass 2026-12-08, run 118: Sections 380 to 383 (rounds 1516 to 1519: R559 to R562) and 384 to 387 (rounds 1520 to 1523: R563 to R566)

Audited commit of the proof file: b68190bb. Scope: Sections 380 to 387 read completely, every proved lemma rechecked by
hand and by independent code. Not audited: the conjectures C1410 to C1415 (only consistency remarks), Section 388
onward. Rank tables of 380.1, 381.2, 382.3, 383.6, 384.2: author scripts re-run only (same outputs).

### Findings, first unit (380 to 383)

- 380.1: OK. Cherry matrix = polar form of D_h t; J_K = edges meeting K, |J_K| = C(k,2) + k(n - k); table arithmetic.
- 380.2 LOW-RANK-CUBIC: OK. MINOR (inherited): quotes the unrepaired R545 threshold; needs the run 116 form
  (extra log2(1/eps)) as soon as eps < 10^(-6), which is the case when 2^R eps must be small for R >= 20.
- 380.3: OK as a conditional dichotomy; null-bias term unnecessary (run 117); C1410 open.
- 381.1 KRON: OK. Sylvester statement in characteristic 2 confirmed exhaustively for sizes <= 4 ('iff').
  Remarks: def >= dim ker H_A * dim ker H_B; def >= 1 when |A|, |B| are both odd.
- 381.3 TRI-PLANT: arithmetic OK (ln; 1747.9); conditional on C1411; superseded by 383.
- 382.1 BLOCK (a), (b), (c): OK.
- 383.2 VDC2: OK. Coordinatewise van der Corput identity re-derived (x, y independent with biases pi_i, h' = x + y;
  on bias-1/2 coordinates x_i stays uniform given h'_i), exact numerical confirmation.
- 383.3 SUBSPACE: OK (pivot coordinates).
- 383.4 STAR: OK. MINOR: the centre must be chosen independently of h; rows must lie in R cap F (they do).
  Remark: rank M[R, F] <= |R| - 1 always (row sum is zero), which explains the table of 383.6.
- 383.5 TRI-UNCOND: chain OK. MINOR (constants): thresholds n - 2k >= 828 / 1659 must be 837 / 1667.

### Findings, second unit (384 to 387)

- 384.1 SUPPORT-RANK: OK. 384.2: MINOR wording (x_e Q has support rank <= 1 for h_e = 0, not 0; L1 L2 L3 <= 2).
- 385.1 CUBIC-BIAS: OK (only R511 (ii), VDC2, SUBSPACE). 385.2 PLANT-BIAS: OK; loss can be C(k,2) instead of
  2 C(k,2). 385.3 DECOMP: OK. 385.4: arithmetic of the condition OK.
- 386.1 INDUCED-FAMILY: OK; q_2 = 0.13868, base 0.996724; MINOR: rate 0.00328, not 0.00329. The author's check
  (r1522_struct.py) does not report the sizes of the families it tests; my test uses constructed families.
- 387.2 MULTI-STAR: OK, including the triangle parity example and the planted substitution.

### Tests run

python3 audits/scripts/audit_r1516_r1519_triparity.py       (seed 1516, 9 s)
    T1 cherry matrix = polar form of D_h t: 0 mismatches in 4800 (h, x, y)
    T2 J_K: (n, k) = (6, 2), (6, 3), (7, 3): |dep| = 9, 12, 15 = C(k,2) + k(n - k), equal to the edges meeting K
    T3 LOW-RANK-CUBIC expansion: max deviation 0 over 30 random P
    T4 KRON: 60/60; 'def = 0 iff coprime characteristic polynomials': 0 violations in 4820 pairs
    T5 BLOCK: 0 violations in 120 (a), (b); 0 in 30 (c)
    T6 VDC2: identity max |diff| 5.6e-16; 0 violations of both inequalities, 250 forms
    T7 SUBSPACE: 0 violations in 400; max ratio 1.0000
    T8 STAR on V': 0 violations, 24 instances; rank M[R,F] <= |R cap F| - 1 with equality in 24
    T9 conditional bias of D_h t given x_J <= (1 - pi_0)^(rank/2): 0 violations in 660 cases
    T10 s = 0.234039, p_* = 0.023912, pi_0 = 0.046680, 1 - 2 p_*^2 = 0.998856; 0.994472, 1.0120, 0.00277;
        thresholds 837 and 1667 (text: 828, 1659)
python3 audits/scripts/audit_r1520_r1523_support_rank.py    (seed 1520, 1 s)
    U1 CUBIC-BIAS: 0 violations in 60 polynomials; max ratio 0.9808
    U2 PLANT-BIAS: 0 violations in 60 (loss 2|S|), 0 with loss |S|
    U3 max sigma_h: x_0 Q with h_0 = 0: 1; L1 L2 L3: 2
    U4 INDUCED-FAMILY: 0 violations in 1000
    U5 MULTI-STAR on triangle parity: 0 violations in 120
    U6 q_2 = 0.13868, base 0.996724, -ln base = 0.003281
Author scripts re-run: experiments/s41/r1516_trirank.py, r1517_kron.py, r1518_kernels.py, r1519_vdc2.py,
r1520_support.py, r1521_cubicbias.py, r1522_struct.py, r1523_multistar.py: outputs as in the text.
The end-to-end bound of 383.5 is vacuous at sizes that can be enumerated (it needs n - 2k of several hundred);
it was tested link by link (T6 to T9), not as a whole.

### Verdict

Sections 380 to 387: second AI audit: no gap found (TRI-UNCOND, CUBIC-BIAS, PLANT-BIAS, DECOMP, INDUCED-FAMILY,
MULTI-STAR; conditional on R514, and for TRI-UNCOND / SUPPORT-RANK on R526 and R558, as quoted). Four MINOR
corrections annotated in the proof file. TRI-PLANT remains conditional on C1411; C1410 to C1415 are open.
A later pass should look at: Section 388 (r1524_sigma.c), 390 DEG-D-BIAS (iterated biased van der Corput: which
coordinates keep bias 1/2 after each step; the degree limit), and whether later sections quote the thresholds
828 / 1659 or the rate 0.00329.


## Audit pass 2026-12-08, run 119: Sections 388 to 391 (rounds 1524 to 1526: R567 to R569), 392.2 to 394 (rounds 1527 to 1529: R570 corollary, R571, R572) and 395 to 396 (rounds 1530 to 1531: R573, R574)

Audited commit of the proof file: 726a635 (round 1531; file head at audit time 5118708, Sections 397 and 398 not read).
Scope: Sections 388 to 396 read completely; every proved lemma rechecked by hand and by independent code.
Not audited: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (R570; only the corollary quoted in 392.2), the conjectures
C1416, C1417, C1418 (consistency remarks only), the Kaufman-Lovett theorem (quoted; existence of the paper and the
content of its abstract confirmed by a web search, paper not read), Sections 397 onward.

### Findings, first unit (388 to 391)

- 388.1 SIGMA-SCALING (numerical): OK. Own implementation reproduces the table within sampling variation. MINOR:
  seed not recorded (seed 1524 does not give the printed digits); rate 0.00531, text 'roughly 0.0054'.
- 390.1 DEG-D-BIAS: OK. Steps checked: coordinatewise law of the directions; bias 1/2 is absorbing; tower of
  exponents by (E|b|)^2 <= E|b|^2; matrix of the (d-2)-fold derivative = sum over bijections; last step uses only
  that the coordinates of U are uniform under nu_(h') for every h'. Holds for deg Q <= d.
- 390.2 F275: OK (statement about the bound).
- 391.1 DEG-D-PLANT: ERROR (constant). '(1 + o(1))' is false for d >= 4 at fixed p: the conditioning probability is
  c_d^(C(k,2)) with c_d = prod_(j <= d-2) (1 - s_j); s_2 = 0.0467, s_3 = 0.0012 at p = e^(-2). The rank loss
  2 C(k,2) is unnecessary (it is 0). Corrected: |bias P_K|^(2^(d-2)) <= c_d^(-C(k,2)) E 2^(-rank M[U,U]/2).
  Counterexample to the display as printed (with o(1) = 0): d = 4, |E(K)| = 1, P = (x_e + 1) C, C dense random
  cubic on 60 other coordinates: left side 1, right side 0.9655 +- 0.001 (limit 1 - s_2 = 0.9533).
  Repaired in the proof file (annotation and Auditor revision of run 119).
- 391.2 conditional corollary: GAP, not repaired (hypothesis undefined, dichotomy of the wrong form, constant
  insufficient for d >= 4). Superseded by 396.4. No later section uses 391.2 (grep R569, DEG-D-PLANT, 391.).
- 391.3 F276: OK; author script re-run, identical output; density of U is 0.271.

### Findings, second unit (392.2 to 394)

- 392.2: thresholds 1661 / 3323 and rate 0.001386 confirmed; cleanness of the multi-star in t_K checked.
- 393.2 clean stars: OK. 393.3 STS-SIGMA (i), (ii): OK; exhaustive at m = 4, sampled m = 5 to 9.
  Closed bound of 393.3: OK. 393.4 even-case reduction: rederived, OK; dimension formula verified at m = 4.
  Extra data: at m = 4 the minimum of sigma - |S| over even nonempty S is -9.
- 394.1 COSET-BLOCK: OK; exhaustive at m = 4 (8,954,880 cases), sampled m = 5, 6.
- 394.2 RM-EVENT: OK; MINOR: codimension on the free coordinates is exactly D_r for r <= m - 1.
- 394.3 STS-BIAS: OK; balance rho = 0.2271. Planted corollary OK; MINOR: embedding into the edge variables
  (2^m - 1 is triangular only for m = 1, 2, 4, 12).
- 394.4: table recomputed; MINOR: 'ln of bound' is ln(2 max(terms)).

### Findings, third unit (395 to 396)

- 395.1 BLOCK-BIAS, 395.2 COUPLING-D, 395.3 LOW-R3: OK. 395.4 R3-REDUCTION: OK as a conditional statement
  (C1417 plus the quoted theorem). Remark on r3 under substitution: OK.
- 396.1 SPARSE-VDC: OK, null and planted; no conditioning, so no factor of the 391.1 type.
- 396.2 TRI-GROUP: OK; phi(3), phi(4), phi(5) recomputed from integer counts with 40-digit decimals; thresholds
  295 / 585 confirmed (margin 3 percent); single-star constants 1.0861, 1.0422, 0.005394, 436, 863 rederived.
- 396.3: own Monte Carlo agrees in order of magnitude (n = 20: 0.0018 +- 0.0003 against 0.0032; heavy tail).
- 396.4: OK as conditional statements; MINOR: rho_d undefined.

### Tests run

python3 audits/scripts/audit_r1524_r1526_degd.py
    V1 matrix of D_h1 D_h2 Q (brute force vs bijection formula), 320 cases: mismatches = 0
    V2 DEG-D-BIAS d = 4, N = 7, 16 polynomials: max |bias|^4 / E 2^(-rank/2) = 0.9999
       first 4: max |bias|^4 / E|E_nu2 (-1)^Q2| = 0.9998; max pointwise |E_nu2| - 2^(-rank/2) = 2.0e-15
    V3 DEG-D-PLANT (corrected form), 14 cases: max ratio 0.8964; identity error 3.2e-14;
       DEG-D-BIAS for P_K itself: max ratio 0.9958
    V4 P = (x_0 + 1) C: E[2^(-(rank - 2)_+/2) | a direction hits 0] = 0.03448 +- 0.00226 (min rank 4, 600 samples);
       right side of 391.1 with (1 + o(1)) = 1: 0.9655 < 1; s = 0.2340, s_2 = 0.0467, s_3 = 0.001199; product 1.0502
    V5 N = 250: 0.542 (0.400) | 0.965 (0.946) | 0.984 (0.981);  N = 500: 0.616 (0.520) | 0.958 (0.945) | 0.991 (0.990)
       N = 1000: 0.618 (0.591) | 0.979 (0.971) | 0.996 (0.996); N = 2000: 0.607 (0.524) | 0.965 (0.959) | 0.998 (0.998)
python3 audits/scripts/audit_r1527_r1529_sts.py
    W1 row description vs definition: 0 mismatches; m = 4 exhaustive: 0 violations of (i), (ii); min even -9
       p = e^-2: 0.7564 <= 0.9434 <= 0.9712; p = 0.1: 0.8847 <= 0.9794 <= 0.9898; p = 0.25: 0.2776 <= 0.6548 <= 0.8215
    W2 m = 5 .. 9: odd |S|: sigma = |S| - 1 always; even histograms {-3: 2, -2: 13, -1: 198}, {-2: 2, -1: 203},
       {-1: 149}, {-1: 99}, {-1: 26}
    W3 COSET-BLOCK m = 4: 8954880 cases, 0 violations, equality in 128725; m = 5: 29578, 0; m = 6: 36396, 0
    W4 m = 4: r = 1: 1024 sets, codimension 5, probability 0.0399 <= 0.344; r = 2: 16 sets, codimension 11,
       0.0184 <= 0.0695; m = 5: codimensions 6, 16
    W5 table of 394.4: r = 1, 2, 3, 4, 4, 6, 8; ln bound -2.049, -5.69, -45.75, -366.4, -3453, -93840, -2.403e7;
       m = 4: 0.9434 <= 1.3265, 1.0725, 1.0374; H(0.2271) = 0.7729
    W6 c_3 = 0.994472; 1661 (0.10022 at 1660, 0.09994 at 1661); 3323 (0.01002, 0.00999); rate 0.001386
    W7 even-case reduction: dim{t1} = |S| - sigma_h in 701 of 701; histogram {1: 289, 2: 235, 3: 131, 5: 45, 7: 1}
python3 audits/scripts/audit_r1530_r1531_sparse.py
    X1 COUPLING-D identity errors 3.9e-15 (null), 5.8e-15 (planted)
    X2 LOW-R3: max sum|Phi^|/2^(c/2) = 1.0000; 0 violations in 40; identity P = (x_w + 1) dP/dx_w + P_(w=1): 0 mismatches
    X3 SPARSE-VDC: d = 2: 1.0000 / 1.0000; d = 3: 0.7874 / 0.6383; d = 4: 0.6556 / 0.7938 (null / planted)
    X4 phi(3) = 0.991324367382, phi(4) = 0.967394746406, phi(5) = 0.923893438640; m >= 59 and m >= 117;
       K_5: |bias_p t|^2 = 0.912757; K_6: |bias_p| = 0.9159; star: beta = 0.989271, 1.0861, 1.0422, 0.005394, 436, 863
    X5 n = 12: 0.26509 +- 0.01630; n = 16: 0.04844 +- 0.00593; n = 20: 0.00175 +- 0.00032
Author scripts re-run: r1524_sigma (seeds unknown, consistent), r1526_k4.py, r1528_sts_exact.py, r1529_stsbias.py,
r1530_coupling3.py (165 s): outputs as in the text. Not re-run: r1525_degd.py, r1528_sts.py, r1531_exactgroup.py,
r1531_sparsevdc.py (replaced by own code).

### Verdict

Sections 388 to 396: second AI audit: gap repaired in 391.1 (R569: corrected factor c_d^(-C(k,2)), no rank loss);
OPEN GAP in the conditional sketch 391.2 (superseded by 396.4, nothing depends on it); no gap found in
DEG-D-BIAS, STS-SIGMA, COSET-BLOCK, RM-EVENT, STS-BIAS, BLOCK-BIAS, COUPLING-D, LOW-R3, R3-REDUCTION (conditional),
SPARSE-VDC, TRI-GROUP. A later pass should look at: Section 397 TRI-QUAD (R575, claims adv exp(-Omega((n - k)^2))
for triangle parity: the conditioning on shared edges and the three-part block structure), Section 398 (R576),
and proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (138 lines) against the audited sections, in particular that it does
not quote 391.1.

## Audit pass 2026-12-08, run 120: Sections 397 and 398 (rounds 1532, 1533: R575 TRI-QUAD, R576 DET-ENTRY / K4-SPARSE, C1419, C1420)

Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 2e9dffd (last research commit touching the file),
Sections 397 and 398 (about 95 lines), read completely. Interface re-read: 396.1 SPARSE-VDC (audited in run 119).

### Findings by statement

- 397.1 (setting). OK. For d = 3 SPARSE-VDC gives |bias|^2 <= E 2^(-rank/2); the quadratic part of D_h of the
  planted polynomial comes only from its cubic part (triangles with no edge in E(K)), restricted to S'.
- 397.2 (block structure). OK. Rows and columns are disjoint subsets of S'; a = a' is forced; entry h_vc; the three
  edge families A-B1, B1-B2, A-B2 are disjoint and avoid E(K), hence the independence. Test Y1.
- 397.3 RANDOM-RANK. OK (the proof gives the sharper C(r,t) (1 - p)^((c - t + 1)(r - t))). Test Y2 (exact).
- 397.4 TRI-QUAD. OK. Steps (i) to (v) listed in the annotation; constants 0.000499 and 2.774e-5 confirmed. The
  result is consistent with the trivial lower bound E 2^(-rank/2) >= P(S empty) = (1 - 2p)^C(n,2).
- 397.5 table. Reproduced. MINOR: crossover sentence (not monotone; all n - k >= 621, first 534).
- 397.6. Not re-run. 397.7 C1419: programme statement, not tested.
- 398.1 DET-ENTRY. OK. Test Y4.
- 398.2 K4-SPARSE. Numerical; row n = 30 reproduced (Y5); derived columns confirmed arithmetically; MINOR on the
  small-sample estimate of a heavy-tailed mean.
- 398.3 C1420. ERROR in the statement (planted case with n - k small: functional = 1 for k >= n - 1, Y6);
  corrected to (n - k)^2 in the planted case; exponent 2^(C(s,2) - 2).
- 398.4. MINOR: s <= 2 (log2 n)^(1/2).

### Tests

python3 audits/scripts/audit_r1532_r1533_triquad.py   (1 s)
    Y1 block structure: violations 0 of 200 samples; rank M[S',S'] > sum of block ranks in 200
    Y2 RANDOM-RANK exact: all cases hold, max ratio lhs/rhs = 0.2266
    Y3 constant (3p^2/16) ln(1/(1-p)) = 0.000499 ; /18 = 2.774e-05
       n-k=  600 w= 200 ln E-bound=    -9.7 (term1 -9.7, term2 -270.3) ln adv=    -4.8  TRI-GROUP -4.7
       n-k= 1000 w= 333 ln E-bound=   -41.8 (term1 -41.8, term2 -928.8) ln adv=   -20.9  TRI-GROUP -7.9
       n-k= 2000 w= 666 ln E-bound=  -188.9 (term1 -188.9, term2 -4271.4) ln adv=   -94.4  TRI-GROUP -15.8
       n-k= 3000 w=1000 ln E-bound=  -447.2 (term1 -447.2, term2 -9843.8) ln adv=  -223.6  TRI-GROUP -23.7
       n-k= 5000 w=1666 ln E-bound= -1314.1 (term1 -1314.1, term2 -27652.1) ln adv=  -657.0  TRI-GROUP -39.6
       first n-k where TRI-QUAD < TRI-GROUP: 534 ; last n-k where it is not: 620 ; number of failures in between: 47
       failures >= 560: [579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 594, 595, 596, 597, 598, 599, 610, 611, 612, 613, 614, 615, 616, 617, 618, 619, 620]
       n-k=600 best gamma 0.002 ln E-bound -11.3
       n-k=1000 best gamma 0.001 ln E-bound -44.8
    Y4 DET-ENTRY: mismatches 0 of 300
    Y5 K4-SPARSE n=30: mean |S| 114, mean cliques 8.5, mean rank 11.4, ranks [4, 6, 6, 8, 8, 10, 10, 10, 10, 12, 12, 12, 12, 14, 14, 14, 16, 16, 16, 18], ln E -3.16
       expected number of cliques (2p)^6 C(n,4) = 10.8
    Y6 triangles of K_8 with no edge inside a 7-clique K: 0 (so M = 0, functional = 1, for every n when k = n - 1)

### Verdict

Sections 397 and 398: second AI audit: no gap found in R575 (TRI-QUAD, RANDOM-RANK) and in DET-ENTRY; the statement
of conjecture C1420 was false in the planted case for small n - k and is corrected by annotation. A later pass
should look at: Section 399 (summary R577) together with Section 7 of proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md,
Section 400 K4-STAR (R578: Lemma CONDITION, PARTIAL-VDC, RANDOM-RANK-MASKED), Section 401 K4-PLANE.

## Audit pass 2026-12-08, run 120, second unit: Section 400 (round 1535: R578 K4-STAR, C1421)

Audited version: Section 400 as of commit 2e9dffd (HEAD of the research session at audit time), read completely.

### Findings by statement

- 400.1 CONDITION. OK. 400.2 PARTIAL-VDC. OK (Cauchy-Schwarz on the average over z_U). Test Z2.
- 400.3 RANDOM-RANK-MASKED. OK. Test Z3 (exact).
- 400.4 K4-STAR. OK. Steps 1 to 5 and the seven-term bound checked one by one (list in the annotation): degree 3 in
  the star variables, coefficients Gamma iid Bernoulli(p) on edges disjoint from the star, block entry
  Gamma_ab kappa(a, b), independence of mask and kappa, law of kappa(a, .) given X_a, stochastic domination in the
  size events, choice of rows and columns independent of the mask, Jensen. Test Z1 (brute force).
  Remark recorded: a bound obtained with parts of size w' is valid for all larger n - k.
- 400.5 table. Reproduced without scipy. MINOR: first n - k with bound <= 0.1 on the author's grid is 3688, not 3718.
- 400.6 C1421. Conjecture, not tested.

### Tests

python3 audits/scripts/audit_r1535_k4star.py   (2 min)
    Z1 conditioned 4-clique parity: violations 0 in 150 samples (nonzero block entries seen: 27 )
    Z2 PARTIAL-VDC: |bias|^2 <= E_hC |bias D_h F| <= E_hC 2^(-rank/2) in all 60 cases; max ratio 0.2000
    Z3 RANDOM-RANK-MASKED exact: holds in all 156 cases, max ratio 0.1231
    Z4 n-k= 2000 w= 666 pi1=0.234 terms 1e-17 0.007 0.00053 0.043 0.003 3.1e-20 0.062 sum 0.116 adv 0.34
    Z4 n-k= 4000 w=1333 pi1=0.397 terms 2.1e-33 1.4e-12 1.9e-06 0.003 3e-10 7.8e-193 0.00024 sum 0.0032 adv 0.0566
    Z4 n-k= 8000 w=2666 pi1=0.484 terms 1.3e-64 4.7e-23 4.8e-11 5.5e-06 3.4e-27 0 6.6e-10 sum 5.51e-06 adv 0.00235
    Z4 n-k=16000 w=5333 pi1=0.500 terms 1.5e-126 4.3e-44 2.9e-20 1.1e-11 3.6e-57 0 1.1e-19 sum 1.1e-11 adv 3.32e-06
       author's grid, own tails: adv bound at 3717: 0.0940, at 3718: 0.0940; first n-k <= 0.1 in [3600, 4000]: 3688; later failures: 0
    separate scan of w = 1150 to 1239: first w with bound <= 0.1 is 1229 (0.0989; 0.1015 at 1228), none above it fails
Author script re-run: experiments/s41/r1535_k4star.py (2 s): output as in the text.

### Verdict

Section 400: second AI audit: no gap found. A later pass should look at: Section 401 K4-PLANE (R579: independence
of the blocks glued along a projective plane, and that the conditioned polynomial is cubic), 402 KS-STAR /
BIASED-SZ, 403 CLIQUE-PACK (Janson) / KS-GROW, 404 JOIN-PATTERN; Section 399 with WRITEUP_LOWDEG_PLANTED Section 7.

## Audit pass 2026-12-08, run 120, third unit: Section 401 (round 1536: R579 K4-PLANE, C1422)

Audited version: Section 401 as of commit 2e9dffd, read completely. Interface: Section 400 (audited in the same run).

### Findings by statement

- 401.1 construction. OK (Bertrand; union bound threshold 1510 exact for this estimate; P2).
- 401.2 (cubic). OK: bipartite and C4-free, at most 3 free edges on 4 vertices; types line star, point star, path.
- 401.3 (block diagonal). OK: both cases checked by hand and by brute force (P1).
- 401.4 (independence, bound). OK; monotonicity of g in the part sizes is implicit and holds (annotation).
  adv <= g(floor((q + 1)/4))^((q^2 + q + 1)/2) = exp(-Omega(q^3)) = exp(-Omega((n - k)^(3/2))).
- 401.5 table. Reproduced (P3). 401.6 C1422: conjecture, not tested.

### Tests

python3 audits/scripts/audit_r1536_k4plane.py   (4 s)
    P1 q=2: violations 0 in 40 samples; nonzero block entries 3; cubic monomial types {'line star': 28, 'point star': 31, 'path': 290}
    P1 q=3: violations 0 in 15 samples; nonzero block entries 9; cubic monomial types {'line star': 59, 'point star': 55, 'path': 567}
    P1 q=5: violations 0 in 2 samples; nonzero block entries 14; cubic monomial types {'line star': 126, 'point star': 102, 'path': 897}
    P2 union bound: q=1509: 1.0085, q=1510: 0.9994, q=1601: 0.4354
    P3 q= 1601 prime=True 2(q^2+q+1)=5129606 w=400 g(w)=1 ln adv=0
    P3 q= 2503 prime=True 2(q^2+q+1)=12535026 w=626 g(w)=0.1474 ln adv=-6e+06
    P3 q= 3511 prime=True 2(q^2+q+1)=24661266 w=878 g(w)=0.02962 ln adv=-2.17e+07
    P3 q= 5003 prime=True 2(q^2+q+1)=50070026 w=1251 g(w)=0.008019 ln adv=-6.04e+07
    P3 q= 8009 prime=True 2(q^2+q+1)=128304182 w=2002 g(w)=0.000132 ln adv=-2.87e+08
    P3 q=12007 prime=True 2(q^2+q+1)=288360114 w=3002 g(w)=2.067e-06 ln adv=-9.44e+08

### Verdict

Section 401: second AI audit: no gap found. A later pass should look at: Section 402 (R580 KS-STAR for fixed s and
Lemma BIASED-SZ: the depth s - 3 van der Corput with biased coefficients and the exponent 2^(3-s)), Section 403
(CLIQUE-PACK by Janson with growing clique size, KS-GROW: uniformity of constants in s), Section 404 JOIN-PATTERN,
Section 399 with Section 7 of proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md.


## Audit pass 2026-12-08, run 121: Sections 402 to 405 (rounds 1537 to 1540: R580 KS-STAR / BIASED-SZ, R581 CLIQUE-PACK / KS-GROW / ROW-ESCAPE, R582 JOIN-PATTERN, R583 MM-WITNESS)

Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 5632e25 (repository HEAD 5632e25), lines 14631 to 14751
before the auditor notes. Read completely, line by line. Sections 400.1 to 400.4 (audited in run 120) reread for the
interface (PARTIAL-VDC, RANDOM-RANK-MASKED, the definition of Gamma, p = e^(-2), membership probability 2p).

Findings by statement:
- 402.1 BIASED-SZ: OK. Rederived; tight on monomials. Test A1.
- 402.2 KS-STAR (fixed s): OK. Checked the degree count after star conditioning, the legitimacy of s - 3 iterated
  partial van der Corput steps, the determinant formula for the entry (only the top part contributes; U inside C_x),
  the independence structure (mask on A x B; b-C edges; Gamma[C]; star; h), the packing and the constant
  c_s = (ln 2) p^(s-2)/(3 * 2^(s-1)).
- 402.3, 402.4: OK; MINOR: 'about 4e-4 for s = 5' should be 1.07e-4 (or 3.1e-4 for (p/2)^3).
- 403.1 CLIQUE-PACK: OK. Janson convention consistent (ordered pairs). The bound on Delta/mu^2 has a spare factor
  1/2 and 1/i!. MINOR: the lemma needs j >= 3; in the packing it is applied on w/2 vertices. Test A5 (exact
  Delta/mu^2 for m up to 1e12).
- 403.2 KS-GROW: OK. The range of j has a constant-factor margin (ratio <= 0.743 (1 - eps)) against the range of
  CLIQUE-PACK on halves of C_x; s = 4, 5 need the trivial packings (j = 1, 2), not the lemma. MINOR: the row term is
  exp(-Omega(p^(s-2) w/s)), a factor s weaker than displayed; absorbed in the final n^(eps - o(1)). MINOR: F275 limit
  is 2 log2 n + 1; crossing at n = 1.5e18.
- 403.3 ROW-ESCAPE: OK. Test A6 (exact, 730 cases, equality attained).
- 403.4 (C1425, conjecture): MINOR/wording: 'N_H(v) is a clique' with v of maximum degree forces a component
  K_(Delta+1); for connected H this is only the clique, and for disconnected H (K_4 plus K_(1,3)) the claimed
  factorization fails because x can also play the other vertex of degree Delta. Not used later.
- 404.1 LEADING-VARIABLE: OK.
- 404.3 JOIN-PATTERN: OK. The key step (the a-monomial of U* has coefficient det[h(U*)] g(b), and g has the
  W0-monomial with coefficient 1) rederived with a shorter argument: any copy G' of G_1 on {b} cup U* with b-edges W0
  and G' - b inside Gamma[U*] has e(G' - b) = e(F), hence G' - b = Gamma[U*]: unique. Tests A2 (5404 cases), A3 (75
  graphs), A4 (span condition dim V_a >= T on 76 random instances, entries computed from the definition).
- 405.2 MM-WITNESS: OK. Monomials with two coordinates in one image are not excluded by cleanness but do not enter
  the row x column block. Planted discard count and sub-witness cleanness checked.
- 405.3: (i), (ii) OK (test A7); (iii) MINOR: dense random cubics have no witness beyond (3 log2 N)^(1/4), not
  'constant size'.
- 405.4 C1426: conjecture, not tested.

Tests: python3 audits/scripts/audit_r1537_r1540_star.py (5 s). Output:
  A1 BIASED-SZ: 4000 random polynomials, min P(f=1)/p^D = 1.0000 (>= 1), tight on monomials
  A2 JOIN-PATTERN Step 5: coefficient of the W0 monomial of g(b) is 1 in all 5404 cases (G_1 on 2..5 vertices, every u2)
  A3 JOIN-PATTERN Step 2: top coefficient = number of copies of G_0, 75 graphs G_1 on 1..4 vertices
  A5 CLIQUE-PACK: 50 (m, eps, j): max exact(Delta/mu^2)/sum q0^i/i! = 0.005, max exact/q0^2 = 0.002; mu > m^(1+eps) always
  A6 ROW-ESCAPE: 730 exact cases, max P(rank < t)/P(Bin(r, p^D) < t) = 1.0000
  A7 MM-WITNESS: STS m = 6 witness w = 3 clean (27 mixed lines = the MM triples), block entry = h_(x+z)[y = y1] in 50
     samples; triangle n = 9: 27 mixed triangles; STS lines inside the images with two points in the row image: 6
  A8 c_4 = 5.29e-4, c_5 = 3.58e-5; prod (1 - 2^-i) = 0.28879; ln(2 e^2) = 2.6931; crossing ln n = 41.86
  A4 JOIN-PATTERN span condition: 76 instances (Delta = 4, 5), violations of dim V_a >= T: 0, equality in 27

Not checked: the experiments of rounds 1537 to 1540 (none is quoted in the proofs); conjectures C1423 (now a lemma),
C1424, C1425, C1426; no Monte Carlo of the actual rank of M_h for s >= 5.

Verdict: second AI audit: no gap found (Sections 402 to 405). Twelve annotations and one Auditor revision section
in the proof file; nothing appended to the shared files (MINOR only).
A later pass should look at: KS-GROW with explicit constants (n_0(eps)); JOIN-PATTERN for a pattern on 6 vertices by
Monte Carlo of the rank; Section 406 onward.


## Audit pass 2026-12-08, run 121, second unit: Sections 406 to 411 (rounds 1541 to 1546: R584 RANK-DELETION / LOCAL, R585 AVG-DELETION, R586 SPLIT-PIVOT / XOR-AMPLIFY, R587 summary, R588 BIAS-COMPARE / C1429-FULL, R589 DIRECT-NULL)

Audited version: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit edb4902 (the auditor commit of unit 1; research HEAD
5632e25). Read completely. Interfaces reread: Section 395 (definition of r3, COUPLING-D), Section 363 statement of
MIXED-PIVOT and Corollary 3.3 of the write-up (audited in run 116), Section 400.2 PARTIAL-VDC (run 120).

Findings by statement:
- 406.1 RANK-DELETION: OK. 406.2 LOCAL: OK. 406.3: experiment not rerun; last column checked for triangle parity.
- 407.1 AVG-DELETION: OK; the proof gives the stronger form with E 2^(-rank) under the square root. 407.2: OK.
  407.3: experiment not rerun; loss factors 2.44, 5.95 confirmed.
- 408.1 SPLIT-PIVOT: OK (law of S2 given (S1, h); MIXED-PIVOT on the fixed block; constants). Planted sketch made
  explicit: factor (1 - q'^2/2)^(-C(k,2)).
- 408.2 XOR-AMPLIFY: the lemma for a fixed T and iid Bernoulli(rho) directions is OK. GAP in the 'In particular'
  clause and in the reduction of 408.3: the law of (h, T) inside Psi is 'h uniform on S1, T = complement of S1', so
  (a) XOR of copies independent given S1 is uniform on S1 again, (b) XOR of independent copies of (S1, h) needs the
  intersection of the row sets (density (1 - q_1)^m) and the row set is never independent of the directions.
  C1429 (independent T of density >= 1 - p, iid Bernoulli(rho) directions) is therefore not applicable.
  Repaired by a direct argument (Markov twice): Psi >= eta implies E_(u uniform in F2^(S1)) 2^(-rank M_u[T,T]) >=
  (eta/4) 2^(-r), r = ceil(2 ln(4/eta)/ln(1/(1 - q'^2/2))), for S1 in a set of probability >= eta/2. This is the
  partitioned quantity of 410.3; the chain ends in C1430. Low impact: 410.3 / F289 already work with the partitioned
  form and 411 supersedes the chain for the null side; the registry row R586 and the summary 409 still state the
  reduction to C1429.
- 408.3: citation remark (U^3 inverse over F2: Samorodnitsky; Green-Tao is for odd order), sources not read.
- 408.4: experiment not rerun; the column ln(Psi)/N is consistent with the mean ranks.
- 410.1 BIAS-COMPARE: OK (Bogolyubov quoted). 410.2 C1429-FULL: OK given the cited theorems. 410.3: MINOR
  (BIAS-COMPARE not needed: rho = 1/2 on S1 already).
- 411.1 DIRECT-NULL: OK given Kaufman-Lovett; MINOR: one direction only, 'equivalent' in the title and in the
  registry row should be 'implied by'. 411.2: experiment not rerun; roots 0.86 to 0.88.

Tests: python3 audits/scripts/audit_r1541_r1546_deletion.py (6 s; exact enumeration, n = 5, N = 10). Output (abridged):
  B5 constants: (1+3q)^(3/2) = 2.44, (1+3q)^3 = 5.95; L_K/2 = 45, 114, 138; 411.2 roots 0.863, 0.859, 0.858, 0.865, 0.880
  B3 LOCAL: 12 cases, max adv / P(E(K) meets W) = 0.865
  B4 BIAS-COMPARE: identity Lambda_rho = E lambda^|w| holds (max error 4.1e-15, 8 cases); dim <= 2 max weight on 3000
     random subspaces (violations 0)
  B2 SPLIT-PIVOT: |bias_p P|^2 <= Psi for 4 cubics (max ratio 0.927); Corollary 3.3 on 24 fixed matrices: max ratio
     1.000; q' = 0.1565, base = 0.98775, p/2 = 0.0677
  B1 RANK-DELETION / AVG-DELETION: 4 cubics x k = 2, 3, 4: planted / RANK-DELETION bound 6.4e-2 to 2.0e-24;
     planted / AVG-DELETION bound 0.169 to 0.735; |bias|^2 <= functional in all cases

Not checked: experiments r1541 to r1546; the cited theorems; Sections 8 and 9 of
proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (row 26c-43), which repeat the reduction to C1429 and need the same note.

Verdict: R586 reduction (408.2 / 408.3): second AI audit: gap repaired. R584, R585, R586 (SPLIT-PIVOT), R588, R589:
second AI audit: no gap found (R588 C1429-FULL and R589 conditional on quoted theorems).
A later pass should look at: write-up Sections 8, 9 against this note; the quoted theorems in the literature;
Section 412 onward.


## Audit pass 2026-12-08, run 122: Sections 412 to 418 (rounds 1547 to 1553: R590 R3-CORR / PIVOT-SUM, R591 GENERAL-PIVOT, R592 WEIGHT-AVERAGE / PIVOT-BIAS, R593 PIVOT-BOGOLYUBOV / COMPRESSION-DECOMP, R594 PIVOT-KL-TRI, R595 RAINBOW, R596 U3-FIX-INVARIANCE / INVERSE-COMPARE)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 0b59851 (Sections 412 to 418, read completely, with
408.1, 410 and 411 for the interfaces). Not read: Kaufman-Lovett, Bogolyubov, the U^3 inverse theorem (quoted).
Conventions checked at the interfaces: bias_p with p = q/2 and P_S = P with the coordinates outside S set to 0
(COUPLING-D is an exact identity before the absolute value, X5); MIXED-PIVOT in the form
E 2^(-rank M[S,S]/2) <= (1 - q^2/2)^(rank M/2); r3 = least c with P = Phi(G_1, ..., G_c), deg G_i <= 2.

Findings by statement.
- 412.1 R3-CORR: OK. 412.2 PIVOT-SUM (uniform bound and random restriction): OK.
- 413.1 GENERAL-PIVOT: OK; MINOR (vacuous parenthesis about monomials with one coordinate in B). Valid for any
  superset of B, which 414.2 and 417.1 use.
- 414.1 WEIGHT-AVERAGE: OK. 414.2 PIVOT-BIAS null and planted: OK. A2(S) depends on S cap A only.
- 414.2 Corollary: ERROR, repaired. 'E lambda^(|A2(S)|) = exp(-Omega(gamma q^2 E|A2(S)|))' fails for a hub pivot
  (pivots a_1..a_m, hub h, monomials x_(a_i) x_h y_i): the left side is >= q. Repair: pivot subset A' with no two
  pivots in a common monomial, |A'| >= |A|/(D + 1); then |A2(S)| = Bin(|A'|, q) and the bound is
  (1 - q(1 - lambda))^(|A'|) <= exp(-q^3 min(gamma, 1)|A'|/4).
- 414.3: table reproduced; MINOR: rows average 5, 6, 2, 13 of 20 trials (A2 empty discarded); unconditional mean
  |A2| is 0.40, 0.40, 0.20, 0.90.
- 414.4 C1433: ERROR in the statement of the conjecture (disjoint monomials padded with free coordinates).
- 415.1, 415.2: OK (count 2s + 2e + 1). C1434: probably a consequence of analytic versus partition rank for
  3-tensors; not verified.
- 416.1, 416.2: OK (constants 0.97854, 31.95).
- 417.1 RAINBOW: OK. 417.3 C1436: ERROR in the statement (dense cubics: A2 empty, restricted sub-cubic is 0).
  Auditor lemma RAINBOW-BOX: |bias_unif P|^8 <= bias_unif(P_rainbow(chi)); p-biased consequence with (eps/2)^8;
  corrected conjecture C1436'.
- 418.1, 418.2, 418.3: OK. MINOR: Lambda_(1/2) <= Lambda_rho <= Lambda_(1/2)^kappa; BIAS-COMPARE superseded.
- C1432, C1435, C1437: conjectures, not tested.

Tests. Command: PYTHONDONTWRITEBYTECODE=1 python3 audits/scripts/audit_r1547_r1553_pivot.py (2 s). Output:
X1 R3-CORR: 200 random (Phi, G), c = 3, n = 6: violations 0
X2 PIVOT-SUM: 60 pivot sums x 40 quadratics: violations 0 max ratio bias/bound 0.285
X3 GENERAL-PIVOT: 450 (F, q1) pairs: violations 0, max ratio 0.429
X4 WEIGHT-AVERAGE: all subspaces of F2^5, 4 values of lambda: violations 0
X5 PIVOT-BIAS: 25 cubics x 3 q: violations 0, max ratio 0.937; per-S violations 0; coupling identity error 4.4e-16
X6 hub: |A| = 101, E|A2| = 19.7, E lam^|A2| = 0.7157 (>= q = 0.27), exp(-(1-lam) E|A2|) = 6.98e-01
X6 hub: |A| = 1001, E|A2| = 197.1, E lam^|A2| = 0.2753, exp(-(1-lam) E|A2|) = 2.75e-02
X6 hub: |A| = 10001, E|A2| = 1971.0, E lam^|A2| = 0.2700, exp(-(1-lam) E|A2|) = 2.51e-16
X7 constants: p = 0.13534 q = 0.27067 lambda2 = 0.97854 t = 31.95 kappa1 = 0.00889
X8 tripartite identity max error 0.0e+00; box inequality |bias P|^8 <= bias(P_rainbow): violations 0 (max ratio
   7.95e-08); p-biased form violations 0; negative rainbow bias 0
X9 INVERSE-COMPARE: max of Lambda_rho - Lambda_half^kappa over 48 cases: -1.88e-02 (must be <= 0)
X10 dense random cubic N = 30 / 60 (density 0.5), N = 60 (density 0.05): A2 empty in 60 of 60 colourings
X11 disjoint monomials m = 20 / 40: pivot functional >= 0.6922 / 0.4792 for every pivot set and every N
Author scripts rerun: experiments/s41/r1549_rankweight.py, r1552_tri_check.py, r1553_invcompare.py (tables
reproduced exactly). Weakness of the tests: X8 box inequality is far from tight on random cubics (ratio 8e-08),
so it would not detect a wrong exponent; the proof is three Cauchy-Schwarz steps and was checked by hand.

Verdict: R590, R591, R592 (lemma and theorem), R593, R594, R595, R596: second AI audit: no gap found (R594, R595
conditional on quoted theorems). Corollary of 414.2: second AI audit: gap repaired (statement corrected).
Conjectures C1433 and C1436: false as stated (counterexamples above); C1436' proposed.
A later pass should look at: a tight test of RAINBOW-BOX (trilinear P); whether the research session took over
C1436' and the corrected corollary; C1437 (no test yet); the literature claim behind the C1434 remark;
Section 419 onward.


## Audit pass 2026-12-08, run 123: Sections 419 to 424 (rounds 1554 to 1559: R597 summary, R598 SPARSE-CUBIC / LOCAL-QUAD, R599 PRIVATE-RANK / PRIVATE-PIVOT, R600 INDUCED-MATCHING / THREE-EDGE, R601 RANDOM-DENSE, R602 TENSOR-POWER / CONV-CUBIC)

Audited commit of the proof file: 54099fa (round 1559; the file was at fe4df98 after the rebase, Section 425 of
round 1560 not audited). Scope: lines of Sections 419 to 424 read completely; every proved statement rederived by
hand; Section 419 is a summary (read only); 423.2 (randomized greedy table) not rerun; the cited results
GENERAL-PIVOT, MIXED-PIVOT, WEIGHT-AVERAGE, SPARSE-VDC, RANDOM-RANK, DECOMP, QUAD-THM were taken in the forms
audited in runs 118 to 122 (statements reread, not rederived).

Findings by statement.
- 420.1 amendment of PIVOT-BIAS: OK. Rederived: V = ker B (B = alternating matrix of the pivot-pivot quadratic
  part, rank 2s), bound 2^(-s) E_(c in ker B) 2^(-rank M_c/2); with rank M_c >= 2|c|, WEIGHT-AVERAGE and
  (1 - q^2/4)^2 >= 9/16 >= 1/2 give (1 - q^2/4)^m.
- 420.2 SPARSE-CUBIC: OK (ball size 1 + Delta^2; N(a_i) pivot-free and pairwise disjoint; Bin(t, q) average).
  Planted: OK; MINOR improvement: only pivots with ({a} cup N(a)) meeting E(K) need to be discarded, at most one
  per coordinate of E(K), so the loss is C(k,2) pivots rather than C(k,2)(1 + Delta^2).
- 420.3 LOCAL-QUAD: statement OK; MINOR in the proof (conditioning on E(K) cap W = empty changes the law of K, so
  eps_2(n) does not apply to the conditioned model); corrected argument with the same constant written in the
  auditor note.
- 420.4: OK (exponents checked). Title says coordinate degree, hypothesis is primal degree (factor 2).
- 421.1 PRIVATE-RANK, 421.2 PRIVATE-PIVOT: OK, including the planted loss C(k,2) (witness triples pairwise
  disjoint). MINOR: explicit constant t >= w/(8.96 Delta) for all Delta >= 2. 421.3: OK.
- 422.1 INDUCED-MATCHING: OK (null and planted). 422.2 identities (a) to (d): OK. 422.3 THREE-EDGE: OK.
- 423.1 RANDOM-DENSE: statement OK; MINOR in the proof: the middle term is not exp(-Omega(rho p^2 N^2)) (it is
  >= (1 - p)^N and the summand exceeds 1 for |Z| < 2.46/rho); corrected to exp(-pN/8) + exp(-9 rho p^2 N^2/512)
  for pN >= 9.86/rho; the theorem then holds for rho >= 10/(pN).
- 424.1 TENSOR-POWER and the explicit set: OK. 424.2 CONV-CUBIC: OK given R600. 424.3: index shift m = r + 2 in
  the comparison with the STS table.
- 424.4 conjecture C1439: not well posed as stated (false without the parenthesis: P0 + e3 has induced matching
  number 1 and unbounded r3; with the parenthesis a quantifier is missing). Round 1560 reports its refutation.

Tests: python3 audits/scripts/audit_r1555_r1559_matching.py (7 s, standard library). Output:
W1   ok   31 cubics with pivot-pivot quadratic terms, largest |bias|/bound = 0.0833
W2   ok   360 cases, largest |bias_p|/(1 - q^3/4)^t = 0.5499
W3   ok   139 rank checks, 123 null and 369 planted bias checks, max |G0| = 3, largest ratio 0.4476
W4   ok   180 null and 360 planted checks, largest ratio 0.5456
W5   ok   1774 graphs (all 1024 on 5 vertices, 750 random on 6 to 8): (a), (b), (c), (d) and the integer form of (c)
W6   ok   25 polynomials (n = 5, k = 3, p = 0.3): adv(P) <= P(bad) + E adv(P(x_W, .)), largest ratio 0.2488
W7   ok   size 6 in F2^4: True; tensor square (36 in F2^8): True; induced matching of C_4: True; exact maxima r = 1, 2, 3: [1, 2, 2]
     N=200 p=0.135 rho=0.50: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 6.851e-07, with min(1, .) = 6.848e-07, (1-p)^N = 2.531e-13, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 3.587e-02 (applicable: True)
     N=400 p=0.135 rho=0.50: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 1.287e-16, with min(1, .) = 1.287e-16, (1-p)^N = 6.404e-26, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 1.171e-03 (applicable: True)
     N=400 p=0.135 rho=0.05: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 9.714e-01, with min(1, .) = 3.246e-01, (1-p)^N = 6.404e-26, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 7.825e-02 (applicable: False)
     N=2000 p=0.135 rho=0.01: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 7.960e+00, with min(1, .) = 7.774e-02, (1-p)^N = 1.077e-126, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 2.721e-06 (applicable: False)
     N=2000 p=0.135 rho=0.05: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 2.144e-51, with min(1, .) = 2.144e-51, (1-p)^N = 1.077e-126, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 2.201e-15 (applicable: True)
     N=20000 p=0.135 rho=0.01: E[2^(Z/2)(1-rho)^(9Z^2/64)] = 0.000e+00, with min(1, .) = 0.000e+00, (1-p)^N = 0.000e+00, exp(-pN/8) + exp(-9 rho p^2 N^2/512) = 2.664e-147 (applicable: True)
W8   ok   the second term is >= P(Z = 0) = (1 - p)^N (not exp(-Omega(rho p^2 N^2))) and can exceed 1; corrected bound holds whenever p N/2 >= 64 ln 2/(9 rho)
W9   ok   P0 = 3 disjoint monomials: induced matching number 3; P0 + e3 (r3 differs by <= 1): 1
failures: 0
Author scripts rerun: experiments/s41/r1555_sparsecheck.py (15 cases, 0 violations), r1557_patterns.py (1200
graphs, 0 violations), r1559_product.py (set of size 6 and tensor square valid). Not rerun: r1556_private.py,
r1558_stsmatch.py, r1559_conv.py.
Weakness of the tests: all bias tests are on 11 to 13 coordinates with at most 4 pivots, where the bounds are far
from tight (largest ratio 0.55); they would detect a wrong structural claim, not a wrong constant. RANDOM-DENSE
was checked by hand and by evaluating the binomial sums only; no Monte Carlo over random cubics.

Verdict: R598, R599, R600, R601, R602: second AI audit: no gap found (three MINOR proof corrections annotated in
the proof file; R601 and R602 rest on SPARSE-VDC, RANDOM-RANK and R600 as audited earlier).
A later pass should look at: Section 425 onward (R603 INDUCED-DELETION / CODEGREE-INDUCED, the refutation of
C1439, C1440); a Monte Carlo check of RANDOM-DENSE at N around 40 with sparse-set sampling; whether the
tricoloured sum-free upper bound quoted in the note to 424.1 is correctly remembered.

## Audit pass 2026-12-08, run 123, second unit: Section 425 (round 1560: R603 INDUCED-DELETION / CODEGREE-INDUCED / LINEAR-INDUCED, F300 refutation of C1439, C1440)

Audited commit of the proof file: fe4df98 (round 1560). Scope: Section 425 read completely, F300 in
FAILED_APPROACHES.md and the round-1560 entry of OPEN_PROBLEMS.md read; every proved statement rederived; the
table of 425.3 (r1560_adversarial.py) not rerun.

Findings by statement.
- 425.1 INDUCED-DELETION: OK. 425.2 CODEGREE-INDUCED, LINEAR-INDUCED: OK; MINOR: the choice rho = sqrt(m/(3 X_3))
  needs X_3 >= m/3 (otherwise rho = 1 gives more); constant missing in 'exp(-k^(2 + eps/2))'; normalisation
  N = n^(1 + o(1)) against N = C(n,2) of Sections 420 to 423 (with N = C(n,2) the condition is
  D_2 <= n^(2 - 4 delta - eps)); the remark that R603 is 'mostly a restatement of R599' is not accurate (STS:
  D_2 = 1, primal degree N - 1; LINEAR-INDUCED gives nu_ind > 0.12 N^(1/2) for the projective STS).
- 425.3 / F300 (refutation of C1439): GAP, repaired. The conclusion is correct, but the argument (a) bounds
  arank, while C1439 is about r3, and (b) bounds nu_ind of the random cubic itself, while C1439 allows the removal
  of a part of bounded r3. Repair: (a) arank <= 3 r3 (slices at h in the common kernel of the linear factors have
  rank <= 2R); (b) restricted first moment: P(exists P1, r3(P1) <= B, nu_ind(P + P1) >= t)
  <= N^(3t) 2^(B(3t + C(3t,2)) - C(3t,3)) -> 0 for t = B + 2 + ceil(sqrt((2/3) log2 N)). The naive union bound
  over P1 on all N coordinates gives only O((B N^2)^(1/3)), which would not refute a polynomial f.
- 425.4 C1440: GAP in the claim 'C1440 implies the cubic case of C1373', OPEN as stated: branch (II) is a null
  bound exp(-k^(1 + eps)) and the planted half costs 2^(Theta(k^2)) with the quoted tools (AVG-DELETION). Precise
  missing hypothesis: (II') the same bound for the planted functional E_(K,S',h) 2^(-rank M_h[S',S']/2), or
  (II'') E_K Phi(D_K) <= exp(-k^(2 + eps)). With either, the implication is complete (DECOMP factor 2^R,
  R = n^(o(1))). MINOR: OPEN_PROBLEMS.md says 'second branch' for the matching case; it is branch (I).

Tests: python3 audits/scripts/audit_r1560_deletion.py (1 s, standard library). Output:
V1  ok   499 (cubic, matching) pairs, 125 linear; max over rho of the deletion bound minus exact nu_ind: largest 0.000 (must be <= 0)
V2  ok   2^n E 2^(-rank), uniform alternating of order n = 1..6: 2.000 2.500 2.750 2.875 2.938 2.969
V3  ok   24 cubics of r3 <= R (R = 1, 2), N = 8: arank <= 3R, largest arank/(3R) = 0.950
V4  ok   N=1000 B=0 t=5 log2(prob bound)=-320; N=1000 B=5 t=10 log2(prob bound)=-1474; N=1e+06 B=0 t=6 log2(prob bound)=-476; N=1e+06 B=20 t=26 log2(prob bound)=-13031; N=1e+09 B=100 t=107 log2(prob bound)=-284324
failures: 0
Author script rerun: experiments/s41/r1560_deletion.py (1170 matchings, 0 failures).
Weakness of the tests: the repaired refutation is a probabilistic statement for large N; V4 only evaluates the
bound, V2 and V3 check the two ingredients of r3 >= N/6 at small size. The arank >= N/2 step of F300 (uniform
alternating principal submatrix of order N - 1 for every h != 0) was checked by hand: the coefficient of the
triple {a, b, c}, a in supp(h) fixed, enters only the entry (b, c) of the submatrix on [N] - {a}.

Verdict: R603 (INDUCED-DELETION, CODEGREE-INDUCED, LINEAR-INDUCED): second AI audit: no gap found. F300
(refutation of C1439): second AI audit: gap repaired. 'C1440 implies the cubic case of C1373': second AI audit:
OPEN GAP as stated (holds with (II') or (II'')).
A later pass should look at: Section 426 onward (R604 PRIVATE-PAIR-RANK, RANK-SPAN, C1441: check whether C1441
has the planted half); whether the research session adopts (II'); r1560_adversarial.py table.


## Audit pass 2026-12-08, run 124: Sections 426 to 432 (rounds 1561 to 1567: R604 PRIVATE-PAIR-RANK / RANK-SPAN, R605 CYCLE-FLAT, R606 FLAT-LINEAR, R607 FLAT-LEVEL, R608 LIVE-PIVOT, R609 TRACE-CUBIC, R610 CODE-CUBIC)

Audited commit of the proof file: ae8a57f (round 1567). Scope: Sections 426 to 432 read completely (240 lines),
together with SPARSE-VDC (396.1), RANDOM-RANK (397.3), F302 to F307 in FAILED_APPROACHES.md, the entries of
rounds 1561 to 1567 in OPEN_PROBLEMS.md and the registry rows R604 to R610. Every proved statement rederived by
hand. Not done: the author's scripts experiments/s41/r1561_*.py to r1567_code.py were not run or read (own code
instead); the joint-distribution data of 426.3, the rows m = 12 and p = e^-2 of 427.4, the table of 430.4 and
write-up Section 11 (428.3; belongs to row 26c-43) were not reproduced or read.

Findings by statement.
- 426.1 PRIVATE-PAIR-RANK: OK. 426.2 RANK-SPAN: OK. Relation to INDUCED-MATCHING and the pendant family: OK.
- 426.4 C1441: MINOR constant (|bias| <= 2 exp(-0.1438 k^(1+eps)), not exp(-k^(1+eps)/4)). GAP, OPEN as stated, in
  'C1441 implies the cubic case of C1373': only the null functional is controlled; the planted half needs the
  alternative inside S - E(K). Corrected form C1441' (alternative for S - E0, every |E0| <= C(k,2)). Discrepancy
  between this file (minimum rank 4 k^(1+eps)) and OPEN_PROBLEMS.md (k^(1+eps)).
- 427.2 CYCLE-FLAT: OK (formula verified against the full expansion, T3). 427.3: ERROR in a remark, no
  consequence: with U = V = all-ones, F = 0 (not G_L x G_R); F vanishes on every entry where (U,V)[a,d] and
  (U,V)[b,c] are linearly dependent, so a given entry is 'active' with probability 3 q^2/8 before the masks.
  427.4: table rows m = 4 to 10 reproduced within sampling error (T5).
- 428.1 FLAT-LINEAR: statement OK. Misprint (Y1_c has density q/4, not q^2/4). GAP (small), repaired: the passage
  from 'independent over d for fixed good c' to 'at least m^2/4 good pairs except with probability exp(-c m^2)'
  ignores the dependence between different c; repaired by conditioning on the C side and applying Markov to the
  independent counts B_d (number of good c failing with d): more than m/8 values of d with B_d >= m/8 has
  probability 2^m (16 exp(-c m))^(m/8). Steps (ii), (iii): OK.
- 429.1 FLAT-LEVEL: Claim OK; the Schur pivot scheme OK. ERROR in two intermediate statements, corrected:
  (1) success probability >= q/2 (not 1/2): U[a,d] is 0 unless ad is in S; T6 measures 0.34 (q = 1/2), 0.12 to
  0.16 (q = 1/4) for the first block, below 1/2. (2) 'rank W_j >= c m for all j except with probability
  exp(-c m^2)' is false (empty mask has probability (1 - pq)^m); true with m exp(-c m). Final bound:
  P(rank F < c q m^2/8) <= exp(-q m/16) + m exp(-c m). Registry row R607 carries the same two misstatements.
- 429.2 C1443: refuted by the author (F305); nothing to add. 429.3: summary, no new claim.
- 430.2 LIVE-PIVOT (i), (ii): OK. (iii): descriptive. Closing sentence: the matching must depend on the liveness
  indicators only; then the toggle exists only when V[a_j,d_j] = 1 (probability 2/3 given live).
- 430.3 C1444: ERROR in the statement of the conjecture: it fails at j = 1 with probability >= 1/3 given live
  ((U,V) = (1,0): actual block W_1, toggled block 0); T7 measures 0.43 at m = 16. Corrected forms C1444'
  (rank of the actual Schur block S_j >= c m) and C1444'' (matching among pairs with ad in S, V[a,d] = 1).
- 431.2 link lemma, 431.3 window lemma, 431.4 TRACE-CUBIC: OK (T8a, T8b). Remarks: the Y u Z principal block has
  rank 2r, so 2^(-r/2) can be 2^(-r); planted form holds with floor(L/r) - C(k,2), useful only for
  k^2 << N^(1/2).
- 432.2 spanning lemma, 432.3 CODE-CUBIC null and planted: OK (T9a, T9b). MINOR: the rate condition for the
  planted bound is R <= c log2(1/(1 - q))/4, not /2 (T9c); 'C1445 proved' is under this rate restriction and for
  A = B = C (same proof for three maps).
- 432.5 F307: OK as an example (diagonal part on fresh coordinates).

Tests: python3 audits/scripts/audit_r1561_r1567_flat_code.py (8 s). Output:
```
T1 PRIVATE-PAIR-RANK: 40 cubics (s = 2, 3; N <= 11; dense T on U, arbitrary monomials elsewhere), max E_h / (3/4)^s = 0.562
T2 RANK-SPAN: 60 random cubics (N = 10, |W| = 3, |U| = 5..7), max E_h / bound = 0.157
T3 CYCLE-FLAT block formula against the expansion of all 4-sets (m = 2: 12 instances, m = 3: 4): 516 entries, no mismatch
T5 mean rank F at p = q = 1/2 (author's table: 1.1, 4.4, 11.8, 22.5):
   m =  4: mean rank 1.06, E 2^(-rank/2) = 0.732 (400 samples)
   m =  6: mean rank 4.19, E 2^(-rank/2) = 0.287 (300 samples)
   m =  8: mean rank 11.28, E 2^(-rank/2) = 0.0371 (200 samples)
   m = 10: mean rank 23.40, E 2^(-rank/2) = 0.000974 (80 samples)
T6 FLAT-LEVEL first block, m = 12, p = 1/2, q = 0.50: P(r_1 >= rank(W_1)/2 | W_1 != 0) = 0.337 (text: >= 1/2; true guarantee q/2 = 0.250; 3q/4 = 0.375)
T6 FLAT-LEVEL first block, m = 12, p = 1/2, q = 0.25: P(r_1 >= rank(W_1)/2 | W_1 != 0) = 0.115 (text: >= 1/2; true guarantee q/2 = 0.125; 3q/4 = 0.188)
T6 FLAT-LEVEL first block, m = 16, p = 1/2, q = 0.25: P(r_1 >= rank(W_1)/2 | W_1 != 0) = 0.156 (text: >= 1/2; true guarantee q/2 = 0.125; 3q/4 = 0.188)
T7 C1444 at j = 1, live pair, m = 16, p = q = 1/2: P(min(rank S_1, rank(S_1 + W_1)) = 0 | live) = 0.429 (>= 1/3 forced by (U,V) = (1,0)); given V[a,d] = 1: 0.118, mean min-rank 1.85
T8a window lemma: all gamma != 0 for r = 3..8 (498 sequences of length 9r), no r consecutive zeros; link rank exactly r: 3480 (I, J, a) with r = 3..6, no failure
T8b trace cubic r = 3, L = 3, N = 9, p = 1/4, q = 1/2 (exact): bias_p^2 = 0.61786 <= E_(S,h) 2^(-rank/2) = 0.65940; on the 1 spanning S: max E_h = 0.1267 <= 2^-r + 2^(-r/2) = 0.4786 (2^-r + 2^-r (1 - 2^-r) = 0.2344)
T9a spanning lemma, exact, simplex [7,3,4] and extended Hamming [8,4,4], all deletions of D = 0, 1, 2 coordinates, q = 0.3, 0.6: max P(fail) / bound = 0.753
T9b code cubic on the simplex code (r = 3, N = 21), 3 deleted coordinates, 12 spanning S with |S| <= 12: max E_h = 0.1267 <= 0.4786
T9c rate, q = 0.27, c = 0.1: with R = c log2(1/(1-q))/2 = 0.0227, log2[2^r (1-q)^(cL/2)]/L = 0.0000 (needs <= -R = -0.0227); with R/2: -0.0114 <= -0.0114
T9c rate, q = 0.50, c = 0.1: with R = c log2(1/(1-q))/2 = 0.0500, log2[2^r (1-q)^(cL/2)]/L = 0.0000 (needs <= -R = -0.0500); with R/2: -0.0250 <= -0.0250
done
```

Verdict: second AI audit: no gap found in R604, R605, R608 (i), (ii), R609, R610; R606: second AI audit: gap
repaired; R607: second AI audit: gap repaired (two false intermediate statements corrected, Claim unchanged);
'C1441 implies cubic C1373': second AI audit: OPEN GAP as stated; C1444 false as stated (C1444', C1444'' proposed).
A later pass should look at: whether rounds after 1567 use C1444 in the uncorrected form or the Bernoulli(1/2) of
R607; the planted version of CYCLE-FLAT (427.6 item 3) if it is written; write-up Section 11 (row 26c-43).

## Audit pass 2026-12-08 (run 125): Sections 433 to 439 (rounds 1568 to 1574, R611 to R617)

Audited commit of the proof file: 732a694 (Round 1574). Scope: Sections 433 to 439 read line by line; 427.1, 427.2,
430.1, 426.1 and 396.1 reread for the definitions (F, live, private configuration, planted SPARSE-VDC). Not in
scope: the author's scripts experiments/s41/r1568 to r1574 (not run) and the tables 433.4, 435.3, 436.5, 438.1,
439.1; F308 to F314 in FAILED_APPROACHES.md; WRITEUP Section 12 (row 26c-43).

Findings by statement.
- 433.1 block formula and locality: OK (T1).
- 433.2 ROW-BLOCK (i): MINOR, missing hypothesis. g must count only d with ad in S (otherwise the block is 0):
  17 exact violations of P <= 2^(-g) in 134 cases under the unrestricted reading, none under the restricted one
  (T2). The constant 1/2 is right because S is conditioned in 433.1 (the q/2 of R607 does not apply). This answers
  the point noted at the end of run 124.
- 433.2 (ii): ERROR in an intermediate statement, corrected, (iii) unchanged. 'At least m/2 columns d with ...
  ad in S' cannot hold for q < 1/2 (Bin(m, q) columns; T3 at q = 2e^-2). Corrected to qm/4 columns with a complete
  proof of the exp(-c m^2) tail (three Chernoff-plus-independent-columns steps; see the note in the proof file).
- 433.2 (iii): OK with g >= qm/4.
- 433.3: reduction C1447 => C1442 OK. The 'sequential form' with arbitrary fixed Pi is false for c >= 2pq
  (Pi = sum_d rowspace X_(a,d) + rowspace W_ad contains every rowspace R_a); not used later.
- 434.2 EXP-MOMENT: OK; 'live' must mean ad in S; then equality, exact in 22 instances (T4).
- 434.3 dual count: OK (T5). 434.4: OK (Jensen; Markov for C1442).
- 435.1 COLUMN-FACTORIZATION: OK (T6 for the one-column identity; independence across c checked by hand: only
  G_R[c, .] on D, s_ac, s_bc, x_(., c) depend on c). 435.2: OK; quantifiers made explicit (annealed P(Lambda);
  exceptional set of (y, G_L, S_BD) of probability 2^(-gamma m^2); gamma <= min(log2 1/(1-p), log2 1/(1-q))).
- 436.1: OK (T6). 436.2 HYPERCUBE: OK (T7). 436.3 DIAG-PIVOT: OK; the pivot set and the Schur correction at step
  i use only entries in rows <= i and matched columns of earlier steps, never G[i, pi(i)]; checked as full
  stochastic dominance (T8). 436.4: OK; necessary condition on zero columns of Lambda recorded.
- 437.1 planted PRIVATE-PAIR-RANK: OK for cubic P. It is void unless s > C(k,2), so it does not close the planted
  half of C1440 / C1441 (open gap of runs 123, 124).
- 437.2 planted CYCLE-FLAT: OK, verified by polynomial expansion of the planted 4-clique parity (T9); F312
  confirmed.
- 438.2 C1451 => C1449: holds with explicit quantifiers (note in the proof file); undetermined as worded.
  log2(2(1 - e^-2)) = 0.7902.
- 439: computation and summary; the summary's 'chain of exact reductions' is accurate as a chain of implications;
  C1451 and the exceptional-Lambda count remain open (439.4 item 3 says so).

Tests: python3 audits/scripts/audit_r1568_r1574_dual_chain.py (3 s). Output:
```
T1 block formula / locality: 4530 row checks (toggle = W_ad placed in block (a,d)), no failure
T2 ROW-BLOCK (i): 134 cases; violations with g counted over d with ad in S: 0 (max P*2^g = 1.000); violations if g counts all d with rank W_ad >= r: 17
T3 q = 2e^-2 = 0.271, m = 400: max over 20000 rows of #{d : ad in S} = 144 < m/2 = 200 (mean q m = 108)
T4 EXP-MOMENT: equality E_u 2^(-rank F) = E_(x,y)(-1)^(x F0 y) 1[all ad in S] exact in 22 instances (m = 2: 12, m = 3: 8, m = 4: 2); examples (m, |S_AD|, lhs, P-bound): (3,5,0.1562,0.625), (3,6,0.1016,0.4062), (4,14,0.01217,0.03087), (4,14,0.01001,0.1309)
T5 dual count: P_V(all forms vanish) = 2^(-|S_AD|) #Lambda for 40 random (instance, x, y), m = 3, exact
T6 one column: P_x(conditions of column c) = 2^(-rank N_u[R,C1]) in 200 instances (m = 4..6)
T7 HYPERCUBE: 142 pairs (u, u1) in B with u + u1 in L; P_p(B) <= |L| max(p,1-p)^m for p = 0.135, 0.5, 0.8 (max ratio 1.000)
T8 DIAG-PIVOT: P(rank(G o Q) >= k) >= P(Bin(t, min(p,1-p)) >= k) for all k in 180 cases (t = 2..4, p = 0.2, 0.5, 0.8; min slack 0.00e+00)
T9 planted CYCLE-FLAT by polynomial expansion (m = 3, 12 instances): 392 entries with a,b,c,d outside K equal the null formula; entries with a fixed cross edge in the rectangle vanish; 52 of 458 other entries touching K have a forced G_L or G_R bit (F312)
```

Verdict: second AI audit: no gap found in R611 to R615 after the corrections (one false intermediate statement
in R611 (ii) corrected; missing hypothesis in R611 (i) added). R616, R617 are computations, not rerun.
A later pass should look at: the author's tables (rerun r1573, r1574 with other seeds); whether item 100 (rounds
from 1575) states C1451 with the quantifiers above; the exceptional-Lambda count (F309) if it is written out.


## Audit pass 2026-12-08 (run 126): Sections 440 to 444 (rounds 1575 to 1579, R618 to R622)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit ef978a4 (last commit touching the file).
Scope: Sections 440, 441, 442, 443, 444 read completely, with 427, 434 to 437, 396.1 and 397.3 reread as
interfaces. Not read: Sections 445, 446; the author's scripts r1575 to r1579; FAILED_APPROACHES F315 to F319.

Findings by lemma.
- 440.1 MASKED-RANDOM-RANK: OK for t <= r + 1. MINOR: formula false for t > r + 1 (negative exponent);
  example Q = (1), t = 4, p = 1/2. Application uses t < r.
- 440.2 G_L-Markov: OK. Independence of (u, R, C1) from G_L[A, B] and of P(bad) from G_L checked.
- 441.1, 441.2, 441.3: OK (annealed over S_AD; union over 2^(3m) triples).
- 441.4 LIGHT-SUBSPACE: ERROR in a proof step, repaired. The echelon ordering of independent vectors of L
  does not exist in general (L = {111, 110, 101}; L = weight >= 6 in F2^7: rank 7, longest ordered
  subfamily 2). Repair: D pivot columns P of the D x |u1| matrix V, V_P invertible; conditional on the
  other rows of K, each column of V K[., C1] is a bijective image of K[P, b], so any fixed D x |C1| matrix
  has probability <= (1-p)^(D |C1|); at most Ball^D matrices have all rows light. Same bound
  2^(-delta |C1| D). Statement and 441.5 unchanged. (441.4 is not used after 442.)
- 442.1 BILINEAR-LIGHT: OK. MINOR: prefactor 2^t of RANDOM-RANK missing in (iii), (iv).
- 442.2 Theorem C1453: OK. K has Bernoulli(q/2) entries; equals Bernoulli(p) via q = 2p (SPARSE-VDC).
  Constants: eps, eps1, tau, c' then pattern c <= c'(1 - eps) q then gamma. Planted transfer via 437.2.
- 443.1: reproduced (T6). MINOR: 'rank concentrates' not supported (4 samples).
- 443.2 FIVE-FLAT: OK; formula missing from the text (MINOR), Perm rule rederived, T5.
- 444.1 AFFINE-EXP-MOMENT, 444.2 CROSS-SUPPORT: OK (T7).

Chain status. '|bias_p(4-clique parity)| <= exp(-c(p) n^2), fixed p in (0, 1/2]' uses R573, R574 (d = 4),
R605, R612, R613, R618, 441.1-441.2, R620, RANDOM-RANK. Each link has one second AI audit (runs 119, 124,
125, 126) with no gap left open. No human audit. The most exposed links for a human reader: SPARSE-VDC at
d = 4 (two Jensen steps after the coupling) and the annealed reading of P(Lambda) in 434 / 435.

Tests.
$ python3 audits/scripts/audit_r1575_r1577_pattern_chain.py
T1 MASKED-RANDOM-RANK: cases (t <= r+1) 4308, nontrivial 637, failures 0; failures of the formula for t > r+1: 377
T2a: L = vectors of weight >= 6 in F2^7: |L| = 8, rank 7, largest echelon-ordered independent subfamily: 2 (claimed: >= ceil(log2|L|) = 3)
T2a': L = {111,110,101}: independent True, echelon order exists: False
T2b repaired LIGHT-SUBSPACE count: cases 1719, failures 0, largest lhs/rhs 1.000
T3(ii) one column: cases 9006, failures 0
T3 combined bound (exact): cases 141, failures 0, largest lhs/rhs 0.771; counting step (i) checked on 192216 (X,Y)
T3(iii) RANDOM-RANK with prefactor 2^t: 30 cases OK; without the prefactor: 0 violations
T4 G_L-Markov (440.2): phi <= 2^-t + P(bad) + Z1 in 25 exact instances (m = 3), largest ratio 0.800; row a of Q_u = x_a K[u,.] in all

$ python3 audits/scripts/audit_r1578_fiveflat_mc.py
T5 FIVE-FLAT: 275 coefficients, 0 mismatches; nonzero third differences of D^4 P: 0
T6 CYCLE-FLAT Monte Carlo (200 samples for m <= 16, 12 for m = 20, 24): p, q, m, mean rank, min rank, mean/m^2, -log2 E 2^(-rank/2) / m^2
  0.5 0.5  8    11.1    5  0.17  0.077
  0.5 0.5 12    41.3   27  0.29  0.124
  0.5 0.5 16    93.4   68  0.36  0.157
  0.5 0.5 20   170.2  140  0.43  0.184
  0.5 0.5 24   270.3  242  0.47  0.216
  0.3 0.6  8     9.4    2  0.15  0.060
  0.3 0.6 12    36.0   21  0.25  0.104
  0.3 0.6 16    87.1   61  0.34  0.142
  0.3 0.6 20   167.8  152  0.42  0.197
  0.3 0.6 24   279.5  256  0.49  0.228
T7 CROSS-SUPPORT (m = 2 plus one extra vertex per side, 30 instances): linearity failures 0; support entries 155, outside row block a and column block d: 0, outside block (a,d): 63

Verdict: second AI audit: gap repaired (441.4, proof step); no gap found in R618, R620, R621, R622.
A later pass should: recompute the constants c(p) explicitly for one p (say p = 1/2) through the whole chain;
check E 2^(-rank F) <= E_Lambda P(Lambda) numerically at m = 3 with q = 2p; audit Sections 445, 446.


## Audit pass 2026-12-08 (run 126, second unit): Sections 445, 446 (rounds 1580, 1581, R623)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 50bc130. Scope: Sections 445 and 446 read completely.
- 445.1: counts and maximal degree correct (T8). MINOR: row 3 label ('ad, bc, ae fixed' against free classes
  containing AD, BC) and example type (1,1,1,1,0), which has 4 free edges.
- 445.2 (C1457): heuristic plan; not audited.
- 446.1 RESTRICTED-ARANK: OK (T9, exact).
- 446.2 PRODUCT-CUBIC: OK; explicit hypotheses rho <= 1/2 or max(rho, 1 - rho); eps <= q/2 and H(eps) < q/8;
  planted needs k = o(N^(1/2)) and (M1, M2) independent of K (T10).
- 446.3: C1458 loosely stated (the author says so); made precise in Section 447, not audited here.
Tests.
$ python3 audits/scripts/audit_r1580_r1581_design_arank.py
T8 AC,AD,AE,BC,BD,BE max degree 6 types 54 examples: [((1, 1, 1, 1, 1), 6), ((2, 0, 0, 0, 3), 6), ((0, 3, 2, 0, 0), 6)]
T8 AC,BD,AE,BE max degree 6 types 17 examples: [((1, 1, 0, 0, 3), 6), ((2, 0, 1, 0, 2), 6), ((3, 0, 2, 0, 0), 6)]
T8 AC,BD,BE,AD,BC max degree 6 types 33 examples: [((1, 1, 1, 1, 0), 4), ((0, 2, 0, 0, 3), 6)]
T8 AC,AD,BC,BD max degree 6 types 24 examples: [((1, 1, 1, 2, 0), 6), ((2, 0, 3, 0, 0), 6)]
T9 RESTRICTED-ARANK: 38 instances, 0 mismatches (exact rationals)
T10 PRODUCT-CUBIC: block formula 223 entries, 0 mismatches; rank M_h[S,S] < rank M1[X_S, supp w] in 0 instances

Verdict: second AI audit: no gap found in R623.


## Audit pass 2026-12-08 (run 127): Sections 447 to 449 (rounds 1582 to 1584, R624, R625, R626)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 548fb3c. Scope: Sections 447, 448, 449 read completely.
Author scripts r1582_rates.py, r1583_minratio.py, r1584_block.py read (r1583, r1584), not rerun; the Monte Carlo
rows 2 to 4 of 447.2 were not recomputed.
- 447.1 DIAGONAL-EXACT: OK (A1). 2^(-a1) = 11/32 rederived (cross product). '(1 - o(1))' not needed.
- 447.2: MINOR. Exact diagonal row 0.0086, 0.0412, 0.1226, 0.5135 against Monte Carlo 0.015, 0.038, 0.125, 0.514.
- 447.3: GAP, OPEN as stated: 'C1458 settles the cubic case of C1373'. Planted half: T_K is T restricted outside
  E(K); auditor lemma DROP (arank - 3|D| <= arank_S <= arank, proof by positive-definiteness slot by slot, test A3)
  is the only general control, so PLANT-BIAS needs arank(T) >= 3 C(k,2) + (4/c) log2(2/eps). Low side: LOW-R3 costs
  2^(r3/2) against eps_2(n) = n^(-Theta(1)), useful only for r3 <= c' log2 n, and the passage arank -> r3 is an
  uncited structure theorem. Range log n << arank << k^2 uncovered. Sufficient additions: LOW-R3 with polynomial
  loss, or arank(T_K) >= arank(T) - o(arank(T)) for most K.
- 448.1: MINOR. N = 7 row is a search artifact (a single monomial has ratio kappa(1/2) = 0.0802 at every N).
  New exhaustive test: C1459 holds for all 1048575 nonzero cubics on 6 coordinates at 13 values of q; equality
  exactly for 30 cubics (20 monomials, 10 disjoint pairs).
- 448.2 to 448.4: conjecture and pointers; implication C1459 => C1458 OK; write-up Section 13.3 annotated.
- 449.1 BLOCK-ARANK: OK (rederived; A2).
- 449.2: factorization and matching bound OK; hypothesis made explicit. GAP, repaired: grid check replaced by a
  proof (Bernoulli for q <= 0.62; monotone cells on [0.62, 0.70], computer-assisted, margin 0.0078). The bound
  first fails at q = 0.7177, rho = 2 (F324 confirmed).
- 449.4: summary; item (3) inherits the gap of 447.3.
Tests.
$ python3 audits/scripts/audit_r1582_r1584_arank.py
A1 a1: 2^(-a1) = 11/32 (definition and rank formula); DIAGONAL-EXACT m = 2 exact at q = 3/10, 3/5; constant (21/32)/(ln 2 a1) = 0.6146
A1 exact diagonal row of 447.2 (m = 4, N = 12): ['0.0086', '0.0412', '0.1226', '0.5135']
A2 BLOCK-ARANK: 56 random blocks (rho = 1..3), exact equality in all
A3 DROP lemma: 120 instances, 2^(-arank_S) <= 8^|D| 2^(-arank) always (max ratio 0.364); arank_S > arank in 0 instances
A4 analytic range: rho = 2 needs u <= 2 - A(2)/a1 = 0.3925 (q <= 0.6265); rho >= 3 needs u^2 - 3u + 3 - 3/a1 >= 0, u <= 0.4058 (q <= 0.6370)
A4 cells: min over 8000 cells of [0.62, 0.70] and rho >= 2 of g(rho, q1) - kappa(q2) A(rho) = 0.00780 (> 0 required)
A4 ratio at q = 0.7, rho = 2: 1.0132
A4 the matching bound first fails near q = 0.7177 (rho = 2)
$ gcc -O2 -o c1459 audits/scripts/audit_c1459_exhaustive_n6.c -lm && ./c1459      (4 s)
all 1048575 nonzero cubics on 6 coordinates; minimum arank 1.5406 (a1 = 1.5406)
   q      kappa(q)   min ratio  violations  cubics with equality  monomials of one minimizer
0.0500  0.000077  0.000077         0        30  2
0.1000  0.000615  0.000615         0        30  1
0.2000  0.004929  0.004929         0        30  1
0.2707  0.012267  0.012267         0        30  1
0.3000  0.016742  0.016742         0        30  2
0.4000  0.040182  0.040182         0        30  2
0.5000  0.080154  0.080154         0        30  1
0.6000  0.143149  0.143149         0        30  1
0.7000  0.238812  0.238812         0        30  1
0.8000  0.383459  0.383459         0        30  1
0.9000  0.609516  0.609516         0        30  1
0.9500  0.774485  0.774485         0        30  1
0.9900  0.948351  0.948351         0        30  1

Verdict: R624 (DIAGONAL-EXACT), R626 (BLOCK-ARANK): second AI audit: no gap found. R626 (C1459 block-disjoint,
q <= 0.7): second AI audit: gap repaired. 'C1458 implies cubic C1373' (447.3): second AI audit: OPEN GAP.
A later pass should: look for a sharper DROP constant; test C1459 at N = 7 by a real search (C, with symmetry);
check whether item 101 uses 'C1458 implies C1373'.


## Audit pass 2026-12-08 (run 127, second unit): Sections 450, 451 (rounds 1585, 1586, R627, R628)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 548fb3c. Scope: Sections 450 and 451 read completely;
the document of Section 450 (proofs/S4_CHAIN_CLAUDE.md) audited in audits/AUDIT_S4_CHAIN_CLAUDE.md.
- 450: pointer section; accurate. S4_CHAIN: no gap found (conditional on R574, R575).
- 451.1 BIASED-ARANK: OK (A5, exact). 451.2: C1460 => C1458 OK; '=> cubic C1373' has the open gap of 447.3;
  monomial value of the support bound is 1 - 3 q^3/8. 451.3 (F326): not audited (heuristic).
Tests.
$ python3 audits/scripts/audit_r1582_r1584_arank.py | tail -1
A5 BIASED-ARANK: 30 cases (N = 3..5), E_S 2^(-arank_S) = weighted product formula exactly, <= support bound (strict in 19); monomial: bound 1 - 3q^3/8, exact 1 - 21q^3/32

Verdict: R628: second AI audit: no gap found (identity); its stated consequence for C1373: OPEN GAP (447.3).
A later pass should: audit Sections 452 to 454 (R629 to R631, the 5-clique parity; 'modulo S-masks').


## Audit pass 2026-12-09 (run 128): Sections 452 to 455 (rounds 1587 to 1590, R629 to R632)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit bc18657. Scope: Sections 452 to 455 read completely; the document
of Section 455 (proofs/S5_CHAIN_CLAUDE.md) audited in audits/AUDIT_S5_CHAIN_CLAUDE.md.
- 452.2 APEX-ROW, 452.3 row factorization: OK (E1, E2). 452.4: reduction to C1461 OK; Monte Carlo consistent (E6).
- 453.1 ROW-LINEAR: OK (E4). 453.2: OK as an unmasked reduction to C1462 (HYPERCUBE applied with uniform bits);
  superseded by 454, C1462 unused afterwards. 453.3 (F328): heuristic, not audited.
- 454.2 row-span identity: OK (E3). 454.3 ROW-SPAN (1) to (5): OK without masks; with masks see S5_CHAIN Section 7
  (two MINOR points repaired there).
- 455: pointer section; accurate.
Tests: python3 audits/scripts/audit_s5_chain.py (output in audits/AUDIT_S5_CHAIN_CLAUDE.md).
Verdict: R629, R630 (i), R631, R632: second AI audit: no gap found (conditional on R574, R575).


## Audit pass 2026-12-09 (run 128, second unit): Sections 456 to 458 (rounds 1591 to 1593, R633 to R635)

Scope: Sections 456 to 458 read completely.
- 456.1 DET-FORM: OK (count of subsets T containing the image of sigma is 2^(D-2-|image|)). 456.2: OK (S1).
- 457.1 APEX-PAIR: OK (S2). 457.2: OK (trivial from AFFINE-EXP-MOMENT). C1463, C1464 open.
- 458.1: reproduced within sampling error (S3). 458.2: write-up Section 14 not audited (row 26c-43).
Tests.
$ python3 audits/scripts/audit_r1591_r1593_six.py
S1 s = 6 flattening: 72 coefficients (and 72 more after a toggle) by finite differences of the full 6-clique parity = determinant formula, |L|, |R| in {4, 5}: no mismatch; 35 nonzero
S2 APEX-PAIR: 450 toggles of h1(x0 g0), change of the coefficient = fixed edges times 6 x 6 cofactor: no mismatch; 85 nonzero
S3 Monte Carlo of the R629 submatrix (p = q = 1/2, full FIVE-FLAT entries with S-masks):
   m  samples  mean rank  min  max  rank/m^2  -log2 E 2^(-rank/2) / m^2
   4   16       0.56     0    3   0.035     0.014
   6   16       2.50     0    7   0.069     0.029
   8   12      10.50     7   17   0.164     0.074
  10    6      23.50    16   35   0.235     0.096
Verdict: R633, R634: second AI audit: no gap found. R635: numerical evidence only.
A later pass should: audit Sections 459 to 462 (R636 APEX-FACTOR, R637 K-INDEPENDENCE, R638 B x E linearization,
R639 COLUMN-PROCESS, R640 RANK-CODE SELECTION: the s = 6 reductions; check every 'reduced to' for lost factors).



## Audit pass 2026-12-09 (run 129): Sections 459 to 461 (rounds 1594 to 1596, R636 to R639)

Audited commit of the proof file: 5895df0. Scope: Sections 459, 460, 461 read completely and rederived by hand;
the numerical tables 459.3, 460.3, 461.5 were NOT reproduced. Section 462.1 (RANK-CODE SELECTION) was read and
its proof looks correct, but 462.2 was not checked: Section 462 is not counted as audited.
- 459.2 APEX-FACTOR: OK (x^T W y = nA^T T(., ., g) nB; pairs (nA(x0), nB(x0)) are disjoint sets of graph bits; T^x0
  does not contain them). T1 with the true cofactor.
- 459.2 Consequence: MINOR, quantifiers of 'positive fraction' (delta < 1 fixed).
- 460.1 K-INDEPENDENCE: OK (K is a function of direction bits on six cross edges).
- 460.2 B x E LINEARIZATION: identity and independence of the entries OK. 'C1465 follows from C1466': valid by a
  union bound over u (the displayed expectation inequality alone gives only an exp(-c m) tail by Markov). MINOR.
- ERROR (conjecture statements): single-apex C1465 (OPEN_PROBLEMS round 1594; 461.4), C1466, C1467 are false as
  stated: on Z(x0) = {h(x0 c) = 0 for all c}, of probability (1 - q + q/64)^m >= 2^(-6m), T^x0 = 0. Corrected
  forms (shared / apex-local split, C1467') written in the Auditor revision after Section 461; the consolidated
  S6_CHAIN_CLAUDE.md already argues through 'typical apices' (not audited here).
- 461.1 double linearization: OK (T3). 461.2: OK. 461.3 (b), 461.4: OK.
- 461.3 (a): GAP for q < 1 (H_g is S-masked, P(L H_g = 0) <= 2^(-rank L) fails, T4); repaired by conditioning on
  sigma_g and applying C1467 to u' = u . sigma_g with delta' = q delta / 2.
Tests.
$ python3 audits/scripts/audit_r1594_r1596_apex.py
T1 APEX-FACTOR, true cofactor: 40 instances, 0 failures, nontrivial (product < 1): 40
T2 zero apex (h(x0 C) = 0): T^x0 = 0 in 20/20 instances; the other apex has T != 0 in 20 of 20
T3 double linearization: 270 entries, 0 failures, nonzero entries: 62
T4 S-mask: rank L = 1, P(L H_g = 0) = 0.75 > 2^(-1) for q = 0.5
Verdict: R636, R637, R638: second AI audit: no gap found. R639: second AI audit: gap repaired; C1465 (single
apex), C1466, C1467 false as stated, corrected forms recorded.
A later pass should: audit Sections 462 to 469 (R640 to R646) and proofs/S6_CHAIN_CLAUDE.md (new, 108 lines), in
particular whether 'arank T^x0 >= c m for every typical x0 outside an event of probability exp(-c m^2)' (S6 chain,
end of Section 7) really has its exp(-c m^2) from the shared family only, and item 2 of the q < 1 remarks
('masked rank >= min(p,q) R/12').

## Audit pass 2026-12-09 (run 130): Sections 462 to 469 (rounds 1597 to 1604, R640 to R646, F334, F335)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md at repository HEAD 5f06ad8 (Sections 462 to 464) and d689a2d
(Sections 465 to 469). Scope: all eight sections read completely; lemmas rederived by hand. Not checked: the tables
462.3, 463.4, 466.4 (author's samples), the scripts of experiments/s41/ (not rerun), F335's script.

Sections 462 to 464 (R640, R641, R642): see audits/AUDIT_S6_CHAIN_CLAUDE.md (same run); no gap found as conditional
statements; one note after 464.7.

Section 465. 465.2 (F334): sufficient, not necessary (see AUDIT_S6_CHAIN, M4). 465.3 (R643): OK. Proof by changing one
center coordinate rederived; equivalently d(gamma, z) is a sum of independent Bernoulli(p) and Bernoulli(1 - p)
variables and dominates Bin(n, p). Test B1.
Section 466 (R644). (i) MONOTONE: OK (character-sum argument for affine-bilinear systems rederived). (ii) DELETION:
OK. (iii) TOWER: OK. (iv) BOOTSTRAP: OK (Jensen for t -> t^(c0^k); the hypothesis is used for the restricted forms).
466.3: ERROR in the constant of the remark: under arank >= 6 (1 - q0) N and N - |S| <= 2 (1 - q0) N one gets only
a(S) >= 0. Counterexample to 'a(S) >= arank/2': star form with 5 leaves plus three disjoint monomials, N = 9,
q0 = 17/18 (test B3). Corrected: f_T(q0) <= 2^(-arank) (1 + 7 (1 - q0))^N, so C1471 holds with c0 = 1/2 when
arank >= 2 log2(1 + 7 (1 - q0)) N <= 20.2 (1 - q0) N. Annotated at 466.3. OPEN_PROBLEMS round 1601 repeats the
uncorrected constant (not edited by the auditor; recorded in AUDIT.md).
Section 467 (R645): the four changes are audited in AUDIT_S6_CHAIN (Section 10): no gap found, one mask added.
Section 468 (R646): OK. Degree count checked for 2 <= s < 200 (test B4). The conditioned graph on V - K is G(n - |K|, p)
when K is independent of the random edges.
Section 469: summary consistent with the sections; F335 monomial count OK.

Tests.
$ python3 audits/scripts/audit_r1600_r1603_bootstrap.py
B1 R643 ball bound: cases 1380 violations 0
B2 random forms: 48 ; MONOTONE violations 0 ; DELETION 0 ; TOWER (exact fractions) 0 ; f_T(q) <= 2^(-arank) (1 + 7(1-q))^N violations 0 ; cases with f_T(q) > f_T(1): 96
B3 star with 2 leaves: arank = 1.6781 ; after deleting the centre: -0.0000
B3 star with 3 leaves: arank = 2.1926 ; after deleting the centre: -0.0000
B3 star with 4 leaves: arank = 2.5406 ; after deleting the centre: -0.0000
B3 star with 5 leaves: arank = 2.7521 ; after deleting the centre: -0.0000
B3 star with 6 leaves: arank = 2.8707 ; after deleting the centre: -0.0000
B3 star with 8 leaves: arank = 2.9666 ; after deleting the centre: -0.0000
B3 counterexample to 466.3: N = 9, q0 = 1 - 1/(2N) = 0.9444, 6(1-q0)N = 3.000, arank = 3.9972 (>= 6(1-q0)N: True);
   S = [N] minus the centre, N - |S| = 1 <= 2(1-q0)N = 1.000 ; a(S) = 1.2451 ; arank/2 = 1.9986 ; a(S) >= arank/2: False
B3 corrected threshold: 2 log2(1 + 7 t) / t = 19.52 at t = 1 - q0 = 0.01 (limit 14/ln 2 = 20.20)
B3 corrected threshold: 2 log2(1 + 7 t) / t = 17.32 at t = 1 - q0 = 0.05 (limit 14/ln 2 = 20.20)
B3 corrected threshold: 2 log2(1 + 7 t) / t = 15.31 at t = 1 - q0 = 0.10 (limit 14/ln 2 = 20.20)
B4 floor((s-1)/2) ceil((s-1)/2) < floor(s/2) ceil(s/2) for 2 <= s < 200: True ; max_i i(t-i) formula: True

Verdict: R640 to R643, R644 (i) to (iv), R645, R646: second AI audit: no gap found (R645 with the constants of
S6_CHAIN Section 9 corrected). Remark 466.3: ERROR in a constant, corrected by an annotation. Not an independent
human review.


## Audit pass 2026-12-09 (run 131): Sections 470 to 486 (rounds 1605 to 1621, R647 to R663)

Audited state: HEAD 16308f40 (round 1621). Scope and what was actually read:
- Sections 470, 471, 473 to 476 (R647, R648, R650, R651, R653): read line by line.
- Sections 477, 480, 481, 483 (R654, R657, R658, R660): summaries of Sections 10 to 14 of
  proofs/SGEN_MULTIPARTITE_CLAUDE.md; audited through that file (audits/AUDIT_SGEN_MULTIPARTITE_CLAUDE.md).
- Sections 482, 484, 485, 486 (R659, R661, R662, R663): read line by line.
- NOT read: Section 472 (R649), Section 478 (R655, write-up Section 16), tables of 479.

Findings.
Section 470 (R647 MULTIPARTITE-FLAT): OK (top degree only on transversals; the two edges p1p3, p2p4 carry the
quadratic variables; the other D - 2 edges give the determinant).
Section 471 (R648, s = 4): OK; the union '16^m combinations' is a 2^(O(m)) union against exp(-c m^2).
Section 473 (R650) step (v), Section 474 (R651) step 5: superseded (F337, F338) by the SGEN document. R651's
consequence 'every fixed s >= 4': second AI audit: OPEN GAP for s >= 7 (see AUDIT_SGEN_MULTIPARTITE_CLAUDE.md, R4
of the Auditor revision of the proof file); no gap found for s = 4, 5, 6.
Section 476 (R653): OK. E D <= 3 a/k is C1478 for T|S; convexity of 2^(lambda t) on [0, 3]; the recursion makes
lambda_k increase as k decreases, and lambda_(qN) <= 1 is what the last step uses; the deviation of Bin(N, q) needs
a([N]) <= N (true). Conditional on the conjecture C1478.
Section 482 (R659, C1478 for single slices): OK, every step checked. (1) closed form; total loss = f(r) (at c) +
sum over v != c of g(d_v) <= f(r) + sum over v of g(d_v). (2) coloop facts. (3) a <= |Rc meet Cc| <= r and
b <= 2r - 2a; linear in a. (4) the two one-variable inequalities, equality at r = 1 and r = 2; tail for r >= 8.
Independent test S1: all 65535 nonzero 4 x 4 matrices (author's check was 3000 random matrices), S2: r <= 200.
Section 484 (R661): pencil formula OK (S3); the rest is computation, not rerun.
Section 485 (R662): 485.1 trivial; 485.2 (a) is 2a + b <= 2r of R659; (b) the equivalence with
prod P_p(z_g = 0) <= p(0) and the case k = 2 (subadditivity of rank) are correct. (I1), (I2) for k >= 3 are open
and stated as such.
Section 486 (R663): W-form and structure lemma OK (S4: P(W_(-g) = 0 | x) = (1 + [e_g in U_x])/|U_x| on 4000 cases;
the two forms of (I2) agree on 120 instances). F342 not rerun.

Tests.
$ python3 audits/scripts/audit_r1617_r1621_slices.py
S1 nonzero 4 x 4 matrices 65535, coloop-fact failures 0, C1478 violations 0, max ratio 3.0000
S1 closed form against enumeration: 300 cases, failures 0
S2 r = 1..200: failures 0, equality at r = [1, 2]; tail bound holds for r = 8..200 (and decreases)
S3 pencil formula: 120 instances, failures 0
S4 structure lemma: 4000 (x, g) cases, failures 0; (I2) two forms disagree (or k = 2 violated) in 0 of 120

Verdict: R647, R648, R653 (conditional on C1478), R659, R661 (formula), R662 (proved pieces), R663: second AI audit:
no gap found. R651, R652, R654, R657: second AI audit: OPEN GAP for s >= 7, no gap found for s <= 6. Not an
independent human review.

## Pass of 2026-12-09, audit run 134: Sections 503 to 506 (R679 to R682)

Audited commit: 34852bc (round 1641). Scope: Sections 503, 504, 505, 506 read completely; 503 and 504 with
proofs/C1458_PROOF_CLAUDE.md (see audits/AUDIT_C1458_PROOF_CLAUDE.md). Not read: Section 507 (round 1642, R683,
arrived during the run).

- 503, 504 (R679, R680): no gap found. 503.4 'srk <= C ark (external)': citation gap over F2 (Cohen-Moshkovitz
  excludes F2).
- 505.1 (R681, C1482): no gap found, conditional on Samorodnitsky (inverse U3 over F2) and Kaufman-Lovett; the
  identity U3^8 = bias(T) rederived and checked (T5); r3(P) <= r3(P + q) + 1 is immediate from the definition of r3
  (Section 395.3). The two theorems were not checked against their texts (abstract of Samorodnitsky only).
  MINOR: registry sentence 'every cubic P has null bias and null-side advantage o(1) uniformly' is a dichotomy,
  not a statement about every cubic; note inserted after 505.4.
- 506.1 (R682 (i)): no gap found (T6). 506.2 (R682 (ii)): no gap found; proof written out in the note after
  506.4, with 2 rho^2 instead of 4 rho (T6b). The uniform-k-set coupling is stated only. 506.3 not re-run.
- Author's script r1640_u3.py re-run (18 s): 0 failures.

Tests: audits/scripts/audit_c1458_r679_r682.py, output in audits/AUDIT_C1458_PROOF_CLAUDE.md (all 0 failures).

Verdict: R679 to R682: second AI audit: no gap found (R681 conditional on two external theorems). Not an
independent human review.

## Pass of 2026-12-09, audit run 135: Sections 507 to 513 (R683 to R689)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 096f513 (Sections 507 to 513 read completely),
with proofs/C1458_PROOF_CLAUDE.md Section 10 (commit aae9a47) and the registry rows R683 to R689. Section 514
(round 1649, R690) arrived during the run and is NOT audited.

Findings.
- 507 (R683, kernel argument; cubic case of C1373): no gap found, conditional on external theorems. Rederived:
  (1) arank <= srk; (2) R = X1 u Y1 u Z1 is a function of T alone; (3) bias(T; R^3) <= bias(T; X1, Y1, Z1)
  <= 2^(-arank of the subtensor) and the subtensor has srk >= r0; (4) R inside U_K gives bias(T; U_K^3)
  <= bias(T; R^3); (5) P(E(K) meets R) <= |R| C(k,2)/C(n,2) for a uniform k-set; (6) with R682 (i) and
  R623 (i) planted (run 134) the planted bias is at most (eps + C k^2/n^2)^(alpha^3/4); (7) the three
  regimes of 507.2 are exhaustive and the thresholds A(eps) do not depend on n.
  MINOR: '2^(-r0/C0)' ignores the additive terms of Lampert's bound (use arank >= (r0 - 29)/9);
  'planted bias small' has exponent alpha^3/4. Notes inserted after 507.4 and in C1458_PROOF (Auditor revision 2).
  NOT VERIFIED: the texts of Draisma-Karam and Lampert (web fetch refused in this unattended run). The
  citation gap C2 of run 134 stays 'answered by quotation, source not opened by the auditor'.
- 508 (R684): bookkeeping and an end-to-end numerical check; author's script re-run, 0 failures of 12.
- 509.1 (R685, k-linear restriction theorem): no gap found (K2a, K2b).
- 510.1 (R686): no gap found; remark that AFFINE-EXP-MOMENT is not needed (K3a). 510.2 (F351): U4 claim
  for S_4 consistent with sampling (bias of the 4-linear form about 0.128 for N = 16 to 40); citations not checked.
- 511 (R687): no gap found, conditional (Draisma-Karam order D, Milicevic or Moshkovitz-Zhu over F2; not opened).
  MINOR wording of eps in 511.1 (K3b).
- 512.1 (R688 LINEAR-MOD): no gap found; constant c = 4 derived; MINOR (a) factor 2 between the advantage for
  g in [-1, 1] and TV (holds as stated for the half-difference convention); MINOR (b) k^2 <= n/2 used silently.
- 513.1, 513.2 (R689 (i), (ii)): no gap found (Q1); the character t = 2 rests on QUAD-THM.
- Not audited: 509.2 (summary table), 512.2, 513.3 data tables beyond the re-runs below; 512.3, C1485 to C1487
  (programmes).

Tests.
$ python3 audits/scripts/audit_r683_r687_kernel.py
K0 kbias = E(-1)^T, k = 3, 4                                   cases     16  failures 0
K1a E(K) misses R => bias(T;U_K^3) <= bias(T;R^3)              cases   8323  failures 0
K1b E_K bias(U_K^3) <= bias(R^3) + P(hit), P(hit) <= |R|C(k,2)/C(n,2) cases   1592  failures 0
K1c bias(T;R^3) <= bias(T;X1,Y1,Z1), R the union               cases    159  failures 0
K2a one-mode lemma, k = 4, each of the 4 modes                 cases    168  failures 0
K2b R685: E_S bias(T;S^4) <= bias(T)^(a^4), a = -log2(1-q/8)   cases     42  failures 0
K3a R686 D = 4: |bias_p P|^8 <= E_S bias(T;S^4) <= bias^(a^4)  cases     18  failures 0
K3b R687 (i): |bias_p P_E|^8 <= E_S bias(T;(S-E)^4)            cases     54  failures 0
K4 5a + 4 log2(a+1) + 29 <= 9a + 29                            cases   5000  failures 0
total failures: 0
$ python3 audits/scripts/audit_r688_r689_nonclassical.py
L1 |1-p+p w^s| <= 1 - 4p/M^2                                       cases   4940  failures 0
L2a phi_K = phi_null off A_t; |phi| <= (1-4p/M^2)^(|A_t|-C(k,2))   cases   1905  failures 0
L2b |phi_null - E_K phi_K| <= 2 min(P(hit), ...)                   cases    126  failures 0
L2c TV <= (1/2) sum_t |..|; sup over g in [-1,1] equals 2 TV       cases     18  failures 0
   max over instances of sup_{g in [-1,1]} |E g - E' g| / TV = 2.0
L3 C(w,i) mod 2 is a function of w mod 2^(floor(log2 i)+1)         cases  11700  failures 0
Q1 Delta_h Delta_g Delta_k i^Q = (-1)^(T_Q), all x, h, g, k        cases     10  failures 0
total failures: 0
Author's scripts re-run (experiments/s41): r1642_kernel.py '(*) failures 0'; r1643_endtoend.py 'chain failures 0
of 12'; r1644_klinear.py 'theorem cases 84 failures 0'; r1645_quartic.py 'cases 69 ... failures 0';
r1646_plantedD.py 'per-K cases 200 failures 0'.

Verdict: R683 to R689: second AI audit: no gap found (R683, R687 conditional on external theorems whose texts
were not opened by the auditor). Not an independent human review.

## Pass of 2026-12-09, audit run 135 (third unit): Section 514 (R690)

Audited text: Section 514 as of commit 3d0efcd, read completely, with registry row R690.
Findings: (i) OK; (ii) OK (slice decomposition written out in the note); (iii) OK; (iv) OK; kernel remark
(R = I u J). 514.2: rows star, matching, clique, cycle reproduced; 'random' row not compared (different samples;
14 random graphs of the auditor give ratios inside 0.77 to 2.95). C1488, C1489: conjectures, not audited;
clique data extended to N = 64 by symmetry (consistent with C1488).
$ python3 audits/scripts/audit_r690_oddgraph.py
G1 bias(T_Q) = E_h 2^(-rank L_h)                                   cases     10  failures 0
   star     N 4 nu 1 tau 1 arank 2.300
   matching N 4 nu 2 tau 2 arank 2.385
   clique   N 4 nu 2 tau 3 arank 2.069
   cycle    N 4 nu 2 tau 2 arank 1.541
   star     N 6 nu 1 tau 1 arank 2.791
   matching N 6 nu 3 tau 3 arank 3.578
   clique   N 6 nu 3 tau 5 arank 2.905
   cycle    N 6 nu 3 tau 3 arank 2.476
   star     N 8 nu 1 tau 1 arank 2.945
   matching N 8 nu 4 tau 4 arank 4.771
   clique   N 8 nu 4 tau 7 arank 3.735
   cycle    N 8 nu 4 tau 4 arank 3.319
G2 arank(T_Q) <= 3 tau(G)                                          cases     26  failures 0
   arank/nu: min (0.77, 'cycle', 4) max (2.945, 'star', 8)
G3 |E i^L (-1)^B|^2 <= 2^(-rank(A_B + diag c))                     cases     40  failures 0
G4 some R with |R| <= 2 rank M has rank M[R,R] = rank M            cases    300  failures 0
total failures: 0
G5 arank(T_Q) for the clique K_N (odd graph complete), nu = floor(N/2):
   N  8  arank 3.7353  arank/nu 0.9338
   N  9  arank 3.7353  arank/nu 0.9338
   N 12  arank 5.3955  arank/nu 0.8992
   N 16  arank 7.0556  arank/nu 0.8820
   N 17  arank 7.0556  arank/nu 0.8820
   N 24  arank 10.3759  arank/nu 0.8647
   N 32  arank 13.6962  arank/nu 0.8560
   N 33  arank 13.6962  arank/nu 0.8560
   N 48  arank 20.3368  arank/nu 0.8474
   N 64  arank 26.9774  arank/nu 0.8430
Verdict: R690: second AI audit: no gap found. Not an independent human review.


## Audit pass of 2026-12-09 (run 136): Sections 515 to 520 (R691 to R696)

Audited commit of the proof file: a4037b6. Scope: Sections 515 to 520 read completely; registry rows R691 to R696 read
completely (the proofs live in the registry rows; the sections are summaries). Not in scope: Section 521 (arrived
during the run), write-up Section 20, the external papers (web fetch refused in this unattended run).

Findings by result
- R691 (ii) arank(T_Q) <= 3 rank A: OK. MINOR wording: a piece u v^T + v u^T contributes slice rank <= 6 (two
  products in each of the three terms), i.e. 3 per unit of rank; cleaner: Ak lies in the column space of A.
  Uses arank <= slice rank over F2 (standard).
- R691 (iii) sub-box bound: OK (restriction monotonicity; h*k = g*k = 0 on disjoint supports; pivot argument for
  Bernoulli(1/4)).
- R691 (iv) structure: OK; U_i V_i = sum_(e != f) u_e v_f x_e x_f + sum u_e v_e x_e, so the residual has even
  off-diagonal coefficients; 4^r characters of (Z/4)^r, coefficients of modulus <= 1.
- R692 (i): OK. L_h off-diagonal A_ef (h_e + h_f), diagonal (Ah)_e (A_ee = 0); identity blocks on E1 meet H and
  E1 minus H; information set; constant log2(2/(1 + 2^(-1/2))) = 0.2284.
- R692 (ii): OK. Low rank: M = sum of at most s pieces; i^(W^2) = i^W (-1)^(B_w) has M = w w^T; (-1)^(UV) has
  M = u v^T + v u^T; quotient has M = 0, a classical character. Sharper: character times function of rank M parities.
- R692 (iii): OK with MINOR on the order of quantifiers (eps, A, W = 4^(A/c0), eps/W, s0) and uniformity of o(1).
- R693 (i), (ii): OK. (iii) is conditional (C1490), read as a plan.
- R694: script re-run; one arank value recomputed independently. Literature sentence not verified.
- R695: data only; script re-run, same numbers; not recomputed independently.
- R696 (i), (ii): OK, bijection confirmed exhaustively at N = 3. (iii) citation not opened.

Tests. Command: python3 audits/scripts/audit_r1650_r1655_nonclassical.py (5 s). Output:

    A  R693 (i) third derivative = 4 T_F mod 8: cases 557056 nonzero T 15304 failures 0
    B  R693 (ii) planting = coordinate restriction of T_F: cases 138960 nonzero T 52336 failures 0
       K_1,1 1.193  K_2,2 1.541  K_3,3 3.591  K_4,4 3.696 (rank A = 2); clique 2.069, 2.905, 3.735;
       matching 2.385, 3.578, 4.771; path 2.069, 2.905, 3.735 (N = 4, 6, 8)
    C  graphs 49 h tested 3508 | rank L_h < wt(Ah)/2: 0 | formula mismatch: 0 | arank > 3 rank A: 0 |
       arank < 0.2284 rank A: 0 | sub-box failures: 0 | min arank/rankA 0.467
    D  R691 (iv) decomposition with rank(A)/2 products, residual 2B + L: cases 200 failures 0
    E  degree-2 phases, all (L mod 4, B) for N = 3, 4: cases 16896 | Walsh support affine dim > rank M: 0 |
       abs(E f)^2 > 2^-rank M: 0 | max affine dim by (N, rank M) = rank M in every class
    F1 R696 (i), N = 3: phases modulo degree-2 phases 128 distinct T_F 128 unbalanced T_F 0 | balanced forms 128
    F2 R696 (ii) criterion l_f B_ee = l_e B_ff: cases 2100 mismatches 0 unbalanced 1790
    G  arank(T_F) for paths2/4 + weight/8 at K_5: 7.58 (author: 7.58)

Author scripts re-run (experiments/s41/r1650_bipartite.py, r1651_c1488b.py, r1652_mixed.py, r1653_k5phase.py,
r1654_corr.py, r1655_realize.py; 13 s the longest): all outputs as recorded, 0 failures.

Verdict: R691 to R693 (i), (ii), R696 (i), (ii): second AI audit: no gap found. R693 (iii), C1490, C1491 are open
or conditional by the author's own statement. Not an independent human review.


## Audit pass of 2026-12-09 (run 136, second unit): Section 521 (R697), partial

Audited commit of the proof file: 4b0c515. Scope: Section 521 and registry row R697 read completely; computation checked
in part only.

Command: python3 audits/scripts/audit_r1656_integrate.py (5 s). Output:

    family members with non-constant third difference: 0
    span dim of (a),(b),(c): 10 | each: a 4, b 10, c 6, d 14 | with (d): 14
    balanced symmetric forms: 2^14
    balanced forms of slice rank 1: 15 | equal to the forms l(x)l(x)l: True | in the span of (a),(b),(c): 0 |
    realized by (d): 15

Findings: R697 (i): OK (reproduced). R697 (ii): NOT reproduced (slice rank classes 2 to 4 and the minimal number
of summands); the class sizes sum to 16384, which is consistent. Remarks: the 4 missing dimensions are the diagonal
entries; family (d) alone spans everything at N = 4.
Verdict: R697 (i): second AI audit: no gap found. R697 (ii): not audited. Not an independent human review.

## Audit pass of 2026-12-09 (run 137): Sections 522 (R698) and 525 (R701)

Audited commit of the proof file: 46cb024. Scope: Sections 522 and 525 and the registry rows R698, R701 read
completely (the proofs are in the rows). Citations not opened (no web access in this run).

R698 (i) balanced is basis-free; T_(F o A) = T_F o A. OK. Rederived by hand (off-diagonal terms of T(x,x,y)
cancel in pairs over F2); 300 random symmetric forms at N = 4 (86 balanced), all x, y: 0 failures.

R698 (ii) INTEGRATION LEMMA. OK. Steps checked: (1) srk <= r gives X, Y, Z with total codimension <= r and
T = 0 on X x Y x Z, hence on V^3, V the intersection; only the vanishing subspace is used, so non-symmetric slice
pieces are harmless. (2) In coordinates (u, v), V = {u = 0}, all entries of T' = T o A with indices in v vanish, so
every monomial of the R696 phase F0 (C: distinct triples, Q_ef = T'[e][e][f], L_e = T'[e][e][e]) meets u. (3) F0 is
a function of u, l_ab(v) mod 2, q_a(v) mod 2, W_a(v) mod 4: m = s + C(s,2) + 2s <= r + C(r,2) + 2r blocks, at
most 2^(s + C(s,2) + s) 4^s joint values. (4) F o A / F0 has trivial third difference and value 1 at 0, hence is
e(R) with R of degree <= 2; composing back with A^(-1) keeps the degrees. Test from scratch: phases built in
hidden adapted coordinates (arbitrary degree-2 part), composed with a random invertible map; the auditor's code
sees only the value table, computes T_F, checks T_F = 0 on V^3, picks its own random basis of V and complement,
and runs (2) to (4).

R698 (iii). Conditional on R693 (bias(T_P) >= delta^8) and on the cited bound srk <= 5 ark + 4 log_q(ark + 1) + 29
(Lampert, Discrete Analysis 2025; recorded in LITERATURE.md, round 1643; NOT opened by the auditor). Given both,
the deduction is immediate from (ii). Correction to R697 (period 4 in W): OK.

R701. OK. Gowers-Hoelder exponent 16/5 at k = 4 is standard; the example shows only that small U4 norm does not
bound the planted advantage, which is all that is claimed.

Command: python3 audits/scripts/audit_r1657_r1661.py (43 s). Output, parts A and D:

    == A. R698 ==
    (i) balanced iff T(x,x,y)=T(y,y,x): 300 random symmetric forms (86 balanced), failures 0
    (ii) N = 6, codim 1: 8 phases, all steps hold: True; fibres of the block map: [8, 12, 14, 16] of 64 points; m = 3
    (ii) N = 6, codim 2: 8 phases, all steps hold: True; fibres of the block map: [48, 56, 60, 64] of 64 points; m = 7
    (ii) N = 6, codim 3: 8 phases, all steps hold: True; fibres of the block map: [48, 64] of 64 points; m = 12
    correction to R697: W/8 + C(W,2)/4 + C(W,3)/2 has period 4 in W (W < 64): True | values on W = 0..3: [0, 1, 4, 5]
    == D. R701 ==
    Gowers-Hoelder ||1_A||_U4^16 <= dens^5: 24 random sets (N = 3, 4), failures 0; equality for the 2 singletons; recursive U4 formula against the 16-point definition (N = 3): True
    n = 6, k = 4: graphs with a k-clique 5142 of 32768, rho = 0.15692, rho^(5/16) = 0.5606, (1 - rho)/2 = 0.4215
    n = 6, k = 5: graphs with a k-clique 172 of 32768, rho = 0.00525, rho^(5/16) = 0.1939, (1 - rho)/2 = 0.4974

Weakness of the test: at N = 6 with codim 2, 3 the block map is nearly injective, so 'F0 is a function of the
blocks' is tested sharply only for codim 1; the step is true by inspection of the monomials.
Verdict: R698 (i), (ii): second AI audit: no gap found. R698 (iii): no gap found in the deduction; conditional on a
citation not opened. R701: second AI audit: no gap found. Not an independent human review.

## Audit pass of 2026-12-09 (run 137, second unit): Sections 523.2 (R699 (ii)) and 526 (R702)

Audited commit of the proof file: 46cb024. Scope: 523.2 and Section 526, registry rows R699 (part (ii) only) and
R702 read completely; experiments/s41/r1661_rule.py read, not run. NOT audited: 523.3 / R699 (iii) (reduction to
C1492: cited partition-rank bounds, coset step), Section 524 (R700).

R699 (ii) rule for T_H. OK, now with a complete finite proof: T_H is additive in the phase; a monomial phase
c x^S / 2^(5-|S|) depends only on the coordinates of S; for |S| = 1..4 at N = |S| and c in {1, 3, 5, 7, 2} the
fourth difference was computed for all directions and all x: constant in x (so the phase has degree <= 4),
multilinear, and on unit vectors equal to (c mod 2) [set of directions = S]. Summing over monomials gives the rule
for integer coefficients in every N.

R702 PAIR INTEGRATION LEMMA. GAP (presentation): the row's proof is a description ('the carries of qt mod 4 and
W mod 8 produce exactly the C, Q, L rule'), verified for N <= 5 only. REPAIRED by a complete proof: P P2 is an
integer multilinear polynomial of degree <= 4 on 0/1 vectors with
  m_a = w_a w2_a,
  m_ab = w_a w2_b + w_b w2_a (mod 2),
  m_abc = 2 sum over a of (w_a a2_bc + w2_a a_bc) (mod 4),
  m_abcd = 4 sum over the pairings of (a_ab a2_cd + a_cd a2_ab) (mod 8),
so G = e(P P2 / 8) = e(D/2 + C/4 + Q/8 + L/16) with D = m/4, C = m/2, Q = m, L_a = 2 m_a, and R699 (ii) gives T_G;
comparison with S[abcd], S[aabc] = w_a A2_bc + w2_a A_bc, S[aabb] = w_a w2_b + w_b w2_a (the repeated pairings
cancel in characteristic 2) gives T_G = REAL(S(B, B2)), for every lift. Full text in the auditor note after
Section 526 of the proof file. Statement unchanged.

Command: python3 audits/scripts/audit_r1657_r1661.py. Output, parts B and C:

    == B. R699 (ii) ==
    monomial phases c x^S / 2^(5-|S|), |S| = 1..4, c in {1,3,5,7,2}: fourth difference constant in x for ALL h, equal to c [support of the directions = S] on unit vectors, multilinear: True
    random H = e(D/2 + C/4 + Q/8 + L/16) with integer coefficients, N = 4: 20 phases, 5120 entries, mismatches 0
    == C. R702 ==
    N = 4: 40 pairs (B, B2) with random lifts (w mod 8, A mod 4): coefficient identities failing 0; entries of T_G 10240, mismatches with REAL(S) 0; control /16: fourth difference not constant or not +-1 in 38 of 40
    N = 5: 16 pairs (B, B2) with random lifts (w mod 8, A mod 4): coefficient identities failing 0; entries of T_G 10000, mismatches with REAL(S) 0
    N = 6: 6 pairs (B, B2) with random lifts (w mod 8, A mod 4): coefficient identities failing 0; entries of T_G 7776, mismatches with REAL(S) 0

Remark for the research session: the same coefficient method gives T_G for any product of integer-valued
polynomial lifts without tracking carries (reduce to multilinear form, read the 2-adic valuations), and shows at
once why /16 fails (m_ab is odd in general, so Q/16 has degree 5).
Verdict: R699 (ii): second AI audit: no gap found. R702: second AI audit: gap repaired (proof written out; statement
unchanged). C1492, C1493 remain conjectures. Not an independent human review.


## Audit pass of 2026-12-09 (run 138): Sections 527 (R703), 528 (R704, F354), 529.1 (R705), 532 (R708), 533 (R709)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 206ade2 (blob 23f730c9a2 before the auditor notes),
Sections 527, 528, 529.1, 532.1 to 532.3, 533.1, 533.2, and the registry rows R703, R704, R705, R708, R709, with
FAILED_APPROACHES F354 and OPEN_PROBLEMS C1493b, C1493c, C1494, C1496. Read completely, line by line.
NOT audited: 523.3 (R699 (iii)), 524 (R700), 529 F355 data, 530 (R706), 531 (R707), 532.4 / R708 (iii),
the searches of 533.3; citations (Naslund 2020; arank / prank equivalence) not opened.

R703 (span of pair pieces = {L = 0}): OK. Using the coordinates of REAL(S(B, B2)) proved in run 137
(D_abcd = sum over pairings of A_ab A2_cd + A_cd A2_ab; C_abc = sum of w_a A2_bc + w2_a A_bc; Q_ab = w_a w2_b +
w_b w2_a; L = 0): (E_ab, E_cd) -> D_abcd alone; (diag e_a, E_bc) -> C_abc alone; (diag e_a, diag e_b) -> Q_ab
alone. So the generators are unit vectors (the row's 'modulo D terms', 'modulo C and D terms' is more cautious
than needed). 'Already rank-1 pairs span' is claimed in general and was checked by the author for N <= 6 on
samples: MINOR, proof supplied for every N: (e_a, e_b) -> Q_ab; (e_a, e_b + e_c) -> C_abc + Q terms;
(e_a + e_b, e_c + e_d) -> D_abcd + C, Q terms. S(B, B) = 0: each pairing term appears twice. Degree of
e((2qt+W)^2/8) <= 3 checked by hand (qt^2/2 = qt/2 mod 1; W^2/8 has terms x_a/8 and x_a x_b/4).
Author's self-criticism 1 (spans from 3000 samples) removed: the map (B, B2) -> REAL(S) is bilinear, so the span
over basis pairs is the exact span (N = 4 to 8).

R704 (T of e(lt/16) = l^4): OK. lt = (1 - prod(1 - 2 x_i))/2 = sum over nonempty S of (-2)^(|S|-1) x_S; numerators
of lt/16 at |S| = 1, 2, 3, 4 are 1, -1, 1, -1 over 16, 8, 4, 2 (all odd), integer for |S| >= 5; R699 (ii) gives 1 at
every index tuple inside supp l and 0 otherwise. e(|x|/16): L = 1, other coordinates 0.

F354: GAP (the stated conclusion does not follow). F354 says C1493b fails because l^4 (l = all-ones) has L
coordinates of support N. C1493b as recorded (OPEN_PROBLEMS, Round 1662) contains 'plus a remainder vanishing on a
subspace of codimension O_r(1)'; l^4 vanishes on (ker l)^4, so it is a legal remainder and C1493b holds for it with
no other piece. C1493b is therefore not refuted. Moreover C1493b <=> C1493c <=> 'T restricted to some V of
codimension O_r(1) is a sum of O_r(1) pair pieces' (= C1493d): slice pieces, pieces l^4 and a bounded L-part all
vanish on a common kernel of boundedly many linear forms and can be moved into the remainder. The pieces matter only
for the integration step ('C1493c implies C1492'), which needs every form vanishing on V^4 to be integrated: this is
the coset step of 523.3, unchecked by the author and unaudited. Annotated after Section 528; statement of R704
unchanged; no registered result uses F354. Not repaired in FAILED_APPROACHES.md itself (append-only pointer in
AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md).

R705 (classical slices): OK. Leibniz with a linear factor, valid for arbitrary (also repeated) directions.
F355 data not reproduced.

R708 (i), (ii): OK (see the note after Section 532). (iii) not audited.

R709 (i): OK. bias(T) = E_y 2^(-arank B_y) and bias(Phi T) = E_y 2^(-rank D_y) are the definitions; additivity of
x -> B_y(x, x) uses symmetry of T only; Jensen with C >= 1. (ii): rank D = 1 case and the bound 1/2 + 2^(-d-1) OK.
C1496 open; exhaustive hostile test for small (n, m): no violation.

Command: python3 audits/scripts/audit_r1662_r1667.py (4 s). Output:

    A  R703
      A1 N=4: span over all pairs (exact, by bilinearity) = 11, D+C+Q = 11, total = 15
      A1 N=5: span over all pairs (exact, by bilinearity) = 25, D+C+Q = 25, total = 30
      A1 N=6: span over all pairs (exact, by bilinearity) = 50, D+C+Q = 50, total = 56
      A1 N=7: span over all pairs (exact, by bilinearity) = 91, D+C+Q = 91, total = 98
      A1 N=8: span over all pairs (exact, by bilinearity) = 154, D+C+Q = 154, total = 162
      A2 N=6: generators (E_ab,E_cd), (diag e_a,E_bc), (diag e_a,diag e_b) not equal to a single unit vector: 0
      A3 N=4: span over ALL rank-1 pairs = 11 of 11
      A3 N=5: span over ALL rank-1 pairs = 25 of 25
      A3 N=6: span over ALL rank-1 pairs = 50 of 50
      A3 N=7: span over ALL rank-1 pairs = 91 of 91
      A3 explicit triangular rank-1 generators, failures: 0
      A4 N=4: symmetric B (all 1024) with S(B,B) != 0 at some index: 0
      A5 phase level (N = 4, 5; random and rank-1 pairs, random lifts): entries 1890, mismatches 0
    B  R704
      N=4, all 15 l, random vector quadruples: entries 22500, mismatches (incl. non-constant) 0
      N=5 unit indices: entries 2170, mismatches 0
      N=6 unit indices: entries 1638, mismatches 0
      e(|x|/16) N=4: entries differing from the diagonal: 0
      e(|x|/16) N=5: entries differing from the diagonal: 0
      e(|x|/16) N=6: entries differing from the diagonal: 0
    C  F354 versus C1493b
      l = all-ones, N = 6: l^4 vanishes on (ker l)^4 (codimension 1): True by definition; |ker l| = 32
    D  R705
      T(e(l c/2)) = SL(l, T3): entries 10740, mismatches (incl. non-constant) 0
    E  R708
      Phi(T_P)(x,y,z) = T3(2P)(x,y,z): entries 7200, mismatches 0
      'T alternating iff C, Q, L even' disagreements: 0
    ALL CHECKS PASSED
    F  C1496 exhaustive (n = 2: m <= 3; n = 3: m <= 3; n = 4: m = 2)
      n=2 m=2: violations 0, equality cases with d > 0: 15
      n=2 m=3: violations 0, equality cases with d > 0: 39
      n=3 m=2: violations 0, equality cases with d > 0: 77
      n=3 m=3: violations 0, equality cases with d > 0: 1015
      n=4 m=2: violations 0, equality cases with d > 0: 345
    ALL CHECKS PASSED (F)

Verdict: R703, R704, R705, R708 (i) (ii), R709 (i) (ii): second AI audit: no gap found. F354: second AI audit:
OPEN GAP in the conclusion (C1493b is not refuted by the example; it is equivalent to C1493c and C1493d).
C1493c/d, C1494, C1495, C1496 remain conjectures. Not an independent human review.


## Audit pass, run 139 (2026-12-09): Sections 530, 531 (R706, R707) and 534 to 542 (R710 to R717)

Audited commit of the proof file: 2e3428b (last non-auditor commit touching it). Scope: the statements are in
the sections, the proofs in the registry rows R706, R707, R710 to R717; both were read completely. Section 543
(R718, added during this run) was not read.

### Findings by result

- R706 (i) closed form T(e(lt x_S/2^(j+1))) = sum of E_(S union U): OK. Each step rederived: lift formula
  (1 - prod(1 - 2 x_i))/2; degree |V| + k - 1 of x_V/2^k; odd multiples of a top monomial have the same T mod 2.
- R706 (ii) pair identification: OK; the section calls the argument a sketch (530.4 item 1). A complete proof by
  inspection of the three pairings is written in the auditor note after Section 531. No hypothesis is missing
  (S and L1 disjoint is used).
- R706 (iii): OK (additivity of T, of lt P3 in P3).
- R707 (i) equivariance, multilinearity: OK. (ii) vanishing on (ker l)^4: OK; the two implicit facts (monomial
  basis of non-classical cubics; lower monomials times y_1 stay of degree <= 3) hold. (iii) partition rank <= 4:
  OK, explicit F_i tested.
- R710 (i) Fourier form: OK. (ii) monotonicity and normal form: OK; the reduction was written out with an explicit
  projection and tested. (iii) affine lemma: OK (valid for rectangular matrices and any linear family).
  (iv) weak step: conclusion OK, wording MINOR: 'pivot and (iii)' does not work as stated, since the Schur
  complement P + c c^T is quadratic in lambda_1; the principal block P is affine and rank N >= rank P suffices.
  (v) data: counts are of unordered tuples (MINOR); not re-run with the author's scripts, but the same statement
  was tested exhaustively in run 138 (part F) and again here through the normal form.
- R711 (i): OK. (ii) example: reproduced (27). (iii) coordinate rules: NOT audited.
- R712 (i) parity: OK. (ii) spectrum at d = 3: reproduced exactly. (iii) tensor form: OK. (iv) value 2/9 at
  d = 3 reproduced; 0.2319 at d = 4 not re-run.
- R713 (i), (ii), (iii): reproduced exactly with independent C code (all 2^24 forms, 18 s): no form above 81;
  spectrum identical; the 840 maximizers coincide as a set with the GL(4, F2) orbit of x o z computed separately
  in Python (and 28 at d = 3). With R710 (ii) this is C1496 for rank D <= 4; the statement is computer-assisted
  and now has two implementations. (iv) F4 counts: NOT audited.
- R714: one-flip drops at d = 3 reproduced ({0, 4, 6, 8}); d = 4, 5 NOT audited. Hill climbing at d = 5
  (3000 starts) reached 243 once and 207 three times, nothing in between: consistent with C1499, no proof.
- R715: the F3 example reproduced (|Z| = 153 > 125; diagonal 125). F4, F5 counts NOT audited.
- R716 (i) Abel summation: OK (sum over t = 0..d; MINOR). (ii): OK.
- R717 (i): reproduced (dominance in all forms at d = 3, 4). (ii) t = 1 lemma: OK, every step checked; the
  structure M_x = x v^T, v.x = 1 confirmed on 805 rank-one fibres; R1 independent in every form at d <= 4.
- Hostile tests of the open conjectures: no violation of C1496 or C1500 in 2,000,000 (d = 5) and 300,000 (d = 6)
  random forms nor along hill climbs on |Z| and on N_t. At d = 5 the climbs on N_t reach the bound exactly
  (6, 16, 26), so C1500 is tight at every level there; at d = 6 random starts stay far below (5 of 22, 23 of 42,
  46 of 57), which says the search is weak there, not that the bound has slack.

### Tests

Build and run: gcc -O2 -o audit_diag audits/scripts/audit_r1669_r1676_diag.c; ./audit_diag 3 0; ./audit_diag 4 0 > d4.txt
(18 s); ./audit_diag 5 1 2000000 7; ./audit_diag 6 1 300000 11; ./audit_diag 5 2 3000 3; ./audit_diag 6 2 400 5;
./audit_diag 7 2 60 9; ./audit_diag 5 1t 1500 t (t = 1, 2, 3); ./audit_diag 6 1t 200 t (t = 2, 3, 4);
python3 audits/scripts/audit_r1669_r1676_diag.py d4.txt (5 s); python3 audits/scripts/audit_r1665_r1666_slice.py (1 s).

Output (d = 3 and d = 4 exhaustive):

    d=3 mode=0 forms=512  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=3  max|Z|=27 (3^d=27)
    spectrum: 15:8 17:84 19:168 21:140 23:84 27:28
    d=4 mode=0 forms=16777216  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=4  max|Z|=81 (3^d=81)
    spectrum: 31:336 33:10080 35:110880 37:811440 39:1990800 41:3040632 43:3252480 45:2632680 47:1935360 49:1303960 51:672000 53:473760 55:220080 57:187320 59:50400 61:30408 63:25200 65:15120 69:13440 81:840

Summary lines of the sampling and climbing runs (spectra omitted):

    d=5 mode=1 forms=2000000  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=2  max|Z|=167 (3^d=243)
    d=6 mode=1 forms=300000  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=0  max|Z|=269 (3^d=729)
    d=5 mode=2 forms=3000  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=5  max|Z|=243 (3^d=243)
        (top of the spectrum: ... 191:3 195:4 203:1 207:3 243:1)
    d=6 mode=2 forms=400  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=1  max|Z|=361 (3^d=729)
    d=7 mode=2 forms=60  violations(|Z|>3^d)=0  dominance failures=0  R1 dependent=0  max|R1|=0  max|Z|=563 (3^d=2187)
    d=5 mode=11: max N_t reached = 6, bound 6;  mode=12: 16, bound 16;  mode=13: 26, bound 26   (0 dominance failures)
    d=6 mode=12: max N_t reached = 5, bound 22; mode=13: 23, bound 42; mode=14: 46, bound 57   (0 dominance failures)

Output of audit_r1669_r1676_diag.py:

    A: R711 (ii) example |Z| = 27 (27 expected)
    B: d = 3 orbit size 28 maximizers 28 equal True
    B: d = 4 orbit size 840 maximizers 840 equal True
    C: reduction R710 (ii): 1383 random maps, failures of [normal form, Pr_B <= Pr_U <= Pr_normal <= (3/4)^d]: 0; equality Pr_B = (3/4)^d in 153
    D: affine lemma R710 (iii): 4000 random (family, A), violations 0
    E: Fourier form R710 (i): 300 random maps, mismatches 0
    F: t = 1 lemma R717 (ii): rank-one fibres seen 805, failures of [M_x = x v^T, v.x = 1, R1 independent]: 0
    G: F3 example of R715: |Z| = 153 (153 claimed; 5^3 = 125)
    G: F3 diagonal |Z| = 125
    H: max Pr[(X_k, Z_k) = (1,1)] at d = 3: 2/9 = 0.2222222222222222 ; one-flip drops from maximizers: [0, 4, 6, 8]
    I: Abel summation identity of R716 (i) (sum over t = 0..d): mismatches 0

Output of audit_r1665_r1666_slice.py:

    A: R706 (i), N = 4: all S, j, all nonzero l; entries 7350, mismatches 0
    A: R706 (i), N = 5: all S, j, all nonzero l; entries 9300, mismatches 0
    B: R707 (ii), N = 4: quadruples in (ker l)^4 tested 18900, nonzero or non-constant 0; control: nonzero values with one direction outside ker l: 564
    B: R707 (ii), N = 5: quadruples in (ker l)^4 tested 27900, nonzero or non-constant 0; control: nonzero values with one direction outside ker l: 689
    C: R707 (i) equivariance, N = 4: 1800 tests, mismatches 0
    C: R707 (iii) T = sum_i l(h_i) F_i (explicit F_i), N = 4: 1800 tests, mismatches 0

Verdict: R706, R707, R710 (i) to (iv), R711 (i) (ii), R712 (i) to (iii), R713 (i) to (iii), R716 (i) (ii),
R717 (i) (ii): second AI audit: no gap found (three MINOR wording notes; one sketch completed). C1493d, C1496
beyond rank D <= 4, C1497, C1498, C1499, C1500 for t >= 2 remain conjectures. Not an independent human review.


## Audit pass, run 140 (2026-12-09): Sections 543 to 548 (R718 to R723)

Audited commit: b01198b (last commit touching the proof file). Scope: Section 543 (R718, F361), 544 (R719,
C1502), 545 (R720, F362), 546.1 (R721 (i)), 548 (R723 (i), (ii)); R722 read as an outline. Statements taken
from the THEOREM_REGISTRY rows (the proof file holds only tables). Author scripts not read.

### Findings by result

- R718 (VC dimension of R_t in the coordinate basis fails; rescue by a basis change): OK. Reproduced
  exhaustively: d = 3: 12 of 512 forms fail (all at t = 1), all rescued. d = 4, ALL 2^24 forms (the author
  sampled 20000): 37244 fail in coordinates (t = 1: 715, t = 2: 37244), every one has a single basis good for
  all t. Sauer-Shelah step: standard, OK.
- R719, proved case t = 1: OK (R_1 minus 0 independent by R717, so they are greedy basis vectors; a set of 0
  and coordinate vectors shatters no pair).
- C1502 (conjecture recorded by R719: in the greedy basis, VC(R_t) <= t for all t): **ERROR (false
  conjecture)**. Counterexamples at d = 5, t = 3, found by the C checker and verified by separately written
  Python. Pair strings per k, pairs (i<j) lexicographic:
  - F1 [0100000111] [1110011100] [0101100100] [0011001011] [0011001011]: ties ascending fail
    (basis 6, 2, 3, 9, 22; VC(R_3) = 4; |R_3| = 17); ties descending work.
  - F2 [1101000001] [1010011100] [0111100101] [1101001101] [1010110110]: ties descending fail.
  - F3 [1101100101] [1111100110] [1111100110] [1110101011] [0000001111]: ties ascending fail.
  - F4 [0101101111] [0000110000] [1001111111] [1111001000] [1100010111]: ties descending fail.
  - F5 [0001011110] [0000010110] [1011111010] [1011011000] [1011011110]: BOTH tie orders fail.
  The data claim of R719 (0 failures in 2000 random forms at d = 5) is consistent: the rate is about
  1.5e-6 per tie rule. Surviving statements: C1501 for these forms (20660 to 69888 of 83328 bases good for all
  t); 'some tie-breaking of the greedy rule works' (432 of 656, 920 of 1304, 47 of 56, 72 of 80, 64 of 80
  greedy-producible bases are good); C1500 (0 dominance failures in every run); C1502 at d <= 4 (exhaustive).
- R720 (i) J4, (ii) partition rank <= 10 by the 10 partitions with blocks of size <= 2, (iii) Lucas and
  |x|/8 of degree 3: OK by hand (Moebius function of the partition lattice mod 2; each term is a product of
  forms in disjoint groups of arguments) and numerically at N = 5, 6, 7.
- R721 (i) ||e(P)||_U4^16 = bias(T_P): OK. Hand proof: degree <= 4 makes the fourth additive derivative
  independent of x; it is then additive in each h, so takes values in {0, 1/2}; averaging over the last
  argument gives Pr[T(h1,h2,h3,.) = 0].
- R723 (i), (ii): OK (definition; conditioning on the first argument; Markov for a [0,1]-valued variable).
- R722: outline only; not a proof. Requirement noted: uniformity of the degree-3 case over the phase, and
  order of quantifiers (rank threshold first). No verdict.
- H-TZ: web read (fetch agent, arXiv 1101.1469, first ~40k characters read verbatim): Conjecture 1.18 GIP(s)
  and Theorem 1.20 ('GIP(s) is true for all choices of F and s') state the measurability form for polynomials
  of degree <= s + 1 with large U^(s+1) norm, with T-valued polynomials of degree <= s, all prime fields
  (examples F2, F3 named in Section 1.1). Matches H-TZ with s = 3. Caveats: AI reading of an extract; the
  extract prints 'V -> C' for the range of Q; the published version was not opened.

### Tests

    gcc -O2 -o vc audits/scripts/audit_r1677_r1678_vc.c
    ./vc 3 0        -> 512 forms; coordinate failures 12 (t=1: 12); all rescued; greedy failures 0 / 0
    ./vc 4 0        -> 16777216 forms (85 s); dominance failures 0; coordinate failures 37244 (t=1: 715,
                       t=2: 37244); one basis good for all t: 37244 (none: 0); greedy failures 0 / 0
    ./vc 5 1 2000000 12 -> coordinate failures 36 (all t=3); greedy failures 3 (asc), 3 (desc); both 0
    ./vc 5 2 6000 11    -> 59074 forms visited; greedy failures 87 (asc), 102 (desc); both orders 14
    ./vc 6 1 60000 4, ./vc 6 2 100 6, ./vc 7 2 15 7 -> no greedy failure (60000, 1314, 188 forms)
    python3 audits/scripts/audit_r1678_c1502_counterexample.py   (16 s; output summarized above)
    python3 audits/scripts/audit_r1679_r1682_u4.py               (9 s)
      A: N = 5, 6, 7: J4 mismatches 0; 10-term formula 0; multilinearity 0; alternating 0; Lucas True (w < 4096)
      B: N = 4, 5, 6, sigma_4/2 and 2 or 3 random non-classical quartics each: U4^16 - bias(T) = 0.0e+00 in all
         11 cases (0.384766 at N = 4, 5 and 0.192505 at N = 6 for sigma_4/2); averaging identity exact; Markov
         holds; R723 (i) mismatches 0

Verdict: R718, R719 (t = 1), R720, R721 (i), R723 (i) (ii): second AI audit: no gap found. C1502: false as
recorded (counterexamples above); C1501 and C1500 untouched. R722: outline, no verdict. Not an independent
human review.


## Audit pass, run 141 (2026-12-09): Sections 551 to 557 (R724 to R730)

Audited commit: 68b80f1 (last commit touching the proof file at audit time). Scope: Sections 553, 554, 555
read line by line and rederived (R726, R727, R728); Sections 551, 552, 556, 557 read, hand claim of R725
rederived, tables re-run with the author's scripts; interface with 396.1 (SPARSE-VDC), 510 (R686), 511 (R687)
re-read for the hypothesis 'classical / non-classical'.

Findings.
- R726 Step 1, R727, R728 (ii): GAP at an interface, repaired. SPARSE-VDC, R686, R687 are stated, proved and
  audited for classical P; they are applied to non-classical P (values in 2^(-D) Z). The proofs extend: the
  restriction of a non-classical polynomial to a coordinate (affine) subspace is non-classical of the same
  degree with top form T restricted; a non-classical Q of degree <= 2 has abs(E e(Q))^2 =
  E_h e(D_h Q(0)) 1[B(h, .) = 0] <= 2^(-rank B), B(h, y) = 2 D_h D_y Q symmetric (possibly non-alternating);
  everything after that only uses the D-linear form T. Full text in the auditor note at the end of the proof
  file.
- R726 Steps 0, 2, 4, 5, 6: OK. Step 3: conditional on Tao-Ziegler Theorem 1.20, not opened in this run (the
  fetch agent was refused: PROVENANCE_REQUIRED). Points for a human: T-valued hypothesis in GIP(s); K
  independent of the dimension; T-valued Q_i of degree <= s.
- R727: MINOR arithmetic (2^D eps/4 is not <= eps for D = 3; factor 2^D not needed for one phase).
- R728 (i): OK; MINOR: m must be 2 log n / log(1/(1-2p)) for the stated rate when delta < 1/4.
- R728 (ii): OK given the repaired interface and Theorem 1.20 for all s.
- R729: ERROR in one table entry (113 is an underflow-guard artifact; the model gives 999). No consequence.
- R724: reproduced in run 140. R725: criterion OK; table re-run with the author's script only.
- R730: tables re-run with the author's scripts only; heuristic statements, no verdict.

Tests.
    python3 audits/scripts/audit_r1686_r1688_nonclassical.py      (2 s)
      B: Fourier over the factor (H extended by 0), 5 factors, N = 5: max error 3.28e-15
      C: Delta(S) formula, n = 5, k = 2, 3: mismatches 0; split of 555.1 at p = 1/4: with m = log n/log 2 the
         second term has exponent -0.95 to -0.99 against the claimed -(2 - 4 delta) = -1.6 (delta = 0.1), -1.2
         (delta = 0.2); with 2 m it is -1.95 to -1.99 and the first term has the claimed exponent
      A: non-classical SPARSE-VDC / R686 chain: cases 900, failures 0, with non-alternating B 656,
         max ratio 1.0000 (equality cases exist in each degree)
    python3 experiments/s41/r1689_recursion.py, r1690_recursion2.py   (tables 556.2, 557.2 reproduced;
         K = 1 column: 113 versus 999 at log2 n = 10^6, see above)
    python3 experiments/s41/r1685_polymethod.py (11 s; table 552.2 reproduced), r1690_restrict.py (rows of
         557.1 at D = 4 reproduced)

Verdict: R726, R727, R728: second AI audit: gap repaired (non-classical form of the large-rank side); still
conditional on Tao-Ziegler Theorem 1.20 (unopened) and on the theorems cited in R687. R729: one data error
annotated. R724, R725: no gap found. R730: no verdict. Not an independent human review.


## Audit pass, run 142 (2026-12-09): Sections 558 to 565 (R731 to R737)

Audited commit: b9a506e (round 1697). Scope: Sections 558, 559, 562, 564 read completely and recomputed with
independent code; 560 (R733) and 565 (R737) read, tables NOT re-run (hill climbing; numpy script), only their
D = 1 rows and their conclusions examined; 561 and 563 are summaries (563 points to
proofs/FIXED_DEGREE_PLANTED_CLAUDE.md, audited in audits/AUDIT_FIXED_DEGREE_PLANTED_CLAUDE.md).

Findings
- R731 (558): OK, five rows reproduced. The closing inference of the registry row is an opinion.
- R732 (559): OK. Identity: conditioning on E(K) = 1 turns chi_S into (-1)^abs(S) if S is inside E(K) and into a
  mean-zero character otherwise. Bound: Cauchy-Schwarz over the 2^C(k,2) subsets, Jensen over K, Parseval.
- R733 (560): data only; D = 1 exact.
- R734 (562): OK, exhaustive maxima 3/20, 9/20 reproduced (2^21 quadratics, two edge sets).
- R736 (564): numbers OK. ERROR in the conclusion (and in C1508b): thresholds are not optimal among symmetric
  functions of degree <= D; the square wave 1[(w + c) mod 2D >= D] reaches about 0.30 D rho (0/1 units) on
  about 0.8 D^2 matching edges. Exact values in the auditor note at the end of the proof file and below.
  MINOR: section title says symmetric functions, the search is over thresholds.
- R737 (565): its conclusion ('no tested structure exceeds 1.1 D^(1/2)') is about thresholds of counts only
  and is superseded by the square wave on a plain matching.
- Auditor lemma: first-order optimum for quadratics is 3/2 (proof in the auditor note; exhaustive check below).

Tests: python3 audits/scripts/audit_r1691_r1697_single_step.py A B C D E (A, B, D, E under 1 s each; C about
2 minutes). Output:
    A n=4 k=3 edges=6 degree=6 monomials=11
    A n=5 k=3 edges=10 degree=9 monomials=155
    A n=6 k=3 edges=15 degree=15 monomials=4563
    A n=5 k=4 edges=10 degree=9 monomials=15
    A n=6 k=4 edges=15 degree=13 monomials=425
    B n=5 k=2: identity error (exact rationals) 0; Adv <= W <= bound 0.4472 holds; max Adv/bound 0.030
    B n=5 k=3: identity error (exact rationals) 0; Adv <= W <= bound 1.5492 holds; max Adv/bound 0.019
    C K4 k=2: exact max Adv (plus-minus one units) = 3/20; single edge 1/10; one optimizer: x0x1 + x0x2 + x1x2
    C K4 k=3: exact max Adv (plus-minus one units) = 9/20; single edge 3/10; one optimizer: x0x1 + x0x2 + x1x2
    C tri+03,34,14 k=2: exact max Adv (plus-minus one units) = 3/20; single edge 1/10; one optimizer: x0x1 + x0x2 + x1x2
    C tri+03,34,14 k=3: exact max Adv (plus-minus one units) = 9/20; single edge 3/10; one optimizer: x0x1 + x0x3 + x1x3
    C auditor lemma: max over the 2^21 quadratics of |sum_i hat F(e_i)| = 3/2 (claimed <= 3/2); one optimizer: x0x1 + x0x2 + x1x2
    D degree of TH_t on m <= 12 variables: full ANF versus the rule max{s <= m: C(s-1,t-1) odd}: mismatches 0
    D deg MAJ_m (t = ceil(m/2)), m = 1..16: [1, 2, 2, 4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16]
    D thresholds, first order in rho, m <= 200: D=1: 0.500 (m=1,t=1); D=2: 0.750 (m=3,t=2); D=4: 1.094 (m=7,t=4); D=8: 1.571 (m=15,t=8); D=16: 2.239 (m=31,t=16); D=32: 3.179 (m=63,t=32)
    D exact at n=10000 k=16 (MAJ_(2D-1)): D=1: 0.500, D=2: 0.750, D=4: 1.094, D=8: 1.571, D=16: 2.239, D=32: 3.179
    E formula adv_sym against enumeration of K (32 random symmetric f): mismatches 0
    E square wave 1[(w+c) mod 8 >= 4] on 12 variables: GF(2) degree <= 4 for every shift c (full ANF, 4096 points)
    E ALL symmetric functions of GF(2) degree <= 2 on m <= 40 matching edges, first order: best 0.7500 at m = 3, values f(0..m) = 0011
    E ALL symmetric functions of GF(2) degree <= 4 on m <= 60 matching edges, first order: best 1.2568 at m = 13, values f(0..m) = 00011110000111
    E ALL symmetric functions of GF(2) degree <= 8 on m <= 110 matching edges, first order: best 2.4171 at m = 51, values f(0..m) = 0011111111000000001111111100000000111111110000000011
    E n=1000 k=8, Adv/rho (0/1 units): D=4: wave m=12 exact 1.160 (first order 1.160) vs MAJ 1.094; D=8: wave m=52 exact 2.370 (first order 2.370) vs MAJ 1.571; D=16: wave m=208 exact 4.765 (first order 4.765) vs MAJ 2.239; D=32: wave m=496 exact 8.595 (first order 8.595) vs MAJ 3.179
    E n=10000 k=16, Adv/rho (0/1 units): D=4: wave m=12 exact 1.160 (first order 1.160) vs MAJ 1.094; D=8: wave m=52 exact 2.370 (first order 2.370) vs MAJ 1.571; D=16: wave m=208 exact 4.765 (first order 4.765) vs MAJ 2.239; D=32: wave m=832 exact 9.541 (first order 9.541) vs MAJ 3.179
  Scope of the degree check in E: full ANF at m = 12, D = 4; the symmetric rule (coefficient of a size-s monomial
  = sum over w subset s of f(w) mod 2) for the reported waves with m <= 700; for m = 832 (D = 32) the degree
  rests on the bit argument (bit 5 of w + c) only. The wave search uses m in steps of D/2 up to D^2 + D with
  the up-step at ceil(m/2); it is a lower bound on the best wave, not an optimum.

Verdict: R731, R732, R734, R736 (i) (ii) and the numbers of (iii): second AI audit: no gap found. Conclusion of
R736 / R737 and conjecture C1508b: ERROR in the conjectured growth (counterexample family: square waves; c_D is
at least linear in D). R733, R737 tables: not re-run. Not an independent human review.



## Audit pass, run 143 (2026-12-09): Sections 566 to 573 (R738 to R745)

Audited commit: f3caed3 (round 1705). Scope: Sections 566 to 573 read completely; every exact table recomputed
with independent code EXCEPT: random-quadratic rows of 567.2, the hill-climbing table 568.2, the n = 7 rows of
569.2 (sampled edge sets), the last column of 573.1. Citations: abstracts and introductions of arXiv 2107.10797
and 2412.10842 read through a fetch agent (first web access since run 140); CHLT 2019 and CHHL not opened.

Findings
- R742 (iii), C1511: ERROR (literature status). L_(1,1) <= 4d for all degree-d F2-polynomials is a theorem of
  Chattopadhyay-Hatami-Lovett-Tal (ITCS 2019), as quoted in the introduction of arXiv 2107.10797. C1511 is not
  open; the first-order constant is Theta(D) for all polynomials (0.6 D to 4 D). Open in the literature:
  L_(1,2) = O(d^2) (CHLT conjecture = C1512) and L_(1,k) = O(d)^k.
- R742 (i), (ii): citations agree with the sources (symmetric: Theorems 8, 9, 16; degree 2: Theorems 1, 2).
- Auditor lemma: max over all F2-quadratics (any N) of L_(1,2) is 21/8 (K_7 = the symmetric table of R744);
  L_(1,1) <= 3/2. Proof in the auditor note at the end of the proof file.
- R738: OK; MINOR wording ('diverges'; crossover level).
- R739: OK (three exact rows). R740 (i): OK; (ii) not re-run, D = 3 entry superseded by R745.
- R741: n = 1000 rows OK. R742 (iv): OK. R743: OK. R744: OK. R745: five rows OK; MINOR: composition rule needs
  a balanced inner function (counterexample AND(x, AND(y1, y2))).

Tests
    gcc -O2 -o /tmp/lv audits/scripts/audit_r1705_levels_all.c; /tmp/lv N D     (N = 5, D = 3: under 2 s)
      N=4 D=1: 1.0000, 1.0000, L12 1.0000      N=5 D=1: 1.0000, 1.0000, 1.0000
      N=4 D=2: 1.5000 (tt e8e8), 1.5000, 2.0000 (tt 5c3a)      N=4 D=3: 1.5000, 1.5000, 2.0000
      N=5 D=2: 1.5000, 1.5000, 2.5000 (tt 144e7228)            N=6 D=2: 1.5000, 1.5000, 2.5000
      N=5 D=3: 1.7500 (tt ffe8e800), 1.7500, 2.5000
    python3 audits/scripts/audit_r1698_r1705_levels.py     (3 s)
      A D=1: level-1 max 1.0000 at N=1 | level-2 max 1.0000 at N=2 g=010 | ratio 1
      A D=2: 1.5000 at N=3 g=0011 | 2.6250 at N=7 g=01100110 | ratio 2 at N=2 g=001
      A D=3: 1.5000 at N=3 | 2.6250 at N=7 | ratio 3 at N=3 g=0001
      A D=4: 2.5137 at N=13 g=00011110000111 | 9.2915 at N=25 | ratio 4 at N=4
      A D=8: 4.8341 at N=51 | 29.1633 at N=63 (cap) | ratio 8 at N=8
      B N=4: graph formula max 2 (4 edges, affine dim 2); N=5: 5/2 (10 edges, dim 4); N=6: 5/2
      B closed form: complete graphs max 21/8 at 7 vertices; complete bipartite max 9/4 at 6 vertices
      B component reductions hold for up to 4 components of up to 9 vertices: True
      C MAJ3 triangle   diff -0.27500 lvl1 -0.30000 lvl2 0 lvl>=3 +0.02500 | E|Delta| 0.2750 max 1.0000 nonzero 0.500
      C MAJ3 matching   diff -0.30000 lvl1 -0.30000 | 0.3000 max 0.5000 nonzero 0.600
      C triangle parity diff -0.08203 | E|Delta| 0.0820 max 0.0820 nonzero 1.000
      C wave c=0 K4     diff -0.40000 lvl1 -0.37500 lvl2 -0.03750 M2*L12 0.04688 lvl>=3 +0.01250
      C wave c=2 K4     diff -0.07500 lvl1 -0.15000 lvl2 +0.07500 M2*L12 0.09375
      C wave c=0 matching+3 diff -0.39375 lvl1 -0.37500 lvl2 -0.01875 M2*L12 0.04688
      C all 19 cases: identity exact, level 1 = -rho sum hat F(e), |level 2| <= M2 L12: True; largest 0.07500
      D n=1000 k=8 matching: D=2: 1.5000 (m=3); D=4: 2.5137 (m=13); D=8: 4.8341 (m=51); Adv = E|Delta| each
      E chain truth table ffe8e800, coefficients 1/4, 1/4, 1/4, 1/2, 1/2, sum 7/4
      E AND(x0, z): 1/2; after z := AND(y1, y2): 1/4
  The brute force (B against the C program) confirms the graph formula for N <= 6 only; the value 21/8 at N = 7
  rests on the proof and on the symmetric computation (A), not on an exhaustive run over 2^28 quadratics.

Verdict: R738, R739, R740 (i), R741 (n = 1000), R742 (i) (ii) (iv), R743, R744, R745: second AI audit: no gap
found (two minor wordings). R742 (iii) and C1511: ERROR in the literature status (the bound is known: 4d).
Not an independent human review; the CHLT paper should be opened by a human or a later run.


## Audit pass, run 144 (2026-12-11): Sections 574 to 578 (R746 to R750) and 580 to 583 (R752 to R755)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 10e0184 (blob ddc64c64ef before the auditor note),
lines 19642 to 19764 and 19784 to 19872, read completely, together with the registry rows R746 to R750 and
R752 to R755 (the statements and proofs are in THEOREM_REGISTRY.md; the proof file holds summaries and data).
NOT audited: Section 579 (R751, hill-climbing data, r1711_dom5.c); the table 576.2 (random and hill-climbed F
at n = 7); the n = 7 brute-force runs of the author (replaced by n = 5, 6 here); rows of 578.2 not listed
below (star with 156 leaves, n = 10^6 clique of size 11, the "large shapes" sentence).

Findings by result.

R746 (read-once composition, level 1). OK. Rederived: E[chi_i | u_j] is affine in the two-valued u_j; the two
moment equations give b = hat g_j(e_i)/(1 - mu_j^2), a = -mu_j b; conditional independence of chi_i from the
other blocks given u_j gives the formula. The law of u must be the product law with means mu_j (stated). The
five table rows were also recomputed by hand from the lemma (7/4, 9/4, 9/8, 9/4, 7/4). (iii) rests on the CHLT
citation (run 143; original paper still not opened).

R747 (clique probabilities, level-wise bounds). OK for (i), (iii). MINOR N1, N2 for (ii) / table 575.2: the
script criterion is per term, the registry says "sum"; under the sum reading D = 4 gives v <= 4 (0.0115 at
v = 5); the last row's -5.4 is the l = 1 term, the full-clique term is -6.3. The ratio formula
[(c D)^((v+1)/2) k/n]^(v-2) was rederived (C(v,2) - 1 = (v-2)(v+1)/2).

R748 (vertex Moebius decomposition). OK. (i) is Moebius inversion of phi(W) = sum over U subset W of Psi(U);
confirmed exactly on random F at n = 5 (two F) and n = 6 (one F), all k. (iii), (iv) are data and a fitted law,
not audited.

R749 (matching counts). OK. Lemma rederived (toggle an unpaired vertex; per pair the weights are +1 for "both
in W" and 1 - 2 = -1 for the rest). Tail: sum over j >= 2 of 2 x^j/j! <= x^2 e^x, so the stated 2 x^2 e^x
holds with room. Table 577.2 reproduced to all printed digits by a DIRECT count of the number of full pairs in
a uniform k-set (not through the lemma); lemma sum = direct count as exact rationals. Remark: at n = 10^4,
k = 16, D = 16 (m = 205) the proved bound 2 x^2 e^x is 0.92 rho, so there the smallness of the tail (1.5e-9)
is data, not a consequence of (ii); (ii) is an asymptotic statement for m = o(n/k).

R750 (stars, cliques, K_(a,b)). OK. Vanishing and the three closed forms rederived; brute force at n = 6
(star m = 4, clique r = 4, K_(2,3), and a path as control of the general vanishing): 0 mismatches. Nine rows
of 578.2 reproduced to all printed digits. (iv) is a numerical conclusion, correctly labelled.

R752 (N_1 <= d + 1). OK. Every step checked; the argument is shorter than R717 (ii) and uses only symmetry
and M_x x = x. Exhaustive d = 3, 4: histograms identical (344/140/28; 16310056/444480/21840/840), 0
biorthogonality violations; random d = 5, 6, 7 (half sparse): 0 violations.

R753 (I odd). OK. |Z| = sum_x 2^(d - rank M_x); the swap has the single fixed point (0,0) because
B(x,x) = x. Distributions of I at d = 3, 4 identical. The general sentence (I = #{x : B(x,x) = 0} mod 2 for
symmetric B) holds: 0 failures in 100000 random symmetric B, d = 2..6.

R754 (no congruence beyond parity). OK. All residue counts identical.

R755 (polynomial-method criterion). OK for (i), (iii); MINOR N3 for the wording of (ii). All eight dependency
counts identical (56, 140; 10080, 111328; 2427312, 11485888; 0 at t <= 1).

Tests.
    python3 audits/scripts/audit_r1706_r1710_vertex_levels.py        (4 s)
      A five rows: degrees 3, 4, 4, 8, 4; sums 7/4, 9/4, 9/8, 9/4, 7/4; lemma exact True; 200 random
        compositions with arbitrary (also constant) inner tables: 0 mismatches; AND(x, AND(y1,y2)): 1/4
      B l = 1..6: 2/7, 4/35, 4/35, 1/35, 1/35, 1/35 (brute = formula); controlled v (sum reading): 13, 8, 4,
        2, 10, 2; log10 at the full clique 142.0, 291.4, 440.7, 739.3, 17878.6, -6.3 (max over v: -5.4)
      C n = 5, 5, 6: Moebius = Fourier-by-vertex-set error 0; planted identity error 0
      D 16 tables: 0 mismatches; diff/rho 2.5137, 4.8341, -9.5756 (both n); tail/rho 2.3e-11, 1.9e-10,
        1.5e-9; 6.2e-18, 5.2e-17, 4.2e-16
      E 0 mismatches (4 shapes); star 13: 2.5137 / 2.5137 / 1.7e-5; clique 6: 2.4748 / 2.4756 / 8.0e-4;
        K_(4,4): -2.2555 / -2.2539 / 1.6e-3; star 51: 4.8340 / 4.8341 / 1.4e-4; clique 11: 4.8226 / 4.8234 /
        8.4e-4; clique 16: 2.9256 / 2.9241 / 1.6e-3; K_(7,7): 4.8288 / 4.8288 / 1.6e-5; n = 10^6: clique 6:
        2.4756 / 2.4756 / 1.7e-5; K_(4,4): -2.2539 / -2.2539 / 3.5e-5
    gcc -O2 -o /tmp/rs audits/scripts/audit_r1712_r1715_rank_strata.c; /tmp/rs      (53 s)
      output as quoted under R752 to R755; dominance failures 0 at d = 3, 4 (all forms, all t) and in
      200000 / 40000 / 6000 random forms at d = 5, 6, 7.

Verdict: R746 to R750, R752 to R755: second AI audit: no gap found (three MINOR points, annotated in the proof
file after Section 583). R749 (i), (ii), R752, R753 are complete short proofs; R750 (iv) and R748 (iv) are
numerical statements. Not an independent human review.

## Audit pass, run 145 (2026-12-11): Sections 584 to 590 (R756 to R762)

Audited file state: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 10e0184 (last research commit; ffe1bf6 is the
auditor commit of run 144). Scope: Sections 584 to 590 read completely, registry rows R756 to R762 read completely
(the statements and proofs are in the registry), author scripts r1716_rado.c, r1718_multicount.py,
r1719_starmatch.py (part b, c), r1720_sparseq.py read. NOT audited: Section 579 (R751: only the consequence
"no dominance violation, slack 0 at the binomial value" was seen again on random forms, the hill-climbed maxima
3^d of abs(Z) were not rerun); r1717_adv.c and r1721_l12cubic.c were not read (results compared only); the
literature paragraph R761 (i) (no paper opened, as the author says); table 587.2 (random samples, not reproducible
without numpy seeds; superseded by the exhaustive M = 2 run below); R762 (ii), (iii) beyond the withdrawal check.

Findings by result.

R756 (Rado test of C1516). OK. Rado's theorem applies: the V_x are finite sets of vectors of the linear matroid
of F2^(2^d), rank of a union = dim of the sum; an independent transversal has distinct members automatically. The
remark "S = R_t alone gives C1500 at t" is R755 (i). Counts reproduced with an independent program (same form
encoding, DFS with pruning, plus a constructive randomized transversal): d = 3, t = 2: 512 forms, 56 dependent,
0 violations; d = 4, t = 2: 2^24 forms, 10080, 0; d = 4, t = 3: 2396746 forms (every 7th), 347684, 0. In every
tested form an explicit independent transversal was also found (0 failures), which is stronger evidence than
the DFS alone because it does not rely on Rado's theorem.

R757 (adversarial slack). OK as data; hill climbing not rerun. Independent spot check on random forms (densities
1/2, 1/10, 3/100 and diagonal with <= 2 flips): d = 4, t = 2 (4000 forms), d = 5, t = 2 (20000), d = 5, t = 3
(60), d = 6, t = 2 (3000), d = 6, t = 3 (600): min slack 0, reached at N_t = 11, 16, 26, 22, 42; no negative
slack; N_t never above the binomial sum; Rado on every form with N_t <= 26: 0 violations. Slack 0 at the diagonal
form is forced: there V_x is the space of functions of the coordinates in supp x, so the span over wt(x) <= t is
exactly the polynomials of degree <= t.

R758 (multi-count functions on disjoint matchings). OK. Lemma rederived (toggling a vertex whose partner is not
in U; product structure over pairs). Tail bound checked by hand: sum over abs(j) = J of prod C(m_i, j_i) =
C(sum m_i, J) (Vandermonde) <= (sum m_i)^J/J!, P_(2J) <= (k/n)^(2J), abs(Delta^j phi(0)) <= 2^(J + 1), so the
tail is at most 2 (e^x - 1 - x) <= x^2 e^x; the stated 2 x^2 e^x is correct with a factor 2 to spare. Brute force
from the definition of phi (not from Fourier coefficients): n = 6 all 64 tables, n = 8 with (2, 2) pairs (12
random tables) and three matchings (1, 1, 2) (8 tables): 0 mismatches of Psi, and the planted-difference formula
equals the direct average over all k-sets K exactly (k = 3, 4, 5). All six rows of 586.2 reproduced to the
printed digits in absolute value. MINOR A4 (signs).

R759 (star plus matching; sparse quadratics). (i) OK: rederived; brute force n = 7 (2 leaves, 2 pairs) and
n = 8 (3 leaves, 2 pairs), 10 random tables each, k = 3, 4, 5: 0 mismatches of Psi and of the planted-difference
formula (this checks the counts C(m_1, t) C(m_2, j) and the sizes 1 + t + 2j, 2j). (ii) rows m_1 = 13, 51 of
587.1 reproduced in absolute value (m_1 = 156 not rerun: time). (iii) is data from 6 random quadratics per
cell; see R760.

R760 (spectral-norm bound). Lemma OK: Psi(U) is a signed sum of hat F(S) over S with vertex set U (R748 (i)),
P_u is decreasing, L1 = 2^r for a quadratic of symplectic rank 2r (linear terms do not change it), r <= M.
Checked exactly (own Walsh transform on the live edges): L1 = 2^r and the chain tail <= P_3 sum_(v(S) >= 3)
abs(hat F) <= P_3 L1 in all 21945 M = 2 forms and 475 random forms with M = 1, 3, 4, 6: 0 failures.
  MINOR / wrong number A2: the printed "tail/(P_3 L1) <= 0.3684" uses the denominator L1 - abs(hat F(empty)) + 1
  (r1720_sparseq.py sets Fh[0] = 0 and then adds 1.0); 0.3684 = 1.75/4.75 is the value at the M = 2 maximizer,
  whose correct ratio is 1.75/4 = 0.4375; the exhaustive M = 2 maximum of the correct ratio is 1/2.
  The hill-climbed 0.4375 = 7/16 for tail/(M^2 P_3) at M = 2 is the exact maximum (exhaustive), attained at
  x_01 x_02 + x_03 x_04. At M = 1 the ratio is 1/2, so the constant of C1517 is at least 1/2, not "at most 0.44".
  MINOR: "M <= c log(n/k)" needs c < 1 with log base 2 (2^M k/n -> 0).
  GAP stated by the author in (iii) (2^r versus M^2): closed in the range M <= n/(8k) by auditor lemma J (A5 in
  the proof file): the vertex tail of ANY function of m edges is at most 32 m^2 (k/n)^3/(1 - 2mk/n), by counting
  the vertex sets spanned by sub-forests. Not closed for M > n/(8k).

R761 (C1512 status, level-2 data). (i), (ii): not audited beyond consistency with run 143 (CHLT Conjecture 6 is
the open statement; the arithmetic "o(n/k) is weaker than n^0.49 iff delta < 0.51" is right for k = n^delta).
(iii): exhaustive rows reproduced: N = 5, D = 3: 2^25 polynomials, max 80/32 = 2.5 (4960 maximizers); N = 6,
D = 2: 2^21, max 2.5. Hill-climbing rows: D = 3: 3.0 confirmed as best found; MINOR A3: D = 4 and D = 5 are not
converged in the author's table: 3.375 (dd101d3bfcf800ba) and 3.5625 (377520e4af04aeec) are attained (exact
values 27/8 and 57/16 recomputed in Python from the truth tables, degrees 4 and 5). So at N = 6 the level-2
weight reaches 92 percent of the Parseval cap 3.873 at degree 5, and the table cannot be read as "about 3".

R762 (Markov). (i) is false; already withdrawn by the author (F385, R781, round 1741), (ii) with it. Section
590.1 of the proof file carried no pointer: annotated (A1). Data of 590.2 not rerun.

Tests.
    gcc -O2 -o /tmp/aud_rado audits/scripts/audit_r1716_r1717_rado.c
    /tmp/aud_rado rado 3 2 1     forms 512, dependent 56, Rado violations 0, greedy not found 0, max N_t 7 (7)
    /tmp/aud_rado rado 4 2 1     forms 16777216, dependent 10080, violations 0, greedy not found 0, max N_t 11 (67 s)
    /tmp/aud_rado rado 4 3 7     forms 2396746, dependent 347684, violations 0, greedy not found 0, max N_t 15 (25 s)
    /tmp/aud_rado slack 4 2 4000 1 | 5 2 20000 2 | 5 3 60 3 | 6 2 3000 4 | 6 3 600 5
                                 min slack 0 at N_t = 11 | 16 | 26 | 22 | 42; Rado violations 0 (on 4000, 20000,
                                 60, 3000, 342 forms). (slack 5 3 with 400 trials does not finish in 110 s.)
    python3 audits/scripts/audit_r1718_r1720_blocks.py      (about 25 s)
      A 64 / 12 / 8 tables: Psi mismatches 0, planted-difference mismatches 0
      B 10 / 10 / 10 tables: 0, 0
      D M = 2 exhaustive (21945): max tail/(M^2 P_3) = 7/16 at [((0,1),(0,2)), ((0,3),(0,4))]; chain failures 0;
        max tail/(P_3 L1) = 0.5000; M = 1, 3, 4, 6 random: chain failures 0, counting-bound failures 0,
        max tail/(M^2 P_3) 0.5000, 0.2969, 0.1944, 0.0703
      E 720 random functions of 2..5 edges: failures 0, max tail/bound 0.0044
      C match XOR 0.7500 / 1.2568 / 1.1734 (tails 6.0e-12, 2.0e-11, 4.8e-11); AND -1.5000 / -2.0068 / -2.5604
        (2.0e-6, 3.4e-6, 8.1e-6); star AND 2.5634 (first 2.5604, tail 3.1e-3), -1.5002 (3.2e-5); XOR 1.1754
        (first 1.1733, 2.1e-3), 0.2272 (2.9e-5)
    gcc -O2 -o /tmp/aud_l12 audits/scripts/audit_r1721_l12.c
    /tmp/aud_l12 5 3 ex          33554432 polynomials, max 80/32 = 2.5000, attained 4960 times (1 s)
    /tmp/aud_l12 6 2 ex          2097152 polynomials, max 160/64 = 2.5000
    /tmp/aud_l12 6 D hc 4000 60000 (D+10), D = 3..6:  3.0000, 3.3750, 3.5625, 3.5000 (degree-5 maximizer)

Verdict: R756, R757, R758, R759 (i), (ii), R760 (i): second AI audit: no gap found. R760 (ii): one wrong
number (0.3684), corrected. R761 (iii): two hill-climbing entries replaced by larger attained values. R760 (iii)
/ C1517: second AI audit: gap repaired in the range M <= n/(8k) (auditor lemma J), OPEN beyond. R762 (i), (ii):
withdrawn by the author; pointer added. Not an independent human review.

## Audit pass, run 146 (2026-12-11): Sections 591 to 596 (R763 to R768)

Audited file state: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 10e0184 (last research commit; ba6ca38 is the
auditor commit of run 145). Scope: Sections 591 to 596 read completely, registry rows R763 to R768, R752, R755, R781
read completely, all six author scripts of experiments/s41 (r1723 to r1728) read; C1516b and C1519 read in
OPEN_PROBLEMS.md. NOT audited: the n = 7 row of 593.1 (short run, not rerun); in 594.1 only the check lines
(n = 10^4) and the row matching, k = 32, D = 2..32 were reproduced (the script was stopped by the time box, D = 64
and the other rows were not rerun); the limit constant 0.597 of R766 was not derived; Section 579 still open.

Findings by result.

R763 (c_2(D) = 2 floor(D/2)^2). OK. Even-part reduction is correct (degree <= D - 1 for odd D, same x^2
coefficient). [x^2] T_D = D^2/2 in absolute value for even D (from (1 - x^2) T'' - x T' + D^2 T = 0 at 0). The cited
V. Markov theorem is not needed: derived from scratch from the endpoint A. Markov inequality (revision B1 in the
proof file). LP of the author rerun: 2, 2, 8, 8, 18.000013, 18.000013, 32. The application to W_2 is withdrawn
(F385), which the registry row already says.

R764 (mixture identity). OK. Exchange of the sums over pairs and over K, using Pr[{e,f} subset E(K)] = fraction
of K containing both edges. Author script rerun: identity errors <= 1.4e-17, all four data rows reproduced exactly.
The sentence with the bound 2 floor(D/2)^2 is withdrawn in the row header (F385); the script still prints
"(bound 2)", which is the withdrawn bound (MINOR, script only).

R765 (adversarial second-order data). ERROR in one conclusion, MINOR otherwise. The table is reproduced exactly with
the author's seed, but the maxima are not converged: 12 restarts x 500 steps (seed 146) give 0.1250 / 0.850,
0.3021 / 0.850, 0.0879 / 0.7267, 0.1738 / 0.8534 for (D, k) = (2,3), (2,4), (3,3), (3,4) against 0.1094 / 0.800,
0.1979 / 0.810, 0.0742 / 0.588, 0.1649 / 0.778. By inclusion of degree <= 2 in degree <= 3 the D = 3 values are at
least 0.0833, 0.2014 and 0.850, so even the rerun is not converged at D = 3. "The second-order term stays below
0.2 rho D" is false at n = 6, k = 4, D = 2. F377 stands (ratio up to 0.85). Revision B3.

R766 (growing degree). OK within scope: check lines 2.5137, 4.8341, -9.5756 and the row matching, k = 32:
0.7500, 0.6284, 0.6043, 0.5985, 0.5970 with full/first = 1.0000000000 reproduced. Formulas of the script (series
of R749, R750, tail cut) were audited in run 143/144 and not re-derived here.

R767 (lower bound 1 + L + Q). OK, and sharpened. The functions are F2-valued, the span is over F2, R_2 contains
x = 0, N_2 = abs(R_2). Rank 1: functions of M_x z are spanned by 1, u . z; rank 2: by 1, u . z, v . z,
(u . z)(v . z); a change of basis of the row space changes the product by an element of the row space and leaves
the wedge unchanged. Quadratic part of (u . z)(v . z) in the multilinear form is u ^ v, linear part u o v
(z_i^2 = z_i). So dim span >= 1 + L + Q. New (revision B2): equality holds, because every function in the span is
invariant under the common kernel W of the M_x, and an affine function with that invariance has its linear part
in W^perp = Lin. Hence C1519 <=> C1516b at t = 2. The header comment of r1727_plucker.c already says "dim span =
1 + L + Q" without proof; the section says ">=". Counts reproduced: d = 3: 0 failures, 392 dependent, 510
non-symmetric; d = 4: 0, 493528, 16777200; d = 5 (200 x 1500, seed 1): 300200 forms, 0, 32963; d = 6 (40 x 800,
seed 2): 32040 forms, 0, 3946. Larger climbs with seed 146: d = 5: 1200400 forms, 0 failures; d = 6: 300100
forms, 0 failures. The non-symmetry remark is correct (B symmetric means M_x z = M_z x).

R768 (structure of C1519). OK. (i) row_k = x_k e_k + (A_k x)^T, row_k . x = x_k + x^T A_k x = x_k (alternating);
for x != 0 some row has product 1 with x, so the functional is nonzero on the row space and, at rank 2, its kernel
there has exactly one nonzero vector. (ii) N_2 = 1 + #rank-1 + #rank-2 gives the equivalence with exc >= def.
Joint distribution reproduced by the author program (d = 3) and by an independent program (d = 3 and d = 4, all
eleven cells at d = 4 identical; slack 0 in 260 and 5053336 forms; row lemma 0 failures). (iii) is an observation;
C1519b was later refuted by the author at d >= 5 (F379, Section 597), not audited here.

Tests run.
- gcc -O2 audits/scripts/audit_r1727_r1728_span.c; ./a.out 3; ./a.out 4 (53 s): "lemma T >= 1+L+Q failures 0;
  T > 1+L+Q in 0 forms; T < N_2 (C1516b) 0; 1+L+Q < N_2 (C1519) 0; row lemma failures 0; slack 0 in 260 /
  5053336 forms" and the (def, exc) histograms as in R768.
- experiments/s41: python3 r1723_c2lp.py; r1724_mixture.py; r1725_second.py; r1726_growD.py (partial);
  r1727 3 E, 4 E, 5 H 200 1500 1, 5 H 400 3000 146, 6 H 40 800 2, 6 H 100 3000 146; r1728 3.
- python3 audits/scripts/audit_r1725_second_big.py (134 s): values quoted under R765.

Verdict: second AI audit: no gap found in R763, R764, R766 (scope above), R767, R768; R767 sharpened to an equality
(auditor lemma B2); R765: unconverged maxima and one false sentence corrected (B3).


## Audit pass, run 147 (2026-12-11): Sections 597 to 602 (R769 to R774)

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 2e947bb (last research commit 10e0184), Sections 597
to 602, with the registry rows R769 to R774 (the statements and proofs are in THEOREM_REGISTRY.md). Conventions
checked against R752, R755, R767, R768: B(x,z) = x o z + A(x,z), A_k alternating, M_x z = B(x,z), R_2 = {x : rank
M_x <= 2} contains 0, N_2 = abs(R_2), L = dim of the sum of the row spaces over R_2, Q = dim span of the wedges,
def = #rank-2 - Q, exc = L - #rank-1. Scope: all proofs read line by line; all exhaustive rows (d = 3, 4)
recomputed by a program written for this pass; hill-climbing rows rerun with the author programs where the
arguments could be guessed; the author programs r1730 to r1733 were not read or run.

R769 (dichotomy C1519b). OK. d = 3: 392 forms with def > 0, none with L < d; d = 4: 493528 with def > 0, none
with L < d (L takes only the values 0, 1, 2, 4 at d = 4: 4869648, 95040, 5201280, 6611248 forms); min(exc - def)
over def > 0 is 0; C1519 has no violation. The d = 5, 6 rows are reproduced exactly by r1729_dichotomy_hc.c with
"5 300 1500 1" (450300, 73272, 36823, best 2) and "6 40 800 2" (32040, 3927, 3498, best 2); the seeds are not
recorded in the section. MINOR (self-criticism 1): the violators are not described. Revision C1 gives an explicit
family and a verified example with L = 2, def = 2, exc = 2, and the reason the family cannot violate at d <= 4.

R770 (capacity lemma). OK. M_x is linear in x, so W_V is a subspace; R_x inside V gives V^perp inside ker M_x;
x in W_V cap V^perp, x != 0 contradicts M_x x = x. dim W_V + dim V^perp <= d. The load of a plane is
abs(W_V) - 1, hence 0, 1 or 3. Recomputed over ALL 2-planes (7 at d = 3, 35 at d = 4), not only the row planes:
histograms of the maximal load 8 / 336 / 168 and 4869648 / 11837568 / 70000; no load outside {0, 1, 3}; no
rank-1 line collision. In the d = 5, 6 samples (155 and 651 planes) again only loads 0, 1, 3.

R771. OK. (i) R_t minus 0 is inside W_V for V = the sum of the row spaces, so N_t <= 2^(L_t). (ii) B symmetric
(x o z is symmetric and an alternating matrix over F2 is symmetric), so B(x,y) lies in both images. Checked on all
pairs x < y of nonzero vectors (not only R_2) in every form at d = 3, 4 and in every sampled form at d = 5, 6: 0
violations. (iii) F380 is a correct remark about the abstract capacity condition.

R772. OK. (i) unit diagonal from B(x,x) = x; opposite arcs would give x = B(x,y) = B(y,x) = y; acyclic implies
unitriangular. x = 0 is a source (B(0,y) = 0) with no incoming arc, so including it changes neither the cycles nor
the rank deficiency. (ii) 56 / 56 and 55440 / 55440 reproduced, no singular N without a cycle, no opposite arcs.
(iii) 10080 dependent at d = 4, all with singular N (trivially: revision C2); 45360 singular with independent f_x.
The converse "cyclic implies singular" is data; extended to d = 5, 6 in revision C4.

R773. OK. f_x^c is a function of M_x z, so its degree is at most rank M_x (R755 (i)); an invertible evaluation
matrix on R_2 gives independence and N_2 <= 1 + d + C(d,2). Minimal number of modified witnesses recomputed (all
w in im M_x, w != x, for one, two, three fibres): d = 3: 56 with one; d = 4: 52080 with one, 3360 with two.

R774. Data only. d = 6 row reproduced ("6 200 800 200 1": 0 collected). MINOR: the arguments of the d = 5 row are
not recorded and the split 73 / 127 was not reproduced (200 / 0 and 163 / 37 with two guesses). MINOR, corrected
in revision C3: cyclic forms at d = 6 exist trivially (direct sums with a cyclic d = 3 form), so "C1521 untested at
d = 6" was avoidable; tested now, no form needs three modifications; the comparison "more often than at d = 4" is
an artifact of the corank objective.

Tests run (S = scratch directory).
- gcc -O2 -fopenmp -o S/arcs audits/scripts/audit_r1729_r1734_arcs.c
- S/arcs ex 3 (0 s), S/arcs ex 4 (6 s on 2 threads): every number of 597.1 (rows d = 3, 4), 598.2, 599.2, 600.2,
  601.1 as quoted above; "N_2 > 2^L: 0; image lemma violations 0; N_2 > binomial: 0".
- S/arcs l2 147 200000: def > 0 in all, L = 2 in 96373, L = 5 in 103627, C1519 violations 0, cyclic 347 (all
  singular, all repaired with one).
- S/arcs rnd 5 147 1000000 p, p = 100, 250, 500: cyclic 3252, 333, 2; singular exactly these; repaired with one
  3116, 326, 2, with two 136, 7, 0; C1519b violations 1256, 253, 3 (min L 2); C1519 violations 0.
- S/arcs ext 147 2000000 (random extensions to d = 5 of 40000 cyclic d = 4 forms): cyclic 29720 = singular;
  repaired with one 28303, with two 1417.
- S/arcs sum 6 147 1000000 q, q = 0, 20, 60, 150: cyclic 1000000, 333564, 37288, 309, singular exactly these;
  repaired with one 939836, 316920, 36017, 307, with two 60164, 16644, 1271, 2, never three; C1519 violations 0;
  loads only 0, 1, 3. S/arcs sum 5 147 1000000 q, q = 20, 100: cyclic 546417, 53661; with two 10571, 2436.
- python3 audits/scripts/audit_r1729_witness.py: "R_2 = [0, 1, 2, 3] ranks [0, 2, 2, 2]; L = 2; row spaces
  [[2, 3], [1, 3], [1, 2, 3]]; ranks of M_x, x not in R_2: min 3".
- experiments/s41: r1729_dichotomy_hc 5 300 1500 1; 6 40 800 2; r1734_modwit5 6 200 800 200 1 and four guesses
  at d = 5.

Verdict: second AI audit: no gap found in R769 to R774; four additions (revision C1 to C4 before Section 603 of the
proof file), no statement withdrawn except the comparison sentence of R774 (artifact).


## Audit pass, run 147, second part (2026-12-11): Sections 603 to 607 (R775 to R779)

Audited text: same commit, Sections 603 to 607 and registry rows R775 to R779. Scope: lemma of 604.1 checked;
exhaustive rows (d = 3, 4; t = 2 and t = 3) recomputed with the extended program of the first part (definitions used:
"on a cycle" = lies on a closed directed walk in R_2; "on a shortest cycle" = lies on a closed walk of length equal
to the girth; "predecessor p" = in-neighbour of x on such a walk). NOT done: rule G prime of R777 (depends on an
unspecified index order), the rule C "task" column of 603.1, all hill-climbing rows (d = 5 of 603 to 606, all of
607), the author programs r1735 to r1738 were not read. Section 608 (R780) is not audited.

R775. Counts OK: d = 3: 56 forms, girth 3, single repair 56 = A = B, D = 0; d = 4: girth 3 in 50400, 4 in 5040;
single repair 52080 = A = B, D = 0. Rule D is a theorem (revision D1). MINOR / limits: (i) is not a general fact:
girth 5 occurs at d = 5 and girth L at d = L (revision D3).

R776. (i) OK with the hypothesis p != 0 added (revision D2): B(p,x) = p gives M_x p = B(x,p) = p. Arcs p -> x with p
outside im M_x: 0 in every form. (ii) d = 3: target 0: 56, target p: 56, target x + p: 0; d = 4: 52080, 52080,
40320. Reproduced.

R777. Rule G: 56 of 56 and 11760 of 55440 reproduced. Rule G prime not checked.

R778. OK. Degree of f_x^c at most rank M_x <= 3. T = 2 reproduces R773. T = 3, d = 4: singular 3233712, repaired
with one 3146352, with two 87360; f_x dependent in 2427312 (R755 (iii)). Extra: cyclic 3803232, so cyclic with
invertible N in 569520 forms at t = 3.

R779. Data only, not rerun. The sentence "no singular form found at d = 6, t = 2" is a limit of the search
(revision D4), and "no form needed three modifications" does not extend: three are needed at d = 9.

Tests run.
- S/arcs ex 3; S/arcs ex 4 (lines R775, R776, R777 as quoted).
- AUD_T=3 S/arcs ex 4 (28 s): "cyclic 3803232, N singular 3233712, singular without cycle 0, cyclic with invertible
  N 569520; f_x dependent 2427312; repaired with 1: 3146352, 2: 87360, not with <= 2: 0".
- S/arcs rnd 5 147 3000000 100: 9636 cyclic, girth 3: 9250, 4: 372, 5: 14; single 9219 = A = B, D 0; target 0:
  9219, target p: 9219, target x + p: 3371; rule G invertible 5375.
- S/arcs rnd 6 147 2000000 p, p = 60, 100, 150: girth 3 / 4 / 5: 2332 / 56 / 5, 1086 / 28 / 7, 196 / 7 / 0;
  single = A = B in each (2328, 1096, 201); with two 65, 25, 2; never three.
- S/arcs sum 6 147 1000000 20: girth 3: 331826, 4: 1738; single 316920 = A = B = target 0 = target p; D 0.
  S/arcs sum 5 147 1000000 20: 543021 / 3396; 535846 = A = B = target 0 = target p; D 0.
- python3 audits/scripts/audit_r1735_long_cycles.py: "L = d = 5: R_2 = [0, 1, 2, 4, 8, 16], shortest cycle 5, rank
  N = 5 of 6" and the same pattern for L = 4, 6, 7, 8; L = 3: R_2 has 7 elements, rank 6.
- python3 audits/scripts/audit_r1739_direct_sum_corank.py: blocks [3,3]: corank 2, 2 modifications; [3,4], [5,3]:
  2; [3,3,3] (d = 9): N_2 = 19, corank 3, 3 modifications; [4,4,4]: 3; [3,3,3,3] (d = 12): corank 4, 4.

Verdict: second AI audit: no gap found in R775 to R778 (scope above); rule D proved (D1); two conclusions limited:
shortest cycles are not only of length 3 or 4 (D3); two modified witnesses are not always enough, C1522b answered
negatively at t = 2 by direct sums (D4). R779 not rerun.


## Audit pass, run 148 (2026-12-11): Sections 608 to 614 (R780 to R786)

Audited commit of the proof file: 10e0184 (last research commit; later commits are auditor commits). Scope: Sections
608 to 614 read completely with the registry rows R780 to R786. Not done: the author programs r1740 to r1746 were not
read; 610.2 (r1742_anfcheck.c, ANF degree <= rank) not rerun (the lemma is a one-line fact: a function of rank M_x
linear forms); the d = 5 hill-climbing rows of 613.1, 613.2, 614.2 not rerun with the author seeds (replaced by an
independent random sample at d = 5 and d = 6).

Findings by result:
- R780 (608), data: OK. All nine numbers reproduced exactly. MINOR (E4): ratio maxima are over nonzero denominators,
  the ratios are unbounded; a degree-1 example (character of two edges) already has A_1 = 0, W_2 = 1.
- R781 (609): OK. The withdrawal is correct: p_A has eps-degree equal to the real degree (reaches m in every row);
  abs(p_A) <= 1 on [-1, 1] is correct (product measure). Table reproduced.
- R782 (610): OK for the listed places (R764 annotation, write-up corrections at lines "Correction (round 1741/1742,
  F385)", STATUS_ROUTE_B round 1741 check all present). MINOR (E5): OPEN_PROBLEMS round 1740 entry still quotes the
  withdrawn R762 bound.
- R783 (611): lemma OK (trivial). Data d = 3, 4 reproduced. (ii) "two kernel indicators never repair" is FALSE at
  d = 6 (E3).
- R784 (612): OK, every count reproduced (3360 forms, corank 2, two node-disjoint 3-cycles, 54 pairs per form, all
  with one fibre on each cycle, ZP 120960, PP 60480, ZZ 0, no other type, no rank-1 fibre in a repairing pair).
  Addition E1: Pn is the target x + p.
- R785 (613): d = 4 columns reproduced (the table counts each choice twice, as stated: "ordered pairs of cycles").
  ERROR in the conjectured generality (C1523b, mod-3 rule): false at d = 6, counterexample C_3 + C_3 (E3). The data
  statement for d <= 5 stands (independent d = 5 sample: 370 two-repair forms, all conform).
- R786 (614): (i) pairing lemma: proof checked, OK (needs exactly r modified rows, r = corank; used that way).
  (ii) reproduced at d = 4 (1088640 pairs, 181440 invertible, 0 mismatches) and on every sample below.
  (iii) type map: holds at d = 4 (3360 of 3360) and in the d = 5, 6 random samples; fails for direct sums at d = 6
  (E3). Half of it is proved (E2: the three type vectors of a fibre sum to zero).

Auditor lemma (E3, direct sums): written with proof in the auditor revision before Section 615 of the proof file.

Tests (S = scratch directory; gcc -O2 -fopenmp):
- gcc -O2 audits/scripts/audit_r1740_r1741_levels.c; ./lev m D:
  m=3 D=2: max|W_1| 3/2, max|W_2| 3/2, with A_1=0: 3/2, |W_2|/A_1 2, |W_2|/|W_1| 2, eps-degree 3;
  m=3 D=3: 3/2, 3/2, 3/2, 2, 5, 3; m=6 D=2 (2097152 polynomials): 3/2, 5/2, 5/2, 6, 15/2, 6;
  m=2 D=1: 1, 1, eps-degree 2; m=3 D=1: 1, 1, 3; m=4 D=2: 3/2, 3/2, 4; m=4 D=3: 3/2, 3/2, 4; m=4 D=4: 3/2, 3/2, 4;
  m=5 D=2: 3/2, 5/2, 5/2, 6, 6, 5. Polynomials with A_1 = 0 < |W_2|: 1 (m=2, D=1), 7 (m=3, D=2), 157879 (m=6, D=2).
- S/pairs ex 3: 512 forms, 56 singular, corank 1, all one repair; symmetry violations 0; E2 violations 0 of 336.
- S/pairs ex 4 (4 s): 2^24 forms, 55440 singular; corank 1: 52080, 2: 3360; minimal modifications 1: 52080,
  2: 3360; symmetry violations 0; ZZ repair in 0 forms; E1, E2 violations 0 (312480 fibres); two-repair forms: 3360
  with exactly two node-disjoint 3-cycles; repairing pairs 181440, all one on each cycle; types Z/Pc 60480,
  Z/Pn 60480, Pc/Pc 30240, Pn/Pn 30240; conforming choices 30240 per ordered type pair, repairs: all except Z/Z,
  Pc/Pn, Pn/Pc (0); 3-cycles 6720, zero row sum 6720; pairs tested 1088640, invertible 181440, predicted 181440,
  mismatches 0; type map of R786 (iii): 3360 forms.
- S/pairs rnd 5 1 3000000 120: 8483 singular (corank 1: 8113, 2: 370); 370 two-repair forms, all with two disjoint
  3-cycles, 54 pairs each, same type table, 0 mismatches, type map 370 of 370.
- S/pairs rnd 6 148 2000000 70: 2152 singular (2092, 60); 60 two-repair forms, same pattern (mod-3 rule holds).
- S/pairs sum 1 20000 0 (d = 6, direct sums of two random cyclic d = 3 forms): corank 2 in all; ZZ repairs in all
  20000 forms; per form 36 repairing pairs: Z/Z 9, Z/Pc 18, Pc/Pc 9; Z/Pn, Pc/Pn, Pn/Pn: 0 of 180000 each;
  lemma mismatches 0 of 11880000 pairs; type map of R786 (iii): 0 forms.
  S/pairs sum 3 300000 15 (mixed coefficients with probability 0.015): 132196 two-repair forms, all with the block
  pattern; never a form needing more than two.
- python3 audits/scripts/audit_r1745_c3c3_counterexample.py: "R_2 = [0, 1, 2, 3, 4, 5, 6, 8, 16, 24, 32, 40, 48],
  N_2 = 13, rank N = 11; 3-cycles (1, 2, 4), (8, 16, 32); (Z, Z) 9 of 9; (Z, Pc), (Pc, Z), (Pc, Pc) 9 of 9;
  (Z, Pn), (Pn, Z), (Pc, Pn), (Pn, Pc), (Pn, Pn) 0 of 9".

Verdict: second AI audit: no gap found in the proved statements (R783 (i), R786 (i)) and all exhaustive data
reproduced; the mod-3 target rule (R785 (iii), C1523b), "two kernel indicators never repair" (R783 (ii)) and the type
map (R786 (iii)) are refuted beyond d = 5 by C_3 + C_3 at d = 6; direct-sum lemma added with proof.


## Audit pass, run 149 (2026-12-11): Sections 615 to 619 (R787 to R791)

Audited commit of the proof file: 10e0184 (last research commit; later commits are auditor commits). Scope: Sections
615 to 619 read completely with the registry rows R787 to R791. Not done: the author programs r1747 to r1751 were not
read (only the header comments of r1750, r1751 for the definitions); the d = 5 hill-climbing rows (seeds 17471,
17481, 17501) and the d = 6 lift rows were not rerun with the author procedure (replaced by independent random
samples at d = 5, 6); the count "arc from x, y, z in 6720 forms each" of 616.1 depends on a labelling of the cycle
and was not checked.

Definitions used by the auditor program: arc x -> y iff y != x and B(x, y) = x, on R_2 (0 included; 0 has arcs to
every node and lies on no cycle); cycles = simple directed cycles of length 3 to 6, each counted once; pendant of C =
node off C with exactly one arc from C and none to C; tree rule = literal reading of 619.1 (level k candidates: not
on C, not yet selected, no arc from or to C, no arc to any selected node, exactly one arc from the nodes selected at
level k - 1).

Findings by result:
- R787 (615). Lemma (i): OK, rederived (independence, im M_x = span(x, z); with M_x w = a_x x + b_x z the row entry
  is a_x (1 + b_x), and the three identities make the sum vanish; they hold on span(x, y, z)). (ii) every number
  reproduced: 55440 singular = 50400 with a 3-cycle + 5040 with 4-cycles only; 50400 forms with a 3-cycle among all
  2^24 forms, all singular; 53760 3-cycles, 33600 with zero row sum; 20160 corank-1 forms with a nonzero row sum,
  left kernel = cycle + 1 extra node; 5040 4-cycles, all zero; corank = rank of 3-cycle indicators = nu on 50400.
  (iii), (iv) not rerun; (iv) is a search limit (revision F3).
- R788 (616). (i) reproduced at d = 4 (rank 2, never in span(C), (in, out) = (1, 0)); now proved (F1). (ii) d = 4
  reproduced by linear algebra instead of subset search: unique S for 53760 of 53760, sizes 33600 / 20160 / 0,
  spanning 50400 of 50400. As a general statement (ii) is false at d = 6, as R790 says. (iii) reproduced (33600).
- R789 (617). Reproduced at d = 4: 20160 in S / 20160 not in S; u + c in R_2: 0 / 20160; B(u, succ) = 0 / c;
  u + succ in R_2: 20160 / 0; B(u, pred) = 0 for all. (i) is a theorem (F1 (c)). 617.2 reproduced (5040, S empty).
- R790 (618). d = 4 row reproduced (53760, 5040, spanning 55440). The d = 6 failure is confirmed on native random
  forms (37 of 15156 3-cycles; F3).
- R791 (619). d = 4 row reproduced (depth 1: 20160, depth 2: 0). Rule holds on all sampled cycles at d = 5, 6,
  including 37 depth-2 trees; depth >= 3 untested here.
MINOR only: none requiring a change of the text.

Tests (S = scratch directory; gcc -O2 -fopenmp -o S/pend audits/scripts/audit_r1747_r1751_pendants.c):
- S/pend ex 3: 512 forms, 56 with a 3-cycle = 56 singular; all row sums zero, no pendants.
- S/pend ex 4 (5 s): forms 16777216, with a directed 3-cycle 50400 (N invertible: 0); N invertible with some
  directed cycle: 0; singular 55440 (corank 1: 52080, 2: 3360); 4-cycles only 5040.
  L = 3: cycles 53760, zero row sum 33600; subsets S: none 0, unique 53760, several 0; sizes 33600 / 20160 / 0;
  1_C + 1_P(C) in kernel 33600; level-1 rule in kernel 53760 (equal to the unique S: 53760); tree rule 53760; depth
  0 / 1: 33600 / 20160. L = 4: 5040 cycles, all zero row sum, S empty, all rules hold.
  Spanning: unique-S vectors 55440, level-1 vectors 55440, tree vectors 55440 of 55440; 3-cycle forms 50400: span
  50400, corank = rank of indicators 50400, corank = nu 50400.
  Nonzero row sum: corank-1 forms 20160; extra nodes 1 in each; rank 2: 20160, in span(C): 0, on a 3-cycle: 0,
  (in, out) = (1, 0): 20160.
  Pendants in S 20160 / not in S 20160; u + c in R_2 0 / 20160; B(u, pred) = 0: 20160 / 20160; B(u, succ) = 0, c,
  other: 20160, 0, 0 / 0, 20160, 0; u + succ in R_2: 20160 / 0; u + pred in R_2: 0 / 0; pendants of rank 1: 0.
  Nodes with arcs from all three cycle nodes: 0; nodes with an arc from C and an arc back: 0.
- S/pend rnd 5 149 3000000 120: 8612 singular (corank 2: 332); 8576 3-cycles (zero row sum 6857; unique S for all,
  sizes 6857 / 1470 / 249), 354 4-cycles (270 zero; sizes 270 / 84), 14 5-cycles (all zero); level-1 rule and tree
  rule hold for all; spanning in all 8612; corank = nu in all 8244 forms with 3-cycles; extra nodes 1470 forms with
  1, 249 with 2, never joined, all rank 2, off span(C), (1, 0); pendants in S 1968 / not 1450; u + c in R_2
  0 / 1450; B(u, pred) = 0 all; B(u, succ): 1747, 221, 0 / 0, 1450, 0; u + succ in R_2: 1450 / 0.
- S/pend rnd 6 149 6000000 p, p = 40, 70, 110: singular 6504, 6303, 2429; 3-cycles 6503, 6268, 2385; no admissible
  S: 4, 17, 16 (level-1 rule fails exactly there); tree rule holds for all cycles (depth 2: 4, 17, 16; depth >= 3:
  0); 4-cycles 143, 186, 90 and 5-cycles 11, 10, 2: all rules hold; tree vectors span in all forms; corank = nu
  in all forms with 3-cycles; forms with a 3-cycle and invertible N: 0. (First run, 3000000 forms at p = 70: 3200
  singular, 7 failures of the level-1 rule, 7 depth-2 trees, pendants in S 527 / not 353, u + succ in R_2 353 / 0.)
- S/pend sum 149 300000 15 (direct sums of two cyclic d = 3 blocks with sparse mixing): 157167 singular (corank 2:
  132385), 289552 3-cycles, all zero row sum, no selected pendants, spanning in all.

Verdict: second AI audit: no gap found in R787 to R791 (scope above); all exhaustive data reproduced; R788 (i) and
R789 (i) are now proved (F1), the pairing of rejected and selected pendants is explained (F2), and native singular
forms at d = 6 are produced by random sparse sampling (F3).


## Audit pass, run 149, second part (2026-12-11): Sections 622 to 625 (R794 to R797)

Audited commit of the proof file: 10e0184. Scope: Sections 620 to 625 read; proofs of 623.1 (R795), 624.1 (R796),
625.1 (R797) checked line by line with the registry rows; d = 4 rows of 623.2, 624.2, 625.2 recomputed; R794 (622)
compared with independent samples. NOT audited: Sections 620, 621 (R792, R793: Walsh data, programs r1752, r1753);
d = 5 and d = 6 rows with the author seeds; column "trees sharing nodes" of 622.1; author programs not read.

Findings:
- R795. (a) OK: three arcs give x, y, z in im M_w of dimension <= 2. (b) OK; MINOR (G1): the point 0 of span(C) is
  omitted from the list of non-cycle points (harmless: no arc enters 0). (c) OK, including the entries on C.
  ERROR in a data sentence (G2): "u + c being another unselected pendant"; the partner is selected. Known to the
  author (624.3 item 3) but not corrected in 623.2 or in the registry row; annotated in place.
- R796. (i), (ii), (iii) OK (independent derivation: revision F1, F2 of the first part).
- R797. (a) OK: images z, (1 + beta) x + y, u + x of x, y, u. (b) case table rederived from scratch (revision G3),
  identical. (c) OK: (a) applied to the pendant u + y at y gives u + x not in R_2. Conclusion OK.
- R794. Consistent with independent samples (below); not a rerun.

Tests (same program, extended with the line "R795-R797"; selection by the rule u + c not in R_2):
- S/pend ex 4: row sum = 1_P(C) for 53760 of 53760; pendants 40320: u + c + pred(c) not in R_2: 40320; beta = 0 / 1:
  20160 / 20160; with u + c in R_2: 20160, u + c a pendant 20160, attached at pred(c) 20160, selected 20160; coset
  pairs at other offsets 0; cosets of size 1 / 2 / more: 0 / 20160 / 0, exactly one selected in 20160; row of the
  selected pendant = coset indicator 20160 of 20160; no node with three arcs from C, no arc back.
- S/pend rnd 5 149 3000000 120: 8576 of 8576; pendants 3418, (a) 3418; beta 1747 / 1671; unselected 1450, partner a
  selected pendant at pred(c) in 1450; cosets 518 / 1450 / 0, one selected in all 1968; row = coset indicator 1726
  of 1968 (fails as in 624.2, as the author says).
- S/pend rnd 6 149 6000000 70: 6268 of 6268; pendants 1817, (a) 1817; beta 946 / 871; unselected 740, all with a
  selected partner at pred(c); cosets 337 / 740 / 0, one selected in all 1077; row = coset indicator 930 of 1077.
  4-cycles 186 and 5-cycles 10: tree rule holds; corank-2 forms 161: tree vectors span.

Verdict: second AI audit: no gap found in R795, R796, R797; one false data sentence of R795 annotated (G2).


## Audit pass, run 150 (2026-12-11): Sections 626 to 629 and 631 (R798 to R801, R803)

Audited commit of the proof file: 10e0184 (last research commit). Scope: Sections 626 to 631 read completely with
the registry rows R798 to R803; proofs of 626.1 (R798 (i), (ii), (iii) and the consequence), 627.1 (R799), R800 (i)
and 631.1 (R803) checked line by line, every displayed image vector of R798 (ii) recomputed by hand. NOT audited:
Section 630 (R802; depends on the Q2 formalism of 620, 621, also not audited); author programs r1758 to r1763 not
read; the d = 5 hill-climbing and d = 6 lift rows of 626.2, 627.2, 628.1, 629.1 not rerun with the author seeds
(replaced by independent random samples); R800 (ii) witness statistics and (iii) native walk not rerun; R801 (iii),
(iv), (v) not rerun.

Findings:
- R798 (i) OK. (ii) OK: with c = x, B(s, s + t) = s + (t_x + beta t_y) x; the four excluded points have the three
  independent images listed (t = z: x + z, beta x + y, s; t = y + z: z, y + z, s; t = x + y: x, y + z, s;
  t = x + y + z: x + z, y, s; each recomputed, the second for beta = 0, the last two for beta = 1); s + y in R_2
  (beta = 0) is a pendant at y by the table G3 of run 149. (iii) MINOR, missing case (H1): w in span(C) is not
  excluded by the stated hypothesis; row_s vanishes on span(C). Consequence: OK after H2.
- R799. OK (at most two arcs from S enter w, since the sources lie in im M_w minus {0, w}; arc w -> s2 excluded as
  stated, or directly by the selection rule s2 + c2 not in R_2). Converse OK. The closing claims (all level-2
  candidates selected, closure at depth 2) are data only, as the author says; they hold on independent samples.
- R800 (i). OK: five images c, 0, w + s, 0, beta c; im M_(w + s) inside span(w, s, c).
- R801. (i), (ii), (vi) at d = 3, 4 reproduced exactly, including the native example. Remark: "native" is defined
  with zeroing in R800 and with deletion in R801; the two agree by R803.
- R803. OK. Block form and column operation correct; N_1 = [[1, 1], [0, I]] proved directly (H3).

Tests (S = scratch directory):
- gcc -O2 -fopenmp -o S/lev2 audits/scripts/audit_r1758_r1760_level2.c (run 149 program plus the line "R798-R800").
  S/lev2 ex 4: 53760 3-cycles, formula holds for all, no cross terms, Z_odd empty (as 626.2).
  S/lev2 rnd 5 150 3000000 120: 8559 3-cycles, (1_C + 1_S) N = 1_Zodd for all; (i), (ii) never violated; rows never
  meet span(C); cross terms 298, all with B(w, C) = 0 and im M_w = span(s, w); 149 points, all even; Z_odd empty.
  S/lev2 rnd 6 150 6000000 70 | rnd 6 151 40000000 70 | rnd 6 152 16000000 40 | rnd 6 153 16000000 110:
  3-cycles 6518 | 42665 | 17610 | 6319, formula holds for all; cross terms 171 | 1032 | 212 | 211, all with
  B(w, C) = 0 and im M_w = span(s, w), none in span(C); points 93 | 568 | 110 | 118, odd 15 | 104 | 8 | 25;
  cycles with Z_odd nonempty 12 | 79 | 7 | 22; Z_odd = L2 for all cycles; all nodes of Z_odd: exactly one arc from
  S, none to C or S, im M_w = span(w, s), w + s not in R_2, five images of R800 (i), im M_(w + s) in span(w, s, c);
  closure (1_C + 1_S + 1_T2) N = 0 in all nonempty cycles; tree depth never above 2.
- gcc -O2 -fopenmp -o S/dsum audits/scripts/audit_r1761_r1763_dirsum.c
  S/dsum 3: forms 512; singular 56, with a singular deletion core 0, native 56; pairs 1536, equal corank 1536;
  N_1 singular 0, not of shape [[1,1],[0,I]] 0; wrong R_2 of the direct sum 0.
  S/dsum 4 (66 s): singular 55440, with a singular core 34452, native 20988; pairs 67108864, equal corank
  67108864, zeroed singular 7340032 (= 4 x 1835008); N_1 singular 0, wrong shape 0; wrong R_2 0; example of R801
  (ii): corank 1, cores 0 0 0 0.

Verdict: second AI audit: no gap found in R798, R799, R800 (i), R801 (i), (ii), (vi), R803; two missing lines
supplied (H1, H2), no statement changed.


## Audit pass, run 150, second part (2026-12-11): Sections 632 to 635 (R804 to R807)

Audited commit of the proof file: 10e0184. Scope: Sections 632 to 635 read completely with the registry rows R804
to R807; proofs of R805 (i) to (vi), R806 (i) to (vi), R807 (i), (ii) checked line by line. NOT audited: author
programs not read; the d = 5 hill-climbing and d = 6 lift rows of 632.1, 634.2, 635.2 not rerun (R804 d = 5, 6 rows
are implied by the lemmas R805 to R807 for cycles of length <= 5); "all shortest" and "one length per form" at
d = 5, 6 not checked (at d = 4 the second is reproduced).

Findings:
- R805. (i) OK: the five possible relations are all relations among four distinct nonzero vectors; each exclusion
  recomputed (for e = a + b + c: a, b, c are independent, so span(a, e) meets span(b, c) in span(b + c)). (ii) OK,
  table recomputed. (iii) table reproduced (11 points, ranks 3 or 4 as in 633.2). (iv), (v), (vi) OK.
- R806. (i), (ii) OK. (iii): formula OK (verified for L = 4 to 10 on all points of span(C)). GAP in the rank
  argument (K1): for abs(I) = L - 1 the indices i_s - 1 and i_t + 1 coincide and the proof names two vectors, not
  three; also the first vector is v_(i_s - 1) + [i_s - 2 in I] v_(i_s - 2). Repaired in the auditor revision (rank
  L - 1 for abs(I) = L - 1; choice of the three vectors justified otherwise). The statement is true: no point of
  span(C) off C has rank <= 2, L = 4 to 10. (iv), (v), (vi) OK.
- R807. (i), (ii) OK (im M_(v_i) = span(v_i, v_(i-1)) needs only v_i != v_(i-1), both nonzero). (iii) MINOR (K2):
  length bound 8 of the search against 15 points; confirmed without a length bound. Conclusion for L <= 5 OK (a
  dependent 4-cycle is excluded by R805 (i), a dependent 5-cycle spans dimension <= 4; a 3-cycle is independent).
- R804. d = 4 row consistent with the run 149 program (5040 4-cycles, zero row sum, no pendants); (i) to (v) are
  now consequences of R805.

Tests (S = scratch directory):
- python3 audits/scripts/audit_r1765_r1767_cycles.py: for L = 4, ..., 10: formula failures 0; points with
  abs(I) >= 2 and rank <= 2: 0; minimal rank 3; rank for abs(I) = L - 1: L - 1; points where the three vectors named
  in the proof are dependent: L (all with abs(I) = L - 1); row sum on C: zero. L = 4 table: a+c, b+e: two arcs,
  rank 4; a+b, b+c, c+e, a+e: one arc (from e, a, b, c), rank 3; the four triples: no arc, rank 3; a+b+c+e: no arc,
  rank 4.
- gcc -O2 -fopenmp -o S/clen audits/scripts/audit_r1767_cyclelens.c; S/clen 3: forms with a directed cycle 56;
  cycles 3:56; dependent 0; product outside span(C) 0. S/clen 4 (6 s): forms with a directed cycle 55440; cycles by
  length 3:53760 4:5040 (no other length, search unbounded); dependent 0; product outside span(C) 0; forms with
  3-cycles only 50400, with 4-cycles only 5040, with both 0.

Verdict: second AI audit: gap repaired in R806 (iii) (case abs(I) = L - 1); no gap found in R805, R807; statements
unchanged.

## Audit pass, run 151 (2026-12-11): Sections 636 to 638 (R808 to R810)

Audited commit of the proof file: 10e0184 (last commit of the research session; later commits are auditor
revisions). Scope: Sections 636 to 638 read completely with the registry rows R808, R809, R810; every proof step
recomputed by hand. NOT audited: author programs not read; the d = 5 hill-climbing and d = 6 lift rows of 636.2 and
the d = 5 row of 637.2 not rerun (they are data, not used in a proof); R808 (ii), (iv) are conditional statements
and were checked only as implications.

Findings:
- R808 (i) OK: for U acyclic, N_U has unit diagonal (B(x, x) = x) and in a topological order all other ones on one
  side, so rank N >= abs(U); the origin has no in-arc (B(x, 0) = 0), so it is on no cycle. (ii), (iv) OK as
  implications: a kernel vector 1_C + (indicator of tree nodes off all cycles), one per cycle, is the only one that
  is nonzero on the coordinates of its own cycle when the cycles are disjoint; then
  corank <= tau <= number of cycles <= corank. (iii) d = 3, 4 rows reproduced exactly (56; 55440 = 52080 + 3360).
- R809 (a) OK (u, u2, v distinct nonzero in im M_v of dimension <= 2; B symmetric in characteristic 2). (b) OK,
  trivial. (c) OK (R807 (i), audited in run 150). (d) OK given the data, which is reproduced with no length bound
  and also for d = 1, 2; normal form in every basis of W (M2). (e) OK: three shared nodes need opposite arcs; two
  shared nodes give 4 points; one shared node v gives second predecessor u + v by (a), so the union spans <= 4.
  MINOR (M1): the out-neighbour pair counts of the data include the origin; without it 0 (d = 3) and 50400 (d = 4).
- R810 (i) OK: rank M_(x,y) = rank M1_x + rank M2_y; entry = N1[x, x2] N2[y, y2]; after the column operation the
  mixed column has entry (N1[x, x2] - N1[x, 0]) (N2[y, y2] - N2[y, 0]), zero on A (N2[0, .] = 1) and on Bp
  (N1[0, .] = 1), equal to N1[x, x2] N2[y, y2] on mixed rows; mixed block = identity by R752 (B(x, x2) = 0 for
  distinct rank-1 points); remaining block [[N1, X], [0, N2*]], X = all-ones row of the origin, cleared by the
  origin column of N1; corank N2* = corank N2. (ii) OK: in-neighbours of a mixed node are (x, 0), (0, y); a rank-1
  point has no nonzero in-neighbour; no arc between A minus 0 and Bp. (iii) F390 reproduced: 3-cycle (4, 6, 5) in
  the 3-dimensional form, 4-cycle (2, 9, 8, 14) in the 4-dimensional form (points as bit masks), corank 1 + 1 = 2
  at d = 7, two disjoint cycles of lengths 3 and 4.

Tests (S = scratch directory):
- gcc -O2 -fopenmp -o S/sw audits/scripts/audit_r1768_r1769_sandwich.c; S/sw d for d = 1, 2, 3, 4 (6 s at d = 4).
  d = 1, 2: no singular N, no cycle. d = 3: 512 forms, N singular 56, forms with a cycle 56 (the same forms),
  cycles 3:56, (nu, tau, corank) = (1,1,1): 56, two cycles sharing a node: 0; in-neighbour pairs in singular forms
  168, all with u2 = u + v, no node with 3; out-neighbour pairs of nonzero nodes 0, of the origin 840.
  d = 4: 16777216 forms, N singular 55440, forms with a cycle 55440 (the same), cycles 3:53760 4:5040,
  (1,1,1): 52080, (2,2,2): 3360, two cycles sharing a node: 0, opposite arcs 0; in-neighbour pairs in singular forms
  100800 (all forms: 1397760), all with u2 = u + v, no node with 3 in-neighbours in any form; out-neighbour pairs of
  nonzero nodes in singular forms 50400 (all forms 645120), all with B(v, w + w2) = 0; of the origin 796320.
- python3 audits/scripts/audit_r1770_dirsum_corank.py (1 s, seed 151): pool of 23 summands (d = 3: nonsingular,
  3-cycle; d = 4: nonsingular, one 3-cycle, two 3-cycles, 4-cycle); 156 sums of dimension 6, 7 and 6 sums 4 + 4:
  failures of rank additivity, of the mixed identity block, of the in-neighbour statement, of corank additivity, of
  "cycles of the sum = cycles of the summands", of disjointness: 0 in all 162; coranks 0 to 3 occur; two cycle
  lengths in 19 sums. F390 as above.

Verdict: second AI audit: no gap found in R808, R809, R810 (R809 (d), (e) computer-assisted; data reproduced).

## Audit pass, run 151, second part (2026-12-11): Sections 639 to 642 (R811 to R814)

Audited commit of the proof file: 10e0184. Scope: Sections 639 to 642 read completely with the registry rows R811
to R814. R811: steps (1), (2), (4) and the arithmetic of (3) checked by hand and numerically. R812 to R814: method
checked by hand; all results recomputed by an independent program; the author program r1772_share.py was read
completely and rerun for (3,3), (3,4); r1773_single.py and r1774_share_fast.py were NOT read. NOT audited: R802 (i)
and the ratio M_disj / M_adj used in step (3) of R811 (Sections 620, 621, 630); the 3714-function and 2475-case
checks of r1771_symproof.py not rerun.

Findings:
- R811. (1) OK (Lucas; P = 2^t <= 2D). (2) OK: Parseval sum abs(h)^2 = 1, Cauchy-Schwarz sum abs(h) <= sqrt(P); pair
  expectation ((1 - w)/2)^2 ((1 + w)/2)^(N-2) with w = omega^r, zero at r = 0, abs((1 + w)/2) = abs(cos(pi r / P)),
  maximal at r = 1 and P - 1; cos x <= exp(-x^2 / 2) on [0, pi/2]. (3) arithmetic OK: A = n C(n-1, 2) <= n^3 / 2,
  Dj = C(N, 2) - A = n (n-1)(n-2)(n-3) / 8 <= n^4 / 8, (k-3)/(n-3) <= 2k/n iff 6k <= kn + 3n; bound
  n^3 (1/2 + k/4) = n^3 (k + 2) / 4. Conditional on R802 (i) and on the ratio, not audited. (4) OK:
  sqrt(P) (k+2) / (4 (k+4)) <= sqrt(P) / 4 <= D^2. MINOR (N1): n >= 6 in the statement against "starts at n = 5".
  Starting values n = 5, 9, 13, 18, 37, 80 for D = 1, 2, 3, 4, 8, 16 (k = 3) reproduced.
- R812. Method OK: conditions (A) B(p, s) = p on arcs and (I) im M_p inside span(p, q) for every predecessor q are
  necessary and affine linear in the products B(e_i, e_j); all configurations of distinct nonzero spanning points
  are covered up to GL_r. Author program read: arcs, both image constraints at a doubly preceded node, all r from
  rmin to m, all basis subsets and all values: sound. Results reproduced (N2).
- R813. Method OK (greedy basis in cycle order is a complete set of representatives up to GL_r). Table reproduced
  exactly; L = 8, r = 4 added (N3). Consequence (row-sum lemma for L <= 8) OK with R795 and the repaired R806.
- R814. OK; missing line for r <= m - 1 supplied (N4 (a)); (4,5) reproduced; (5,5) completed (N4 (c)).

Tests:
- python3 audits/scripts/audit_r1771_symmetric.py: 1920 cases (D = 1 to 8, random a_j, N = 3 to 139): g(m) = g(m mod
  P) always; root-of-unity formula minus exact rational c2 at most 1.1e-15; worst abs(c2) / (sqrt(P)
  cos(pi/P)^(N-2)) = 0.3536; first n: 5, 9, 13, 18, 37, 80.
- python3 audits/scripts/audit_r1772_r1773_linear.py selftest: independent 3-cycle, independent 4-cycle, two
  disjoint independent 3-cycles: consistent (True); opposite arcs: inconsistent.
- ... control: 4000 random point sets and arc sets in F2^3: the linear solver agrees with a direct search over all
  512 forms in 4000 cases (2252 solvable).
- ... single 3 4 5 6 7 8 (configurations / consistent): L = 3: r = 2: 1 / 0; L = 4: r = 3: 5 / 0; L = 5: 15 / 0,
  16 / 0; L = 6: 30 / 0, 175 / 0, 42 / 0; L = 7: 30 / 0, 1605 / 0, 1225 / 0, 99 / 0; L = 8: r = 4: 12870 / 0,
  r = 5: 31005 / 0, r = 6: 6769 / 0, r = 7: 219 / 0 (L = 8 in about 30 s).
- ... pair 3 3: 6 patterns, 58 configurations, 0 consistent; pair 3 4: 13, 476, 0; pair 4 4: 33, 5798, 0;
  pair 3 5: 21, 5328, 0; pair 4 5: 73, 96080 (largest pattern 50864), 0; pair 5 5: 208, 2304160 (largest pattern
  1252672), 0 (about 2 minutes).
- python3 experiments/s41/r1772_share.py 3 3 2 and 3 4 2 (author program, run in the scratch directory): 13 and 33
  patterns, none with a surviving configuration.

Verdict: second AI audit: no gap found in R812, R813, R814 (computer-assisted; reproduced independently; (5,5)
completed); R811: no gap found in the steps audited, conditional on R802 (i) (not audited).

## Audit pass, run 152 (2026-12-11): Sections 643 to 649 (R815 to R821)

Audited commit of the proof file: 10e0184 (last research commit; later commits are auditor commits). Scope: Sections
643 to 649 read completely with the registry rows R815 to R821; every proof step of 643.1, 644.1, 646.2, 647.1,
647.2, 648.1 to 648.4 recomputed by hand BEFORE Section 649 was read, then 649.2 to 649.4 recomputed for every
L >= 3. Cited lemmas reread: R795, R796, R797 (with the table G3 of run 149), R798, R799, R807 (i), R809 (a).
NOT audited: author programs r1775 to r1781 not read and not rerun; the planted families (643.2, 644.2, 645.1,
646.3, 647.3 planted rows, 648.5, 649.5) not reproduced; R816 is a partial statement (its open case is closed by
R818 step 4); R821 (e) for L >= 4 is conditional on C1536 (Section 650, not yet audited); steps k >= 3 are checked
by hand only (no tree of depth 3 in the auditor samples).

Findings by result:
- R815 (643.1). OK. B(x, w + s) = x, B(y, w + s) = beta x, B(z, w + s) = 0, products with C lie in span(C): pendant
  at x. M_(w+s+x): z -> z, s -> x, w -> w + s, independent since w is outside span(C, s) (R798 (ii), H1 of run 150).
  B(w + s, w) = w + s. beta is not used silently.
- R816 (644.1). Local parts OK: row_w = 0 on C, S, unselected pendants; w + t outside R_2 for t nonzero in span(C)
  (images w and two independent vectors of span(C), or three for t = x + y + z). The sentence on B(v, S) is the
  open case, settled by R818 step 4 (a), (b).
- R817. Data only, not rerun.
- R818 (646.2). OK for the statement. Step 1 last claim false at k = 2, g2 = succ(g) (MINOR, not used at k = 2;
  known to the author, R821 (d)). Step 2 k >= 3: two unstated memberships supplied (MINOR). Steps 3, 4 (a) to (d), 5
  OK; the multiset of off-diagonal ones equals 1_Z(k+1) because pendants are never annihilated by C.
- R819 (i) (647.1). k >= 3 OK (steps 2 to 8 recomputed; parity rule correct, table 648.4 with one wrong entry that
  has no g-component). k = 2: GAP found independently: "a_c = 0 on C" is false; correct equations
  a_c = sum of beta_s a_s over pendants at c, and a_c + a_succ(c) = n_c. They exclude "support {p}" and "sibling q",
  and leave v = p + q + succ(c_p) (beta_p = 0, beta_q = 1), excluded only by selection of q: im M_(q + succ c_p)
  lies in span(v, p, c_p) and span(q, succ c_p, c_p), dimension 2. This is exactly the author's F392 / 649.4 item 2.
  Explicit witness that the linear argument alone cannot work: basis x, y, z, p, q of F2^5 with B(x,y) = x,
  B(y,z) = y, B(z,x) = z, B(x,p) = x, B(y,p) = B(z,p) = 0, B(y,q) = y, B(z,q) = y, B(x,q) = 0, B(p,q) = 0: all of
  x, y, z, p, q and v = p + q + y have rank 2, B(v, C) = 0, p -> v, and q is unselected (q + y has rank 2).
- R819 (ii) (647.2). OK. Step 1 has a one-line proof; step 2 skips e = p and e = p0 (excluded by selection); at
  k = 2 siblings follow from B(p + p0, c) = 0 (MINOR).
- R820 (a) (648.1). ERROR in the statement as written for all pendants (Q1): counterexample u, u + c. Steps 1, 3
  false with beta = 1. The needed statement (C + S independent) holds (Q2 = 649.4 item 1).
- R820 (b) (648.2). OK.
- R820 (c) (648.3). GAP (P1): circular use of T(k) inside Z(k). Repaired by lemma P1; statement unchanged.
- R821 (a) to (d) (649.2 to 649.4). OK for every L >= 3 (component equations and all four cases of t recomputed).

Tests (S = scratch directory; gcc -O2 -fopenmp -o S/tree audits/scripts/audit_r1775_r1781_tree.c):
- S/tree ex 3: 56 3-cycles, no pendants, all cycle vectors in the left kernel.
- S/tree ex 4 (4 s): 53760 3-cycles; pendants 40320, beta = 1: 20160, selected 20160, selected with beta = 1: 0;
  pendant pairs with sum in span(C): 20160, both selected 0, sum = attachment point of one of them 20160; C + S
  dependent 0; F(1) fails 0; depth 1: 20160; tree vector in the left kernel 53760 of 53760.
- S/tree rnd 5 152 3000000 120 (2 s): 8470 3-cycles; pendants 3283 (beta = 1: 1612), selected 1913 (beta = 1: 242);
  pairs 1370 / both selected 0 / 1370; extra configuration v = p + q + succ(c_p): 184, q selected 0; all failure
  counters 0; left kernel 8470 of 8470.
- S/tree rnd 6 152 30000000 70 (44 s): 31670 3-cycles; pendants 8913 (4308), selected 5307 (702); pairs 3606 / 0 /
  3606; levels k = 2 examined 66, all with Z(2) nonempty, 91 nodes; Z(k) != T(k): 0; unselected candidates 0;
  candidates in span(E(k)): 0; P1 violated 0; (N_k), (I_k), F(k) failures 0; extra configuration 558, q selected 0;
  depth 2: 66, depth >= 3: 0; left kernel 31670 of 31670.

Verdict: second AI audit: gap repaired in R820 (c) (lemma P1); R820 (a) false as stated for unselected pendants,
true for S (annotated); R819 (i) at k = 2 and R820 (a): the author's repair R821 confirmed independently; no gap
found in R815, R818, R819 (ii), R820 (b), R821 (a) to (d).

## Audit pass, run 153 (2026-12-11): Sections 650 to 655 (R822 to R827)

Audited commit of the proof file: 10e0184 (last research commit; later commits are auditor commits). Scope: Sections
650 to 655 read completely with the registry rows R822 to R827. Recomputed by hand: 650.2 items 1 to 4, 650.3 items
1 to 3 (item 2 by a uniform case analysis before Section 655 was read), 650.4, 653.1, 653.2, 654.1, 654.2, 655.1.
Cited results reread as statements: R806, R808, R809 (a), R813, R821 (a), (b) (all audited in runs 150 to 152).
NOT audited: author programs r1782 to r1787 not read and not rerun; planted families (650.5 last row, 651.1 last
row, 654.4 last row); hill-climbing and direct-sum data rows; R827 (c) / 655.3 (corank-one dependencies, L = 6 to
12) not reproduced; write-up Section 33 not read; steps k >= 2 of the tree on cycles of length >= 4 are covered
only by the hand check of run 152 (no such tree in the auditor samples).

Findings by result:
- R822 (650). OK, no gap. (a) Coset lemma: item 2 holds by T1 (differences c_a, c_b, c_a + c_b); item 3 recomputed
  (M_(u + c_0 + c_(L-1)): c_0 -> c_(L-1), c_(L-2) -> c_(L-2), u -> u + c_0, using B(c_(L-1), u) = 0, which follows
  from u + c_0 being a pendant at c_(L-1); needs L >= 4); item 4: the claim "s + c_s is a second pendant" verified
  (T2), with the by-product beta = 1 for every unselected pendant. (b) Row lemma: item 1 OK; item 2: necessary
  conditions correct (im M_w = span(s, t), V_j in {0, t}); the finite check replaced by a uniform argument (T5 =
  the author's 655.1); MINOR: the converse (partner present implies a one) is not in the text (T3); item 3: proof
  missing in Section 650, present in the registry row, correct (T4). (c) Sum OK: unselected pendants are exactly
  the partners (coset lemma), points annihilated by C are neither pendants nor in S, so the remaining ones give
  1_Z(2) with the literal definition of Z(2).
- R823, R824 (651, 652). Data. The d = 4 rows reproduced (55440 singular forms, coranks 52080 / 3360, cycles
  53760 / 5040, corank = number of cycles = rank of tree vectors in every form). Other rows not rerun. Auditor
  samples at d = 5, 6: corank = number of cycles in all 49309 cyclic forms (1540 of corank 2).
- R825 (653). OK. Lemma: q != p in both cases (k = 1 by disjointness, k >= 2 by minimality); R809 (a) gives
  q = p + c; every tree node is selected with respect to its parent. Theorem: private nodes give independence;
  tau <= number of cycles = nu <= tau; corank <= tau by R808 (T7 on the origin).
- R826 (654). OK. 654.1 step 2 superfluous (T6). 654.2: backward walk argument correct for simple cycles; there are
  no 2-cycles (x -> y -> x gives x = y). The 3-cycle case rests on R809 (e), computer-assisted.
- R827 (a) (655.1). OK, steps 1 to 4 checked for every L >= 4 (step 1 uses t_2 = 0, which needs L >= 4; step 4
  uses V_3, which exists for L >= 4). (b) OK as an implication. (c) not reproduced.

Tests (S = scratch directory; gcc -O2 -fopenmp -o S/lc audits/scripts/audit_r1782_r1787_lcycles.c):
- S/lc ex 3 (0 s): 56 3-cycles, no pendants, corank 1.
- S/lc ex 4 (4 s): cyclic forms 55440 (corank 1: 52080, corank 2: 3360); cycles 53760 (L = 3), 5040 (L = 4);
  no shared node; cycle nodes with a second nonzero in-neighbour: 80640 of 161280 (L = 3), 0 of 20160 (L = 4);
  L = 3: pendants 40320, beta = 1: 20160, selected 20160 (beta = 1: 0), cosets 0 / 20160, row ones 20160 diagonal,
  20160 partner, 0 annihilated, 0 other; L = 4: no pendants; all failure counters 0. Equal to the rows of 650.5,
  651.1, 652.1, 654.4.
- S/lc rnd 5 153 6000000 120 (6 s): cyclic forms 17177 (corank 2: 705); cycles 17161 / 692 / 29 (L = 3 / 4 / 5);
  L = 4: pendants 294, selected 147, cosets 0 / 147, row ones 147 / 147 / 0 / 0; all failure counters 0.
- S/lc rnd 6 153 30000000 70 (65 s): cyclic forms 32132 (corank 2: 835); cycles 31897 / 1003 / 65 / 2
  (L = 3 / 4 / 5 / 6); L = 4: pendants 593 (beta = 1: 285), selected 331 (beta = 1: 23), cosets 69 / 262, row ones
  331 / 262 / 26 / 0; L = 5: pendants 22, selected 11, cosets 0 / 11, row ones 11 / 11 / 0 / 0; L = 3: 60 trees of
  depth 2; all failure counters 0 (dependent cycles, R_2 in span(C) for L >= 4, second in-neighbour for L >= 4,
  coset lemma, row lemma, F(1), tree rule, parent rule, foreign cycle nodes in a tree, corank != number of cycles).

Verdict: second AI audit: no gap found in R822, R825, R826, R827 (a), (b); R823, R824: d = 4 rows reproduced.

## Audit pass, run 153, second part (2026-12-11): Sections 657 to 659 (R829 to R831)

Audited commit of the proof file: 10e0184. Scope: Sections 657 to 659 read completely with the registry rows R829
to R831 (the registry rows carry the proofs). Recomputed by hand: 657.1, closedness of U (658.1), 658.2 proof,
658.4, the derivation of E_k and of "X_k = 0 unless K' lies in {k-1, k}" (659.1), all three cases of 659.2.
Recomputed by program: 658.2 and 658.3 for m = 2 to 8, 659.3 for m = 4 to 11. NOT audited: Section 656 (R828,
corank-two computations and certificates; superseded by R831, not reproduced); 655.3 / R827 (c); the author
programs r1789 to r1791 were not read; 657.2 data only for d = 4 implicitly (no dependent cycle and no second
in-neighbour for L >= 4 in the samples of the first part).

Findings:
- R829 (657). OK as an implication. Item 1: R826 (a) for an independent cycle of length >= 4 (R827 (b)); c_(j-1)
  differs from c_i because j != i + 1. Item 2 rests on R827 (c), not reproduced; superseded by R831 (U5).
- R830 (658). (a) OK for m >= 4: E_(m-1) gives m - 1 in T, m - 2 not in T; E_(m-2) then has coefficient 1 at
  p_(m-2). MINOR wording (U1): "0, m are in J" (m is not in J; the relation support T is meant; the exceptional
  pair {i, k} = {1, m} does not occur). m = 2, 3 by computation, reproduced. (b) computation, reproduced: counts
  (2^(m-1) - 1)(2^m - 1 - m) = 1, 12, 77, 390, 1767, 7560, 31369; consistent only J = {0, m-1}, K = {0, m-2} for
  m = 4 to 8. The system is a necessary condition (span of window and q closed under B; no image condition on q
  unless q = p_m). (c) Rotation OK with globally minimal window size (MINOR, U2).
- R831 (659). (a) E_k correct for 2 <= k <= m - 1 (terms i = k, k + 1, k - 1, X_k; all other products vanish).
  Case 1 and case 2 correct. Case 3: the text says "the same solution as case 1"; in fact no solution for m >= 5
  (MINOR, false description, U3); the classification (unique pattern) stands and is confirmed by enumeration.
  (b), (c): the chain dependent cycle -> globally minimal dependent window -> q outside (impossible) or inside
  (pattern for m >= 4, nothing for m = 2, 3) -> rotation -> c_(a+m-1) = c_a is complete. The unconditional theorem
  659.4 then follows from R806, R809, R818 to R827 (audited in runs 150 to 153; R809 (e) and the cases m <= 4 are
  computer-assisted).

Tests:
- python3 audits/scripts/audit_r1790_r1791_window.py outside 8 (0.2 s): m = 2 to 8: 1, 3, 7, 15, 31, 63, 127
  systems, 0 consistent.
- ... inside 8 (16 s): 1, 12, 77, 390, 1767, 7560, 31369 systems; consistent: none for m = 2, 3; for m = 4 to 8
  exactly J = {0, m-1}, K = {0, m-2}.
- ... ek 11 (2 s): m = 4: three abstract solutions (author: four); m = 5 to 11: exactly T = {0, m-1, m},
  K' = {m-2}, Z = {m-2}.
- First part of this run: no dependent cycle among 105000 cycles of length 3 to 6 at d = 4 (all forms), 5, 6.

Verdict: second AI audit: no gap found in R829, R830, R831 (computer-assisted for m <= 4 and for the in-span table
m <= 8, reproduced independently); three wording defects recorded (U1 to U3).

## Audit pass, run 154 (2026-12-11): Sections 660 to 662 (R832 to R834)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 692aa30 (content of Sections 660 to 662 unchanged
since 10e0184). Scope: Sections 660, 661, 662 read line by line, registry rows R832, R833, R834 read completely.
NOT audited: the author programs r1792_repair.c, r1793_rker.c, r1794_c1541.c (not read; their d = 4 outputs were
reproduced by an independent program); the d = 5 hill-climbing samples and the direct sums 3 + 4, 4 + 4 of the
author (other samples used: random d = 5, 6 and direct sums 3 + 3); write-up Section 34; the summary table 662.2.
Definitions used (as in runs 150 to 153): B symmetric bilinear on V = F2^d with B(x, x) = x, M_x = B(x, .),
R_2 = {rank M_x <= 2}, N[x][y] = [B(x, y) = x] on R_2, arc x -> y iff N[x][y] = 1 (x, y nonzero, distinct).

Findings:
- R832 (660.1). OK. Rederived: N' = N + sum of e_(x_C) delta_C^T; u^T N' = u^T N + sum of u(x_C) delta_C. Forward
  direction uses v_C'(x_C) = [C' = C] (R825 (a), unconditional after R831) and the left-kernel basis; converse by
  u = w + sum of (a_C + w(x_C)) v_C, with u(x_C) = a_C. "Independent modulo the row space iff W invertible": the
  row space is the annihilator of the right kernel, of dimension nu because N is square. MINOR (V5): "equivalent"
  in 660.3 is relative to one-row-per-cycle repairs; a superfluous parenthesis in the converse.
- R833 (a) (661.1). First half OK (im M_y inside W for y in W; an entry N[x][y] = 1 puts x in im M_y). ERROR in the
  identification of the local matrix (V1): the principal submatrix P of N on R_2 meet W is not the evaluation
  matrix N_W of the restricted form when rank drops under restriction; counterexample at d = 4 in the auditor
  revision (B(x,y) = x, B(y,z) = y, B(z,x) = z, B(x,w) = B(y,w) = 0, B(z,w) = y): the "iff" of R833 (a) fails in
  both directions for vectors of N_W, and 40320 of 53760 3-cycles at d = 4 are of this kind. Never for L >= 4.
- R833 (b). GAP, repaired (V2): singularity of N_W (R831 (iv) for the restricted form) does not give singularity
  of P. Direct computation of P for L >= 4 and for L = 3 with every possible set A of in-neighbour points gives
  corank 1 and z_C = 1_C + 1_A (+ 1_0 by parity). This proves the first half of R834 (ii) for every normal form.
  The basis statement under "spans meet only in 0" is then OK.
- R833 (c). OK: for y in span(C2), B(x_C, y) lies in span(C) meet span(C2) = 0, so the old row (target x_C) and the
  new row (target nonzero) both vanish on span(C2), the zero node included. The reduction is vacuous in most
  cases because C1541 (i) is false (R834, F393), as the author says.
- R833 (d), R834 (661.2, 662.1). Computations; all d = 4 numbers reproduced (62160 vectors; 201600 / 0 / 80640 / 0
  support entries; 3360 pairs, all meeting; 58800 local kernels of dimension 1; odd counts 3 or 5 for L = 3 with
  13440 and 40320 cycles, 4 for L = 4; kernel-indicator repairs odd at 1.5 nodes per 3-cycle and at every node of
  4-cycles). The odd counts are now a lemma (V4); the zero-node rule is V3.
- Open observation (not needed): A never has size 2 in the data (d <= 6).

Tests (audits/scripts/audit_r1792_r1794_repair_rker.c; gcc -O2 -fopenmp):
- ex 3: 56 cyclic forms, 504 choices, criterion agrees in 504; all A of size 3.
- ex 4 (7 s): 55440 cyclic forms; R832: 756000 choices, 756000 agree, 55440 forms with an invertible choice;
  443520 random-delta tests, all agree; 0 entries N[x][y] = 1 with y in span(C), x outside; 58800 cycles, local
  corank 1 in all, z_C = auditor formula in all, z_C in the right kernel of N in all; R_2(restricted) larger than
  R_2 meet span(C): 40320 cycles, all of length 3; supports 201600 / 0 / 80640 / 0; pairs 3360, meeting 3360;
  |A| = 1: 40320, |A| = 3: 13440; odd counts as above.
- rnd 5 154 30000000 120: 85697 cyclic forms, 1026030 choices all agree, every form repairable; 685576 random-delta
  tests agree; 89069 cycles (3629 of length 4, 181 of length 5), local corank 1 and formula in all; zero node in
  6215 local kernel vectors (|A| = 0: 6034, 5-cycles: 181); L = 4: 4 odd of 8, L = 5: 5 odd of 10, in all.
- rnd 6 155 20000000 60: 23825 cyclic forms, 262200 choices all agree; 24457 cycles, no failure; 2 pairs with
  spans meeting only in 0, 24 tests of R833 (c), no nonzero pairing.
- ds 156 2000000 (direct sums 3 + 3): 1602764 cyclic forms, 58764204 choices all agree; 615824 pairs, none
  meeting; 7389888 tests of R833 (c): no nonzero pairing (predecessor type and kernel-indicator type).

Verdict: second AI audit: R832: no gap found. R833: gap repaired in (b) and false identification in (a) annotated
(V1, V2); (c) no gap found. R834: computation reproduced at d = 4; its part (ii) is now proved for every normal
form (V2, V4). Not independently reviewed; no status changed.

## Audit pass, run 154, second part (2026-12-11): Sections 663 to 665 (R835 to R837)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit c514aed (content of Sections 663 to 665 unchanged
since 10e0184). Scope: Section 663 and registry R835 line by line; Section 664.1 and R836 (a); Sections 664.2, 665
and R836 (b), (c), R837 as data. NOT audited: author programs (r1795_tri.py, r1795_c1542.c, r1796_t3.c,
r1797_repair3.c: not read); cycle statistics at t = 3 (nu, tau, overlapping cycles, predecessor rule at t = 3);
the d = 5 hill-climbing rows; the cycle categories of 665.2; R773 and R755 beyond the one-line argument below.

Findings:
- R835 (a). OK. L >= 4: R_2 meet span(C2) = C2 + {0} (R806 (iii) with R831) and disjointness. L = 3: forced
  products recomputed; x + y + z has rank 3 on span(C2), hence in V; for c = x + y the image is
  {0, x + y, y + z, x + z} and neither y + z nor x + z is an in-neighbour of c (W1), so c is on no cycle.
- R835 (b). OK; z_C as in V2 of the first part (the author's 8-pattern check is the correct principal submatrix).
  MINOR wording "private supports" (W2).
- R835 (c). OK (W3). With R832 the rule is proved: retargeting one arbitrary node per cycle to its predecessor
  makes N' invertible, for every normal form, conditional only on the chain R806 to R832 (audited in runs 150 to
  154; R809 (e) and the windows m <= 4 of R830, R831 are computer-assisted).
- R836 (a) (664.1). OK (W4).
- R836 (c), R837. Computations. Reproduced at d = 3, 4: singular N_3 (56; 3233712), corank 1 / 2 (3146352 /
  87360), every form repaired with exactly corank modifications, 38384640 successful single modifications, fibre
  rank 2 / 3: 2943360 / 35441280, target 0: 10684800 (d = 3: 336, target 0: 168). Not reproduced: see scope.

Tests:
- audits/scripts/audit_r1792_r1794_repair_rker.c (three counters added): ex 4: 191520 node combinations with
  target pred at every chosen node, 191520 invertible; 0 cycle nodes in the span of another cycle. rnd 5 154
  30000000 120: 281314 of 281314; rnd 6 155 20000000 60: 76024 of 76024; ds 156 2000000: 8503236 of 8503236; no
  cycle node in another span in any sample.
- audits/scripts/audit_r1796_r1797_t3.c (gcc -O2 -fopenmp; args d t): "3 3", "3 2", "4 2" (11 s: max |R_2| = 11,
  singular 55440, corank 52080 / 3360, all repaired), "4 3" (31 s: numbers above, max |R_3| = 15).

Verdict: second AI audit: no gap found in R835 and R836 (a); R837 and the singular counts of R836 (c) reproduced
at d <= 4; the remaining data of R836 (c) not reproduced. Not independently reviewed; no status changed.

## Audit pass, run 155 (2026-12-11): Sections 666 to 673 (R838 to R845)

Audited commit: 629b177 (file proofs/MILESTONE_B_FILTERS_CLAUDE.md, lines 22411 to 22563 before the auditor revision
of this run). Scope: Sections 666 to 673 read completely; the proofs are in THEOREM_REGISTRY.md rows R838 to R845
(read completely), since the sections only state the lemmas. Author programs r1798 to r1805 NOT read. Not
rerun: d = 5, 6 hill-climbing samples (666.2 last line, 667.3 second line, 668.2 third and fourth line, 669.2
second line, 670.2 second line, 671.1 except d = 4, 672.2, 673.2 second and third line), corank-2 lines of 666.2.

Findings by lemma.
- R838 (k-row lemma): OK. All three implications rechecked by hand (char 2, standard pairing; row space =
  orthogonal complement of the right kernel). MINOR: rows distinct (X4).
- R839 (i): MINOR, needs x != 0 (X3). (ii), (iii), (iv): OK. The count at w = x is (N rho)_x = 0, so "odd
  somewhere" and "odd at some w != x" agree; this is what makes (iv) an equivalence.
- R840 (a), (b): OK. (d) F395 (non-normal maps): not rerun.
- R841 (a): OK.
- R842 (a): OK, and strengthened (X1): for rank M_x <= 3 the degree-2 test is exact, because the only possible
  escaping pattern (f = 1 on im M_x) is excluded by f(x) = 0. So C1545 = C1546 at t <= 3.
- R843, R844: computations. F396 form rebuilt and confirmed in full (X5). Registry R844 says s = 0; s = 24.
- R845 (i): OK. (ii) case delta2 . rho = 1: OK. (ii) case delta2 . rho = 0 ("nothing changes"): ERROR, corank
  can become 2 (when delta2 = w^T N with w(x2) = 1). (iii): ERROR as a general statement, counterexample
  N = diag(0,1,1), delta1 = e_1 at row 1, delta2 = e_3 at row 2; correct when no single change at x1 repairs
  (F396 case). Corrected statement: X2. "Out/out never repairs": OK.

Tests.
- python3 audits/scripts/audit_r1798_r1805_rowmod.py f396
  R_3 (point:rank): 0:0 1:3 2:3 3:3 4:3 5:3 7:3 8:3 16:3 24:2 25:3 28:3; |R_3| = 12 corank = 1;
  left-kernel support [4, 5, 7] right-kernel support [0, 4, 8, 16, 24, 28]; s = 24; B(x,s) for x in P: [0, 0, 0];
  pushforwards 4: {0:2, 4:2, 12:2}, 5: {0:2, 4:2, 28:2}, 7: {0:2, 7:2, 24:2};
  fibres where (odd pushforward) != (M_x Q M_x^T != 0): 0 of 12; modifications: 73; single repairs: 0;
  pairs at two distinct fibres: inin 147, inout 1092, outout 1176; repairing: 0, 60, 0;
  mixed pairs: stated criterion agrees 1092; corrected criterion agrees 1092; with delta2.rho = 0: 882, of which
  N2 has corank 2: 693.
- python3 audits/scripts/audit_r1798_r1805_rowmod.py lemma 1 200000   (2.5 s)
  r838: 152791, r838_bad: 0, ii_cases: 25876, ii_corank2: 13084, iii_cases: 51844, iii_stated_bad: 6328,
  iii_corr_bad: 0, outout_repairs: 0.
- gcc -O2 -fopenmp audits/scripts/audit_r1799_r1802_push.c; prog 4 3   (20 s on 2 cores)
  corank-1 forms 3146352; |S| odd in 0; 0 in supp(v) in 0; support fibres 12116160, in E 362880; off-support
  fibres 27634032, in E 4510512; forms with supp(v) inside E 0; B(p,s) != 0: 2752560; Phi != 0: 3126192; some
  support fibre with M_x s != 0: 2994480; s = 0: 151872 (supp v inside S in 151872; support fibres 705600, odd
  504000); |supp v| histogram 3:1612800 4:710640 5:508032 6:309120 7:5760; X1 violated at 0 fibres; R838 k = 1
  mismatches on every 1024th form: 0.
  prog 4 2: corank-1 forms 52080; support fibres 181440, in E 0; off-support 159600, in E 78960; B(p,s) != 0 and
  Phi != 0 in 52080; X1 violated at 0. prog 3 2, prog 3 3: 56 forms, no violation.
  All of these agree with the author's numbers.

Verdict: second AI audit: no gap found in R838 to R842 and R845 (i); R845 (ii), (iii): false as general lemmas,
corrected statement X2 added (second AI audit: gap repaired); F396 confirmed independently. Open after this
pass: nothing in these sections is a proof of C1543 or C1547; they remain conjectures supported at d <= 5.
For a later pass: d = 5 sample counts; F395; whether any later section quotes R845 (iii) for a matrix that has a
single-row repair; why supp(v) lies inside S when s = 0 (670.3 item 2).


## 2026-12-11, run 156: Sections 620, 621, 630 (R792, R793, R802)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 53152f3 (last commit touching the file). Registry rows
R792, R793, R802 read completely; R811 (already audited in run 151, conditional on R802 (i)) reread for the
interface. Author programs: only the family definitions of r1762_symq2.py were read (needed to reproduce the
table); r1752_vblocks.py and r1753_dense.py not read, not run (the second needs nothing special, the mode b of
the first needs numpy).

Findings.
- R802 (i) formula c2, Q2 = c2 (A M_adj + Dj M_disj), degree rule: OK (Y1). Derived by hand; checked from the
  definitions at n = 5. This removes the condition on R811 step (3) recorded in row 26c-42-r151b.
- 630.2 table: OK, every cell reproduced by an independent implementation.
- 620.2 values 1/8 (path), 1/12 (star of 3, triangle), 1 (adjacent-pair character): OK, by hand and by program.
- 621.1 entries 0.147 (symmetric, j <= 3, n = 6, k = 4), 0.013 (thresholds), 0.625 and 0.469 (e_2 of the star
  with 5 and 6 edges): OK. Extra value: the three perfect matchings of K4 as a quadratic give 3/8 (k = 3).
- MINOR (Y2): the reading "symmetric dense functions stay far from the extremal constant / the ratio decreases
  with n" holds only for functions symmetric in all edges. Symmetric functions of a star with m edges have ratio
  C(m,2) abs(c2)/D^2 independent of n, k; maximum 21/32 at m = 7, D = 2, and about 0.56 for square waves of
  width D = 2^j at m = 16 D^2/pi^2. No violation of C1518d. Recorded in the auditor revision after Section 630.
- Not audited: random and hill-climbing rows of 620.1, 621.1, the n = 7 Walsh rows, 630.2 last row (n = 8 sparse),
  T3 column of 620.1, the vertex-block identity check.

Tests.
- python3 audits/scripts/audit_r1752_r1762_symq2.py brute     (about 1 min)
  12 random g at n = 5: degree from the ANF equals the Lucas rule (9 or 10 in all cases); Q2 from the definition
  (Walsh transform, enumeration of k-sets) equals the formula for k = 2..5: mismatches: 0.
- python3 audits/scripts/audit_r1752_r1762_symq2.py table
  n= 6 k=3 0.256 (e24, D=4) | k=4 0.320 (e24, D=4)
  n= 7 k=3 0.279 (e1234, D=4) | k=4 0.349 (e1234, D=4)
  n=10 k=3 0.143 | k=4 0.179 (e1234, D=4)
  n=16 k=3 0.127 | k=4 0.159 (sq w=8 off=0, D=8)
  n=20 k=3 0.067 | k=4 0.083 | k=5 0.100 (sq w=8 off=4, D=8)
  n=32 k=3 0.065 | k=4 0.082 | k=6 0.114 | k=8 0.147 (sq w=16 off=0, D=16)
  n=40 k=3 0.032 | k=4 0.040 | k=6 0.056 | k=10 0.087 (sq w=16 off=0, D=16)
- python3 audits/scripts/audit_r1752_r1762_symq2.py mono      (n = 5, from the definition)
  adjacent-pair character: Q2/M_adj = 1, ratio 1; path monomial: -1/2, 1/8; star of 3 and triangle: -3/4, 1/12;
  2-matching: 0 (k = 3), -1/4 (k = 4); three matchings of K4: 3/2, ratio 3/8 (k = 3), 21/16, 21/64 (k = 4).
- gcc -O2 audits/scripts/audit_r1762_star_sym.c -lm; prog 24  (1 s)
  maximum over all g of C(m,2) abs(c2)/D^2: m = 2: 1.000 (D = 1); 3, 4: 0.375; 5: 0.625; 6: 0.469; 7: 0.656;
  8: 0.438; 9: 0.562; 10: 0.352; 11: 0.430; 12: 0.330 (D = 4 from here on); 13: 0.390; 15: 0.449; 17: 0.496;
  19: 0.532; 21: 0.558; 23: 0.574; 24: 0.534. Per degree at m = 24: D = 2: 0.017, 3: 0.007, 4: 0.534, 5: 0.203,
  6: 0.169, 7: 0.175, 8: 0.126, 9: 0.111.
- python3 audits/scripts/audit_r1762_star_square.py 2 4 8 16  (6 s)
  w = 2: 0.6562 at m = 7; w = 4: 0.5807 at m = 25; w = 8: 0.5641 at m = 103; w = 16: 0.5600 at m = 415;
  F2-degree = w in each case; first-harmonic prediction 0.5587.

Verdict: second AI audit: no gap found (R802 (i)); data of 630.2 and the checked entries of 620, 621 reproduced;
reading corrected by remark Y2 (no shared-file pointer: no GAP, no ERROR). For a later pass: C1518d restricted to
one star (abs(W2) <= D^2 for F2-degree D) by a non-symmetric search at m <= 12, D = 2, 3; the unaudited rows
listed above.

## 2026-12-11, run 157: Sections 656 and 579 (R828, R751)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at commit 6aaf4d0 (last commit touching the file; HEAD f076111).
Both sections are computations; the registry rows R828 and R751 were read completely. Author programs:
experiments/s41/r1788_cert.py read completely and run (modes two 7, cert 6 to 9); the header of r1787_depcycle.py
read; r1711_dom5.c not read, not run.

Findings, Section 656 (R828).
- Interface: the conditions A_j (B(c_j, c_(j+1)) = c_j) and I_j (im M_(c_j) inside span(c_j, c_(j-1))) are those of
  R807 (i) and of consistent() of run 151: OK.
- 656.1 rows L = 7, 8: OK, reproduced with an independent construction (650 and 3192 pairs, none consistent).
- MINOR (Z1): "all" means all pairs of the author's family, which is all corank-two configurations up to rotation
  only when some L - 2 consecutive points are independent. True at L = 7; false for 12 of 6769 classes at L = 8,
  111 of 32830 at L = 9, 625 of 147466 at L = 10. No false conclusion: R813 (run 151) covers L = 8 for every corank.
- Extension (Z2): corank two excluded exhaustively at L = 9 (all 32830 classes) and L = 10 (all 60762 family pairs
  plus the 625 classes outside the family). Corank three partially (see tests).
- 656.2 greedy table and pattern counts: OK, reproduced with the author's program.
- ERROR in the registry wording (Z3), no consequence: "3 dependencies at every L need L - 1 groups". Exact minima
  (exhaustive over subsets of groups) give exactly one such dependency, the total sum c_0 + ... + c_(L-1) = 0.
  True minimum profiles: L = 6: 3, 15, 7, 1 (sizes 2 to 5); L = 7: 3, 24, 23, 6, 1; L = 8: 3, 34, 49, 26, 7, 1;
  L = 9: 3, 45, 86, 74, 30, 8, 1. The text itself (656.3 item 1) says the table is an upper profile.
- MINOR (Z4): the pattern {I dep, I on S} is tied with two others at L >= 7 and is not among the most frequent at
  L = 6.

Findings, Section 579 (R751).
- Binomial values and 3^d: OK. d = 4 row: OK and sharper (exhaustive, every t separately).
- d = 5, 6, 7 rows: no violation found by an independent search with one objective per t (Z5). The author's
  numbers of restarts were not reproduced as such; the maxima are trivially attained here because the diagonal
  form is among the starts.
- Not done: starts at the forms F1 to F5 (579.2 item 1).

Tests (audits/scripts/audit_r1788_corank.py, audits/scripts/audit_r1711_dominance.c).
- python3 audit_r1788_corank.py selftest: independent cycles L = 3..8 consistent: True (6 times).
- pairs 7: 650 of 650, consistent 0. pairs 8: 3192 of 3192, 0. pairs 9: 14280 of 14280, 0 (10 s).
  pairs 10: 60762 of 60762, 0 (about 2 min).
- canon 7 2: 1225 configurations, 1225 with a window, consistent 0.
  canon 8 2: 6769, 6757 with a window, 12 without, all tested, consistent 0 (5 s).
  canon 9 2: 32830, 32719 with, 111 without, all tested, consistent 0 (90 s).
  canon 10 2 20000 157: 147466, 146841 with, 625 without; tested 20000 including all 625, consistent 0.
  canon 9 3 20000 157: 403300, 400567 with a window of 6, 2733 without; tested 20000 including all 2733, 0.
  canon 10 3 12000 157: 4277240, 4229475 with a window of 7, 47765 without; tested the 47765 without, 0.
- mincert 6, 7, 8, 9 (0.05 s, 0.3 s, 3 s, about 1 min): profiles above; greedy profiles with the sorted deletion
  order: L = 6: 2, 6, 10, 7, 1 (sizes 2 to 6), ..., L = 9: 2, 21, 56, 75, 56, 28, 8, 1 (sizes 2 to 9).
- python3 experiments/s41/r1788_cert.py cert 6|7|8|9: size tables of 656.2 and the pattern counts 7, 15, 31, 63 and
  2, 8, 22, 52 reproduced.
- gcc -O2 audit_r1711_dominance.c; dom ex 3: max Z = 27 (28 forms), max N_t 1, 4, 7, 8. dom ex 4 (12 s): max Z = 81
  (840 forms), max N_t 1, 5, 11, 15, 16.
- dom hc 5 200 4000 1 and hc 5 500 6000 2; hc 6 150 5000 3 (44 s); hc 7 60 4000 4 (45 s): best of every objective
  equals the bound (243, 729, 2187; binomial sums); "violations seen in all visited forms: 0" in all four runs.

Verdict: second AI audit: no gap found in the data of R828 and R751; one false sentence in the registry row R828
corrected (Z3); corank two now excluded exhaustively at L = 9, 10 (auditor computation, not independently
reviewed). For a later pass: a hand proof of inconsistency for the total-sum dependency (the certificate
{A_0, A_1, I_3..I_(L-1)} is uniform in L and may give an induction); corank three at L = 9, 10 in full.

## 2026-12-11, run 158: R755 and R773 re-read as the last links of C1500 at t = 2 (Sections 583, 601, 664.1)

Audited file: proofs/MILESTONE_B_FILTERS_CLAUDE.md at HEAD 1ec77a5 (Sections 583, 601, 664.1 unchanged since
10e0184). Scope: second pass on R755 (i) (degree lemma and criterion), on the proof sentence of R773 and on R836 (a);
all three rederived by hand without reading the earlier audit notes, then tested end to end with a new program
that builds the final certificate (independent functions of degree <= 2) form by form. NOT in scope: the data of
R755 (iii), R773 (exhaustive counts, reproduced in runs 144 and 147), the chain R806 to R835 (runs 150 to 154),
the author programs.

Hand derivation (conventions: B symmetric bilinear on F2^d with values in F2^d, B(x, x) = x, M_x z = B(x, z)).
- Z1 (R755 (i), degree lemma). OK. M_x z is determined by the values of r = rank M_x independent rows l_1..l_r of
  M_x at z, so h(M_x z) = H(l_1(z), .., l_r(z)) for a function H of r bits; H is a polynomial of degree <= r and
  substituting linear forms does not raise the degree. No hypothesis on h is used.
- Z2 (criterion). OK. Polynomial functions of degree <= t on F2^d form a space of dimension sum_(j <= t) C(d, j);
  one function per element of R_t, all independent, gives N_t <= that dimension. The element x = 0 is in R_t and
  needs a function too: M_0 = 0 and f_0 = [0 = 0] is the constant 1 (degree 0).
- Z3 (R773, R836 (a)). OK. If the square matrix (g_x(y)), x, y in R_2, is invertible then the restrictions of the
  g_x to R_2 are independent, hence the g_x are. The condition "c_x in im M_x" is not needed for the degree
  bound; it only says that g_x is not identically zero.
- Z4 (interface with the rule of R835, not written in the text). The rule sets the target of a cycle node x to
  its predecessor p, where p -> x means B(p, x) = p. By symmetry of B this reads M_x p = p, so p is in im M_x and
  c_x = x + p is in im M_x as R773 requires (x = M_x x is in im M_x). The symmetry of B is used here; for a
  non-symmetric bilinear map the rule would have to be restated.
- Z5 (the node 0). 0 -> y for every y, and y -> 0 only for y = 0, so 0 lies on no cycle; row 0 of every evaluation
  matrix is all ones and column 0 is the unit vector (targets are nonzero). Consistent with note N3 of run 144.
No GAP, no ERROR, no change to the proof file.

Tests: audits/scripts/audit_c1500_t2_certificate.py (new, Python, shares no code with earlier audit programs). For
each form: R_2, all simple directed cycles of the arc graph, pairwise disjointness of the cycles, "N singular iff a
cycle exists", and for every choice of one node per cycle (at most 64 choices per form): target in im M_x, ANF
degree of every g_x (Moebius transform on all of F2^d) <= rank M_x, rank of the truth tables = |R_2|, invertible
square matrix on R_2, |R_2| <= 1 + d + C(d, 2). All assertions passed:
- all3: 512 forms, 56 cyclic = 56 singular, 624 choices (168 on cyclic forms), max |R_2| = 7 (196 forms).
- sums (direct sums of the cycle forms C_L, B(e_i, e_(i+1)) = e_i): (3), (4), (5), (6), (7), (3,3), (3,4), (4,4),
  (3,5), (3,3,3) (d = 9, 27 choices): 104 choices.
- rnd 4 20000 1: 190 cyclic, 20485 choices, max |R_2| = 11 (bound attained in 1701 forms).
- seeded 4 3 20000 2 (C_3 on three coordinates, random other products): 8756 cyclic, 38460 choices.
- seeded 4 4 5000 3: 2491 cyclic. rnd 5 6000 4: 10 cyclic, max |R_2| = 16 (bound attained in 51 forms).
- seeded 5 3 8000 5: 2367 cyclic, up to 2 cycles. seeded 5 4 4000 6: 1176 cyclic. seeded 6 3 3000 7: 798 cyclic.
- seeded 6 5 2000 8: 479 cyclic. seeded 7 3 800 9: 212 cyclic. seeded 7 4 800 10: 200 cyclic.
Total time 15 s. In total about 540000 functions g_x had their degree computed; none exceeded rank M_x.
Negative control: the unmodified matrix was singular in every cyclic form (same assertion).

Verdict: second AI audit: no gap found in R755 (i), in the proof part of R773 and in R836 (a). With runs 150 to
154 every link of "C1500 at t = 2 for every normal form" has now had a second AI audit; the parts that rest on
computation are R809 (e) and the windows m <= 4 of R830, R831. Not independently reviewed; no status changed.
For a later pass: the same certificate test with forms found by a search that maximizes the number of cycles at
d = 6, 7 (the seeded families have at most two cycles outside direct sums).

## Note of run 190 (2026-12-13): Lemma PC (Section 33, round 1174), exact ratios

The table of Lemma PC (not re-run in run 69) was recomputed exactly at first order
(audits/scripts/audit_routeB_r1174_pattern_ratios.py): all 15 ratios within 0.022 of the Monte Carlo values;
triangle at m = 100, k = 6, alpha = 0.5 is 1.048. One bracketed annotation in Section 33. MINOR; second AI audit: no
gap found. Details: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, audit pass 12.

## Pass of run 196 (2026-12-13): Sections 170, 171 (rounds 1310, 1311; first audit) and the G4 table of Section 172

Audited text: proofs/MILESTONE_B_FILTERS_CLAUDE.md blob 13fcb8ba20 (HEAD 6b4acaa). Sections 170, 171 read completely (they were
excluded from runs 88, 89 as computations); Section 172: the table and its reading only (the rest was audited in run 89).
No lemma in this scope: the audit is of the reported Monte Carlo data and of the conclusions drawn from them (C1298, C1299).
Not recomputed: G3 (Section 170), the influence estimates I(G2). Author scripts read: r1310_two_level.py, r1311_g2_scaling.py,
header of r1312_g4.py (definition of c4). The truncated-Moebius formula used by the author was rederived
(sum_{j < v_0} (-1)^(j - u) C(k - u, j - u) = (-1)^(v_0 - 1 - u) C(k - u - 1, v_0 - 1 - u)) and is correct.

Findings.
- Section 170: ERROR (data reading). The G2 row N E[tail] = -232.5 (se 46.5), '5.0 standard errors', '37 percent of the absolute
  tail' is a sampling outlier: 10^6 samples give -46.5 (se 5.7), 7.1 percent. The estimator is heavy-tailed, the sample se of 8000
  samples underestimates the spread (batch sd 60.5). The other three numbers of the row are reproduced. Arithmetic of the section: OK.
- Section 171: ERROR (reading (i)): 'no decay with n is visible' is false with adequate samples: N E[tail] = -63.6, -46.5, -29.4 and
  relative size 0.138, 0.071, 0.036 at n = 40, 60, 80 (v_0 = 5). Reading (ii) (v_0 = 7, n = 60: consistent with 0): confirmed with a
  ten times smaller error, but the author's test had no power; at n = 40 the v_0 = 7 tail is +50.9 (se 14.0), not zero. Reading (iii)
  (allowance comparison uninformative at these n): OK. Interpretation: 'G2 is not a counterexample' stands; 'the required v_0 grows
  with the number of active thresholds' is not supported by the data. C1299: a conjecture, not contradicted. Arithmetic: OK.
- Section 172 table (G4): reproduced within errors; MINOR: the rows v_0 = 7, 9 had no power (se 123, 436 against a signal near 60);
  larger samples: -60.0 (8.2), +70.3 (36.6), -29 (106).
- No lemma is affected (R362, R365, R366 do not use the data).

Tests (binary built in a scratch directory; outputs abridged to the statistics):
    gcc -O2 -o g2tail audits/scripts/audit_r1310_r1311_g2_tail.c -lm          (arguments: n S v0 seed d t [u [check]])
    ./g2tail 40 1 5 1 0 0 ; same for 60, 80        pilot (2001 graphs): d = 23, t = 162;  d = 35, t = 354;  d = 46, t = 612
    ./g2tail 40 20000 5 11 23 159 0 check          N*E[tail]=-70.12 (se 19.95) ...  full-Moebius check: 4032 samples, 0 mismatches
    ./g2tail 60 20000 7 5 35 353 0 check           N*E[tail]=-129.92 (se 128.51) ... full-Moebius check: 2246 samples, 0 mismatches
    ./g2tail 40 20000 5 3 23 147 2900 check        G4: N*E[tail]=-126.75 (se 32.49) ... full-Moebius check: 4272 samples, 0 mismatches
    ./g2tail 60 1000000 5 201 35 355     Pr[non-constant]=0.1449 Pr[tail!=0]=0.0969 N*E[tail]=-46.53 (se 5.71) N*E|tail|=654.4 signed/abs=-0.0711 (se 0.0087)
    ./g2tail 40 800000 5 202 23 159      Pr[non-constant]=0.1994 Pr[tail!=0]=0.1356 N*E[tail]=-63.62 (se 3.49) N*E|tail|=462.2 signed/abs=-0.1377 (se 0.0075)
    ./g2tail 80 800000 5 203 46 612      Pr[non-constant]=0.1023 Pr[tail!=0]=0.0676 N*E[tail]=-29.41 (se 9.33) N*E|tail|=811.8 signed/abs=-0.0362 (se 0.0115)
    ./g2tail 60 1000000 7 101 35 353     Pr[non-constant]=0.1090 Pr[tail!=0]=0.0637 N*E[tail]=18.66 (se 17.78) N*E|tail|=1317.8 signed/abs=0.0142 (se 0.0135)
    ./g2tail 40 800000 7 204 23 159      Pr[non-constant]=0.1417 Pr[tail!=0]=0.0961 N*E[tail]=50.86 (se 14.01) N*E|tail|=1010.9 signed/abs=0.0503 (se 0.0139)
    ./g2tail 80 600000 7 102 46 612      Pr[non-constant]=0.0808 Pr[tail!=0]=0.0425 N*E[tail]=-40.96 (se 42.42) N*E|tail|=1538.3 signed/abs=-0.0266 (se 0.0276)
    ./g2tail 40 500000 5 301 23 147 2900 G4: Pr[non-constant]=0.2135 Pr[tail!=0]=0.1646 N*E[tail]=-59.96 (se 8.17) N*E|tail|=789.2 signed/abs=-0.0760 (se 0.0103)
    ./g2tail 40 500000 7 302 23 147 2900 G4: Pr[non-constant]=0.1521 Pr[tail!=0]=0.1209 N*E[tail]=70.27 (se 36.59) N*E|tail|=2011.8 signed/abs=0.0349 (se 0.0182)
    ./g2tail 40 400000 9 303 23 147 2900 G4: Pr[non-constant]=0.0632 Pr[tail!=0]=0.0567 N*E[tail]=-29.25 (se 106.36) N*E|tail|=2842.7 signed/abs=-0.0103 (se 0.0374)
    for sd in $(seq 1001 1200); do ./g2tail 60 8000 5 $sd 35 355; done > batches.out; python3 audits/scripts/audit_r1310_batchstat.py batches.out
        200 batches of 8000: mean of batch values -54.5, sd of batch values 60.5; reported se per batch: median 56.1, min 33.7, max 231.4
        min -198.2, 5% -148.9, median -60.0, 95% 45.4, max 149.3; batches <= -232.5: 0; batches with |value| >= 5 reported se: 0; >= 3 se: 7
        signed/abs: min -0.292, max 0.175; batches <= -0.37: 0
    python3 experiments/s41/r1311_g2_scaling.py 60 8000 5 7      (author's script, new seed; about 5 minutes)
        G2 n=60 v0=5 d=35 t=354 S=8000: I(G2)~14.75 N*E[tail]=-57.97 (se 49.9) N*E|tail|=611.5 allowance 2.48
    python3 experiments/s41/r1311_g2_scaling.py 60 4000 7 8
        G2 n=60 v0=7 d=35 t=350 S=4000: I(G2)~17.11 N*E[tail]=-364.2 (se 276) N*E|tail|=1277       (shows the size of the errors at v_0 = 7)
    (each large run takes 1 to 5 minutes on one core)

Limits: one threshold pair per n; p' = 1/2, kappa = 6; samples with more than 20 vertices in K skipped (probability below 10^(-5));
no test at n > 80; the decay with n is an observation on three sizes.

Verdict: second AI audit: ERROR in two data readings of Sections 170, 171 (annotated, corrected values in the run 196 revision at the
end of the proof file); no gap in any lemma. A later pass should look at: G3; n = 120, 160 at v_0 = 5 with 10^6 samples (is the ratio to
the allowance still falling); whether rounds after 1312 quote '37 percent' or 'does not cancel at v_0 = 5' as evidence.

## Note of run 197 (2026-12-13): auditor Lemma LAYERS' (run 93, Section 202 / R385), proof step repaired

Blob 626aa4b6cf (HEAD f211e64). The 'Lower end' step of the proof of Lemma LAYERS' asserted k^15 n^(-5/2) <= (ln n)^16 / N^2,
which is false. Repaired by splitting 5 <= v <= 9 (bound (9 b^4 k^2 / n)^5) and 10 <= v <= floor(log_b n) (bound k^30 n^(-5));
statement unchanged; statement (b) tested in 195 settings and the table of Section 202 re-derived by a second program
(audits/scripts/audit_r1325_r1344_pass28_layers.py). Full record: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, pass 28, and the
Auditor revision of run 197 at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Verdict: second AI audit: gap repaired.

## Note of run 198 (2026-12-13): Section 238, Lemma RO (R419), second look

Run 98 recomputed two rows of the table and found no discrepancy. Run 198 recomputed the whole table independently and tested
other signal sets: ERROR in (i) and (iii). One signal leaf gives sum |phi| / total = 2.20, 2.71, 3.12, 3.44 at depth 4, 6, 8,
10 (exact), against the claimed 1.62 'in every case' and 'at most 1.01 at d >= 7'; to first order the ratio is W_j / sens_j
(4.14 at depth 30). Annotation after Lemma RO and a revision section at the end of the proof file. Full record:
audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, pass 30; script audits/scripts/audit_r1365_r1384_pass30_tree.py.
second AI audit: ERROR in R419 (i), no dependent result.

## Pass of run 207 (2026-12-13): 534.2 / 535.3 (C1497, R711 (iii)), 537.3 (R713 (iv)), 538 (R714), 540 (R715), 548 (R723 (iii)), 549 (F363, N = 5, 6): first audit

Audited blob e0a6ae2449 (HEAD b90872f). Four bracketed auditor notes inserted (after Sections 535, 538, 540, 549); no author
text changed. Full record, commands and outputs: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, audit pass 45 (tests T1 to T4).
- ERROR in a conjecture: C1497 (good coordinate) is false at d = 4: 199 of 2^24 normal forms, e.g. A = (59, 47, 31, 1)
  with |Z| = 65, |Z_t| = 21, 21, 19, 21. The basis-free step (hyperplane U, vector u outside U) holds for all forms at d = 4.
- R714: no gap found; the table holds on the whole orbit at d = 5 (minimal nonzero drop 36).
- R713 (iv), R715: no gap found; MINOR: F5, d = 2 has 25 forms. New: F4, d = 3 exhaustive without violation; F5, d = 3
  has 32 violations (max 1225).
- R723 (iii): no gap found. F363: N = 5, 6 rows reproduced; N = 7 not audited.
Verdict: second AI audit: no gap found in proved statements; one conjecture refuted. Not an independent human review.

## Pass of run 207, second unit (2026-12-13): Section 560.2 (R733 table), first audit

Audited blob a82d3cd304 (HEAD 40d97016). One bracketed auditor note inserted after Section 560. MINOR in data: the tabulated best
advantages at D = 2, 3 are not maxima (MAJ3: exactly 1.5 rho at n = 6, 7; three edge-disjoint triangle monomials:
39/128 = 1.5234 rho at n = 6, D = 3, which also exceeds the D = 3 row of 568.2). Record and outputs:
audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, audit pass 46. Verdict: second AI audit: no gap found (data only).


## Pass of run 208 (2026-12-13): Section 573.1 (symmetric column), 576.2 (deterministic rows), 580 (two auditor lemmas)

Audited blob: proofs/MILESTONE_B_FILTERS_CLAUDE.md d48064a763 (HEAD 312f0c09). Scope: first audit of the column 'symmetric on N
variables' of 573.1 and of the rows 'MAJ3 matching', 'square wave D = 4, 6 edges' and 'law' of 576.2; hand
rederivation of R752 and R753. Result: both table parts reproduced exactly; MINOR in data: law entry of 576.2 at
u = 2 is 0.0010, not 0.0005. Auditor lemmas N1EQ (N_1 = d + 1 iff diagonal orbit; proves 580.3 item 2) and N1GAP
(N_1 = d never occurs), with proofs, in a note inserted after Section 580; a note inserted after Section 576. Record,
commands and outputs: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, audit pass 47. Not audited: random and hill-climbed rows
of 576.2. Verdict: second AI audit: no gap found.

## Pass of run 208, second unit (2026-12-13): Section 594.1 (R766), matching rows, independent test

Audited blob: proofs/MILESTONE_B_FILTERS_CLAUDE.md bdd736e4ac (HEAD 35df2295). The matching rows of 594.1 rederived with
audits/scripts/audit_r1725_r1744_pass48_growD.py (exact at the maximizers, Parseval tail bound): all six values
confirmed (0.5971 against 0.5970 at D = 32, last digit), abs(full/first - 1) <= 6.8e-11 for k = 32, 251, 501 and
D <= 64. Note inserted after Section 594. Record and output: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, audit pass 48.
Star rows not re-run. Verdict: second AI audit: no gap found (data only).
