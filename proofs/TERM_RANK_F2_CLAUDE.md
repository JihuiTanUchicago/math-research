# Term-rank inequality for subrank over F2 (queue item 27, from round 952)

C598 (round 598): is Q(T) <= nu(supp T) for every 3-tensor T, nu = largest set of support cells pairwise distinct in all
three coordinates (the analogue of rank <= term rank for matrices)? False in characteristic != 2 (F045: the structure
tensor of F[Z/2], cells (0,0,0), (0,1,1), (1,0,1), (1,1,0), is intersecting, nu = 1, but F[Z/2] = F x F gives Q = 2 when
2 is invertible). Over F2 every tensor is a 0/1 support, F2[Z/2] = F2[x]/(x+1)^2 is local and Q = 1.

## Round 952 data
Threshold 2 (C952: intersecting support => Q_F2 <= 1). r952_c598.py enumerates the maximal intersecting families
(maximal cliques of the "share a coordinate" graph) in [m]^3, skips families inside one slice (slice rank 1), and tests
Q >= 2 over F2 by SAT on every subset not inside a slice:
- m = 2: 16 maximal families (all of size 4), 18 supports tested, none with Q >= 2.
- m = 3: 90 maximal families (sizes 4, 7, 9), 1512 supports tested, none.
- m = 4: 508 maximal families (sizes 4, 10, 16; the 16 are slices), 44336 supports tested, none (48 s).
