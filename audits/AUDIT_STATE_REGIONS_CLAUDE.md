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
