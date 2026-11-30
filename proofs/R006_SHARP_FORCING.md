# R006: Sharp unified high-rank forcing
Status: PENDING AUDIT. Reconstructed proof, not verbatim historical source.

Work over F2. Let E(V)=Λ²V and μ:Λ²E(V)→Λ⁴V be multiplication. Define q(d)=max{h:h(h+1)/2≤d}.

## Low-rank dual representatives
For W⊂E(V), dim W=d, every functional λ on W extends to ξ∈Λ²V* of rank ≤2q(d).
Choose a minimum-rank extension ξ=Σ_{i=1}^h x_i∧y_i in alternating normal form. Replace the identity cross-block by an arbitrary h×h matrix M. The matrices preserving λ form an affine space containing I, of dimension ≥h²−d. All are invertible by minimality, since the bivector rank is twice rank M. The classical affine nonsingular-matrix dimension theorem gives dimension ≤h(h−1)/2, hence h(h+1)/2≤d. External dependency: that theorem over F2, requiring bibliographic verification.

## Kernel bound
If K∈ker μ has rank 2a, each element of its support has rank ≤4a q(2a).
Write K=Σ F_i∧_E G_i in alternating normal form. Double contraction of Σ F_iG_i=0 gives
L(x,y)=Σ[F_i(x,y)G_i+G_i(x,y)F_i]=Σ[(ι_x F_i)(ι_y G_i)+(ι_y F_i)(ι_x G_i)].
The right side has rank ≤4a. The support S has dimension 2a and K induces a surjection S*→S. Every functional on S extends to a sum of ≤q(2a) decomposable dual bivectors by the preceding lemma. Rank subadditivity proves the claim.

## Unified theorem
Let X,Y be disjoint, Q_X∈Λ⁴X, A_i∈Λ²X and independent B_i∈Λ²Y for i=1,...,k=2s+r. Assume A_i for i>2s are independent and t≥s+r. Put
Qhat=Q_X+Σ A_i B_i+Σ_{j≤s} B_{2j−1}B_{2j},
Qres=Q_X+Σ_{j≤s} A_{2j−1}A_{2j},
U=span{A_i:i>2s}.
Define σ_U(Q)=min_{H_i∈Λ²X} σ(Q+Σ_{i>2s} A_i H_i).
If every nonzero element of P=span{B_i} has rank greater than Θ=4(t+s)q(2t+2s)+4tq(2t+k), then σ(Qhat)≤t iff σ_U(Qres)≤t−s−r.

Forward: given Qres=Σ_{j≤t−s−r} F_jG_j+Σ_{i>2s} A_iH_i, use those residual products, the s products (A_{2j−1}+B_{2j})(A_{2j}+B_{2j−1}), and r products A_i(H_i+B_i). Expansion gives Qhat.

Reverse: given t products, introduce symplectic H of dimension 2t, Ω=Σ e_j∧f_j, and factor map Ψ=α+γ+β into Λ²X⊕(X⊗Y)⊕Λ²Y.
Pure Y comparison gives K=(Λ²β)Ω+Σ B_{2j−1}∧_E B_{2j}∈ker μ_Y, rank ≤2(t+s). Every element of D=support K has rank ≤4(t+s)q(2t+2s).
The (2,2) comparison gives Σ A_i⊗B_i=C+R, where C=Σ[α(e_j)⊗β(f_j)+α(f_j)⊗β(e_j)] and R=Σ γ(e_j)γ(f_j) in Λ²X⊗Λ²Y. Its contraction map R^sharp depends only on restriction to W=span{A_i}+im α, dim ≤k+2t.
For ξ=x∧y, define γ_x(h)=(x⊗id)γ(h). Then R^sharp(ξ)=Σ[γ_x(e_j)∧γ_y(f_j)+γ_y(e_j)∧γ_x(f_j)], rank ≤4t. For arbitrary ξ replace its restriction to W by a sum of ≤q(k+2t) decomposable dual bivectors. Its image is unchanged. Every element of M=im R^sharp thus has rank ≤4tq(k+2t).
Every element of D+M has rank ≤Θ, so P∩(D+M)=0. Choose λ_i annihilating D+M with λ_i(B_j)=δ_ij. Set h_i=Ω^sharp β*λ_i. Contracting the (2,2) comparison yields α(h_i)=A_i. Their symplectic Gram matrix is J_{2s}⊕0_r, because ω(h_i,h_j)=((Λ²β)Ω)(λ_i,λ_j) and K contributes zero.
The first 2s vectors span a nondegenerate symplectic space. The remaining r lie in its orthogonal complement, are isotropic and independent by their α-images. Complete to a symplectic basis with partners h_i' and t−s−r remaining pairs u_j,v_j. Pure X comparison yields Q_X=Σ_{j≤s} A_{2j−1}A_{2j}+Σ_{i>2s} A_i α(h_i')+Σ α(u_j)α(v_j). This proves the residual inequality.

