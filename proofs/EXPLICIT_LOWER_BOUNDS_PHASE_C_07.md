# Phase C seventh batch: global cubic-cover obstruction and graded reduction

Baseline 12dace6; synchronized 7d9b95c1cb9b80dd858873322531a8b51941fc7b before archive. Concurrent FPT manuscript and projection audits preserved without changing the active exterior-only research direction. No optimization of hardness/FPT or SAT algorithm work. The unrestricted strength of Q3 remains 3 or 4.

## LB25. Three cubic slices have no common three-dimensional quadratic generator space

Let W=Y⊕Z⊕W_4 be the nine-dimensional sum of the last three variable groups, with basis y0,y1,y2,z0,z1,z2,w0,w1,w2. All exterior coefficients are binary; subscripts are modulo 3. Write Q=Σ_a x_a T_a, where T_a=Σ_b y_b z_{a+b} w_{a+2b}. Let κ=min{dim B:B≤Λ²W, T_a∈WB for all a}. We establish 4≤κ≤5 by a complete finite computation with a structural reduction.

### Structural lemma
For T the sum of volume trivectors on three disjoint three-dimensional spaces W_1,W_2,W_3, if L has dimension three and T maps to zero in Λ³(W/L), then L is the direct sum of one line from each W_i.

Proof. The three images of the volume trivectors are each either zero or decomposable with three-dimensional support. If all are nonzero, the third is the sum of the other two; its support is contained in their combined support. The image of W is six-dimensional and spanned by the three supports, so the first two supports must be complementary. Their volume sum has support dimension six, not three (for example its contraction map is injective on the dual of the six-dimensional sum). Contradiction. If exactly two images are nonzero, they are equal, with the same three-dimensional support. The kernel on their original six-dimensional direct sum has dimension three, so equals L; the remaining W_i maps injectively, contradiction. Exactly one nonzero image cannot sum to zero. Hence all three vanish. Thus L meets each W_i in at least a line, and the dimension forces a direct sum of three lines. QED.

### Completeness of the enumeration
Each T_a has γ₃(T_a) nonzero, since its three monomials have disjoint supports. If T_a belongs to WB with dim B≤3, write T_a=Σ_{j=1}^3 l_j B_j, padding if necessary. By the divided-power product/addition rules R010, γ₃(T_a)=Π_j l_j B_j. Therefore the l_j and B_j are each independent: dependence among square-zero factors makes their product zero. Thus dim B=3 and the linear span L_a=span(l_j) is three-dimensional, and T_a vanishes in Λ³(W/L_a). The lemma says L_a is one of exactly 7³=343 direct sums of lines in the three disjoint triples of T_a.

For any fixed such L_a, choose its unique three nonzero block line generators l_{a,j}, j=0,1,2. Choose a complement within each triple. The quotient W/L_a has three two-dimensional blocks. In degree two let D_a be the three-dimensional span of their respective volume quadrics d_{a,j}. Comparing the terms of T_a with exactly one L_a variable shows that in a representation T_a=Σ_j l_{a,j}B_{a,j}, the image of B_{a,j} in Λ²(W/L_a) is exactly d_{a,j}. (Change the basis of the original three linear factors and compensate on the B_j.) Since d_{a,j} are independent, B_{a,j} is a basis of B and the quotient map B→D_a is an isomorphism. In particular B⊆P_a, where P_a is the preimage of D_a in Λ²W.

For each pair L0,L1 and then each L2, intersect their P_a by row elimination. Test surjectivity of the intersection to each D_a by adding the three diagonal-coordinate rows to the constraint rows and checking rank increase three. If the tests pass, enumerate the complete intersection P. Any possible B has a unique ordered basis B_0,B_1,B_2 whose images in D0 are the three standard basis elements in order. Enumerate all three independent choices from these inverse-image cosets in P. Verify T0=Σ_j l_{0,j}B_j exactly in Λ³W, not just modulo the line factors. For a=1,2 require invertibility of B→D_a, recover the uniquely normalized basis by its projection, and verify the corresponding cubic identity exactly. This enumeration is exhaustive, because every possible B yields one triple of L_a and one such normalized basis. It does not assume any coordinate sparsity of B.

### Executed computation
The C++ code zero_pure.cpp uses 36-bit rows for degree-two coordinates, 84-bit cubic coordinates in unsigned 128-bit integers, and exact GF(2) elimination. For each L_a eliminate one pivot in each of its three blocks; the 12 off-block quadratic coordinates vanish on P_a, and the three within-block coordinates describe D_a. All 117649 pairs of L0,L1 were checked; 5004 pass both surjectivity tests. For those, all 1716372 choices of L2 were checked; 1788 triples survive the three surjectivity checks. Their intersection dimension distribution is 3:108, 4:432, 5:180, 6:720, 7:270, 8:54, 9:24. Enumerated 9550572 normalized ordered bases. Exactly 384 pass the full T0 equation. None passes T1. The separate Python script check.py tests the full linear membership T_a∈L_a B on each of the 384 generated records by a different exterior multiplication/elimination routine: all pass a=0, none passes a=1 or a=2. The generated record file is reproducible by the C++ program. These are complete finite exclusions, not solver timeouts.

