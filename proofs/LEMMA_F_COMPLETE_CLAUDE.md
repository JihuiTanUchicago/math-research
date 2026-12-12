# Lemma F: complete proof (consolidated audit package)

Status: PENDING AUDIT. This file collects, in one place and in logical order, the proof of Lemma F written over rounds
692-843 (proofs/SLICE_STRENGTH_FQ_CLAUDE.md, proofs/LEMMA_F_PROOF_CLAUDE.md), with the corrections of the self-audit
(rounds 832-843: gap A1 closed by R204, R205; item G4 by R206). It is meant to be read without the history files.

Round 873: an independent review (proofs/REVIEW_SUBRANK_PAPER_AGENT.md, response in
proofs/REVIEW_SUBRANK_RESPONSE_CLAUDE.md) found one written gap, G873: the assembly for several rank-2 groups needs a
lemma that the rules applying to one rank-2 group select the same cell and give compatible walk requirements. The
corrected text of all lemmas is Appendix B of papers/subrank_complexity.tex, which supersedes this file where they differ.
Queue item 8 (rounds 844-853) builds it section by section; all Sections 0-6 are written in full (rounds 844-847).

Statement. Let Z be a support with d first-coordinate values (groups), every value in at most two cells, two cells
sharing at most one value (linear), and let T_Z be the tensor with support Z and nonzero entries (any field). If Z is
tight and Q(T_Z) = d (T_Z has a full restriction to the unit tensor <d>), then Z has a perfect induced matching (PIM):
one cell per group, pairwise distinct second and third coordinates, and no other cell of Z all of whose three
coordinates are used.

## 0. Reduction to a pattern problem

Setting. Z is a support with every value in at most two cells and two cells sharing at most one value (linear), d groups
(first-coordinate values). T = T_Z. A full restriction is (A, B, C) with (A (x) B (x) C) T = <d>. Write b_v = B e_v,
c_u = C e_u and, for a cell x = (p, v, u), b_x = b_v, c_x = c_u.

0.1 (full restrictions are diagonal). A is invertible (the first flattening of <d> has rank d). Writing
<d> = sum_p (A e_p) (x) M_p with M_p = sum_{x in p} b_x c_x^T, the matrices M_p span the same space as the slices E_ii
of <d> (A invertible), so every M_p is diagonal, and the d x d matrix D whose rows are the diagonals of the M_p is
invertible. Conversely, A = D^{-T}-type choices show that (B, C) with all M_p diagonal and D invertible extend to a full
restriction. So Q(T) = d iff such (B, C) exist.

0.2 (singleton and two-cell groups). Let S_p be the support of diag(M_p); S_p is nonempty (D invertible).
(a) A singleton group {x}: M_p = b_x c_x^T is diagonal of rank 1, so b_x and c_x are nonzero multiples of one e_i; S_p = {i}.
(b) A two-cell group {x, y}, M_p = [b_x b_y][c_x c_y]^T, which has rank |S_p| in {1, 2}.
  |S_p| = 2: rank 2, so [b_x b_y] has rank 2 and its column space equals the column space of M_p, span{e_i : i in S_p};
  likewise for c. So all four vectors lie in span{e_i : i in S_p}. (case 'rank 2')
  |S_p| = {i}: if b_x, b_y are dependent, the column space of M_p (= <e_i>) lies in their span, which has dimension 1, so
  both are multiples of e_i ('type b'); if they are independent, Sylvester's inequality rank M_p >= 2 + rank[c_x c_y] - 2
  gives rank[c_x c_y] <= 1, and the same argument on rows gives c_x, c_y multiples of e_i ('type c'). Zero vectors are
  allowed in both types (a vanishing cell).
This is rule (Z) (case zeroing) of Section 0: the coordinates outside S_p of the vectors named in the case are zero.

0.3 (the other three rules, any field).
(D) For i in S_p, M_p[i, i] = sum_{x in p} b_x[i] c_x[i] != 0, so some cell x of p has b_x[i] c_x[i] != 0.
(O) For k != l, 0 = M_p[k, l] = b_x[k] c_x[l] + b_y[k] c_y[l]; hence the two products are both zero or both nonzero.
(S) D is invertible, so its determinant has a nonzero term: there is a bijection p -> i_p with i_p in S_p.
So the zero/nonzero pattern of every full restriction satisfies (Z), (D), (O), (S): it is a 'reduced solution'. No
assumption on the field is used.

0.4 (R149, reduction to connected all-pairs supports without vanishing cells). (Round 692, proofs/SLICE_STRENGTH_FQ_CLAUDE.md, with the two steps stated there proved here.)
- Step 2, 'a vanishing y2 or c_{y2} ~ e_i would make D singular': y shares its b-value with x, so b_y ~ e_i. If y2
  vanishes, M_{p_y} = b_y c_y^T is diagonal with b_y ~ e_i, so M_{p_y} ~ E_ii, proportional to M_{p_x}: D singular. If
  c_{y2} ~ e_i, then M = b_y c_y^T + b_{y2} c_{y2}^T has row space and column space forced into <e_i> by the
  off-diagonal conditions (row i of the first term and column i of the second term must be diagonal), so M ~ E_ii again.
- Step 2, the shape of y's group: for k != i with b_{y2}[k] != 0 the row k of M equals b_{y2}[k] c_{y2}^T, so c_{y2} ~ e_k;
  hence b_{y2} has exactly one nonzero coordinate j outside i (none would give M ~ E_ii), c_{y2} ~ e_j, and row i,
  lambda c_y + b_{y2}[i] c_{y2} ~ e_i, gives c_y in span(e_i, e_j) with c_y ~ e_i iff b_{y2}[i] = 0. Then in case (ii)
  (b_{y2}[i] != 0) the c-partner t of y has c_t = c_y with a nonzero e_j coordinate, i.e. c_t ~ e_j after dropping i.
- Components: if Z = Z_1 u Z_2 with no shared values (d_1 + d_2 = d groups) and T_Z is full, then each T_{Z_i} is full:
  the rows of D belonging to the groups of Z_1 are d_1 independent diagonals, so some d_1 columns J give an invertible
  d_1 x d_1 minor; restricting B and C to the coordinates J keeps the group matrices of Z_1 diagonal with invertible
  D_1, which by 0.1 gives a full restriction of T_{Z_1}. Perfect induced matchings of the components combine (no shared
  values, so no conflicts and no surrounded cells across components). So a minimal counterexample is connected.
  (Note: subrank is not additive in general, Derksen-Makam-Zuiddam; the argument uses only fullness.)
