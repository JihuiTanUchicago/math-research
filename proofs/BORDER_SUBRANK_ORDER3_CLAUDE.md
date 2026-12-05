# Item 22: complexity of border subrank at order 3 (started round 932)

## Known
- Order >= 4: NP-hard (R219, free corollary of R119).
- Order 3, degree-two tight supports: border subrank can exceed nu_ind (<2,2,2>: 3 > 2), so the subrank route (C642) does
  not transfer.
- R100/R103/R107: for the graph tensors T_G (one private vertex per edge, constant-sum antichain labelling), slice rank
  and geometric rank equal VC(G), for all nonzero coefficients on the R107 class. Geometric rank is an upper bound for border
  subrank (KMZ), so border Q(T_G) <= VC(G); also border Q(T_G) >= Q(T_G) >= nu_ind-type lower bounds.

## Candidate
If border Q(T_G) = VC(G) for the R100 graph tensors, border subrank of order-3 {0,1} tensors is NP-hard (vertex cover on
cubic graphs), even hard to approximate within 100/99 - eps. Lower bounds on border subrank come from degenerations; a
combinatorial degeneration of supp T_G to a matching of size VC(G) would suffice (BCS97 Prop. 15.30). For bipartite G,
VC = nu (Konig) and a matching already gives the lower bound; the question is non-bipartite G (triangle: VC = 2, nu = 1).

## Plan
933: reconstruct the R100 construction for small G (triangle, C_5, K_4); search combinatorial degenerations of supp T_G to
matchings by integer weights (u_1, u_2, u_3) (small ILP/SAT search), and compare the largest size with VC(G).
934-936: if the combinatorial degeneration matches VC on small graphs, try a general construction (for an odd cycle, then
for any graph via a minimum vertex cover); if not, try non-combinatorial degenerations for the triangle by hand.
937-941: write-up, review.

## Round 933: C932 is false (triangle)
R100 construction (experiments/s22/r555_graph.py): a 3-coloured graph G gives one cell per edge uv, with u's index in
coordinate colour(u), v's index in coordinate colour(v), and a private index in the third coordinate. For the triangle
a (colour 0), b (colour 1), c (colour 2): cells (a, b, p1), (p2, b, c), (a, p3, c). Relabel coordinate 1 {a -> 0, p2 -> 1},
coordinate 2 {b -> 0, p3 -> 1}, coordinate 3 {c -> 0, p1 -> 1}: the cells become (0,0,1), (1,0,0), (0,1,0), the W tensor.
Border subrank of W is 1: border subrank >= 2 would put <2> (whose GL_2^3-orbit is dense in C^2 (x) C^2 (x) C^2) in the
orbit closure of W, forcing the orbit closures to coincide, but the orbit of W is not dense (W is a degeneration of <2>,
not conversely). So border Q(T_triangle) = 1 = nu(triangle) < VC(triangle) = 2 = GR(T_triangle). C932 is false; geometric
rank is not tight for border subrank on graph tensors. (The asymptotic subrank of W is about 1.89 by Strassen, so the
three parameters 1 < 1.89 < 2 all differ.)
Consequence: on graph tensors border Q may equal the matching number nu(G) (lower bound: a matching of G gives an induced
matching of supp T_G, since every other cell has a private coordinate), which is polynomial, so graph tensors cannot give
hardness of border subrank. Recorded as F123.
Next (934): look for order-3 classes where border subrank equals an NP-hard combinatorial quantity with both bounds
available: e.g. tensors whose support is a tight set with a known combinatorial degeneration structure; or prove the
negative statement 'border Q(T_G) = nu(G)' for graph tensors (would be a clean theorem, but gives no hardness).

## Round 934: no order-3 class found; item 22 closed
(i) Flattening the order-4 T_H of R219 (merge coordinates 1 and 2) gives T' = sum_e (u_{e1} (x) u_{e2}) (x) u_{e3} (x) w_e, an
order-3 tensor of the form 'bipartite graph with private indices' (pairs (e1, e2) versus e3, private w_e): by Theorem TH with
k = 2, Q(T') = border Q(T') = the bipartite matching number of that graph, computable in polynomial time. Flattening destroys
hardness.
(ii) Any order-3 tensor with a private index per cell is of this form, so R119 (k = 2) makes its (border) subrank a bipartite
matching number: polynomial.
(iii) The combinatorial-degeneration lower bound has no matching upper bound on a hard class: geometric rank fails on graph
tensors (F123), and on degree-two tight supports border subrank exceeds nu_ind (<2,2,2>).
No candidate class; item 22 closed (F124). The complexity of border subrank at order 3 remains open.

## Auditor revision (2026-12-05, audit run 35)
Second AI audit (audits/AUDIT_BORDER_SUBRANK_ORDER3_CLAUDE.md): no gap found. Nothing above was changed. Remarks:
1. "Known", first line: R219 is recorded in the registry (round 939) as a duplicate of R121(a); same statement.
2. Round 933, border subrank of W: an equivalent argument without density, valid over every algebraically closed
   field: Cayley's hyperdeterminant satisfies Det((A, B, C) T) = (det A det B det C)^2 Det(T), so it vanishes on the
   closure of {(A, B, C) W}, since Det(W) = 0, while Det(<2>) = 1.
3. Round 933: nu_ind(supp T_G) = nu(G) exactly (a set of cells is an induced matching iff its edges are pairwise
   disjoint). So nu(G) <= Q(T_G) <= border Q(T_G) <= VC(G); equality with nu(G) is proved for bipartite G and for the
   triangle only.
4. Round 934 (ii): read "a private index per cell" as "a private index in the same coordinate for every cell".
   The graph tensors T_G have private indices in varying coordinates and are not covered by (ii). For the fixed
   coordinate case a proof independent of Theorem TH: Q >= nu(B) by the induced matching; a vertex cover of the
   bipartite multigraph B gives slice rank <= tau(B) = nu(B) (Konig); slice rank <= r is a closed condition and
   bounds Q, so border Q <= nu(B).
Test: audits/scripts/audit_border_order3.py (parts A to D).
