# Lemma F: assembled proof (pattern level, every field)

Status: PENDING AUDIT. Assembled in round 757 from R149, R154, R158, R164-R172. Steps marked GAP are not yet written
out in full; every lemma has a targeted all-model check listed under "Checks".

> **Audit status (round 839, queue item 6 closed).** Section 0 (full restrictions, two-cell group lemma, rules Z/D/O/S),
> R149 and Sections 1-4 were re-derived step by step (rounds 832-838). One gap was found: A1 (FAILED_APPROACHES F109),
> located in the first sentence of Lemma 4.2 (R168), which overlooks a typed group of the opposite type sharing the
> j-cell's other value. Proposed repair: the extended killer rule (the rank-2 owner takes w-bar whenever the typed owner
> g joins w to the child's j-cell); its admissibility carries over from 4.2; the remaining step (w not surrounded) meets
> the same kind of opposite-type sharing for w's third value and is open. Data: the repair rule is compatible with RC5 in
> all 64 dangerous models at d = 5 (r837_rule.py; the d = 6 run was stopped before finishing). Sections 5-6 were not
> re-derived in this package. Lemma F is computer-verified for d <= 6 (R160, R173); the general written proof is
> incomplete at A1.

## 0. Statement and reduction

Lemma F. Let T be an order-3 tensor over a field with support Z, whose first coordinate takes d values (the groups),
and suppose Q(T) = d is witnessed by a full restriction. If the support Z is tight, it has a perfect induced matching
(PIM): one cell per group, with pairwise distinct second and third coordinates, and no other cell of Z whose three
coordinates are all used.

Reduction (R149). A minimal counterexample is connected and every group has exactly two cells.

Pattern system (R154, R160). A full restriction determines value vectors b_v (for second-coordinate values v) and c_u
(third-coordinate values u) in F^d, group matrices M_p = sum over cells x of p of gamma_x b_x c_x^T, all diagonal with
independent diagonals, and an SDR (i_p) of their supports S_p. Its zero/nonzero pattern satisfies four rules, valid over
every field:
- (Z) case zeroing: by the two-cell group lemma (R154) every group is in a case: rank 2 with S_p = {i_p, j_p}, all four
  vectors of p supported in S_p; or rank 1 with S_p = {i_p} and type b (the b-vectors of p supported in {i_p}) or type c.
- (D) diagonal carrier: for i in S_p some cell x of p has b_x[i] c_x[i] != 0.
- (O) off-diagonal pairing: for k != l the two products b_x[k] c_x[l] of the cells of p are both zero or both nonzero.
- (S) the representatives i_p are distinct.
A reduced solution is a pattern satisfying (Z), (D), (O), (S). The theorem to prove is:

Theorem. Every reduced solution on a tight connected two-cell-group support yields a PIM.

Notation. P = rank-2 groups; for p in P the plane Pi_p = {i_p, j_p}; the owner q_p is the group with i_{q_p} = j_p.
A cell is vanishing if its b- or c-vector is zero. A non-vanishing cell of a type-c group is bad if its b-value is the
b-value of a non-vanishing cell of a type-b group, and dually. H_c: graph on b-values, one edge per type-c group and per
rank-2 group (its two b-values); H_b dually on c-values. Every value occurs in at most two cells, so components are paths
and cycles.

## 1. Single-group lemmas

Lemma 1.1 (typed vectors). A non-vanishing cell of a type-b group g has b-vector supported exactly on {i_g}; dually for
type c. (Z) and (D).

Lemma 1.2 (structure lemma, S1-S3). Let p in P with cells x, y and S_p = {i, j}.
(S1) If b_x is supported in {i} then c_y is supported in {j}; the same with b and c exchanged and with i and j exchanged.
Proof: b_x[j] = 0, so by (D) at j, b_y[j] c_y[j] != 0; (O) on the (j, i) entry pairs b_x[j] c_x[i] = 0 with
b_y[j] c_y[i], so c_y[i] = 0.
(S2) No cell has one vector exactly on {i} and the other exactly on {j}. Proof: if b_x on {j} and c_x on {i}, (S1) gives
c_y in {i} and b_y in {j}; (D) at j needs c_y[j] != 0. Contradiction.
(S3) At most one cell has a vector exactly on {i} (the i-cell) and at most one has a vector exactly on {j} (the j-cell,
also called degenerate); they are different cells. Proof: two i-cells would give, by (S1), vectors exactly on {j} in both
cells, and with (S2) a contradiction; the i-cell and j-cell coincide only in a mixed cell.
Both cells of a rank-2 group are non-vanishing (rank-2 rule of (Z) with (D)).

