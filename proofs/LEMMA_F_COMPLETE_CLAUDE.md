# Lemma F: complete proof (consolidated audit package)

Status: PENDING AUDIT. This file collects, in one place and in logical order, the proof of Lemma F written over rounds
692-843 (proofs/SLICE_STRENGTH_FQ_CLAUDE.md, proofs/LEMMA_F_PROOF_CLAUDE.md), with the corrections of the self-audit
(rounds 832-843: gap A1 closed by R204, R205; item G4 by R206). It is meant to be read without the history files.
Queue item 8 (rounds 844-853) builds it section by section; sections marked SOURCE are not yet copied in full.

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

0.4 (R149, reduction to connected all-pairs supports without vanishing cells). Re-derived from round 692
(proofs/SLICE_STRENGTH_FQ_CLAUDE.md) with the following checks of the two steps that are only stated there:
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
No gap found in Section 0 or R149. Remaining audit items: Sections 1-6 (single-group lemmas through the assembly rule
RC5), to be re-derived in the following rounds.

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
No gap found in Sections 1-2. All statements use only (Z), (D), (O), (S) and the rank-2 non-vanishing remark; tightness
and linearity are not needed here (they enter in Sections 3-6).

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

3.1 (propagation), re-derived. Let g be a type-c group with non-vanishing cells x, y (c_x, c_y nonzero, on {i_g}).
(O) at (l, i_g), l != i_g: the products b_x[l] c_x[i_g] and b_y[l] c_y[i_g] are both zero or both nonzero, and the
c-factors are nonzero, so b_x[l] != 0 iff b_y[l] != 0: the b-vectors at the two b-values of g have the same support
outside i_g. (D) at i_g: b_x[i_g] c_x[i_g] or b_y[i_g] c_y[i_g] is nonzero, so one of them contains i_g. (Badness is not
used.) Forced end: if y vanishes, (O) at (l, i_g) gives b_x[l] = 0 for l != i_g and (D) gives b_x[i_g] != 0, so b_x is
on {i_g}; if y is bad with b_y on {r} (r the index of the type-b group sharing it), (O) at (l, i_g) for l not in
{r, i_g} gives b_x[l] = 0 and (D) gives b_x[i_g] != 0 (y contributes b_y[i_g] = 0), so b_x is supported in {i_g, r} and
contains i_g. Along a walk through type-c groups with non-vanishing cells, an index different from all their SDR indices
keeps its membership in the supports, so i_f of a forced end f reaches the vector at the other end. Confirmed.

3.2 (segment lemma), re-derived. Walk v_0 - g_1 - ... - g_k - v_k in H_c, g_t type c with non-vanishing cells, v_0 a
b-value of p in P, v_k of p' in P, groups distinct. Each I_t = i_{g_t} lies in the support at v_{t-1} or v_t (3.1); the
other g_s have indices different from I_t (SDR), so membership of I_t propagates to v_0 or v_k. Hence I_t lies in
S_p or S_{p'}; I_t differs from i_p, i_{p'}, so I_t = j_p or j_{p'}: g_t in {q_p, q_{p'}}. Confirmed.

3.3 (shielding), re-derived, with a finding. Let p, q_p in P, so S_p = {i_p, i_{q_p}} consists of SDR indices of rank-2
groups. (i) A typed forcing source f toward a value of p would put i_f in S_p (3.1): impossible. Confirmed. (ii) Cross
contact of a typed group with p forces it to be q_p (2.1(a)), which is rank 2: impossible. Confirmed.
(iii) 'No segment through typed groups joins a value of p to another rank-2 group r.' By 3.2 the interior groups are
in {q_p, q_r}; q_p is rank 2, so all interior groups equal q_r =: g, typed, and k = 1. The b-vectors at v_0 (in Pi_p)
and v_1 (in Pi_r) have the same support outside i_g = j_r. The round-757 argument assumed j_r in S_p. Re-derivation:
if the support at v_0 lies in {j_r}, then j_r in S_p, so q_r in {p, q_p}, both rank 2, impossible. Otherwise some
k != j_r lies in both supports, so k in S_p cap S_r with k != j_r, i.e. k = i_r, hence r = p or r = q_p.
FINDING A1: the case r = q_p (a typed group q_{q_p} whose two b-values are shared with p and with q_p) is not excluded
by this argument. In that case the support at v_0 is {j_p} (i_p is not in S_r, as j_r = i_p would make p = q_r typed),
so the shared cell of p is its j-cell. Whether this configuration occurs in reduced solutions, and whether the uses of
3.3 (Lemma 5.1: 'only its owner can take its values') survive it, is to be checked next round. The all-model checks of
RC5 (d = 5, 6, round 757) passed, so the final theorem is not contradicted in that range; the finding concerns the
written proof.

Correction of 3.3 (iii) (rounds 834-843). The written claim fails exactly in the A1 configuration (r = q_p reached
through g = q_r); 3.3 (iii) is not used below. Its role is taken by the walk lemma 3.4.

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
(a) Compatibility of A1' with the rest of H_b, re-derived (replaces the summary paragraph of round 841). Fix any valid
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


## 4. Groups with a typed owner  [SOURCE: R164, R165 (SLICE_STRENGTH_FQ_CLAUDE.md rounds 747-748), R168 with the first
sentence of 4.2 now justified by 3.4 (proofs/LEMMA_F_PROOF_CLAUDE.md rounds 838, 842 (d)), G3 (round 758), G4 (R206,
round 843). To be copied in full in round 845.]

## 5. Groups with a rank-2 owner, cycles  [SOURCE: Lemma 5.1' and 5.2' (round 842 (c)), R169-R171, G1 (round 758).
To be copied in full in round 846.]

## 6. Assembly  [SOURCE: rule RC5 (Section 6 of LEMMA_F_PROOF_CLAUDE.md), G2 (round 758), round 842 (d). To be
copied in full in round 847.]

## Computer checks
R160, R173 (exhaustive d <= 6); RC5 on all reduced solutions sampled at d = 5, 6, 7 (rounds 757-758); A1' joint tests
(r841_rp.py: 69 of 69 at d = 5, 53 of 53 at d = 6); G4 census (r843_g4.py: 1505 models at d = 5, 2418 at d = 6, RC5
meets the feasible set in all).
