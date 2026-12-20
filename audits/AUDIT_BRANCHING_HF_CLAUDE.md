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

## Pass 2: 2026-12-20 (recurring audit session, run 309, checklist item 26c-17b)

Audited file: proofs/BRANCHING_HF_CLAUDE.md, blob afdea498c2 before this pass's auditor revision (last commit
touching it: ae2709a). Also read: Appendix A and Section "Order three" of papers/subrank_complexity.tex (blob
5aa5dd0c88), the item left by pass 1. Angle of this pass: (1) the appendix against the multiset wording, with a
builder written from the appendix alone; (2) test the open hypotheses (U), (B), (C) against the conjecture
Q = nu_ind by putting nu_ind in place of Q. Not reread: Section 4 (c) (records of SAT timeouts), REVIEW_R221_AGENT.md.

### Findings

**Section 1 against Appendix A.** OK. The appendix uses "three distinct variables" in exactly two places:
- Lemma A2, "these six edges are distinct and the dependent edges are well defined". For multiset clauses the six
  edges are distinct because the attachments of one clause are distinct vertices with disjoint edge pairs (Fact (F));
  the right-hand side of x_{g_1} consists of edges at attachments other than g_1, none of them dependent (each
  attachment belongs to one clause, the dependent edge of a clause is at its own first attachment). Checked.
- Proof of the theorem, "a clause cell in S has its three attachments outside S, each not surrounded": needs three
  distinct attachments, each charged by one clause. True occurrence by occurrence.
  Everything else (Lemma A0, Lemma A1, the run count ceil(g/3) <= g - 1, the satisfiable direction) is about one
  cycle or one support. I rechecked the arithmetic: sum (g_i - 1) = 4 k_x - 2 s_x = 2 d_x; 3 m_S <= sum 2 d_x;
  |S| <= t - (1/3) sum d_x; equality forces d_x = 0, then m_S = 0.
- Label shapes of Lemma A2: the private label next to a dependent edge g_1 is (h_1 + g_2 + h_2 + g_3 + h_3) - x_h with
  h not at an attachment (no vertex is adjacent to two attachments), so there is no cancellation and h is free. OK.
  The exact test below finds exactly the five shapes of the proof and no two equal labels.

**Section 2, Proposition (R222).** OK as a conditional statement (pass 1). New finding on its hypotheses:

FINDING (classified ERROR-level for the hypotheses as a research target, not for any proved statement):
(U) and (B) are incompatible with Q = nu_ind on tight supports of degree two, the conjecture of
papers/subrank_complexity.tex (and the conclusion of Theorem condK under Lemma K).
Formulas (occurrences numbered in the order written; conf(y) = (y y y)(-y -y -y)):
    phi_B = (-x y y)(-x -y -y)(-x z z)(-x -z -z)(x u u)(x -u -u)(x w w)(x -w -w), 104 cells, t = 48,
    phi_U = (-x y y)(-x -y -y)(-x z z)(-x -z -z)(x x x),                           65 cells, t = 30.
Both unsatisfiable. phi_B|x=1 = conf(y) conf(z), phi_B|x=0 = conf(u) conf(w), phi_U|x=1 = conf(y) conf(z), each with
t = 24 and nu_ind = 22 (nu_ind(conf) = 11 by exact search; additive for supports with disjoint values: a cell of one
part lies in the box of S iff it lies in the box of the part of S in its own support).
Induced matchings of size t - 1 exist for phi_B (47) and phi_U (29); verified from the definition (pairwise distinct
coordinates, no other cell in the box). On C_x (32 cells for phi_B) the witness is
{0, 3, 5, 7, 10, 12, ..., 30}: unchosen runs {1, 2} and {8, 9}, odd class between them, even class elsewhere, so the
attachments 4 and 8 of the second and third occurrence of -x are unchosen while the cycle misses only one cell of a
full class. Upper bound t - 1 from R221. So nu_ind(phi_B) = 47, nu_ind(phi_U) = 29, and with Q >= nu_ind:
    (B) at phi_B reads 47 <= Q(T_phi_B) <= max_b Q(T_{phi_B|x=b}) + 24, so Q(T_conf (+) T_conf) >= 23 = nu_ind + 1;
    (U) at phi_U reads 29 <= Q(T_phi_U) <= Q(T_conf (+) T_conf) + 6, the same conclusion.
