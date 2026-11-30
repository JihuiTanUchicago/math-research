# The probe gadget: a reconstruction of R006 with proof (R029)

Written in round 322 of the Claude session, without the original proof of
R006. The registry row R006 leaves "the two residual objects" undefined;
they are defined here from the algebra, so agreement with the original
cannot be confirmed. Field \(\mathbb F_2\). Uses only the contraction lemma
(R001, [BASIC_IDENTITIES.md](BASIC_IDENTITIES.md)).

## Setting and definitions

\(V=X\oplus Y\). Given \(Q_X\in\Lambda^4X\), elements
\(A_1,\dots,A_k\in\Lambda^2X\) (arbitrary), and linearly independent
\(B_1,\dots,B_k\in\Lambda^2Y\) ("probes"), with \(k=2s+r\). Let
\(\mathfrak B\) be the span of the probes and assume every nonzero element
of \(\mathfrak B\) has rank greater than \(R\).
\[
\widehat Q=Q_X+\sum_{i=1}^kA_iB_i+\sum_{j=1}^sB_{2j-1}B_{2j}.
\]
Define

- \(Q_{\rm res}=Q_X+\sum_{j=1}^sA_{2j-1}A_{2j}\in\Lambda^4X\);
- \(U_{\rm rad}=\langle A_i:i>2s\rangle\subseteq\Lambda^2X\),
  \(r_0=\dim U_{\rm rad}\le r\);
- \(\sigma_{\rm mod}(Q_{\rm res})=\min\{\sigma(Q_{\rm res}+\sum_{i>2s}A_iC_i):
  C_i\in\Lambda^2X\}\).

## Theorem (R029)

1. Always: \(\sigma(\widehat Q)\le s+r_0+\sigma_{\rm mod}(Q_{\rm res})\).
2. If \(R\ge8(\sigma(\widehat Q)+s+r)^2\), equality holds.
3. Consequently, if \(R\ge8(t+s+r)^2\):
   \(\sigma(\widehat Q)\le t\iff\sigma_{\rm mod}(Q_{\rm res})\le t-s-r_0\).

When the \(A_i\), \(i>2s\), are independent, \(r_0=r\) and item 3 is the
statement of R006.

## Proof of 1

Put \(m_{2j-1}=A_{2j}+B_{2j-1}\), \(m_{2j}=A_{2j-1}+B_{2j}\) for
\(j\le s\). Then
\(m_{2j-1}m_{2j}=A_{2j}A_{2j-1}+A_{2j}B_{2j}+B_{2j-1}A_{2j-1}+B_{2j-1}B_{2j}\),
so
\[
\widehat Q=Q_{\rm res}+\sum_{j\le s}m_{2j-1}m_{2j}+\sum_{i>2s}A_iB_i .
\tag{1}
\]
For any \(C_i\in\Lambda^2X\),
\(\widehat Q=(Q_{\rm res}+\sum_{i>2s}A_iC_i)+\sum_jm_{2j-1}m_{2j}
+\sum_{i>2s}A_i(B_i+C_i)\). Writing the \(A_i\) in a basis
\(a_1,\dots,a_{r_0}\) of \(U_{\rm rad}\), the last sum is a sum of \(r_0\)
products. ∎

## Proof of 2

