# Audit of proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md

## Pass 1: 2026-12-06 (run 61)

Audited: blob 83a5c2e764 (commit 4ff087a = HEAD), before the auditor revision. Scope: whole file (Sections 1 to 5,
rounds 1117 to 1120: halving reduction, R255, literature paragraph, dichotomy lemma, Lemma S, Lemma T, F143, F144), read
line by line. Not audited: the Lean formalisation in pequalnp; the cited papers (Alon-Boppana, Fischer, Amano-Maruoka,
Jukna, arXiv 2612.00464), which the auditor could not read; hence nothing is said here about novelty.

### Findings

- Section 1 (halving reduction): OK. Rederived without the text: B monotone (first NOT gate); C = f_1 on {B = 1},
  C = f_0 on {B = 0}; Case A: x >= h gives B(x) = 1, no cross pairs and h k-free give CLIQUE(x) = clique inside V \ S
  (needs k >= 2); Case B: the two sub-cases of a non-k-free graph. The dichotomy is exhaustive. Iteration: one extra
  gate per step, ceil(v/2) cut to floor(v/2), iterated floors = floor(m/2^T). Because the claim is far stronger than
  the bounds the file quotes from the literature, the auditor looked specifically for a hidden use of the circuit
  structure (fan-out of NOT gates, later NOT gates after restriction, the size of f_1 AND B): none found.
- Section 2 (R255): OK given Alon-Boppana in the quoted range. MINOR: with k = (log m)^3 the condition
  k <= (m'/log m')^(2/3)/4 gives log2 m' = 4.5 log2 log2 m + log2 log2 log2 m + O(1) (numerically the excess over
  4.5 log2 log2 m grows from 7.7 to 9.0 for log2 m from 16 to 4096), so "- O(1)" is "- log2 log2 log2 m - O(1)".
  The second statement (k = m^(2 eps/3)) is OK.
- Section 3: the re-derivation is OK; the factor computation min((m-s)^2, s^2)/2 is OK. Literature: not audited.
- Section 4 (general dichotomy lemma): OK (B(h, y) >= B(h, 0) by monotonicity; both parts of D checked). The 'Edge
  splits' paragraph is a heuristic and is corrected by the last paragraph of Section 5; no theorem depends on it.
- Section 5, Lemma S: OK (both directions; uses edge-disjointness to get (h u y) n G1 = h). Lemma T (a), (b): OK
  (k >= 2 in (b)). Consequence (u_{j+1} <= (u_j + 1)/2, so u_t <= m/2^t + 1): OK under its hypothesis. The sentence on
  graded families is unproved (noted in the proof file).

### Tests

    python3 audits/scripts/audit_r1114_r1120_formula_negation.py halve
      (v,k,|S|) = (5,3,2): caseA 20, caseB 180, failures 0; (6,3,3): 51 / 149 / 0; (6,4,3): 51 / 149 / 0; (5,2,2): 0 / 200 / 0
      (random monotone B, f_0 and f_1 arbitrary off their forced regions, random choice of h; independent of
      experiments/s33/r1117_halving.py, which was read but not reused)
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py lemS     # 238 random edge-disjoint pairs, agreement 238, separated 94
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py params   # the log log log term

### Verdict

Second AI audit: no gap found (R255 conditional on the cited Alon-Boppana theorem); one MINOR (lower-order term).

### For a later pass

R255 is short and its consequence is strong ((1/2) log2 n - O(log log n) NOT gates for Clique, against (1/6) log log m
quoted from the literature). Two AI passes of the same family agree on the argument. [Run 61, after the owner's reply: the owner does not want
referrals to a human expert; gaps are to be repaired directly by the auditor. What remains unverified is the literature
status only: the cited papers could not be read.] A circuit-level test (actual small circuits with NOT gates,
not only the function-level case analysis) would be a different angle.

## Pass 2: 2026-12-06 (run 62)

