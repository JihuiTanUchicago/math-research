# HARD02: NP-completeness via CLIQUE and tensor subspace cover

Normalized English transcription of the alternative proof supplied in the originating conversation, 2026-11-29. Retained as an independent, quantitatively weaker route than R007. Pending independent audit and novelty review. No ETH assumption. The only external complexity theorem needed is NP-completeness of CLIQUE (Karp 1972); all algebraic steps are given below.

## 1. Problem and NP membership

For V=F_2^n and Q∈Λ⁴V, define σ(Q)=min{t:Q=Σ_{i≤t}A_iB_i, A_i,B_i∈Λ²V}. Input is the dense quartic coefficient vector and a binary-encoded nonnegative integer t. Since each quartic monomial is a product of two quadratic monomials, σ(Q)≤binom(n,4). Accept directly when t is at least this bound; otherwise at most t pairs of quadratics form a polynomial-length certificate, verifiable by exterior multiplication. Thus QPD is in NP.

## 2. CLIQUE to separate-budget bipartite vertex cover (SBVC)

Given graph G with N vertices and M edges and target clique size q, assume 2≤q≤N and M≥binom(q,2); trivial cases map to fixed YES/NO instances. Construct the incidence graph H with left vertices V(G), right vertices E(G), and edges (v,e) when v∈e. Set b_L=q, b_R=M-binom(q,2).

A q-clique S gives a vertex cover L_0=S, R_0=E(G)\E(G[S]) meeting both budgets: every edge omitted from R_0 has both endpoints in S. Conversely, a cover meeting the budgets gives E(G)\R_0⊆E(G[L_0]). Hence
$$\binom q2\le M-|R_0|\le |E(G[L_0])|\le\binom{|L_0|}2\le\binom q2.$$
Equality throughout forces L_0 to be a q-clique. This is a deterministic polynomial reduction. SBVC is itself in NP.

## 3. Tensor subspace cover (TSC)

For T∈A⊗B⊗C, TSC_{a,b,c}(T) means there exist subspaces A_0,B_0,C_0 of dimensions at most a,b,c such that T belongs to
$$A_0\otimes B\otimes C+A\otimes B_0\otimes C+A\otimes B\otimes C_0.$$
Equivalently the tensor vanishes in (A/A_0)⊗(B/B_0)⊗(C/C_0), by choosing complements.

For bipartite H=(L,R,F), let A have basis a_e for e∈F, B basis b_u for u∈L, C basis c_v for v∈R, and T_H=Σ_{e=(u,v)}a_e⊗b_u⊗c_v. Then
$$H\text{ has SBVC with budgets }(b_L,b_R)\iff \operatorname{TSC}_{0,b_L,b_R}(T_H).$$
Forward: use spans of the selected vertex basis vectors. Reverse: A_0=0, so independence of a_e in the quotient identity implies (b_u+B_0)⊗(c_v+C_0)=0 for each edge. A pure tensor over a field vanishes iff one factor is zero. Thus the vertices whose coordinate basis vectors lie in B_0 or C_0 cover every edge. Their counts are at most the respective dimensions. Arbitrary, not just coordinate, subspaces are allowed.

## 4. Equal-budget forcing (original quadratic-size construction)

Let K≥max(a,b,c), and set L=2K+1. Add padding spaces P_A,P_B,P_C of dimensions K-a,K-b,K-c. For each padding vector p_{A,i}, add private L-dimensional auxiliary spaces in directions B and C with bases u_{A,i,j},v_{A,i,j}. Add tensor T_A=Σ_{i,j}p_{A,i}⊗u_{A,i,j}⊗v_{A,i,j}. Construct T_B,T_C by cyclically permuting the directions. All original, padding, and private auxiliary spaces in each direction are in direct sum. Write extended spaces as Ahat,Bhat,Chat, and That=T+T_A+T_B+T_C.

Claim: TSC_{a,b,c}(T) iff TSC_{K,K,K}(That). Forward: enlarge the original covering subspaces by the corresponding padding spaces. Reverse: let Ahat_0,Bhat_0,Chat_0 be a cover within K. For α annihilating Ahat_0, contraction of That in the first direction belongs to Bhat_0⊗Chat+Bhat⊗Chat_0, so its matrix rank is at most 2K. Projection onto the private B,C blocks for p_{A,i} isolates α(p_{A,i}) times the L×L identity. Since projection does not increase rank and L>2K, α(p_{A,i})=0. Hence P_A⊆Ahat_0 by double annihilation. Symmetrically P_B⊆Bhat_0, P_C⊆Chat_0. Project back to A,B,C: each covering subspace loses at least its padding dimension and all added tensors vanish. This recovers the original budgets. Total additional dimension O(K²). Choose K=2 ceil(max(a,b,c)/2), and write K=2k. Thus the equal even-budget problem is NP-hard.

