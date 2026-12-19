# Item 19: Lemma K on the gadget class of R218 (started round 926)

## The class
Z(phi) for a 3-CNF formula phi with three distinct variables per clause, recoloured as in R218 (Proposition prop:acyclic):
- cells = vertices of the cell graph G(phi): 4k_x cycle vertices per variable x and one vertex per clause;
- coordinate f of a cell = its colour-f edge, or a private value if it has none;
- first-coordinate groups = colour-1 edges (two cells: a cycle edge of colour 1 joins two cycle vertices; a clause edge of
  colour 1 joins a clause vertex to the attachment of its first literal) and private first values (one-cell groups: cycle
  vertices without a colour-1 edge);
- every cell has degree 2 (non-attachment cycle vertices) or 3 (attachments, clause vertices) in G(phi).
For Lemma K we need: if Q(T_Z) < d for some Z obtained from Z(phi) by deleting groups (the induction deletes groups), some
further group deletion keeps Q. So the class to handle is 'Z(phi) minus some first-coordinate groups', still acyclic.

## Plan
1. (927) Small instances: F2 restrictions of size nu_ind and nu_ind + 1 with conflict budgets; how many groups, how many
   one-cell groups, whether Q = nu_ind at all (C642 on the class), and which groups are deletable.
2. (928-930) Look for a local statement: one-cell groups (private first value) are the natural candidates for deletion; if a
   one-cell group's cell x has its other two values shared, x is a single cell e_g (x) b (x) c; test whether deleting a
   one-cell group never lowers Q when Q < d.
3. (931-935) Prove what the data suggest, or record failure.

## Round 927: first data and a structural observation
experiments/s22/r927_gadgetK.py (seed 9270, 400 s, Glucose conflict budget 200000), output r927_gadgetK.txt: 6 gadgets with
3 variables (13 cells: 7 groups, 1 one-cell group, nu = 6; 26 cells: 14-16 groups, 2-6 one-cell groups, nu = 12). The check
Q >= nu + 1 over F2 hit the budget on all 6: exact F2 subrank is out of reach of plain SAT even on the smallest gadgets.
Observations:
- Lemma K is nontrivial only where Q > nu_ind: if Q(T_Z) = nu_ind(Z) < d, deleting a group not used by a maximum induced
  matching keeps both values. So on the gadget class Lemma K (with Lemma F) is equivalent to C642 itself on the class.
- For the 13-cell gadgets d - nu = 1, so Q = nu already follows from Lemma F (no PIM implies Q < d, and Q >= nu). In general a
  group has at most two cells, so d >= cells/2 = t(phi) + m/2 for m clauses, while nu <= t(phi): d - nu >= m/2, and Lemma F
  alone cannot certify Q = nu on gadgets with two or more clauses. (A gadget with d = t(phi) would make Lemma F alone give
  NP-hardness, but such gadgets cannot exist unless P = NP, since PIM is 2-SAT, R146 and F-entry of rounds 675-682.)
- Next (928): the deficiency form R147 (nu >= d - k iff removing some k groups leaves a PIM) suggests the right local target:
  show Q >= d - k implies that some k groups can be removed leaving a full tensor (a 'Lemma K for k deletions at once'),
  on the gadget class; test whether the k removable groups can be taken among the one-cell groups and the clause-edge groups.

## Round 928: decision
- The k-deletion form ('Q >= d - k implies some k groups can be removed leaving a full tensor') is a reformulation: with
  Lemma F and R147 it is equivalent to Q <= nu_ind (C642), i.e. to Lemma K iterated k times; it gives no easier case.
- Codimension-one C642 (near-full Lemma F: Q = d - 1 implies nu = d - 1) is the first open case. The archive's pattern
  route for it is F111 (merged-group zero patterns satisfiable). New test r928_mergedacyc.py (F111's system split by
  acyclicity): d = 4 (240 s, seed 9280): all 6912 tight connected two-cell supports with nu = 2 are cyclic (none acyclic),
  and the pattern system is satisfiable for each; d = 5 (420 s, seed 9281): acyclic supports with nu = 3: 1154, the pattern
  system satisfiable on 932 of them; cyclic 3234, satisfiable on 1689. So acyclicity does not rescue the zero-pattern route
  (F111 extends to the acyclic class).
