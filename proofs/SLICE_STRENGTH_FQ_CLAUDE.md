# Slice strength and two-slice strength are NP-hard over every field (R092)

Session result, round 520, PENDING AUDIT. Extends Theorem 4 of Brand-Kaski-Wang, arXiv:2607.02241 (ESA 2026), stated there for
characteristic 0.

## Where characteristic 0 is used in arXiv:2607.02241
Their lower bound (Lemma 8: \(S_{d-1,1}(f)\ge \mathrm{hs}(\max\mathrm{supp} f)\)) passes from "the linear forms of a decomposition vanish on a subspace
\(U\)" to "\(\langle f,u_1\cdots u_d\rangle=0\) for \(u_i\in U\)" through the bilinear form \(\langle X^a,X^b\rangle=a!/d!\) and a polarization identity with factor
\(1/(2^dd!)\); this needs \(\mathrm{char}\,F>d\) (and the text assumes characteristic 0). The upper bound (Lemma 7) and the reductions (Lemmas 9, 10:
hitting set with sets of size \(d-1\); vertex cover) are combinatorial.

## Characteristic-free lower bound
**Lemma.** Let \(F\) be any field and \(f\in F[X_1,\dots,X_q]\) a polynomial whose support, as a set of exponent vectors, contains a multilinear
\(a\) such that no other support element \(b\) satisfies \(b\le a\) in the componentwise order of sorted index sequences (Gale order). If
\(f=\sum_{i\le s}\ell_ig_i\) (formal identity, \(\ell_i\) linear), then some pivot of the reduced echelon basis of \(\mathrm{span}(\ell_i)\) lies in \(a\). In particular, if the support is a
Gale antichain of multilinear monomials, \(S_{d-1,1}(f)\ge\mathrm{hs}(\mathrm{supp} f)\).

*Proof.* Take the reduced echelon basis \(w_j=X_{p_j}+\sum_{r>p_j,\,r\notin P}c_{jr}X_r\) of \(\mathrm{span}(\ell_i)\), \(P=\{p_j\}\), \(|P|\le s\). The ring homomorphism
\(\varphi:F[X]\to F[X_r:r\notin P]\), \(X_{p_j}\mapsto-\sum_rc_{jr}X_r\), fixing the other variables, kills every \(\ell_i\), so \(\varphi(f)=0\). Suppose \(a\cap P=\emptyset\). Every monomial of
\(\varphi(X^b)\) arises from \(b\) by replacing each index of \(b\cap P\) by a strictly larger index; if such a monomial equals the multilinear \(X^a\), then after
sorting \(b_i\le a_i\) for all \(i\), with equality everywhere only if \(b\cap P=\emptyset\), i.e. \(b=a\). By hypothesis no other support element is \(\le a\), so the
coefficient of \(X^a\) in \(\varphi(f)\) is the coefficient \(c_a\ne0\) of \(X^a\) in \(f\): contradiction. Hence every such \(a\) meets \(P\). \(\square\)

No division, polarization or infinite-field assumption is used.

## Theorem (R092)
For every field \(F\), computing \(S_{d-1,1}\) (\(d\ge3\)) and \(S_{d-2,1,1}\) (\(d\ge4\)) of a multilinear polynomial with \(\{0,1\}\) coefficients, given by its monomials,
is NP-hard (formal polynomial identities). Over finite fields the decision versions are in NP (a decomposition has polynomial size for fixed \(d\)),
hence NP-complete.

*Proof.* Use the constructions of arXiv:2607.02241, Lemmas 9 and 10, whose supports are Gale antichains; the upper bounds
(\(S_{d-1,1}\le\mathrm{hs}\), and \(S_{d-2,1,1}\le\mathrm{vc}\) by \(f=\sum_{c\in C}X_cX_{q+1-c}g_c\)) hold over any field; the lower bound is the Lemma above, and
\(S_{d-1,1}\le S_{d-2,1,1}\) trivially (\(\alpha\beta g=\alpha(\beta g)\)). The combinatorial identities \(\mathrm{hs}(\mathrm{supp}f)=\) original hitting-set (resp. vertex-cover) value are
field-independent. \(\square\)

## Computational check
`experiments/s22/r520_slice.py` (`r520_slice.txt`): exact \(S_{2,1}\) over \(\mathbb F_2\) (formal polynomials, squares allowed in the \(g_i\)) by SAT on 12
random hitting-set instances (sets of size 2, \(n=5,7\)): \(S_{2,1}(f)=\mathrm{hs}\) in all 12 (values 1, 2, 3).

## Remarks
The argument is a direct "substitution" version of the Sawin-Tao/Bläser et al. idea and may be known to experts; no priority is claimed
beyond recording a characteristic-free proof. Relevance: the complexity of strength-type invariants over finite fields; no direct P vs NP
consequence.

## Self-audit (round 521)

**Antichain properties, proofs.** Lemma 10 support: for an edge \(u<v\) the sorted monomial is \((u,v,q+1-v,q+1-u)\). If edge \((u',v')\) is componentwise
\(\ge\), then \(u\le u'\), \(v\le v'\), \(q+1-v\le q+1-v'\), \(q+1-u\le q+1-u'\), so \(u=u'\), \(v=v'\). Lemma 9 support (sets listed lexicographically, which is a
linear extension of the componentwise order): the largest element of \(S_i'\) is \(q+1-i\); \(S_i'\le S_j'\) forces \(j\le i\) (last coordinate) and \(S_i\le S_j\)
componentwise, hence \(S_i\le_{\rm lex}S_j\), i.e. \(i\le j\); so \(i=j\). Padding for \(d\ge5\) (two-slice): multiply the monomial of edge \(e\) by \(d-4\) fresh
variables \(Y_{e,1..d-4}\) (indices above all others). Sorted sequences then start with the old 4-tuple, so componentwise comparability forces equal
4-tuples, i.e. the same edge: still an antichain. Hitting sets: a fresh variable hits one monomial only and can be replaced by an endpoint of
that edge, so \(\mathrm{hs}=\mathrm{vc}\) is preserved; the upper bound \(f=\sum_{c\in C}X_cX_{q+1-c}g_c\) is unchanged. (Shared padding variables would be wrong: one
of them would hit every monomial.)

**Computations** (`experiments/s22/r521_audit.py`, `r521_audit.txt`): antichain property confirmed on 300 random instances each for Lemma 9,
Lemma 10 and the padded version; exact \(S_{2,1,1}\) over \(\mathbb F_2\) on 5 Lemma-10 instances (4 vertices): equals the vertex cover number in all 5;
negative control \(f=(x_0+x_1)(x_2+x_3)(x_4+x_5)\): support not an antichain, \(S_{2,1}=1<\mathrm{hs}=2\), so the antichain hypothesis cannot be dropped.

**Scope of the substitution idea.** It needs the decomposition factors of degree 1 (a linear substitution kills them). For \(S_{2,2}\) or full strength the
quotient by quadrics is not a polynomial ring and the argument does not apply as is; R082/R087 use a different (forcing) method there.
