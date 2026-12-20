# Parity bound pq on the R136 gadgets (queue item 28, rounds 957-958)

pq(T) (R227): the largest q such that some q x q x q sub-box of supp T carries an odd number of transversals; in
characteristic 2, Q <= border subrank <= pq <= nu(supp). Item 28 asked whether pq(T_phi) <= t(phi) - 1 for unsatisfiable
phi (R221 multiset gadgets), which would give (H_F) in characteristic 2.

Exact criterion (round 958): pq >= q iff some set S of q pairwise coordinate-disjoint support cells (an independent set
of the cell graph) has a box (the coordinate values of S) with an odd number of transversals. Computed exactly by
enumerating independent sets of size q and counting transversals of their boxes (r958_pq.py).

Results (r958_pq.txt, r958_detail.txt):
- (x x x), (x y y): 13 cells, t = 6: pq >= 6 (as it must, pq >= nu_ind).
- (x x x)(-x -x -x), unsatisfiable, 26 cells, t = 12, nu_ind = 11: pq >= 12. The first independent set found is one
  alternating class of the 24-cycle (cells 0, 2, ..., 22); its box contains 13 support cells (one extra cell) and exactly
  one transversal. So the parity bound does not separate satisfiable from unsatisfiable formulas: item 28 fails (F129).

## Auditor note (2026-12-20, second AI audit, run 309, pass 2)

No statement changed; second AI audit: no gap found. A sharper datum (audits/AUDIT_PARITY_BOUND_CLAUDE.md, Pass 2;
audits/scripts/audit_branching_parity_pass2.py, mode pq): on all three gadgets of this file pq = nu(supp) = t + 1,
not only pq >= t. The even class of the cycle together with the clause cell of the positive clause is a matching of
size t + 1 (the positive attachments sit at odd positions); every even cell that is not an attachment has a private
value, so it lies in every transversal of the box, and then the remaining cells are forced: the transversal is unique.
Computed: (x x x) and (x y y): nu(supp) = 7, one maximum matching, box of 10 cells, 1 transversal; (x x x)(-x -x -x):
nu(supp) = 13, 8 maximum matchings, boxes of 17 or 18 cells, 1 transversal each. So on these gadgets the parity bound
gives nothing beyond the matching bound of R227, on the satisfiable side as well.
