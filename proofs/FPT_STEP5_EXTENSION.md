# R008, step 5: enumeration and extension; the resulting theorem (second-party proof)

Written in round 317 of the Claude session. Field \(\mathbb F_2\). Uses the
residual problem of [FPT_STEP1_CLUSTERING.md](FPT_STEP1_CLUSTERING.md)
(centers \(G_1,\dots,G_m\), alternating matrix \(M\), legal solutions
\((E_j)\) with \(\operatorname{rank}E_j\le\rho=12t\)), Theorem G4 of
[FPT_STEP3_GAUGE.md](FPT_STEP3_GAUGE.md) and the projections of
[FPT_STEP4_PROJECTION.md](FPT_STEP4_PROJECTION.md).

## 1. Coordinates and graph lifts

Let \((E_j)\) be a legal solution of minimal total error rank, \(S_j\) its
supports, \(J\) its gauge map, and \(\pi:V\to X\) a good projection for
\((S_j,\operatorname{im}J)\); replace \(X\) by the image of \(\pi\). Choose
a basis \(x_1,\dots,x_D,o_1,\dots,o_{n-D}\) of \(V\) with \(o_k\) a basis
of \(O=\ker\pi\) and identify \(X\) with \(\langle x_i\rangle\), so that
\(\pi\) is the projection along \(O\). Then
\(\Lambda V=\Lambda X\otimes\Lambda O\) is bigraded by (degree in \(X\),
degree in \(O\)); \(\Lambda\pi\) keeps the part of \(O\)-degree 0.

**Lemma X1.** Put \(T_j=\pi(S_j)\), \(e_j=\Lambda^2\pi(E_j)\). There is a
unique linear \(L_j:T_j\to O\) with \(S_j=\{u+L_j(u):u\in T_j\}\), and
\[
E_j=\Lambda^2(\operatorname{id}+L_j)(e_j),\qquad
\operatorname{rank}e_j=\operatorname{rank}E_j,\qquad S(e_j)=T_j .
\]

*Proof.* \(\pi\) is injective on \(S_j\), so \(S_j\cap O=0\) and \(S_j\) is
a graph over \(T_j\). The map \((\operatorname{id}+L_j)\circ\pi\) is the
identity on \(S_j\), hence
\(\Lambda^2(\operatorname{id}+L_j)\Lambda^2\pi\) is the identity on
\(\Lambda^2S_j\ni E_j\). \(\pi:S_j\to T_j\) is an isomorphism carrying
\(E_j\) to \(e_j\). ∎

Write \(L_j=\sum_ko_k\otimes\ell_j^k\) with \(\ell_j^k\in T_j^*\). As in
Lemma G1,
\[
E_j=e_j+\sum_ko_k\cdot\iota_{\ell_j^k}e_j+(\text{terms of }O\text{-degree }2).
\tag{1}
\]

## 2. The extension equations

Decompose the centers by bidegree:
\(G_i=G_i^X+\sum_ko_k\,g_i^k+G_i^{O}\) with \(G_i^X\in\Lambda^2X\),
\(g_i^k\in X\), \(G_i^O\in\Lambda^2O\). Put \(F_i^X=G_i^X+e_i\). By (1) the
part of \(F_i=G_i+E_i\) of bidegree \((1,1)\) is
\(\sum_ko_k(g_i^k+\iota_{\ell_i^k}e_i)\). Write the bidegree-\((3,1)\) part
of \(Q\) as \(\sum_ko_kQ_k\), \(Q_k\in\Lambda^3X\).

**Lemma X2.** For \(\ell=(\ell_j)\), \(\ell_j\in T_j^*\), let
\(J_X(\ell)=\sum_{i,j}M_{ij}F_i^X\cdot\iota_{\ell_j}e_j\in\Lambda^3X\).
Then for every \(k\):
\[
J_X(\ell^k)=b_k,\qquad b_k:=Q_k+\sum_{i,j}M_{ij}F_i^X\,g_j^k .
\]
Also \(\sum_{i<j}M_{ij}F_i^XF_j^X=Q^{(4,0)}\).

*Proof.* Take the bidegree-\((3,1)\) part of
\(\sum_{i<j}M_{ij}F_iF_j=Q\): it is
\(\sum_{i\ne j}M_{ij}F_i^X\cdot F_j^{(1,1)}
=\sum_ko_k\sum_{i,j}M_{ij}F_i^X(g_j^k+\iota_{\ell_j^k}e_j)\). Compare the
coefficients of \(o_k\). The second identity is the bidegree-\((4,0)\)
part. ∎

**Lemma X3.** \(J_X\) is injective on \(\bigoplus_jT_j^*\).

*Proof.* For \(\ell_j\in T_j^*\) let \(\lambda_j=\ell_j\circ\pi\in S_j^*\);
\(\ell\mapsto\lambda\) is an isomorphism
\(\bigoplus T_j^*\to\bigoplus S_j^*\). For \(C\in\Lambda^2V\) and
\(l\in X^*\), \(\pi(\iota_{l\circ\pi}C)=\iota_l(\Lambda^2\pi\,C)\) (check on
\(C=vw\)). Since \(\Lambda\pi\) is an algebra map with
\(\Lambda^2\pi(F_i)=F_i^X\),
\(\Lambda^3\pi(J(\lambda))=J_X(\ell)\). \(J\) is injective on
\(\bigoplus S_j^*\) (G4) and \(\Lambda^3\pi\) is injective on
\(\operatorname{im}J\) (goodness). ∎