Audited: blob 149c3421e1 (commit 171f530, round 1126), Sections 6 to 11 (rounds 1121 to 1126: Lemma D, R256, Lemma E,
Lemma D', Lemma E', R257, Lemma D0, R258, Lemma F, R259, R260, Lemmas G, H, F145, F146), read line by line. Sections 1
to 5 were not re-read (Pass 1). Not audited: the cited papers (Alon-Boppana, Fischer, Cavalar-Kumar-Rossman,
Raz-Wigderson, Raz-McKenzie, Goos-Pitassi, Pitassi-Robere, the CCC 2025 lifting paper, Rossman), which the auditor
could not read; membership of the cited hard functions in NP or P; novelty; experiments/s33/r1121_blocks.py and
r1122_dense.py were not re-run (their outputs are data, no step of a proof rests on them).

### Findings by statement

- Definition of block family, consequences of (L), (T): OK (an edge of H lies in a unique block by (L); a clique with
  >= 3 vertices lies in the block of any of its edges by (T); inherited by subfamilies).
- Lemma D: OK. Rederived: C(x) = C_{not B(x)}(x); case A needs H_{F1}, H_{F2} edge-disjoint (true by (L) for a
  partition F1, F2) so that (h u y) n H_{F1} = h; case B checked in both sub-cases; size + 1 only in case B; NOT count
  T - 1. The hypothesis "pairs outside H_F fixed to 0" is used only as "C computes y -> CLIQUE_k(y) on y <= H_F", which
  is what case A returns (there the pairs of H_{F1} are fixed to h, not to 0), so the induction is sound.
- Theorem R256: OK (floor/ceil halves keep >= floor(N/2^T) >= 1 blocks; a circuit with fewer than T NOT gates becomes
  monotone earlier; final restriction to one block; k <= R).
- Lemma E: OK. A violation of (T) in a family satisfying (L) is three distinct blocks with u in Q1 n Q3, v in Q1 n Q2,
  w in Q2 n Q3 (two edges of a triangle in one block force the third into it): matches the count. Arithmetic checked.
  MINOR 1 (floor of N0; covered by slack, see the proof file).
- Corollary of Section 6: OK. MINOR 2 (exponent 5 where 9/2 suffices: 13.5 instead of 15).
- Limit paragraph (GQ(q, q^2): m ~ q^4 points, N ~ q^5 lines of size q + 1, no triangles): OK as a remark.
- Lemma D': OK ((K) is applied to the whole family; the block Q lies in F because the edges of the clique are edges of
  H_F and by (L) lie in no other block).
- Lemma E': OK. (i) expectation <= N0^2 R^4/(4 m^2) <= N0/8; (ii) the exponent bookkeeping
  N0^(a0+1) m^(a0+1) (R/m)^(3 a0) = N0 m (N0 R^3/m^2)^a0 <= m^3 (2R)^(-a0) <= 1/m uses R^a0 >= m^4; (iii) uses
  (j - 1) log R >= 2 log m; probabilities of the form P(a fixed points in a uniform R-set) <= (R/m)^a and independence
  across distinct indices are correct. Claim (K): both cases checked; in the case a >= a0 the blocks Q_i are distinct
  and different from Q by (L) in F; in the case a < a0 the greedy count (j - 1) + C(j - 1, 2)(a0 - 2) < k is implied by
  the hypothesis, and three chosen points never lie in one block, so the C(j,2) blocks are distinct. The note that (ii),
  (iii) are counted on the original independent blocks is the right order of quantifiers. MINOR 1 (floor).
- Corollary R257: OK. Checked numerically (mode arith): for log2 m in {64, ..., 65536} the smallest R in the
  Alon-Boppana range, a0 and the needed j = ceil(2 log m/log R) + 1 satisfy j + C(j,2) a0 <= k with a wide margin; the
  NOT-gate loss (4 log2 R + 3)/log2 log2 m decreases from 23.9 to 20.5, consistent with 18 + O(log log log m/log log m).
  MINOR 3 (last line: (1 - 2 eps) log2 n with R = m^eps).
- Lemma D0: OK (g(0) = 0 or trivial: MINOR 5). Theorem R258 (a): OK conditional on CKR. (b): withdrawn by its own
  proof; the author's correction (Lemma E' needs k >= C (log m/log R)^3) is right. MINOR 4 (statement left standing).
- Lemma F and "Consequence": OK (r 2^r superpolynomial in n iff r = omega(log n)).
- Lemma D0 depth and formula form: OK (depth + 1 per case-B step, so mdepth(g) <= depth + T; in a formula the
  sub-formula B is removed from C_1 and reused once). R259: OK conditional on Raz-Wigderson
  (floor(log2 N) >= log2 n - 2 log2 r). R260 (a), (b), (c): OK conditional on the three cited bounds.
