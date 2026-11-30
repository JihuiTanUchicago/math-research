# Additivity of strength with a high-rank block (R028; the case \(A_i=0\) of R006)

Written in round 321 of the Claude session, without access to the original
proof of R006. Field \(\mathbb F_2\). Uses the contraction lemma (R001) in
the unconditional version and R003 in the sharper conditional version.
Notation as in [KERNEL_SUPPORT_RANK.md](KERNEL_SUPPORT_RANK.md).

## Statement

Let \(V=X\oplus Y\), \(Q_X\in\Lambda^4X\) with \(\sigma(Q_X)=t_X\), and
\(P=\sum_{j=1}^sB_{2j-1}B_{2j}\) with \(B_1,\dots,B_{2s}\in\Lambda^2Y\)
linearly independent. Let \(\mathfrak B\) be their span and suppose every
nonzero element of \(\mathfrak B\) has rank greater than \(R\). Put
\(t=t_X+s\).

**Theorem.** If \(R\ge32t^2\), then \(\sigma(Q_X+P)=t_X+s\). Assuming the
cited theorem (T) of [LOW_RANK_REPRESENTATIVE.md](LOW_RANK_REPRESENTATIVE.md)
(through R003), the same holds for \(R\ge8t\,q(4t)\), where
\(q(d)=\max\{r:r(r+1)/2\le d\}\); this is \(O(t^{3/2})\).

In particular \(\sigma(P)=s\) (take \(Q_X=0\)).

## Lemma K (ranks in the support of a kernel element)

Let \(T\in\ker\mu\) have rank \(2r\) and support \(S\). Then every element
of \(S\) has rank at most \(8r^2\); assuming (T), at most \(4r\,q(2r)\).

*Proof.* The second bound is R003. For the first: \(S\) is spanned by the
elements \(T(x\wedge y)\), \(x,y\in V^*\), because the \(x\wedge y\) span
\(E^*\); each has rank at most \(4r\) by R001 applied to \(\mu(T)=0\). So
\(S\) has a basis of \(2r\) elements of rank at most \(4r\), and every
element is a sum of at most \(2r\) of them. ∎

Write \(\kappa(r)\) for the bound of Lemma K (either version); it is
nondecreasing in \(r\).

## Proof of the theorem

The inequality \(\sigma(Q_X+P)\le t_X+s\) is clear. Let
\(t'=\sigma(Q_X+P)\le t\) and let \(H'\) be a lift of \(Q_X+P\) of rank
\(2t'\). Let \(H_X\in\Lambda^2(\Lambda^2X)\) be a lift of \(Q_X\) of rank
\(2t_X\) with support \(U_X\subseteq\Lambda^2X\), and
\(H_P=\sum_jB_{2j-1}\wedge B_{2j}\), of rank \(2s\) with support
\(\mathfrak B\).

1. \(T:=H'+H_X+H_P\) lies in \(\ker\mu\), of rank
   \(2r\le2t'+2t_X+2s\le4t\). Let \(S\) be its support. By Lemma K every
   element of \(S\) has rank at most \(\kappa(2t)\le R\).

2. \((U_X+S)\cap\mathfrak B=0\). Indeed, let \(b=u+\sigma\) with
   \(b\in\mathfrak B\), \(u\in U_X\), \(\sigma\in S\). Then
   \(\sigma=b+u\) with \(b\in\Lambda^2Y\), \(u\in\Lambda^2X\), so
   \(\operatorname{rank}\sigma=\operatorname{rank}b+\operatorname{rank}u\)
   (disjoint variables). If \(b\ne0\) this exceeds \(R\), contradicting
   step 1.

3. Put \(H_1:=H_X+T\). Then \(H'=H_1+H_P\), the support of \(H_1\) lies in
   \(U_X+S\), and by step 2 it meets \(\mathfrak B\) trivially. For
   alternating tensors with independent supports the rank is additive, so
   \(2t'=\operatorname{rank}H'=\operatorname{rank}H_1+2s\).

4. \(\mu(H_1)=\mu(H')+\mu(H_P)=Q_X\). Hence
   \(t_X=\sigma(Q_X)\le\tfrac12\operatorname{rank}H_1=t'-s\). ∎

Thresholds: \(\kappa(2t)=8(2t)^2=32t^2\) unconditionally, and
\(4(2t)q(4t)=8t\,q(4t)\) under (T).

## Remarks

1. Structure, not only the number: every minimal lift of \(Q_X+P\) is
   \(H_1+H_P\) with \(H_1\) a minimal lift of \(Q_X\) whose support avoids
   \(\mathfrak B\).
2. Disjointness of variables is used only in step 2. The proof works for
   \(Q'+P\) with any quartic \(Q'\) having a minimal lift with support
   \(U'\) such that no element of \(U'+\mathfrak B\) outside \(U'\) has
   rank at most \(R\).
3. Comparison with the registry. R006 with \(A_i=0\) states the same
   conclusion with threshold \(4(t+s)q(2t+2s)+4t\,q(2t+k)\); the
   conditional threshold here, \(8t\,q(4t)\), has the same order
   \(t^{3/2}\). The general statement of R006 (with mixed terms
   \(A_iB_i\), residual objects and the radical) is NOT addressed: its
   definitions are missing from the archive.
4. This does not touch the low-rank regime of the a-strength block (R022 to
   R027), where additivity remains open.

Review status: written and checked by its author only. No numerical test:
the thresholds exceed the size of any instance that can be enumerated.
