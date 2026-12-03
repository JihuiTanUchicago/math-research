# Lemma F: assembled proof (pattern level, every field)

Status: PENDING AUDIT. Assembled in round 757 from R149, R154, R158, R164-R172. Steps marked GAP are not yet written
out in full; every lemma has a targeted all-model check listed under "Checks".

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
