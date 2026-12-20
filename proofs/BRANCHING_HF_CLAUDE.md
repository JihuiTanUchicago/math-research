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

## Auditor revision (2026-12-20, second AI audit, run 309, pass 2)

No original text changed. One finding on the hypotheses (U) and (B) of Section 2, and a weaker pair that suffices
(details, witness and commands: audits/AUDIT_BRANCHING_HF_CLAUDE.md, Pass 2; script
audits/scripts/audit_branching_parity_pass2.py, mode hyp).

Finding. (U) and (B) as stated are incompatible with the conjecture Q = nu_ind on tight supports of degree two
(papers/subrank_complexity.tex, Section "Order three"; it follows from Lemma K by Theorem condK). Reason: nu_ind does
not satisfy (U), (B). Write conf(y) = (y y y)(-y -y -y) (26 cells, t = 12, nu_ind = 11) and take, with occurrences
numbered in the order written,

    phi_B = (-x y y)(-x -y -y)(-x z z)(-x -z -z)(x u u)(x -u -u)(x w w)(x -w -w)     (104 cells, t = 48),
    phi_U = (-x y y)(-x -y -y)(-x z z)(-x -z -z)(x x x)                               (65 cells, t = 30).

Both are unsatisfiable, phi_B has no unit clause, phi_U has (x x x) and not (-x -x -x). The restrictions are
phi_B|x=1 = conf(y) conf(z), phi_B|x=0 = conf(u) conf(w), phi_U|x=1 = conf(y) conf(z): two conflict gadgets on disjoint
values, t = 24, nu_ind = 22 (nu_ind is additive over supports with disjoint values). But nu_ind(phi_B) = 47 = t - 1
and nu_ind(phi_U) = 29 = t - 1: an induced matching of that size takes on C_x a set with one cell less than an
alternating class, which is the odd class near some attachments and the even class near the others (two runs of two
unchosen cells), so one defect on C_x serves two "conflicts" at once. Hence

    Q(T_phi_B) >= 47 > 46 = nu_ind(phi_B|x=b) + t(phi_B) - t(phi_B|x=b)   for both b,
    Q(T_phi_U) >= 29 > 28 = nu_ind(phi_U|x=1) + t(phi_U) - t(phi_U|x=1).

So (B) at phi_B, or (U) at phi_U, forces Q(T_conf (+) T_conf) >= 23 = nu_ind + 1 on a 52-cell tight support of degree
two; with (C) (applied to conf(y) conf(z)) it forces Q = 23 exactly. Consequences: (i) if Q = nu_ind holds on tight
supports of degree two (in particular if Lemma K holds), then (U) and (B) are false; (ii) if (U) or (B), and (C), hold,
then Q = nu_ind and Lemma K are false. The two routes to NP-hardness (Lemma K; (U), (B), (C)) exclude each other as
stated. The Proposition (R222) is a conditional statement and stays correct. The restriction of (U), (B) to
unsatisfiable phi (remark 2 of the run 51 revision) does not help: phi_B, phi_U are unsatisfiable.

Weaker hypotheses that suffice (auditor's proposal; implied by (U), (B); compatible with Q = nu_ind, where they
reduce to (H_F) itself):
(U*) If phi is unsatisfiable, contains the unit clause (l l l) on x and not the opposite one, and
     Q(T_{phi|x=l}) <= t(phi|x=l) - 1, then Q(T_phi) <= t(phi) - 1.
(B*) If phi is unsatisfiable, has no unit clause on x, and Q(T_{phi|x=b}) <= t(phi|x=b) - 1 for b = 0, 1, then
     Q(T_phi) <= t(phi) - 1.
The proof of the Proposition goes through word for word with (U*), (B*), (C): the induction hypothesis is exactly the
premise. Equivalently one may replace the right-hand sides of (U), (B) by their maximum with t(phi) - 1. In this form
the sentence of Section 4 (b), "the DPLL decomposition does not localise the difficulty", is sharp: any proof of (B*)
must use the deficiency t - Q only through "at least 1", since deficiencies are not monotone under restriction
(deficiency 1 for phi_B, 2 for both restrictions, at the level of nu_ind).

Also checked in this pass (no finding): Appendix A of papers/subrank_complexity.tex (blob 5aa5dd0c88) against the
multiset wording of Section 1, line by line; a builder written from the appendix alone, with the colouring of Lemma A1
as written and the labels of Lemma A2 as exact linear forms (the five shapes of the proof are the only ones that
occur, all labels pairwise distinct), on 66 multiset formulas with exact nu_ind.
Verdict: second AI audit: no gap found in R221 and in the Proposition R222; hypotheses (U), (B) of C947 conflict with
the conjecture Q = nu_ind (weaker forms (U*), (B*) proposed).
