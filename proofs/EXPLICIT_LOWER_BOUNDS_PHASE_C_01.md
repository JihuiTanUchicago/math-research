# Explicit exterior lower bounds: Phase B follow-up and first Phase C batch

Scope: exterior quadratic-product strength over F_2 only. Initial baseline 3daf9d7; synchronized f528119 before archive (independent Phase A cross-check, R032 witnesses, and R009 definition). Phase B remains incomplete for AP9, AP10 and XOR10. The following asymptotic candidate analysis is a partial transition to Phase C, not a claim that Phase B was completed. No ETH, no SAT algorithm research, no hardness/FPT optimization, no deadline.

## LB08. All three balanced flattenings can be full rank at strength two

For m=6k, take four disjoint m-dimensional spaces with variables x_i,y_i,z_i,w_i. Let M be block diagonal with 2k copies of the companion matrix of u³+u+1, and put
$$Q=(\sum_i x_i y_i)(\sum_i z_i w_i)+(\sum_i x_i z_i)(\sum_{j,l}M_{jl}y_jw_l).$$
Then σ(Q)≤2 while each of its 12|34,13|24,14|23 flattenings has rank m².

Proof. Its four-tensor entries are δ_ij δ_kl+δ_ik M_jl. In the 12|34 flattening the matrix is I_m⊗M+vec(I)vec(I)^T, invertible by the determinant lemma since tr(M^-1)=0. In the 13|24 flattening it is I_{m²}+vec(I)vec(M)^T, invertible since tr(M)=0. Both traces vanish because there are an even number of identical blocks. In the 14|23 flattening the linear map on matrices is X→X+X^T M. A kernel vector would satisfy X=X^T M=M^T X M. The three eigenvalues of each block over F_8 are α,α²,α⁴, with α of order seven. No pairwise product of these eigenvalues (including repetitions) is one, so the operator X→M^T X M does not have eigenvalue one. Thus X=0.

In fact σ(Q)=2. Write Q=AB+CD with A,B,C,D as its four displayed factors. R010 gives γ_2(Q)=ABCD. Use zero-based indices and the companion block [[0,0,1],[1,0,1],[0,1,0]]. The coefficient at x_0 x_3 y_0 y_4 z_1 z_3 w_1 w_5 is one: among these variables the terms x_0y_0, z_1w_1, x_3z_3, y_4w_5 in the four factors are forced, and M_45=1. Thus γ_2(Q)≠0 and σ≥2. This proof is valid for every m≥6 multiple of six.

Consequence: no function solely of the three balanced flattening ranks (and side dimensions) can give a growing universal lower bound when all three ranks are maximal. This does not concern more sophisticated simultaneous structural invariants.

## LB09. An explicit four-partite MDS candidate and ordinary lower bound

For every odd prime p, let four groups of p variables each be indexed by F_p, while the coefficient field remains F_2. Define
$$Q_p=\sum_{a,b\in F_p}x_a y_b z_{a+b}w_{a+2b}.$$
This is the incidence tensor of the linear code C={(a,b,a+b,a+2b):a,b∈F_p} (two orthogonal Latin squares). Any two coordinates determine the other two, because the four linear forms a,b,a+b,a+2b are pairwise independent over F_p. Therefore all three balanced flattenings are permutation matrices of rank p².

Unconditional ordinary bounds: p≤σ(Q_p)≤p². The upper bound is its p² monomials. For the lower, project all first-group variables except x_0 to zero. The result x_0 Σ_b y_b z_b w_{2b} has a cubic coefficient consisting of p disjoint monomials. Historical Theorem M (LB05) gives strength≥p; the displayed p monomials give equality for this restriction. Strength is monotone under linear images. Hence the full form has strength≥p. This lower bound is linear in the total dimension n=4p, not superlinear.

## LB10. The divided-power height misses at least two products for Q_p

Claim: h_gamma(Q_p)≤p−2 for every odd prime p.

Proof. A coefficient of γ_j(Q_p) is the parity of j-edge matchings of the four-partite code hypergraph that cover exactly the indicated vertex sets. Full matchings have p edges. The involution (a,b)→(a,−a−b) acts on the four coordinates as (a,b,c,d)→(a,−c,−b,−d), preserving the code and all full matchings. In an invariant matching, each edge must be fixed individually because an edge and its image have the same first coordinate. A fixed edge satisfies a+2b=0. All fixed edges share fourth coordinate zero, so no matching of size≥2 is invariant. Thus the number N of full matchings is even and γ_p=0.

