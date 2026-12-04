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
fixed order. (2) The reduction preserves the parameter exactly, so the ETH lower bound n^{Omega(r)} transfers; together
with R141 (n^{O(q r^3)} over F_q) this pins the dependence on r between r and r^3 in the exponent for sparse inputs of
unbounded order over fixed finite fields... (R141 is stated for fixed order 3; for order m it gives n^{O(q m r^m)}, so
the bracket is only for fixed order and does not apply to this family.)

## Plan (rounds 857-865)
1. Fixed order 3 or 4: look for a family with Q equal to a W[1]-hard parameter (candidates: induced-matching type
   quantities on supports where an order-3 upper bound of induced type holds, e.g. C642 classes with unbounded degree;
   or Q = nu for k-partite structures built from multicoloured clique with a free factor at order 4, using R119's bound
   with a free leg and showing the lower bound by an explicit restriction).
2. FPT side: over F_q at fixed order, is there a kernel? (Generic subrank ~ sqrt n shows no flattening-rank kernel.)
