# Towards R004: reconstruction of the half-dimension lemma (partial)

Written in round 311 of the Claude session. The archive records that the
half-dimension lemma behind R004 and its proof are missing
([high_rank_uniqueness.tex](high_rank_uniqueness.tex)). This note proves
what could be reconstructed and states exactly what remains open.
Notation as in [KERNEL_SUPPORT_RANK.md](KERNEL_SUPPORT_RANK.md); field
\(\mathbb F_2\); \(n=\dim V\).

Throughout, \(T\in\ker\mu\) has rank \(2r>0\), support \(S\) (dimension
\(2r\)), \(T=\sum_{i\le r}A_i\wedge B_i\), \(\sum_iA_iB_i=0\). \(T\) induces
an isomorphism \(S^*\to S\) and a symplectic form \(\tau\) on \(S\).

## Lemma H1 (low-rank subspaces)

For \(x\in V^*\) let \(S_x=\{T(x\wedge y):y\in V^*\}\) and
\(K_x=\{C\in S:\iota_xC=0\}\). Then \(S_x\) is a linear subspace of \(S\),
every element of \(S_x\) has rank at most \(4r\), and
\(S_x=K_x^{\perp_\tau}\); in particular \(\dim S_x=2r-\dim K_x\).

*Proof.* \(T(x\wedge y)\) is linear in \(y\). By R001 with \(Q=0\),
\(T(x\wedge y)=L(x,y)=E(x,y)\) has rank at most \(4r\). The functional
\(x\wedge y\) restricted to \(S\) is \(C\mapsto y(\iota_xC)\); as \(y\)
varies these are exactly the functionals on \(S\) vanishing on \(K_x\).
Their images under \(S^*\to S\) form \(K_x^{\perp_\tau}\). ∎

## Lemma H2 (half-dimension lemma, strict version)

