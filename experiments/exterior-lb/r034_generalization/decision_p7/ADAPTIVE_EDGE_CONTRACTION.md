# R034. Online edge traces and simultaneous contraction of the two cubic rows

## Online separation at a common edge

The shared-edge reduction is proved in SHARED_EDGE_ELIMINATION.md. The new
adaptive-edge option extracts a refutation from its reduced system at a
relaxed assignment. Write C_r(v) for the mixed column at vertex v and
f_uv for the shared vector of pure coefficients at edge uv. In the
row combination alpha, the terms involving f_uw and f_vw vanish when
C_alpha(u)=C_alpha(v)=0. The surviving row is C_alpha(w).f_uv=T_alpha(uvw).
The two-bit pencil label alpha records which original coefficient slots
were summed. Each Gaussian row addition XORs its slot trace as well as
the coefficient vector and RHS. A zero row with RHS one therefore gives
a refutation in the original equations. The program considers every
target-incident edge and retains the shortest trace it encountered.
It does not guarantee global minimality of this elimination trace.

The existing joint-cut emitter then requires that at least one coefficient
of a pure unknown in this odd-target sum be nonzero. Any true solution
satisfies the disjunction. The original slot indices and the selected
quartet refinements are logged in the existing replay format. When the
edge test passes, the solver continues with its existing completion
tests. Enabling this option adds no static orbit constraints.

## What the two-equation reference certificate misses

Let V be the 21-dimensional pure space. A mixed assignment gives a pair
of vectors (l_0i,l_1i) for every active pure partner i. Let K in V*
annihilate them all. If shared quadratics F_i complete the two row cubics
T_r, contraction by any x in K gives

    (i_x T_0, i_x T_1) = H((i_x F_i)_i),
    H((h_i)_i) = (sum l_0i wedge h_i, sum l_1i wedge h_i).

Indeed the term l_ri(x) F_i vanishes, and the contraction product rule
has positive signs in characteristic two. Let B(x) denote the left side
modulo im H. This defines a linear map K to coker H. A positive rank is
a necessary-condition failure for the given mixed assignment even if all
pure coefficients may vary. Its rank is the increase in column rank
obtained by appending the contractions of a basis of K to H. Passing is
only a necessary condition since the h_i were allowed to vary for each x.

For the archived separately feasible rank-ten model, dim K = rank B = 10.
In particular each of the 1023 nonzero common kernel directions obstructs
completion, although the ten basis images already suffice to prove this.
verify_common_rank.py separately builds the coefficient matrix row by
row, produces left-null equations, re-expands them, and checks rank ten
for their right-hand sides on the kernel basis (common-dual-check.log).

## Finite checks and use on the frontier

common_radius.py changes coefficients in the 420-bit mixed array of this
one gauged model. These are the two active row linears on ten pure partners,
each of dimension 21. Test every flip set of sizes 0, 1 and 2. Across
1+420+87990 = 88411 arrays the smallest rank B at each distance is
10, 8 and 7 respectively. Thus no array in this ball can complete the cubic
rows, regardless of pure coefficients. This is a finite neighborhood check.
It neither excludes rank ten nor establishes a basis-invariant distance.
The ETH assumptions are not needed.

On the 6960 historical samples, every one of the 217 edge failures has
an extracted trace whose RHS is odd and whose individual pure coefficients
were independently re-expanded to zero. Trace sizes range from 2 to 16.
The common-contraction test catches 4830 samples, including 4621 missed by
the edge test. Eight edge failures pass the common-contraction test, so the
tests are complementary on this archive. Historical detection is not a
timing comparison.

From decision_p7 run:

    python audit_adaptive_edge.py
    python verify_common_rank.py
    python common_radius.py
    python resume.py --checkpoint leaf-10-00-180.log --block-planes --mixed-orbit --adaptive-edge --seconds 240 --checkpoint-models 3
    python audit_frontier.py

The rank-ten parent above reproduces the previous model-generating
branch without the unproductive 336 static orbit assertions. For L=2,3:

    python decide.py L 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed triple-seed.json --block-planes --mixed-orbit --adaptive-edge --seconds 60

Use check_lb39_span.py on the positive control and audit_template.py on
the two templates. The common-contraction rank tests in this round are
offline; the online flag only invokes edge separation.

The unrestricted run learned slots 465 and 1792 at its first relaxed
model and added quartet masks 528401,547,564,600 before returning UNKNOWN
at 240.00 seconds. All 54 leaves remain pending. The independent row-wise
rank implementation in check_common_neighbors.py matched column elimination
on 121 checks at distances 0,1,2,3,8; see common-neighbor-check.log.
