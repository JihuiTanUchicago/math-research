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

## Round 914

### K-I1 is a reformulation (dropped)
Claim: for a tight support Z with injective weights u_f, Q(T_Z) = nu_ind(Z) iff some optimal restriction is homogeneous
for the tightness torus (each row of A, B, C supported in one weight class). Proof: homogeneous rows have one nonzero
entry (u_f injective), so (A, B, C) is monomial and the cells it selects form an induced matching of size Q; conversely an
induced matching of size nu_ind gives a monomial, hence homogeneous, restriction. So K-I1 is C642 itself, and the planned
F2 test is vacuous (when Q = nu_ind a monomial optimal restriction always exists). Recorded as F117.

### K-I2 (split determinant for degree-two supports; idea, not tested)
For Q(T_Z) >= r let (A, B, C) restrict to <r>, U = row space of A (dim r), and for Phi in U let
S(Phi) = sum_p Phi_p S_p, the n2 x n3 matrix with Phi_p at (v, u) for each cell (p, v, u). Then
B S(Phi) C^T = diag(t_1(Phi), ..., t_r(Phi)) with independent linear forms t_i on U, and Cauchy-Binet gives
  t_1 ... t_r = sum_{I,J} det B[:,I] det C[:,J] det S(Phi)[I,J]   on U.
For a degree-two support the bipartite graph of S (rows = second-coordinate values, columns = third-coordinate values,
edges = cells) has maximum degree two, so it is a disjoint union of paths and even cycles; every minor of S factors over
the components, and every component minor is a monomial (a matching of the path or cycle) except the full minor of a cycle,
which is a binomial (+-, two perfect matchings). [Auditor note, run 189, 2026-12-13: not always a binomial; the two matching monomials are monomials in the group variables Phi_p and can coincide, see 'Auditor revision' at the end of this file.] Tightness of Z should constrain which cycles occur (alternating sums of
weights). Lemma K holds as soon as U can be taken to be a coordinate subspace (spanned by r group vectors): then A has
d - r zero columns. Question to attack: does the factorisation of the right-hand side into r independent linear forms on
U force U to contain r coordinate directions after a change of (B, C)? This uses exact (non-closed) equations, as F116
requires.
Test plan (round 917): take the hard codimension-one F2/F3 cases of C698 (every optimal restriction with non-diagonal group
matrices), compute U and the component structure of S, and check (i) how many cycle components carry nonzero terms,
(ii) whether U meets the coordinate subspaces of the deletable groups in a way visible from the monomials.

## Round 916: K-I2, how common is the acyclic case
Test experiments/s22/r916_acyclic.py on the complete d = 5 census (r722_out/data.pkl), output r916_acyclic.txt:
conn_lin 64341, without PIM 43095, of which the (b, c) bipartite graph is acyclic for 37462 (36847 of them tight);
among the first 2000 cyclic ones without PIM, 1832 are tight. So the acyclic case is the bulk (about 87% of the supports
without a PIM at d = 5), not a corner case: proving C642 / Lemma K for acyclic (b, c) graphs would be a substantial new
case, and in that case every minor of the pencil S(Phi) is a single monomial (a matching of a path forest).
Known-results check: no result on subrank of tensors whose slice pencil has a forest support pattern was found in the
searches of rounds 911 and 913; a targeted search is due before any claim.
Next (round 917): (1) targeted literature search (sparse/forest support patterns, 'tree tensors', subrank of
bidiagonal pencils); (2) for acyclic supports, attempt: with all minors monomial, the identity
t_1 ... t_r = sum_{I,J} det B[:,I] det C[:,J] m_{IJ}(Phi) on U forces each monomial m_{IJ} that survives to be a product
of r coordinates of U; aim to show U is spanned by coordinate vectors after changing (B, C) (Lemma K), first on d = 4
acyclic tight supports with Q < d by computer over F2/F3.

## Round 917: the hard Lemma K cases are acyclic too
experiments/s22/r917_hardacyc.py (generator of r761_pivot2.py: random tight value-degree-2 supports, d = r + 1, an F2
optimal restriction with no zero A-column and independent group matrices; seed 9170, 240 s), output r917_hardacyc.txt:
2648 hard cases, 2594 with an acyclic (b, c) graph (4 of them with two cells per group), 54 cyclic. So the acyclic case
contains almost all hard codimension-one cases; it becomes queue item 18.

## Auditor revision (2026-12-13, audit run 189, second AI audit)

Scope: the whole file. No original text deleted; one bracketed note added in K-I2 (round 914).

Correction to K-I2. The sentence 'every component minor is a monomial ... except the full minor of a cycle, which is
a binomial (+-, two perfect matchings)' is false as stated for the class in question (linear, tight, every value in
two cells, two cells per group). The full minor of a cycle component with 2m edges is M_1 + (-1)^(m-1) M_2, where
M_1, M_2 are the products of Phi_p over the two perfect matchings; the edges of the two matchings are disjoint, but
their groups p need not be, and when every group of the cycle has one cell in each matching, M_1 = M_2 as monomials
in Phi. Then the full minor is 2 M_1 for m odd (a single monomial, and zero in characteristic 2) and identically
zero for m even, over every field. Counterexamples (cells (p, v, u); both supports are linear, tight, with every
value in exactly two cells and two cells per group; checked by audits/scripts/audit_lemma_k_ideas.py):

  m = 3: (p,0,0) (r,1,0) (q,1,1) (p,2,1) (r,2,2) (q,0,2); S(Phi) = [[p,0,q],[r,q,0],[0,p,r]], det = 2 pqr.
  m = 4: (p,0,0) (q,1,0) (r,1,1) (s,2,1) (q,2,2) (p,3,2) (s,3,3) (r,0,3); det S(Phi) = 0 identically
         (pencil of four groups whose 4 x 4 slice pencil is singular for every Phi; nu_ind = 2).

Correct statement: every minor of S(Phi) is, up to sign, a product over components of (0, or one monomial, or for a
whole cycle M_1 + (-1)^(m-1) M_2 with M_1, M_2 possibly equal). 'Monomial' includes zero (non-square blocks, or no
perfect matching). In the acyclic case, which is the only one used later (rounds 916 onward, LEMMA_K_ACYCLIC_CLAUDE.md,
R218), every minor is 0 or +- one monomial: confirmed on 311 random acyclic supports. Nothing downstream uses the
binomial sentence; a later use of K-I2 on cyclic supports must not assume that a cycle contributes two distinct
monomials (in characteristic 2 an odd cycle of this kind contributes nothing).

Other content: K-O1 / F116 and the equivalence of round 914 (F117): no gap found (details in
audits/AUDIT_LEMMA_K_IDEAS_CLAUDE.md). The counts of rounds 916, 917 were not reproduced (census data not rerun).
