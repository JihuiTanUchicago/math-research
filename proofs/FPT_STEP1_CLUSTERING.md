# R008, steps 1 and 2: clustering and skeleton (second-party proof)

Written in round 314 of the Claude session. Field \(\mathbb F_2\). Uses
R001 only. No rank hypothesis on the factor space.

## Setting

\(Q=\sum_{i=1}^tA_iB_i\) is any decomposition, \(H=\sum_iA_i\wedge B_i\) its
lift, \(U\) the support of \(H\), \(m=\dim U\le2t\). For a coordinate pair
\(p=(a,b)\): \(c_p=\iota_{e_b}\iota_{e_a}Q=L_p+E_p\) with
\(L_p=H(e_a\wedge e_b)\in U\) and \(\operatorname{rank}E_p\le4t\). The
\(L_p\) span \(U\). The distance of two elements of \(E\) is the rank of
their sum.

**Greedy centers.** Process the pairs in a fixed order; keep \(c_p\) as a
center iff its distance to every center kept so far exceeds \(8t\).

## Proposition 1 (step 1)

1. Kept centers have pairwise distinct values \(L_p\); hence there are at
   most \(|U|\le2^{2t}\) centers.
2. Every \(c_p\) is within distance \(8t\) of some center.
3. (Factor basis.) There is a basis \(u_1,\dots,u_m\) of \(U\) with
   \(u_j=G_j+E'_j\), each \(G_j\) a center and
   \(\operatorname{rank}E'_j\le12t\).

*Proof.* (1) If \(L_p=L_q\) then \(c_p+c_q=E_p+E_q\) has rank at most
\(8t\), so \(c_p,c_q\) are not both kept. (2) By construction: a pair that
is not kept is within \(8t\) of a center, and a kept one is a center.
(3) Choose pairs \(p_1,\dots,p_m\) with \(L_{p_j}\) a basis of \(U\), and
centers \(G_j\) within \(8t\) of \(c_{p_j}\). Then
\(u_j:=L_{p_j}=c_{p_j}+E_{p_j}=G_j+E'_j\) with
\(\operatorname{rank}E'_j\le8t+4t\). ∎

The centers are computed from \(Q\) alone in polynomial time, and on an
input with \(\sigma(Q)\le t\) the bound \(2^{2t}\) holds; more centers
certify \(\sigma(Q)>t\).

Not claimed: the centers do not determine \(U\). Distinct \(L\)-values
need not be far apart, so an \(L\)-value may have no center of its own;
this is why item 3 only gives error rank \(12t\).

## Proposition 2 (step 2, count)

The data (\(m\le2t\); a center \(G_j\) for each \(j\le m\), repetitions
allowed; an alternating \(m\times m\) matrix \(G=(G_{jk})\)) range over at
most ~~\(2t\)~~ \((2t+1)\) [auditor: \(m\in\{0,\dots,2t\}\)] \(\cdot(2^{2t})^{2t}\cdot2^{t(2t-1)}=2^{O(t^2)}\) possibilities.

On a positive instance, for the correct choice, with
\(H=\sum_{j<k}G_{jk}u_j\wedge u_k\):

**Residual problem.** Find \(E'_1,\dots,E'_m\in E\) of rank at most \(12t\)
with
\[
\sum_{j<k}G_{jk}\,(G_j+E'_j)(G_k+E'_k)=Q .
\]
Any solution gives \(\sigma(Q)\le m/2\le t\) after bringing \(G\) to normal
form (if \(G\) is degenerate, even fewer products). So deciding
\(\sigma(Q)\le t\) reduces, with \(2^{O(t^2)}\) overhead, to solving the
residual problem for given centers and pairing. This residual problem is
the content of steps 3 to 5 of the outline, which are not audited here.

Review status: written and checked by its author only.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_FPT_STEP1_CLUSTERING.md](../audits/AUDIT_FPT_STEP1_CLUSTERING.md).
No gap found. Two clarifications, neither changes a statement:

1. Proposition 2, count: \(m\) takes \(2t+1\) values, not \(2t\) (annotated in
   place); the bound \(2^{O(t^2)}\) is unchanged.
2. Facts used silently, with their one-line proofs. (a) "The \(L_p\) span
   \(U\)": the functionals \(F\mapsto F(e_a,e_b)\) are the dual basis of the
   monomial basis of \(\Lambda^2V\), so they span its dual, and \(U\) is by
   definition the image of the contraction of \(H\) against that dual.
   (b) "\(H=\sum_{j<k}G_{jk}u_j\wedge u_k\)": a bivector lies in
   \(\Lambda^2\) of its support (normal form of an alternating form).
   (c) "Any solution gives \(\sigma(Q)\le m/2\)": the lift
   \(\sum_{j<k}G_{jk}F_j\wedge F_k\) has even rank at most \(m\), also when
   the \(F_j\) are dependent, so the bound is \(\lfloor m/2\rfloor\).
   (d) A positive instance with \(\sigma(Q)<t\) is covered by padding the
   decomposition with zero products; all bounds are stated with \(t\).
