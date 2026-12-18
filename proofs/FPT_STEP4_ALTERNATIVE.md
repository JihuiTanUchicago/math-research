# R008, step 4, alternative construction: three-point evaluation (audited)

Source: a note supplied by the user on 2026-11-29 from the originating
ChatGPT conversation, preserved verbatim (formulas partly lost in the
paste) as
[sources/chatgpt-r008-step4-alternative.md](../sources/chatgpt-r008-step4-alternative.md).
This file restates the construction with all formulas and records a
line-by-line check by the Claude session (round 317b). It is an
ALTERNATIVE to [FPT_STEP4_PROJECTION.md](FPT_STEP4_PROJECTION.md), which is
kept unchanged. It reaches target dimension \(O(t^2)\) and so removes the
\(\log t\) from the exponent of R008.

## Statement

Let \(V=\mathbb F_2^n\) with basis \(e_0,\dots,e_{n-1}\). For every
\(D\ge0\) there is an explicit family \(\mathcal P_{n,D}\) of linear maps
\(V\to\mathbb F_2^{m}\) with \(m=O(D)\) and
\(|\mathcal P_{n,D}|=2^{O(D)}n^{O(1)}\) such that for all subspaces
\(W_1\subseteq V\), \(W_3\subseteq\Lambda^3V\) with
\(\dim W_1+\dim W_3\le D\) some member \(\pi\) is injective on \(W_1\) and
has \(\Lambda^3\pi\) injective on \(W_3\).

## One round

\(K=\mathbb F_{2^h}\), \(h=\lceil\log_2(12\max(1,n)2^D)\rceil\). For
\(v=\sum v_ie_i\) put \(p_v(z)=\sum v_iz^i\in K[z]\), and for
\(a=(a_1,a_2,a_3)\in K^3\)
\[
\pi_a(v)=(p_v(a_1),p_v(a_2),p_v(a_3))\in K^3\cong\mathbb F_2^{3h}.
\]
\(\pi_a\) is \(\mathbb F_2\)-linear.

**(A1) Injectivity on \(W_1\).** For \(v\ne0\), \(p_v\ne0\) has degree at
most \(n-1\), so \(\Pr_a[\pi_a(v)=0]\le\Pr[p_v(a_1)=0]\le(n-1)/|K|\).
Union over fewer than \(2^{\dim W_1}\) vectors.
*Check: correct.*

**(A2) The polynomial \(P_T\).** For
\(T=\sum_{i<j<k}T_{ijk}e_ie_je_k\ne0\) let
\(P_T(z_1,z_2,z_3)=\sum T_{ijk}\det(z_r^{c})_{r=1,2,3;\,c=i,j,k}\). Each
determinant is the sum of the six monomials
\(z_1^{\sigma(i)}z_2^{\sigma(j)}z_3^{\sigma(k)}\), pairwise distinct since
\(i,j,k\) are distinct; monomials from different triples have different
exponent multisets. So no cancellation occurs and \(P_T\ne0\), with
\(\deg P_T\le3(n-1)\). By Schwartz–Zippel over \(K\),
\(\Pr_a[P_T(a)=0]\le3(n-1)/|K|\).
*Check: correct (characteristic two only removes signs).*

**(A3) Two exterior powers.** The map
\((u,v,w)\mapsto u\wedge_Kv\wedge_Kw\) is \(\mathbb F_2\)-trilinear and
vanishes when two arguments coincide, so it induces
\(\theta:\Lambda^3_{\mathbb F_2}(K^3)\to\Lambda^3_K(K^3)\). For
\(T=e_ie_je_k\),
\(\theta(\Lambda^3\pi_a(T))=\pi_a(e_i)\wedge_K\pi_a(e_j)\wedge_K\pi_a(e_k)
=\det(a_r^{c})\,\epsilon_1\epsilon_2\epsilon_3\); by linearity
\(\theta(\Lambda^3\pi_a(T))=P_T(a)\,\epsilon_1\epsilon_2\epsilon_3\). Hence
\(P_T(a)\ne0\Rightarrow\Lambda^3\pi_a(T)\ne0\).
*Check: correct. Only this implication is needed.*

**(A4) Union bound.** Failure probability at most
\(2^{\dim W_1}n/|K|+2^{\dim W_3}3n/|K|\le4n2^D/|K|\le1/3\). So some
\(a\in K^3\) is good; the family \(\{\pi_a\}\) has size
\(|K|^3=2^{3h}\le(24\max(1,n)2^D)^3\).
*Check: correct.*

