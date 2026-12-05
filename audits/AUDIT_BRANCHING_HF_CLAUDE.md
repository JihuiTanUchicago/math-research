# Second AI audit of proofs/BRANCHING_HF_CLAUDE.md (R221, R222, F127)

## Pass 1: 2026-12-05 (recurring audit session, run 51, checklist item 26c-17b)

Audited file: proofs/BRANCHING_HF_CLAUDE.md, blob fca3ebc9bd before the auditor revision (last commit touching it:
321cdcf; HEAD dda46b2). Scope: the whole file (88 lines), read line by line. Taken from earlier audits: R136
(item 26b, proofs/NU_IND_NP_HARD_CLAUDE.md, whose text I reread for the multiset case), R220 (item 26c-14),
Lemma F (items 30a onward, Appendix B of papers/subrank_complexity.tex). Not read: Appendix A of papers/subrank_complexity.tex (the file says it is the same
construction as R136; I checked the multiset claim against the standalone proof of R136, not against the appendix),
proofs/REVIEW_R221_AGENT.md was read after my own check and agrees with it.

### Findings

**Section 1 (R221, multiset family).**
- Fact (F). OK. Positions 4j + e and 4j' + e' (e, e' in {0, 1}, j != j') differ by at least 3 and by at most
  4 k_x - 3, so the cycle distance is >= 3; hence attachments are distinct, non-adjacent and have no common
  neighbour. This does not depend on which clause an occurrence belongs to.
- Lemma 0 / A0, Lemma 1 / A1: OK (statements about one support, resp. one cycle).
- Lemma 2 / A2 for multiset clauses. OK. The only place where the proof of R136 says "different cycles" is the
  distinctness of the six edges g_i, h_i of a clause; (F) gives it. The private label next to g_1 has the mixed
  shape with six distinct edges because its second edge h is at no attachment (no vertex is adjacent to two
  attachments). Tested: the label assertions and a generic tightness test pass on 130 multiset formulas.
- The count nu_ind <= t and the equality case. OK. The proof of R136 uses the bound "a run of g >= 2 vertices
  outside S contains at most ceil(g/3) attachments" (from (F)) and that the three attachments charged by a clause
  cell of S are distinct vertices, each charged by one clause. A clause (x x x) in S charges three attachments of
  the same cycle; the sum over cycles is unchanged. In the equality case "an attachment is in S iff its occurrence
  is false" holds occurrence by occurrence.
- Restriction. OK: the result is again a multiset 3-CNF; it is undefined exactly when phi contains the unit
  clause on the false literal of x.

**Section 2 (R222, conditional Proposition).** OK, with two MINOR remarks.
- Arithmetic of the induction: with Q(T_{phi|x=b}) <= t(phi|x=b) - 1 the right-hand sides of (U) and (B) are
  t(phi) - 1. OK.
- The case distinction is complete: if phi has no complementary pair of unit clauses and x is ANY variable, then
  either one unit clause (l l l) on x exists and phi|x=l is defined (the opposite unit clause is absent), or none
  exists and both restrictions are defined. A restriction of an unsatisfiable formula is unsatisfiable, hence
  nonempty, and has fewer variables. The base case is right (a non-unit clause on one variable contains x and -x)
  and is in fact never reached separately: an unsatisfiable formula on one variable has the conflict.
  Executed for every choice of x on 300 random unsatisfiable multiset formulas (script, mode dpll).
- MINOR 1. (U) as stated ("if phi contains (x x x), then Q(T_phi) <= Q(T_{phi|x=1}) + ...") refers to an
  undefined formula when phi also contains (-x -x -x). The proof applies (U) only after the conflict case, so
  nothing breaks; the statement should read "contains (x x x) and not (-x -x -x)".