The algorithm of round 693 (experiments/s22/r693_s.py) implements S(Z, X) with assertions for every claim and ran on
367960 full supports over F_2 without a failed assertion.

## 1-2. Single-group lemmas and the sharing lemma

Conventions: P is the set of rank-2 groups; for p in P, S_p = {i_p, j_p} with i_p its SDR index, Pi_p = span(e_{i_p},
e_{j_p}); a vector is 'on {k}' if it is a nonzero multiple of e_k; 'supported in K' allows zero.

1.1 (typed vectors). Rule (Z) for a type-b group g says both b-vectors are supported in {i_g}; a non-vanishing cell has
a nonzero b-vector, hence on {i_g}. Dually for type c. Only (Z) is used.

1.2 (structure lemma). Let p in P with cells x, y, S_p = {i, j}. By (Z) all four vectors lie in Pi_p; both cells are
non-vanishing (if x vanished, M_p = b_y c_y^T would have rank <= 1).
(S1) b_x supported in {i} => c_y supported in {j}. Proof: b_x[j] = 0; (D) at j gives a cell with b[j] c[j] != 0, which
must be y: b_y[j] != 0, c_y[j] != 0. (O) at (j, i): b_x[j] c_x[i] = 0, so b_y[j] c_y[i] = 0 and c_y[i] = 0. The variant
with b and c exchanged uses (O) at (i, j): c_x[j] = 0 => b_x[i] c_x[j] = 0 => b_y[i] c_y[j] = 0, and c_y[j] != 0 by (D) at
j, so b_y[i] = 0. Exchanging i and j is symmetric.
(S2) No cell x has one vector supported in {i} and the other supported in {j}. Proof (b_x in {j}, c_x in {i}; the other
case is symmetric with (D) at i): (S1) with i, j exchanged gives c_y in {i}; (S1) with b, c exchanged gives b_y in {j}.
Then b_x[j] c_x[j] = 0 (c_x[j] = 0) and b_y[j] c_y[j] = 0 (c_y[j] = 0), contradicting (D) at j.
(S3) Call a cell an i-cell if one of its vectors is on {i}. At most one cell of p is an i-cell, at most one is a j-cell,
and no cell is both. Proof: no cell is both (its i-vector and j-vector would be different vectors, contradicting (S2),
or the same vector, which cannot be on {i} and on {j}). If x and y were both i-cells: if b_x is on {i}, (S1) gives c_y
in {j}; y's i-vector is then b_y (c_y cannot be on {i} and in {j}, being nonzero), so y has b_y on {i}, c_y in {j},
contradicting (S2). If c_x is on {i}, (S1) gives b_y in {j}, and y's i-vector is c_y, again contradicting (S2). Same for j.

2.1 (sharing lemma). If groups g != h share a value v, both cells carry the same vector w_v (b- or c-vector of v).
For a typed cell whose type matches the coordinate of v, w_v lies in <e_{i_g}>; for a rank-2 cell of p, w_v lies in
Pi_p and is nonzero.
(a) If a typed group g shares, across type, a value with a cell of p in P (type b sharing a b-value, type c a c-value),
then w_v is nonzero (it is a vector of the non-vanishing rank-2 cell), lies on {i_g} and in Pi_p, so i_g in S_p; since
i_g != i_p (SDR), i_g = j_p, i.e. g is the owner q_p.
(b) If p != r in P share a value, w_v is a nonzero vector in Pi_p cap Pi_r, which is spanned by the common indices of S_p
and S_r. As i_p != i_r, a common index is j_p = i_r (r = q_p), i_p = j_r (p = q_r), j_p = j_r (same owner), or S_p = S_r
(a 2-cycle). If exactly one index k is common, w_v is on {k}: in the case r = q_p the shared cells are the j-cell of p and
the i-cell of r, as stated.


## 3. Segment and propagation lemmas

Definitions. A rank-1 group g has S_g = {i_g} and a type: type c (both c-vectors supported in {i_g}) or type b. H_c is
the graph on b-values with one edge per type-c group and per rank-2 group (joining the b-values of its two cells); H_b
dually on c-values. Each value lies in at most two cells, so both graphs have maximum degree 2 (paths and cycles). A
non-vanishing cell of a type-c group is bad if its b-value is shared with a non-vanishing cell of a type-b group (dually).
A typed group is free if both cells are non-vanishing and not bad, forced otherwise (R158 (1): at most one bad cell per
group, and its mate is non-vanishing).

Definitions (from R158, R161, R166). A rank-1 group g has S_g = {i_g} and a type: type c (both c-vectors supported in
{i_g}) or type b. H_c is the graph on b-values with one edge per type-c group and per rank-2 group (joining the b-values
of its two cells); H_b dually on c-values. Each value lies in at most two cells, so H_b and H_c have maximum degree 2
(paths and cycles). A non-vanishing cell x of a type-c group is bad if its b-value is shared with a non-vanishing cell
of a type-b group (dually for type b). A typed group is free if both cells are non-vanishing and not bad, forced
otherwise (then at most one cell is admissible; R158 (1): at most one bad cell per group, and its mate is non-vanishing).

3.1 (propagation) . Let g be a type-c group with non-vanishing cells x, y (c_x, c_y nonzero, on {i_g}).
(O) at (l, i_g), l != i_g: the products b_x[l] c_x[i_g] and b_y[l] c_y[i_g] are both zero or both nonzero, and the
c-factors are nonzero, so b_x[l] != 0 iff b_y[l] != 0: the b-vectors at the two b-values of g have the same support
outside i_g. (D) at i_g: b_x[i_g] c_x[i_g] or b_y[i_g] c_y[i_g] is nonzero, so one of them contains i_g. (Badness is not
used.) Forced end: if y vanishes, (O) at (l, i_g) gives b_x[l] = 0 for l != i_g and (D) gives b_x[i_g] != 0, so b_x is
on {i_g}; if y is bad with b_y on {r} (r the index of the type-b group sharing it), (O) at (l, i_g) for l not in
{r, i_g} gives b_x[l] = 0 and (D) gives b_x[i_g] != 0 (y contributes b_y[i_g] = 0), so b_x is supported in {i_g, r} and
contains i_g. Along a walk through type-c groups with non-vanishing cells, an index different from all their SDR indices
keeps its membership in the supports, so i_f of a forced end f reaches the vector at the other end.