## Recursion

\(n_0=n\), \(n_{j+1}=3\lceil\log_2(12\max(1,n_j)2^D)\rceil\); stop at the
first \(j\) with \(n_j\le C(D+1)\).

**(A5) Halving, with an explicit constant (added in the audit).**
\(n_{j+1}\le3D+3\log_2n_j+14\). Take \(C=256\). If \(n_j>256(D+1)\) then
\(3D<n_j/4\) and \(3\log_2n_j+14\le n_j/4\) (true for \(n_j\ge256\)), so
\(n_{j+1}\le n_j/2\).

**(A6) Composition.** If \(\pi_1\) is good for \((W_1,W_3)\) then
\(\pi_1(W_1)\), \(\Lambda^3\pi_1(W_3)\) have the same dimensions, so the
next round applies with the same \(D\) in ambient dimension \(n_1\), and
\(\Lambda^3(\pi_2\pi_1)=\Lambda^3\pi_2\,\Lambda^3\pi_1\).
*Check: correct.*

**(A7) Size.** Round \(j\) has \(2^{n_{j+1}}\) maps, so the composed
family has at most \(2^{\sum_jn_{j+1}}\) members, and
\(\sum_jn_{j+1}\le n_1+n_1/2+\dots\le2n_1=O(D+\log n)\). Final dimension at
most \(256(D+1)\). The fields are built by searching an irreducible
polynomial of degree \(h_j\), within the same bound.
*Check: correct. If \(n\le256(D+1)\) at the start, no round is needed.*

## Use in R008

\(W_1=\sum_jS_j\) (dimension at most \(24t^2\); injectivity on the sum
implies injectivity on each \(S_j\)), \(W_3=\operatorname{im}J\) (dimension
at most \(24t^2\) by Theorem G4), \(D=48t^2\). Target dimension
\(O(t^2)\), family size \(2^{O(t^2)}\operatorname{poly}(n)\).

With this family in step 5
([FPT_STEP5_EXTENSION.md](FPT_STEP5_EXTENSION.md), whose lemmas X1 to X3
do not depend on which good projection is used), the enumeration of
projected errors costs \(2^{O(t^2\cdot t^2)}=2^{O(t^4)}\) and the total
running time is \(2^{O(t^4)}\operatorname{poly}(n)\), the value claimed in
R008.

## Audit outcome

All seven points check. Step 5 of the supplied note (graph lift,
bidegree-\((3,1)\) equations, \(J_X=\Lambda^3\pi\circ J\circ\Phi\))
coincides with Lemmas X1 to X3 written independently in round 317. Not
covered by this audit: the note's reference to an NP-completeness proof
("HARD02"), which is not in the archive. Reviewed by one party (the Claude
session) reading another party's argument; no numerical test yet; novelty
unassessed.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_FPT_STEP4_ALTERNATIVE.md](../audits/AUDIT_FPT_STEP4_ALTERNATIVE.md).
No gap found. Two remarks, neither changes a statement:

1. Recursion (A6, A7): from the second round on, the source space is
   \(K_{j-1}^3\cong\mathbb F_2^{n_j}\), and the polynomial \(p_v\) is formed
   with respect to a fixed \(\mathbb F_2\)-basis of it (for instance the
   coordinates in the monomial basis of \(K_{j-1}\) over \(\mathbb F_2\)).
   Any fixed basis works: (A1) to (A3) hold for every basis of the source.
2. Use in R008: the bound \(\dim\operatorname{im}J\le24t^2\) already
   follows from \(\dim\bigoplus_jS_j^*\le24t^2\); Theorem G4 is not needed
   for the dimension budget, only in step 5 (Lemma X3).

## Auditor revision (2026-12-18, second AI audit, pass 2)

See [audits/AUDIT_FPT_STEP4_ALTERNATIVE.md](../audits/AUDIT_FPT_STEP4_ALTERNATIVE.md),
Pass 2. No gap found; no statement changed. One remark:

3. Number of rounds. A second round is performed only if
   \(3\lceil\log_2(12n2^D)\rceil>256(D+1)\), which forces
   \(\log_2n>80+84D\) (for \(D=0\): \(n\ge2^{82}\)). So for every instance
   that can be written down the construction is: no round if
   \(n\le256(D+1)\), and exactly one round otherwise, with target dimension
   \(n_1\le256(D+1)\) and at most \((24n2^D)^3\) maps. The recursion
   (A5 to A7) is needed only to make the statement \(m=O(D)\) uniform in
   \(n\).
