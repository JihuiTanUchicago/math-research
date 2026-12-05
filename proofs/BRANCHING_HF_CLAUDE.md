# Branching (DPLL) route to (H_F) (queue item 25, rounds 946-955)

Context: (H_F) asks Q_F(T_phi) <= t(phi) - 1 for every unsatisfiable phi (R136 family, companion Appendix A).
F116 excludes closed upper bounds and F126 excludes short-certificate upper bounds, so a proof must follow a refutation
of phi. This file develops the tree-resolution (DPLL) version.

## 1. The multiset family (round 947)

A *multiset 3-clause* is a multiset of three literals; repetition is allowed, so (l), (l1 or l2) are written
(l l l), (l1 l2 l2). Build Z(phi) exactly as in Appendix A of the companion paper: each occurrence of a variable gets its
own attachment on the cycle C_x (length 4 k_x), and the clause cell is joined to the three attachments of its three
occurrences, with clause-edge colours 1, 2, 3. Two occurrences of the same literal in one clause are two different
attachments on C_x. Fact (F): occurrence positions (4j or 4j+1) are pairwise at cycle distance >= 3, so attachments are
distinct vertices, have disjoint pairs of cycle edges, no cycle edge meets two attachments, and no non-attachment vertex
is adjacent to two attachments. Hence:

- Lemma A0 is unchanged (it is about linear degree-two supports).
- Lemma A1 (colouring) is unchanged: it only uses the attachments on one cycle and their prescribed colours.
- Lemma A2 (tightness) is unchanged: the six cycle edges at the three attachments of a clause are distinct by (F),
  different clauses have disjoint edge sets, the label with five positive and one negative term has no cancellation
  (no non-attachment vertex is next to two attachments), and two edges of a cycle of length >= 4 determine their vertex.
- The proof of Theorem R136 (nu_ind <= t with equality iff phi is satisfiable) uses only that distinct occurrences have
  distinct attachments, so it is unchanged.

So for multiset 3-CNF: Z(phi) is a tight linear degree-two support and nu_ind(Z(phi)) = t(phi) iff phi is satisfiable,
nu_ind <= t - 1 otherwise, with t(phi) = sum_x 2 k_x. (Claim C947a, PENDING AUDIT; a written check is the task of the next
review.) Data: 150 random multiset formulas on 1-3 variables with 1-3 clauses (r947_rand.py): all tight; nu_ind - t = 0
on the 147 satisfiable and -1 on the 3 unsatisfiable ones. Hand cases (r947_tight.py): (x x x) and (x y y): 13 cells,
nu_ind = t = 6; (x x x)(-x -x -x): 26 cells, t = 12, nu_ind = 11; two 39-cell cases as expected.

Restriction. For a variable x and b in {0,1}, phi|x=b deletes the clauses satisfied by x = b, deletes the false literals
of x from the other clauses and pads each shortened clause back to size three by repeating one of its remaining literals
(a fixed rule, e.g. the first). It is undefined if some clause consists only of false literals of x. Any fixed padding rule works; t is summed
over the variables still occurring (the empty formula has nu_ind = t = 0). The family is closed under this operation.

## 2. Three inequalities that imply (H_F)

(U) Unit propagation. If phi contains (x x x), then Q(T_phi) <= Q(T_{phi|x=1}) + t(phi) - t(phi|x=1); symmetrically for (-x -x -x).
(B) Branching. If phi contains no unit clause on x, then Q(T_phi) <= max_{b in {0,1}} [ Q(T_{phi|x=b}) + t(phi) - t(phi|x=b) ].
(C) Conflict. If phi contains (x x x) and (-x -x -x), then Q(T_phi) <= t(phi) - 1.

The constants are forced by the satisfiable side: if x = b extends to a satisfying assignment, nu_ind drops by exactly
t(phi) - t(phi|x=b) (Section 1), so (U) and (B) are tight there whenever Q = nu_ind.

Proposition (conditional). (U), (B), (C) over F imply Q_F(T_phi) <= t(phi) - 1 for every unsatisfiable multiset 3-CNF phi,
hence (H_F) and NP-hardness of order-3 subrank over F (R201).
Proof: induction on the number of variables. If phi has a complementary pair of unit clauses, apply (C). Otherwise pick a
variable x. If phi has the unit clause (l l l) on x, phi|x=l is defined, unsatisfiable, and has fewer variables (or is a
formula with a conflict); apply induction and (U). Otherwise both restrictions are defined and unsatisfiable; apply
induction to both and (B). On one variable, an unsatisfiable formula contains both unit clauses (every non-unit clause on
one variable is a tautology), so (C) applies.