## Explicit probes
For k>0 choose ℓ=floor(Θ/2)+1 and independent u_0,...,u_{ℓ−1}, v_0,...,v_{ℓ+k−2}. Set B_i=Σ_{j=0}^{ℓ−1}u_j v_{j+i−1}. Every nonzero combination has cross-block rows given by coefficients of z^j f(z) for a nonzero polynomial f. They are independent by the integral-domain property of F2[z]. Thus alternating rank is 2ℓ>Θ. The dimension is 2ℓ+k−1≤24√2 t^(3/2)+2t+1, using q(d)≤√(2d), s≤t, k≤2t. For k=0 no probes are needed.

## R007 specialization
For s=0, t=a+r, the threshold is 4tq(2t)+4tq(2t+r)≤(8+4√6)t^(3/2). With a=2m and r≤84m this gives t≤86m and added dimension O(m^(3/2)). Total dimension additionally requires the relative construction to satisfy that bound. This does not establish local gate rigidity. No experiments or external review claimed.

---

# Expanded proof and reference verification (parallel recovery)

# R006: Unified high-rank forcing with an O(t^{3/2}) probe threshold

Provenance: normalized English transcription of the proof supplied in the originating conversation on 2026-11-29. Not a verbatim recovery of the historical source. Reviewed by an AI assistant; pending independent audit and novelty review. R029 remains a separate elementary proof with a quadratic threshold.

All spaces are over F_2. Juxtaposition denotes exterior multiplication. For E=Λ²V, the map μ:Λ²E→Λ⁴V is defined by μ(F∧_E G)=FG, since F²=0. The rank of a bivector is the rank of its contraction map. Normal form gives σ(Q)=min_{μ(T)=Q} rank(T)/2.

## 1. Low-rank dual representatives (R002)

Let q(d)=max{h≥0:h(h+1)/2≤d}=floor((sqrt(8d+1)-1)/2). For a d-dimensional S⊆Λ²V, every λ∈S* extends to ξ∈Λ²V* of rank at most 2q(d).

Proof. Choose a minimum-rank extension ξ=Σ_{i=1}^h x_i∧y_i with independent covectors. For an h×h matrix M put ξ_M=Σ_{ij}M_ij x_i∧y_j, of rank 2rank(M). The set of M with ξ_M|_S=λ is an affine space containing I, of dimension at least h²-d. Every such M is invertible by minimality. Write this space as I+L. Over F_2 no matrix of L has nonzero eigenvalue in F_2. Quinlan's arbitrary-field dimension theorem implies dim L≤h(h-1)/2. Thus h(h+1)/2≤d, proving the claim. The zero-rank case is immediate.

Reference (field hypothesis verified from the published abstract): Rachel Quinlan, "Spaces of matrices without non-zero eigenvalues in their field of definition, and a question of Szechtman", Linear Algebra and its Applications 434(6), 1580–1587 (2011), https://www.sciencedirect.com/science/article/pii/S0024379510006142. This is a classical theorem used as a cited result, not an unproved complexity assumption. The classification paper arXiv:1102.2493 has a field-size restriction; it is not needed here.

## 2. Kernel support bound (R003 upper bound)

If K∈ker μ has rank 2a and support S, every D∈S has rank at most 4a q(2a)≤8a^{3/2}.

Proof. Write K=Σ F_i∧_E G_i in normal form with independent factors, spanning S of dimension 2a. R001 (double contraction) gives for x,y∈V*:
$$0=\iota_y\iota_x\sum_i F_iG_i=K^\sharp(x\wedge y)+\sum_i[(\iota_xF_i)(\iota_yG_i)+(\iota_yF_i)(\iota_xG_i)].$$
The final sum consists of 2a decomposable bivectors and has rank at most 4a. Choose λ∈S* with K^\sharp(λ)=D, and use Section 1 to represent λ by at most q(2a) decomposable dual bivectors. Since K^\sharp depends only on restriction to S, rank subadditivity gives the stated bound. This proves the upper bound only, not the archived tightness claim.

## 3. Statement

