# Direction change (round 463): from upper-bound gadgets to the lower-bound side

The single-product programme (R054 to R076) bounds what orbit products can achieve, i.e. it studies
upper bounds on \(\sigma(Q_p)\). That cannot help any hardness statement. From round 463 the session
works on the two items with real outside value:

1. **R007/R008 positioning.** The closest recent work (Brand–Kaski–Wang 2026, LITERATURE.md) proves
   NP-hardness for \(S_{d-1,1}\), \(S_{d-2,1,1}\) in characteristic zero, not for \(S_{2,2}\) and not for the exterior
   algebra over \(\mathbb F_2\); it has no FPT result. So R007 + R008 would be a complete complexity picture of
   a strength notion not covered there. Next: write the comparison precisely (which reductions
   transfer, whether R007's technique gives \(S_{2,2}\)-hardness for ordinary quartic polynomials in
   characteristic 2 or 0).
2. **Explicit lower bounds beyond the linear caps.** All rank-type methods are capped
   (LOWER_BOUND_METHODS_NOTES.md: \(n/4\), \(n/6\), \(n/8\), \((n-1)/3\)). The uncapped formulation is the
   rigidity-type statement \(\min_{K\in\ker\mu}\operatorname{rank}(T_0+K)=\omega(n)\). Via LB01 a superlinear explicit bound
   would give a superlinear multiplicative-complexity bound for an explicit quartic, which
   Brand–Kaski–Wang also leave open. Plan: test one candidate invariant at a time on exact small
   cases (\(Q_3\), \(Q_5\), random quartics with known \(\sigma\)); drop any invariant that is a slice-type rank
   (capped) or fails calibration.

Estimated value (session's judgement): item 1 has the higher expected value (a publishable
classification if the audit holds); item 2 has small probability (below 5 percent) but is the only
route here that touches circuit lower bounds.

## Round 464: does R007 transfer to ordinary polynomial strength \(S_{2,2}\)?

Target statement: for quartic forms \(f\in k[x_1..x_n]_4\), deciding \(\operatorname{str}(f)\le t\) (\(f=\sum_{i\le t}g_ih_i\), \(\deg g_i=\deg h_i=2\))
is NP-hard. Brand–Kaski–Wang 2026 prove NP-hardness only for \(S_{3,1}\) and \(S_{2,1,1}\). Step-by-step check of
proofs/R007_LINEAR_HARDNESS.md, replacing the exterior algebra over \(\mathbb F_2\) by the polynomial ring and
contractions \(\iota_x\) by partial derivatives \(\partial_x\):

| step of R007 | exterior ingredient | commutative analogue | verdict |
|---|---|---|---|
| R001 (double contraction) | Leibniz rule for \(\iota_x\) | Leibniz rule for \(\partial_x\); \(\partial_y\partial_x(gh)\) has the same four terms, products of linear forms have rank \(\le2\) | transfers in every characteristic \(\ne2\) (in characteristic 2, \(\partial_x^2\) and the rank of quadratic forms behave differently) |
| Lemma 2 (linear syzygy) | annihilator of \(s_k\) in \(\Lambda(V)/(s_m)\) is \(s_k\Lambda\) | \(k[V]/(s_m:m\ne k)\) is a domain, so \(H'_ks_k=0\) forces \(H'_k\in(s_m)\) | transfers (stronger) |
| Theorem 1 (anchor rigidity), alternative proof via R001 | minimum rank of \(\operatorname{span}(P_i,R_i)\) above \(8s\) | the same field-multiplication forms \(P_a\) as bilinear (hence quadratic) forms; ranks double | transfers in characteristic \(\ne2\), but a decomposition may use squares \(g^2\) (one product, lift rank 1); the bound "lift rank \(\le2r\)" still holds, so the argument survives |
| §2–3 (rank-one modules, guards, monomial criterion) | squares vanish, so monomials are sets | monomials are multisets; the criterion must also list monomials with a repeated variable | needs re-checking; no obstruction found, but the table of §3 step 4 must be redone |
| §4 forcing (R006 / R029) | symplectic geometry of the lift \(\Omega\in\Lambda^2H\); Quinlan's theorem on invertible-matrix spaces | the lift of \(\sum g_ih_i\) is a symmetric tensor; the reverse argument needs orthogonal (Witt) completion of isotropic families and a symmetric analogue of the low-rank dual representative lemma | **main obstacle**: plausible over algebraically closed fields of characteristic \(\ne2\) (Witt's theorem), unclear over \(\mathbb F_q\), and false-in-form over characteristic 2 |

**Conclusion (no theorem claimed).** The local gadgets of R007 transfer to ordinary quartics in characteristic
\(\ne2\); the global forcing step is the only place where the exterior structure over \(\mathbb F_2\) is essential. A
transfer would require a "symmetric R006": for symmetric lifts, high-rank probes force the residual
decomposition. If proved over an algebraically closed field of characteristic 0, it would give NP-hardness
of quartic strength \(S_{2,2}\), the case Brand–Kaski–Wang do not cover. Next: write the symmetric versions of the
two R006 lemmas (low-rank dual representative; kernel bound) and test them by computation on small fields
of odd characteristic.

## Round 465: the two lemmas of a symmetric R006 (k algebraically closed, char k ≠ 2)

Notation: \(S^2V\) quadratic forms (symmetric matrices), \(S^2V^*\) their duals, pairing \(\langle\xi,A\rangle=\operatorname{tr}(\xi A)\);
\(\mu:S^2(S^2V)\to S^4V\) multiplication. A decomposition \(f=\sum_{i\le r}g_ih_i\) has symmetric lift \(\sum(g_i\otimes h_i+h_i\otimes g_i)/2\) of rank \(\le2r\),
and a lift of rank \(\rho\) gives \(f\) as \(\rho\) squares, hence \(\lceil\rho/2\rceil\) products (\(a^2+b^2=(a+ib)(a-ib)\)). So
\(\operatorname{str}(f)=\min_{\mu(T)=f}\lceil\operatorname{rank}T/2\rceil\), the analogue of the alternating normal form.

