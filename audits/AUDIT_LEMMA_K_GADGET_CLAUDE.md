# Audit of proofs/LEMMA_K_GADGET_CLAUDE.md

## Pass 1, 2026-12-05 (run 37, checklist item 26c-6b)

Audited blob: 85404ed90f (last commit touching the file: b19b1fd; repository HEAD 37047e9). Scope: the whole file
(66 lines): a research log of the closed item 19 (F120, F121). Interfaces read in THEOREM_REGISTRY.md: R136 (audited
in run 33), R146, R147, R150, R151, R200, R201, R209, R218; Lemma F (R172) is a black box, PENDING AUDIT.

### Findings

- The class. Consistent with R218 and R136 (cells: 4 k_x per variable and one per clause; t = sum 2 k_x). OK.
- Round 927, observation 1: if Q = nu_ind < d, a maximum induced matching misses a group G, and
  nu_ind(Z) = nu_ind(Z - G) <= Q(Z - G) <= Q(Z). OK. Hence, on a deletion-closed class, Lemma K with Lemma F is
  equivalent to C642 (one direction is the induction of R209). OK.
- Round 927, observation 2: cells = 2 t + m, groups have at most two cells, so d >= t + m/2, and nu_ind <= t (R136):
  d - nu >= m/2. OK. The group counts quoted (13 cells: 7 groups, one one-cell group; 26 cells: 14 to 16 groups with
  2 to 6 one-cell groups) are arithmetically consistent (2 g_2 + g_1 = cells).
- Round 928, first item: Q >= d - k => (k-deletion form) a full sub-tensor on d - k groups => (Lemma F) a perfect
  induced matching there => (R147) nu_ind >= d - k; conversely by R147. OK, conditional on Lemma F and R147.
- Round 928, closing note. ERROR (case-level, unregistered, used nowhere): "on acyclic supports Lemma K (hence C642)
  holds trivially for d <= 4 by Lemma F and this census (nu >= d - 1 there)". The census covers tight connected
  supports with two cells per group; the acyclic class of item 18 and the gadget class allow one-cell groups, and
  there nu_ind = d - 2 occurs at d = 4. Counterexamples to "nu >= d - 1": W (+) W; the path (0,0,0), (1,1,0),
  (2,2,1), (3,3,1); 212 labeled supports in all (test T3). For two-cell supports (and with one one-cell group) the
  claim is confirmed exhaustively, also for disconnected supports and for d = 2, 3. In the 212 exceptions Q = nu_ind
  is still true where the auditor could decide it: slice covering number 2 (36 supports), private value in every cell
  (32, by R143, not audited), Q_{F_2} < 3 by complete enumeration (144; other fields not settled) (test T4).
  Annotated in the proof file.
- The author's count "6912 tight connected two-cell supports with nu = 2" at d = 4 is 36 times the 192 labeled
  supports of the auditor's enumeration of run 34 (different labeling convention); both isomorphism types
  (polarized Segre: an 8-cycle; <2,2,2>: two 4-cycles) are cyclic, as stated. OK.
- Round 929, necessary condition: vectors of U vanishing on S form a space of dimension >= r - |S|; it contains a
  vector lambda^T A with at least r - |S| nonzero lambda_i (sum of a reduced echelon basis; valid over F_2), and
  consequence (a) of the acyclic file gives nu_match(F minus the cells of S) >= r - |S|. OK.
  REMARK: for two-cell supports this condition is automatic (paths and even cycles with 2(d - |S|) edges have a
  matching of size >= d - |S|), even with r = d and without acyclicity. So the test r929_rankcert.py is vacuous; the
  conclusion F121 is correct and can be stated as a theorem. Test T2.
- Data of rounds 927, 928 (SAT with conflict budgets; pattern systems of r928_mergedacyc.py): NOT reproduced.

### Tests

T2. `python3 audits/scripts/audit_lemma_k_acyclic_gadget.py hall`
    Output: `hall: nu_match(F - S) >= d - |S| for every S on 4000 random two-cell linear degree-two supports ( 1179 cyclic ), d = 3..7`.
T3. `python3 audits/scripts/audit_lemma_k_acyclic_gadget.py census D` for D = 2, 3, 4 (D = 4: several minutes).
    D = 2: 45 linear, 43 acyclic tight, no support with nu_ind <= d - 2. D = 3: 2260 linear, 2138 acyclic, 2090
    acyclic tight, none with nu_ind <= d - 2. D = 4: `{'linear': 216223, 'acyclic': 197171, 'acyc_tight': 194915}`;
    histogram keys (one-cell groups, connected, d - nu_ind): for 0 or 1 one-cell groups only d - nu_ind in {0, 1}
    (counts 8129, 1824, 77568, 86016; 1925, 1086, 2688, 12912); exceptions with nu_ind = 2, by
    (one-cell groups, connected, nu_ind, slice cover, every cell has a private value):
    (2, False, 2, 4, True) 8; (2, True, 2, 3, False) 96; (3, False, 2, 3, True) 12; (3, True, 2, 3, False) 48;
    (3, True, 2, 3, True) 12; (4, False, 2, 2, True) 12; (4, True, 2, 2, True) 24. Total 212.
T4. `python3 audits/scripts/audit_lemma_k_acyclic_gadget.py census 4 2 exc4.txt` (writes the 144 exceptions settled
    neither by slice cover nor by R143), then `gcc -O2 -o q3 audits/scripts/audit_lemma_k_acyclic_q3.c`,
    `./q3 control` -> `control: Q >= 3 is 1 (expected 1)`; `./q3 exc4.txt` ->
    `supports: 144, with Q_F2 >= 3: 0, with Q_F2 < 3: 144` (33 s).

### Verdict

second AI audit: no gap found in the observations of rounds 927 to 929; one ERROR in the unregistered closing note
of round 928 (small-d base case claimed for a class that contains one-cell groups), annotated; one remark (the
Hall-type condition of round 929 is automatic for two-cell supports). No registry row is affected.
A later pass should look at: Q over fields other than F_2 for the 144 exceptional d = 4 supports (2 or 3 one-cell
groups, a cell without private value); SAT data never reproduced.
