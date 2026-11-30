# R007: Linear-parameter NP-hardness of exterior quadratic-product strength

Normalized English transcription of the complete proof supplied in the originating conversation, 2026-11-29. The recovered proof is not claimed to be the verbatim historical text. Pending independent audit, not peer reviewed or machine checked. This is the main hardness route for Paper I; HARD02 is an alternative with weaker quantitative bounds. No ETH assumption is used.

## Theorem

For a 3-CNF with m clauses there is a deterministic polynomial-time reduction to the decision problem σ(Q)≤t over F_2, with t≤86m and ambient dimension n=O(m^{3/2}). For m≥1 the constructed instance in fact has strength t if satisfiable and t+1 otherwise.

All products are exterior products in characteristic two. Set E=Λ²V, μ:Λ²E→Λ⁴V, μ(F∧_E G)=FG. Alternating normal form gives σ(Q)=min_{μ(T)=Q}rank(T)/2. For U⊆Λ²V let I_4(U)=UΛ²V and σ_U(Q)=min_{H∈I_4(U)}σ(Q+H).

Dependencies: R001 (double contraction identity, BASIC_IDENTITIES.md), R004 (the final theorem of HALF_DIMENSION.md, which applies to any reference lift of rank 2t, not just a lift already known minimal), and R006 (R006_SHARP_FORCING.md). R004's reconstructed proof includes the formerly missing boundary case H4. R006 uses the classical trivial-spectrum dimension theorem of Quinlan (2011), not a complexity hypothesis. R029 can alternatively be used for the final forcing at a quadratic ambient dimension.

## 1. Linear-size rigid anchor

Put s=2m. Choose a power of two ℓ with 4s<ℓ≤8s. Let K=F_{2^ℓ}. Construct K deterministically by successive quadratic Artin-Schreier extensions: in a field of degree d over F_2 choose a basis element with absolute trace 1 (the trace map is nonzero and linear), then adjoin a root of T²+T+a. The map u↦u²+u has kernel F_2 and image the trace-zero hyperplane, so the polynomial is irreducible. Starting from F_2, this constructs the desired degree with polynomial bit complexity in ℓ using field arithmetic and basis trace evaluations. Nonzero trace follows because the trace polynomial Σ_{j=0}^{d-1}T^{2^j} is nonzero of degree less than 2^d.

Let Z=L⊕R, with L,R identified with K as vector spaces, and choose bases l_i,r_i. For a∈K let M_a denote multiplication by a and P_a=Σ_{ij}(M_a)_{ij}l_i r_j. For a≠0, rank P_a=2rank M_a=2ℓ. The map a↦P_a is injective and linear. Take any 2s-dimensional subspace of K and let its image be B with basis P_1,R_1,...,P_s,R_s (the R_i here are quadratic forms, not the vector space R). Put
$$Q_Z=\sum_{i=1}^s P_i R_i.$$

**Theorem 1 (anchor rigidity).** σ(Q_Z)=s. Any s-product decomposition is carried to the displayed one by a symplectic change of coefficient basis.

Proof. The displayed lift T_0=Σ P_i∧_E R_i has rank 2s and its support has minimum nonzero rank 2ℓ>8s. R004 says every lift of Q_Z of rank at most 2s is T_0. A shorter decomposition would give smaller rank, impossible. For any s-product decomposition f_i g_i, its lift is T_0, so its 2s factors are independent and span B. Both lists of factors are symplectic bases of the same nondegenerate alternating tensor; a symplectic change of the coefficient basis carries one list to the other and preserves the sum of products. This uses the stronger lift-uniqueness statement proved at the end of HALF_DIMENSION.md. Alternatively, if only factor-span equality is assumed, uniqueness within Λ²B follows by applying R001 to the difference lift: its rank 2r is at most 4s, so all decomposable contractions have rank at most 4r≤8s; these span its support in B, which has minimum rank >8s, forcing zero.

