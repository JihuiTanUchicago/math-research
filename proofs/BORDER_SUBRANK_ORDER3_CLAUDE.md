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
