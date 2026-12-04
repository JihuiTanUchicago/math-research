# Phase C third batch: rigidity on half of the quadratic space

Baseline main 21b1e880d385b969add2f605fbcc075142a33159, read MASTER, registry and Phase C_02. No remote changes as of pre-archive check. Scope only explicit exterior quadratic-product strength; no deadline, ETH assumption, SAT/ALG line or FPT/hardness optimization. Phase B unresolved values unchanged. This batch gives exact restricted lower bounds and a specific barrier to extending them, not unrestricted superlinear strength.

## LB15. Exact strength on enlarged factor spaces

Let p be an odd prime, N=p², and C the parameter plane of the MDS code in LB09. Write the four linear coordinate maps ℓ_1=a, ℓ_2=b, ℓ_3=a+b, ℓ_4=a+2b. They are pairwise independent over F_p. All exterior coefficients are over F_2. Let E_ij=V_i⊗V_j⊂Λ²V, E_ii=Λ²V_i, and e_{ij,c}=x_{i,ℓ_i(c)}x_{j,ℓ_j(c)}. For each distinct pair i,j the map c↦e_{ij,c} is a bijection to the monomial basis of E_ij. Recall F_c=Σ_{i<j}e_{ij,c}, W=span(F_c), L_i=Σ_u x_{i,u}, Q=Q_p, and J=Σ_{c<d} F_c∧_E F_d.

**Theorem.** For any partition ij|kl into two pairs, and any subset P⊆{1,2,3,4} of at most two group indices, define
$$S_{ij|kl,P}=W+E_{ij}+E_{kl}+\sum_{r\in P}E_{rr}.$$
Then
$$\min\{\operatorname{rank}H/2:H\in\Lambda^2S_{ij|kl,P},\,\mu(H)=Q\}=(N+1)/2.$$
The sum defining this space is direct (project W onto an unaffected cross pair). Its dimension is 3N+|P| binom(p,2); at |P|=2 this is 4p²−p, exactly half of dim Λ²V. The upper bound follows by LB12 with B=L_i L_j, D=L_k L_l; the same identity μ(J)=Q+L_1L_2L_3L_4 holds for all partitions, so J+B∧_E D is a lift of rank N+1.

**Lower bound, step 1: rectangle constraints.** Write H_W for the W-W block of H in the indicated direct sum, with symmetric off-diagonal coefficients h_cd. Consider a cross pair of groups r,s on opposite sides of ij|kl. Their cross pair space is not independently adjustable. If not both r,s belong to P, the (2,2) coefficients on these two groups receive no pure-pure contribution and only H_W contributes. For any four distinct rectangle corners in (ℓ_r,ℓ_s) coordinates, the two diagonal-pair coefficients h must agree, exactly as in LB13. At fixed midpoint m=(c+d)/2 these identities say h_{m+v,m−v} is invariant under reflection of one of the two coordinates of v in the pair projection. If one projected coordinate is zero, the reflected vector is v or −v and invariance holds without invoking a quartic coefficient.

There are four cross pairs joining the sides. At most one is contaminated by pure-pure contributions, since |P|≤2. Among any three of these pair reflections, two share one coordinate, say i; use the other coordinate j of the same side as the second parameter coordinate. In these coordinates ℓ_k=α a+β b and ℓ_l=γ a+δ b with all coefficients nonzero and α/β≠γ/δ. The two reflections negating a and fixing ℓ_k or ℓ_l are (−a,b+2αa/β) and (−a,b+2γa/δ). Their composition is a nontrivial shear fixing the b-axis. The third reflection is from a cross pair incident with j; choosing the sign to negate b and fix the other linear form sends the b-axis to a different line (since all coefficients nonzero). Conjugating the first shear by the third reflection gives a shear fixing this other line. In a basis along the two distinct fixed lines these two unipotents are nontrivial upper and lower elementary shears. Since p is prime, powers give arbitrary coefficients in F_p; elementary shears generate SL_2(F_p). This group is transitive on nonzero vectors (extend to determinant-one bases). If the shared coordinate is j or on the other side, interchange labels in this argument. Consequently
$$h_{cd}=\lambda_{(c+d)/2}.$$