- Expected value of the remaining item-19 rounds (929-935): (a) near-full C642 needs non-pattern (rank) information that we
  do not know how to use (F111, F119); (b) a non-closed computable upper bound on Q is the missing tool overall (F116), with
  no candidate beyond split determinants, which worked only for matrix multiplication. Both have low probability (< 5% in 7
  rounds). Decision: spend 929-930 on one concrete attempt at (b) for d - nu = 2 on the smallest acyclic supports (a
  Cauchy-Binet certificate that rank B S(Phi) C^T < r on the hyperplanes U of A, using forest rank = term rank to enumerate
  monomials), and close item 19 at round 931 if it fails, moving to a new item chosen by topic checks.
Note: at d = 4 every tight two-cell support with nu_ind = 2 has a cycle in its (b,c)-graph, so on acyclic supports Lemma K
(hence C642) holds trivially for d <= 4 by Lemma F and this census (nu >= d - 1 there); not registered (case-level).
[Auditor note, 2026-12-05, run 37: the parenthesis "nu >= d - 1 there" is correct for supports with at most one one-cell
group (confirmed exhaustively for d = 2, 3, 4, connected or not) but FALSE for the acyclic class as defined in item 18
(groups may have one cell): at d = 4 there are acyclic tight supports with nu_ind = 2, for example W (+) W and the path
(0,0,0), (1,1,0), (2,2,1), (3,3,1). The sentence should read "on acyclic supports with two cells in every group". See the
Auditor revision at the end of this file.]

