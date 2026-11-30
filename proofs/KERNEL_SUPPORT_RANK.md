# Rank bound on the support of a kernel bivector (second-party proof of R003)

Written in round 310 of the Claude session. Field \(\mathbb F_2\). Uses
R001 ([BASIC_IDENTITIES.md](BASIC_IDENTITIES.md), Theorem A2) and R002
([LOW_RANK_REPRESENTATIVE.md](LOW_RANK_REPRESENTATIVE.md)); through R002
the result is conditional on the cited theorem (T) on affine spaces of
nonsingular matrices.

## Setting

\(E=\Lambda^2V\). \(\Lambda^2E\) is the space of alternating tensors over
\(E\). Since \(A^2=0\) for \(A\in E\), the multiplication of \(\Lambda V\)
induces a linear map \(\mu:\Lambda^2E\to\Lambda^4V\),
\(\mu(A\wedge B)=AB\). For \(T\in\Lambda^2E\) and \(\varphi\in E^*\) the
contraction is \(T(\varphi)\in E\), with
\((A\wedge B)(\varphi)=\varphi(A)B+\varphi(B)A\). The rank of \(T\) is the
dimension of its support \(\{T(\varphi)\}\).

Pairing. For \(x,y\in V^*\) and \(A\in E\) put
\(\langle x\wedge y,A\rangle=A(x,y)=\iota_y\iota_xA\). On basis elements
\(\langle z_i^*\wedge z_j^*,z_kz_l\rangle=\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}\),
so this is a perfect pairing \(\Lambda^2V^*\times\Lambda^2V\to\mathbb F_2\)
and every functional on \(E\) is \(\langle\beta,\cdot\rangle\) for a unique
\(\beta\in\Lambda^2V^*\). Under \(z_i^*\wedge z_j^*\mapsto\) (the
alternating form with a single pair of nonzero entries) \(\Lambda^2V^*\) is
the space of alternating forms on \(V\) used in R002, and a form of rank
\(2q\) is a sum \(\sum_{k\le q}x_k\wedge y_k\) (symplectic normal form).

## Theorem (R003, upper bound)

Let \(T\in\ker\mu\) have rank \(2s\). Then every element of the support of
\(T\) has rank at most \(4s\,q(2s)\), where
\(q(d)=\max\{r:r(r+1)/2\le d\}\).

*Proof.* By the normal form of alternating tensors (valid over every
field), \(T=\sum_{i=1}^sA_i\wedge B_i\) with \(A_1,B_1,\dots,A_s,B_s\) a
basis of the support \(W\), \(\dim W=2s\). The hypothesis is
\(Q:=\sum_iA_iB_i=0\).

Let \(C\in W\). Then \(C=T(\varphi)=\sum_i(\varphi(A_i)B_i+\varphi(B_i)A_i)\)
for some \(\varphi\in E^*\), and only \(\varphi|_W\) matters. By R002
applied to \(W\) (\(d=2s\)) there is \(\beta\in\Lambda^2V^*\) of rank
\(2q'\le2q(2s)\) with \(\langle\beta,\cdot\rangle=\varphi\) on \(W\). Write
\(\beta=\sum_{k\le q'}x_k\wedge y_k\). Then
\[
C=\sum_{k\le q'}L_k,\qquad
L_k=\sum_i\bigl(A_i(x_k,y_k)B_i+B_i(x_k,y_k)A_i\bigr).
\]
By R001 for the pair \((x_k,y_k)\) and the \(s\)-product expression of
\(Q\): \(\iota_{y_k}\iota_{x_k}Q=L_k+E_k\) with
\(\operatorname{rank}E_k\le4s\). As \(Q=0\), \(L_k=E_k\). Rank is
subadditive, so \(\operatorname{rank}C\le4s\,q'\le4s\,q(2s)\). ∎

## Not covered

The registry states that the order \(s^{3/2}\) is tight, with a missing
construction. Tightness is not addressed here.

## Test

`experiments/a-strength/r310.py`: for \(s=1\) the bound is 4. For \(n=6\),
all 878,850 ordered independent pairs with \(AB=0\) have every element of
their span of rank at most 4 (value 4 attained); 85,125 sampled pairs for
\(n=8\) likewise. For \(s\ge2\) the bound exceeds the number of variables
of any case small enough to enumerate.

Review status: written and checked by its author only.

## Auditor revision (2026-11-30, second AI audit)

Added by the audit session, see
[audits/AUDIT_KERNEL_SUPPORT_RANK.md](../audits/AUDIT_KERNEL_SUPPORT_RANK.md).
No statement or proof step was changed. Two remarks.

1. The first paragraph says the result is conditional on (T). By the
   field-hypothesis update in LOW_RANK_REPRESENTATIVE.md the remaining
   dependency is the published theorem of Quinlan (2011), used as a cited
   result. Moreover, by remark 3 of the auditor revision of that file, R002
   with \(d=2s\le9\) needs (T) only for matrix sizes at most 4, which is
   machine-verified over \(\mathbb F_2\). So the bound \(4s\,q(2s)\) holds
   with no cited theorem for \(s\le4\).
2. The pairing is well defined on \(\Lambda^2V^*\) because
   \(\iota_x\iota_xA=0\) (apply the definition twice: each monomial
   contributes \(2x(z_i)x(z_j)=0\)); the proof uses this silently when it
   writes \(\langle x_k\wedge y_k,A_i\rangle=A_i(x_k,y_k)\).