**Lemma 2 (linear syzygy).** Let H_1,...,H_d∈Λ²Z be independent, every nonzero combination of rank >2d. If Σ H_j w_j=0 for w_j∈Z, all w_j=0.

Proof. Let s_1,...,s_e be a basis of S=span(w_j), e≤d. Write w_j=Σ_k c_jk s_k and H'_k=Σ_j c_jk H_j. Then Σ_k H'_k s_k=0. Modulo span(s_m:m≠k), H'_k s_k=0. In the quotient, the kernel of multiplication by the nonzero vector s_k on degree two consists of multiples of s_k (choose a basis containing it). Thus H'_k∈S∧Z and rank H'_k≤2e≤2d, so H'_k=0. Independence gives c_jk=0 for every j,k.

## 2. Rank-one modules for 3-SAT

For each clause let α,β,γ be the literal-false indicators, each affine in a SAT variable. The clause holds iff αβγ=0, equivalently there is w with w=αβ and wγ=0. These equations are precisely the rank-at-most-one conditions for
$$\begin{pmatrix}1&\alpha\\\beta&w\end{pmatrix},\qquad
\begin{pmatrix}1&w\\\gamma&0\end{pmatrix}.$$
Introduce matrix entries as unknowns, impose the fixed entries and equalities between shared w's and equal or complementary literal occurrences by affine linear equations. This gives s=2m matrices and a nonempty affine space A=C_0+D⊆⊕_{i=1}^s Mat_{2×2}(F_2), dim D≤4s. It is nonempty before rank constraints since arbitrary original variable values and w's give a point. The formula is satisfiable iff a tuple in A has every matrix of rank at most one. Clauses of width less than three may repeat literals. Unused variables may be discarded. A formula with m=0 is handled by outputting a fixed YES instance with t=0.

## 3. Relative exterior strength construction

For each block i introduce output variables a_i,b_i,c_i,d_i and eight guards p_i,q_i,p'_i,q'_i,r_i,s_i,r'_i,s'_i. Shared variables are y,z; Z is the anchor space. All named variable blocks are disjoint. Set
$$A_i=p_iq_i+p'_iq'_i,\qquad B_i=r_is_i+r'_is'_i,\qquad C_i=\langle a_ic_i,a_id_i,b_ic_i,b_id_i\rangle.$$
Identify C_i with Mat_{2×2}(F_2) by the ordered output pairs. For u∈span(c_i,d_i), v∈span(a_i,b_i), uv is a rank-at-most-one matrix in C_i, and all such matrices arise this way. Transport A=C_0+D into ⊕ C_i (the same notation C_0,D is retained).
$$U_0=D+\langle p_ia_i,p_ib_i,r_ic_i,r_id_i:i\le s\rangle,$$
$$U=U_0+\langle yr'_i,zp'_i:i\le s\rangle+yZ+zZ,$$
$$Q_*=\sum_{i=1}^s(P_i+A_i)(R_i+B_i)+yzC_0.$$
Let X be the full relative variable space; dim X=12s+2+2ℓ=O(m). Let k=dim U≤4s+4s+2s+4ℓ≤42s.

Ideal monomial criterion: I_4(U) is contained in the span of quartic monomials containing a y-anchor or z-anchor pair, at least two output variables, or one of p_ia_i,p_ib_i,r_ic_i,r_id_i,yr'_i,zp'_i. This follows by expanding the generators (D contains only products of two output variables) and multiplying by quadratic monomials. A monomial with none of these patterns has zero coefficient in every member of the ideal. The criterion is only necessary in general; in the guard arguments below, membership for the listed allowed cases is verified using a monomial generator.

**Theorem 3.** σ_U(Q_*)=s if the formula is satisfiable, and s+1 otherwise.

Upper bound s+1: the displayed expression has s+1 products. Lower bound s: project all non-anchor variables to zero. The projection kills U and maps Q_* to Q_Z; use Theorem 1.

