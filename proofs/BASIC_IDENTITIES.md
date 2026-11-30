# Two basic results with complete proofs (R001, and the first statement of R011)

Second-party proofs written in round 308 of the Claude session. Notation
and Lemmas 1 to 3 are those of
[DIVIDED_POWER_BOUND.md](DIVIDED_POWER_BOUND.md): \(E=\Lambda(V)\) over
\(\mathbb F_2\), commutative, with monomial basis \(m_S\); \(P^2=0\) for
every \(P\in E^+\) (expand the square; cross terms cancel in pairs and
\(m_S^2=0\)).

## Part A. Contractions and R001

**Definition.** For \(x\in V^*\) let \(\iota_x:E\to E\) be the linear map
with \(\iota_x(m_S)=\sum_{i\in S}x(z_i)\,m_{S\setminus\{i\}}\).

**Lemma A1 (Leibniz).** \(\iota_x(PQ)=\iota_x(P)\,Q+P\,\iota_x(Q)\) for all
\(P,Q\in E\).

*Proof.* By bilinearity it suffices to take \(P=m_S\), \(Q=m_T\).

- \(S\cap T=\emptyset\): \(m_Sm_T=m_{S\cup T}\) and
  \(\iota_x(m_{S\cup T})=\sum_{i\in S}x(z_i)m_{S\setminus i}m_T
  +\sum_{i\in T}x(z_i)m_Sm_{T\setminus i}\), which is the right side.
- \(S\cap T=\{k\}\): the left side is \(\iota_x(0)=0\). On the right,
  \(m_{S\setminus i}m_T\ne0\) only for \(i=k\), giving
  ~~\(x(z_k)m_{(S\cup T)\setminus k}\)~~ \(x(z_k)m_{S\cup T}\) [auditor
  correction 2026-11-30: \((S\setminus k)\cup T=S\cup T\) because
  \(k\in T\)]; the second sum gives the same term.
  The two cancel in characteristic two.
- \(|S\cap T|\ge2\): after removing one index a common index remains, so
  every term on the right vanishes, as does the left. ∎

