# Branching (DPLL) route to (H_F) (queue item 25, rounds 946-955)

Context: (H_F) asks Q_F(T_phi) <= t(phi) - 1 for every unsatisfiable phi (R136 family, companion Appendix A).
F116 excludes closed upper bounds and F126 excludes short-certificate upper bounds, so a proof must follow a refutation
of phi. This file develops the tree-resolution (DPLL) version.

## 1. The multiset family (round 947)

A *multiset 3-clause* is a multiset of three literals; repetition is allowed, so (l), (l1 or l2) are written
(l l l), (l1 l2 l2). Build Z(phi) exactly as in Appendix A of the companion paper: each occurrence of a variable gets its
own attachment on the cycle C_x (length 4 k_x), and the clause cell is joined to the three attachments of its three
occurrences, with clause-edge colours 1, 2, 3. Two occurrences of the same literal in one clause are two different
attachments on C_x (distance >= 3), so:

- Lemma A0 is unchanged (it is about linear degree-two supports).
- Lemma A1 (colouring) is unchanged: it only uses the attachments on one cycle and their prescribed colours.
- Lemma A2 (tightness) is unchanged: the six cycle edges at the three attachments of a clause are still distinct, and the
  distinctness of the label forms used only that two edges of a cycle of length >= 4 determine their common vertex.
- The proof of Theorem R136 (nu_ind <= t with equality iff phi is satisfiable) uses only that distinct occurrences have
  distinct attachments, so it is unchanged.

So for multiset 3-CNF: Z(phi) is a tight linear degree-two support and nu_ind(Z(phi)) = t(phi) iff phi is satisfiable,
nu_ind <= t - 1 otherwise, with t(phi) = sum_x 2 k_x. (Claim C947a, PENDING AUDIT; a written check is the task of the next
review.) Data: 150 random multiset formulas on 1-3 variables with 1-3 clauses (r947_rand.py): all tight; nu_ind - t = 0
on the 147 satisfiable and -1 on the 3 unsatisfiable ones. Hand cases (r947_tight.py): (x x x) and (x y y): 13 cells,
nu_ind = t = 6; (x x x)(-x -x -x): 26 cells, t = 12, nu_ind = 11; two 39-cell cases as expected.

Restriction. For a variable x and b in {0,1}, phi|x=b deletes the clauses satisfied by x = b, deletes the false literals
of x from the other clauses and pads each shortened clause back to size three by repeating one of its remaining literals
(a fixed rule, e.g. the first). It is undefined if some clause consists only of false literals of x. The family is closed
under this operation.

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
