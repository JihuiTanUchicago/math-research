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
