# Phase C sixth batch: global necessary condition and exclusion of all shared planes

Baseline main 1779f04e8ea15a72728a4d41a184e1409f553023. Read MASTER, theorem registry and Phase C_05. No concurrent changes at pre-archive check. Scope: exterior strength lower bounds only. Ordinary sigma(Q3) remains in {3,4}. This is not a global lower bound of four.

Notation: V=F_2^12; E=Λ²V; Q=Q3=Σ_{a,b∈F_3}x_a y_b z_{a+b}w_{a+2b}. By LB10, γ₂(Q)=0. The R034 rank-eight lift H* has support U of dimension eight, with ordered basis f_0,...,f_7 encoded by masks
13918220, 818701580, 35184506306580, 9077567999967512, 2199291691032, 2305843558969770508, 9126805516, 576460769483818004
in the lexicographically ordered coordinate-pair basis on x0,x1,x2,y0,y1,y2,z0,z1,z2,w0,w1,w2. Its first product is f_0 f_1.

## LB22. A global trilinear annihilation condition

**Theorem.** Let Q be any quartic exterior form over F_2 satisfying γ₂(Q)=0. If H is a lift of Q of rank six with support S, then
$$QABC=0\quad(A,B,C\in S).$$

Proof. Equip S with the inverse symplectic form of H. Given A,B with symplectic pairing one, complete to a symplectic basis and write Q=AB+DE+FG. R010 gives
$$0=\gamma_2(Q)=AB(DE+FG)+DEFG.$$
Therefore QAB=DEFG. The expression QAB is annihilated by A and B, while DEFG is annihilated by D,E,F,G, since every positive-degree element squares to zero. Thus QABC=0 for every C∈S. For fixed nonzero A, a vector B in its symplectic orthogonal space is the sum of two vectors pairing to one with A (choose one such vector B_0 and use B+B_0). Linearity extends the identity to all B. The case A=0 is immediate. QED.

In particular, for each plane J=span(A,B)⊆S define
$$K_J=\ker(E\xrightarrow{\cdot QAB}\Lambda^{10}V).$$
This depends only on J since every change of ordered basis over F_2 has determinant one. Then S⊆K_J. Necessary conditions are dim K_J≥6 and Q∈μ(Λ²K_J). These conditions are global: they apply to every rank-six lift, not only lifts close to H*. They need not be sufficient. More generally, the same proof gives a support constraint for any quartic with γ₂=0 and strength three.

## LB23. Exact finite exclusion of all planes in the R034 support

For each of the 10,795 two-dimensional subspaces J of U, the code phase_c6_pairs.py computes a basis for K_J by binary Gaussian elimination on the multiplication matrix of QAB. It then tests Q∈μ(Λ²K_J) by computing every pairwise product of basis elements of K_J and solving the resulting linear system. Both steps are exact. The 10,795 count is the Gaussian binomial [8 choose 2]_2. The representative enumeration uses integers a<b with a XOR b≥b, so it counts exactly one of the three bases formed by pairs of distinct nonzero vectors of each plane.

Executed output:
- 3,324 planes have dim K_J<6 (574 of dimension two and 2,750 of dimension four).
- Of the 7,471 others, 7,470 fail Q∈μ(Λ²K_J).
- The sole survivor is J0=span(f_0,f_1), with dim K_J0=46. Its affine fiber of lifts in Λ²K_J0 has dimension 659. No enumeration of this enormous affine fiber was performed.

The last plane can instead be excluded analytically.