## Round 929: the rank (Cauchy-Binet) certificate cannot work; item 19 closed
Self-critique (3) of 928: the split-determinant proofs for <2,2,2> and <3,3,3> (R211, R212) work because det of the matrix
pencil restricted to U has a rigid factorisation (Dieudonne's theorem on spaces of singular matrices); F114 records that at
n = 4 the non-singular case has no such rigidity. For degree-two supports the analogous information is the forest rank fact:
rank B S(Phi) C^T <= rank S(Phi) = nu_match(F[supp Phi]). A restriction to <r> needs, for every set S of groups, a vector of
U vanishing on S with at least r - |S| nonzero diagonal entries, so nu_match(F minus the cells of S) >= r - |S|. This is a
condition on ordinary matchings of the forest, blind to inducedness.
Test r929_rankcert.py (r = d - 1 on acyclic tight connected two-cell supports with nu_ind = d - 2, no PIM): d = 5 (seed 9290,
150 s) 795 supports, d = 6 (seed 9291, 200 s) 9803 supports: the Hall-type condition holds on all of them. So rank and
Cauchy-Binet information alone can never refute Q >= d - 1 on these supports; any certificate must use the vanishing of
off-diagonal entries (patterns), and pattern information alone is insufficient too (F111, F120). Recorded as F121; item 19
closed at round 929 (criterion of round 928).

## Auditor revision (2026-12-05, recurring audit session, run 37)

Second AI audit (same model family as the author, not an independent human review). Record:
audits/AUDIT_LEMMA_K_GADGET_CLAUDE.md; scripts audits/scripts/audit_lemma_k_acyclic_gadget.py and
audit_lemma_k_acyclic_q3.c. The original text is unchanged except for the bracketed auditor note in round 928.
The observations of round 927 (Lemma K is equivalent to C642 on a deletion-closed class; d - nu >= m/2 on the
gadgets), the equivalence of round 928 and the necessary condition of round 929 were rechecked: no gap found.

1. ERROR in the closing note of round 928 (case-level, not registered, used nowhere). "On acyclic supports Lemma K
   holds trivially for d <= 4 by Lemma F and this census (nu >= d - 1 there)" is justified only for supports with two
   cells in every group. Exhaustive enumeration of all linear degree-two supports with d = 4 groups of one or two
   cells (216223 labeled supports, 194915 of them acyclic and tight):
   - no one-cell group, or exactly one: nu_ind >= 3 always, connected or not (this confirms and extends the census
     of the note; the same holds for d = 2 and d = 3);
   - two or more one-cell groups: 212 labeled acyclic tight supports have nu_ind = 2 = d - 2. Examples: W (+) W,
     cells (0,0,0), (0,1,1), (2,1,0), (1,2,2), (1,3,3), (3,3,2); the path (0,0,0), (1,1,0), (2,2,1), (3,3,1);
     the connected support (0,0,0), (0,1,1), (1,2,0), (1,3,1), (2,2,2), (3,3,2).
   For these 212 supports Q = nu_ind still holds, but not by Lemma F and the census: 36 have slice covering number 2
   (so Q <= 2 over every field), 32 more have a private value in every cell (R143, PENDING AUDIT, not audited here;
   W (+) W is among them, R142), and for the remaining 144 the auditor verified Q < 3 over F_2 only, by complete
   enumeration of (A, B). Over other fields the 144 supports are not settled by this audit. Since the class of
   Lemma K_acyc and the gadget class Z(phi) both contain one-cell groups, the small-d base case is NOT trivial there.
2. Remark on round 929 (F121). For supports with two cells in every group the Hall-type condition is a one-line
   theorem, not an empirical finding: every b- and c-value lies in at most two cells, so the (b, c)-graph minus the
   cells of S is a disjoint union of paths and even cycles with 2(d - |S|) edges, and a path or even cycle with e
   edges has a matching of size at least e/2; hence nu_match >= d - |S| for every S. This holds with r = d as well
   (and for cyclic supports), so the rank information cannot even refute Q = d, which Lemma F refutes whenever there
   is no perfect induced matching. The conclusion of F121 stands and is strengthened; the runs of r929_rankcert.py
   (795 and 9803 supports) carry no information. (The step "a subspace of dimension k contains a vector with at least
   k nonzero entries" is valid over every field, F_2 included: add the vectors of a reduced echelon basis.)
3. The SAT data of rounds 927 and 928 were not reproduced (no SAT solver in the audit sandbox).

## Auditor note (2026-12-19, recurring audit session, run 298, pass 2)

Second AI audit (same model family as the author, not an independent human review): no gap found, no new finding.
Record: audits/AUDIT_LEMMA_K_GADGET_CLAUDE.md, pass 2. Nothing above was changed. Update of item 1 of the Auditor
revision of 2026-12-05 (the 144 acyclic tight d = 4 supports with nu_ind = 2 that are settled neither by slice cover
nor by R143; "over other fields not settled"):

1. Q < 3 holds for all 144 over F_2, F_3, F_4, F_5 and F_7, by a complete search with a different method than in
   pass 1 (hyperplane U of F^4, three projective points b_k, linear algebra for the c_k, Rado's condition;
   audits/scripts/audit_lemma_k_pass2_fq.c, validated against the pass 1 enumeration on 300 random supports).
2. The 144 supports form 7 classes under permutations of values and the swap of the second and third coordinates.
   For two classes (48 supports), with representatives
   (0,0,0), (0,1,1), (1,0,1), (2,1,2), (3,2,2)   and   (0,0,0), (0,1,1), (1,0,2), (2,1,2), (3,2,0)
   (n2 = n3 = 3), Q < 3 holds over EVERY field: a restriction to <3> has B, C invertible, so the span of the four
   slices would contain three rank-one matrices x_i y_i^T with y_1, y_2, y_3 independent. The spans are
   {[[al, be, 0], [0, al, ga], [0, 0, de]]} and {[[al, 0, be], [0, al, ga], [de, 0, 0]]}; the minor on rows 0, 1 and
   columns 0, 1 is al^2, so al = 0 on rank-one elements, and then be*ga = be*de = 0 (first), be*de = ga*de = 0
   (second): every rank-one element has y in {e_1, e_2} (first) or in {e_0, e_2} (second), two directions only.
3. For the other five classes (96 supports, six cells, dimensions (4, 3, 4) up to the swap) Q < 3 is verified over
   the five fields above only; over other fields, in particular infinite ones, it is OPEN in this audit (no claim of
   the archive depends on it).
4. The term-rank form of the necessary condition of round 929, applied in all three directions (for every direction
   and every set S of values, the remaining cells need a matching of size 3 - |S| in the other two coordinates;
   valid over every field because rank <= term rank), refutes Q >= 3 on none of the 144 supports
   (audits/scripts/audit_lemma_k_pass2_classes.py). So F121 (rank information alone cannot certify Q <= nu_ind)
   extends to supports with one-cell groups, at d = 4, in all three directions.