Let \(t'=\sigma(\widehat Q)\) and \(H'\) a lift of \(\widehat Q\) of rank
\(2t'\). Let
\[
H_0=\sum_{j\le s}m_{2j-1}\wedge m_{2j}+\sum_{i>2s}A_i\wedge B_i,
\qquad T=H'+H_0 .
\]
By (1), \(\mu(H_0)=\widehat Q+Q_{\rm res}\), so \(\mu(T)=Q_{\rm res}\). Let
\(\varrho=\operatorname{rank}T\le2t'+2s+2r\) and \(S\) the support of \(T\).
Put \(m_i=B_i\) for \(i>2s\), \(M=\langle m_1,\dots,m_k\rangle\), and let
\(p:E\to\Lambda^2Y\) be the component of bidegree \((0,2)\), that is
\(p=\Lambda^2\) of the projection \(V\to Y\). Then
\(\operatorname{rank}p(F)\le\operatorname{rank}F\), \(p\) vanishes on
\(\Lambda^2X\), and \(p(m_i)=B_i\) for all \(i\); in particular
\(\dim M=k\).

**Step 1: \(\operatorname{rank}p(\sigma)\le2\varrho^2\) for every
\(\sigma\in S\).** Write \(T\) as a sum of \(\varrho/2\) wedge products. By
R001, for \(x,y\in V^*\):
\(\iota_y\iota_xQ_{\rm res}=T(x\wedge y)+\mathcal E\) with
\(\operatorname{rank}\mathcal E\le2\varrho\). The left side lies in
\(\Lambda^2X\) because \(Q_{\rm res}\in\Lambda^4X\). Hence
\(p(T(x\wedge y))=p(\mathcal E)\) has rank at most \(2\varrho\). \(S\) is
spanned by the \(T(x\wedge y)\), so it has a basis of \(\varrho\) such
elements, and \(p\) of any element of \(S\) has rank at most
\(\varrho\cdot2\varrho\).

**Step 2: \(Z\cap M=0\) for \(Z:=U_{\rm rad}+S\).** Let \(m=a+\sigma\) with
\(m\in M\), \(a\in U_{\rm rad}\), \(\sigma\in S\). Then
\(p(m)=p(\sigma)\in\mathfrak B\) has rank at most
\(2\varrho^2\le8(t'+s+r)^2\le R\), so \(p(m)=0\), and \(m=0\) since \(p\) is
injective on \(M\).

**Step 3: block form.** \(H'=T+\sum_jm_{2j-1}\wedge m_{2j}
+\sum_{i>2s}A_i\wedge m_i\) with \(T\in\Lambda^2S\subseteq\Lambda^2Z\) and
\(A_i\in Z\). Write \(A_i=\sum_lc_{il}a_l\) (\(i>2s\)); the matrix \(c\) has
rank \(r_0\), so the elements \(m'_l=\sum_ic_{il}m_i\) are independent and
\(\sum_{i>2s}A_i\wedge m_i=\sum_{l\le r_0}a_l\wedge m'_l\). Choose a
complement \(Z'\) of \(U_{\rm rad}\) in \(Z\). Since
\(\Lambda^2Z=\Lambda^2Z'\oplus(U_{\rm rad}\wedge Z)\), write
\(T=W_0+\sum_la_l\wedge d_l\) with \(W_0\in\Lambda^2Z'\), \(d_l\in Z\). Then
\[
H'=W_0+\sum_{l\le r_0}a_l\wedge(m'_l+d_l)+\sum_{j\le s}m_{2j-1}\wedge m_{2j}.
\]
The vectors \(a_l\), \(m'_l+d_l\) (\(l\le r_0\)), \(m_1,\dots,m_{2s}\) are
linearly independent and independent of \(Z'\): the \(a_l\) lie in \(Z\)
outside \(Z'\), and modulo \(Z\) the others are \(m'_l,m_1,\dots,m_{2s}\),
independent elements of \(M\), with \(Z\cap M=0\). Hence
\[
2t'=\operatorname{rank}H'=\operatorname{rank}W_0+2r_0+2s .
\]

**Step 4: a decomposition of \(Q_{\rm res}\) modulo \(U_{\rm rad}\).**
\(\mu(W_0)=\mu(T)+\sum_la_ld_l=Q_{\rm res}+\sum_la_ld_l\). Apply the algebra
map \(\rho\) induced by the projection \(V\to X\); it fixes
\(Q_{\rm res}\) and the \(a_l\), and \(\mu\) commutes with it:
\(\mu(\Lambda^2\rho\,W_0)=Q_{\rm res}+\sum_la_l\,\rho(d_l)\), where
\(\Lambda^2\rho\,W_0\) is the image of \(W_0\) under the induced map on
\(\Lambda^2E\), of rank at most \(\operatorname{rank}W_0\), and
\(\rho(d_l)\in\Lambda^2X\). As \(a_l\in U_{\rm rad}\),
\(\sum_la_l\rho(d_l)=\sum_{i>2s}A_iC_i\) for suitable
\(C_i\in\Lambda^2X\). Therefore
\(\sigma_{\rm mod}(Q_{\rm res})\le\tfrac12\operatorname{rank}W_0
=t'-s-r_0\). ∎

## Proof of 3

"\(\Leftarrow\)" is item 1. "\(\Rightarrow\)": if
\(t'=\sigma(\widehat Q)\le t\) then \(R\ge8(t'+s+r)^2\) and item 2 gives
\(\sigma_{\rm mod}(Q_{\rm res})=t'-s-r_0\le t-s-r_0\). ∎

## Remarks

1. With \(k=2s\), \(A_i=0\) this is additivity with a high-rank block
   (R028) with threshold \(8(t+s)^2\) and without the auxiliary lift used
   there.
2. Threshold: the registry reports
   \(4(t+s)q(2t+2s)+4t\,q(2t+k)=O(t^{3/2})\) for R006; the bound
   \(8(t+s+r)^2\) proved here is quadratic. A threshold of order
   \(t^{3/2}\) would need the low-rank-representative argument (R002,
   R003) in place of Step 1; not done.
3. Structure: under the threshold every minimal lift of \(\widehat Q\) has
   the block form of Step 3.
4. Probes with constant rank \(2\ell\) on all nonzero combinations are
   reported in R006 (\(B_i=\sum_ju_jv_{j+i}\)); that construction is not
   examined here.

## Probes (added in round 323)

**Lemma (constant-rank probes).** Let \(\ell,k\ge1\) and let
\(u_1,\dots,u_\ell,v_1,\dots,v_{\ell+k-1}\) be linearly independent vectors
of \(Y\). Put \(B_i=\sum_{j=1}^{\ell}u_jv_{j+i-1}\) for \(i=1,\dots,k\).
Then every nonzero combination \(\sum_ic_iB_i\) has rank exactly \(2\ell\);
in particular the \(B_i\) are independent.

*Proof.* \(\sum_ic_iB_i=\sum_ju_jw_j\) with
\(w_j=\sum_ic_iv_{j+i-1}\). If \(i_0\) is the largest index with
\(c_{i_0}\ne0\), the vector \(w_j\) involves \(v_{j+i_0-1}\) and no \(v\)
of larger index, so \(w_1,\dots,w_\ell\) have distinct leading indices and
are independent; they are also independent of the \(u_j\). Thus
\(\sum_ju_jw_j\) is in normal form with \(\ell\) terms. ∎

**Consequence.** With \(\dim Y=2\ell+k-1\) and
\(\ell>4(t+s+r)^2\) the probe span has minimum rank
\(2\ell>8(t+s+r)^2\), so the theorem applies with a gadget of size
polynomial in \(t,s,r\). This is the probe family reported in R006.

Review status: written and checked by its author only. No numerical test
(the threshold exceeds any instance that can be enumerated).

## Auditor revision (2026-11-30, second AI audit)

No statement was changed. Record: [audits/AUDIT_PROBE_GADGET.md](../audits/AUDIT_PROBE_GADGET.md).
Second AI audit: no gap found. Ingredients tested numerically (identity (1), Step 1 for
\(\varrho=2\) where the bound \(2\varrho\) is attained, the rank formula of Step 3, the probe
lemma for \(\ell\le5\), \(k\le6\)); the theorem itself is beyond enumeration, as the author says.

Remark. \(\sum_{i>2s}A_i\wedge B_i=\sum_{l\le r_0}a_l\wedge m'_l\), so
\(\operatorname{rank}H_0\le2s+2r_0\) and the proof of item 2 works under the weaker hypothesis
\(R\ge8(\sigma(\widehat Q)+s+r_0)^2\). The stated theorem is unaffected.