The induction follows a tree-like resolution refutation, so it is consistent with F126: no short certificate is produced.

## 3. Remarks on proving the inequalities

- Gluing via R220 (Q(B + C) <= Q(B) + sr(C)) applied to the cells of C_x and its clause cells only gives
  Q(T_phi) <= Q(rest) + 2 k_x + 1 for (C), i.e. t + 1, not t - 1: as F126 predicts, the max in (B) and a genuinely
  non-additive argument for (C) are needed.
- (C) is the base case and is local: the conflict lives on C_x and the two unit clause cells. Its smallest instance is
  (x x x)(-x -x -x) alone: 26 cells, t = 12, nu_ind = 11; (C) says Q <= 11 there.
- Exact tests: Q >= nu_ind + 1 is out of reach of conflict-budgeted SAT already at 13 cells (r947_xxx.txt). Tests of (U),
  (B), (C) must use structure (e.g. symmetry of the cycle, or a reduced model with the tightness torus) rather than the
  plain restriction model.

Independent review of R221 (round 948, proofs/REVIEW_R221_AGENT.md): correct, wording fixes applied above; 821 further
formulas (1-4 variables, up to 7 clauses, tautologies included) with an independent builder: nu_ind = t on all 781
satisfiable and t - 1 on all 40 unsatisfiable formulas, all tight, linear, degree two.

## 4. Round 948: what (C) requires, and the computational limit

(a) The smallest open instance of (H_F) is now the 26-cell conflict gadget (x x x)(-x -x -x) (t = 12, nu_ind = 11),
instead of the 104-cell 8-clause formula of OPEN_PROBLEMS (H_F).

(b) (C) does not reduce to the bare conflict gadget. If phi = (x x x)(-x -x -x) and rho with rho not containing x, then
T_phi = T_conf (+) T_rho (disjoint values), and (C) says Q(T_conf (+) T_rho) <= 11 + t(rho). For satisfiable rho
(Q(T_rho) >= t(rho)) this is an additivity statement Q(T_conf (+) R) <= Q(T_conf) + Q(R) with R ranging over the family.
Subadditivity of subrank fails in general (R138: Q(W (+) A) = Q(W) + Q(A) + 1), and the general tool R220 gives only
Q(T_conf (+) R) <= Q(R) + sr(T_conf) = Q(R) + 13: tight supports are antichains (order each coordinate by the injective
labels; a + b + c = 0 forbids two cells comparable in all coordinates), so sr = slice cover = n - mu = 13 by Sawin-Tao.
So (C) is at least as hard as an additivity statement for the conflict gadget against the whole family, of the same type
as (H_F); the DPLL decomposition does not localise the difficulty. The same remark applies to (U) and (B), whose
right-hand sides contain Q of an arbitrary formula.

(c) Exact methods. Satisfiable 13-cell gadgets with first dimension t + 1 are settled by Lemma F (Q = d forces a perfect
induced matching, so Q <= t), not by SAT. The plain restriction SAT model with strict lex order on the rows of A
(breaking the S_r symmetry, r948_symsat.py) still does not decide Q >= 7 on the 13-cell gadget (x x x) in 250 s, so the
26-cell question Q >= 12 is far out of reach of SAT; slice deletions plus Lemma F give only the slice cover bound 13.

## Auditor revision (2026-12-05, second AI audit, run 51)

No statement changed. Two remarks on Section 2 (details and tests in audits/AUDIT_BRANCHING_HF_CLAUDE.md):
1. (U) should be read as "if phi contains (x x x) and not (-x -x -x)": otherwise phi|x=1 is undefined. The proof of
   the Proposition applies (U) only after the conflict case, so it is not affected.
2. The proof uses (U) and (B) only for unsatisfiable phi; it is enough to assume them there. As stated (for all phi)
   they would, with (C), also give Q(T_phi) <= t(phi) for satisfiable phi, which (H_F) does not require.
The induction was executed for every choice of the variable on 300 random unsatisfiable multiset formulas, and
R221 was checked by an independent builder and an exact search on 130 multiset formulas
(audits/scripts/audit_branching_parity.py). The slice cover number 13 of the conflict gadget (Section 4 (b)) is
confirmed. Verdict: second AI audit: no gap found.
