# Status, rounds 592-602 (Claude, 2026-12-02)

## Proved (PENDING AUDIT)
- R118: Q(T_H) <= max_mu Q(S_mu) (contract the private factor); k = 2: Q(T_H) = nu(H).
- R119: free-factor matching bound Q(T) <= m(T) (support elements pairwise distinct in the non-free coordinates), via the expansion of Det(Y) = sum_{sigma_1..sigma_k} prod sgn prod_i Y_{sigma_1(i)..sigma_k(i), i}, Det(<q>) = 1, any field. Hence Q(T_H) = nu(H) for hypergraph tensors with private indices, and: subrank of {0,1} order-4 tensors is NP-hard and APX-hard; order 5/6/7 within 54/53, 30/29, 23/22; order k+1 within Omega(k/ln k).
- R120: on these tensors Q = nu and sr = prk = GR = tau, so sr/Q is the Ryser ratio (sr <= 2Q at order 4 by Aharoni).
- R121: border subrank <= m(T) (Det vanishes on the closure), so border subrank is NP-hard too; Q(T_H^n) = nu(H^n); fixed powers NP-hard; lim Q(T_H^n)^{1/n} = 2^{max_P min_f H(P_f)} polynomial-time.

## Failed / refuted
F043 (Chow rank via tensor rank: factor 6, later 4 in char != 2), F044 (Hastad's argument does not transfer to Chow rank), F045 (C598, Q <= nu(supp), false in char != 2: group algebra of Z/2).

## Open
C593/C594 (Chow rank of cubics; Chow = R conjectured, 23 cases), order-3 subrank hardness (R119 gives only bipartite matching bounds at order 3), C572, C576, C582, C584/(L).

## Literature (round 603)
No prior hardness result for subrank or border subrank found; arXiv:1905.03148 states that not much is known about the complexity of computing subrank, asymptotic subrank and asymptotic rank; the complexity of border rank is described as unknown (arXiv:1911.02534). The bound Q(T) <= m(T) was not found in the literature searched (subrank upper bounds in the literature: slice rank, geometric rank, support/quantum functionals, generic dimension counts).

## Impact (honest)
Subrank is the parameter that measures how useful a tensor is as an intermediate tensor in matrix multiplication algorithms (laser method barriers). R119-R121 show it is NP-hard (order >= 4) and hard to approximate, while its asymptotic version on the same families is polynomial-time. This sharpens the computational picture of tensor parameters used in algebraic complexity; it is not progress toward P != NP.