Forward: a satisfying tuple gives u_i∈span(c_i,d_i), v_i∈span(a_i,b_i) with Σ u_i v_i∈C_0+D. Set F_i=P_i+A_i+yu_i, G_i=R_i+B_i+zv_i. Their product differs from (P_i+A_i)(R_i+B_i) by
$$yu_iR_i+yu_iB_i+zv_iP_i+zv_iA_i+yz\,u_iv_i.$$
The first and third terms lie in the ideal by yZ,zZ. The second lies in the ideal by r_ic_i,r_id_i,yr'_i; the fourth by p_ia_i,p_ib_i,zp'_i. Finally yz(C_0+Σ u_iv_i) lies in yzD⊆I_4(U). Hence the relative strength is at most s.

Reverse: suppose Q_*≡Σ_{i≤s}F_iG_i mod I_4(U) for arbitrary quadratics. Adding U to any factor changes the sum only by an ideal element.

1. Anchor. Restrict to Z. By Theorem 1, after a symplectic change of pairs (on the full quadratics, not merely their projections), the pure anchor parts are P_i,R_i. Such a change preserves the lift and therefore the sum of products.

2. Eliminate anchor-local mixing. Terms with y or z times an anchor variable lie in U and can be dropped. For a local variable x other than y,z, write the mixed terms involving x as w_{i,x}x in F_i, w'_{i,x}x in G_i. The (3 anchor, 1 x) component of the target is zero, and none of these monomials meet the ideal criterion. Thus Σ_i(P_i w'_{i,x}+R_i w_{i,x})=0 in Λ³Z. Lemma 2 with d=2s applies since 2ℓ>4s. All mixed coefficients vanish.

3. Recover local parts. Write F_i=P_i+F_i^loc and G_i=R_i+G_i^loc. In the bidegree (2 anchor,2 local) component excluding y,z, the ideal is exactly U_0⊗Λ²Z (using the canonical tensor identification): all other generators contain y or z. Therefore
$$\sum_i[P_i\otimes(G_i^{loc}-B_i)+R_i\otimes(F_i^{loc}-A_i)]=0$$
in Λ²Z⊗(Λ²(local variables excluding y,z)/U_0), with the local parts projected to omit y,z. Independence implies the local parts agree with A_i,B_i modulo U_0 and terms involving y,z. Dropping U_0, write
$$F_i=P_i+A_i+yu_i+zu'_i+\alpha_i yz,\qquad G_i=R_i+B_i+yv_i+zv'_i+\beta_i yz,$$
where the four linear forms use only local variables other than y,z, and α_i,β_i are scalars.

4. Guard restrictions. The anchor-free component of Q_*+ΣF_iG_i is
$$y\sum_i(A_iv_i+B_iu_i)+z\sum_i(A_iv'_i+B_iu'_i)+yz(C_0+\sum_i(u_iv'_i+u'_iv_i+\beta_iA_i+\alpha_iB_i)).$$
For any output variable x (from any block), the following monomials occur uniquely in the indicated coefficient. They contain only one output variable, so no D-generator contributes:
| monomial | coefficient | allowed in ideal exactly when |
|---|---|---|
| y p'_i q'_i x | v_i(x) | never |
| y r_i s_i x | u_i(x) | x=c_i or d_i |
| z r'_i s'_i x | u'_i(x) | never |
| z p_i q_i x | v'_i(x) | x=a_i or b_i |
The forbidden cases follow from the monomial criterion; the allowed ones contain the generator r_ic_i/r_id_i or p_ia_i/p_ib_i. The other two guard patterns y r'_i s'_i x and z p'_i q'_i x are already in the ideal. Hence the output parts satisfy v_i^out=u_i'^out=0, u_i^out∈span(c_i,d_i), v_i'^out∈span(a_i,b_i).