Write A=f_0 and B=f_1. From the explicit masks, both consist only of cross terms between group x and the other variable groups. Retain x_0 and kill x_1,x_2. The images are
$$A'=x_0(y_0+y_1),\qquad B'=x_0(y_0+y_1+w_0+w_2),$$
and
$$Q'=x_0(y_0z_0w_0+y_1z_1w_2+y_2z_2w_1).$$
Theorem M (LB05) shows σ(Q')=3 because the three cubic monomials are disjoint.

Suppose a rank-six lift H has support containing J0. If A,B pair to one under its symplectic form, its decomposition has Q=AB+DE+FG. But A'B'=0, so projection yields σ(Q')≤2, a contradiction.

If A,B are orthogonal, complete the isotropic pair to a symplectic basis to obtain Q=AC+BD+FG. After the projection just used, quotient further by the independent linear forms y_0+y_1 and w_0+w_2. Both A,B have zero image, and the resulting quartic is
$$Q''=x_0\left[y_0w_0(z_0+z_1)+y_2z_2w_1\right].$$
The divided square of the cubic in brackets is
$$y_0w_0(z_0+z_1)y_2z_2w_1\ne0$$
in the quotient. Theorem M gives σ(Q'')≥2, whereas the assumed decomposition gives σ(Q'')≤1, a contradiction.

These two symplectic cases exhaust the possibilities. Thus no rank-six lift of Q can have support containing any plane of U.

**Corollary.** Every rank-six lift H' of Q has dim(Supp H'∩U)≤1. Equivalently, any extension of U by at most four arbitrary independent quadratic directions retains exact restricted strength four (LB12 is not needed for this upper bound; use H*). Moreover rank(H'+H*)≥12: the rank-14 direct-sum bivector on U⊕Supp H' loses at most two ranks for each dimension of the quotient to U+Supp H'. This improves LB21's bound of ten. It does not exclude a rank-six lift whose support intersects U trivially or in a line.

## LB24. Additional full-height slices

For each of the four groups and each nonzero functional c∈F_2^3, project that group to one dimension by x_i↦c_i x. The cubic coefficient of the resulting quartic has γ₃ equal to the top monomial iff wt(c) is odd.

Proof. For the x group, a full matching of the cubic triples amounts to choosing a(b) for every b∈F_3 such that z=b+a(b) and w=z+b are both permutations. Every permutation z of F_3 is affine with nonzero slope. If its slope is −1, w is constant; if its slope is 1, w is a permutation and a is constant. Thus only the three constant a choices give full matchings; their weights are c_a³=c_a, and the coefficient is their sum. For any other group, express the remaining two linear coordinates in terms of the projected coordinate and a second coordinate. Pairwise independence of the four linear forms implies that the normalized slopes are distinct nonzero elements of F_3, namely 1 and −1, and the same affine-permutation argument applies (alternatively, the finite enumeration below directly verifies all four groups). In particular 16 of 28 projections, namely the 12 coordinate slices and four all-ones slices, have cubic divided-power height three. Theorem M gives strength at least three in each such image.

Consequently, every rank-six lift of Q has support on which all sixteen projection maps on E are injective: otherwise its image lift has support dimension at most five and hence even rank at most four, contradicting the strength lower bound. Exact computation on the 255 nonzero vectors of the known U found that only f_0+f_1 is killed by at least one of these sixteen projections. This particular shared line is also excluded. This does not exclude the other 254 lines, or the zero-intersection case.

## Executed verification and limits

phase_c6_pairs.py: all 10,795 planes, exact multiplication and image membership; output in phase_c6_results.txt. No solver invocation or timeout in this calculation. phase_c6_exceptional.py independently verifies the exceptional pair's slice images, quotient and nonzero divided square (all three coordinate slices tested). phase_c6_slices.py independently computes all 28 cubic divided powers by enumerating disjoint triples and verifies the sixteen projection conditions on U. Scripts use the archived pilot.py.

Decision: the shared-plane case is completely resolved for this witness, but ordinary sigma(Q3) remains 3 or 4. Do not treat small intersection with U as unlikely without a distributional argument; the full quadratic space is 66-dimensional, and disjoint support is a serious remaining case. Prioritize exploiting LB22 globally, or a new structural construction, over further local rank walks. No unrestricted superlinear bound for Q_p is established. No claim about external novelty; no new hardness/FPT or SAT algorithm line.

## Concurrent round 334 integration

Before publication, main advanced to 5b3dd7c. Read the partial C_03/C_04 cross-check and r334.py, r335.py, r335b.py and results. CaDiCaL and Glucose reported UNKNOWN at 570 seconds on the normalized three-product instance; no exclusion follows. The graded elimination proposal in that audit is a useful complementary global direction. Its clarification is accepted: C_04's earlier attribution to this repository's Claude session was not established; the information originally came from user-relayed feedback, not a verified completed audit by that session. Preserve its precise scope. All concurrent files retained.

## Auditor revision (2026-12-04, second AI audit, item 24c-5)

No statement was changed. One remark, added because the hand argument of
LB24 for the groups other than x is only sketched ("the same
affine-permutation argument applies"); the enumeration quoted in the text
settles it, and the following argument does so uniformly for all four
groups.

Remark (LB24, all groups at once). The code C={(a,b,a+b,a+2b)} over F_3
has eight nonzero words, and each of the four coordinates vanishes on
exactly two of them, so every nonzero word has weight exactly three: two
distinct codewords agree in exactly one coordinate. Project group g by
the functional c. A term of gamma_3 of the cubic coefficient is a set of
three codewords that pairwise differ in the three coordinates other than
g; hence they pairwise agree in coordinate g, that is, they are the three
codewords with a fixed value a in coordinate g (and these do pairwise
differ elsewhere). Its coefficient is c_a^3=c_a, so gamma_3 is wt(c) mod
2 times the top monomial.

Independent reproduction of the finite data of LB23 and LB24:
audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md. Verdict: second AI
audit: no gap found.