### Upper bound
A five-dimensional B was found by enumerating five-dimensional subspaces of the six-dimensional pure projection of the known four-product witness on deleting group x. The resulting verified five-product Q decomposition, encoded in the lexicographic pair basis of the 12 variables as in earlier rounds, is
[(1310744,576495953855381504),(134234116,9077567998918656),(786436,576462968506548224),(268443664,2305843558969507840),(540545044,576460778073227264)].
Every first factor is mixed x versus the other nine variables, and every second factor is pure in the other nine variables. Hence κ≤5; this is not an improvement of the ordinary Q upper bound of four. We also enumerated ALL four-dimensional subspaces of each pure projection of the known four-product witness: counts 651,11811,200787,200787 (groups x,w,y,z respectively). No common cover was found in those particular pure spaces. This does not exclude an arbitrary four-dimensional cover; κ=4 or 5 remains open.

## LB26. Global restriction on every one-group deletion of a hypothetical rank-six lift

Let S be the support of a rank-six lift H of Q3. Let π delete the three variables of a chosen group, and let β=Λ²π|_S with rank ρ. Expanding the six factors by degree in this group, the degree-one coefficient cubics T_a all belong to W im β. LB25 gives ρ≥4 for deletion of x. The same holds for any of the four groups: the code C={(a,b,a+b,a+2b)} over F_3 has monomial automorphisms inducing every permutation of its four coordinates. The independent Python check enumerated all 24 permutations and the 16 coordinate sign choices, verifying existence of a sign choice for each permutation. These permute the binary exterior variables and preserve Q.

Let R=(Λ²β)(H) denote the pure degree-zero projected lift, and r its alternating rank. Its product is zero because Q vanishes on deleting the group. The dual of β identifies im β* as a ρ-dimensional subspace of the six-dimensional symplectic coefficient space (dual with H as alternating form). Its radical has dimension at most 6−ρ, hence r≥2ρ−6, and r≤ρ and even. Thus the only possible (ρ,r) are (4,2),(4,4),(5,4),(6,6). In particular no rank-six lift can have a zero pure lift under any of the four deletions, and the projection kernel has dimension at most two.

If (ρ,r)=(4,2), the pure lift is F∧G for two independent quadrics F,G with FG=0. Their combined linear support in W has dimension at most four. To prove this, put F into alternating normal form of rank 2h. For h≥3, any monomial of G other than the h full symplectic pairs is forced zero by wedging it with a full pair disjoint from it, with the coefficient unique. The remaining coefficients on full pairs must all agree by the coefficients of their pairwise products, giving G proportional to F, impossible. For h=2 the same argument kills every term involving a variable outside the four-dimensional support of F (a disjoint full pair always exists and is unique as a divisor among the full pairs of the resulting monomial). Thus G is supported on those four variables. For h=1, F=u v; vanishing FG forces G∈uW+vW, so G=u a+v b for a,b∈W, and both supports are contained in span(u,v,a,b). This gives a structured necessary condition for the remaining rank-two case, not its exclusion.

For comparison, the existing four-product witness has projection dimensions (6,8,8,7) and pure ranks (6,8,8,6) under deletion of groups x,y,z,w. This computation is not used for the unrestricted exclusion.

## Next direction and limits

LB25 and LB26 are genuine global conditions, unlike intersection exclusions relative to one known witness. They eliminate the zero-pure-lift case of the graded elimination strategy, but do not show that all remaining projected kernel lifts of ranks two, four and six are impossible. Prioritize classifying the rank-two case with four-dimensional combined support, then degree-one feasibility for rank-four and rank-six kernel lifts. The exact ordinary interval is still 3≤σ(Q3)≤4; no asymptotic superlinear lower bound or general O(p) construction. No claim of external priority. 

## Auditor revision (2026-12-04, second AI audit, run 16)

No statement changed. Details: audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md.

1. (Clarification, LB25 completeness.) gamma_3 is applied to a cubic. The
   addition rule of R010 holds for every element without constant term;
   the additional fact used is gamma_2(lB) = 0 for l linear and B
   quadratic. Proof: write lB as the sum of x_i B over the variables x_i
   of l; gamma_2(x_i B) = 0 since all monomials of x_i B contain x_i, and
   the cross terms x_i x_k B^2 vanish because B^2 = 0. Hence
   gamma_3(l_1B_1 + l_2B_2 + l_3B_3) = l_1B_1 l_2B_2 l_3B_3.
2. (Independent reproduction.) The structural lemma was confirmed over all
   788,035 three-dimensional subspaces of F_2^9, and the whole enumeration
   was re-implemented from the text (audits/scripts/audit_lb_phase_c_07.c):
   all counts agree (5004, 1788, the histogram, 9,550,572, 384). For the
   384 records the auditor tested the stronger condition T_a in W.B (all
   linear forms, not only L_a): it fails for a = 1 and a = 2 on every
   record. The 384 records span 381 distinct spaces B.
