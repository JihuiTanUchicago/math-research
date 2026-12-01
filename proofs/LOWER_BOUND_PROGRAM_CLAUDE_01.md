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
