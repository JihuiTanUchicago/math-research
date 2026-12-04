# Lemma K idea thread (item 17, every third round)

## Round 911

Re-read: F111 (merged-group zero patterns are too weak), F112 (a given codimension-one restriction need not point to a
deletable group), F113, C698 updates (Lemma K' for diagonal group matrices; 12152 F2 checks, no failure; local moves
and image-level deletion fail), F053/F101 (geometric rank exceeds nu_ind).

Literature (search round 911: subrank, tight tensors, induced matchings, combinatorial degeneration): Strassen's
combinatorial degeneration (BCS97 Prop. 15.30; Christandl-Vrana-Zuiddam, Universal points, arXiv:1709.07851) shows
that a tight subset of a support that is a combinatorial degeneration gives border-subrank lower bounds; no
non-asymptotic statement relating subrank and induced matchings on tight supports was found.

### Observation K-O1 (closed relaxations cannot prove C642)
The support of <2,2,2> (8 cells, groups e_ij) is linear, tight, connected, with two cells per group and every value in
two cells (checked by script: experiments/s22/review866/pat.py, round 911). Here Q = nu_ind = 2 (Theorem mm of the
subrank paper) but the border subrank is 3 (Strassen). So the border-subrank analogue of C642 is false on the very
class of supports in question, and Lemma K for border subrank fails with it (the deletion step would need border
subrank <= nu_ind). Consequence: any upper bound on Q that is also an upper bound on border subrank (degenerations,
geometric rank, support and quantum functionals, Hilbert-Mumford / torus-limit arguments using the tightness torus)
cannot prove C642 or Lemma K in general. This explains F053 and F101 structurally. A proof must use information that
is not Zariski-closed: exact restriction equations, as in the split-determinant proof of Q(<2,2,2>) = 2 and
Q(<3,3,3>) = 6, or the zero-pattern method of Lemma F (also non-closed: it uses exact vanishing of off-diagonal
entries).

### Idea K-I1 (torus-homogeneous restrictions; recorded, not a proof)
If an optimal restriction (A, B, C) can be chosen homogeneous for the tightness torus (each row of A, B, C supported on
one weight class of the injective weights u_f), then every row has one nonzero entry and the restriction is an induced
matching, giving C642 directly. Limits of torus orbits leave the restriction variety (K-O1), so homogeneity must come
from an exact argument. Test plan (cheap): over F2 and F3, for the d = 4 tight supports with nu_ind = 2 and Q = 2,
enumerate optimal restrictions and measure how far the best one is from torus-homogeneous (number of weight classes
per row); if some always has one class per row in A, that is the Lemma K statement in a normal form worth attacking
with the split-determinant method. Not yet run.

### Next idea round (914)
Try to adapt the split-determinant (Cauchy-Binet) argument of the n = 2 and n = 3 matrix multiplication proofs to the
smallest tight degree-two supports with Q < d (d = 4, nu_ind = 2): it is the only non-closed upper-bound argument in the
archive.