(C) gives Q(T_conf (+) T_conf) <= 23. Hence: Lemma K (or Q = nu_ind) implies that (U) and (B) are false; (U) or (B)
implies that Q = nu_ind fails on a 52-cell tight support of degree two. Nothing here decides which side is true;
no exact value of Q on these supports is known (Section 4 (c)).
Why pass 1 missed it: its dpll mode executed the induction with the hypotheses taken for granted; it never compared
the right-hand sides with nu_ind.

Repair proposed (recorded in the proof file, "Auditor revision" of run 309; no original text changed): the
implication forms (U*), (B*) ("if the restrictions satisfy Q <= t - 1 then so does phi", for unsatisfiable phi).
They are implied by (U), (B), suffice for the Proposition with the same proof (checked: in each inductive step the
premise is the induction hypothesis; base and conflict cases use (C) only), and are implied by (H_F), hence
compatible with Q = nu_ind. They carry no more information than (H_F) restricted to formulas without a conflict
pair, which agrees with the file's own Section 4 (b).

**Section 2, "The constants are forced by the satisfiable side".** OK (nu_ind = t on both sides).
**Section 4 (b).** Reread; OK as in pass 1. The finding above is a second, quantitative form of its last sentence.

No GAP in R221 or R222. One finding on the open hypotheses (U), (B) of C947.

### Tests (standard library; new builder, written from Appendix A, not from the pass 1 script)

    $ python3 audits/scripts/audit_branching_parity_pass2.py build 309 60        (86 s)
    build: 66 multiset formulas (Appendix A builder, Lemma A1 colouring as written):
      all linear, degree two, exact tightness (zero sums, labels pairwise distinct as linear forms)
      label shapes (positive terms, negative terms) seen: [(0, 2), (0, 5), (1, 0), (4, 0), (5, 1)]
      (satisfiable?, nu_ind - t) -> [(('sat', 0), 63), (('unsat', -1), 3)]
    $ python3 audits/scripts/audit_branching_parity_pass2.py hyp                 (0.2 s)
    conflict gadget: cells 26 t 12 nu_ind 11 (exact search)
    T_conf (+) T_conf: cells 52 t 24 ; the two parts share no value, so nu_ind = 22
    (B) phi = [(-1, 2, 2), (-1, -2, -2), (-1, 3, 3), (-1, -3, -3), (1, 4, 4), (1, -4, -4), (1, 5, 5), (1, -5, -5)]
       unsatisfiable; cells 104 t 48 ; induced matching of size t - 1 = 47 verified from the definition; positions on C_x: [0, 3, 5, 7, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]
       phi|x=1 = [(2, 2, 2), (-2, -2, -2), (3, 3, 3), (-3, -3, -3)] : t = 24, nu_ind = 22
       phi|x=0 = [(4, 4, 4), (-4, -4, -4), (5, 5, 5), (-5, -5, -5)] : t = 24, nu_ind = 22
       right-hand side of (B) with nu_ind in place of Q: 46  <  47 <= nu_ind(phi) <= Q(T_phi)
    (U) phi = [(-1, 2, 2), (-1, -2, -2), (-1, 3, 3), (-1, -3, -3), (1, 1, 1)]
       unsatisfiable; cells 65 t 30 ; induced matching of size t - 1 = 29 verified from the definition; positions on C_x: [0, 3, 5, 7, 10, 12, 14, 16, 18, 20, 22, 24, 26]
       phi|x=1 = [(2, 2, 2), (-2, -2, -2), (3, 3, 3), (-3, -3, -3)] : t = 24, nu_ind = 22
       right-hand side of (U) with nu_ind in place of Q: 28  <  29 <= nu_ind(phi) <= Q(T_phi)

Scope of the tests: nu_ind of the 26-cell gadget and of the 66 formulas is by exact search from the definition; the
values 47 and 29 are a verified witness plus the upper bound of R221 (not an exhaustive search on 104 or 65 cells).
A first version of mode hyp was killed (non-terminating loop in my own witness generator); fixed before the run above.

### Verdict

second AI audit: no gap found (R221; conditional Proposition R222). Hypotheses (U), (B) of C947 conflict with the
conjecture Q = nu_ind; weaker forms (U*), (B*) proposed.

### For a later pass

- Is there a smaller pair (phi, x) with deficiency t - nu_ind smaller than both restrictions' (fewer than 65 cells)?
- A human should decide which target to keep: Lemma K (Q = nu_ind) or the quantitative (U), (B). Q(T_conf (+) T_conf)
  in {22, 23} would settle it and is the smallest deciding instance known to me (52 cells; out of reach here).
- Section 4 (c) (SAT records) was never reproduced (no SAT solver in the audit environment).