So, given the \(e_j\), each \(\ell^k\) is the unique solution of a linear
system with known coefficients, and (1) with Lemma X1 rebuilds \(E_j\).

## 3. Algorithm

Input \(Q\), \(t\). Put \(\rho=12t\), \(N=24t^2\).

1. Compute the greedy centers; if there are more than \(2^{2t}\), reject.
2. For every skeleton (\(m\le2t\), centers \(G_1..G_m\), alternating
   \(M\)), every projection \(\pi\) of the two-stage family of
   Corollary P4 (with this \(N\)), and every tuple \((e_j)\) of elements of
   \(\Lambda^2X\) of rank at most \(\rho\) satisfying
   \(\sum_{i<j}M_{ij}F_i^XF_j^X=Q^{(4,0)}\):
   for each outside index \(k\) solve \(J_X(\ell^k)=b_k\) on
   \(\bigoplus_jS(e_j)^*\); if some system has no solution or more than
   one, skip; otherwise set \(L_j=\sum_ko_k\otimes\ell_j^k\),
   \(E_j=\Lambda^2(\operatorname{id}+L_j)(e_j)\) and accept if
   \(\sum_{i<j}M_{ij}(G_i+E_i)(G_j+E_j)=Q\).
3. If nothing was accepted, reject.

## 4. Correctness

*Soundness.* An accepted tuple gives
\(Q=\mu\bigl(\sum_{i<j}M_{ij}F_i\wedge F_j\bigr)\), a bivector of rank at
most \(m\le2t\), hence \(\sigma(Q)\le t\), with an explicit decomposition
from the normal form of \(M\).

*Completeness.* Let \(\sigma(Q)\le t\). By Proposition 1 of step 1 there
are at most \(2^{2t}\) centers and some skeleton admits a legal solution;
take one of minimal total error rank. Its supports have total dimension
\(\sum_j\operatorname{rank}E_j\le2t\cdot12t=N\), and
\(\dim\operatorname{im}J\) equals the same number by G4. By P3/P4 the
family contains a good \(\pi\). The tuple \(e_j=\Lambda^2\pi(E_j)\) has
ranks at most \(\rho\) and passes the \((4,0)\) test (X2). By X2 and X3
each system has exactly the solution \(\ell^k\) of the true \(L_j\), so the
algorithm rebuilds \((E_j)\) by X1 and accepts. ∎

## 5. Running time

- Skeletons: \(2^{O(t^2)}\) (Proposition 2 of step 1).
- Projections: the two-stage family has size
  \(O(N^2n^3)\cdot\operatorname{poly}(t,\log n)\) and target dimension
  \(D=O\bigl(t^2(\log t+\log\log n)\bigr)\).
- Tuples \((e_j)\): an alternating form of rank at most \(\rho\) on
  \(\mathbb F_2^D\) is given by \(\rho\) spanning vectors of its support
  and a form on them, at most \(2^{\rho D+\rho^2}\) possibilities; for
  \(m\le2t\) forms, \(2^{O(t^2D)}=2^{O(t^4\log t)}\cdot(\log n)^{O(t^4)}\).
- Everything else is polynomial in \(n\).

For \(k\ge1\) and \(n\ge2\): \((\log_2n)^k\le n+k^{2k}+16^k\). (If
\(\log_2n\le\max(k^2,16)\) the left side is at most \(k^{2k}+16^k\).
Otherwise \(k<\sqrt{\log_2n}\) and, with \(L=\log_2n>16\),
\(k\log_2L<\sqrt L\log_2L\le L\).) With \(k=O(t^4)\) the factor
\((\log n)^{O(t^4)}\) is at most \(n+2^{O(t^4\log t)}\).

## Theorem (R008, in the form proved here)

There is a deterministic algorithm that, given \(Q\in\Lambda^4\mathbb
F_2^n\) in coordinates and \(t\), decides whether \(\sigma(Q)\le t\) and in
the positive case outputs a decomposition into at most \(t\) products, in
time \(2^{O(t^4\log t)}\operatorname{poly}(n)\).

The archived claim is \(2^{O(t^4)}\operatorname{poly}(n)\). The extra
\(\log t\) comes from the explicit projection family of step 4.

Not done: no implementation and no end-to-end numerical test (the
parameters are far too large for small instances to be meaningful).

Review status: written and checked by its author only.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_FPT_STEP5_EXTENSION.md](../audits/AUDIT_FPT_STEP5_EXTENSION.md).
No gap found in Lemmas X1 to X3, the algorithm, soundness and
completeness. One remark, no statement changed:

Sections 3 and 5 name the two-stage family of Corollary P4 and write
\(D\) for its target dimension. With the family of
[FPT_STEP4_ALTERNATIVE.md](FPT_STEP4_ALTERNATIVE.md) (where \(D=48t^2\) is
the dimension budget, not the target dimension) the target dimension is
\(d\le256(48t^2+1)\), the family has \(2^{O(t^2)}n^{O(1)}\) members with an
exponent of \(n\) independent of \(t\), and the number of tuples \((e_j)\)
is at most \(2^{2t(12t\,d+144t^2)}=2^{O(t^4)}\). Lemmas X1 to X3 use only
that \(\pi\) is injective on each \(S_j\) and \(\Lambda^3\pi\) is injective
on \(\operatorname{im}J\), so they apply to either family. The bound
\(2^{O(t^4\log t)}\operatorname{poly}(n)\) of the theorem above relies on
P3/P4, which this audit pass did not check.
