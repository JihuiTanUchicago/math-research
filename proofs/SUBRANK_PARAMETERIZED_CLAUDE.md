# Parameterized complexity of subrank (queue item 10, from round 856)

Status: PENDING AUDIT.

Question (C658, OPEN_PROBLEMS). Is deciding Q(T) >= r fixed-parameter tractable in r (time f(r) poly(size)), or
W[1]-hard? Known in this repository: for fixed q and r, time n^{O(q r^3)} over F_q (R141); for 3-tensors over F_q tensor
RANK is FPT in the rank (Yang, arXiv:2405.11699); no parameterized result on subrank found (web search 2026-12-04).

## R210: W[1]-hardness and an ETH lower bound for sparse tensors of unbounded order (every field)

Input: an order-m tensor given by the list of its nonzero entries (all equal to 1), and r. Parameter: r.
Theorem. Deciding Q(T) >= r is W[1]-hard, and under ETH it has no f(r) N^{o(r)} algorithm (N the input size), over every
field, already for 0/1 tensors whose support has one entry per 'hyperedge' with a private index in the last leg.
Proof. Reduction from Independent Set (W[1]-complete in k; no f(k) n^{o(k)} algorithm under ETH). Given a graph
G = (V, E), V = {1, ..., n}, E = {e_1, ..., e_m}, build the order-(m + 1) tensor
  T_G = sum over v in V of  e_{a_1(v)} (x) ... (x) e_{a_m(v)} (x) e_v,
where for the leg l (edge e_l) a_l(v) = 0 if v is an endpoint of e_l and a_l(v) = v otherwise; the last leg is the
private index v. Two support elements (of v != w) agree in leg l iff a_l(v) = a_l(w), i.e. iff both are endpoints of
e_l, i.e. iff vw = e_l. So a set of support elements pairwise distinct in the first m legs is exactly an independent set
of G. By R119 (free-factor matching bound, the last leg is free: every support element has its own index there),
Q(T_G) <= the largest such set = alpha(G); and an independent set S gives the restriction that keeps the coordinates
used by S in each leg (its elements are pairwise distinct in every leg, and every other support element has its
private index outside S), so Q(T_G) >= alpha(G). Hence Q(T_G) = alpha(G) over every field. The input has n entries of
m + 1 coordinates (size O(nm)), and r = k. QED.
Remarks. (1) The order grows with the instance; for fixed order m + 1, hypergraph tensors with private indices give
Q = nu (R119), and m-dimensional matching is FPT in the solution size, so this family cannot show W[1]-hardness at
fixed order. (2) The reduction preserves the parameter exactly, so the ETH lower bound n^{Omega(r)} transfers to this
unbounded-order family. R141's upper bound n^{O(q r^3)} is for fixed order 3 and does not apply here.

## Plan (rounds 857-865)
1. Fixed order 3 or 4: look for a family with Q equal to a W[1]-hard parameter (candidates: induced-matching type
   quantities on supports where an order-3 upper bound of induced type holds, e.g. C642 classes with unbounded degree;
   or Q = nu for k-partite structures built from multicoloured clique with a free factor at order 4, using R119's bound
   with a free leg and showing the lower bound by an explicit restriction).
2. FPT side: over F_q at fixed order, is there a kernel? (Generic subrank ~ sqrt n shows no flattening-rank kernel.)

## Round 857: fixed order, what the known exact-value families can and cannot do

Observation. Every family in this repository where Q is known exactly gives an FPT parameter at fixed order:
(i) free leg with private indices (R119): Q = nu of a k-partite k-uniform hypergraph; k-dimensional matching is FPT in
the solution size (colour coding), so Q >= r is FPT on this family; (ii) degree-2 tight supports (R143 for no claws,
C642 in general, R136): Q = nu_ind of a bounded-degree structure, FPT in the solution size (bounded degree);
(iii) W-sums (R142), odd cycles (R139): bounded degree as well. A W[1]-hardness proof at fixed order therefore needs a
new family with unbounded value degree and a matching upper bound for Q. The free-leg bound R119 with SHARED free-leg
values does not help directly: it still counts elements distinct in the non-free legs (3-dimensional matching at
order 4), while the lower bound needs distinctness in all legs; the gap between the two is where hardness would have
to come from.
Possible FPT route (from Chen-Ye, arXiv:2506.16132): if Q(T) < r then partition rank and geometric rank of T are at most
f(r) (fixed order). An FPT algorithm would then have to decide Q(T) >= r on tensors of slice rank <= f(r), which still
have unbounded dimensions (e.g. e_1 (x) I_n has slice rank 1); a structural normal form for bounded slice rank over F_q
(finitely many 'types' of the matrix pencils involved, up to the action used by restrictions) would give a kernel.
Next rounds: (1) test whether Q(T) >= r for slice rank <= s reduces to a bounded-size instance for s = 1 (T = e_1 (x) M
plus nothing: Q = 1 when nonzero; T = x (x) M + y (x) N: Q depends on the pencil (M, N), which over F_q has a Kronecker
canonical form with boundedly many block types up to multiplicities, giving an FPT rule for slice rank 2 in one
direction); (2) generalise to slice rank s via pencils of s matrices (wild in general, so the argument must use only
what a restriction to <r> sees).

