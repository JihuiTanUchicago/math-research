# Divided-power lower bound for strength (second-party proof of R010)

Written in round 307 of the Claude session as an independent proof; the
registry row R010 has only a synopsis. Everything is over \(\mathbb F_2\).

## Setting

\(E=\Lambda(V)\), \(V=\mathbb F_2^n\) with basis \(z_1,\dots,z_n\). Over
\(\mathbb F_2\) the exterior algebra is commutative and equals
\(\mathbb F_2[z_1,\dots,z_n]/(z_i^2)\). For \(S\subseteq\{1,\dots,n\}\) let
\(m_S=\prod_{i\in S}z_i\). The \(m_S\) form a basis of \(E\), and

- (M1) \(m_Sm_{S'}=m_{S\cup S'}\) if \(S\cap S'=\emptyset\), and \(0\) otherwise;
- (M2) in particular \(m_S^2=0\) for \(S\ne\emptyset\).

\(E^+\) is the span of the \(m_S\) with \(S\ne\emptyset\). For \(Q\in E^+\)
let \(M(Q)\) be its set of monomials, so \(Q=\sum_{S\in M(Q)}m_S\); it is
determined by \(Q\) because the monomials are a basis.

**Definition.** For \(Q\in E^+\) and \(j\ge0\),
\[
\gamma_j(Q)=\sum_{\substack{J\subseteq M(Q),\ |J|=j\\ \text{members pairwise disjoint}}} m_{\bigcup J},
\qquad
\Gamma(Q)=\sum_{j\ge0}\gamma_j(Q)\,\tau^j\in E[\tau].
\]
So \(\gamma_0=1\), \(\gamma_1(Q)=Q\), and \(h_\gamma(Q)=\max\{j:\gamma_j(Q)\ne0\}\).

## Lemma 1 (product formula)

\(\Gamma(Q)=\prod_{S\in M(Q)}(1+\tau m_S)\).

*Proof.* Expanding the product gives
\(\sum_{J\subseteq M(Q)}\tau^{|J|}\prod_{S\in J}m_S\). By (M1) the inner
product is \(m_{\bigcup J}\) if the members of \(J\) are pairwise disjoint
and \(0\) otherwise. ∎

## Lemma 2 (additivity)

For \(P,Q\in E^+\): \(\Gamma(P+Q)=\Gamma(P)\,\Gamma(Q)\). Hence
\(\gamma_j(P+Q)=\sum_{i=0}^{j}\gamma_i(P)\gamma_{j-i}(Q)\), and by induction
\(\Gamma(\sum_kQ_k)=\prod_k\Gamma(Q_k)\) for any finite family in \(E^+\)
(repetitions and zero elements allowed, with \(\Gamma(0)=1\)).

*Proof.* \(M(P+Q)\) is the symmetric difference of \(M(P)\) and \(M(Q)\).
By Lemma 1,
\[
\Gamma(P)\Gamma(Q)=\prod_{S\in M(P)\,\triangle\,M(Q)}(1+\tau m_S)\cdot
\prod_{S\in M(P)\cap M(Q)}(1+\tau m_S)^2 .
\]
In characteristic two \((1+\tau m_S)^2=1+\tau^2m_S^2=1\) by (M2). The first
product is \(\Gamma(P+Q)\) by Lemma 1. ∎

## Lemma 3 (products)

For \(A,B\in E^+\): \(\Gamma(AB)=1+\tau AB\), that is, \(\gamma_j(AB)=0\) for
all \(j\ge2\).

*Proof.* \(AB=\sum_{(S,S')\in M(A)\times M(B)}m_Sm_{S'}\), a sum of elements
each of which is a monomial of \(E^+\) or \(0\). By Lemma 2,
\[
\Gamma(AB)=\prod_{(S,S')}(1+\tau\,m_Sm_{S'})
=\sum_{J\subseteq M(A)\times M(B)}\tau^{|J|}\,\pi(J),\qquad
\pi(J)=\prod_{(S,S')\in J}m_Sm_{S'} .
\]
Fix \(j\ge2\) and \(J\) with \(|J|=j\). If two members of \(J\) share their
first component \(S\), then \(\pi(J)\) contains \(m_S^2=0\); likewise for a
shared second component. So \(\pi(J)\ne0\) only if \(J\) is the graph of a
bijection \(f:X\to Y\) between a \(j\)-subset \(X\subseteq M(A)\) and a
\(j\)-subset \(Y\subseteq M(B)\), and then
\(\pi(J)=\prod_{S\in X}m_S\prod_{S'\in Y}m_{S'}\) does not depend on \(f\).
For fixed \((X,Y)\) there are \(j!\) bijections, an even number for
\(j\ge2\). The coefficient of \(\tau^j\) is therefore \(0\). The
coefficients of \(\tau^0,\tau^1\) are \(1\) and \(AB\). ∎

This is the identity \(\gamma_j(AB)=j!\,\gamma_j(A)\gamma_j(B)\) of the
synopsis, read modulo two.

## Theorem (R010)

If \(Q=\sum_{i=1}^tA_iB_i\) with \(A_i,B_i\in E^+\), then \(\gamma_j(Q)=0\)
for every \(j>t\). Consequently \(\sigma(Q)\ge h_\gamma(Q)\) for
\(Q\in\Lambda^4V\).

*Proof.* By Lemmas 2 and 3,
\(\Gamma(Q)=\prod_{i=1}^t(1+\tau A_iB_i)\), a polynomial of degree at most
\(t\) in \(\tau\). ∎

## Remarks

1. Scope. The proof uses nothing about degrees: it holds for products of
   arbitrary elements of \(E^+\), not only quadratic ones. It is specific
   to \(\mathbb F_2\) coefficients as written (Lemma 2 uses
   \((1+\tau m)^2=1\)).
2. Explicit top coefficient:
   \(\gamma_t(Q)=\prod_iA_iB_i\) for a \(t\)-product decomposition.
3. The bound is blind on \(Q=aT\) (every monomial contains \(a\), so
   \(\gamma_2(aT)=0\) and \(h_\gamma\le1\)), while R022 and R025 give
   \(\sigma(aT_{C_5})=3\) and \(\sigma(aT_{2C_5})\ge5\).
4. Numerical agreement: `experiments/a-strength/r306.py`.
5. Basis dependence (added in round 308). The definition uses the basis
   \(z_i\). On elements without linear part the \(\gamma_j\) are
   independent of the basis
   ([BASIC_IDENTITIES.md](BASIC_IDENTITIES.md), Lemma B1); on elements
   with a linear part they are not. The theorem holds in every basis.

Review status: written and checked by its author only. It is a second
proof, independent of the missing original, not an independent audit of
this text.
