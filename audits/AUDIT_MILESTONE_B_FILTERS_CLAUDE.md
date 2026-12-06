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