## 2. Sharing lemma

Lemma 2.1. If two groups g != h share a value, its vector is nonzero (when the cells are non-vanishing) and lies in the
allowed space of both cells: <e_{i_g}> for the relevant vector of a typed cell (Lemma 1.1, when the type matches the
coordinate), arbitrary for the other vector of a typed cell, Pi_p for a rank-2 cell. Consequences:
(a) A typed group shares a value with a rank-2 group p "across type" (type-b group sharing a b-value, type-c a c-value)
only if it is q_p (its index lies in Pi_p and differs from i_p).
(b) Two rank-2 groups p != r share a value only if their planes meet: r = q_p (shared vector on e_{j_p}, the j-cell of p
and the i-cell of r), p = q_r, the same owner (j_p = j_r, vector on e_j, j-cells of both), or S_p = S_r (2-cycle).

## 3. Segment and propagation lemmas

Lemma 3.1 (propagation, R158/R161). In a free type-c group g (both cells non-vanishing, not bad), the b-vectors at its two
values agree outside i_g ((O) on the (l, i_g) entries, c-vectors nonzero exactly at i_g), and one of them contains i_g
((D)). A forced group f (other cell vanishing or bad) pointing toward a value v through free groups puts i_f into the
support of the vector at v. Dually in H_b.

Lemma 3.2 (segment lemma, R166). A walk in H_c through free type-c groups between values of rank-2 groups p and r has all
its interior groups among {q_p, q_r}.

Lemma 3.3 (shielding). If p in P and q_p in P, then no typed group is a forcing source toward a value of p, no typed group
has cross contact with p, and no segment through typed groups joins a value of p to another rank-2 group.
Proof: indices of Pi_p are SDR indices of p and q_p, both rank 2: apply 3.1, 2.1(a), and 3.2 (a length-1 segment through
a typed q_r would need j_r in Pi_p with q_r typed, but j_r in Pi_p means q_r in {p, q_p}).

## 4. Groups with a typed owner (R164, R165, R168)