**Lemma R077 (symmetric low-rank dual representatives).** Let \(W\subseteq S^2V\), \(\dim W=d\). Every functional \(\lambda\) on \(W\) extends to
\(\xi\in S^2V^*\) of rank \(\le f(d):=\max\{h:h(h+1)\le4d\}\le2\sqrt d\).
*Proof.* Take an extension \(\xi\) of minimum rank \(h\); write \(\xi=L^{\mathsf T}L\) with \(L\) of full row rank \(h\) (congruence to \(I_h\oplus0\), \(k\)
algebraically closed). For \(M\in S_h\), \(\xi_M=L^{\mathsf T}ML\) has rank \(\operatorname{rank}M\); those with \(\xi_M|_W=\lambda\) form an affine subspace \(I+N\) of \(S_h\) of
dimension \(\ge h(h+1)/2-d\). By minimality every \(I+tN\) (\(t\in k\), \(N\in\mathcal N\)) is invertible, so \(\det(I+tN)=\prod(1+t\nu_i)\) has no root:
every \(N\in\mathcal N\) is nilpotent, so \(\operatorname{tr}(N^2)=0\) on \(\mathcal N\), and by polarization \(\mathcal N\) is totally isotropic for the
nondegenerate form \(\operatorname{tr}(NM)\) on \(S_h\) (nondegenerate since char \(\ne2\)). Hence \(\dim\mathcal N\le h(h+1)/4\), and \(h(h+1)/2-d\le h(h+1)/4\). \(\square\)
(The exterior version, via Quinlan's theorem, gives \(h(h+1)/2\le d\); here the isotropy bound replaces it.)

**Lemma R078 (symmetric kernel bound).** If \(K\in\ker\mu\) has rank \(a\), every element of its support has rank \(\le2a\,f(a)\).
*Proof.* Diagonalize \(K=\sum_{j\le a}\Phi_j\otimes\Phi_j\) (support \(S=\operatorname{span}\Phi_j\)), so \(\sum_j\Phi_j^2=0\). Differentiating twice,
\(\sum_j(\partial_u\partial_v\Phi_j)\Phi_j=-\sum_j\partial_u\Phi_j\,\partial_v\Phi_j\): the left side is \(2K(u\cdot v)\), the image of the decomposable
dual \(u\cdot v\), and the right side has rank \(\le2a\). \(K\) induces a surjection \(S^*\to S\); every functional on \(S\) extends (R077) to
\(\xi=\sum_{i\le f(a)}u_i\cdot u_i\), so every element of \(S\) is a sum of \(f(a)\) elements of rank \(\le2a\). \(\square\)

**Calibration** (`experiments/s22/r465.py`, `r465_results.txt`): the differentiation identity of R078 checked symbolically on 20
random kernel elements built from the relation \((ab)(cd)=(ac)(bd)\) written as four complex squares: 20 of 20.

**What remains for the symmetric R006.** The reverse direction of R006 uses a symplectic basis of the decomposition space
\(H\) and completes isotropic families; in the symmetric setting the decomposition is \(\sum\Phi_j^2\) (orthogonal form on \(H\)) and the
analogue is Witt's extension theorem plus the (2,2)-comparison with a symmetric \(R^\sharp\). Next round: write this reverse argument
and the forward construction (products \((A+B')(A'+B)\) become squares), then the threshold \(\Theta_{\rm sym}\).

## Round 466: R079, symmetric high-rank forcing (the case used by R007)

Field \(k\) algebraically closed, char \(k\ne2\). For a quartic \(f\) let \(\rho(f)=\min\{\operatorname{rank}T:\ T\in S^2(S^2V),\ \mu(T)=f\}\), so
\(\operatorname{str}(f)=\lceil\rho(f)/2\rceil\). For \(U=\operatorname{span}(A_1..A_k)\subseteq S^2X\) put \(\rho_U(g)=\min_{H_i\in S^2X}\rho(g+\sum_iA_iH_i)\).

**Theorem R079.** Let \(X,Y\) be disjoint variable sets, \(Q_X\in S^4X\), \(A_1,\dots,A_k\in S^2X\) independent, \(B_1,\dots,B_k\in S^2Y\)
independent with every nonzero element of \(P=\operatorname{span}(B_i)\) of rank \(>\Theta(\rho):=2\rho\,(f(\rho)+f(k+\rho))\). Put \(\widehat Q=Q_X+\sum_iA_iB_i\).
Then \(\rho(\widehat Q)\le\rho\iff\rho_U(Q_X)\le\rho-2k\).

*Forward.* If \(Q_X+\sum A_iH_i=\mu(T_0)\) with \(\operatorname{rank}T_0\le\rho-2k\), then \(\widehat Q=\mu(T_0)+\sum_iA_i(B_i-H_i)\) and each product adds rank 2.

*Reverse.* Let \(\mu(T)=\widehat Q\), \(\operatorname{rank}T=\rho\); write \(T=(\psi\otimes\psi)(\Omega^{-1})\) for a nondegenerate symmetric form \(\Omega\) on \(H\) (\(\dim H=\rho\)) and
\(\psi=\alpha+\gamma+\beta:H\to S^2X\oplus(X\otimes Y)\oplus S^2Y\); in an orthonormal basis \(e_j\), \(T=\sum_j\psi(e_j)^{\otimes2}\).
(i) Pure \(Y\): \(\sum_j\beta(e_j)^2=0\), so \(K=\sum_j\beta(e_j)^{\otimes2}\in\ker\mu_Y\), rank \(\le\rho\); by R078 its support \(D\) has ranks \(\le2\rho f(\rho)\).
(ii) Bidegree \((2,2)\): \(\sum_iA_i\otimes B_i=2\sum_j\alpha(e_j)\otimes\beta(e_j)+R\), \(R\) the \((2,2)\) part of \(\sum_j\gamma(e_j)^2\). Hence \(R\in W\otimes S^2Y\) with
\(W=U+\operatorname{im}\alpha\), \(\dim W\le k+\rho\). For \(u,v\in X^*\), \(R^\sharp(u\cdot v)=\sum_j\partial_u\gamma(e_j)\,\partial_v\gamma(e_j)\) up to a unit, rank \(\le2\rho\). A general
\(\xi\in S^2X^*\) acts through \(\xi|_W\), which by R077 is induced by a sum of \(f(k+\rho)\) squares \(u\cdot u\); so \(M=\operatorname{im}R^\sharp\) has ranks \(\le2\rho f(k+\rho)\).
(iii) Elements of \(D+M\) have rank \(\le\Theta\), so \(P\cap(D+M)=0\); pick \(\lambda_i\in(S^2Y)^*\) vanishing on \(D+M\), \(\lambda_i(B_l)=\delta_{il}\). Applying \(\mathrm{id}\otimes\lambda_i\)
to (ii) (it kills \(R\), since \(\lambda_i\circ R^\sharp=0\)) gives \(A_i=\alpha(h_i)\), \(h_i=2\sum_j\lambda_i(\beta(e_j))e_j\).
(iv) \(\Omega(h_i,h_l)=4(\lambda_i\otimes\lambda_l)(K)=0\) since \(\lambda_l\) kills \(D\ni K^\sharp\lambda_i\). The \(h_i\) are independent (their \(\alpha\)-images are), so they span a
totally isotropic \(k\)-space. Witt (algebraically closed, char \(\ne2\)): complete to \(h'_i\) with \(\Omega(h_i,h'_l)=\delta_{il}\), \(\Omega(h'_i,h'_l)=0\), and
\(H=\langle h_i,h'_i\rangle\perp H_0\), \(\dim H_0=\rho-2k\). Then \(\Omega^{-1}=\sum_i(h_i\otimes h'_i+h'_i\otimes h_i)+\Omega_0^{-1}\), and the pure-\(X\) part reads
\(Q_X=2\sum_iA_i\,\alpha(h'_i)+\mu((\alpha\otimes\alpha)\Omega_0^{-1})\): \(\rho_U(Q_X)\le\rho-2k\). \(\square\)

**Parity.** If the relative problem has \(\rho_U\le2s\) (YES) or \(\rho_U\ge2s+1\) (NO, i.e. relative strength \(\ge s+1\)), the theorem at
\(\rho=2s+2k\) gives \(\operatorname{str}(\widehat Q)\le s+k\) versus \(\ge s+k+1\): the exact one-product gap of R007 survives.
**Threshold and probes.** \(f(x)\le2\sqrt x\), so \(\Theta=O(\rho^{3/2})\) for \(k\le\rho\); the explicit probes of R006
(\(B_i=\sum_ju_jv_{j+i-1}\)) have rank \(2\ell\) over every field, so the added dimension is \(O(\rho^{3/2})\) as before.

**Status of the transfer of R007 to quartic strength \(S_{2,2}\).** Done: R077, R078, R079 (forcing). Missing: (a) the
anchor theorem (Theorem 1) in the symmetric setting, now provable from R078 exactly as the alternative proof of
Theorem 1; (b) the relative construction (Theorem 3) with commutative monomials (guard table redone, squares
allowed). After (a) and (b): NP-hardness of deciding \(\operatorname{str}(f)\le t\) for integer quartics, strength over \(\mathbb C\).
No computational check of R079 was made (proof only).

## Round 467: R080, a symmetric anchor with lift uniqueness

The exterior anchor (field multiplication over \(\mathbb F_{2^\ell}\)) is replaced by disjoint blocks, which works over every field of
characteristic \(\ne2\) and makes uniqueness elementary.

**Theorem R080.** Let \(k\) be algebraically closed, char \(\ne2\). Take \(2s\) pairwise disjoint blocks of \(2\ell\) variables and put
\(P_i=\sum_{j\le\ell}u_{ij}u'_{ij}\), \(R_i=\sum_{j\le\ell}v_{ij}v'_{ij}\) (each on its own block, rank \(2\ell\)), \(B=\operatorname{span}(P_i,R_i)\), \(Q_Z=\sum_{i\le s}P_iR_i\),
\(T_0=\sum_i(P_i\otimes R_i+R_i\otimes P_i)\). If \(2\ell>8s\,f(4s)\) (e.g. \(\ell>16s^{3/2}\)), then \(\rho(Q_Z)=2s\) (so \(\operatorname{str}(Q_Z)=s\)) and \(T_0\) is the only lift
of \(Q_Z\) of rank \(\le2s\).

*Proof.* Every nonzero element of \(B\) has rank \(\ge2\ell\) (disjoint blocks: ranks add). Let \(T\) be a lift with \(\operatorname{rank}T\le2s\), support \(S_T\).
\(K=T-T_0\in\ker\mu\) has rank \(\le4s\), so by R078 every element of its support has rank \(\le8s\,f(4s)<2\ell\). For \(\xi\in S^2V^*\) vanishing on \(S_T\),
\((\xi\otimes\mathrm{id})K=-\sum_i(\xi(P_i)R_i+\xi(R_i)P_i)\) lies in \(\operatorname{supp}K\cap B\), hence is 0; by independence \(\xi\) vanishes on \(B\). So \(B\subseteq S_T\), and
\(\dim B=2s\ge\dim S_T\) gives \(S_T=B\) (and rank exactly \(2s\)). Finally \(\mu\) is injective on \(S^2(B)\): the products \(P_iP_j,P_iR_j,R_iR_j\) and squares
of forms on disjoint blocks (or a form's square) have disjoint monomial supports or independent ones. So \(T=T_0\). \(\square\)

Consequences for the transfer: R007's step 1 (pure anchor parts) holds verbatim; Lemma 2 (linear syzygy) holds because
every nonzero element of \(B\) has rank \(\ge2\ell\). The ambient dimension becomes \(O(s\cdot\ell)=O(s^{5/2})\) for the anchor (polynomial).
Remaining: the relative construction (Theorem 3) with commutative monomials.

## Round 468: R081 (commutative relative construction) and R082 (NP-hardness of quartic strength)

Field: \(\mathbb C\) (any algebraically closed field of characteristic 0 works the same way); all instance coefficients are
integers in \(\{0,\pm1\}\).

**Changes to R007's construction.** (1) Anchor: R080 (disjoint blocks). (2) Booleanity: over \(\mathbb C\) the clause equations
alone do not force 0/1 values, so each SAT variable \(x\) gets an extra block with matrix \(\begin{pmatrix}1&x\\x&x\end{pmatrix}\) (rank \(\le1\iff x^2=x\)); with
\(s=2m+N\) blocks (\(N\le3m\) variables). (3) Squares: \(U'=U+\langle v^2: v\text{ a local variable, including }y,z\rangle\).

**Ideal criterion (commutative).** \(I_4(U')=U'\cdot S^2\) is contained in the span of quartic monomials that contain a \(y\)- or
\(z\)-anchor pair, the square of a local variable, at least two output variables (counted with multiplicity), or one of
\(p_ia_i,p_ib_i,r_ic_i,r_id_i,yr'_i,zp'_i\).

**Theorem R081.** \(\rho_{U'}(Q_*)\le2s\) if the formula is satisfiable and \(\rho_{U'}(Q_*)\ge2s+1\) otherwise (equivalently relative strength \(s\)
versus \(s+1\)).
*Forward* (computer-checked, see below): \(F_i=P_i+A_i+yu_i\), \(G_i=R_i+B_i+zv_i\) with \(v_iu_i^{\mathsf T}\) the \(i\)-th rank-one matrix; every term of
\(Q_*-\sum F_iG_i\) is divisible by a monomial generator except \(yz(C_0-\sum u_iv_i)\in yzD\).
*Reverse.* A lift of rank \(\le2s\) is \(s\) products over \(\mathbb C\). Step 1: projecting all non-anchor variables to zero and using R080, an
isometry of the decomposition space (which preserves the sum of products) makes the pure anchor parts \(P_i,R_i\). Step 2:
the \((3\text{ anchor},1)\) components contain no monomial of the criterion, so \(\sum_i(P_iw'_{i,x}+R_iw_{i,x})=0\); in \(\mathbb C[Z]\), modulo the other
linear forms multiplication by a nonzero linear form is injective (domain), and every nonzero element of \(B\) has rank \(\ge2\ell>4s\):
all mixed terms vanish (Lemma 2). Step 3: the \((2\text{ anchor},2\text{ local})\) part of the ideal is \(U'_0\otimes S^2Z\) with \(U'_0=U_0+\)(local squares other
than \(y^2,z^2\)), so \(F_i=P_i+A_i+yu_i+zu'_i+\alpha_iyz\) and \(G_i\) likewise modulo \(U'\) (\(y^2,z^2\in U'\)). Step 4: in the anchor-free component, the terms
with \(y^2\) or \(z^2\) lie in the ideal; the four guard monomials \(yp'_iq'_ix\), \(yr_is_ix\), \(zr'_is'_ix\), \(zp_iq_ix\) (\(x\) an output) contain no square and
occur only with coefficients \(v_i(x),u_i(x),u'_i(x),v'_i(x)\): the same table as R007 gives \(v_i^{\rm out}=u_i'^{\rm out}=0\), \(u_i^{\rm out}\in\langle c_i,d_i\rangle\),
\(v_i'^{\rm out}\in\langle a_i,b_i\rangle\). Step 5: projecting guards and anchors to zero, \(U'\) maps into \(D+\langle\text{output squares},y^2,z^2\rangle\) and the \((2\text{ output},y,z)\)
component of that ideal is \(yz(D+\langle\text{output squares}\rangle)\); since \(C_0\), \(D\) and \(u_i^{\rm out}v_i'^{\rm out}\) contain no squares,
\(\sum_iu_i^{\rm out}v_i'^{\rm out}\in C_0+D\): every block matrix has rank \(\le1\), the Boolean blocks force \(x\in\{0,1\}\), and the clause blocks force every
clause true. \(\square\)

**Theorem R082 (NP-hardness of quartic strength).** Deciding \(\operatorname{str}_{\mathbb C}(f)\le t\) for quartic forms \(f\) with coefficients in
\(\{0,\pm1\}\), given as a list of monomials, is NP-hard. For a 3-CNF with \(m\) clauses the instance has \(t=s+k\), \(k=\dim U'=O(m^{5/2})\), and
\(n=\operatorname{poly}(m)\) variables, and \(\operatorname{str}(f)\in\{t,t+1\}\) according as the formula is satisfiable or not.
*Proof.* Apply R079 to \(Q_X=Q_*\) and a basis \(A_1..A_k\) of \(U'\), with the explicit bilinear probes \(B_i=\sum_ju_jv_{j+i-1}\) of rank
\(2\ell'>\Theta(2s+2k)=O(k^{3/2})\). YES: \(\rho_{U'}(Q_*)\le2s\Rightarrow\rho(\widehat Q)\le2s+2k\Rightarrow\operatorname{str}\le s+k\). NO: \(\rho(\widehat Q)\le2s+2k\) would give \(\rho_{U'}(Q_*)\le2s\),
contradicting R081; so \(\rho\ge2s+2k+1\) and \(\operatorname{str}\ge s+k+1\). The upper bound \(s+k+1\) is explicit. All sizes are polynomial. \(\square\)
(Contrast: Brand–Kaski–Wang 2026 prove NP-hardness of \(S_{3,1}\) and \(S_{2,1,1}\) only; whether \(\operatorname{str}\) over \(\mathbb C\) is in NP is not addressed here.)

**Verification.** `experiments/s22/r468.py` (`r468_results.txt`): the forward identity, with the ideal membership checked by
removing monomials of the criterion and solving for the remainder in \(yzD\), holds for every satisfying assignment of three
formulas (\(s=5,7,9\) blocks): 7/7, 6/6, 5/5; negative control (one factor perturbed): 0/7. The reverse direction (steps
1 to 5) and R077 to R080 are proofs on paper only.

## Round 469: adversarial self-audit of R077 to R082

Second reading pass by the same session (not independent). Each step re-derived; items checked for hidden
exterior-only facts.

| item | check | result |
|---|---|---|
| R077 | affine family \(I+\mathcal N\) of dimension \(\ge h(h+1)/2-d\); invertibility on all of \(I+k\mathcal N\) forces nilpotence (no root of \(\det(I+tN)\)); \(\operatorname{tr}(NM)\) nondegenerate on \(S_h\) needs char \(\ne2\) | correct |
| R078 | diagonalization \(K=\sum\Phi_j^{\otimes2}\) (alg. closed); \(\partial_u\partial_v\Phi_j\) is a constant multiple of \(\langle u\cdot v,\Phi_j\rangle\); \(K^\sharp(\xi)\) depends only on \(\xi|_S\) | correct (identity also checked, r465) |
| R079 (ii) | the \((2,2)\) part of \(\sum\psi_j^2\) is \(2\alpha_j\beta_j+\gamma_j^2\) and \(S^4\) bigraded \((2,2)\cong S^2X\otimes S^2Y\) in the polynomial ring; \(R:=\sum A_i\otimes B_i-2\sum\alpha_j\otimes\beta_j\in W\otimes S^2Y\) by definition; \(R^\sharp(u\cdot v)=c\sum\partial_u\gamma_j\,\partial_v\gamma_j\) | correct |
| R079 (iii) | \(\xi((\mathrm{id}\otimes\lambda_i)R)=\lambda_i(R^\sharp\xi)=0\) for all \(\xi\), so \((\mathrm{id}\otimes\lambda_i)R=0\) | correct |
| R079 (iv) | Witt embedding of a totally isotropic subspace into a hyperbolic one with orthogonal nondegenerate complement (any field, char \(\ne2\)); pure-\(X\) part equals \(\mu((\alpha\otimes\alpha)\Omega^{-1})\) basis-free | correct |
| conventions | \(\mu(F\otimes G+G\otimes F)=2FG\): the lift of \(\sum F_iG_i\) is \(\tfrac12\sum(F_i\otimes G_i+G_i\otimes F_i)\); all ranks unchanged (char \(\ne2\)) | **fixed in wording**: read every "lift of a product" with the factor \(\tfrac12\) |
| R080 | support argument; ranks add over disjoint blocks; products/squares of forms on distinct block pairs have disjoint monomial sets, so \(\mu\) is injective on \(S^2(B)\) | correct |
| R081 step 1 | projection kills every generator of \(U'\) (each contains a local variable); \(\pi\circ\psi:H\to B\) is an isometry onto \((B,T_0^{-1})\); pulling back the hyperbolic basis \((P_i,R_i)\) is a change of decomposition preserving \(\sum F_iG_i\) | correct |
| R081 step 2 | Lemma 2 needs every nonzero element of \(B\) of rank \(>2d=4s\); have \(2\ell>8s f(4s)\ge4s\); in \(k[V]/(\text{linear forms})\) (a domain) the annihilator argument is stronger; terms \((w x)(w'x)\) carry \(x^2\in U'\) | correct |
| R081 step 4 | the four guard monomials contain no square and no criterion pattern; their only sources are \(yA_iv_i\), \(yB_iu_i\), \(zB_iu'_i\), \(zA_iv'_i\) | correct |
| R081 step 5 | the \((2\text{ out},y,z)\) component of the projected ideal is \(yz(D+\langle\text{output squares}\rangle)\); \(C_0\), \(D\), \(u^{\rm out}v'^{\rm out}\) have no squares; sign: \(C_0-\sum uv'\in D\iff\sum uv'\in C_0+D\) | correct |
| R082 | R079 applied with \(A\)-basis of \(U'\) (includes \(yZ,zZ\), so \(k=O(s\ell)=O(m^{5/2})\)); NO case uses R079 at \(\rho=2s+2k\) | correct |

**Computational test of R080 uniqueness** on a tiny instance was not feasible: lifts live in \(S^2(S^2V)\) over \(\mathbb C\) and a finite-field
search (e.g. \(\mathbb F_5\), 10-dimensional factor space) is beyond the time budget; and below the threshold \(2\ell>8sf(4s)\) uniqueness is
not claimed anyway. Not done.

**Outcome.** No gap found; one convention (factor \(\tfrac12\) in lifts of products) made explicit. Statuses unchanged (PENDING AUDIT).

## Round 471: R083, every field of characteristic not 2 (NP-completeness over F_q)

**Replacement for R077 over an arbitrary field \(F\), char \(\ne2\).** Take a minimum-rank extension \(\xi=L^{\mathsf T}EL\) with \(E\) diagonal invertible
(congruence diagonalization). The admissible forms \(L^{\mathsf T}(E+N)L\), \(N\) in a linear space \(\mathcal N\subseteq S_h\) of dimension \(\ge h(h+1)/2-d\), are all of
rank \(h\), so \(E+tN\) is invertible for all \(t\in F\), i.e. \(E^{-1}N\) has no nonzero eigenvalue in \(F\). By Quinlan's theorem (a linear space of
\(h\times h\) matrices with no nonzero eigenvalue in \(F\) has dimension \(\le h(h-1)/2\); LITERATURE.md, already used for R002), \(h(h+1)/2-d\le h(h-1)/2\),
so \(h\le d\). Thus **R077 holds over every field of characteristic \(\ne2\) with \(f(d)=d\)** (over algebraically closed fields the sharper
\(f(d)\le2\sqrt d\) of round 465 remains).

**The other steps.** R078: diagonalize \(K=\sum c_j\Phi_j^{\otimes2}\) (\(c_j\ne0\)) and use \(\xi=\sum c'_iu_i\cdot u_i\); bound \(2a\,f(a)\) unchanged in form. R079:
\(T=(\psi\otimes\psi)\Omega^{-1}\) with \(\Omega\) nondegenerate, Witt's theorem holds over every field of characteristic \(\ne2\); unchanged. R080:
unchanged (now \(2\ell>8s\cdot4s\)). R081: the reverse direction starts from a **lift** of rank \(\le2s\): its projection is the unique lift \(T_0\), so
\(\pi\circ\psi\) is an isometry onto the hyperbolic space \((B,T_0^{-1})\); hence \(\Omega\) is hyperbolic and the lift is a sum of \(s\) products over \(F\); the
remaining steps are field-independent (Booleanity \(x^2=x\) holds in any field). R082: the YES side uses explicit products; the NO side:
\(\operatorname{str}_F\le s+k\Rightarrow\rho\le2s+2k\Rightarrow\rho_{U'}(Q_*)\le2s\), contradicting R081. Over a general field \(\operatorname{str}_F\) need not equal \(\lceil\rho/2\rceil\)
(anisotropic parts), but the argument only uses \(\rho\le2\operatorname{str}\) and the explicit upper bound.

**Theorem R083.** For every field \(F\) of characteristic \(\ne2\), deciding \(\operatorname{str}_F(f)\le t\) for quartics with coefficients in \(\{0,\pm1\}\) is NP-hard,
with instances of strength \(t\) or \(t+1\) and polynomial size (thresholds \(\Theta=O(\rho^2)\)). For \(F=\mathbb F_q\), \(q\) odd (and \(q\) fixed), the problem is
in NP (certificate: the \(t\) pairs of quadrics, checked by multiplication), hence **NP-complete**.

**Calibration** (`experiments/s22/r471.py`, `r471_results.txt`): minimum rank of symmetric extensions by brute force, \(q=3\), \(n=3,4\) and
\(q=5\), \(n=3\): 745 random \((W,\lambda)\); the bound \(h\le d\) held in all (observed maxima grow like \(d/2\)).

## Round 472: manuscript updated; do the new tools give explicit lower bounds? (negative)

Manuscript `papers/quartic_strength_hardness.tex` now states the all-fields theorem (Quinlan variant of the dual-representative
lemma, hyperbolicity forced by the anchor, NP-completeness over \(\mathbb F_q\)); 4 pages, compiled without errors.

**Item 2 check.** The new rigidity tools certify strength only through the kernel bound: a lift of rank \(a\) differs from a reference
lift by a kernel element whose support ranks are \(\le2a\,f(a)\), and the certificate needs this below the minimum rank of a reference
support, which is at most \(n\). With \(f(a)=\Theta(\sqrt a)\) (algebraically closed) this forces \(a=O(n^{2/3})\); over general fields
\(a=O(n^{1/2})\). So the support/kernel method is capped at \(\sigma\gtrsim n^{2/3}\) at best, below the linear caps of the methods in
LOWER_BOUND_METHODS_NOTES.md (\(n/4\), \((n-1)/3\)). The anchor of R080 illustrates it: strength exactly \(s\) with \(n=\Theta(s\ell)=\Theta(s^{5/2})\),
i.e. \(\sigma=\Theta(n^{2/5})\). Conclusion: these tools are hardness tools (they pin down the strength of *constructed* instances), not
lower-bound tools for explicit families; no new explicit lower bound. Recorded as a failed approach (F027).

## Round 473: scope correction, (2,2)-strength versus full strength

Correction of wording used since round 464: R082/R083 concern \(S_{2,2}\) (sums of products of two quadrics), the \(\lambda=(2,2)\) strength of
Brand–Kaski–Wang, not the full strength (Schmidt rank), which also allows products \(\ell\cdot c\) of a linear and a cubic form. The forcing
theorem R079 does not control such products: a linear factor \(\ell\) can absorb a whole hyperplane section, and no inequality of the
form \(S_{2,2}(f|_{\ell=0})\ge S_{2,2}(f)-O(1)\) is known for our instances. Manuscript title, abstract, introduction and remark corrected; registry
entries R082, R083 annotated. Whether full quartic strength is NP-hard is recorded as open (OPEN_PROBLEMS.md).

Candidate route (not attempted yet): extend R079 to decompositions \(\sum\ell_ic_i+\sum g_jh_j\) by tracking the linear factors in the pure-\(Y\) and
\((2,2)\) comparisons; probes of high rank in \(Y\) cannot be produced by \(\ell_ic_i\) with \(\ell_i\in X\), and \(\ell_i\in Y\) contribute bounded-rank pieces
(each \(\ell c\) restricted to \(Y\)-degree 2 has rank \(\le2\cdot\)?) — to be checked.

## Round 474: full strength via restrictions (R084) and what it would take

Full strength of a quartic: \(\operatorname{str}_{\rm full}(f)=\min\{a+b:\ f=\sum_{i\le a}\ell_ic_i+\sum_{j\le b}g_jh_j\}\) (\(\ell_i\) linear, \(c_i\) cubic, \(g_j,h_j\) quadratic).

**Lemma R084 (restriction formula).** Over any field,
\[\operatorname{str}_{\rm full}(f)=\min_{a\ge0}\Big(a+\min_{\operatorname{codim}V'=a}S_{2,2}(f|_{V'})\Big).\]
*Proof.* "\(\ge\)": on \(V'=\{\ell_1=\dots=\ell_a=0\}\) (codimension \(\le a\); pad if smaller) \(f|_{V'}=\sum g_jh_j|_{V'}\). "\(\le\)": choose a projection \(\pi\) onto \(V'\)
along a complement; \(f-f\circ\pi\) vanishes on \(V'\), so lies in the ideal of the \(a\) linear forms defining \(V'\) and is \(\sum_{i\le a}\ell_ic_i\); and
\(S_{2,2}(f\circ\pi)\le S_{2,2}(f|_{V'})\). \(\square\)

**Consequence.** Full-strength hardness for the R082/R083 instances is equivalent to the *robustness* statement: for the NO instances,
\(S_{2,2}(f|_{V'})\ge t+1-a\) for every subspace of codimension \(a\le t\). The proof of R081/R079 is not robust as written: a linear restriction
\(x\mapsto\) (combination of other variables) mixes the guard monomials used in step 4. Candidate repairs: (i) make every gadget
"thick" (each guard variable replaced by a high-rank block, so that monomial arguments become rank arguments surviving codimension
\(a\) with loss \(2a\)); (ii) a direct-sum amplification, which would need additivity of \(S_{2,2}\) on disjoint sums (unknown). Neither is done.

No calibration was feasible this round: exact full strength of quartics in \(\ge5\) variables over \(\mathbb F_3\) needs enumeration of
\(3^{\Theta(n^3)}\) cubic cofactors.

## Round 475: robust forcing (R085) and the remaining gap for full strength

**Reduction to product subspaces.** If \(V'\subseteq X\oplus Y\) has codimension \(a\), then \(X'=V'\cap X\), \(Y'=V'\cap Y\) have codimension \(\le a\) in \(X\), \(Y\), and
\(X'\oplus Y'\subseteq V'\); since restriction does not increase \(S_{2,2}\), \(S_{2,2}(f|_{V'})\ge S_{2,2}(f|_{X'\oplus Y'})\). So with R084 it suffices to bound
\(S_{2,2}(\widehat Q|_{X'\oplus Y'})\) from below for \(X',Y'\) of codimension \(\le a\) (the loss budget is still \(a\)).

**Lemma R085 (robust forcing).** In the setting of R079, let \(X'\subseteq X\), \(Y'\subseteq Y\) have codimension \(\le a\), and assume every nonzero element of
\(\operatorname{span}(B_i)\) has rank \(>\Theta(\rho)+2a\). Put \(U'=U|_{X'}\), \(k'=\dim U'\). Then \(\rho(\widehat Q|_{X'\oplus Y'})\le\rho\) implies \(\rho_{U'}(Q_X|_{X'})\le\rho-2k'\).
*Proof.* An element of \(\operatorname{span}(B_i)\) vanishing on \(Y'\) lies in the ideal of \(\le a\) linear forms, so has rank \(\le2a\); hence the \(B_i|_{Y'}\) are
independent and every nonzero combination has rank \(>\Theta(\rho)\) (restriction lowers rank by \(\le2a\)). Write
\(\widehat Q|=Q_X|+\sum_iA_i|B_i|=Q_X|+\sum_{i\le k'}A'_iB'_i\) after a change of basis making \(A'_1..A'_{k'}\) a basis of \(U'\) and the other \(A_i|=0\) (the \(B'_i\) are invertible
combinations of the \(B_i|\), still of rank \(>\Theta\)). Apply R079 (now on \(X'\), \(Y'\)). \(\square\)

**Accounting.** For the R082 instance (\(t=s+k\)), a full decomposition with \(a\) linear-times-cubic products and \(b\) quadric products gives
\(\rho(\widehat Q|_{X'\oplus Y'})\le2b\), so \(\rho_{U'}(Q_*|_{X'})\le2b-2k'\), i.e. with \(\delta=k-k'\) (generators killed by the restriction):
\[\rho_{U|_{X'}}(Q_*|_{X'})\le2(a+b)-2a-2k+2\delta .\]
Full-strength hardness (\(a+b\ge s+k+1\) on NO instances) therefore follows from the **relative robustness** statement
\[\text{NO instance, }X'\subseteq X\text{ of codimension }a'\le a:\qquad \rho_{U|_{X'}}(Q_*|_{X'})\ge2s+1-2(a'-\delta),\]
"each restricting linear form either kills a generator of \(U\) or lowers the relative rank by at most 2". This is open: the guard
argument of R081 (step 4) is monomial-based and an adversarial restriction can identify output variables with guards. Planned repair:
replace each guard and output variable by a block of \(r\) variables and each monomial generator by a rank-\(2r\) form, so that every step
becomes a rank argument with loss \(\le2\) per linear form.

## Round 476: thick gadgets, where the robustness argument resists

Goal (R085): for NO instances and \(X'\) of codimension \(a'\), \(\rho_{U|_{X'}}(Q_*|_{X'})\ge2s+1-2(a'-\delta)\).

**What survives.** (1) Anchor (R080): restriction lowers every rank by \(\le2a\), so with \(2\ell>8sf(4s)+2a\) the support argument and the
uniqueness of the lift go through on \(Z\cap X'\). (2) Forcing (R085). (3) Lemma 2 (linear syzygy) with rank slack \(2a\). (4) Thick guards: if every
guard variable is a block of \(r\) variables and every monomial generator \(pa\) becomes \(\sum_{j\le r}p_ja_j\) (rank \(2r\)), each table entry of step 4
becomes a statement about a rank-\(2r\) form, which a restriction of codimension \(a\) cannot kill when \(2r>2a\).

**What resists: the block-by-block loss.** Every step of R081 is local to one of the \(s\) blocks, but a single linear form \(\ell\) can involve
variables of all blocks. Restricting to \(V'=\{\ell=0\}\) and then passing to a product of per-block subspaces (needed to run block-local
arguments) costs codimension up to 1 *in every block*, i.e. up to \(s\) in total, while the budget is 1. Without passing to per-block
subspaces, the monomial and rank arguments of steps 3 to 5 are not available: on \(V'\) the coordinate decomposition into
anchor/guard/output variables no longer exists, and the ideal criterion (a monomial statement) has no analogue. The Boolean blocks
\(x^2=x\) and the reading of rank-one matrices in step 5 have the same problem (an output variable of block \(i\) can be identified with a
combination of outputs of other blocks).

**Conclusion.** Thick gadgets fix the per-block arguments but not the global accounting; a proof would need a block-free formulation
of steps 3 to 5 (e.g. a second forcing layer that turns the guard conditions into rank conditions on a single high-rank space), or an
additivity statement for \(S_{2,2}\) under disjoint sums. Recorded as F028; full-strength hardness stays open.

**Strategic note.** The hardness line has delivered its main result (R082/R083). Further extensions (full strength, characteristic 2,
higher degree) each need a new idea. Next rounds: make the main result as solid as possible (a detailed version of the manuscript
with every gadget equation, the complete guard table and an explicit parameter count), since that is the archive's most valuable
deliverable.

## Round 478: verification pass on steps 3 to 5 of R081

*Step 3.* The (2 anchor, 2 local without \(y,z\)) component of \(I\) is generated by \(D\), the four monomial generators per block and the local
squares other than \(y^2,z^2\), each times anchor quadrics; generators containing \(y\) or \(z\) (\(yZ,zZ,yr'_i,zp'_i,y^2,z^2\)) only produce monomials
with \(y\) or \(z\). Correct as stated.
*Step 4.* Full expansion of \((A_i+yu_i+zu'_i+\alpha_iyz)(B_i+yv_i+zv'_i+\beta_iyz)\): the \(y\)-degree-one, \(z\)-free part is \(y(A_iv_i+B_iu_i)\); terms with \(y^2\)
or \(z^2\) are in \(I\). A monomial \(yp'_iq'_ix\) (\(x\) output) arises only from \(yp'_iq'_i\cdot v_i(x)x\) (other products give \(yp_jq_jw\), \(yr_js_jw\) or squares such
as \(yp'^2_iq'_i\) when \(v_i\) contains a guard). Correct as stated.
*Step 5.* Image of \(U'\) under guards, anchors \(\mapsto0\) and the (2 outputs, \(y\), \(z\)) component: correct as stated.
*Numerical check* (`experiments/s22/r478.py`, `r478_results.txt`): the whole \(y\)-degree-one linear system with general \(u_i,v_i\) and the full
\(y\)-degree-one part of the ideal, \(s=2\) (two seeds) and \(s=3\): null spaces of dimension 174, 174, 419; forbidden coordinates (\(v_i^{\rm out}\), \(u_i^{\rm out}\)
outside \(\langle c_i,d_i\rangle\)) vanish to \(<10^{-14}\); allowed coordinates are free (calibration). Manuscript appendix updated.

## Round 479: next direction, an FPT algorithm for S_{2,2} over F_q (transfer analysis)

Option (b) of the plan (a summary paper of R007+R008) is redundant: the archive already has papers/fpt_theorem.tex (R008) and
papers/np_completeness.tex (exterior NP-completeness). Option (a) (higher-degree \(\lambda\)-strengths) has no quick lemma: for \(fu\) with a fresh
\(u\), the \(u\)-linear part of a \((3,2)\)-decomposition gives \(f\) as a mix of \((2,2)\) and \((3,1)\) products, so the degree lift loses control
exactly as full strength does (F028). Chosen instead: **a fixed-parameter algorithm for \(S_{2,2}\) over \(\mathbb F_q\)**, which together with R083
(NP-completeness over \(\mathbb F_q\)) would give the full parameterized picture for the new problem, mirroring R007+R008.

Transfer of papers/fpt_theorem.tex step by step (\(q\) odd, \(t\) the parameter):

| step | \(\mathbb F_2\) exterior ingredient | over \(\mathbb F_q\), symmetric lifts | verdict |
|---|---|---|---|
| contraction lemma | Leibniz for \(\iota_x\) | second derivatives; same four terms; error rank \(\le4t\) | transfers |
| clustering | at most \(|U|=2^{2t}\) centers | at most \(q^{2t}\) centers (distinct values of \(L_p\in U\)) | transfers, \(q^{O(t^2)}\) skeletons |
| skeleton | alternating \(M\) | symmetric \(M\) (lift \(\sum M_{jk}u_j\otimes u_k\)) | transfers |
| gauge normalization | \(g=\mathrm{id}+y\otimes\ell\) acts as \(C\mapsto C+y\,\iota_\ell C\) because \(y^2=0\) | \(C\mapsto C+y\,\partial_\ell C+y^2C(\ell,\ell)\); the \(y^2\) terms enter \(J\) | **obstacle**: the extra \(y^2\)-terms must be tracked (a second-order gauge map) |
| universal projection | \(\Lambda^3\pi\) injectivity via determinants over \(\mathbb F_{2^h}\) | \(S^3\pi\) injectivity: replace determinants by symmetric polynomials \(P_T(a)\) (Schwartz–Zippel still applies) | transfers with routine changes |
| graph lifts, extension equations | bidegree bookkeeping with \(o_k^2=0\) | bidegree \((\cdot,2)\) terms include \(o_k^2\) | needs re-derivation |

**Decision.** Proceed with the gauge-normalization step over \(\mathbb F_q\) next round (the only conceptual obstacle); if it fails, record and switch.

## Round 480: gauge obstacle recorded; characteristic two settled through the exterior result (R086)

**FPT over \(\mathbb F_q\): the gauge step.** In papers/fpt_theorem.tex injectivity of \(J\) is used once: in the completeness proof the systems
\(J_X(\ell^k)=b_k\) (one for each of up to \(n\) directions \(o_k\)) must have unique solutions, because the final check is nonlinear in the \(\ell^k\)
jointly and enumerating a kernel for each \(k\) costs \(q^{n\dim\ker}\). Over \(\mathbb F_q\) the gauge \(E_j\mapsto E_j\circ(\mathrm{id}+\lambda y\otimes\ell_j)\) changes
\(\sum M_{jk}F_jF_k\) by \(\lambda yJ(\ell)+\lambda^2y^2K_2+\lambda^3y^3K_3+\lambda^4y^4K_4\) with \(K_4=\sum M_{jk}c_jc_k\), \(K_3=2\sum M_{jk}c_ja_k\), \(K_2=\sum M_{jk}(a_ja_k+2c_jF_k)\)
(\(a_j=\partial_{\ell_j}E_j\), \(c_j=E_j(\ell_j,\ell_j)\)). Minimality then only excludes kernel vectors of \(J\) satisfying the extra quadratic conditions, which does
not give injectivity. Recorded as an open obstacle (F029); the FPT question for \(S_{2,2}\) over \(\mathbb F_q\) stays open.

**Characteristic two (commutative) via the exterior algebra.** Over \(\mathbb F_2\), \(\Lambda(V)=\mathbb F_2[x]/(x_i^2)\) and the quotient map \(\theta:\mathbb F_2[x]\to\Lambda(V)\) is an
algebra homomorphism sending quadrics to \(\Lambda^2\). Hence for a multilinear quartic \(f\), any decomposition \(f=\sum g_ih_i\) gives \(\theta f=\sum\theta g_i\,\theta h_i\):
\[\sigma_{\rm ext}(\theta f)\le S_{2,2}^{\mathbb F_2[x]}(f).\]
Conversely, if \(\theta f=\sum A_iB_i\) in \(\Lambda^4\) where each pair \(A_i,B_i\) (multilinear representatives) has **disjoint variable supports**, then the
polynomial products are multilinear and equal the exterior products, so \(S_{2,2}(f)\le\) the number of such products.

**Theorem R086.** Deciding \(S_{2,2}(f)\le t\) for multilinear quartics \(f\in\mathbb F_2[x]\) (commutative, characteristic 2) is NP-complete, assuming the
exterior result R007 (with its anchor replaced by the disjoint-block anchor of R080, which satisfies R007's hypothesis "minimum nonzero
rank of the anchor span \(>8s\)" with \(\ell>4s\)).
*Proof.* Take the R007 instance \(\widehat Q\) built with the disjoint-block anchor, and let \(f\) be its multilinear representative. NO: \(\sigma_{\rm ext}(\widehat Q)\ge t+1\),
so \(S_{2,2}(f)\ge t+1\). YES: R007's forward decomposition consists of (i) the relative products \(F_i=P_i+A_i+yu_i\), \(G_i=R_i+B_i+zv_i\), whose variable
sets are disjoint (anchor block of \(P_i\), guards \(p,q,p',q'\), \(y\), \(c_i,d_i\) versus anchor block of \(R_i\), guards \(r,s,r',s'\), \(z\), \(a_i,b_i\)); (ii) products
\(H_j(D_j+C_j)\) with \(H_j\) a basis element of \(U\), \(D_j\) a probe in fresh variables, and \(C_j\) the cofactor of \(H_j\) in an expression of the multilinear
ideal element \(\sum F_iG_i-Q_*\); choosing \(H_j\) among monomial generators (and \(D\)-basis elements, cofactor \(yz\)) the cofactors can be taken
as monomials disjoint from \(H_j\). All pairs have disjoint supports, so the decomposition is valid in \(\mathbb F_2[x]\) with \(t\) products. NP membership:
the \(t\) pairs of quadrics are a certificate. \(\square\)

With R083 this gives: \(S_{2,2}\) of quartics is NP-complete over **every finite field** (odd \(q\): R083; \(q=2\): R086, for the
polynomial ring; extension to \(\mathbb F_{2^k}\) would need R007 over \(\mathbb F_{2^k}\)). Status depends on R007 (PENDING AUDIT; second AI audit found no gap).

## Round 481: verification of R086

(1) R007 uses R006 with \(s=0\) (no probe pairs \(B_{2j-1}B_{2j}\)); its forward decomposition is the \(s\) relative products and the \(k\) products
\(H_j(C_j+D_j)\), where \(Q_*-\sum F_iG_i=\sum_jH_jC_j\). Every monomial of \(\Delta=Q_*-\sum F_iG_i\) is divisible by a monomial generator (\(y\cdot\)anchor,
\(z\cdot\)anchor, \(r_ic_i,r_id_i,yr'_i,p_ia_i,p_ib_i,zp'_i\)) except the part \(yz\,d\), \(d\in D\), which uses \(D\)-basis elements with cofactor \(yz\); all cofactors are disjoint
from their generators. Probes are in fresh variables. So all factor pairs have disjoint supports. (2) `experiments/s22/r481.py`: in \(\mathbb F_2[x]\)
(commutative), two formulas, all satisfying assignments (7 and 6): pairs disjoint, \(\Delta\) multilinear, every monomial assignable with a
disjoint cofactor, \(yz\)-part in \(yzD\) over \(\mathbb F_2\): all true. Controls: shifting a column of block 0 can coincide with another legal
parameter choice (4/7 pass, not discriminating); breaking the fixed entry (0,0) fails in 7/7. The detailed manuscript has a new section
"Characteristic two" (conditional on R007). R086 stands as stated.

## Round 482: R087, every finite field of characteristic two

Over \(F=\mathbb F_q\), \(q=2^k\), the exterior algebra is still commutative (\(\Lambda(V)=F[x]/(x_i^2)\)). Field dependence of the exterior chain:
- **R001** (contraction identity), **Lemma 2** (linear syzygy), the guard and ideal arguments of R007: field-free.
- **R006**: the low-rank dual representative lemma uses Quinlan's theorem, valid over every field; alternating normal forms exist over
  every field; explicit probes have rank \(2\ell\) over every field. Field-free.
- **R004** (HALF_DIMENSION.md): the only field-specific steps are counts. H2: the \(x\in V^*\) lying in the radical of some nonzero \(C\in U'\)
  number at most \((q^u-1)q^{\,n-4r-2}<q^n\) (radical codimension \(=\operatorname{rank}C\ge4r+2\), \(u\le2r\)). H4(iii): at most \((q^r-1)q^{\,n-4r-2}<q^{n-1}\) bad
  \(x\). H4(iv): more than \(q^{n-1}\) good \(x\) span \(V^*\) (a proper subspace has at most \(q^{n-1}\) elements). All hold verbatim with \(2\) replaced by \(q\).
- **R007 §2** (3-SAT encoding): over \(\mathbb F_q\) the SAT variables may take non-Boolean values; add the Boolean blocks
  \(\begin{pmatrix}1&x\\x&x\end{pmatrix}\) of R081 (\(x^2=x\iff x\in\{0,1\}\) in a field). \(s=2m+N\).
- **Anchor**: use the disjoint-block anchor (R080 shape), whose span has minimum nonzero rank \(2\ell>8s\), the hypothesis of R004.

**Theorem R087.** For every \(q=2^k\): deciding exterior strength \(\sigma(Q)\le t\) for \(Q\in\Lambda^4\mathbb F_q^n\) is NP-complete, and deciding \(S_{2,2}(f)\le t\) for
multilinear quartics \(f\in\mathbb F_q[x]\) is NP-complete. Together with R083: **\(S_{2,2}\) of quartics is NP-complete over every finite field.**
*Proof.* The R007 chain with the changes listed above gives the exterior statement over \(\mathbb F_q\) (NP membership: certificate of \(t\) pairs).
The polynomial statement follows exactly as R086 (quotient homomorphism for the NO side; disjoint factor pairs in the forward
decomposition, which the Boolean blocks do not affect since each block's factors \(F_i,G_i\) use only that block's outputs). \(\square\)
Status: depends on R004, R006, R007 (PENDING AUDIT; AI audits found no gap) and on this round's field check (not independently
reviewed). No computation this round.

## Round 483: manuscript for all finite fields; rigidity survey (item 2)

Manuscript `papers/quartic_strength_hardness_full.tex`: abstract and Section 8 now state NP-completeness of \(S_{2,2}\) over every finite field
(characteristic two conditional on the exterior chain), with the field-check list for \(\mathbb F_{2^k}\) (8 pages, compiled).

**Rigidity survey (search snippets and abstracts only; no paper read in full).** (1) Valiant rigidity: superlinear rigidity of an explicit
matrix at rank \(\delta n\) would give superlinear lower bounds for log-depth linear circuits; explicit bounds are stuck at \(\Omega((n^2/r)\log(n/r))\) over
finite fields (Simons lecture abstract). (2) Structured candidates fail: Hadamard is not rigid (Alman–Williams), and Dvir–Liu (arXiv:1902.07334)
show Fourier, circulant and Toeplitz-type matrices \(M_{xy}=f(x-y)\) over abelian groups are not Valiant-rigid; Alman (arXiv:2102.11992) extends
non-rigidity to further Kronecker-structured classes. Survey: C. Ramya, arXiv:2009.09460. (3) Conditional explicit bounds: Björklund–Kaski and
Pratt (STOC 2024) construct an explicit tensor of superlinear rank assuming Set Cover needs \(2^n\) time; Chukhin–Kulikov–Mihajlin–Smirnova
(arXiv:2411.02936) derive rigid matrices or high-rank tensors from NSETH-type assumptions.

**Relevance to \(\sigma\).** The uncapped formulation \(\sigma(Q)=\tfrac12\min_{K\in\ker\mu}\operatorname{rank}(T_0+K)\) is a rank-robustness statement over a structured
affine space, of the same type as rigidity; our candidate \(Q_p\) is translation-invariant, i.e. exactly the kind of group-structured object
that the non-rigidity results of (2) defeat (and the archive already shows \(\sigma(Q_p)\le p^2/3+O(p)\), far below generic). So unconditional
superlinear explicit bounds are at least as hard as a known open problem; the realistic analogue of (3) would be a *conditional*
statement ("if 3-SAT needs \(2^{\Omega(m)}\) time then explicit quartics of superlinear strength exist"). R007's linear-parameter reduction is the
natural starting point but does not by itself give it (hardness of deciding is not largeness of strength). Recorded as an idea, not attempted.

## Round 484: the conditional route (Björklund–Kaski / Pratt style), negative for now

**Mechanism (abstracts read).** Björklund–Kaski (STOC 2024, arXiv:2310.11926) and Pratt (STOC 2024, arXiv:2311.02774): an algorithm for
\(k\)-Set Cover evaluates a computation whose cost is governed by the rank of Kronecker powers of a fixed small tensor; so a small
(asymptotic) rank gives a fast Set Cover algorithm, and conversely the set cover conjecture implies that an explicit tensor family has
superlinear (asymptotic) rank (Pratt: rank \(>N^{1.08}\) for an explicit family \(T_n\)). The essential ingredient is an *algorithm that uses a
low-complexity representation of an explicit object* to solve a hard problem fast.

**For strength.** We checked the two available algorithmic statements: (i) R007/R083 (deciding \(S_{2,2}\le t\) is NP-hard) concern the
difficulty of *deciding* the value on adversarial instances, whose strength is \(t\) or \(t+1\) either way; they say nothing about explicit
instances having *large* strength. (ii) R008 (FPT, \(2^{O(t^4)}\operatorname{poly}(n)\)) uses the parameter, not a decomposition of a fixed object. Neither gives an
implication "small strength of an explicit family \(\Rightarrow\) fast algorithm for an NP-hard problem". A candidate bridge is bias: a quartic of
strength \(t\) over \(\mathbb F_q\) has bias at least \(q^{-O(t)}\) (it vanishes on the common zero set of the \(t\) factors \(g_i\)), so a hard-to-approximate
bias computation on an explicit family would force large strength; but we have no hardness statement of that form for explicit families.
**Finding:** no conditional explicit lower bound follows from the archive's results; the route needs a new algorithmic use of low strength
(F030).

## Round 486: FPT over F_q, why a kernel cannot simply be enumerated

In the symmetric transfer of papers/fpt_theorem.tex, the extension equations are \(J_X(\ell^k)=b_k\), one for each direction \(o_k\) of \(O\), all with
the **same** linear map \(J_X\). If \(\ker J_X\ne0\), the solution for each \(k\) is \(\ell^k_0+\kappa_k\) with an independent \(\kappa_k\in\ker J_X\); the
(2,2)-part of the identity is quadratic in the \(\kappa_k\) jointly, so (i) "fix the kernel component once" is not available: the unknown is
a linear map \(O\to\ker J_X\), with \(q^{(n-d)\dim\ker J_X}\) choices. (ii) The orthogonal-group action \(F\mapsto AF\), \(A^{\mathsf T}MA=M\), preserves the lift but
moves the centers \(G_j\), hence the notion of a legal solution; it does not act on the errors alone. Neither option closes the gap.

**Data** (`experiments/s22/r486.py`, \(\mathbb F_3\), \(n=7\), \(m=3\), error ranks 2, 20 random instances each): \(\dim\ker J\) was 0 in 18/20
instances with independent supports and 0 in 12/20 with shared supports (otherwise 2 or 4). So kernels do occur without any
normalization, and the gauge step is genuinely needed. FPT for \(S_{2,2}\) over \(\mathbb F_q\) stays open (F029 confirmed).

## Round 487: direct-sum additivity of a-strength over F2, fresh SAT sweep

New independent encoder `experiments/s22/r487.py` (pysat CaDiCaL; every SAT answer re-checked by expansion). Calibration:
s(xuv) = 1 and s(det_3) = 2 agree with the archive; the plain encoding could not finish the t = 2 UNSAT for C5 in 560 s
(the archive needed the killer case split there).

| sides \(n_1+n_2\) | instances with \(s_1+s_2\ge2\) | result for \(s_1+s_2-1\) pairs |
|---|---|---|
| 4+4, density 0.5 | 27 (all \(s_i=1\)) | 27 UNSAT |
| 5+5, density 0.6 | 40 (all \(s_i=1\)) | 40 UNSAT |
| 6+4 | 1 with (1,1); 1 with (2,1) | UNSAT; UNKNOWN (budget \(2\cdot10^6\) conflicts) |
| ADD-K2: random 6-variable \(T\), \(s(T)=2\), plus \(xuv\) | 2 | 2 UNKNOWN (budget \(3\cdot10^6\), about 375 s each) |

Reading: additivity \(1+1=2\) holds on all 68 random instances tested (consistent with the conjecture; this case is easy). No
counterexample found. Every random cubic on at most 5 variables tested had strength 1. The first nontrivial case \(2+1\)
(ADD-K2 on random cubics) is out of reach of the unstructured encoding at 9 to 10 variables; it needs the Lemma FO / SPLIT
reduction of the archive (killer enumeration, then linear algebra). That is the next step if this direction is continued.

## Round 488: structured decision procedure for ADD-K2 (infrastructure; no instance decided yet)

`experiments/s22/r488.py` reduces "does \(S=T+xuv\) have a 2-pair decomposition" to many tiny SAT calls:
1. Killers of \(S\) of dim \(\le4\) by Lemma SPLIT: split \(K_1+K_2\) (\(K_1\) killer of \(T\), \(K_2\ne0\) in \(\langle x,u,v\rangle\); automatically a killer,
   since every nonzero form in \(\langle x,u,v\rangle\) kills \(xuv\) in \(E\) over \(\mathbb F_2\)), and graph shapes (only possible when \(T\) modulo one form has
   at most 3 essential variables; enumerated and checked).
2. Forms of rank 4 (basis of \(K\)): Lemma FO gives the admissible pairing matrices \(\pi\) (full rank, \(\sum\pi_{jk}C_jC_k\equiv0\) mod \((K)\)); for each,
   by the \(Sp(4)\) gauge the forms can be fixed to a symplectic basis, after which (L) is linear and one SAT call takes about 0.02 s.
3. Forms of rank \(\le3\): \(Sp(4)\) orbit normal forms of the kernel in \(H\) (rank 3: 7 slot choices per killer; rank 2: 2; rank 1: 1).

Controls: (a) \(T\) alone with \(s(T)=2\): 3/3 found SAT; (b) \(T\) with \(s(T)=1\) plus \(xuv\), 2 pairs: 3/3 found SAT (`r488_control2.txt`).
Cost: a typical random \(T\) with \(\lambda(T)=2\) has 21 killers of dim 2 and 675 of dim 3, giving about 4,900 rank-4 killers of \(S\); FO excludes
about half; 300 killers took 14 s. Full instances did not finish within the 9.5-minute batches this round (no result claimed).
Next: profile the rank-\(\le3\) phase, use symmetry of \(\langle x,u,v\rangle\) (the 7 choices of \(K_2\) are equivalent under \(GL_3\) acting on \(x,u,v\) only
up to the cubic, so only the split structure matters), and log progress per phase.

## Round 489: ADD-K2 decided on 14 random instances (computational)

Speed-ups to `experiments/s22/r488.py`: (1) \(GL_3(\mathbb F_2)\) on \(\langle x,u,v\rangle\) fixes \(xuv\) exactly in \(E\) (a product of three independent forms in
\(\langle x,u,v\rangle\) equals \(\det\cdot xuv\)) and fixes \(T\), and is transitive on subspaces of each dimension, so one \(K_2\) per dimension suffices;
(2) a rank-3 first-order filter FO3: for slots \((0,m_1,l_2,m_2)\), (L) with independent forms gives \(A_1\equiv C_{m_1}\), \(B_2\equiv C_{l_2}\), \(A_2\equiv C_{m_2}\) mod \((K')\),
and (S) mod \((K')\) becomes \(C_{m_1}B_1+C_{l_2}C_{m_2}\equiv0\) with \(B_1\) free: a linear membership test.

Result (`r489_a.txt`, `r489_b.txt`, seeds 51, 52): **14/14 random 6-variable cubics \(T\) with \(s(T)=2\) (all with \(\lambda(T)=2\)) satisfy \(s(T+xuv)=3\)**,
i.e. ADD-K2 holds on all of them [comp, own solver, no proof logs]. Per instance: 696 or 3108 rank-4 killers (FO excludes 360 resp. 2520; 1512
resp. 3528 fixed-form SAT calls, all UNSAT), 21 or 49 rank-3 killers (FO3 excludes about 390 resp. 920 slot choices; 42 to 125 SAT calls, all UNSAT);
34 to 92 s each. The two killer counts suggest the random instances fall into only two equivalence classes, so this is evidence on few orbits.
Controls (`r489_control.txt`): \(s(T)=1\) plus \(xuv\), 5/5 found a 2-pair decomposition (all through the rank-4 path; the rank-3 path has no positive
control yet). Upper bound \(s(T+xuv)\le s(T)+1\) is trivial, so these are exact values.

## Round 490: R088, ADD-K2 holds for every cubic in at most 6 variables over F2 [comp]

1. **Orbits** (`experiments/s22/r490_orbits.py`, output `r490_orbits.txt`): \(GL_6(\mathbb F_2)\) is generated by a transposition, the 6-cycle and the
   transvection \(v_0\mapsto v_0+v_1\); each acts linearly on the 20 coefficients of a cubic of \(E=\Lambda(\mathbb F_2^6)\). Label propagation over all
   \(2^{20}\) cubics gives exactly 6 orbits, sizes 1, 1395, 54684, 166656, 357120, 468720 (sum \(2^{20}\); 1395 = number of 3-dim subspaces, a check).
   Cubics in fewer variables are cubics in 6 variables, so they are covered.
2. **Strength and ADD-K2** (`r490_addk2.py`, output `r490_addk2.txt`):

| orbit size | representative | \(s(T)\) | \(s(T+xuv)\le s(T)\)? |
|---|---|---|---|
| 1 | 0 | 0 | trivially no |
| 1395 | 012 | 1 | plain SAT: UNSAT |
| 54684 | 014+023 | 1 | plain SAT: UNSAT |
| 468720 | 015+024+123 | 1 | plain SAT: UNSAT |
| 166656 | 024+025+035+125+134 | 2 | structured r488: UNSAT (34 s) |
| 357120 | 045+123 | 2 | structured r488: UNSAT (74 s) |

   With the trivial \(s(T+xuv)\le s(T)+1\), this gives \(s(T+xuv)=s(T)+1\) for all \(2^{20}\) cubics. Strength is \(GL\)-invariant (linear substitutions are
   automorphisms of \(E\) in characteristic 2), so one representative per orbit suffices.
3. **Controls**: r489 (rank-4 path, 5/5) and new `r490_rank3_control.txt`: with the rank-4 path disabled, \(s(T)=1\), \(\lambda(T)=2\), \(S=T+xuv\), the rank-3 path
   found the 2-pair decomposition in 4/4 cases (FO3 exercised without wrongly excluding).
4. **Dependencies**: the \(s=2\) rows use the archive hand lemmas SPLIT and FO and the \(Sp(4)\) gauge (ADDITIVITY.md), the \(GL_3\) symmetry of
   \(xuv\) (round 489) and my own SAT encoder without proof logs.
Note the orbit 045+123 is \(xuv\oplus x'u'v'\): R088 there includes \(s(xuv\oplus x'u'v'\oplus x''u''v'')=3\).

## Round 491: R089, ADD-K2 for every cubic in at most 7 variables over F2 [comp + literature orbit count]

1. **Orbit list.** arXiv:2606.28473 (Table 1) gives 5, 11, 31, 348 nonzero \(GL_m(\mathbb F_2)\)-orbits of cubic forms (equivalently alternating
   trilinear forms) for \(m=6,7,8,9\); the \(m=6\) count agrees with our exhaustive enumeration (R088). `r491_orbits7.py` samples about 5,300 cubics
   in 7 variables and separates them by the invariant "histogram over \(v\ne0\) of \(\operatorname{rank}\omega(v,\cdot,\cdot)\)": exactly 11 classes appear
   (`r491_orbits7.txt`). Distinct invariants give distinct orbits, so with the literature count these 11 representatives are a complete list.
   Five have a nonzero radical (they are the five 6-variable orbits, covered by R088); six are nondegenerate.
2. **Strengths** (`r491_strength.txt`): 1,1,2,2,1,1,2,2,2,2,2; no cubic in 7 variables has strength 3.
3. **ADD-K2 for the six nondegenerate orbits** (`r491_addk2.txt`): class 5 (\(s=1\)): 1 pair for \(T+xuv\) UNSAT by plain SAT; classes 3, 6, 7, 9, 10 (\(s=2\)):
   structured r488 procedure on 10 variables, 2 pairs UNSAT (18 to 89 s each; e.g. class 9: all 651 rank-4 killers excluded by FO alone).
4. **Bug fix** found while porting: the graph-shape generator in r488 hard-coded the first \(V_2\) variable as 6 (correct for the 9-variable runs of
   rounds 489/490, wrong for 10 variables); fixed to \(V_2[0]\) before the runs above. Controls on 10 variables (`r491_control.txt`): class 5 plus \(xuv\),
   2 pairs found with the rank-4 path on and with it off (2/2).
Consequence: in at most 7 variables, adding an \(xuv\) on fresh variables always raises a-strength by exactly 1.

## Round 492: 2+2 additivity, first-order analysis and symmetry reduction (no decision yet)

Target: \(s(T_1\oplus T_2)=4\) for \(T_1,T_2\) among the two strength-2 orbits of R088 (A = orbit 166656, rep 024+025+035+125+134;
B = orbit 357120, rep 045+123 = \(xuv\oplus x'u'v'\)); 12 variables, exclude 3 pairs.

1. **Stabilizers** (`r492_stab.py`): backtracking on basis images with trilinear values gives \(|\mathrm{Stab}(A)|=120960=|GL_6(\mathbb F_2)|/166656\), confirming
   the orbit size of R088 independently.
2. **Killer orbits** (`r492_orbits.txt`): under 12 random stabilizer elements (each checked to fix \(T\) as a polynomial), the killers of \(A\) of dim 2, 3, 4
   (21, 675, 651) fall into 1, 2, 2 classes; for \(B\) (49, 707, 651) into 1, 3, 4 classes. Using a possibly smaller generated group can only split
   orbits, so these representatives cover all killers.
3. **Lemma FO-SPLIT** (`r492_fo_split.txt`): for split dim-6 killers \(K_1+K_2\) with forced quadrics independent on both sides, shape (3,3) is excluded
   (odd blocks); shapes (2,4), (4,2) never satisfy the hypothesis (4 forced quadrics in 2 leftover variables are dependent). Settled this way:
   129600 (A+A), 60480 (A+B), 28224 (B+B) killers.
4. **Direct FO on representatives** (`r492_split6.txt`): 37 representative split dim-6 killers; 3 have no full-rank \(\pi\) (excluded), the other 34 have
   112 to 6720 full-rank FO solutions each. Sampling of random split killers (r492_fo6.py) agrees (FO-pass 30/40 to 40/40).
Conclusion: unlike \(\det_3\oplus\det_3'\) (archive round 244, settled by FO alone), FO is weak here; the 2+2 case needs the fixed-form step
(one \(Sp(6)\)-gauge SAT per full-rank \(\pi\), about \(10^5\) calls before further reduction by \(\mathrm{Stab}(K)\)), plus graph shapes (including the
diagonal graph killers for \(T_1\cong T_2\)) and forms of rank \(\le5\). Not decided this round.

## Round 493: 2+2 additivity, second-order filter and fixed-form SAT (partial)

New in `experiments/s22/r493_fixed.py`:
- `fixed3`: \(Sp(6)\) gauge, forms fixed to a symplectic basis of a full-rank FO solution \(\pi\), SAT with 3 pairs on 12 variables, about 0.2 s per call.
- `so_test`: K-graded second-order test in symplectic coordinates. Write \(Q_j=C_j+\sum_l z_l n_{jl}+(\text{K-quadratic})\) with \(n_{jl}\) linear in the complement. (L) in
  K-degree 2 gives \(n_{jl}+n_{lj}=\) coefficients of \(T\); (S) in K-degree 1 gives, for each \(l\), \(\sum_k C_{2k+1}n_{2k,l}+C_{2k}n_{2k+1,l}=0\). Linear in the
  216 unknown bits; inconsistency excludes \(\pi\).
- A bug was caught by the positive control: the first version dropped the terms \(z_j n_{jj}\) of \(Q_j\) (they vanish in (L) but not in (S)) and excluded
  everything, including planted decompositions. Fixed.

Controls (`r493_control.txt`, `r493_control_split.txt`): 4/4 planted rank-6 3-pair decompositions on random 12-variable data found through
FO -> SO -> fixed SAT; and \(A\oplus C\) with \(C\) the strength-1 orbit 468720 (so \(s\le3\)) found SAT on the split killer pipeline.

Partial runs (`r493_AA.txt`, `r493_BB.txt`, 9 minutes each, no SAT found so far): SO cuts the full-rank \(\pi\) by a factor 4 to 40 (e.g. 6720 -> 960, 640 -> 16;
three representative killers now fully excluded by SO, 112 -> 0). Remaining SAT calls: about 2,300 for A+A, more for A+B and B+B; each about 0.2 s.
Not decided this round.

## Round 494: 2+2 additivity, split dim-6 killers: A+A finished, A+B partly

Resumable driver `experiments/s22/r494_resume.py`, progress files `r494_166656_166656.done`, `r494_166656_357120.done` (one line per
representative split killer: full-rank FO solutions, SO survivors, fixed-form SAT calls, result).

**A+A (A = orbit 166656).** Shapes (2,4) and (3,3): all representatives UNSAT (2 + 4 killers; 1,168 SAT calls, every one UNSAT). Shape (4,2) is the
image of shape (2,4) under swapping the two copies of A (an automorphism of \(A\oplus A\) that maps split killers to split killers and preserves FO, SO
and the SAT question), so it is covered. Hence **no 3-pair decomposition of \(A\oplus A\) with 6 independent forms spanning a split killer** [comp].
(Direct runs on (4,2) gave the same FO/SO counts as their mirrors, 1344/192, but 62 of 192 SAT calls exceeded \(10^5\) conflicts: the encoding is
order-sensitive; the symmetry argument makes them unnecessary.)

**A+B (B = orbit 357120).** (2,4): 4/4 representatives UNSAT (2,688 SAT calls with 1e6 budget); (3,3): 6/6 UNSAT (SO excludes 4 of them outright);
(4,2): first representative UNKNOWN (61 of 192 calls over \(10^5\) conflicts), second not yet run. No SAT found anywhere.

Still open for a full 2+2 statement: A+B (4,2) and all of B+B; graph-shaped killers (diagonal graphs, since \(T_1\cong T_2\) for A+A, B+B);
decompositions whose forms have rank \(\le5\).

## Round 495: 2+2 additivity, all split rank-6 cases excluded

(a) The hard A+B (4,2) instances were avoided by symmetry: swapping the blocks maps A+B shape (4,2) to B+A shape (2,4), run as
`r494_resume.py 357120 166656 ... "2,4"` (`r494_357120_166656.done`): 2/2 representatives UNSAT (1,152 SAT calls, no budget-outs).
(b) B+B (`r494_357120_357120.done`): (2,4) 4/4 UNSAT, (3,3) 9/9 UNSAT; (4,2) is the swap image of (2,4).

**Result [comp].** For \((T_1,T_2)\in\{(A,A),(A,B),(B,B)\}\), the strength-2 orbits of \(\Lambda^3\mathbb F_2^6\): no 3-pair decomposition of \(T_1\oplus T_2\) has six
linearly independent forms spanning a split killer \(K_1\oplus K_2\) (\(K_i\subseteq V_i\)). Totals: 37 representative killers (up to \(\mathrm{Stab}(T_1)\times\mathrm{Stab}(T_2)\)
and the block swap), 3 excluded by FO, 14 by SO, the rest by about 11,000 fixed-form SAT calls, all UNSAT. Dependencies: Lemma FO, the
\(Sp(6)\) gauge, the K-graded SO test (round 493, positively controlled), own SAT encoder without proof logs.

Remaining for \(s(T_1\oplus T_2)=4\) (recorded in OPEN_PROBLEMS):
1. Killers of dim 6 that are not split: by Lemma SPLIT, \(K\cap V_1\) of dim \(a\), \(K\cap V_2\) of dim \(b\), a graph part of dim \(c=6-a-b\ge3\) on which both
   \(T_i\) reduce to the same cubic in \(c\) variables (includes the diagonal graphs \(c=6\) when \(T_1\cong T_2\)).
2. Decompositions whose forms span dim \(\le5\) (FO does not apply; need rank-\(\le5\) normal forms of the slot map under \(Sp(6)\), as done for
   \(Sp(4)\) in round 488).

## Round 496: gap found and closed in R088/R089 (non-split killers with zero reductions)

While planning the 2+2 graph cases I re-read Lemma SPLIT: when both reductions vanish, \(K\cap V_1\) and \(K\cap V_2\) are killers, but \(K\) itself need
**not** be split; it can contain a graph part of any dimension \(c\ge1\). The r488 procedure (rounds 488 to 491) enumerated only split killers and
graph shapes with nonzero reductions (\(c=3\)). For \(S=T+xuv\) with \(\lambda(T)=2\) this misses 4-dim killers \(K\supset K_1\oplus\langle x\rangle\) (\(K_1\) a 2-dim killer of
\(T\)) with one extra mixed form. (Dimension count: \(a\ge2\), \(b\ge1\), \(a+b+c=4\), so \(c=1\) and \((a,b)=(2,1)\) is the only extra case; 3-dim killers are split.)

Fix: `r488.decide` now adds all 4-dim superspaces of \(K_1+\langle x\rangle\) (flag INCLUDE_NONSPLIT, default on). Re-run of every \(s=2\) case
(`r496_recheck.txt`): R088 orbits 166656 and 357120, R089 classes 3, 6, 7, 9, 10: all still UNSAT (e.g. orbit 357120: 5411 rank-4 killers,
8232 fixed-form SAT calls; class 7: 1611 killers, 4564 calls). The \(s\le1\) rows used plain SAT and are unaffected. **R088 and R089 stand**,
with the corrected procedure. No positive control yet that exercises a decomposition on a non-split killer specifically.

Consequence for 2+2 (round 495): the remaining non-split dim-6 killers include the zero-reduction superspaces of split killers of dim 4 and 5
(\(\lambda(A)=\lambda(B)=2\)), not only graph shapes with \(c\ge3\); OPEN_PROBLEMS updated.

## Round 497: positive control for the non-split path; cross-check attempt

1. **Control** (`r497_control.txt`, flag `r488.ONLY_NONSPLIT`): keeping only the zero-reduction non-split 4-dim killers (all 4-dim superspaces of
   \(K_1+\langle x\rangle\) that are not split), random \(S=T+xuv\) with \(s(T)=1\), \(\lambda(T)=2\): 6/6 found a 2-pair decomposition there (verified by expansion;
   forms are a basis of the non-split \(K\)). So such decompositions really exist (the round-496 gap was not vacuous in general) and the new
   path detects them.
2. **Independent cross-check** of \(s(xuv\oplus x'u'v'\oplus x''u''v'')\ge3\) by plain SAT, with only the gauge normalisation "\(l_1\neq0\), up to
   \(\mathrm{Stab}=GL_3^3\rtimes S_3\)" (3 cases): no answer within 570 s for the cases \(l_1=x\) and \(l_1=x+x'\) (`r497_xuv3.txt`). Not achieved; this value still rests on
   the r488 procedure (round 496 recheck).

## Round 498: R090, a solver-free derivation of s(three disjoint xuv) = 3, and how far linear algebra reaches

Instead of a pure hand proof I replaced the SAT step by the K-graded second-order test, which is linear: `r498_linear.py`, output
`r498_linear.txt`. For \(S=xuv+x'u'v'+x''u''v''\) (orbit 357120 plus \(xuv\)): 5411 candidate 4-dim killers; FO excludes 3843, SO excludes the remaining
1568 (every full-rank FO solution fails SO); 49 three-dim killers, all 1029 rank-3 slot normal forms excluded by FO3. **No case survives, so
\(s(S)\ge3\) follows from \(\mathbb F_2\) linear algebra alone** (R090), given the killer enumeration (Lemma SPLIT, round 496 shapes) and Lemmas FO, the \(Sp(4)\)
gauge and the rank-3 normal forms. SO control (`r498_so_control.txt`): on \(T+xuv\) with \(s(T)=1\), all 40 \((K,\pi)\) carrying a true decomposition pass SO.

Same test on the other cases of R088/R089:

| case | 4-dim killers: FO / SO / survivors | rank-3 slots: FO3 / survivors |
|---|---|---|
| R088 orbit 166656 | 1305 / 378 / 0 | 377 / 52 |
| R089 class 3 | 2263 / 332 / 0 | 273 / 0 |
| R089 class 6 | 1005 / 54 / 0 | 63 / 0 |
| R089 class 7 | 736 / 756 / 119 | 63 / 84 |
| R089 class 9 | 651 / 0 / 0 | 0 / 0 |
| R089 class 10 | 609 / 18 / 0 | 21 / 0 |

So classes 3, 6, 9, 10 of R089 are also solver-free; orbit 166656 needs SAT only for 52 rank-3 slot choices, class 7 for 119 killers and 84 slots
(all UNSAT in round 496). A rank-3 second-order test would likely remove the rest.

## Round 499: rank-3 second-order test SO3

`experiments/s22/r499_so3.py`. Slots \((0,m_1,l_2,m_2)\), pairs \((A_1)(a m_1+B_1)\), \((a l_2+A_2)(a m_2+B_2)\); coordinates \(z_0=m_1,z_1=l_2,z_2=m_2\). With
\(Q_0=A_1,Q_1=B_2,Q_2=A_2\), \(Q_j=C_j+\sum_l z_l n_{jl}+\dots\) and \(B_1=b_0+\sum_l z_l\beta_l+\dots\):
(S) K'-degree 0: \(C_0b_0+C_1C_2=0\) (FO3, affine space of \(b_0\)); (L) K'-degree 2: \(n_{jl}+n_{lj}=\) coefficients of \(T\); (S) K'-degree 1: \(C_0\beta_l+n_{0l}b_0+C_2n_{1l}+C_1n_{2l}=0\).
For each \(b_0\) the system is linear in \((n,\beta)\); the slot is excluded iff no \(b_0\) works (enumeration capped at 4096 values of \(b_0\)).
Control (`r499_control.txt`): 732 rank-3 slot choices carrying a true decomposition (3 random \(T\) with \(s(T)=1\), \(\lambda(T)=2\)): none wrongly excluded.

Result (`r499_linear.txt`): R089 class 7, all 84 remaining rank-3 slots excluded by SO3. Orbit 166656 of R088: the 52 remaining slots are not
excluded (48 pass SO3, 4 over the cap). Status of "solver-free": R090 and R089 classes 3, 6, 9, 10 fully; R089 class 7 except 119 rank-4 killers
(SO survivors); orbit 166656 except 52 rank-3 slots. Those residual cases rest on the round-496 SAT runs (all UNSAT).

## Round 500: consolidated status; 2+2 case (i) started

Status file: proofs/STATUS_CLAUDE_2026-12-01b.md (rounds 486-500, solver dependence, error log, ranked directions; decision: finish 2+2).

2+2 case (i), shapes (2,3)/(3,2) (`r500_nonsplit.py`, `r500_23.txt`): 6-dim non-split superspaces of split 5-dim killers \(K_1\oplus K_2\)
(\(\dim K_1=2\), \(\dim K_2=3\)), bases up to the stabilizers; (3,2) is the swap image of (2,3) for A+A and B+B and equals B+A (2,3) for A+B.

| pair, shape | non-split candidates | FO excl. | SO excl. | survivors |
|---|---|---|---|---|
| A+A (2,3) | 210 | 105 | 105 | 0 |
| A+B (2,3) | 315 | 105 | 195 | 15 |
| B+A (2,3) = A+B (3,2) | 210 | 63 | 111 | 36 |
| B+B (2,3) | 315 | 63 | 165 | 87 |

Survivors need the fixed-form SAT step; shape (2,2) (superspaces of 4-dim bases, about 10,795 each) not yet run.

## Round 501: 2+2 case (i), shapes (2,3)/(3,2): fixed-form SAT on survivors

`r500_nonsplit.py` now runs the fixed-form SAT (budget \(10^5\) conflicts) on every SO-passing \(\pi\) and is resumable (`r501_*_23.done`).
- B+A (2,3) = A+B (3,2): 36 survivors, 2,304 SAT calls, all UNSAT, no budget-outs (`r501_BA_23.txt`).
- A+B (2,3): 15 survivors, all UNSAT, no budget-outs (`r501_AB_23.txt`, `r501_166656_357120_23.done`).
- A+A: excluded by FO/SO alone (round 500).
- B+B (2,3): 48 of 87 survivors done, all UNSAT, no budget-outs; 39 remaining.
No SAT found. Shape (2,2) not started.

## Round 502: 2+2 case (i) progress; generator fix

- The shape-(2,2) superspace generator of round 500 was incomplete (it stopped the \(w_1\) loop on a time budget). Replaced by a complete
  enumeration over 2-dim subspaces of the complement-coordinate span of the 4-dim base (checked: 10,795 superspaces = \([8,2]_2\)). The (2,3)
  results are unaffected (that branch was already complete). Done files now record every processed candidate (FO, SO or SAT outcome).
- Progress (`r502_progress.txt`): B+B (2,3) nearly finished, all survivors UNSAT so far; A+A (2,2) about 2,100 non-split candidates processed,
  survivors all UNSAT; no budget-outs, no SAT anywhere.

## Round 503: 2+2 case (i): (2,3)/(3,2) finished; (2,2) for A+A in progress

- FO now enumerates only the null space of the 15 product vectors (linear algebra), counts identical to round 492 (e.g. 4096/1344, 16384/6720).
- **B+B (2,3) finished**: 315 non-split candidates, FO 63, SO 165, 87 by fixed-form SAT, all UNSAT, no budget-outs. With rounds 500-501:
  **case (i) shapes (2,3)/(3,2) are excluded for A+A, A+B, B+B** [comp].
- A+A (2,2): 10,500 non-split candidates in total; about 2,470 processed (parallel parts, `r501_166656_166656_22*.done`); 5 candidates have
  36 of 48 SO-passing \(\pi\) over the \(10^5\)-conflict budget (all of the shape \(K_1=\langle24,36\rangle\), \(K_2=\langle1536,2304\rangle\) plus two mixed forms):
  to be retried in the swapped block order (round 494 showed the encoding is order-sensitive). Progress `r503_progress.txt`.
Throughput is about 250 candidates per core per 9 minutes, dominated by SO over many full-rank \(\pi\); A+B and B+B (2,2) not started.

## Round 504: shape (2,2) reduced by stabilizers; A+A and A+B finished

Full stabilizers by backtracking: \(|\mathrm{Stab}(A)|=120960\), \(|\mathrm{Stab}(B)|=56448\) (both equal \(|GL_6(\mathbb F_2)|\)/orbit size; `r504_stabB.txt`);
stabilizers of the dim-2 killer reps: 5760 (A, \(=120960/21\)) and 1152 (B, \(=56448/49\)). Superspaces of the 4-dim base \(K_1\oplus K_2\) (10,795)
reduced under \(\mathrm{Stab}(K_1)\times\mathrm{Stab}(K_2)\) (and the swap when \(T_1=T_2\)), 30 random generators per side (fewer generators can only split orbits).
- **A+A** (`r504_orbits22.txt`, `r504_run22.txt`): 8 orbit reps; 3 split (covered), 2 FO-excluded, 2 SO-excluded, 1 with 48 SO-passing \(\pi\): all UNSAT
  at \(10^6\) conflicts. This replaces the slow round-503 run (its 5 budget-outs lie in that orbit and are now settled).
- **A+B** (`r504_AB22.txt`): 26 reps; 9 split, 7 FO, 8 SO, 2 with 64 and 192 SO-passing \(\pi\): all UNSAT. (B+A (2,2) is the same by the swap.)
- **B+B** (`r504_BB22.txt`): 32 reps; 12 processed (all excluded: FO, SO, or 128 SAT calls UNSAT); 20 remaining.
So 2+2 case (i) is finished except B+B (2,2) (20 reps). Remaining after that: graph shapes (c \(\ge3\)) and forms of rank \(\le5\).

## Round 505: B+B (2,2) continued

`r504_pair22.py` now skips processed reps, splits work by index (PART) and takes a SAT budget (BUDGET). Results (`r505_BB22.txt`, budget
\(10^5\)): of the 20 remaining reps, 14 settled (split, SO-excluded, or all SO-passing \(\pi\) UNSAT); open: rep `[4,8,49,256,706,3136]` with 8 of 192 \(\pi\)
over budget, rep `[2,4,49,256,1033,2121]` with 32 of 192 over budget, rep `[2,4,49,256,1096,2056]` (576 SO-passing \(\pi\)) still running, and the
remaining reps of index class 0 mod 4 behind it. No SAT anywhere.

## Round 506: 2+2 case (i) finished (B+B (2,2))

Driver `r506_one.py` (one representative, per-\(\pi\) log, orientation 0 or swapped). The 7 open B+B (2,2) reps (`r506_BB22_reps.json` indices 12,
14, 16, 20, 24, 25, 28; `r506_summary.txt`, logs `r506_rep*_o*.log*`): reps 16, 28 excluded by SO; rep 20 192/192 UNSAT; rep 24 1728/1728
UNSAT; reps 12, 14, 25 in the swapped orientation 576/576, 192/192, 192/192 UNSAT (the budget-outs of round 505 disappear after the swap).
All at \(10^5\) conflicts, no budget-outs.

**Case (i) of 2+2 is complete [comp]:** for \((T_1,T_2)\in\{(A,A),(A,B),(B,B)\}\), no 3-pair decomposition of \(T_1\oplus T_2\) has six independent forms
spanning a non-split killer with zero reductions (superspaces of split killers of dims (2,2), (2,3), (3,2)). Together with rounds 492-495
(split killers), every rank-6 decomposition on a killer that contains a split killer of dim \(\ge4\) is excluded. Remaining for 2+2: (ii) graph
shapes with nonzero reductions (\(c\ge3\), incl. diagonal graphs), (iii) forms of rank \(\le5\).

## Round 507: 2+2 case (ii) (graph shapes): classification of possible shapes; diagonal killers excluded

**Which graph shapes can occur.** By Lemma SPLIT a killer \(K\) of \(T_1\oplus T_2\) with \(a=\dim K\cap V_1\), \(b=\dim K\cap V_2\), \(c=6-a-b\ge3\) and nonzero
reductions needs \(T_1\bmod (K\cap V_1)\) and \(T_2\bmod (K\cap V_2)\) to be one cubic in at most \(c\) essential variables. Let the deficiency of \(P\subseteq V\),
\(\dim P=p\), be \(\delta(P)=(6-p)-\mathrm{ess}(T\bmod P)\). The condition is \(\delta_1(P_1)\ge b\), \(\delta_2(P_2)\ge a\). Exhaustive table (`r507_deficiency.txt`):

| T | p=0 | p=1 | p=2 | p=3 |
|---|---|---|---|---|
| A | {0:1} | {0:63} | {1:630, 4:21 (killers)} | {0:720, 3:675 (killers)} |
| B | {0:1} | {0:49, 2:14} | {1:602, 4:49 (killers)} | {0:688, 3:707 (killers)} |

Excluding zero reductions (case (i)), the only shapes with \(a+b\le3\) are: \((0,0)\), \(c=6\), diagonal graphs, for \(T_1\cong T_2\) (A+A, B+B);
\((1,1)\), \(c=4\), only B+B with \(P_1,P_2\) among the 14 forms of deficiency 2; \((2,1)\)/\((1,2)\), \(c=3\), with the dim-1 side in B (14 forms) and the dim-2
side any non-killer plane of A or B (A+B, B+B).

**Diagonal killers** (`r507_diag.py`, `r507_diag.txt`): for \(T_1=T_2=T\) all diagonal killers form one orbit under \(\mathrm{Stab}(T)^2\)
(\(\theta\mapsto g_2\theta g_1^{-1}\)), represented by \(\langle x_i+y_i\rangle\). For both A+A and B+B FO has 64 solutions, none of full rank: **excluded by FO**.

**Structure for the remaining shapes.** In each remaining shape the reduced cubics have exactly 3 essential variables, so \(\bar T_1=e_1e_2e_3\),
\(\bar T_2=f_1f_2f_3\). Since \(\mathrm{ideal}(\bar K)\cap\Lambda(F)=\mathrm{ideal}_{\Lambda(F)}(\bar K\cap F)\) for \(F=\langle e,f\rangle\), \(\bar K\) is a killer iff \(\bar K\cap F\) kills
\(e_1e_2e_3+f_1f_2f_3\) in \(\Lambda(F)\); with trivial side intersections this means \(\bar K\cap F\) contains a graph \(G_\theta\), \(\theta\in GL_3\) (all 168 work, since a product of
three independent forms is \(\det\cdot\) the product). So \(\bar K=G_\theta+\) (\(c-3\) further vectors). Enumeration with stabilizer reduction is next.

## Round 508: 2+2 case (ii) complete (graph killers with nonzero reductions)

`r508_graphs.py`: subspaces of deficiency \(\ge1\) (`r508_reps.txt`): A, dim 1: none; A, dim 2: 630 (1 orbit); B, dim 1: 14 (1 orbit); B, dim 2: 602
(3 orbits). For each orbit-rep pair \((P_1,P_2)\) all killers \(K=P_1+P_2'+G_\theta\) (\(+w\) when \(c=4\)) were generated from the essential bases of the reduced cubics,
over all 168 \(\theta\) and all extra vectors \(w\), and each was checked to be a 6-dim killer with \(K\cap V_1=P_1\), \(K\cap V_2=P_2\). Results (`r508_run.txt`):

| pair, shape | killers | FO excl. | SO excl. | SAT calls |
|---|---|---|---|---|
| A+B (2,1) | 168 | 168 | 0 | 0 |
| B+B (2,1), 3 reps of \(P_1\) | 168 + 168 + 168 | 168, 0, 0 | 0, 168, 168 | 0 |
| B+B (1,1) | 12,096 | 10,584 | 1,512 | 0 |

A+B (1,2) is impossible (A has no dim-1 subspace of deficiency 2); (1,2) for B+B is the swap of (2,1); diagonal killers were excluded in round 507.
**Case (ii) is complete and needed no SAT solver.**

**State of 2+2 for A, B:** every 3-pair decomposition whose six forms are linearly independent is excluded (split killers, rounds 492-495;
case (i), rounds 500-506; case (ii), rounds 507-508) [comp]. Remaining: case (iii), decompositions whose forms span dimension \(\le5\).

## Round 509: 2+2 case (iii), forms of rank 4: excluded

Killers of dim 4 of \(T_1\oplus T_2\) are exactly the split ones \(K_1\oplus K_2'\) with \(\dim K_i=2\) (SPLIT and the deficiency table: a graph part needs
\(c\ge3\) with \(a+b\le1\), impossible). One orbit rep per pair. Slot maps of rank 4 up to \(Sp(6)\): kernel \(N\) of dim 2, isotropic or symplectic.
- **Isotropic** \(N=\langle e_1,e_2\rangle\): slots \(l_1=l_2=0\); up to \(\mathrm{Stab}(N)\) one choice per plane \(Q_2=\langle l_3,m_3\rangle\subset K\) (35). With independent forms (FO):
  \(C_{m_1}b_1+C_{m_2}b_2+C_{l_3}C_{m_3}\equiv0\) mod \((K)\), linear in the free quadrics \(b_1,b_2\). Result (`r509_rank4.txt`): 35/35 excluded for A+A, A+B, B+B.
- **Symplectic** \(N=\langle e_1,f_1\rangle\): pair 1 formless; one choice per nondegenerate alternating form on \(K\) (28). Then (S) mod \((K)\) says
  \(W=C_{l_2}C_{m_2}+C_{l_3}C_{m_3}\) is a product \(A_1B_1\) of two quadrics in the 8 complement variables; decided by a small exact SAT (`r509_symp.py`):
  for all three pairs, 28/28 \(W\) are nonzero and **not** products: excluded. (Plain fixed-form SAT on the full 12-variable problem gave
  only budget-outs, `r509_rank4.txt`; the reduction made it decidable.)
Controls (`r509_control.txt`): planted rank-4 decompositions of both types: 5/5 recognised (W a product; isotropic test not excluding).
**Rank 4 is excluded for A+A, A+B, B+B.** Remaining: rank 5.

## Round 510: BUG found (integer sum instead of XOR) and all affected results re-run

While building the rank-5 test I found that several helpers formed linear combinations of forms with Python `sum(...)` (integer addition)
instead of XOR. Affected: `r488.forms_for_rank` (rank \(\le3\) slot normal forms, used by r488 decide, r498 FO3, r499 SO3 since round 488),
`r508_graphs.killers` (combinations of the essential basis), `r509_rank4` (planes, symplectic bases). Unaffected: everything that combined
disjoint unit vectors (`sum(1 << i ...)`), all rank-4/rank-6 killer enumerations and FO/SO on them, the orbit computations. Fixed with an
explicit `xorsum`. Re-runs with the corrected code:

| result | before | after fix (`r510_rerun_*.txt`) |
|---|---|---|
| R088 orbit 166656, rank-3 slots | FO3 377, 52 left for SAT | **FO3 excludes all 441** |
| R088 orbit 357120 (R090), rank-3 | FO3 1029 | FO3 1029 (unchanged) |
| R089 classes 3, 6, 9, 10, rank-3 | all FO3 | all FO3 (unchanged) |
| R089 class 7, rank-3 | FO3 63 + SO3 84 | same; rank-4 still 119 SO survivors settled by the round-496 SAT (rank-4 path not affected) |
| 2+2 graph killers (r508) | all FO/SO | identical counts |
| 2+2 rank 4 (r509) | all excluded | all excluded (35/35 isotropic, 28/28 symplectic not products) |

So no conclusion changes; R088 now needs SAT only for R089 class 7's 119 rank-4 killers (and the \(s\le1\) plain-SAT rows), and R090 stands
solver-free. The rank-\(\le3\) SAT runs of rounds 489-496 (fixed_v on wrong slot vectors) are superseded by the linear exclusions above.
Rank-5 test (`r510_rank5.py`) written; its control and the runs are next.

## Round 511: rank 5: SO5 test; A+A finished

Rank-5 killers (`r510_rank5.py`): 259 for A+A, 429 for B+B (split (2,3)/(3,2) reps, superspaces of the (2,2) base by one vector, and for B+B the
(1,1)+\(G_\theta\) graph killers). FO5 alone leaves some (hyperplane, \(\pi\)) pairs whose fixed-form SAT exceeds \(10^5\) conflicts (pair 1 has a free \(B_1\)).
New `r511_so5.py`: second-order test in symplectic coordinates (\(z_0=m_1\), pairs \((z_1,z_2),(z_3,z_4)\)): degree 0 \(C_0b_0+C_1C_2+C_3C_4=0\) (affine in \(b_0\));
(L) degree 2; (S) degree 1 \(C_0\beta_l+n_{0l}b_0+C_1n_{2l}+C_2n_{1l}+C_3n_{4l}+C_4n_{3l}=0\), linear for each \(b_0\).
Control (`r511_so5_control.txt`): on planted rank-5 data SO5 excluded 0 of 1008 FO5 survivors (no false exclusions observed; the run did not
isolate the true (P, \(\pi\)) with a SAT certificate, so this control is weaker than earlier ones).
**A+A rank 5** (`r511_AA5_part1.txt`, `part2`): all 259 killers excluded: 1913 hyperplane choices by FO5, 1152 (P, \(\pi\)) by SO5, **no SAT call**.
B+B: about 110 of 429 killers processed, all excluded by FO5/SO5 so far. A+B not started.

## Round 512: rank 5 finished; R091 (2+2 additivity for A, B)

- B+B rank 5 (`r511_BB5_part*.txt`, `r512_BB5_*.txt`): all 429 killers, indices checked complete; FO5 3208 hyperplane choices, SO5 the rest; **no SAT call**.
- A+B rank 5 (`r512_AB5_*.txt`): all 260 killers excluded by FO5/SO5, no SAT call.
- SO5 control strengthened (`r512_so5_control.txt`): on a planted instance the SAT-certified \((P,\pi)\) (budget \(10^6\)) passes SO5, as do all 12 FO5
  solutions on the true hyperplane.

No killer of \(T_1\oplus T_2\) has dimension \(\le3\) (split needs \(a,b\ge\lambda=2\); a graph part needs \(c\ge3\) with \(a=b=0\) and \(\mathrm{ess}\le3\), impossible). With rank 4
(r509), rank 5 (r510-r512) and rank 6 (r492-r508) excluded, **\(s(T_1\oplus T_2)=4\) for all \(T_1,T_2\in\{A,B\}\): R091** [comp]. This is the first instance in this
project of additivity with both summands of strength \(\ge2\) beyond \(\det_3\oplus\det_3'\), and it covers all pairs of strength-2 cubics in 6 variables
(the only strength-2 orbits by R088).

## Round 513: write-up of R088-R091

`papers/additivity_small_cases.tex` (3 pages): setting, tools (SPLIT with the non-split remark, FO, second-order tests, slot normal forms,
fixed-form SAT), statements R088-R091 with proof outlines, the three implementation errors and controls, scope. Direction decision: the
next step is to look for a general sufficient condition behind the FO/SO exclusions (round 514), since a case-by-case extension to
8 variables grows quickly (31 orbits).

## Round 514: does a forced-quadric-independence (FQI) hypothesis explain the exclusions? No, not for small n

Archive Lemma FO-SPLIT: on a split killer \(K_1\oplus K_2\) with forced quadrics linearly independent modulo \((K_i)\) on both sides, every FO solution
\(\pi\) is block diagonal, which would reduce additivity to statements about each side. Statistics (`r514_forced.py`, `r514_forced.txt`; rank of the
forced-quadric family of each killer, FQI = full rank):

| T (s) | dim 2 | dim 3 | dim 4 | dim 5 |
|---|---|---|---|---|
| xuv (1) | rank 0 (7) | rank 0 (1) | | |
| A (2) | rank 2 (21) FQI | rank 2: 315, rank 3: 360 | rank 0: 21, rank 1: 630 | rank 0: 63 |
| B (2) | rank 2 (49) FQI | rank 1: 98, 2: 441, 3: 168 | rank 0: 49, rank 1: 602 | rank 0: 63 |
| det_3 (2) | | rank 3 (14) FQI | (not finished) | |

**Observation (elementary).** For a killer of dim \(d\) of a cubic in \(n\) variables the forced quadrics lie in \(\Lambda^2\) of an \((n-d)\)-dimensional
space, so FQI is impossible unless \(\binom{n-d}{2}\ge d\). For the decompositions that matter (\(d=2s\)) and \(n=6\), \(s=2\): \(\binom22=1<4\). Hence an FQI
hypothesis on the killers of dimension \(2s(T)\) can never hold for A, B (nor for any cubic with \(n<2s+2+\) about \(2\sqrt s\)), and the exclusions in
R091 genuinely needed the mixed and second-order analysis. The FO-SPLIT route to a general additivity lemma is therefore limited to
"sparse" cubics with \(n\) large compared with \(s\). Recorded as F032.

## Round 515: FQI in a "sparse" planted family: still fails on most killers

`r515_sparse.py` (`r515_sparse.txt`): planted \(T=l_1cd+m_1ab+l_2bd+m_2ac\) (pairs \((al_1+ab)(am_1+cd)\), \((al_2+ac)(am_2+bd)\), (S) holds since
\(ab\cdot cd=ac\cdot bd\)) with random forms in \(n=10,12\) variables; 1 pair is UNSAT in all 6 trials (\(s=2\)). The planted killer is FQI (rank 4/4) every time,
but of the 4-dim killers sampled inside the span of the eight forms only about 40 percent are FQI (75-99 of 212-255). The construction is
degenerate (\(T\) has at most 8 essential variables, whatever \(n\) is), and a structured \(s\) needs few essential variables, so the condition of round 514
bites again. Conclusion: an FQI-for-all-killers hypothesis is not a viable route to a general additivity lemma (F032 extended).

Direction decision: stop the search for a general FO-based lemma; next rounds return to concrete extensions with the working pipeline
(e.g. ADD-K2 and 2+2 for the 7-variable strength-2 classes of R089, where FO/SO were already strong), unless a better idea appears.

## Round 516: 2+2 with a 7-variable summand, split rank-6 layer (first data)

`r516_split13.py`: \(T_1\) = R089 class \(c\) (7 variables, \(s=2\)), \(T_2\in\{A,B\}\) (6 variables), 13 variables. All killers of \(T_1\) of dims 2-4 (no stabilizer
reduction on the 7-variable side), orbit reps on the A/B side; FO (null space, full rank) and SO (`r498_linear.so_test_gen`, d = 6).

| pair | killers of \(T_1\) (dim 2/3/4) | shape (3,3) | shape (4,2) | shape (2,4) |
|---|---|---|---|---|
| class 9 + A (`r516_split13_c9.txt`) | 0 / 651 / 5859 | 1302: FO 651, SO 651, 0 left | 5859: FO 4032, SO 1827, 0 left | none (\(\lambda=3\)) |
| class 10 + A (`r516_split13_c10A.txt`) | 1 / 531 / 5795 | 1062: FO 516, SO 546, 0 left | 5795: FO 4800, SO 960, **35 left** (6720 \(\pi\)) | 2: **2 left** (1152 \(\pi\)) |
| class 9 + B | | did not finish in 9.5 min | | |

Class 9 + A: every split rank-6 killer excluded by FO/SO alone. Class 10 + A: 37 split killers need the fixed-form SAT step. Other layers
(non-split, graph, rank 4/5) and the other pairs not yet run. Direction note: this extends R091 toward \(\le7\) variables; its P-vs-NP value is
the same as R091 (evidence for additivity), so it will be pursued only while it stays cheap.

## Round 517: direction review (proofs/ADDITIVITY_VALUE_CLAUDE.md)

Additivity on direct sums does not amplify the t vs t+1 gap (ratio unchanged under disjoint copies), and full-strength hardness needs a
restriction-robustness statement (R084/R085), not additivity, since the R007/R082 instances are not direct sums. Decision: stop the
small-case additivity line (R088-R091 stand as evidence); next rounds work on G1 via R085 (robustness of the R082 instances under
codimension-a restrictions), starting with small computational tests on actual gadgets.

## Round 518: G1 (full strength): precise target, exact-solver infrastructure, feasibility

**Target (from rounds 474-475).** Full-strength hardness of the R082 instances \(\Leftarrow\) relative robustness: for a NO instance and every
\(X'\subseteq X\) of codimension \(a'\), \(\rho_{U|_{X'}}(Q_*|_{X'})\ge 2s+1-2(a'-\delta)\), \(\delta\) = number of generators of \(U\) killed by the restriction
("each restricting form either kills a generator or lowers the relative rank by at most 2"). The exterior (characteristic 2) analogue for
R007/R086 is the same statement with \(\Lambda^4\).

**Infrastructure** (`r518_ext_full.py`): exact \(S_{2,2}\) and full exterior strength (\(\sum l_iC_i+\sum A_jB_j\)) of \(Q\in\Lambda^4\mathbb F_2^n\) by SAT, every model
re-expanded. Calibration (`r518_calib.txt`): \(e_{0123}\): 1/1; \(e_{0123}+e_{4567}\): 2/2; \(e_{01}(e_{23}+e_{45})\): 1/1. Numerical check of R084 in the exterior
setting (`r518_r084check.txt`): 6 random forms in 6-7 variables (all of strength 1) and one in 8 variables (\(S_{2,2}=\) full \(=2\), restriction formula 2): consistent.

**Feasibility.** One exact value in 8 variables took about 4 minutes; the smallest R082/R007 instances have dozens of variables. A direct
computational test of robustness on actual instances is therefore out of reach with this solver. Recorded as F033 (method limit).
Next: attack relative robustness by hand on the thick-gadget design of round 476, isolating the single step (guard step 4 of R081) where
restrictions can identify outputs with guards, and test that step alone on a one-block model small enough for the solver.

## Round 519: G1 hand analysis: the obstacle is global, not per block; direction change

Re-reading R081 step 4 and round 476 (F028): every step of R081 (guard table, ideal criterion, Boolean blocks, rank-one reading) is
local to one block in the original coordinates. A single restricting linear form may involve variables of all \(s\) blocks; to run block-local
arguments one must pass to a product of per-block subspaces, which costs up to one codimension per block (\(s\) in total) against a budget of 1.
A one-block robustness lemma (the task of this round) would therefore not suffice: even a perfect per-block statement leaves the factor
\(s\) loss. What is needed is a block-free formulation of steps 3-5 (for example, a second forcing layer that turns the guard conditions into rank
conditions on one high-rank space whose rank loss under restriction is \(\le2\) per form globally). I do not see such a formulation now.
A one-block model also exceeds the solver limit (12 variables > 8, F033).

Literature re-check (web search, round 519): the closest work remains Brand-Kaski-Wang, arXiv:2607.02241 / ESA 2026: NP-hardness of
slice strength \(S_{d-1,1}\) (\(d\ge3\)) and two-slice strength \(S_{d-2,1,1}\) (\(d\ge4\)) for multilinear polynomials over fields of characteristic zero.
No result on full strength or on positive characteristic was found.

**Decision.** Pause G1. New direction with a concrete, plausibly reachable target: extend Brand-Kaski-Wang's NP-hardness of slice
strength to finite fields (positive characteristic), where their characteristic-zero assumption must be removed or circumvented. Next round:
read their proof of Theorem 4 and locate every use of characteristic 0.

## Auditor revision (2026-12-05, second AI audit, rounds 463 to 473)

See [audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md](../audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md).
Second AI audit of R077 to R083: no gap found (R083 and the general-field forms of R077 to R080 conditional
on the cited matrix-space theorem of round 471). No statement changed. Reading notes:

1. R079, reverse: the hypothesis gives a lift of rank \(\rho'\le\rho\); run the argument at \(\rho'\) (\(\Theta\) is
   nondecreasing). \(D\) is the support \(\operatorname{im}K^\sharp\) of \(K\), which may be smaller than \(\operatorname{span}\beta(e_j)\); only
   \(\operatorname{im}K^\sharp\) is used.
2. R078 can be sharpened to \(a\,f(a)\) (for \(u=v\) the right side is \(\sum_j(\partial_u\Phi_j)^2\), of rank \(\le a\)); likewise
   the \(M\)-part of R079. Not needed.
3. R082: "strength exactly \(t\) on YES instances" needs \(\operatorname{str}\ge s+k\), not written out: \(\operatorname{str}\le s+k-1\) gives
   \(\rho\le2s+2k-2\), hence by R079 \(\rho_{U'}(Q_*)\le2s-2\), contradicting \(\rho_{U'}(Q_*)\ge2s\) (projection to the anchor
   and R080).
4. R081: over a field the Boolean blocks are redundant (\(\alpha\beta\gamma=0\) already makes one literal of the clause
   Boolean and true); they are harmless.
5. Steps 4 and 5 of R081, the ideal criterion and the forward direction were re-checked by an independent
   program (audits/scripts/audit_r081_guards.py); the reverse argument of R079 was executed on planted lifts
   (audits/scripts/audit_r079_planted.py).

### Auditor revision, rounds 474 to 486 (2026-12-05)

Second AI audit of R084 to R087: no gap found (R086, R087 conditional on R004, R006, R007 and the cited
matrix-space theorem, as stated). No statement changed. Reading notes:

6. R086, R087: with the disjoint-block anchor \(\dim Z=4s\ell=O(s^2)\), so \(k=\dim U=O(s^2)\) and the budget \(t=k+s\)
   is quadratic in \(m\); the bound \(t\le86m\) of R007 belongs to the field-multiplication anchor only. NP-completeness
   is unaffected.
7. R087: the counts of R004 over \(\mathbb F_q\) were redone: \((q^u-1)q^{n-4r-2}<q^{n-2r-2}\), \((q^r-1)q^{n-4r-2}<q^{n-1}\), and the
   good set has more than \(q^n-q^{n-1}\ge q^{n-1}\) elements.
8. Round 484: the parenthetical reason for "strength \(t\) implies bias \(\ge q^{-O(t)}\)" (vanishing on the common zero
   set of the factors) is not a proof; the standard argument goes through the associated multilinear form
   (analytic rank at most partition rank) and needs characteristic larger than 4. Nothing depends on this remark.

## Auditor revision (2026-12-05, run 53): rounds 487 to 499

Second AI audit of lines 463 to 678; details in `audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md` (slice 4). No
statement changed. Notes:

1. Round 488, "rank 3: 7 slot choices per killer": the invariant is indeed the plane \(\langle l_2,m_2\rangle\) (7 planes), but
   `forms_for_rank` lists every independent pair, 21 per killer; the counts 1029 and 441 of rounds 498 and 510 are per pair.
2. Round 498 table and round 499, orbit 166656 ("377 / 52", "52 remaining slots"): superseded by round 510 (FO3 excludes
   all 441). The archived `r496_recheck.txt`, `r498_linear.txt`, `r499_linear.txt` still contain the old figures. Before
   round 510 the rank-3 SAT calls of rounds 489 to 496 used slot forms that were not always in \(K\); the rank-3 path
   rests on the corrected FO3 / SO3 runs only.
3. Hand proof of the rank-3 exclusion (auditor). Let \(K_1=\langle k_1,k_2\rangle\) be a killer of \(T\) with forced quadrics
   \(c_1,c_2\) (in the four variables \(w\) complementary to \(K_1\)), \(K'=K_1+\langle x\rangle\), slots \((0,m_1,l_2,m_2)\). The forced
   quadrics of \(S=T+xuv\) in the basis \(k_1,k_2,x\) are \(c_1,c_2,uv\). The FO3 condition
   \(C_{l_2}C_{m_2}\in C_{m_1}\Lambda^2\) depends only on the plane \(P=\langle l_2,m_2\rangle\). If \(x\in P\), then \(C_{m_1}\in\langle c_1,c_2\rangle\) is nonzero, say \(c_1\) after a
   change of basis of \(K_1\), and the condition reads \(c_2\,uv\in c_1\Lambda^2\); comparing \(uv\)-components gives \(c_2\in\langle c_1\rangle\), so
   \(T\in(k)\) for one form \(k\), impossible when \(\lambda(T)=2\): excluded. If \(x\notin P\), then \(C_{m_1}=uv+c\) with \(c\in\langle c_1,c_2\rangle\) and the
   other two quadrics span \(\langle c_1,c_2\rangle\) modulo \(C_{m_1}\); writing \(q=q_{ww}+uq_u+vq_v+\epsilon uv\), the equation \((uv+c)q=c_1c_2\) gives
   \(q_{ww}=\epsilon c\) and then \(c_1c_2=c\,q_{ww}=\epsilon c^2=0\). So the slot is excluded exactly when \(c_1c_2\ne0\).
   Consequently: all 21 slot choices are excluded when \(c_1c_2\neq0\) (orbits 166656 and 357120: true for all 21 resp. 49
   killers, checked by `audits/scripts/audit_r490_strength2.py`), and 9 of 21 when \(c_1c_2=0\) (class 7 of R089: 63 of 147).
4. The killer lists of the corrected procedure were compared with a brute-force enumeration of all killers of dimension
   at most 4 for the seven \(s=2\) cases of R088 and R089 (`audits/scripts/audit_r488_killers.py`): nothing is missing.

## Auditor revision (2026-12-05, run 54): rounds 500 to 519

Second AI audit of lines 680 to 942; details in `audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md` (slice 5). No
statement changed, no gap found in the hand arguments. Notes:

1. The case list for killers of \(T_1\oplus T_2\) is complete: the quotient by \(K\) is \(W_1\) and \(W_2\) glued along a space
   \(C\) of dimension \(c\), and \(\Lambda^3W_1\cap\Lambda^3W_2=\Lambda^3C\); so both reductions are zero, or they are one nonzero cubic
   of \(\Lambda^3C\) (\(c\ge3\)). The table of round 507 and the shape list were reproduced exactly.
2. Reproduced without SAT by an independent program (`audits/scripts/audit_r500_r512_twoplustwo.py`): diagonal
   killers (FO); B+B shape (1,1): 12,096 killers, FO 10,584, SO 1,512; shapes (2,1) on random planes (not only orbit
   representatives); rank 4 with isotropic kernel for all pairs of 2-dim killers.
3. Rank 4 with symplectic kernel can be decided without SAT: if \(W=A_1B_1\) then \(A_1W=0\), a linear condition on
   \(A_1\); enumerate that annihilator. Done where its dimension is at most 10 (always "not a product"); the cases of
   dimension 12 and 16 were not finished by the audit.
4. Not reproduced by any audit: the fixed-form SAT runs of rounds 494 to 506 (split killers and case (i)) and the
   rank-5 tests FO5 / SO5 of rounds 510 to 512. R091 rests on them.

## Auditor revision (2026-12-20, run 313, pass 2): rounds 500 to 519

Second AI audit, pass 2 of lines 680 to 942; details in `audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md`
(Pass 2, slice 5). No statement changed, no gap found. Notes:

1. Rank 5 (rounds 510 to 512) is now reproduced by an independent program
   (`audits/scripts/audit_r511_rank5_pass2.py`, basis-free form of FO5 / SO5, no symplectic gauge, own killer
   lists): no (hyperplane, \(\pi\)) class survives for A+A (259 killers), A+B (260), B+B (429).
2. Record keeping (MINOR). The figures of round 511 "1913 hyperplane choices by FO5, 1152 (P, \(\pi\)) by SO5" for A+A
   and of round 512 "FO5 3208 hyperplane choices" for B+B are the summary lines of one partial run each
   (`r511_AA5_part2.txt`, `r512_BB5_q*.txt`). The totals over all killers, obtained by adding the per-killer lines of
   the archived outputs and reproduced exactly by the audit program, are:
   A+A 7261 hyperplanes / 3072 classes by SO5; A+B 6160 / 9168; B+B 10699 / 13536. The conclusion is unchanged.
3. Rank 4 with symplectic kernel (round 509; note 3 of the revision of run 54) is now finished without SAT for all
   pairs of 2-dimensional killers and all 28 forms, including annihilator dimensions 12 and 16
   (`audits/scripts/audit_r509_symp_pass2.py` with a C enumerator): \(W\) is never zero and never a product.
4. Still not reproduced by any audit: the fixed-form SAT runs of rounds 494 to 506 (split rank-6 killers and
   case (i)). R091 rests on them; ranks 4 and 5 and case (ii) do not.
