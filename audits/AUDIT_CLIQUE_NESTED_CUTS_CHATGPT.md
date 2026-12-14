# Audit of proofs/CLIQUE_NESTED_CUTS_CHATGPT.md

## Pass 1, 2026-12-14 (second AI audit, run 219, second unit; checklist row 26c-34c)

- Audited blob: 3b26745754 (before the auditor revision), HEAD a0692a7. Author: ChatGPT session. No registry row.
- Scope: whole file, 40 lines, read line by line. Sections 1, 2 rederived. Section 3: the Kardeş weight-strip bound,
  Amano-Maruoka Theorem 3.2 and the Andrades accounting NOT checked against sources. A web search in this run found
  no paper by Kardeş; arXiv 2512.19515 (opened through a fetch agent) is Cavalar, Borém Fabris, Mukhopadhyay,
  Srinivasan, Yehudayoff, 'Negations are powerful even in small depth', and contains no NOT-gate simulation.
- Findings:
  - Section 1, definition: OK. Regions are order-convex (up-set minus up-set) and partition the cube.
  - Forward: OK. (a) z antitone in lex order: rederived (implicit in the note). (b) recursion F_i: by downward
    induction F_i = [z_(>=i) <=lex w_(>=i)] on the set where z_(<i) = w_(<i); F_1 has no condition. Checked that the
    recursion never uses F_(i+1) off that set: for w_i = 0, z_i = 1 gives B = 0; for w_i = 1, z_i = 0 gives B = 1.
    (c) size t(s + 1) <= (t + 1)(s + 1); H_i of size <= s. (d) descending order: A_0 = [z <= 1^t] = 1, R_i = {z = w_i}.
    (e) fewer than t NOT gates: repeat empty regions. OK.
  - Converse: OK given Fischer's inverter; count ceil(log K) = t. Formula checked.
  - Section 2: OK. The cover has at most (K - 1) + K = 2K - 1 functions and works for every comparable pair, not
    only for edges.
  - Section 3: MINOR (three points, see the revision in the proof file: f must be monotone on strips; one strip of
    width D + 1 when n is a power of 2; letter c for d). The negative control (n weight thresholds cover the edge
    boundary) is correct. The external bound is NOT checked.
- Tests: python3 audits/scripts/audit_nested_cuts_pass1.py (0.2 s). Output:

```
N1, N2, N4: 400 random circuits (n = 4, 5; t = 1, 2, 3), 167 with non-monotone f, no exception
N3 n = 3, K = 1: 20 functions have a nested decomposition = 20 with at most 0 decreases on a chain
N3 n = 3, K = 2: 210 functions have a nested decomposition = 210 with at most 1 decreases on a chain
N3 n = 3, K = 4: 256 functions have a nested decomposition = 256 with at most 3 decreases on a chain
```

  Positive controls: with ascending instead of descending order of the states, and with AND / OR exchanged in the
  recursion, the script fails at once.
- Verdict: second AI audit: no gap found in Sections 1 and 2; three MINOR; Section 3 conditional on an external
  bound not checked. No status changed.
- A later pass should look at: locate the Kardeş paper and check the weight-strip bound (is f monotone there, what
  is the exponent); Fischer's theorem on a published text.
- Side note for row 26c-34b (not an audit): Theorem 4.3 of arXiv 2512.19515v1 as reported by the fetch agent: 'Let C
  in F^m be any (d,t)-well-behaved linear code with generator matrix M in F^(n x m). If 2n < d, then the monotone
  complexity of f_M is at least Omega((d/(n sqrt t))^(sqrt t/(b log m)))'; Definition 4.2: C is (d,t)-well-behaved
  if d(C) > d and d*(C) > t (distance and dual distance). Not yet compared with MONOTONE_MATROID_LARGE_CONTRACTION.