- MINOR 2. The proof uses (U) and (B) only for unsatisfiable phi (all restrictions met in the induction are
  unsatisfiable). As stated, for all phi, they are stronger than needed: together with (C) they would also give
  Q(T_phi) <= t(phi) for every satisfiable phi (same induction, with <= t' on a satisfiable branch), that is
  Q = nu_ind = t on the satisfiable side, which (H_F) does not ask for.
- "The constants are forced by the satisfiable side": OK (nu_ind = t on both sides of a satisfiable restriction).

**Section 3 (remarks).** Not claims. The first bullet ("gluing via R220 gives Q(rest) + 2 k_x + 1, i.e. t + 1")
is verified only for the bare conflict gadget (slice cover 13 = t + 1, see below); for a general phi the cells
of C_x "and its clause cells" are not specified precisely enough to check a formula, and nothing depends on it.

**Section 4.**
- (b) T_phi = T_conf (+) T_rho: OK (no common variable, so no common cycle and no common value).
  "(C) says Q <= 11 + t(rho)": OK (t = 12 + t(rho)).
  Antichain: OK. If u_f are injective labels with zero sums on cells and two cells satisfy u_f(a_f) <= u_f(a'_f)
  for f = 1, 2, 3, then both sums are zero, so all three are equalities and the cells coincide.
  sr(T_conf) = slice cover = n - mu = 13: the cover number is confirmed (maximum matching 13 of the 26-cell graph,
  and a direct minimum cover search: 13). That an antichain support has slice rank equal to its cover number is the
  cited theorem of Sawin and Tao, not reproved here.
- (c) "Q = d forces a perfect induced matching (Lemma F), so Q <= t on a 13-cell gadget with first dimension
  t + 1": OK as an application of Lemma F (t + 1 = 7 > nu_ind = 6). The dimensions [7, 7, 10] depend on the
  colouring; with 15 edges the three dimensions always sum to 39 - 15 = 24.
- The SAT statements (r947_xxx.txt, r948_symsat.py) are records of timeouts, not reproduced.

No GAP, no ERROR. Two MINOR remarks, recorded in an "Auditor revision" section of the proof file (no statement
changed).

### Tests (standard library; builder of run 33 with the distinct-variable assertion removed)

    $ python3 audits/scripts/audit_branching_parity.py r221 51 120
    r221: 130 multiset formulas; all linear, degree 2, Lemma 0 = definition, Lemma 2 labels,
          generically tight; {('sat', 'nu-t', 0): 119, ('unsat', 'nu-t', -1): 11}
    time 8.6s
    $ python3 audits/scripts/audit_branching_parity.py dpll 51 300
    dpll: 300 unsatisfiable multiset formulas (of 1723 random); induction steps used: {'U': 668, 'C': 1472, 'B': 504}
          restrict((x x x)(-x -x -x), x = 1) is undefined: (U) as stated needs "no (-x -x -x)"
    $ python3 audits/scripts/audit_branching_parity.py conflict      (output in AUDIT_PARITY_BOUND_CLAUDE.md)

The 130 formulas are 10 hand cases (among them (x x x), (x y y), (x x x)(-x -x -x), tautologies, the four sign
patterns on two variables padded) and 120 random multiset formulas on 1 to 3 variables with 1 to 4 clauses.
nu_ind is computed by exact search from the definition (no SAT solver): never above t, equal to t exactly on the
satisfiable ones, equal to t - 1 on the 11 unsatisfiable ones.

Not run: r947_rand.py, r947_tight.py, r947_branch.py, r948_symsat.py (pysat is not installed here). The counts
"147 satisfiable, 3 unsatisfiable of 150" and "781 / 40 of 821" are therefore not reproduced; my own sample gives
the same pattern.

### Verdict

second AI audit: no gap found (R221; R222 is a conditional statement whose hypotheses (U), (B), (C) are open).

### For a later pass

- Appendix A of papers/subrank_complexity.tex against the standalone proof of R136 and the multiset wording.
- (U), (B), (C) themselves have no proof and no exact test; the smallest instance of (C) is the 26-cell gadget.