Let \(U'\subseteq S\) be a subspace in which every nonzero element has rank
greater than \(4r\). Then \(\dim U'\le r\).

*Proof.* Put \(u=\dim U'\). By H1, \(S_x\cap U'=0\) for every \(x\), so
\(\dim S_x\le2r-u\) and \(\dim K_x\ge u\). On the other hand
\(\iota_xC=0\) means that \(x\) lies in the radical of \(C\), a subspace of
\(V^*\) of codimension \(\operatorname{rank}C\). The number of \(x\) lying
in the radical of some nonzero \(C\in U'\) is at most
\((2^u-1)2^{n-4r-2}<2^n\) because \(u\le2r\). So there is \(x\) with
\(K_x\cap U'=0\), whence \(\dim K_x\le2r-u\). Together
\(u\le\dim K_x\le2r-u\). ∎

Equivalently: every subspace of \(S\) of dimension at least \(r+1\)
contains a nonzero element of rank at most \(4r\). The archived outline
needs this for dimension at least \(r\). The case of dimension exactly
\(r\) is NOT proved here. In that case the argument only yields that
\(S=K_x\oplus U'\) with \(\dim K_x=r\) for all \(x\) outside a small set.

For \(r=1\) the full statement holds: by R003 with \(s=1\) every element of
\(S\) has rank at most 4.

## Lemma H3 (intersection with the support of a lift)

Let \(H,H'\in\Lambda^2E\) with supports \(U,U'\),
\(\dim U'\le\dim U\), and \(T=H+H'\) of rank \(2r\) with support \(S\). Then
\(\dim(S\cap U)\ge r\). More precisely, with
\(c=\dim U-\dim(U\cap U')\) and \(c'=\dim U'-\dim(U\cap U')\le c\):
\(\dim(S\cap U)=2r-c'\) and \(\dim(S\cap U)\ge c\).

*Proof.* Let \(U^0,U'^0\subseteq E^*\) be the annihilators; they are the
kernels of \(H,H'\). For \(\varphi\in U'^0\), \(T(\varphi)=H(\varphi)\in
U\), and \(H(U'^0)\) has dimension
\(\dim U'^0-\dim(U^0\cap U'^0)=\dim(U+U')-\dim U'=c\). So
\(\dim(S\cap U)\ge c\). Next, \(\dim(S\cap U)=2r-\dim((S+U)/U)\), and
\((S+U)/U\) is the image of \(E^*\xrightarrow{T}E\to E/U\), whose rank
equals that of the dual map \(T|_{U^0}\), namely
\(\dim T(U^0)=\dim H'(U^0)=c'\). If \(c'\le r\) then \(2r-c'\ge r\); if
\(c'>r\) then \(c\ge c'>r\). ∎

No hypothesis on \(\mu\) is used in H3.

## Consequence for R004

Setting of R004: \(H\) the lift of a shortest length-\(t\) decomposition
(rank \(2t\), support \(U\) with every nonzero element of rank greater than
\(8t\)), \(H'\) another lift of rank at most \(2t\), \(T=H+H'\in\ker\mu\) of
rank \(2r\le4t\). If \(r>0\), H3 gives \(\dim(S\cap U)\ge r\), and every
nonzero element of \(S\cap U\) has rank greater than \(8t\ge4r\).

- If \(\dim(S\cap U)\ge r+1\): contradiction with H2. So \(T=0\).
- If \(r=1\): contradiction with R003. So \(T=0\).
- Remaining case, NOT settled here: \(r\ge2\) and \(\dim(S\cap U)=r\)
  exactly, which by H3 forces \(c=c'=r\), hence
  \(\dim U'=\dim U=2t\) and \(\dim(U\cap U')=2t-r\).

So R004 is proved by this note except in that boundary configuration.
Closing it needs either the original lemma for dimension exactly \(r\) or
a separate argument.

## Round 312: the boundary case is resolved

The text above is kept as written in round 311. The following two lemmas
close the case of dimension exactly \(r\); R003 is no longer needed.

### Lemma H1' (sharper rank bound)

Every element of \(S_x\) has rank at most \(2\dim S_x\), and every element
of \(S_x+S_{x'}\) has rank at most \(2\dim S_x+2\dim S_{x'}\).

*Proof.* Let \(\Lambda_x=\{\iota_xC:C\in S\}\subseteq V\). The map
\(C\mapsto\iota_xC\) on \(S\) has kernel \(K_x\), so
\(\dim\Lambda_x=2r-\dim K_x=\dim S_x\) by H1. By R001 with \(Q=0\),
\(T(x\wedge y)=E(x,y)=\sum_i(\iota_xA_i\,\iota_yB_i+\iota_yA_i\,\iota_xB_i)\),
a sum of products \(l\,m\) with \(l\in\Lambda_x\), \(m\in V\). Collecting
terms along a basis \(l_1,\dots,l_\rho\) of \(\Lambda_x\) gives
\(E(x,y)=\sum_{j\le\rho}l_jm_j\), of rank at most \(2\rho\). The second
claim follows from subadditivity of rank. ∎

### Lemma H4 (half-dimension lemma)

Let \(U''\subseteq S\) be a subspace in which every nonzero element has
rank greater than \(4r\). Then \(\dim U''\le r-1\). Equivalently, every
subspace of \(S\) of dimension at least \(r\) contains a nonzero element of
rank at most \(4r\).

*Proof.* By H2, \(u:=\dim U''\le r\). Suppose \(u=r\).

(i) For every \(x\): \(S_x\cap U''=0\) by H1, so \(\dim S_x\le r\), and by
H1' every element of \(S_x\) has rank at most \(2r\).

(ii) For all \(x,x'\): elements of \(S_x+S_{x'}\) have rank at most \(4r\)
by (i) and H1', so \((S_x+S_{x'})\cap U''=0\) and
\(\dim(S_x+S_{x'})\le r\). Since
\(K_x\cap K_{x'}=(S_x+S_{x'})^{\perp_\tau}\), we get
\(\dim(K_x\cap K_{x'})\ge r\).

(iii) Call \(x\) good if \(K_x\cap U''=0\). As in H2, the bad \(x\) lie in
the union of the radicals of the nonzero elements of \(U''\), at most
\((2^r-1)2^{n-4r-2}<2^{n-1}\) elements. For good \(x\),
\(\dim K_x\le2r-r=r\), and \(\dim K_x\ge r\) by (ii) with \(x'=x\); so
\(\dim K_x=r\). For two good \(x,x'\), (ii) forces \(K_x=K_{x'}\). Let
\(K\) be this common space, \(\dim K=r\ge1\).

(iv) The good set has more than \(2^{n-1}\) elements, so it is contained in
no proper subspace of \(V^*\) and spans \(V^*\). For \(C\in K\),
\(\iota_xC=0\) for all good \(x\), hence for all \(x\) by linearity in
\(x\), hence \(C=0\). This contradicts \(\dim K\ge1\). ∎

### Theorem (R004)

Let \(H\in\Lambda^2E\) have rank \(2t\) with support \(U\) in which every
nonzero element has rank greater than \(8t\), and let \(H'\in\Lambda^2E\)
have rank at most \(2t\) with \(\mu(H')=\mu(H)\). Then \(H'=H\).

*Proof.* \(T=H+H'\in\ker\mu\) has rank \(2r\le4t\). If \(r>0\), H3 gives
\(\dim(S\cap U)\ge r\), and every nonzero element of \(S\cap U\) has rank
greater than \(8t\ge4r\), contradicting H4. ∎

The proof uses only R001. It does not use R002, R003 or the cited theorem
(T), and it does not use that the decomposition is shortest beyond
\(\operatorname{rank}H'\le\operatorname{rank}H\).

Review status: written and checked by its author only.

## Auditor revision (2026-11-30, second AI audit)

No mathematical change. Annotations only; the text above is untouched.

1. The title ("partial") and the first paragraph ("states exactly what
   remains open") describe the round-311 state. Since round 312 the note
   contains a complete proof of R004 (Lemmas H1, H1', H2, H3, H4 and the
   final theorem); nothing is left open in it. The remark after H2 on
   \(r=1\) via R003 is not used by the final proof.
2. The counts in H2 and H4(iii) use that ranks of alternating forms are
   even: rank greater than \(4r\) means at least \(4r+2\), so a radical
   has at most \(2^{n-4r-2}\) elements.
3. In the setting, \(T=\sum_{i\le r}A_i\wedge B_i\) with exactly \(r\)
   terms, so the \(A_i,B_i\) form a basis of \(S\); H1' uses this
   (\(\iota_xA_i,\iota_xB_i\in\Lambda_x\)).
4. A consequence of H4 that can be tested by linear algebra: if
   \(c_1,\dots,c_r\) are independent and every nonzero element of their
   span has rank greater than \(4r\), then \(\sum_ic_id_i=0\) with
   \(d_i\in\Lambda^2V\) forces \(d_i=\sum_jM_{ij}c_j\) with \(M\)
   symmetric. Derivation and numerical confirmation (\(r\le3\)):
   [audits/AUDIT_HALF_DIMENSION.md](../audits/AUDIT_HALF_DIMENSION.md).

Verdict: second AI audit: no gap found.