For \(A\in\Lambda^2V\) the element \(\iota_y\iota_xA\) is a scalar, written
\(A(x,y)\), and \(\iota_xA\in V\). The rank of \(F\in\Lambda^2V\) is the
dimension of \(\{\iota_uF:u\in V^*\}\); it is subadditive, and for
\(l,l'\in V\) one has \(\iota_u(ll')=u(l)l'+u(l')l\), so
\(\operatorname{rank}(ll')\le2\).

**Theorem A2 (R001).** If \(Q=\sum_{i=1}^tA_iB_i\) with
\(A_i,B_i\in\Lambda^2V\) and \(x,y\in V^*\), then
\[
\iota_y\iota_xQ=\underbrace{\sum_i\bigl(A_i(x,y)B_i+B_i(x,y)A_i\bigr)}_{L}
+\underbrace{\sum_i\bigl(\iota_xA_i\,\iota_yB_i+\iota_yA_i\,\iota_xB_i\bigr)}_{E},
\qquad\operatorname{rank}E\le4t .
\]

*Proof.* Apply Lemma A1 twice:
\(\iota_y\iota_x(AB)=\iota_y(\iota_xA\cdot B+A\cdot\iota_xB)
=A(x,y)B+\iota_xA\,\iota_yB+\iota_yA\,\iota_xB+B(x,y)A\).
\(E\) is a sum of \(2t\) products of two linear forms, each of rank at
most 2. ∎

## Part B. \(\sigma(\gamma_2(A))=\lfloor\operatorname{rank}A/4\rfloor\)

**Lemma B1 (invariance).** Let \(g\) be the algebra automorphism of \(E\)
induced by a linear automorphism of \(V\), and \(E^{\ge2}\) the span of the
monomials of degree at least 2. Then \(\Gamma(gQ)=g\,\Gamma(Q)\) for
\(Q\in E^{\ge2}\). So the \(\gamma_j\) do not depend on the basis on
\(E^{\ge2}\), in particular on \(\Lambda^2V\) and \(\Lambda^4V\).

*Proof.* For a monomial \(m_S\) with \(|S|\ge2\), \(g(m_S)=l_1\cdots l_k\)
is a product of two elements of \(E^+\) (\(l_1\) and the rest), so
\(\Gamma(g\,m_S)=1+\tau\,g(m_S)=g(\Gamma(m_S))\) by Lemma 3. Both sides of
the claim are multiplicative in \(Q\) by Lemma 2, and \(g\) is a ring
homomorphism. ∎

Warning: on elements with a linear part the \(\gamma_j\) depend on the
basis (\(\gamma_2(z_1+z_2)=z_1z_2\), but \(\gamma_2\) of a basis vector is
0). Lemmas 1 to 3 hold in any fixed basis.

**Theorem B2.** Let \(A\in\Lambda^2V\) have rank \(2r\). Then
\(\sigma(\gamma_2(A))=\lfloor r/2\rfloor\).

*Proof.* Strength is invariant under automorphisms \(g\) as above, and so
is \(\gamma_2\) (Lemma B1). By the classification of alternating forms
(valid over every field) there is a basis containing
\(x_1,y_1,\dots,x_r,y_r\) with \(A=p_1+\dots+p_r\), \(p_i=x_iy_i\). The
\(p_i\) are pairwise disjoint monomials, so by definition
\(Q:=\gamma_2(A)=\sum_{i<j}p_ip_j\), a sum of distinct monomials.

*Lower bound.* A \(j\)-subset of pairwise disjoint monomials of \(Q\) is a
set of \(j\) disjoint index pairs. For a fixed \(2j\)-set \(I\) of indices
there are \((2j-1)!!\) ways to split it into pairs, an odd number, each
with product \(\prod_{i\in I}p_i\). Hence
\(\gamma_j(Q)=\sum_{|I|=2j}\prod_{i\in I}p_i\), a sum of distinct monomials,
nonzero exactly when \(2j\le r\). So \(h_\gamma(Q)=\lfloor r/2\rfloor\) and
\(\sigma(Q)\ge\lfloor r/2\rfloor\) by R010.

*Upper bound.* For \(R\in E^+\) whose monomials avoid \(x_1,y_1,x_2,y_2\),
Lemma 2 gives
\(\gamma_2(p_1+p_2+R)=p_1p_2+(p_1+p_2)R+\gamma_2(R)\), and
\((p_1+R)(p_2+R)=p_1p_2+(p_1+p_2)R+R^2\) with \(R^2=0\). Therefore
\[
\gamma_2(p_1+p_2+R)=(p_1+R)(p_2+R)+\gamma_2(R).
\]
With \(R=p_3+\dots+p_r\in\Lambda^2V\) and induction on \(r\) (the cases
\(r\le1\) have \(\gamma_2=0\)), \(Q\) is a sum of \(\lfloor r/2\rfloor\)
products of elements of \(\Lambda^2V\). ∎

## Scope

Proved here: R001 as stated; the first sentence of R011. Not covered: the
statements of R011 about elementary exterior sums \(S_j\) and slice-type
strengths, whose conventions are not fixed in the registry.

Review status: written and checked by its author only.

## Auditor revision (2026-11-30, second AI audit)

Changes made by the audit session, see
[audits/AUDIT_BASIC_IDENTITIES.md](../audits/AUDIT_BASIC_IDENTITIES.md).

1. Lemma A1, case \(S\cap T=\{k\}\): the surviving term was written
   \(x(z_k)m_{(S\cup T)\setminus k}\). It is \(x(z_k)m_{S\cup T}\), since
   \(m_{S\setminus k}m_T=m_{(S\setminus k)\cup T}\) and \(k\in T\). Both sums
   give this same term, so the cancellation and the lemma are unaffected.
   The original text is struck through in place.
2. Remark added (not used in this file, used implicitly by later files
   that contract in other bases): \(\iota_x\) does not depend on the basis
   \(z_i\). Indeed, by linearity \(\iota_x(l)=x(l)\) for \(l\in V\), and by
   Lemma A1 and induction
   \(\iota_x(l_1\cdots l_k)=\sum_ix(l_i)\prod_{j\ne i}l_j\) for all
   \(l_i\in V\); applied to the monomials of another basis this is the
   defining formula in that basis. Equivalently
   \(\iota_x\circ g=g\circ\iota_{x\circ g}\) for every automorphism \(g\)
   induced from \(V\). Hence the rank of a bivector, and the statement of
   Theorem A2, are basis independent.
