# Audit of proofs/STATE_REGIONS_CLAUDE.md

## Pass 1: 2026-12-06 (run 64)

Audited: blob 593cea0498 (commit 35ae05e), whole file (75 lines; rounds 1139 to 1141: Lemma SR, target, tiny-case
computation, Lemmas CH, BB, PREC), read completely. Interface: Sections 3 to 5 use criterion (2) of
proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md; its Sections 1, 2 (identity sum B_i = r + f, inequality (1), theorem
(2)) and the capacity bound of its Section 3 were rederived by the auditor: no gap found there. Not audited: the rest
of the ChatGPT notes, F145, the n = 5 computation (python-sat not available), the quoted literature.

### Findings

- Lemma SR (a), (b), (c): OK. (d): OK; strengthened: the complement of U_z has a monotone circuit of size <= s + T
  (one copy of the skeleton C_z plus T gates); proof in the proof file, checked numerically.
- Section 3 computation: n = 4 confirmed by plain enumeration in a stronger form (no saving with any number of NOT
  gates, every gate counted). MINOR: "NOT counted as a gate" means NOT gates are counted. MINOR: capacity bound needs
  the comparable-coupling hypothesis.
- Lemma CH: ERROR in the first sentence (threshold 1/(2K), "nothing is forced"). Counterexample: K = 64, M = 256,
  all eps_i = 0.6/K, eta = 0: right-hand side of (2) is 216.6 < 256. Corrected: forcing needs mean eps_i < 1/K; if all
  eps_i >= 1/K nothing is forced; fewer than half of the steps have eps_i >= 2/K. Asymptotic reading unchanged.
- Lemma BB: MINOR: zero errors give K >= M + 1 (T >= log2(N + 1)), not (M + 1)/2. The cap (M <= N) stands.
- Lemma PREC: same correction as CH; orders of magnitude recomputed, OK.

### Tests

    python3 audits/scripts/audit_r1135_r1141_avg_regions.py sr
    sr: 1500 random circuits (n <= 5, T <= 4), 11196 (circuit, z) pairs: (a), (b), monotone cut formulas hold; max number of nonempty regions 16
    python3 audits/scripts/audit_r1135_r1141_avg_regions.py ch
    ch: K=64 M=256 all eps_i = 0.6/K >= 1/(2K), eta = 0: RHS of (2) = 1083/5 < M = 256: True (forcing although no eps_i < 1/(2K))
    ch: all eps_i = 1/K: RHS = 319 >= M: True (nothing forced)
    ch: zero errors: (2) reads M <= K - 1, i.e. K >= M + 1 (Lemma BB writes K >= (M+1)/2)
    gcc -O2 -o negsave4 audits/scripts/audit_r1140_negsave4.c ; ./negsave4        (14 s)
    nonconstant monotone functions on 4 variables: 166; monotone size > 7: 0; max L_0 = 7; functions with L_gen < L_0: 0
    histogram of L_0 (0..7): 4 12 32 52 16 44 4 2
    python3 experiments/s37/r1140_negsave.py : not runnable here (ModuleNotFoundError: pysat)

### Verdict