## 5. Equal-budget tensor cover to relative QPD

Put X=A⊕B⊕C⊕span(z), U=Λ²A⊕Λ²B⊕Λ²C, Q=zT, and work in R=ΛX/(U). Here the degree-four component is z(A⊗B⊗C); repeated blocks vanish, as does z². Degree two consists of AB, AC, BC, zA,zB,zC components. Write F=F_AB+F_AC+F_BC+z(f_A+f_B+f_C), and G analogously. Then in R,
$$FG=z(f_AG_{BC}+g_AF_{BC}+f_BG_{AC}+g_BF_{AC}+f_CG_{AB}+g_CF_{AB}).$$
Claim: σ_U(Q)≤k iff TSC_{2k,2k,2k}(T), where σ_U(Q)=min_{H∈UΛ²X}σ(Q+H).

Forward: a k-product decomposition in R yields covering spaces spanned in each direction by its 2k linear components f_{i,A},g_{i,A}, etc. Reverse: expand the cover along a basis of each covering space, padding with zeros, to write
$$T=\sum_{j=1}^{2k}(a_jM_j^{BC}+b_jM_j^{AC}+c_jM_j^{AB}).$$
For i=1,...,k take
$$F_i=M_{2i}^{AB}+M_{2i}^{AC}+M_{2i}^{BC}+z(a_{2i-1}+b_{2i-1}+c_{2i-1}),$$
$$G_i=M_{2i-1}^{AB}+M_{2i-1}^{AC}+M_{2i-1}^{BC}+z(a_{2i}+b_{2i}+c_{2i}).$$
The displayed multiplication identity gives ΣF_iG_i=zT. This proves the equivalence with completely arbitrary factors.

## 6. Elementary relative-to-unrestricted forcing

This section deliberately does not invoke R002, R004, R006 or R008.

For W binary, E_W=Λ²W and μ_W:Λ²E_W→Λ⁴W sends F∧_E G to FG, since F²=0. A bivector's rank is the rank of its contraction map, its support the image. A rank-2a bivector is a sum of a wedge pairs of independent factors.

Double contraction: for Q=Σ_{j≤a}F_jG_j,
$$\iota_y\iota_xQ=L(x,y)+R(x,y),$$
where L=Σ_j[F_j(x,y)G_j+G_j(x,y)F_j] and R=Σ_j[(ι_xF_j)(ι_yG_j)+(ι_yF_j)(ι_xG_j)]. This follows from Leibniz twice. R has rank at most 4a since its 2a summands are decomposable.

Kernel bound: if K∈ker μ_W has rank 2a, choose its independent normal-form factors. The contractions K^\sharp(x∧y)=L(x,y) all have rank at most 4a since Q=0. Decomposable dual bivectors span E_W*, so these contractions span Supp(K) of dimension 2a. A basis of such contractions and rank subadditivity show every element of Supp(K) has rank at most 8a².

**Forcing theorem.** Let Q∈Λ⁴X, p=dim X, and D_1,...,D_r independent in Λ²X spanning U. For t=k+r, let P_1,...,P_r be independent probes on disjoint Y whose span has minimum nonzero rank >8t²+2tp. Then
$$\sigma(Q^*)\le t\iff\sigma_U(Q)\le k,\qquad Q^*=Q+\sum_iD_iP_i.$$
The r=0 case is immediate. Forward: if Q=Σ_{j≤k}F_jG_j+Σ_iD_iH_i, replace the latter factors by H_i+P_i.

Reverse: pad an arbitrary decomposition of Q* to t products. Let H be a standard 2t-dimensional symplectic coefficient space with pairs e_j,f_j, form ω, inverse bivector Ω=Σ e_j∧f_j. Map these pairs to the factors via Ψ and write Ψ=α+γ+β into Λ²X⊕(X⊗Y)⊕Λ²Y. The pure Y component vanishes, so K_Y=(Λ²β)(Ω) lies in ker μ_Y, of rank≤2t. Each element of S_Y=Supp(K_Y) has rank≤8t² by the elementary kernel bound.

Write each mixed component γ(h) along a basis of X. The Y coefficients across the 2t basis vectors of H span a space M of dimension≤2tp. The (2,2) contribution R of mixed products belongs to Λ²X⊗Λ²M. Every element of S_Y+Λ²M has rank at most 8t²+2tp. Hence it meets the probe span trivially. Choose dual functionals λ_i on Λ²Y with λ_i(P_j)=δ_ij and annihilating S_Y+Λ²M.

Define h_i by ω(h_i,v)=λ_i(β(v)). The (2,2) identity is
$$\sum_iD_i\otimes P_i=\sum_{j≤t}[\alpha(e_j)\otimes\beta(f_j)+\alpha(f_j)\otimes\beta(e_j)]+R.$$
Contract with λ_i: α(h_i)=D_i. Thus the h_i are independent. Moreover ω(h_i,h_j)=K_Y(λ_i,λ_j)=0, since λ_i annihilates S_Y. The h_i span an isotropic subspace.