Let X,Y be disjoint spaces, Q_X∈Λ⁴X, and A_i∈Λ²X for 1≤i≤k=2s+r. Assume A_{2s+1},...,A_k are independent, and t≥s+r. Let B_1,...,B_k∈Λ²Y be independent and put
$$\widehat Q=Q_X+\sum_iA_iB_i+\sum_{j=1}^s B_{2j-1}B_{2j},\qquad Q_{\rm res}=Q_X+\sum_{j=1}^s A_{2j-1}A_{2j},$$
$$U_{\rm rad}=\langle A_i:i>2s\rangle,\qquad \sigma_U(Q)=\min\{a:Q+\sum_{j=1}^a F_jG_j\in U\Lambda^2X\}.$$
If the minimum nonzero rank of P=span(B_i) strictly exceeds
$$\Theta(t,s,k)=4(t+s)q(2t+2s)+4tq(2t+k),$$
then
$$\sigma(\widehat Q)\le t\iff \sigma_{U_{\rm rad}}(Q_{\rm res})\le t-s-r.$$

## 4. Forward direction

If Q_res=Σ_{j≤t-s-r}F_jG_j+Σ_{i>2s}A_i H_i, then
$$\widehat Q=\sum_{j\le t-s-r}F_jG_j+\sum_{j\le s}(A_{2j-1}+B_{2j})(A_{2j}+B_{2j-1})+\sum_{i>2s}A_i(H_i+B_i).$$
Expansion in characteristic two proves the identity, which has t products.

## 5. Reverse direction: coefficient space

Suppose \widehat Q=Σ_{j≤t}F_jG_j, padding with zero products if necessary. Let H be a 2t-dimensional symplectic space with standard pairs e_j,f_j, symplectic form ω, and inverse bivector Ω=Σ e_j∧f_j. Define Ψ(e_j)=F_j, Ψ(f_j)=G_j and decompose Ψ=α+γ+β with components in Λ²X, X⊗Y, Λ²Y respectively.

### Pure interference

The (0,4) component gives μ_Y(K_β)=μ_Y(K_B), where K_β=(Λ²β)(Ω) and K_B=Σ_{j≤s}B_{2j-1}∧_E B_{2j}. Hence K=K_β+K_B is a multiplication-kernel bivector of rank at most 2(t+s). Its support D consists of forms of rank at most 4(t+s)q(2t+2s), by Section 2.

### Mixed interference (key step)

The (2,2) identity in Λ²X⊗Λ²Y is
$$\sum_i A_i\otimes B_i=C+R,$$
$$C=\sum_{j\le t}[\alpha(e_j)\otimes\beta(f_j)+\alpha(f_j)\otimes\beta(e_j)],\quad R=\sum_{j\le t}\gamma(e_j)\gamma(f_j).$$
Consider contraction R^\sharp:(Λ²X)*→Λ²Y on the first factor. By the identity above, this map depends only on the restriction of the functional to
$$W=\langle A_1,\dots,A_k\rangle+\operatorname{im}\alpha,\qquad \dim W\le k+2t.$$
For x,y∈X*, write γ_x(h)=(x⊗id_Y)γ(h). Direct expansion gives
$$R^\sharp(x\wedge y)=\sum_{j\le t}[\gamma_x(e_j)\gamma_y(f_j)+\gamma_y(e_j)\gamma_x(f_j)].$$
This is a sum of 2t decomposable bivectors, so its rank is at most 4t. For arbitrary ξ∈(Λ²X)*, use Section 1 to replace ξ|_W by an extension ξ' consisting of at most q(k+2t) decomposable bivectors. The value of R^\sharp is unchanged. Rank subadditivity now bounds every element of M=im R^\sharp by 4tq(k+2t). This argument is independent of dim X; no bound on the combined supports of the mixed factors is needed.

### Probe separation and Gram recovery

All elements of Z=D+M have rank at most Θ. Thus P∩Z=0. Extend the coordinate functionals of P by zero on Z and then arbitrarily to Λ²Y, obtaining λ_i with λ_i(B_j)=δ_ij and λ_i|_Z=0.

Define h_i∈H by ω(h_i,v)=λ_i(β(v)) for every v∈H. Equivalently h_i=Ω^\sharp β*λ_i. Apply id⊗λ_i to the (2,2) identity: R vanishes since λ_i kills its image M, and the result is α(h_i)=A_i.

Also
$$\omega(h_i,h_j)=K_\beta(\lambda_i,\lambda_j)=K_B(\lambda_i,\lambda_j),$$
because λ_i kills D=Supp(K). Thus the Gram matrix is J_{2s}⊕0_r, where J_{2s} has s standard symplectic blocks.

### Symplectic completion

The first 2s vectors form a symplectic basis of a nondegenerate subspace. The last r lie in its orthogonal complement and are pairwise orthogonal; they are independent because their α-images are independent. They therefore span an isotropic subspace of dimension r.