Second AI audit: Lemma SR no gap found; Lemma CH gap repaired (false threshold corrected, annotation and 'Auditor
revision (run 64)' in the proof file); Lemmas BB, PREC no gap found after correction of constants.

### For a later pass

The file will grow (item 55). Audit the ChatGPT notes it depends on as proofs in their own right (STATUS row 26c-34),
in particular the converse direction of the state-to-cut theorem (Fischer's inverter) and the greedy packing.

## Pass 2: 2026-12-06 (run 65)

Audited: Sections 6 and 7 (rounds 1142, 1143: Lemma MC1, C1142, Lemma MC2, F150), blob e2887fab3a (commit b0e9ba9),
read completely. Interface: criterion (2) of the ChatGPT rank-budget note with the one-sided d_S(P_i, N_i) (advantage
of P over N only). Not audited: Kolaitis-Promel-Rothschild, Andrades, the laws of the chain after the first step.

### Findings

- Lemma MC1 (i): OK (first moment; constant C absorbs (k!)^(2/(k(k-1)))).
- Lemma MC1 (ii): GAP/MINOR. Mean triangle shift is (k-2)(1-p)^2, not k-2 (the new edges ac, bd close triangles
  with the clique vertices adjacent to c, d); Var T ~ (m^4/2) p^5 (1-p). Correct bound
  eps_i >= c (k-2)(1-p)^(3/2)/(n p^(5/2)). Same order as stated only for p <= 1 - delta.
- Lemma MC1 (iii): MINOR: minimiser is k ~ 5 ln m (min log2 log2 m + O(1)), not log m / log log m. OPEN GAP: for
  k >= (ln m)^3 and p = m^(-2/(k-1)) = 1 - 2 ln m / k the corrected triangle constraint is void, so the cap
  Theta(log log n) is shown (sketch) only for k = O(log m). Missing: a monotone statistic with one-sided advantage
  >= (log n)^c / n for complement-sparse random backgrounds. Not repaired.
- C1142: conditional statement, arithmetic OK.
- Lemma MC2: OK (codegree means, g, tail, condition on k, NOT count recomputed). MINOR: the sentence on sparser
  partite backgrounds is not argued.
- F150: MINOR (scope: two specific families; KPR does not restrict designer-chosen backgrounds).

### Tests

    python3 audits/scripts/audit_r1142_r1147_chains_filters.py mc1     (about 60 s)
    m=300 k=12 p=0.2: mean shift 6.36 +- 0.07; (k-2)(1-p)^2 = 6.40; k-2 = 10; sd of shift 5.6
    m=300 k=12 p=0.5: mean shift 2.47 +- 0.11; (k-2)(1-p)^2 = 2.50; k-2 = 10; sd of shift 8.5
    m=300 k=12 p=0.7: mean shift 0.73 +- 0.09; (k-2)(1-p)^2 = 0.90; k-2 = 10; sd of shift 7.1
    m=300 k=30 p=0.9: mean shift 0.29 +- 0.04; (k-2)(1-p)^2 = 0.28; k-2 = 28; sd of shift 3.0
    m=200 p=0.5: sd(T) = 3678; sqrt(m^4 p^5 (1-p)/2) = 3536; m^2 p^2.5 = 7071
    m=200 p=0.9: sd(T) = 7070; sqrt(m^4 p^5 (1-p)/2) = 6873; m^2 p^2.5 = 30737
    python3 audits/scripts/audit_r1142_r1147_chains_filters.py opt     (selected lines)
    log2 m=40: argmin k = 141 (5 ln m = 139), min = 8.57; at k = log m/log log m = 7.5: 33.60; log2 log2 m = 5.32
    log2 m=1000: argmin k = 3468 (5 ln m = 3466), min = 13.20; at k = log m/log log m = 100.3: 56.98; log2 log2 m = 9.97
    log2 m=1000, k=(ln m)^1=693: p=0.1349, MC1 formula 16.7, corrected 16.3
    log2 m=1000, k=(ln m)^2=480453: p=0.9971, MC1 formula 18.9, corrected 6.2
    log2 m=1000, k=(ln m)^3=333024652: p=1.0000, MC1 formula 28.3, corrected 1.5
    log2 m=1000, k=(ln m)^4=230835098583: p=1.0000, MC1 formula 37.7, corrected 0.0
    experiments/s37/r1143_codegree.py: not re-run; its stored output agrees with the table of Section 7.

### Verdict

Second AI audit: Lemma MC1 OPEN GAP (range k >= (ln m)^3; constants corrected by annotation and 'Auditor revision
(run 65)'); Lemma MC2 no gap found.

### For a later pass

Find or exclude a statistic for the complement-sparse regime of MC1 (compare Lemma CS2 and Lemma SL of
MILESTONE_B_FILTERS_CLAUDE.md); specify the chain after step 1.