Complete to a symplectic basis: choose g_j with ω(h_i,g_j)=δ_ij, possible by nondegeneracy. Let C_ij=ω(g_i,g_j), choose L+L^T=C, and set h'_j=g_j+Σ_iL_ij h_i. Then ω(h'_i,h'_j)=0, ω(h_i,h'_j)=δ_ij; the span is nondegenerate. Complete its orthogonal complement by standard symplectic elimination. Thus Ω=Σ_i h_i∧h'_i+Σ_{j≤t-r}u_j∧v_j. Taking pure X products,
$$Q=\sum_iD_i\alpha(h'_i)+\sum_{j≤k}\alpha(u_j)\alpha(v_j).$$
This proves relative strength≤k and the equivalence.

## 7. Explicit probes and composition

For ℓ≥1 and r≥1 choose Y with independent u_0,...,u_{ℓ-1},v_0,...,v_{ℓ+r-2}. Put P_i=Σ_{j=0}^{ℓ-1}u_jv_{j+i-1}. In a nonzero combination the cross-block rows are coefficient vectors of z^j f(z), for nonzero f of degree≤r-1. They are independent since F_2[z] is an integral domain; the alternating rank is 2ℓ. Thus the probes are independent, and dim Y=2ℓ+r-1. Take ℓ=4t²+tp+1, so the threshold is exceeded.

Compose Sections 2–5: from CLIQUE construct the incidence tensor, force equal even budgets, and take X=Ahat⊕Bhat⊕Chat⊕span(z), Q=zThat, U=Λ²Ahat⊕Λ²Bhat⊕Λ²Chat. Take a basis D_i of U, r=dim U, t=k+r, and probes from above (omit if r=0). The output (Q*,t) satisfies G contains a q-clique iff σ(Q*)≤t. All steps are deterministic.

For N original graph vertices: M=O(N²), K=O(N²), k=O(N²); original tensor dimension O(N²), padding adds O(K²), so p=O(N⁴). Then r=O(N⁸), t=O(N⁸), ℓ=O(N¹⁶), n=O(N¹⁶), dense output length O(N⁶⁴). All loops and arithmetic are polynomial in the explicit input size. Together with NP membership, QPD is NP-complete.

## 8. Consequences and status

The multiplication-lift formulation σ(Q)=min_{μ(T)=Q}rank(T)/2 follows in both directions from normal form, giving hardness of the particular affine alternating MinRank family defined by μ. R008 separately gives a deterministic FPT algorithm, pending audit. QPD∈P iff P=NP; this is not a resolution of P versus NP.

The alternative proof's earlier optimization HARD02-C uses shared shifted-row matrix spaces per padding direction (rank 2K+1 on every nonzero combination) instead of separate private blocks for each padding vector. It reduces added dimension to O(K), and hence t to O(N⁴), n to O(N⁸). This follows by the same annihilator proof in Section 4: contract and project onto the shared auxiliary blocks, where a nonzero coefficient vector gives independent shifted polynomial rows, exactly as in Section 7. It is quantitatively weaker than R007 and no further optimization is planned. The main archived hardness theorem is R007.

Reference: Richard M. Karp, "Reducibility Among Combinatorial Problems", Complexity of Computer Computations, pp. 85–103 (1972).

Review scope: proof read by an AI assistant, not independently peer reviewed or machine checked. No novelty claim, no new experiments. No ETH-dependent lower bounds are asserted.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_HARD02_CLIQUE_HARDNESS.md](../audits/AUDIT_HARD02_CLIQUE_HARDNESS.md).
Second AI audit: no gap found. No statement changed. Reading notes:

1. Section 4, "cyclically permuting the directions": one explicit reading is
   T_B = sum v_{B,i,j} (x) p_{B,i} (x) u_{B,i,j} (auxiliary blocks in the C
   and A directions) and T_C = sum u_{C,i,j} (x) v_{C,i,j} (x) p_{C,i}. Any
   placement works, because the reverse argument only needs that, after
   contracting with alpha in direction A, the terms coming from T, T_B and
   T_C have zero projection onto the private block U_{A,i} (x) V_{A,i}; this
   holds since all blocks are in direct sum.
2. Section 4, "project back": the projection Ahat -> A is along the padding
   and auxiliary spaces; dim pi(Ahat_0) <= dim Ahat_0 - dim P_A <= a because
   P_A lies in Ahat_0 and in the kernel.
3. Section 6, kernel bound: in characteristic two the identity
   0 = L(x,y) + R(x,y) gives L = R, which is where "rank at most 4a" comes
   from; the bound 8a^2 uses a basis of 2a contractions.
4. Section 6, completion: C is symmetric with zero diagonal, so L can be
   taken as the strictly upper triangular part of C.