## Round 858

(a) Chen-Ye (arXiv:2506.16132), from the abstract (formal statements not fetched): for fixed order, the geometric rank
is bounded by a function of the subrank over a field extension of bounded degree (mild characteristic condition) and
over every algebraically closed field; for ORDER THREE over ANY field, GR(T) <= a quadratic polynomial in Q(T); they also
derive upper bounds for partition rank and analytic rank in terms of subrank. With Q <= GR <= SR (KMZ) this puts Q, GR
(and, through their partition-rank bound, SR) within polynomial factors of each other at order 3.

(b) Slice rank <= 2 (and in general): since Q(T) <= SR(T), a tensor of slice rank s has Q <= s, so for s < r the answer
is 'no' and for r <= s <= s0 the threshold r is bounded by s0; R141 then decides Q >= r over F_q in time n^{O(q s0^3)},
polynomial for fixed s0 but not FPT in r. The Kronecker form of a two-matrix pencil is not needed for this; it would only
matter for an FPT algorithm whose dependence on n is uniform, which the bounded-slice-rank structure alone does not give
(e_1 (x) I_n has slice rank 1 and unbounded dimensions; a restriction to <r> uses r-dimensional quotients only, so the
question is whether those quotients can be enumerated in f(r, q) poly(n) time).
Consequence for the FPT question at order 3 (from Chen-Ye plus Q <= SR): Q(T) >= r is guaranteed once SR(T) is larger
than the partition-rank bound at r - 1, and impossible once SR(T) < r; the hard instances are those of slice rank
between r and poly(r). Deciding slice rank is itself NP-hard (R100), so this is a structural statement, not yet an
algorithm.

(c) Bounded degree gives FPT for nu_ind (used in the Round 857 observation). If every coordinate value lies in at most
D cells, picking a cell x into an induced matching forbids only cells sharing a value with x (at most 3(D - 1)) and
cells w for which some third cell y would be surrounded by {x, w} (y shares a value with x and with w: at most
3(D - 1) choices of y and at most 2(D - 1) choices of w for each): at most c(D) cells. Hence a greedy choice finds an
induced matching of size k whenever the support has more than (c(D) + 1) k cells... only if the remaining picks are not
forced into surround conflicts with three picks; with surround conditions involving three picks (y with its three
values in three different picks) the greedy argument needs the forbidden set of a PAIR of picks; the number of cells
y adjacent to two given picks is bounded, so the 'kill' set of each new pick relative to all previous picks is at most
c'(D) k. Taking N > c''(D) k^2 cells gives a size-k induced matching greedily; otherwise the support has O(k^2) cells
and brute force takes f(k) time. So nu_ind >= k is FPT in k on supports of bounded value degree.

## Round 859: one concrete fixed-order attempt (F113) and closing
Copy construction (u, v, u) for bipartite induced matching: Q = rank of the biadjacency matrix (F113), so it is
polynomial. Item 10 is closed early (4 of 10 rounds): R210 and the structural remarks are in the paper (Proposition
prop:r210 and the paragraph after it).

## Auditor revision (2026-12-05, run 34): R210 and Round 858 (c)

Second AI audit (same model family as the author, not an independent human review): no gap found in R210. Details:
audits/AUDIT_SUBRANK_PARAMETERIZED_CLAUDE.md. No statement above is changed; two clarifications.

1. R210, upper bound. The result used is Theorem A of proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md (Q(T) <= m(T) for every
   order k + 1 and every field), which is stated and proved there for arbitrary k, so the growing order m + 1 is
   covered; Theorem B (Q = nu) is not needed. Conventions used implicitly: G is simple (no loops), the vertices are
   1, ..., n so that the value 0 is not a vertex, and m >= 1 (the reduction may assume at least one edge; the edgeless case is a
   degenerate order-1 tensor and is not needed).
2. Round 858 (c), clean version of the greedy argument (the text above corrects itself midway). Let every value lie
   in at most D cells and let P be an induced matching. A cell x outside P cannot be added only if (i) x shares a value
   with a cell of P, at most 3(D - 1)|P| cells, or (ii) some cell y outside P + {x} has all three values among those
   of P + {x}; since P is induced, y uses a value of x, and since y != x, y uses a value of some p in P; there are at
   most 3(D - 1)|P| such y and at most 3(D - 1) cells x sharing a value with each. So at most
   c(D)|P| cells are forbidden, c(D) = 3(D - 1) + 9(D - 1)^2, and a support with more than (c(D) + 1) k cells has an
   induced matching of size k: the bound is linear in k (the k^2 above is correct but not needed). Otherwise the
   support has at most (c(D) + 1) k cells and brute force decides nu_ind >= k in time depending on k and D only.
   Tested on 400 random supports with D in {2, 3} (audits/scripts/audit_segre_r210.py, part 4).