**Step 2: midpoint constraints.** Choose any r∉P and take u,v to be the two group indices on the opposite side of the partition. Consider repeated group r and singleton groups u,v. The only possible contributions to this (2,1,1) multidegree are the product of the cross pairs ru,rv, or a pure r factor times a uv factor. The latter is absent, and the former is solely from H_W, because ru,rv are not independently adjustable.

Use (ℓ_u,ℓ_v) as coordinates, and write ℓ_r=α ℓ_u+β ℓ_v with αβ≠0. Fix distinct repeated labels b,b' and singleton labels s,t. The two contributing pairs of parameter points are
$$(s,(b-\alpha s)/\beta),\quad ((b'-\beta t)/\alpha,t)$$
and the same pair with b,b' exchanged. Their midpoints differ by
$$((b-b')/(2\alpha),(b'-b)/(2\beta)),$$
a nonzero vector of ker ℓ_r. Every midpoint and every nonzero displacement in that line occurs: choose b+b' to be twice the desired ℓ_r(midpoint), choose b−b' for the displacement, and vary s,t to obtain the desired first midpoint coordinate. Each pair consists of distinct points since their ℓ_r labels differ. Vanishing of the target coefficient implies λ is constant along every line parallel to ker ℓ_r. There are at least two indices r∉P, and their kernels are distinct lines since the coordinate maps are pairwise independent. Therefore λ is globally constant, H_W=λJ.

**Step 3: cancellation and rank.** In the four-partite projection, the two complementary pair blocks other than the selected ij|kl block arise solely from H_W. In either such balanced flattening indexed by codeword pairs c,d, the J block has coefficient one when c≠d and zero when c=d. Its associated tensor is therefore L_1L_2L_3L_4+Q, independently of the pairing. The two components coincide and cancel in characteristic two, even if λ=0. Pure-group factors cannot contribute to the four-partite projection. Hence the entire target must be provided by the selected ij|kl block of the full lift in the coordinate basis of Λ²V. Its matrix is the permutation matrix of Q and has rank N. A submatrix has rank at most that of H, so rank H≥N; its rank is even and N odd, hence rank H≥N+1. QED.

This proof is simpler than using a Schur complement of H_W and its mixed blocks. It proves exact rigidity on eighteen spaces of half the dimension of Λ²V (3 partitions × 6 choices of P). The result is not a lower bound on lifts whose factors combine arbitrary directions from different such spaces.

**Necessary condition for improvement.** Any lift of half-rank <(N+1)/2 must have its support not contained in any S_{ij|kl,P}. In particular, if its pure components are supported in at most two groups, then for every complementary partition the four cross-pair coefficient functions on codewords outside that partition cannot all coincide on every support vector. This is a linear subspace membership obstruction, not a quantitative lower bound on dim(S+Supp(H))/S.

## LB16. Exact rank amplification in the rectangle equation

This is a barrier to proving a robust version of LB15 by controlling each rectangle residual in ordinary matrix rank. On a p×p pair block let I be the identity and P the cyclic shift matrix (P_ab=1 iff b=a+1 mod p). Define the symmetric alternating N×N matrix
$$K=\operatorname{vec}(I)\operatorname{vec}(P)^T+\operatorname{vec}(P)\operatorname{vec}(I)^T.$$
It has rank two since the two vectors are independent. With the rectangle reshuffling (K^Γ)_{ab,cd}=K_{ad,cb}, the matrix K+K^Γ gives the repeated (2,2) coefficient of the product at rectangle corners; zero rows/entries for coincident labels are automatically accounted for by the formula.

**Claim.** rank K^Γ=N−p and rank(K+K^Γ)=N−p+2.

Proof. Identify the column vector with a matrix X. Summing over c,d shows K^Γ acts by X↦X^T P+P X^T. Its kernel consists of X for which X^T commutes with P. Over a splitting field P has p distinct eigenvalues (its characteristic polynomial z^p−1 is separable in characteristic two for odd p). A commuting matrix in its eigenbasis must be diagonal, giving centralizer dimension p, hence rank N−p, also over F_2 by scalar extension.

Both I and P are in this kernel (P^T=P^−1). The two functionals with coefficient vectors vec(I),vec(P) have independent restrictions to ker K^Γ: evaluating on I,P gives the identity matrix since their supports are disjoint and each contains p odd entries. Thus span(vec(I),vec(P)) meets (ker K^Γ)^⊥ trivially. Since K^Γ is symmetric, (ker K^Γ)^⊥=im K^Γ; hence im K∩im K^Γ=0. Consequently (K+K^Γ)X=0 iff both KX=0 and K^Γ X=0. On the p-dimensional kernel of K^Γ, K has rank two by the independent restrictions. The sum has kernel dimension p−2 and rank N−p+2. QED.

This example is realizable as the pair-block projection of a rank-two lift F∧_E E with F∈W and one new direction E: choose the coefficient function of F on codewords so its projection on this pair block is I, using the pair projection bijection, and choose E supported in just this block with coefficient P. E∉W. Therefore even one outside direction can create a rectangle-equation residual with ordinary matrix rank Θ(p²). (The same example would not escape LB15 because that direction lies within an allowed complementary pair space.)

**Limitation.** This is not a counterexample to the conjectured rank-drop bound for actual lifts of Q. F∧E need not itself be a kernel element. Other multidegree equations correlate the residuals, and cancellation with the W-block is highly constrained. It refutes only the proposed proof strategy of bounding each reshuffled residual by O(k p^α), α<1, using its originating low rank alone. A robust simultaneous invariant would need to exploit the shared outside directions across all pair blocks.

## Computational verification

Ran phase_c3_check.py with the previously archived pilot.py. For p=3,5,7 and each of the three partitions, build the columns for μ on Λ²W and project to the clean repeated multidegrees used above. Their kernel dimension is exactly one in every case, including all six choices of two pure groups (54 full linear systems), confirming the forcing of a constant W block. For no pure groups, additionally checked the mixed W⊗E_ij and W⊗E_kl constraints using (2,1,1) patterns with a repeated group on the selected pair side. Their kernels have dimension N+1: constant off-diagonal plus arbitrary diagonal matrices. This latter observation also follows by composing the swaps: for fixed column d=(a',b'), swapping a,a' while fixing either opposite-group coordinate gives a nonzero translation of the row b if a≠a'; swapping b,b' gives a translation of row a if b≠b'. Hence all off-diagonal entries in a column coincide, and the swaps then equate off-diagonal values of adjacent columns along each parameter coordinate. Diagonal entries do not contribute because the two factors share a variable in every tested term. It is not required by the shorter proof of LB15. Directly checked all four graph-lift deformations F_c+α e_ij,c+β e_kl,c (α,β binary): their all-pairs product sum is Q+L_1L_2L_3L_4 if α=β=0, zero otherwise.

Computed the rank of K+K^Γ for ten odd primes 3 through 31, all exactly p²−p+2. These computations verify specific finite statements, not asymptotic claims beyond the proofs. No new unrestricted strength computation or exclusion was obtained this round. AP9 [2,3], AP10 [2,4], XOR10 [2,3] remain unresolved.

## Next research decision

LB15 considerably enlarges the region where exact quadratic rigidity holds. LB16 demonstrates why a naive low-rank-error approach to enlarging it further fails. To investigate arbitrary lifts, next use the joint system of clean/contaminated multidegrees and the common coefficient-space dimension of all deviations, not separate reshuffled ranks. In particular test whether small simultaneous perturbations can satisfy the repeated-group equations while changing the W-block by high rank. Do not treat this as an established obstruction to unrestricted linear strength. The only certified general MDS range is p≤σ(Q_p)≤(p²+1)/2. Literature search on balanced partition rank and Latin-square tensors located no directly applicable general lower bound in this round; the published Karam/Naslund and Brand–Kaski–Wang context remains as in earlier notes. No exhaustive novelty claim.

## Auditor revision (second AI audit, 2026-12-04)

No statement or proof step above was changed. Two remarks, see
audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md.

1. (LB15, role of |P| <= 2.) The hypothesis is used twice: at most one of
   the four cross pairs is contaminated (step 1), and at least two indices
   r lie outside P (step 2). It is needed for this proof: at p=3, split
   12|34, for each of the four P with |P|=3 and for P={1,2,3,4}, the
   kernel of mu on Lambda^2 S contains elements whose W-W block is not a
   multiple of J and whose selected 12-by-34 block is nonzero
   (audits/scripts/audit_lb_phase_c_03_04.py, "controls"). This does not
   decide whether the minimum half-rank drops below (N+1)/2 for |P|=3.
2. (LB16.) The centralizer of the cyclic shift P has dimension p over any
   field, because P is a companion matrix (cyclic vector e_0); the
   splitting field is not needed.
