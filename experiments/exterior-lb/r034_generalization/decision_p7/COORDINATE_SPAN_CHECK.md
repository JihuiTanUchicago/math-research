# R034 decision checkpoint: a checked support cut in the rank-fourteen model

Let V be the space of the 21 moving coordinates over F2. Write the fourteen
ordered quadratic factors as seven pairs, and let J be the swap matrix on
the factor indices. For each moving pair e let p_e in F2^14 list its pure
coefficients in all factors. Let rho be the column rank and let N count
the nonzero columns, including within-group pairs. This checkpoint gives
a computationally checked implication at p=7, lambda=3:

    rho = 14 and seven products realize the two-row target  =>  N >= 15.

The factors may have arbitrary mixed coefficients, scalar coefficients
and changes of symplectic basis. The cut concerns a coordinate support
count. A rank-fourteen leaf contains supports far larger than fourteen.
No rank or prefix is closed by this certificate.

## Reduction of the small-support case

1. Each of the fourteen distinct target triples needs a nonzero pure column
on at least one of its three edges. A pair of moving coordinates is in at
most one target triple, as is seen directly from the two row partitions.
Thus N >= 14. At equality there is exactly one selected edge per triple,
and all other pure columns vanish. The additional rank assumption makes
the fourteen selected columns a basis. Order their matrix P with the
first-row edges first. Set H=P^T J P. It is invertible and alternating.

2. For two disjoint selected edges their pairing H_ij contributes to the
pure quartet on their union. Two different partitions of the same union
into selected edges would give a four-cycle in the selected-edge graph.
Edges in one row form a matching, so the cycle would alternate rows and
use four different target triples. Consecutive triples of this cycle
intersect in four distinct coordinates. This gives a four-cycle in the
bipartite incidence graph of the two partitions. A second-row block j
has first-row neighbors j, j+1, j+5 modulo seven (3 inverse is 5).
The six directed differences in {0,1,5} are distinct, so two different
translates meet in at most one point. This excludes the incidence cycle.
The checker also verifies distinct disjoint unions on each selected
support it uses. The pure target is zero, hence H_ij=0 for disjoint
edges. The within-row off-diagonal entries all vanish. Consequently

    H = [0 M; M^T 0],

where M is invertible and its nonzeros join intersecting selected edges.
An arbitrary invertible M is allowed; this includes factor bases that
mix several monomials and every cancellation consistent with the support.

3. The determinant expansion of M gives a perfect matching of nonzero
entries. Mark any one of them. The checker independently enumerates
every permutation of the seven opposite blocks, finding 24 possible
perfect matchings in the full incidence graph. It checks the coordinate
permutations used for relabeling against the original set of 14 target
quartets, and checks that the identity matching's images are precisely
these 24 matchings. Thus it suffices to mark the identity. The matched
intersection coordinate must be in each selected edge. Each target block
has exactly two choices for the second coordinate of its edge. Enumerate
all 2^14 such words. Set the diagonal entries of M to one and enumerate
all subsets of the intersecting off-diagonal positions. This is a cover;
multiple markings of the same instance require no disjointness assumption.

## Per-instance obstruction, with arbitrary mixed coefficients

Let L_r(v) be the vector of the fourteen coefficients of x_r*v, and define
U_r(v)=P^T J L_r(v). At a moving triple q in row r, the single-row equation
is the sum of U_r(v)_e over all selected edges e in q and v=q minus e.
If the sum has one term, that bit equals the target bit. The computation
keeps only these singleton deductions and permits every remaining slot
to be a free variable in the residual test.

For a moving pair {a,b} outside the selected support the coefficient with
both row variables must be zero. Its scalar terms vanish since p_{ab}=0.
The mixed part is

    U_0(a)^T H^{-1} U_1(b) + U_0(b)^T H^{-1} U_1(a).

This uses P H^{-1} P^T = J^{-1} and makes no choice of an original factor
basis. The writer selects a pair where the displayed polynomial is
identically one even after leaving all undeduced bits free. The checker
independently tests its constant, linear and bilinear coefficients and
requires the constant to be one and every nonconstant coefficient zero.
This contradicts the target at that pair. Ignoring cross-slot dependencies
only enlarges the set of free choices, so this test is valid.

The proof payload is ordered by the support word and then the subset of
allowed off-diagonal entries. One byte per record encodes either
singularity (255), or a certificate pair (a,b) with a>b, encoded as
a*(a-1)/2+b. The checker exhausts the full byte stream and rejects
unconsumed or missing records. It inverts by looking up the action on all
128 vectors, independently of the writer's Gaussian elimination. The
certificate is zlib-compressed and base64-encoded. Decompressed SHA-256:

    b44865bb2e818321f1e7fefac6df1eb0f57740fc255bcaf96fd1491a782d8ac4

## Computation and solver integration

The 228,486 marked records comprise 5,154 singular matrices and 223,332
constant-one contradictions. The actual logs and proof payload are in
this directory. For lambda two the same scanner on the matching j=i+3
retains 128 candidates, including the identity pairing with support word
16256 for LB39. The positive calibration deliberately samples only this
matching and the same intersecting-entry family; no completeness claim
is made for this harmonic scan. The standard solver separately recovers
a harmonic witness which verify.py expands into all fourteen target terms.

In decide.py the new Boolean clause says that some non-target edge is
active or some target triple has two active edges. Given the fourteen
disjoint target requirements this is equivalent to N >= 15. It is enabled
only at p=7, lambda=3, rho=14. A prefix with digit 3 already forces all
three of that triple's columns to be active, so the extra clause can be
skipped there. The new clause is not enabled on the harmonic control.

## Reproduction

    g++ -std=c++20 -O3 span_scan.cpp -o /tmp/r034-span
    /tmp/r034-span 3 0 /tmp/candidates3 /tmp/certificate3
    sha256sum /tmp/certificate3
    python check_span_cover.py span3.cert.b64
    /tmp/r034-span 2 3 /tmp/candidates2 /tmp/certificate2
    grep -Fx '16256 1 2 4 8 16 32 64' /tmp/candidates2
    python decide.py 2 14 --full-word --template --cube 11111112222222 --seconds 60 > harmonic.log
    python verify.py harmonic.log 2 14
    python decide.py 3 14 --full-word --template --cube 11111112222222 --seconds 60
    python audit_template.py
    python decide.py 3 14 --gauge --full-word --cube 00 --seconds 1800
    python decide.py 3 10 --gauge --full-word --cube 00 --seconds 3600
    python audit_frontier.py

The final two solver commands have unrestricted support. Ranks 8 through
14 retain the existing disjoint frontier partition. The finite certificate
and the full decision have separate scopes. No external audit is claimed.

The local attempts were interrupted before printing solver status. The two durable jobs passed the certificate and literal LB39 equality checks and entered unrestricted solving in [run 46680280469](https://github.com/JihuiTanUchicago/math-research/actions/runs/46680280469). The machine-readable run pointer is support-measurement-run.json. For the literal comparison use `python check_lb39_span.py span-control2.log`.