Any matching of size p−1 leaves exactly one vertex in each of the four groups. Since the sum of the elements of F_p is zero for odd p, subtracting the coordinate sums of the selected edges from zero shows that the four missing labels satisfy both defining linear equations of C. Thus they form a unique missing edge e, and the partial matching extends to a full matching. Conversely a full matching containing e gives such a partial matching by deleting e. The group C of translations is transitive on edges. Every edge belongs to the same number of full matchings, which by counting incidences is pN/p²=N/p. Since p is odd and N is even, this number is even. Every coefficient of γ_{p−1} vanishes, proving the claim. The degree bound excludes j>p.

Consequently σ(Q_p)−h_gamma(Q_p)≥2. For p=3,5,7 direct enumeration gives h_gamma=1,3,5 respectively. We do not assert equality h_gamma=p−2 at all p. The bound on σ itself remains linear.

## LB11. Quadratic lower bounds in the translation-invariant model

Let G=C be the additive group of code translations, acting on the four variable groups coordinatewise. Its order p² is odd, and Q_p is G-invariant. Define R_bal^G(Q_p) as the minimum sum of three flattening ranks, over decompositions Q_p=T_12+T_13+T_14 in which each T_ij is individually G-invariant, and the rank of each component is evaluated in its corresponding balanced partition. Ordinary balanced partition rank does not impose these invariance conditions.

**Theorem.** R_bal^G(Q_p)=p². Also, every G-invariant exterior lift H∈Λ²(Λ²V) with μ(H)=Q_p satisfies rank(H)/2≥p²/6.

Proof. Extend scalars to a finite field K of characteristic two containing a primitive p-th root ζ. Rank over F_2 equals rank after scalar extension. In variable group i use Fourier basis v_{i,r}=Σ_{u∈F_p} ζ^{ru} x_{i,u}; use the appropriate variable symbol for each group. Translation by c∈C acts on v_{i,r} with eigenvalue ζ^{-r c_i}. The Fourier basis is invertible because p is odd. Hence the invariant subspace of the four-partite tensor space has basis indexed by C^⊥={r∈F_p^4: Σ_i r_i c_i=0 for every c∈C}. Its dimension is p². The Fourier coefficients of Q_p are one on all C^⊥ and zero elsewhere: the inverse transform yields the character sum over C divided by p⁴, which is p²/p⁴=1 in characteristic two on C^⊥ and zero otherwise.

Every pair projection of C^⊥ is bijective. Indeed, if a vector of C^⊥ projects to zero on a pair of coordinates, it is supported on the complementary pair. The projection of C onto this complementary pair is surjective; orthogonality then forces that vector to be zero. Both domain and codomain have size p².

It follows that in any of the three balanced flattenings, the Fourier matrix of any invariant tensor has at most one nonzero entry in each row and column. Its rank is exactly the number of its nonzero Fourier coefficients. Since the three invariant components sum to Q_p, at least one of them is nonzero at every one of the p² positions of C^⊥. Their rank sum is at least p². Conversely taking T_12=Q_p and the other components zero attains p².

Now decompose E=Λ²V as the direct sum of its ten multidegree spaces (four pure groups and six cross pairs). Every summand is G-stable. Project a lift H to each of its three complementary cross-pair blocks, yielding tensors T_12,T_13,T_14 in the four-partite space. Each is G-invariant if H is G-invariant; the sum is precisely the (1,1,1,1) component of μ(H), which is Q_p. The flattening matrix for each component is a submatrix of the contraction matrix of H in the compatible basis. Thus its rank is at most rank(H). The exact invariant rank sum implies p²≤3rank(H). This gives rank(H)/2≥p²/6. Invariant lifts exist: the sum of the monomial lifts (x_a y_b)∧_E(z_{a+b}w_{a+2b}) is invariant and has rank 2p².

**Orbit tradeoff for arbitrary lifts.** Let H be any lift of Q_p of rank 2t, and let d be its orbit size under G. Since d is odd, the sum of the d distinct translates of H is an invariant lift of Q_p. Rank subadditivity gives rank of the sum at most 2td. Therefore
$$td\ge p^2/6.$$
In particular, for t<p²/6 no lift of rank 2t is G-invariant, and every such lift has an orbit of size at least p (orbit sizes divide p²). This includes minimal lifts if their strength is in that range.

**Crucial limitation.** These are restrictions on symmetry-preserving decompositions, not on arbitrary strength. Averaging can increase rank enormously: the orbit of the single monomial x_0y_0z_0w_0 under G consists of p² monomials, and their sum is Q_p with full rank p² in every flattening. Thus an argument that replaces an arbitrary low-rank decomposition by its average without accounting for rank growth is invalid. No bound on arbitrary symmetry-breaking cancellation has been proved.