3.2 (segment lemma) . Walk v_0 - g_1 - ... - g_k - v_k in H_c, g_t type c with non-vanishing cells, v_0 a
b-value of p in P, v_k of p' in P, groups distinct. Each I_t = i_{g_t} lies in the support at v_{t-1} or v_t (3.1); the
other g_s have indices different from I_t (SDR), so membership of I_t propagates to v_0 or v_k. Hence I_t lies in
S_p or S_{p'}; I_t differs from i_p, i_{p'}, so I_t = j_p or j_{p'}: g_t in {q_p, q_{p'}}.

3.3 (shielding) . Let p, q_p in P, so S_p = {i_p, i_{q_p}} consists of SDR indices of rank-2
groups. (i) A typed forcing source f toward a value of p would put i_f in S_p (3.1): impossible. (ii) Cross
contact of a typed group with p forces it to be q_p (2.1(a)), which is rank 2: impossible.
(Earlier versions claimed a part (iii) about typed segments from p to other rank-2 groups; it fails in the
configuration A1 of the self-audit and is replaced by the walk lemma 3.4.)

3.4 Walk lemma (R205, generalising Lemma A1', R204).
(b) Walk lemma (generalises A1'). Let gamma be a c-value (dually b-value) whose c-vector has support S, and suppose no
index in S is the SDR index of a type-b group. Let sigma be the maximal walk in H_b from gamma through free type-b
groups g_1, ..., g_k. Then: no forced group is forced toward gamma along sigma; sigma is not closed through typed groups
unless gamma's other edge is typed; and sigma reaches a value of a rank-2 group p' only in the exceptional case
S = {i_p'}, k = 1, g_1 = q_p' of type b. Outside the exceptional case sigma can be oriented away from gamma
compatibly with everything else (argument (a)).
Proof. A forced source f toward gamma puts i_f (a type-b index) into S by 3.1: excluded. If sigma reaches v_k of p',
each I_t = i_{g_t} lies in the support at gamma or at v_k (3.2 argument); I_t is not in S, so I_t lies in Pi_p', and
I_t != i_p' (SDR), so all g_t = q_p' and k = 1. The c-vectors at gamma and v_1 agree outside i_{g_1} = j_p'; S does not
contain j_p' (a type-b index), so S lies in supp(v_1) minus {j_p'}, within {i_p'}: S = {i_p'}.


3.5 Reversing a walk (compatibility, round 842 (a), stated for the A1 walk; the same argument applies verbatim to every
non-exceptional walk of 3.4).
(a) Compatibility of A1' with the rest of H_b  (replaces the summary paragraph of round 841). Fix any valid
orientation in which h covers gamma. Then g_1 = h covers gamma, so g_2 must cover v_1, ..., g_k covers v_{k-1}, and v_k
is not covered by g_k. What lies beyond v_k: a path end; or a forced group whose admissible cell is not at v_k (by
A1'(b)); a rank-2 value or a closing of sigma are excluded by A1'(a), (c); a cross-type sharing at v_k would make g_k's
cell bad, against g_k free. In each case v_k is uncovered in the given orientation. Reversing sigma (g_t covers v_t)
changes the covered set by exactly: gamma becomes uncovered, v_k becomes covered. New surround candidates: (i) the
cell of g_t at v_{t-1} (now unpicked): its group is covered, its c-value v_{t-1} is covered by g_{t-1} for t >= 2, its
b-value carries the vector e_{i_{g_t}}, whose partner is a type-b cell (two unit vectors e_{i_{g_t}}, e_{i_{g'}} equal:
impossible), a type-c cell (bad, never picked), or a rank-2 cell (cross contact, g_t = q_p'', and R165 leaves that cell
of p'' unpicked): so its b-value is uncovered; for t = 1 the cell is z, whose c-value gamma is now uncovered. (ii) the
other cell at v_k, if any: a cell of a forced group f at v_k, which is vanishing (no condition, round 758 G2 (a)) or bad
(its b-partner is a type-c cell, which is bad, so never picked). (iii) R164's one-sided-path conditions concern maximal
typed walks from values of rank-2 groups with a typed owner; such a walk meeting an interior vertex of sigma would run
along sigma to gamma, a rank-2 value reached through free typed groups, which A1'(a) excludes. So no constraint of
R158, R164, R165 or Sections 4-5 changes. Done.


## 4. Groups with a typed owner

Setting and notation. p in P with S_p = {i, j}, SDR index i, owner q (i_q = j) typed; cells x, y of p. An unpicked cell
u is safe if at least one of its two values (other than its group) is uncovered by the picked cells. Throughout, the
typed groups are oriented as in R158 (each typed group picks a non-vanishing non-bad cell; in H_c and H_b every path or
cycle of typed edges is oriented so that values are distinct), and Sections 4-6 add constraints at rank-2 values.

4.0 Observation (contacts of p). By 1.1 and 2.1(a), a typed group shares a value with p across type only if it is q
(cross contact). Every other value of p is shared with a rank-2 group (2.1(b)) or with a typed group in the
non-cross coordinate; the latter lies on a walk of H_c or H_b starting at p's value.

4.1 One-path lemma (R164). Let P_c be the component of H_c' (typed edges plus p's edge e_c = (b_x, b_y)) through e_c and
suppose it is a path; removing e_c splits it into a left part ending at b_x and a right part starting at b_y. p can
take b_y iff no edge of the right part is forced toward p, and b_x iff no edge of the left part is forced toward p;
within each part the remaining orientation problem has no rank-2 edge and is solved by R158 (a sub-path with both ends
forced inward gives the R158 contradiction). If neither is possible, the nearest forced edges f (right) and g (left)
have free groups between them and p, so 3.1 gives i_f, i_g in supp b_y, supp b_x within {i, j}: f = g = q, one edge,
contradiction. If exactly one choice is possible ('one-sided'), the forcing group is q and q has type c. If p is not
one-sided, the feasible positions of the uncovered vertex form an interval containing b_x and b_y, so for either choice
z the vertex b_zbar can be left uncovered; if p is one-sided, say only z = x, then b_y can still be left uncovered (a
forced edge on the right toward p would be q again). Dually in H_b' with c-vectors, a one-sided path needing q of type b.

4.2 Theorem (R164, no cross contact). If q has no cross contact with p and e_c, e_b do not both lie on cycles of H_c',
H_b', then a choice z for p and orientations of P_c, P_b exist with the unpicked zbar safe.
Proof. q has one type, so at most one of P_c, P_b is one-sided (path case) or carries a forced group (cycle case: a forced
group on the cycle propagates by 3.1 to a vertex of p, so it is q). Both paths: say P_b is not one-sided; take z allowed
by P_c, orient P_c accordingly, and orient P_b with p taking c_z and c_zbar uncovered. P_c a cycle and P_b a path (or
dually): if the cycle has a forced group it is q of type c, so P_b is not one-sided; choose z by the cycle and leave
c_zbar uncovered in P_b; if the cycle is free, choose z allowed by P_b with c_zbar uncovered and orient the cycle so that
p takes b_z. Both on cycles: the toggling argument on H_c' from b_y around to b_x (3.1 around the cycle) shows that a
cycle through e_c contains only p and possibly q; then q is of type c and not in H_b, so a cycle through e_b would
contain only p: impossible.

4.3 Lemma S and the cross-contact case (R165). Suppose q has type b and a non-vanishing cell w of q has b_w = b_x (the
type-c case is dual). Then b_x is on {j} (1.1), and (S1) gives c_y supported in {i}, (D) at j gives c_x[j] != 0, and
b_y contains i (so y has no cross contact). p takes y. The only extra condition is that x is safe; b_x is held only by
x and w, so b_x is covered iff q picks w.
H_c': b_x has no other H_c edge (w is type b), so e_c ends at b_x; p can take b_y, since a forced edge toward b_y would
put its index into supp b_y within {i, j}, i.e. be q, which is not in H_c.
H_b' (path case): p takes c_y; no edge beyond c_y is forced toward p (index in supp c_y = {i}). On the c_x side, if no
edge is forced toward p, orient that side away from p: c_x is uncovered and x is safe. Otherwise the nearest forced edge
is q, with free type-b groups g_1, ..., g_k between q's cell and c_x. If q's cell toward p is w', q picks w' and b_x is
uncovered. If it is w, then w' is vanishing or bad, and the (j, l) entries of M_q give supp c_w within {j} or {j, r}
(r the index of the type-c group making w' bad); k = 0 would make w and x share two values (impossible, linearity); for
k >= 1 the index i_1 is not in supp c_w, so by 3.1 it lies in the far vertex of g_1 and propagates to c_x, contradicting
supp c_x within {i, j}. So this case does not occur.
H_b' (cycle case): orient so that p takes c_y; a forced group pointing against this direction would propagate to c_y
(impossible), one pointing with it propagates to c_x, so it is q. Toggling around the cycle from supp c_y = {i} shows
every group on it other than p has index in {i, j}, so the cycle is p, q with c_w = c_y and c_w' = c_x; q takes w'
(non-vanishing by the (j, i) entry of M_q, not bad since c_x is held only by x and w'), b_x is uncovered.
Vanishing cells on a cycle: the carrier lies in the other cell, and the pairing rule pins that cell's vector to its
group's coordinate, after which the same argument applies (round 758 G2 (b)).

4.4 Lemma (killers, R168, with the self-audit correction). Let r be a rank-2 group with q_r = p (a child of p), off
cycles, taking its non-j-cell, with j-cell x_r. (a) A value of x_r is covered only (i) directly by a cell of p (the
shared vector is on {i_p} = {j_r}, so by 2.1(b) and S3 the cell is the i-cell w of p), or (ii) through the typed owner q
of p, when q joins a value of p's picked cell to the other value of x_r. Justification of (a): a typed partner of a
value of x_r either has cross contact with r (then it is q_r = p, rank 2: no) or lies on a walk from that value; the
support of the vector at that value lies in Pi_r = {i_r, i_p}, which contains no SDR index of a typed group, so the
walk lemma 3.4 applies: the walk is reversed away from x_r (3.5) unless it is exceptional, i.e. a single group q_{p'}
joining the value to a value of a rank-2 p' with support exactly {i_p'}; as the support lies in {i_r, i_p} and
q_r = p is rank 2, p' = p and the group is q = q_p: this is route (ii). (b) At most one killer (a cell of p whose pick
covers both values of x_r): one value is taken directly and the other through q (two direct shares would make x_r and
w share two values; two routes through q would need q of both types). (c) With a killer w, p takes w-bar: the rules
on M_p give w-bar the vectors {i_p, j_p} and exactly e_{j_p}; no forcing reaches w-bar (index j_p is q's, whose two
values are those of the killer route, and i_p is p's own), no cross contact of q touches it (its contact coordinate
would need a vector exactly on e_{j_p} in the other coordinate). With p on w-bar, x_r and w are both unpicked and share
a value, which is therefore uncovered: both are safe. (d) Without a killer, x_r is safe whatever p takes, and p follows
4.2/4.3.

4.4' (w-bar in the presence of other rank-2 groups; round 846). Say the killer route is through q of type b (the type-c
case is dual), so c_wbar is exactly e_{j_p} and supp b_wbar = {i_p, j_p}. (1) H_c side: supp b_wbar contains no SDR
index of a type-c group (i_p is p's, j_p is q's and q is type b) and has two elements, so the walk lemma 3.4 applies
with no exceptional case: the typed walk from b_wbar is reversed away from it. (2) H_b side: a free type-b walk from
c_wbar has first group sharing c_wbar, which is not q (q's two c-values are c_w and c_{x_r}, both different from c_wbar
by linearity: w and w-bar share their group, x_r and q already hold c_{x_r}). A forced source f on it has i_f in
supp c_wbar = {j_p}, so f = q, which is not on the walk: none. If the walk reached a value of a rank-2 group p', its
groups would lie in {q_p, q_p'} minus {q} (3.2), hence all equal q_p' with k = 1, and the vectors at the two ends
would agree outside i_{q_p'}: j_p lies in Pi_p', so j_p = j_p' (j_p = i_p' would make p' = q typed), and then q_p' = q:
contradiction. If the first group of the walk is itself forced toward c_wbar, its index lies in supp c_wbar = {j_p}, so
it is q, which does not hold c_wbar: excluded. So the walk ends at a path end or a forced group pointing away, and it is
reversed away from c_wbar (3.5).
(3) Cross contact of q with w-bar needs b_wbar exactly on e_{j_p}: no. Hence w-bar can be picked with both values
uncovered by typed groups, also when other rank-2 groups are present.

4.5 Several children (G3, round 758). Every killer is the i-cell w of p (it shares a value with a child's j-cell,
whose vector there is on e_{i_p}). If some child is killed, p takes w-bar, which has no vector exactly on e_{i_p} and
shares nothing with any child; a cross contact of q with w-bar would need its contact-coordinate vector exactly on
e_{j_p}, which by the shape of w-bar is in the other coordinate: none. If no child is killed, p takes its 4.2/4.3 cell
and every child's j-cell keeps a value.

4.6 Two groups with typed owners joined by a typed walk (G4, R206). Let p != p'' in P have typed owners q, q'' and let
a walk of free typed groups of one type join a value a of p (cell u) to a value a'' of p'' (cell u''). By 3.2 the
groups lie in {q, q''}. Vectors at the two values of a free typed group agree outside its index (3.1).
(1) Length 1 (group q, say): supp(a) minus {j_p} = supp(a'') minus {j_p}; i_p is not in Pi_p'' (i_p = j_p'' would make
q'' = p rank 2), so supp(a) = {j_p} and j_p in Pi_p'' with j_p != i_p'', so j_p = j_p'': q = q'', and u, u'' are the
j-cells. (2) Length 2: the uncrossed order u - q - v - q'' - u'' forces supp(a) = {j_p}, supp(v) within {j_p} and within
{j_p''}, so the vector at v is zero, against freeness; hence the order is u - q'' - v - q - u'', the joined cells are the
j-cells and supp(v) = {j_p, j_p''}. (3) p, p'' take their non-j-cells (a killer route needs q's edge to join p's i-cell
to a child's j-cell; q's values are here on the walk). The c-value of u (case of type-c walks) is covered only by a cell
of q with cross contact (its other partners: sibling j-cells, unpicked; type-b walks, non-exceptional by 3.4 since supp
c_u lies in {i_p, j_p}, with j_p = i_q of type c); dually for u'' and q''. Length 1: whichever cell q picks covers the
b-value of one j-cell and the c-value of at most the other, so both stay safe. Length 2, cells Y1 (at a), Y2 (at v) of
q'', X1 (at v), X2 (at a'') of q: one of (Y1, X1), (Y2, X2), (Y1, X2) keeps both j-cells safe ((Y1, X1) unless X1
shares u's c-value; (Y2, X2) unless Y2 shares u'''s c-value; otherwise (Y1, X2), since those values then lie only in
unpicked cells). The choice is local: the edges of p and p'' point away from a, a'' (non-j-cells picked).

## 5. Groups with a rank-2 owner, and owner cycles

5.1 Lemma (j-cell protection; R205 (2), round 842). Rule: an off-cycle rank-2 group with a rank-2 owner, and every leaf
of the owner forest, takes its non-j-cell.
Statement. Let p be rank 2, off any owner cycle, with rank-2 owner r,
taking its non-j-cell; x its j-cell. Then x is not surrounded.
Proof. Pi_p = {i_p, i_r} consists of SDR indices of rank-2 groups, so the walk lemma applies to both values of x
(H_c for the b-value, H_b for the c-value). The exceptional case needs a support exactly {i_r} = {j_p} and q_r typed
of the walk's type; q_r has one type, so at most one value of x (call it beta, in coordinate B) is exceptional. Let
alpha be the other value (coordinate A).
Rank-2 partners: a value of x shared with a rank-2 cell has its vector in Pi_p cap Pi_p' (2.1(b)): r's i-cell w_r
(vector exactly e_{j_p}), or a sibling's j-cell; a child's j-cell would need x's vector exactly e_{i_p}, impossible
by S2 since x has a vector exactly on {j_p}. A sibling's j-cell is unpicked (5.1' applied to it), except for a sibling on
an owner cycle of length >= 3 (then r is on that cycle; see 5.2').
Case 1: alpha is safe (no partner, an unpicked partner, or a typed partner whose walk is oriented away). Done.
Case 2: alpha is covered by a picked rank-2 cell, i.e. alpha is shared with w_r and r picks w_r. Then beta must be safe.
beta's partner is not w_r (a cell shares at most one value with x). A sibling partner is unpicked. A typed partner whose
walk is not exceptional is oriented away. Exceptional: q_r typed joins beta to a value of r. If that value is on w-bar_r:
by S1 at r (w_r's vector in coordinate A is exactly e_{i_r}), w-bar_r's vector in coordinate B is supported in {j_r};
but the vectors at q_r's two values agree outside i_{q_r} = j_r and beta's vector is e_{i_r}, so w-bar_r's coordinate-B
vector contains i_r: contradiction. So q_r joins beta to w_r's coordinate-B value: w_r is a killer (Lemma 4.2), r takes
w-bar_r, contradicting 'r picks w_r'. Hence Case 2 always leaves beta safe.
When r takes w-bar_r by the killer rule, x and w_r are both unpicked and share alpha, so alpha is uncovered and both x
and w_r are safe (this answers the round-839 surround question for the genuine killer case; the round-839 worry came
from the extended killer rule, which is false, F110).
5.2 (walks at cycles). For an owner cycle of length >= 3 each group c takes its non-i-cell. Every plane Pi_c consists of
SDR indices of rank-2 groups and q_c is rank 2, so the walk lemma applies with no exceptional case to every value of
every cycle cell and every child j-cell: all typed walks from these values are oriented away. The rank-2 interactions
are those of R171 and 5.1' (a sibling on the cycle picks its non-i-cell, which may be its j-cell and cover a value of
x; then x's other value has partner w_r, unpicked since r takes its non-i-cell, or a typed partner with a non-exceptional
walk). 2-cycles: G1 (round 758) handles the rank-2 sharings; typed partners of child j-cells and pair cells are
non-exceptional (both planes are {i, j}, owners rank 2), so oriented away.
Disjointness: each non-exceptional walk contains exactly one rank-2 value (its start), so walks from different starts
are disjoint and the reorientations of (a) commute.


5.3 Owner cycles decouple (R170). Let C be an owner cycle (closed under the owner map), I_C its SDR indices; every plane
Pi_c (c in C) lies in I_C. A typed forcing toward a value of C, or a typed cross contact, would need an index in I_C,
i.e. a group of C: none. A segment (3.2) between values of groups of C has interior among their owners, which lie in C:
length 0. So in H_c' and H_b' typed edges never lie between two rank-2 edges of C and are oriented away from C's
values (3.4 with no exceptional case), and the conditions on C's picks are: distinct values and no unpicked cell of C
with both values taken by picks of C (children of C are handled by 5.1 and G1 below). Vectors of different cycles live
on disjoint index sets, so different cycles share no values.

5.4 Cycles of length m >= 3 (R171). C = (p_1, ..., p_m), S_{p_t} = {i_t, i_{t+1}} (indices mod m). Rule: each p_t takes
its non-i-cell (either cell if it has no i-cell). The planes of p_s, p_t meet only when adjacent, in <e_{i_{t+1}}> for
(p_t, p_{t+1}). So a value of p_t is shared backward only through a vector exactly on {i_t} (its i-cell) and forward only
through a vector exactly on {i_{t+1}}, which for p_{t+1} is its i-cell. Distinctness: two picked cells sharing a value
would be adjacent picks, the later one being an i-cell: excluded. Inducedness: the unpicked cell u of p_t is its i-cell;
by (S2) its other vector is not exactly on {i_{t+1}}, so u shares values only backward with p_{t-1}, and it cannot share
both values with one cell, so at most one of its values is taken; if p_t has no i-cell, its unpicked cell shares only
forward, with the (unpicked) i-cell of p_{t+1}. Tightness is not used.

5.5 2-cycles (R169). p, p' with S_p = S_p' = {i, j}. By 5.3 the feasible choices are exactly the pair-local ones L (the
two picks have distinct values and neither unpicked pair cell has both values among the picks' values). L is empty only
when the four cells share values in the crossed perfect pattern x1 = (b1, c1), x2 = (b2, c2), y1 = (b1, c2),
y2 = (b2, c1), i.e. the parity support {(0,0,0), (0,1,1), (1,0,1), (1,1,0)}, which is not tight (alpha + beta + gamma = 0
on it forces gamma_0 = gamma_1); subsets of tight supports are tight, so L is nonempty. This is where tightness enters.

5.6 2-cycles with children (G1). Let {p, p'} be a 2-cycle on {i, j} (SDR i for p, j for p'), cells x, xb of p and
y, yb of p', where x is the i-cell of p, xb its j-cell, y the j-cell of p' (vector exactly e_i) and yb its i-cell
(vector exactly e_j) (S3). A child r of p has j_r = i; its j-cell u can lose both values to the pair only if both
vectors of u are exactly e_i (a vector not in the plane {i, j} is shared with no pair cell, 2.1(b)), and then u shares
one value with x and the other with y. Children of p' do the same with xb, yb. Typed partners of child j-cells and of
pair cells are non-exceptional for 3.4 (planes {i, j}, owners rank 2), so they are oriented away; hence a child of p is
killed exactly by the pair choice (x, y), a child of p' exactly by (xb, yb).
Lemma G1. On a tight support a pair choice exists that lies in L (5.5) and kills no child.
Proof. Within the pair an unpicked cell is never surrounded by the two picks: it shares no value with its own group's
pick other than the group (linearity), and at most one value with the other pick. So L consists of the choices whose two
picks share no value. The choices (x, yb) and (xb, y) are never forbidden by children. Suppose all four choices fail:
then p and p' both have children, x and yb share a value, and xb and y share a value. A child of p uses one value of x
and one value of y in the other coordinate, say x's b-value and y's c-value (the other orientation is symmetric); each
value lies in at most two cells, so x's c-value is the one shared with yb, hence yb's c-value is taken and the child of
p' uses yb's b-value and xb's c-value; then the remaining sharing of xb and y is in the b-coordinate. This is the
configuration x = (b1, c1), y = (b2, c2), yb = (b3, c1), xb = (b2, c3) with children u = (b1, c2) of p and
v = (b3, c3) of p' (and its mirror). Its sub-support on the six cells x, xb, y, yb, u, v, written with group labels
{(0,2,2), (0,3,3), (1,3,4), (1,4,2), (2,2,4), (3,4,3)} (round 758, r758_g1d.py), is not tight: adding the tightness
equations of cells 1, 3, 6 and subtracting those of cells 2, 4, 5 gives alpha_3 = alpha_2 (two first-coordinate values
forced equal). Subsets of tight supports are tight, so this configuration does not occur, and some choice works.
(Computer check, rerun in round 847: r758_g1c.py enumerates all abstract configurations of children and pair sharings
and finds exactly these 2 failures.)

## 6. Assembly

6.1 Rule RC5 (the choice). Typed groups: a non-vanishing non-bad cell, by orientations of H_c and H_b (R158), subject to
the constraints below. Rank-2 groups: (a) on an owner cycle of length >= 3: non-i-cell (5.4); on a 2-cycle: a choice of
Lemma G1 (5.5, 5.6); (b) off-cycle with a rank-2 owner, and leaves of the owner forest: non-j-cell (5.1); (c) off-cycle
with a typed owner q: w-bar if its i-cell w is a killer of some child (4.4, 4.5), otherwise the cell given by 4.2/4.3
(the non-j-cell when it has a j-cell). Typed walks starting at values of rank-2 cells are reversed away from them
(3.4, 3.5), except the exceptional walks, which are the killer routes (4.4) and the G4 walks (4.6), handled there.

6.2 From one rank-2 group to many (explicit reduction of 4.1-4.3). The proofs of 4.1-4.3 look at the components of
H_c' and H_b' through p's edges and use three facts: (i) a forced edge toward p's value has index in Pi_p, so it is q
(3.1); (ii) the parts on either side of p's edge are typed paths; (iii) every cell interacting with p other than through
these paths is a cell of q (cross contact). With other rank-2 groups present, cut each component at all rank-2 edges.
(i) is unchanged. For (ii), a maximal typed walk from a value of p either ends at a path end or a forced group, as in
the one-group case, or reaches a value of another rank-2 group p''. Then its groups lie in {q, q_p''} (3.2): if q_p'' is
rank 2, all groups are q and k = 1, and from p'''s side the walk is exceptional for 3.4 with target p, i.e. a killer
route of 4.4 (p'' a child of p); if q_p'' is typed, it is a G4 walk (4.6). In both cases p'' takes its non-j-cell (or,
in 4.4 (c), p takes w-bar), so p'''s value at the end of the walk is not covered by p''; for p's orientation problem
that end behaves like a path end, and the protection of p'''s unpicked cell is 4.4 or 4.6. For (iii), cross contacts of
p are with q only (2.1(a)). Hence 4.1-4.3 hold verbatim in the general setting, with the additional constraints of
4.4-4.6 at the ends of the exceptional walks; non-exceptional walks contain no other rank-2 value, so different
constraints never compete for one walk.
Combination with a one-sided p (4.1). If p is one-sided, the forcing group is q, forced toward p's value. The only
exceptional walk that contains q is a killer route (4.4) joining a value of p to the j-cell value of a child r; a G4
walk consists of free groups, so it does not contain a forced q. A forced q cannot point toward the child's value: by
3.1 its index j_p would lie in the support of that vector, within Pi_r = {i_r, i_p}, and j_p = i_r would make q = r
rank 2. So forced q points toward p's value, covers it, and leaves the child's value uncovered: the two requirements
agree (and no killer arises from a forced q, since a killer needs q to cover the child's value).

6.3 Distinct values. Rank-2/rank-2: a value shared by two rank-2 groups lies on the j-cell of a child and the i-cell of
its owner, on j-cells of siblings, or on cells of a 2-cycle or of adjacent cycle groups (2.1(b)); picked non-j-cells
are never on the child side, an owner's picked i-cell meets only unpicked child j-cells (5.1, 4.4), cycles by 5.4-5.6.
Rank-2/typed: across type only with the owner (2.1(a)), handled in 4.2-4.3; in the other coordinate through walks
oriented away from picked rank-2 values (6.1). Typed/typed: R158 orientations.

6.4 No surrounded cell. Unpicked rank-2 cells: 4.2-4.4 (typed owner), 5.1 (j-cells with rank-2 owner), 5.4-5.6 (cycles).
Unpicked typed cells: R158 (2): a surrounded typed cell is non-vanishing; if of type b, its b-partner is a type-b cell
(two unit vectors e_{i_g}, e_{i_g'} equal: impossible), a type-c cell (bad, never picked) or a rank-2 cell (cross
contact: its group's owner rule leaves that cell unpicked, 4.3); dually for type c. Explicitly: a rank-2 cell sharing
the type-coordinate value of a typed cell carries the unit vector e_{i_g} in that coordinate, so by 2.1(a) this is a
cross contact with the owner; a rank-2 cell sharing the other value of a typed cell is a walk start (3.4), not a
partner that can complete a surround on its own, because the type-coordinate value is already uncovered.

6.5 Vanishing typed cells (G2, round 758).
(a) If a cell w has b_w = 0, every cell with the same b-value has a zero b-vector, hence vanishes. Picked cells are
non-vanishing (typed picks by the rule of R158, rank-2 cells always), so the b-value of w is never taken and w is never
induced; and no rank-2 cell holds that value. Dually for c_w = 0. So vanishing cells impose no inducedness condition.
(b) A typed group with a vanishing or bad cell is forced to its other cell, and by (D) the forced cell carries the
group's index in the coordinate on which the group is not typed (type c: b[i_f] c[i_f] != 0 with c on e_{i_f}); this is
the starting point of Lemma 3.1. Forced groups therefore end every segment of Lemma 3.2, and a forced group pointing
toward a value of a rank-2 group p puts i_f into a vector on Pi_p, so f = q_p (Lemma 4.1) or is impossible (3.3).
(c) In a path of H_c or H_b containing rank-2 edges, a sub-path with both ends forced inward and free typed interior
contains no rank-2 edge (else each side would have a forcing toward a rank-2 value, handled by (b)), so R158's
contradiction applies to it unchanged.
With (a)-(c) the bookkeeping of R158 carries over verbatim to the paths containing rank-2 edges. G2 closed.

Status: all gaps G1-G3 are closed; the proof of Lemma F (every field, via R149) is complete as written here, PENDING
AUDIT. Supporting computations: R173 (d <= 6 exhaustive), RC5 checks on all reduced solutions sampled (4221758 at
d = 5, 3092170 at d = 6), targeted checks of each lemma listed above.


6.6 Conclusion. By 0.1-0.4 a full restriction of T_Z gives a reduced solution; by 6.1-6.5 the rule RC5 (with the
orientations of R158 and the reversals of 3.5) produces one cell per group with distinct values and no surrounded cell,
i.e. a perfect induced matching. Tightness is used only in 5.5 and 5.6. QED (PENDING AUDIT).

## Computer checks
R160, R173 (exhaustive d <= 6); RC5 on all reduced solutions sampled at d = 5, 6, 7 (rounds 757-758); A1' joint tests
(r841_rp.py: 69 of 69 at d = 5, 53 of 53 at d = 6); G4 census (r843_g4.py: 1505 models at d = 5, 2418 at d = 6, RC5
meets the feasible set in all).

## Round 879-880 additions: structural killers

Setting: p rank 2 with typed owner o (say type b, so the edge of o in H_b joins its two c-values), r a child of p off
the owner cycles taking its non-j-cell, x_r the j-cell of r with values alpha, beta (besides its group), w the i-cell of p.

Claim. In every matching produced by the construction, w covers both values of x_r (w is a killer) iff
(K) w shares a value, say alpha, with x_r, and o has one cell u_1 at a value of w and its other cell u_2 at beta.

Proof. (=>) By Lemma B-killer(a) a value of x_r is covered only directly by w or through o, when o joins a value of
p's picked cell to the other value of x_r. If p picks w and both values are covered, at most one is covered directly
(w and x_r share at most one value, linearity), so one value alpha is shared with w and the other, beta, is covered by
a cell of o whose other cell sits at a value of w: this is (K). (<=) Assume (K) and that p picks w. The cell u_1 shares
a value with w, so o cannot pick u_1 (picked cells have distinct values); o picks u_2 (if u_2 were inadmissible, o would
be forced onto u_1 and p could not pick w at all). Then alpha is covered by w and beta by u_2, and the group value of
x_r by the non-j-cell of r, so x_r would be surrounded. Hence the killer condition depends only on the pattern.

Recheck of Lemma B-killer: (a) unchanged. (b) "at most one killer": by (K) a killer shares a value with x_r and is the
i-cell (a vector of x_r lies on e_{i_p}, so a shared vector is exactly on e_{i_p}; S3). (c) With p taking w-bar, o may
pick u_1 (w is unpicked), beta stays uncovered by o, and alpha lies only in w and x_r (degree two), so it is uncovered:
x_r is safe. The support claims for w-bar in (c) are unchanged. (d) Without (K), if p picks w at most one value of x_r
is covered (directly or through o), so x_r is safe; if p picks w-bar, w covers nothing.
Tests: experiments/s22/r877_rule.py (force option), structural killer, 0 failures (round 879 numbers in R214).

Round 881 addition (case u_1 not admissible). In (K), o is automatically free. Say o is of type b, so its edge joins
c-values and c_{u_1} = c_w is nonzero (w is a non-vanishing rank-2 cell). If u_1 were vanishing, b_{u_1} = 0, and by
the propagation lemma (dual form) the other cell would have c_{u_2} on e_j, j = i_o. But c_{u_2} = c_{x_r} lies in
Pi_r = span(e_{i_r}, e_{i_p}) and j = j_p is neither i_r nor i_p, so c_{x_r} = 0, contradicting that rank-2 cells are
non-vanishing. If u_1 were bad, c_{u_2} would be supported in {j, r'} and contain j: the same contradiction. Hence o is
free, u_1 is admissible, and the (<=) argument applies; the case "o forced onto u_2" does not occur.

## Auditor revision (second AI audit, run 181, 2026-12-12)

No original text was changed. Details, examples and tests: audits/AUDIT_LEMMA_F_COMPLETE_CLAUDE.md and
audits/scripts/audit_lemma_f_complete.py. This file was read completely against Appendix B of
papers/subrank_complexity.tex (the current proof of Lemma F, audited in runs 41 to 44: no gap found). As a
standalone proof this file has the following defects; each is corrected or proved in Appendix B, so the file
should be cited as history only, and the line 'the proof of Lemma F ... is complete as written here' of
Section 6.5 is stale.

1. ERROR (4.1, last clause; not used later). 'if p is one-sided, say only z = x, then b_y can still be left
   uncovered' is false: one-sided means that an edge of the other part is forced toward p, and then b_y is
   covered. Example (d = 3, tight support, full restriction with entries 0, 1): p = {x = (A, c1), y = (C, c2)}
   with b_A = c_c1 = e_1, b_C = c_c2 = e_0; o = {(A, c3), (B, c4)} of type c with c_c3 = e_1, c_c4 = 0, b_B = e_2;
   f = {(B, c5), (C2, c6)} with c_c5 = e_2, c_c6 = 0, b_C2 = e_0. Then p must take y and the value A of x is
   covered by o. Correct statement: lem:B-onepath ('then b_{z-bar} is covered, and z-bar must be kept safe
   through its value in the other graph').
2. ERROR (4.2, 'a forced group on the cycle propagates by 3.1 to a vertex of p, so it is q', 'a cycle through e_c
   contains only p and possibly q'; 4.3, cycle case, 'every group on it other than p has index in {i, j}').
   Propagation runs through free groups only. In the example of item 1 with C2 = C the cycle of H_c' through the
   edge of p is p, o, f with f != o forced (f points toward o, o toward p). The statements of 4.2 and 4.3 remain
   true by lem:B-toggle: o lies on the cycle and has its type; a free cycle is {p, o}; forced groups all point the
   same way and the one nearest to p in that direction is o, adjacent to p at the value of the j-cell.
3. GAP (5.6, Lemma G1), closed in lem:B-G1: 'all four choices fail' does not give at once 'p and p' both have
   children'; the case 'x, y share a value and (xb, yb) is killed by a child of p'' (and its mirror) is missing.
   It is impossible: the sharings x-y, x-yb, xb-y leave only the two b-values of xb, yb free. Census of all
   sharing patterns: the only failing configurations are the 4-cell parity support and the 6-cell support, both
   not tight.
4. GAP (4.5, 6.3), closed in lem:B-killsib: when p picks its j-cell w-bar by the killer rule, nothing here shows
   that a sibling does not also pick its j-cell at the same value, nor that the sibling's unpicked j-cell is safe.
5. GAP (6.2; this is G873 of the header), closed in lem:B-cons and lem:B-many. In addition: not every walk from a
   child's j-cell through the owner of p is a killer route (type (W3) of lem:B-many(a)); forced groups inside a
   part beyond the first one and the case (b0) are not treated here.
6. MINOR. The Definitions paragraph of Section 3 is printed twice. The clause 'sigma is not closed ...' of 3.4 has
   no proof in the text (it holds: a closed walk would put every I_t into the support at gamma). 3.5 uses labels
   that are not defined in this file (h, z, A1'(a) to (c), R158, R164, R165); its step 'R165 leaves that cell
   unpicked' needs that the killer rule and cross contact exclude each other (lem:B-cons(b); here from 4.4 (c)
   and (S2)). '5.1'', '5.2'' mean 5.1, 5.2; 'Lemma 4.2' in 5.1 means 4.4. In 0.1 the choice is A = D^{-1}.

Verdict for this file: second AI audit: OPEN GAP (items 1 to 5), all five resolved in Appendix B of
papers/subrank_complexity.tex. Status of Lemma F unchanged.

Note added in the same run: items 1 and 2 are the sentences of rounds 747, 748 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md,
already marked ERROR in the audit of those rounds (audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md) and, for item 1, in
proofs/REVIEW_SUBRANK_PAPER_AGENT.md (Issue 5.8); they were copied here uncorrected.