Lemma 4.1 (one-group lemma). Let p in P with typed owner q. Forcing toward values of p comes only from q (3.1 with
Pi_p = {i_p, j_p}); if p has no j-cell, both choices are admissible for the typed system except as fixed by one-sided
paths, and the Lemma of R164 shows a choice leaving the other values uncovered exists; if p has a j-cell (degenerate),
the non-j-cell is admissible (R165, including the cross-contact case where q's cell shares a value with the j-cell).

Lemma 4.2 (killers, R168). Let r be a child of p (q_r = p) taking its non-j-cell, with j-cell x_r. A value of x_r is taken
only directly by a cell of p (shared vector on e_{i_p}, so by S3 this cell is the i-cell of p) or through the typed owner
q of p (q joins a value of p's picked cell to the other value of x_r). x_r loses both values only if p picks its i-cell w
and q joins w's other value to x_r's other value (a killer). Then the other cell w-bar of p has vectors {i_p, j_p} and
exactly e_{j_p} (S1 and (O)), no forcing reaches it, no cross contact touches it, and p takes w-bar.
Several children: all killers are the i-cell of p, so taking w-bar protects every child at once; a child not killed by
w is unaffected by w-bar (w-bar has no vector on e_{i_p}).

## 5. Groups with a rank-2 owner, cycles (R167, R169-R171)

Lemma 5.1. Every off-cycle rank-2 group with a rank-2 owner, and every leaf of the owner forest, takes its non-j-cell.
Picks never collide: by 2.1(b) a value shared between rank-2 groups lies on the j-cell of the child and the i-cell of the
owner (or on j-cells of siblings); a picked non-j-cell is never the child side, and the owner side is the owner's i-cell,
which is picked only by a typed-owner group, and then 4.2 applies. The unpicked j-cell x of a shielded group p loses at
most one value: only its owner can take its values (3.3), each cell of the owner shares at most one value with x.

Lemma 5.2 (cycles). Owner cycles decouple from the typed groups (R170). Length >= 3: non-i-cells (R171). Length 2: a
pair-local choice exists on tight supports (R169; the only obstruction is the parity support
{(0,0,0),(0,1,1),(1,0,1),(1,1,0)}, not tight). Children of a cycle group c share only with its i-cell (2.1(b)); for
cycles of length >= 3 that cell is unpicked and its values are taken at most once (by the cycle predecessor), and the
children's picks (non-j-cells) do not touch it.
GAP G1: 2-cycles with attached children. Both planes of the pair are {i, j}, so a child's j-cell (vectors on e_i or
e_j) may share one value with each of the two pair groups; the pair-local choice must then also avoid taking both. The
data show a protecting choice always exists; a proof is not yet written.
Data (experiments/s22/r757_g1.py, d = 4 cap 3000, 2614 supports, r757_c.txt): 58435 occurrences of a 2-cycle with
children; in 17670 a child's j-cell touches both pair groups, and there 1 to 3 pair-local choices also protect every
child's j-cell (never 0); in the other 40765 every pair-local choice protects.

## 6. Assembly

Rule RC5: typed groups as in R158 (non-vanishing non-bad cell, orientation of H_c and H_b); leaves and off-cycle groups
with a rank-2 owner: non-j-cell; cycle groups: non-i-cell (length >= 3) or pair-local (length 2); off-cycle groups with
a typed owner and children: w-bar if their i-cell is a killer (4.2), otherwise the cell of 4.1.
Distinctness and inducedness: between rank-2 groups by 5.1, 5.2, 4.2; between rank-2 and typed groups only through
owners (2.1(a)) and orientation (3.1-3.3, 4.1); between typed groups by R158.
GAP G2: vanishing typed cells on paths that also carry rank-2 edges are handled as forced groups; the propagation
lemma covers them, but the bookkeeping is only sketched (as in R165).
GAP G3: a group with a typed owner whose children include both killed and non-killed ones, combined with the cross
contact case of 4.1: the shapes are compatible (w-bar has no vector exactly on e_k), written in R168 Step 4 only for one
child.

## Checks (all-model enumeration, experiments/s22/r752_enumlib.py)
- Lemma 1.2 (S2/S3) and rule RC5 on all classes: r757_all.py (round 757 results in SLICE_STRENGTH_FQ_CLAUDE.md).
- 3.2: r749_seg.py. 4.2: r753_pair.py (C1, C2). 5.2: r754_mut.py, r754_cyc.py, r755_rule.py. RC5 on the uncovered
  class: r756_chain5.py.

## Round 757 check results
experiments/s22/r757_all.py (all classes with at least one rank-2 group; rule RC5; structure lemma on every rank-2 group):
| d | supports | cap | models with rank-2 groups | RC5 meets feasible set | structure lemma S2/S3 (rank-2 groups) |
|---|---|---|---|---|---|
| 5 | 15484 | 400 | 4221758 | all (1 rank-2: 2627792, 2: 1114537, 3: 413536, >= 4: 65893) | 6370996 of 6370996 |
| 6 | 14367 | 300 | 3092170 | all (1: 1534295, 2: 1071671, 3: 350949, >= 4: 135255) | 5295903 of 5295903 |
(r757_b.txt, r757_a.txt.) Feasible set nonempty in all models.


## Round 758: closing G1 and G3

G1 (2-cycle {p, p'} on {i, j} with children). By S3 the cells with a vector exactly on e_i are x (the i-cell of p) and
y (the j-cell of p'), those exactly on e_j are x-bar (the j-cell of p) and y-bar (the i-cell of p'). A child r of p has
j_r = i, and its j-cell u can lose both values to the pair only if both vectors of u lie exactly on e_i (a vector not in
the plane {i, j} is shared with neither pair group, Lemma 2.1); then u shares its b-value with one of x, y and its c-value
with the other. Children of p' do the same with x-bar, y-bar. So a child of p is killed only by the pair choice (x, y)
and a child of p' only by (x-bar, y-bar), and each value slot of a pair cell serves at most one child. Finite check
(experiments/s22/r758_g1c.py): over all 53 abstract configurations (children using the allowed slots (x, y), (y, x),
(x-bar, y-bar), (y-bar, x-bar) as (b-source, c-source), plus all pair sharings of the remaining slots), a pair-local
choice protecting all children exists except in 2 configurations. Both contain a 6-cell sub-support that is not tight
(r758_g1d.py): for {(0,2,2), (0,3,3), (1,3,4), (1,4,2), (2,2,4), (3,4,3)} the sum of the tightness equations of cells
1, 3, 6 minus those of cells 2, 4, 5 gives alpha_3 = alpha_2. (Both realize the four rules locally, so tightness is
really used here, as in R169.) Hence on tight supports a protecting pair-local choice exists. G1 closed.

G3 (group p with typed owner q and several children). Every killer is the i-cell w of p (a killer shares a value with a
child's j-cell, whose vectors lie on e_{i_p}). If some child is killed, p takes w-bar; by R168 Step 4 its vectors are
{i_p, j_p} and exactly e_{j_p} (on the coordinate opposite to the route through q), so w-bar has no vector exactly on
e_{i_p} and shares nothing with any child, and a cross contact of q with w-bar would need its vector of the contact
coordinate exactly on e_{j_p}, which by the shape is the other coordinate: none. If no child is killed, p takes its R165
cell and every child's j-cell loses at most one value. G3 closed. Data (r758_g3.py; groups with typed owner and >= 2
children): d = 5: 8098 occurrences (7955 with two children, 143 with three), d = 6: 8870 (8252, 618); none had a killer,
so the killer branch with several children is supported by the argument only.

Remaining gap: G2 (vanishing typed cells on paths carrying rank-2 edges; bookkeeping as in R165).

## Round 758 (cont.): closing G2 (vanishing typed cells)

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

d = 7 check (r757_all.py, cap 60 per support, two independent runs r758_c.txt, r758_d.txt): 16653 supports, 827074
reduced solutions with rank-2 groups; RC5 meets the feasible set in all of them; the structure lemma holds for all 1681419
rank-2 groups.

## Round 832: Section 0 written out in full (audit package, queue item 6)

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

## Round 833: Sections 1-2 re-derived in full (audit package)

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

## Round 834: Section 3 re-derived (audit package), with one finding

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

## Round 835: finding A1 settled as a gap in the written proof (not a counterexample)

Search (experiments/s22/r835_a1.py = r757_all.py plus A1 detection; random tight connected two-cell-group supports with a
2-SAT-feasible PIM, all reduced models up to a cap): the A1 configuration (p rank 2 with rank-2 owner r = q_p, and a
typed group g = q_r whose two values in the type's coordinate are shared with a cell of p and a cell of r) occurs in
27876 of 1978186 models at d = 5 (14105 supports, r835_a1_d5.txt) and 25610 of 1381607 at d = 6 (12388 supports,
r835_a1_d6.txt). In every A1 model the RC5 rule set still meets the feasible set F (rank-2 choices extendable by some
admissible choice for the typed groups to a PIM). So Lemma F is not contradicted; the written proof is incomplete.
Where it breaks: in A1 the shared cell of p is its j-cell x (b_x on {j_p}), and x's b-value is shared with the typed
group g, not with the owner. Lemma 5.1 ('the unpicked j-cell of a shielded group loses at most one value: only its
owner can take its values') and the assembly statement 'between rank-2 and typed groups only through owners' both use
3.3 (iii) for this case. Concretely x can lose its b-value to g's pick and its c-value to a pick of the group of its
c-partner z; the analysis gives c_x[j_p] != 0 (by (S1) and (D) at j_p) and restricts z: z cannot be in r unless
c_x is on {j_p}, not in a type-c group (its index would be j_p = i_r), and a rank-2 z must be a sibling (same owner)
or the 2-cycle partner; but z in a type-b group (sharing a c-value, which is not a cross-type contact) is not excluded.
So the typed choices of RC5 (R158 orientation) must be shown to avoid picking both x's b-partner in g and its c-partner,
which the written proof does not do. Status of Lemma F: the proof as written has this gap (F109); the statement is
supported by the all-model checks (round 757, and the A1 models above).

## Round 836: A1 refined (repair not yet achieved)

The round-835 detector counted typed groups g = q_{q_p} with any cells; the segment lemma concerns free g (both cells
non-vanishing and not bad). Refined data (experiments/s22/r836_a1b.py, d = 5, 9033 supports, 1267343 models): A1 with
free g occurs in 1120 models; in all of them the shared cell of p is its j-cell (vector on {j_p}), confirming the
round-834 derivation; the partner z of that j-cell in the other coordinate is: none 300, the owner r 565, another rank-2
group 152, and a typed group of the opposite type (type b when g is type c, and dually) 103. The last case is exactly
the one the written proof does not control (the j-cell could lose both values to typed picks). RC5 still meets the
feasible set in all 1120 models. (r836_a1.py without the free condition: 28986 models, shared cell a j-cell in 6430;
the non-free cases are outside the segment lemma and need no repair.)
Repair target (precise). In A1 with g free and z in a typed group h of the opposite type, show that the typed choices
(R158 orientation of H_c and H_b) can be made so that g does not pick its cell at the value of p's j-cell x or h does
not pick z. The two choices live in different graphs (g in H_c, h in H_b when g is type c), so the R158 argument, which
orients each graph independently, must be extended by a compatibility step for this pair.

## Round 837: a candidate repair rule for A1 (tested, not yet proved)

Rule A1-R. In the A1 configuration with g free, let g pick its cell away from the value of p's j-cell (its cell at the
value shared with r = q_p).
Test (experiments/s22/r837_rule.py, d = 5, 14310 supports): 64 dangerous A1 models (the j-cell's other partner z in a
typed group h of the opposite type: 28 with g of type c, 36 with g of type b). In all 64 there is a perfect induced
matching consistent with the RC5 rank-2 choices in which g picks away from p's j-cell value; also one in which h does
not pick z, and one with both. So Rule A1-R is compatible with RC5 in all tested dangerous models.
Why it should hold (sketch, to be completed with Section 4): g = q_r is the typed owner of r, so r falls under
Section 4 (groups with a typed owner); g's cell away from p's j-cell value shares its value with a cell w of r, and
the Section 4 rule for r (R165 cell, or w-bar when the i-cell is a killer) has to be checked to leave w unpicked when
g picks away; then g's choice is fixed by r's, not by the R158 orientation, and the j-cell of p keeps its value in g's
coordinate. Writing this out needs the Section 4 statements, which are next in the audit.

## Round 838: Section 4 and the location of A1

Re-reading Section 4 with Sections 1-3 in hand. In Lemma 4.2 (R168) the roles are: a child (our p) with j-cell x,
its rank-2 owner (our r = q_p), and the typed owner of that owner (our g = q_r). A1 is exactly the configuration of
Lemma 4.2: 'q joins a value of the owner's picked cell to the other value of x'. So A1 is not an omission of Section 4
as a whole; the gap sits in the first sentence of 4.2:
  'A value of x_r is taken only directly by a cell of p or through the typed owner q of p.'
This sentence relies on 3.3 (iii) and 2.1, which control typed groups sharing a value with x across type (they would be
the owner, rank 2) and segments through typed groups; it does not control a typed group h of the OPPOSITE type that
shares x's other value in the coordinate that is not h's type coordinate (for g of type c: h of type b sharing x's
c-value). 2.1 gives no constraint there ('arbitrary for the other vector of a typed cell'). This is the dangerous
sub-case found in round 836 (103 models at d = 5).
Repair strategy (Rule A1-R is the right one, and matches 4.2's own fix): keep g from taking x's value. g takes x's
value exactly when the owner r picks the cell w that shares a value with g's other cell (then g's other cell is
blocked). 4.2's killer rule already makes r take w-bar when w is a killer, i.e. when w itself takes x's second value.
The extended rule: r takes w-bar whenever g joins w to x (A1), regardless of who would take x's second value. What
must then be proved is that w (unpicked) is not surrounded and that w-bar is admissible: 4.2's argument for w-bar
(vectors forced to {i_r, j_r} and e_{j_r} by S1 and (O), no forcing reaches it, no cross contact) carries over
verbatim, since it does not use who takes x's second value. The surround check for w: w's group value is covered by
w-bar, its value shared with g is covered by g's picked cell; its third value must stay uncovered. This last check is
not in the written proof and is the precise remaining step of the repair.
Status: A1 reduced to one surround check (w not surrounded when r takes w-bar in A1). Data: Rule A1-R compatible in all
64 dangerous models at d = 5 (r837_rule.py); d = 6 run in progress (experiments/s22/r838_rule_d6.txt).

## Round 839: the remaining surround check, partial analysis

With r taking w-bar, w loses its group value (to w-bar) and its b-value (to g's cell y_g). Its c-value c_w is shared with
at most one other cell u. If u is in a type-c group, c_w is on {i_u} and lies in S_r = {j_r... } (i.e. {i_r, j_r}); as
i_u != i_r, i_u = j_r = i_g, so u is a cell of g; u is not y_g (linearity), so u = x_g, which is unpicked: w is safe.
If u is in a rank-2 group, 2.1(b) restricts it to the owner/sibling/2-cycle relations of r. If u is in a type-b group
(sharing a c-value, which is not a cross-type contact), nothing in Sections 1-4 controls u's pick: the same
opposite-type sharing as in A1 itself. So the repair moves the gap one step; a general compatibility lemma between the
orientations of H_b and H_c (opposite-type sharings are the only links between the two orientation problems) is needed.

## Round 840: the repair must act on the opposite-type group (F110)

Rule A1-R and the extended killer rule are false as stated (F110). The surviving candidate is Rule A1-R': the typed group
h of the opposite type whose cell z shares the j-cell x's other value picks its other cell. It holds in all 65 dangerous
models at d = 5. In orientation terms: h lies in the other orientation graph (H_b when g is of type c), and A1-R' asks
that its orientation avoid z; R158 orients H_b and H_c independently, so A1-R' is exactly a compatibility constraint
from the rank-2 side on H_b. To prove: in A1 the H_b orientation can always be chosen with h avoiding z (z's group h is
free or forced, and a forcing toward z would have to come from a group whose index lies in the support of c_x, which
is in {i_p, j_p}: by 3.1 such a forcing source would be p's own index set, i.e. a rank-2 group, not a typed one).

## Round 841: proof of Rule A1-R' (closes the dangerous A1 sub-case, PENDING AUDIT)

Setting (A1, dangerous sub-case; g of type c, the type-b case is dual). p in P with rank-2 owner r = q_p; g = q_r free
of type c; p's j-cell x has b_x on {j_p}, its b-value shared with a cell of g; x's c-value gamma is shared with a cell z
of a type-b group h, with other cell z'. Write c_gamma for the c-vector at gamma (common to x and z).
Fact 0 (round 835): c_gamma is supported in Pi_p and c_gamma[j_p] != 0 ((S1) and (D) at j_p).
Fact 1: h is not forced toward z, and z is not bad. z is not bad: the value gamma already lies in x and z, and a value
lies in at most two cells. If z' vanishes, dual 3.1 (forced end) puts c_gamma on {i_h}; with Fact 0, i_h = j_p, so
h = q_p = r, which is rank 2: contradiction. If z' is bad, dual 3.1 gives i_h in supp c_gamma within {i_p, j_p}; i_h != i_p
(SDR), so again h = r: contradiction. (If z vanishes, h must pick z' and A1-R' holds trivially.)
Lemma A1'. Let sigma = gamma - h = g_1 - v_1 - g_2 - ... - g_k - v_k be the maximal walk in H_b from gamma through
h along free type-b groups (v_k the first vertex after which the walk stops: a path end, a rank-2 value, or a vertex
whose next group is forced). Then:
(a) no v_t with t >= 1 is a value of a rank-2 group;
(b) no forced group adjacent to v_k is forced toward gamma (its admissible cell is not at v_k);
(c) sigma is not closed into a cycle of typed groups.
Hence orienting every g_t toward v_t (away from gamma) is consistent with the R158 orientation of the rest of H_b, and
gamma is covered by no typed pick.
Proof. (a) A walk through free type-b groups from gamma (a value of p) to a value of a rank-2 group p' is a segment
(3.2 dual): its groups lie in {q_p, q_p'}; q_p = r is rank 2, so all of them equal q_p' and k = 1, h = q_p', i_h = j_p'.
The c-vectors at gamma and v_1 agree outside i_h (3.1 dual); j_p is in supp c_gamma and j_p != i_h (else h = r), so
j_p lies in supp at v_1, within Pi_p' = {i_p', j_p'}. j_p = j_p' would give q_p' = r, rank 2, against q_p' = h typed; so
j_p = i_p', i.e. p' = r and h = q_r = g. But g is type c and h type b: contradiction. (p' = p is the case q_p' = r.)
(b) A forced group f adjacent to v_k whose admissible cell is at v_k pushes i_f into the support at v_k (3.1 dual,
forced end) and, through g_k, ..., g_1 (indices distinct from i_f), into supp c_gamma within {i_p, j_p}; i_f != i_p, so
i_f = j_p and f = r, rank 2: contradiction.
(c) gamma has degree 2 in H_b, its two edges being h and p's edge; a closed walk through typed groups back to gamma
would have to use p's edge.
Consequently the only rank-2 vertex of sigma is gamma itself, and gamma is not covered by p (p takes its non-j-cell by
5.1, and p's other cell has a different c-value). If p lies on an owner cycle of length >= 3 and picks x, then gamma is
covered by x and A1' is what keeps z unpicked (distinct c-values); a 2-cycle is impossible here (r = q_p and p = q_r
would make g = q_r = p rank 2). With A1-R' the unpicked j-cell x keeps its c-value uncovered, so it
is not surrounded, which is exactly the missing step of the first sentence of Lemma 4.2 (round 838).
Compatibility with the rank-2 rules. The rank-2 rules of Sections 4-5 constrain H_b only through rank-2 values (which
must be left uncovered or are covered by the rank-2 picks themselves) and through cross contacts of typed groups (a
type-b g_t sharing a b-value with a rank-2 p'' is q_p'' by 2.1(a); R165 makes p'' take its contact-free cell whatever
g_t picks, and its contact cell x'' then needs only its c-value, a rank-2 value, uncovered). By (a) no such rank-2
value lies on sigma except gamma, so reorienting sigma away from gamma changes none of these constraints. Two dangerous
configurations never compete for one walk sigma: the other one's gamma* is a rank-2 value, excluded by (a).
Data (experiments/s22/r841_rp.py, joint test: all opposite-type groups h of all dangerous configurations of a model
forced to avoid z at once, rank-2 groups by RC5): d = 5, seed 8410, 14950 supports: 69 dangerous models, a PIM exists
in all 69 (also per single h: 69 of 69); output r841_d5.txt. d = 6 (round 842 rerun after the background job was killed; seed 8411, 500 s, 9774 supports): 53 of 53 dangerous models
admit a PIM, jointly and per h (r841_d6.txt).
Status: gap A1 (F109) is closed in the written proof, PENDING AUDIT; Sections 5-6 must still be re-read with A1' in
place (next round).

## Round 842: a general walk lemma, Section 5 re-derived with it, and one item left in Section 6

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

(c) Section 5 re-derived. Lemma 5.1' (j-cell protection). Let p be rank 2, off any owner cycle, with rank-2 owner r,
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
Lemma 5.2' (cycles). For an owner cycle of length >= 3 each group c takes its non-i-cell. Every plane Pi_c consists of
SDR indices of rank-2 groups and q_c is rank 2, so the walk lemma applies with no exceptional case to every value of
every cycle cell and every child j-cell: all typed walks from these values are oriented away. The rank-2 interactions
are those of R171 and 5.1' (a sibling on the cycle picks its non-i-cell, which may be its j-cell and cover a value of
x; then x's other value has partner w_r, unpicked since r takes its non-i-cell, or a typed partner with a non-exceptional
walk). 2-cycles: G1 (round 758) handles the rank-2 sharings; typed partners of child j-cells and pair cells are
non-exceptional (both planes are {i, j}, owners rank 2), so oriented away.
Disjointness: each non-exceptional walk contains exactly one rank-2 value (its start), so walks from different starts
are disjoint and the reorientations of (a) commute.

(d) Section 6, re-read. Picked rank-2 cells of groups with a rank-2 owner: their non-j-cell has no vector exactly on
{j_p} (S3), so no exceptional walk starts there; typed walks from its values are oriented away (distinctness). Groups
with a typed owner: R164, R165 and Lemma 4.2 (now with its first sentence justified by the walk lemma: a value of a
child's j-cell is taken through typed groups only via a non-exceptional walk, which is oriented away, or via the
exceptional q, which is 4.2's killer route). Typed groups among themselves: R158 (2).
Item left (G4): R164/R165 are stated for one rank-2 group with a typed owner; when two rank-2 groups p, p'' both have
typed owners and a typed segment (length <= 2, groups in {q_p, q_p''}) joins their values, the two R164 choices
interact. The written proof (4.1) asserts the extension without proof. G4 is not related to A1; it is the next step.
Status of item 7: A1 closed (R204 plus this round's walk lemma, R205); Section 5 re-derived; Section 6 has the item G4.

## Round 843: item G4 proved (two typed-owner rank-2 groups joined by a typed segment)

Setting. p != p'' rank 2 with typed owners q = q_p, q'' = q_p'' (i_q = j_p, i_q'' = j_p''); a walk of free typed
groups, all of one type (type c, walk in H_c on b-values; type b is dual), joins a b-value a of p (cell u) to a b-value
a'' of p'' (cell u''). By the segment lemma its groups lie in {q, q''}, so its length is 1 or 2.
Lemma G4. (1) Length 1: q = q'' (p, p'' are siblings) and u, u'' are the j-cells of p, p'' (b-vectors exactly e_j,
j = j_p = j_p''). (2) Length 2: the walk is crossed, u - q'' - v - q - u'', the joined cells are the j-cells, and the
middle vector has support {j_p, j_p''}. (3) In both cases, with p and p'' on their non-j-cells (Lemma 4.1), the typed
groups of the walk have an admissible choice leaving neither u nor u'' surrounded, and this choice is local (it does not
affect anything outside the walk).
Proof. Vectors at the two values of a free type-c group agree outside its index (3.1).
(1) g in {q, q''}, say g = q: supp(a) minus {j_p} = supp(a'') minus {j_p}. supp(a) lies in {i_p, j_p}; i_p is not in
Pi_p'' (i_p = j_p'' would make q'' = p rank 2; i_p = i_p'' is excluded by (S)), so supp(a) = {j_p} and supp(a'') lies in
{j_p}: j_p is in Pi_p'', j_p != i_p'' (q typed, p'' rank 2), so j_p = j_p'' and q = q''. The cells with a vector
exactly e_j are the j-cells (S3).
(2) Order u - g1 - v - g2 - u''. If g1 = q (the uncrossed order): i_p in supp(a) would pass to v (i_p != j_p) and to a''
(i_p != j_p''), impossible as above; so supp(a) = {j_p}, supp(v) lies in {j_p}; symmetrically supp(v) lies in {j_p''};
j_p != j_p'' (q != q''), so the vector at v is zero and the cells of g1, g2 at v vanish, against freeness. So g1 = q''
(crossed). The same argument gives supp(a) = {j_p}, supp(a'') = {j_p''}; then j_p is in supp(v) (j_p != j_p'') and
supp(v) minus {j_p} = supp(a'') minus {j_p} = {j_p''}: supp(v) = {j_p, j_p''}.
(3) Coverage of the j-cells. u is unpicked (p takes its non-j-cell; Lemma 4.2's killer would need q's H_c edge to
join p's i-cell to a child's j-cell, but q's two b-values are on the walk, at j-cell values or at v, so there is no
killer at p through this edge; the same for p''). u's group is covered. u's c-vector lies in Pi_p, contains j_p (it is
not exactly e_{i_p}, by S2). Its c-partner is: a sibling's j-cell (unpicked), a cell of q (cross contact, q type c with
c-vector e_{j_p}), or a type-b cell, whose H_b walk is non-exceptional by the walk lemma (R205: supp c_u contains only
i_p (rank 2) and j_p = i_q (type c); the exceptional case would need {j_p} = {i_p'} with p' = q, typed): oriented away.
So u's c-value is covered only by a cell of q sharing it (cross contact); dually u'''s c-value only by a cell of q''.
Length 1: q has cells X (b at u) and Y (b at u''). Whichever cell q picks, it covers the b-value of one j-cell and the
c-value of at most the other one (X can share its c-value with u'' only, Y with u only, by linearity): each j-cell keeps
one value. Length 2: q'' has Y1 (at u), Y2 (at v); q has X1 (at v), X2 (at u''). Admissible pairs: (Y1, X1),
(Y2, X2), (Y1, X2). (Y1, X1) leaves u'' uncovered in b and is safe for u unless X1 shares u's c-value; (Y2, X2) is safe
for both unless Y2 shares u'''s c-value; if both happen, (Y1, X2) is safe: u's c-value lies only in u and X1, u'''s only
in u'' and Y2, both unpicked; X1, Y2 keep v uncovered; the c-values of Y1 and X2 are on e_{j_p''} and e_{j_p}, distinct.
Locality: the walk lies between the edges of p and p'' in H_c, whose picks point away from a and a'' (non-j-cells), so
the walk's vertices a, v, a'' are constrained only by its own groups. A forced typed group on such a walk points toward a
value of exactly one of p, p'' and is its owner (round 758 G2 (b)), so it is R164's one-forcing case for that group and
does not couple p with p''.
Data (experiments/s22/r843_g4.py, r843_g4b.py; random tight connected supports, all reduced models up to cap 200):
G4 occurs in 1505 models at d = 5 (7581 supports, r843_d5.txt) and 2418 at d = 6 (10409 supports, r843_d6.txt); RC5
meets the feasible set in all of them. Predictions (1), (2) hold in all 889 length-1 and 582 length-2 occurrences of a
fresh d = 5 run (5822 supports, r843_pred_d5.txt).
Status: G4 closed. With rounds 832-843 every step of Sections 0-6 has been re-derived (A1 by R204, R205; G4 by R206);
Lemma F: proof complete as written, PENDING AUDIT (ready for audit).