- Lemma G: OK (B contains no NOT gate, so case B does not create NOT gates; exactly one NOT gate disappears per step).
- Lemma H and F146: GAP in the wording, repaired in restricted form. The text reads Lemma G as an equivalence between
  the target for OR_N o g and the target for g. Only one direction is proved. Repair: Lemma H' in the Auditor revision
  of the proof file (at Fischer's exact count t_n = ceil(log2(n+1)), t_n - floor(log2 N) >= ceil(log2(r+1)), so the
  bound from Lemma G is at most poly(L(g)) and the targets are equivalent). The negative conclusion of F146 (the method
  does not make the target easier) stands; "the residual NOT gates are equivalent to general lower bounds" is proved
  only for c <= 0 in "log2(n+1) - c".

### Tests

    python3 audits/scripts/audit_r1121_r1126_blocks_orcomp.py lemD
      two blocks sharing a point, k=3:     case A 79, case B 321, failures 0
      three blocks, (T) holds, k=3:        16 / 44 / 0
      K4 blocks sharing a point, k=3:      0 / 6 / 0
      NEGATIVE CONTROL triangle of blocks: 5 / 55 / 2 failures (the hypothesis (T) is needed, as it must be)
    python3 audits/scripts/audit_r1121_r1126_blocks_orcomp.py circ
      explicit circuits with NOT gates for OR_N o g (g in {AND2, MAJ3, THR2of4, x}), 150 per parameter set, 8 sets,
      NOT gates 1 to 5 (introduced by u = (u AND w) OR (u AND NOT w) and by double negation); the step of Lemma D0 is
      executed on the circuit itself; after every step the circuit computes the OR over the surviving copies, the NOT
      count has dropped by one, at most one gate was added; all 1200 runs pass; both cases occur (AA, AB, BA, BB).
      With more NOT gates than steps this is the situation of Lemma G.
    python3 audits/scripts/audit_r1121_r1126_blocks_orcomp.py famE
      (m, R) = (400,3), (1024,4), (2500,4), (3600,5): N = 146, 251, 952, 848 against the bound 74.1, 128, 488.3, 432;
      (L) and (T) verified directly on the result
    python3 audits/scripts/audit_r1121_r1126_blocks_orcomp.py claimK
      48 random linear families (13 to 25 points): with A = max |N(v) n Q| over v outside Q and J = largest clique with
      all pairs in distinct blocks, the largest clique not inside a block is < (J+1) + C(J+1,2)(A+1) in all 48
      (weak test: the bound is far from tight, e.g. 6 against 45)
    python3 audits/scripts/audit_r1121_r1126_blocks_orcomp.py arith

### Verdict

R256, R257, R258 (a), R259, R260, Lemmas D, D', E, E', D0, F, G: second AI audit: no gap found (conditional on the
cited theorems). Lemma H / F146: second AI audit: gap repaired (restricted form, Lemma H'). Five MINOR.

### For a later pass

The cited bounds are the whole remaining risk: exact statements and ranges of Alon-Boppana, CKR, Goos-Pitassi
(Omega(N/log N) monotone depth, function in NP), Pitassi-Robere, and Fischer's theorem for formulas and depth (R259 and
R260 compare with "Fischer for NC1"; the halving bounds themselves do not use it). Whether
L_{t + log2 N + O(1)}(OR_N o g) <= poly(N, L_t(g)) holds (it would make Lemma H an equivalence below Fischer's count)
is open here.

## Note of run 349 (2026-12-21): circuit-level test of Section 1 (asked for by pass 1)

Done in the pass 2 of the log rounds 1074 to 1122 (audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, run 349):
audits/scripts/audit_routeB_r1117_halving_circuit_pass2.py executes the halving step on 1200 explicit circuits with 1 to
5 NOT gates for CLIQUE(v, k), v = 4 to 7: 3000 steps, 0 failures; three negative controls fail as they must. Section 1
was rederived; Sections 2 to 11 were not reread in run 349. The combination with Alon-Boppana and the literature
status of R255 to R257 remain unverified.