In the orthogonal complement, choose g_i dual to the radical vectors h_i for ω (possible by nondegeneracy). If C_ij=ω(g_i,g_j), choose a matrix L with L+L^T=C, for example its strictly upper triangular part. Then h'_j=g_j+Σ_i L_ij h_i are pairwise orthogonal and satisfy ω(h_i,h'_j)=δ_ij. The resulting 2r-dimensional subspace is nondegenerate; symplectic elimination of its orthogonal complement gives t-s-r further pairs u_j,v_j. Hence
$$\Omega=\sum_{j\le s}h_{2j-1}\wedge h_{2j}+\sum_{i>2s}h_i\wedge h'_i+\sum_{j\le t-s-r}u_j\wedge v_j.$$
Taking the (4,0) component yields
$$Q_X=\sum_{j\le s}A_{2j-1}A_{2j}+\sum_{i>2s}A_i\alpha(h'_i)+\sum_{j\le t-s-r}\alpha(u_j)\alpha(v_j).$$
Adding the paired A-products proves the required relative strength bound. This completes both directions.

## 6. Explicit probes and dimension

For k≥1 take ℓ=floor(Θ/2)+1 and independent u_0,...,u_{ℓ-1}, v_0,...,v_{ℓ+k-2}. Set B_i=Σ_{j=0}^{ℓ-1}u_jv_{j+i-1}. For a nonzero coefficient vector c, the cross-block rows of Σ c_i B_i are the coefficient vectors of z^j f(z) with f=Σ c_i z^{i-1}≠0. They are independent in F_2[z], so each nonzero combination has rank 2ℓ>Θ. This also proves independence. The construction is deterministic and explicit with dim Y=2ℓ+k-1. Omit probes if k=0.

Since t+s≤2t, k≤2t and q(d)≤sqrt(2d),
$$\Theta\le24\sqrt2\,t^{3/2},\qquad \dim Y\le24\sqrt2\,t^{3/2}+2t+1.$$

## 7. Radical-only specialization (R007)

For s=0, k=r, t=a+r:
$$\sigma(Q_X+\sum_iA_iB_i)\le a+r\iff \sigma_U(Q_X)\le a.$$
The threshold is 4tq(2t)+4tq(2t+r)≤(8+4sqrt(6))t^{3/2}. The displayed budget equivalence at t=a+r suffices for the decision reduction. If relative strength is either a or a+1, and probes are chosen for t_+=a+r+1, monotonicity of Θ and the equivalence at budgets a+r and a+r-1 (when that budget is at least r) give exact strengths a+r and a+r+1; the forward construction gives the upper bounds. For the boundary a=0, a hypothetical decomposition shorter than r is ruled out by the r independent isotropic vectors recovered above (the proof of recovery does not need t≥r).

R007 has a=2m, r≤84m, and a relative space of dimension O(m). Thus t≤86m, final ambient dimension O(m^{3/2}). No ETH hypothesis is used. R029 provides a separate proof with a quadratic threshold.

Audit scope: algebraic proof read in this session; no new computation, machine verification, priority claim or external peer review. The sharper threshold is sufficient; optimality is not asserted.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_R006_SHARP_FORCING.md](../audits/AUDIT_R006_SHARP_FORCING.md).
Sections 3 to 7 of the expanded proof were checked line by line; no gap
found. The chain of the reverse direction (K, D, R, M, the functionals
\(\lambda_i\), the vectors \(h_i\), the Gram matrix, the completion with
\(L\), the final identity for \(Q_X\)) was also run on planted instances
with nonzero mixed parts. Remarks, no statement changed:

1. In the definition of \(\sigma_U\), the \(F_j,G_j\) (and the \(H_i\) of
   the first version) range over \(\Lambda^2X\); both directions of the
   proof produce and use exactly this.
2. The hypothesis \(t\ge s+r\) is not needed for the recovery: the proof
   yields an isotropic space of dimension \(r\) inside the orthogonal
   complement (dimension \(2t-2s\)) of a nondegenerate space, hence
   \(r\le t-s\) whenever \(\sigma(\widehat Q)\le t\) and the rank hypothesis
   holds. Section 7 uses this for \(a=0\).
3. The theorem is conditional on the cited dimension theorem (Quinlan
   2011) through Section 1, which is applied twice (to \(S\) of dimension
   at most \(2t+2s\) and to \(W\) of dimension at most \(2t+k\)). The
   auditor has verified that statement over \(\mathbb F_2\) only for matrix
   size at most 4 (see audits/AUDIT_LOW_RANK_REPRESENTATIVE.md), and has not
   read the cited paper. R029 gives a version free of this citation with a
   quadratic threshold.
4. The rank hypothesis on \(P\) is used at one place only:
   \(P\cap(D+M)=0\).