## Phase B computational follow-up

The previous witnesses for XOR8, AP8, AP9 and AP10 were independently multiplied back and verified. A rank-four lift encoding for σ≤2 was refined by symplectic pivot normalization: choose any nonzero target coefficient; at least one of its three pairings contributes 1. In each of the three branches, fix the two coefficient-space row vectors for that pairing to e_1,f_1 by a symplectic change of basis. The remaining Sp_2 on the orthogonal complement permits the first nonzero residual to be e_2 and the first independent residual to be f_2. The nine branches (three for each of AP9, AP10, XOR10) were actually run with 4000 ms timeout each, all returned unknown. A further fixed-factor test for XOR8, fixing A=x_0x_1+x_2x_3+x_4x_5+x_6x_7, also returned unknown at 5000 ms; if it had succeeded it could have extended the XOR8 decomposition to two products for XOR10. No bound follows from these timeouts. AP9 [2,3], AP10 [2,4], XOR10 [2,3] remain certified intervals.

Actual check.py output verifies all three ranks for m=6,12,18,24,30,36 (LB08), and for p=3,5,7,11,13,17,19,23,29,31 (LB09), as well as the disjoint-triple slices and orbit sizes. mds_gamma.py computes exact heights for p=3,5,7 by maintaining parity of covered-vertex sets while processing one first-coordinate vertex at a time. It is exact for those finite parameters. No numeric verification of the invariant-rank lower bound is claimed; its proof is algebraic.

## Literature update (2026-11-29)

A recent related result is Arth Singh, "Lower Bounds for Naslund's Crossing Problem", submitted 2026-11-15, https://www.alphaxiv.org/abs/2611.naslund-lower-bound. The reported Lean-verified lower bound is P(n)≥67n/49 for n≥7, over every field, for the crossing tensor δ_{i,l}δ_{j,k} with only the TWO allowed pairings 12|34 and 13|24. Source: https://github.com/Arth-Singh/crossing-lower-bounds, tag lean-v1, Challenge.lean definitions and statement sixtyseven_fortyninths; also inspected the beginning of the actual SixtySevenFortyNinths.lean source on main (hugo_L7_core, seven-slice certificate). Did not run Lean or audit the complete proof. The source reports a barrier to attaining even 2n using just its slice-space inequalities. This gives more recent context than Karam's 2023 question, but remains linear and does not resolve the all-three-pairing model: the crossing tensor has rank one in the third pairing. No novelty claim for LB08–LB11.

Next work: focus on arbitrary (noninvariant) decompositions of Q_p, specifically quantify cancellation among the three Fourier-realized components. Do not infer a general lower bound from the invariant bound. Continue finite AP9/AP10/XOR10 certificate work where useful; Phase B unresolved cases remain explicitly recorded. Other agent's Phase A cross-check found no gap, and independent R032 witnesses corroborate the n=8 results. No proof of unrestricted superlinear strength or P != NP has been obtained.

## Auditor revision (2026-12-04, second AI audit, run 13)

No statement was changed. Clarifications only; details and tests in
[audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md](../audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md).

1. LB08. "Both traces vanish because there are an even number of identical
   blocks" is imprecise: tr(M)=0 for any number of blocks (the companion
   matrix of u³+u+1 has trace 0); only tr(M⁻¹) needs the even number (one
   block has tr(M⁻¹)=α⁶+α⁵+α³=1). Consistently, for m=3 and m=9 the 12|34
   flattening has rank m²−1 while the other two are full (computed). The
   statement for 6 | m is unaffected.
2. LB10. The involution (a,b)→(a,−a−b) is not a coordinatewise map of
   labels: on vertices it is x_a↦x_a, y_b↦z_{−b}, z_c↦y_{−c}, w_d↦w_{−d}
   (it exchanges groups 2 and 3). It is an automorphism of the code
   hypergraph, which is all the argument uses. For p=3 the code has no two
   disjoint codewords at all (computed), so γ_2=γ_3=0 trivially there.
3. LB11. The proof of the lift bound uses only rank(T_ij) ≤ rank(H) for each
   of the three blocks, that is p² ≤ 3·rank(H). The value R_bal^G(Q_3)=9 was
   confirmed by exhausting the 2^18 invariant binary decompositions.
4. Not checked by the auditor: the Z3 timeouts of the computational
   follow-up, check.py and mds_gamma.py (heights 1, 3, 5 were recomputed with
   independent code instead), and the literature paragraph (the cited
   2026 preprint and repository were not opened; the alphaxiv address given
   is not in the usual numeric form).
