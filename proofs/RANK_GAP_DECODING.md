# Rank-gap decoding: a reconstruction of R005 with proof

Written in round 313 of the Claude session. The archive has only a
fragment for R005 ([coordinate_inversion.tex](coordinate_inversion.tex)).
This note gives an explicit algorithm and a complete proof. It is a
reconstruction: agreement with the original procedure cannot be confirmed.
Field \(\mathbb F_2\). It uses R001 and Lemma H4 of
[HALF_DIMENSION.md](HALF_DIMENSION.md).

## Statement

Promise: \(Q=\sum_{i=1}^tA_iB_i\) with \(A_i,B_i\in E=\Lambda^2V\), the lift
\(H=\sum_iA_i\wedge B_i\) has rank \(2t\), and every nonzero element of its
support \(U\) has rank greater than \(R:=16t^2+8t\).

**Theorem.** Under the promise, the algorithm below computes from the
coordinates of \(Q\) a basis of \(U\) and a decomposition of \(Q\) into
\(t\) products, deterministically in time \(2^{O(t)}\operatorname{poly}(n)\).

## Notation

\(z_1,\dots,z_n\) a basis of \(V\), \(e_a\) the dual basis. For a pair
\(p=(a,b)\), \(a<b\): \(m_p=z_az_b\), \(\varphi_p=e_a\wedge e_b\) (so
\(\varphi_p(C)\) is the coefficient of \(m_p\) in \(C\)), and
\[
c_p:=\iota_{e_b}\iota_{e_a}Q=L_p+E_p,\qquad L_p=H(\varphi_p)\in U,\quad
\operatorname{rank}E_p\le4t
\]
by R001. The \(c_p\) are computable from \(Q\); \(L_p,E_p\) are not known
separately. Since the \(\varphi_p\) span \(E^*\) and \(H\) maps \(E^*\) onto
\(U\), the \(L_p\) span \(U\).

## Algorithm

1. (Basis.) Start with \(P=\emptyset\). For each pair \(p\) in turn, while
   \(|P|<2t\): add \(p\) to \(P\) unless some nonzero
   \(\lambda\in\mathbb F_2^{P\cup\{p\}}\) has
   \(\operatorname{rank}\sum_q\lambda_qc_q\le4t\,(|P|+1)\).
   Result \(P=\{p_1,\dots,p_{2t}\}\).
2. (Coordinates.) For each pair \(p\) find
   \(\lambda_p\in\mathbb F_2^{2t}\) with
   \(\operatorname{rank}\bigl(c_p+\sum_k\lambda_{p,k}c_{p_k}\bigr)\le8t^2+4t\).
3. (Support.) \(D_k:=\sum_p\lambda_{p,k}\,m_p\in E\) for \(k=1,\dots,2t\).
4. (Pairing.) Solve the linear system
   \(\sum_{j<k}G_{jk}D_jD_k=Q\) for \(G_{jk}\in\mathbb F_2\).
5. (Decomposition.) Bring the alternating matrix \(G\) to symplectic normal
   form; the corresponding basis \(A'_i,B'_i\) of
   \(\langle D_1,\dots,D_{2t}\rangle\) satisfies \(Q=\sum_iA'_iB'_i\).

Steps 1 and 2 test at most \(2^{2t}\) vectors per pair; everything else is
linear algebra.

## Proof of correctness

**Claim 1.** For a set \(P'\) of at most \(2t\) pairs: the \(L_q\),
\(q\in P'\), are linearly dependent iff some nonzero \(\lambda\) has
\(\operatorname{rank}\sum_q\lambda_qc_q\le4t|P'|\).

*Proof.* If \(\sum\lambda_qL_q=0\) then
\(\sum\lambda_qc_q=\sum\lambda_qE_q\) has rank at most \(4t|P'|\).
Conversely, if \(\sum\lambda_qc_q\) has rank at most \(4t|P'|\), then
\(u=\sum\lambda_qL_q\in U\) has rank at most \(8t|P'|\le16t^2<R\), so
\(u=0\). ∎

So step 1 keeps a maximal independent family among the \(L_p\), that is, a
basis \(u_k:=L_{p_k}\) of \(U\).

**Claim 2.** For each \(p\) the vector \(\lambda_p\) of step 2 exists, is
unique, and \(L_p=\sum_k\lambda_{p,k}u_k\).

*Proof.* For the true coordinates,
\(c_p+\sum\lambda_{p,k}c_{p_k}=E_p+\sum\lambda_{p,k}E_{p_k}\) has rank at
most \(4t(2t+1)\). For any other \(\lambda'\) the same expression equals a
nonzero \(u\in U\) plus an error of rank at most \(8t^2+4t\), so its rank
exceeds \(R-(8t^2+4t)=8t^2+4t\). ∎

**Claim 3.** \(D_1,\dots,D_{2t}\) is a basis of \(U\), and
\(H=\sum_{j<k}G_{jk}D_j\wedge D_k\) for an invertible alternating \(G\).

*Proof.* Write \(H=\sum_{j<k}\Omega_{jk}u_j\wedge u_k\) with \(\Omega\)
alternating and invertible. Then
\(H(\varphi)=\sum_{j,k}\Omega_{jk}\varphi(u_j)u_k\), so
\(\lambda_{p,k}=\sum_j\Omega_{jk}\varphi_p(u_j)\) and
\(D_k=\sum_j\Omega_{jk}\sum_p\varphi_p(u_j)m_p=\sum_j\Omega_{jk}u_j\).
Hence the \(D_k\) are a basis of \(U\), \(u_j=\sum_k(\Omega^{-1})_{kj}D_k\),
and substituting gives the matrix \(\Omega^{-1}\Omega\,\Omega^{-\top}
=\Omega^{-1}\) for \(H\) in the basis \(D\). ∎

**Claim 4.** \(\mu\) is injective on \(\Lambda^2U\). Hence the system of
step 4 has the unique solution \(G=\Omega^{-1}\).

*Proof.* Let \(T\in\Lambda^2U\cap\ker\mu\) have rank \(2r>0\). Its support
has dimension \(2r\ge r\) and lies in \(U\), so by Lemma H4 it contains a
nonzero element of rank at most \(4r\le4t<R\). Contradiction. The system
has the solution \(\Omega^{-1}\) by Claim 3 since \(\mu(H)=Q\). ∎

Step 5 is the normal form of the alternating tensor \(H\), and
\(\mu(H)=Q\). ∎

## Remarks

1. Thresholds: step 1 needs \(R\ge16t^2\); step 2 needs \(R>16t^2+8t\),
   exactly the registry value.
2. The formulas match the fragment: the \(D_k\) are the
   \(D_i=\sum\lambda_{i,ab}e_a\wedge e_b\) of the outline, and step 4 is
   "injectivity of \(\mu\) on \(\Lambda^2U\) to recover the pairing".
3. Without the promise the algorithm may fail at any step; verifying
   \(Q=\sum A'_iB'_i\) at the end makes it a sound one-sided test.
4. Test: `experiments/a-strength/r313.py` (planted instance, \(t=1\),
   \(n=28\), ranks 26): basis, unique coordinates, \(D_k\in U\) and
   \(D_1D_2=Q\) all as predicted.

Review status: written and checked by its author only.