5. Read the rank-one matrices. Project all guard and anchor variables to zero, retaining outputs and y,z. Under this algebra homomorphism U maps into D, and the target difference becomes yz(C_0+Σ u_i^out v_i'^out). Its yz-coefficient must lie in D: since D consists only of output quadratics, the (two output, one y, one z) component of its generated ideal is exactly yzD. Thus Σ u_i^out v_i'^out belongs to C_0+D and each block is rank at most one. Section 2 implies satisfiability. This proves Theorem 3.

## 4. Unrestricted forcing and parameter accounting

Take a basis H_1,...,H_k of U. Apply the radical-only case of R006 with fresh probes D_1,...,D_k chosen using the threshold for t_+=k+s+1. Set
$$\widehat Q_\varphi=Q_*+\sum_j H_jD_j,\qquad t=k+s.$$
By Theorem 3 and R006 at budgets t and t_+, and at t-1 (s≥2), monotonicity of the threshold and the forward construction imply σ(\widehat Q)=t on YES instances and t+1 on NO instances. The product budget t≤43s=86m. R006 gives probe dimension O(t_+^{3/2}), and X has dimension O(m), so n=O(m^{3/2}). Explicit Gaussian elimination, polynomial field construction, and shifted-row probes all take deterministic polynomial time, including writing the dense coefficient vector of size binom(n,4). The exact same relative construction and R029 instead give t≤86m, n=O(m²), independently of the sharper probe estimate.

NP membership: σ(Q)≤binom(n,4) by monomial decomposition. If t is larger, accept directly; otherwise the t pairs of binary quadratic coefficient vectors are a polynomial-length certificate, verifiable by exterior multiplication. Thus unrestricted QPD is NP-complete.

## 5. Unconditional complexity transfer

If unrestricted QPD admits a decision algorithm in time 2^{g(t)} n^{O(1)}, then 3-SAT with m clauses admits time
$$2^{\max_{0\le j\le86m}g(j)}m^{O(1)}$$
(after discarding unused variables, with polynomial input preprocessing). For nondecreasing g this is 2^{g(86m)}m^{O(1)}. In particular g(t)=o(t) gives a 2^{o(m)} algorithm for 3-SAT. This is a transfer statement, not a conditional lower bound or an unconditional assertion of exponential hardness. No result assumes ETH. Together with R008, it gives an algorithmic upper bound and a linear-parameter reduction, not a proven matching lower bound.

## Audit and provenance

Recovered from the user-supplied R007 proof, with clarifications: use the stronger reconstructed R004 (not assuming minimality); give explicit field construction; project guard AND anchor variables in step 5; choose probes for t+1 to certify the exact gap; handle binary-encoded budgets and nonmonotone runtime exponents. The original reported tests (5240 candidate maps, 736 guard checks, 60 forward certificates) were not rerun and do not test reverse soundness. No new computation or human review was performed. The two-classical-dependency route via R004 and R006 is complete on paper and awaits independent audit. The user's direction is to stop redundant hardness parameter optimization, retain alternate proofs, and prioritize algorithm-side research.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_R007_LINEAR_HARDNESS.md](../audits/AUDIT_R007_LINEAR_HARDNESS.md).
Second AI audit: no gap found (conditional on the cited theorem through
R006; unconditional with R029 at dimension O(m^2)). No statement changed.
Reading notes:

1. Theorem 3, reverse: a decomposition with fewer than s products is padded
   with zero products; Theorem 1 then excludes it, so exactly s nonzero
   pairs occur.
2. Section 4: the equivalence of R006 at budget t-1 needs t-1 >= k, that is
   s >= 1; "s >= 2" holds for every m >= 1 and is more than needed.
3. Letters: the s of R006 is 0 here; the a and r of R006 section 7 are
   this file's s and k.
4. The first proof of Theorem 1 uses R004 with t = s and 2l > 8s, exactly
   the hypothesis of the final theorem of HALF_DIMENSION.md; the alternative
   argument in Theorem 1 is self-contained given R001.
5. A computer check of the forward direction of Theorem 3 on the full
   construction (s = 2, l = 16, 58 variables; and s = 4, l = 32,
   114 variables) and of section 2 is in audits/scripts/audit_r007.py.
   Reverse soundness is not machine checked.
