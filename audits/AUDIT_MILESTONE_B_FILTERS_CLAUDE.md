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

