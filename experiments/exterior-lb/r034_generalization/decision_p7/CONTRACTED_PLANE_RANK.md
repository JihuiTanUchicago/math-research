# R034. A rank test on contractions of the quotient row cubic

Let L be the span of the mixed partners of the active pure quadratics
on one row. In U = V/L the row identity T = sum l_i F_i implies that the
image of T vanishes. Project the seven coordinate volumes to U. Discard
a volume when its three projected vectors are dependent. Every remaining
summand is a decomposable trivector.

Fix a covector f on U and contract this sum. A surviving 3-space on
which f vanishes contributes zero. Otherwise choose a projected basis
vector p with f(p)=1. Replacing each other basis vector v by v+f(v)p
makes the other two vectors a,b a basis of the kernel plane. By
alternating multilinearity contraction of the volume gives the bivector a ∧ b.
All basis changes here have determinant one over F2.

Let k be the number of nonzero contracted summands. Write A for the
matrix with the resulting k pairs of columns, and J for the direct sum
of k hyperbolic alternating 2-by-2 matrices. Vanishing of the contracted
row cubic implies A J A^t = 0: its off-diagonal entries are exactly the
bivector coefficients; its diagonal is automatically zero. Hence the
row space S of A is totally isotropic in a nonsingular alternating space
of dimension 2k. Since S is contained in its orthogonal complement,
dim S <= 2k - dim S. In particular

    rank(A) <= k.

This includes k=0. A strict violation certifies the given mixed assignment
cannot be completed on that row. Passing the test is only a necessary
condition. It does not require any restriction on the pure factors or any
hypothesis about P, NP, or ETH.

The audit uses the existing elimination map images() to compute the
projected columns in U, represented in 21 coordinates. Coordinate
covectors of this representation give valid probes, including redundant
or zero probes. We try row zero first and stop at the first strict
violation. The test recognizes 6957 of the 6960 archived relaxed
assignments on the first row, and the remaining three on the second.
These are the same stored assignments used for the block-plane test.
The archive is not a cover of a leaf. The earlier full first-row
quotient test already detected all 6960; this experiment isolates a
rank inequality and does not improve the known full quotient test's
coverage. No net solver speedup was measured.

The small checker constructs a different quotient representation directly
from an echelon basis of W, comparing the test to direct alternating
trilinear evaluation. The 2825 two-block subspaces give 1471 true
vanishings and 1354 rejections, with no false exclusions.

    python audit_contracted_planes.py
    python check_contracted_planes.py

The new rank test was evaluated offline. The concurrent unrestricted run
uses the previously proved block-planes encoding on the long rank-ten
prefix 00 trajectory; run on the parent frontier with

    python resume.py --checkpoint leaf-10-00-180.log --block-planes --seconds 120 --checkpoint-models 2
    python audit_frontier.py

Timing interpretation for the preceding block-lines comparison: at a
common 120-second budget the line flag yielded one refinement while the
flag-off continuation yielded none. Both returned UNKNOWN. The rank-eleven
block-planes continuation also returned UNKNOWN and produced no new model
in 180.14 seconds. A single pair of runs does not establish speedup.

For the new rank-ten trajectory, run:

    python contracted_plane_certificate.py leaf-10-00-120.jsonl 10 3

The first relaxed assignment has a contraction with k=2 and rank 4.
Pulling three coordinate covectors back through the quotient map gives
ambient 21-bit masks 18, 1383, 131406. Direct parity checks show all
three annihilate all first-row mixed partners. The sum of the seven
determinants on this triple is one. Thus every valid assignment on this
row must make at least one of these mixed-partner pairings nonzero, a
Boolean disjunction that can be replayed without constructing a quotient.
The certificate checks this assignment, not the entire leaf.
