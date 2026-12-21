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

## Generalization: k-slice strength (round 523, R093)

For \(1\le k\le d-1\) let \(S_{d-k,1^k}(f)\) be the least \(s\) with \(f=\sum_{i\le s}\lambda_{i,1}\cdots\lambda_{i,k}g_i\) (\(\lambda\) linear, \(\deg g_i=d-k\)). Trivially
\(S_{d-1,1}\le S_{d-k,1^k}\) (absorb \(\lambda_{i,2}\cdots\lambda_{i,k}\) into \(g_i\)). For a family of index sets, let \(\mathrm{hs}_k\) be the least number of \(k\)-subsets of indices such that
every member contains one of them; then \(S_{d-k,1^k}(f)\le\mathrm{hs}_k(\mathrm{supp} f)\) for \(\{0,1\}\) coefficients (group the monomials).

**Construction.** Hitting set with sets \(S_1,\dots,S_m\subseteq[n]\) of size \(r\ge2\), listed lexicographically; \(Q=kn+m\); copies \(c_t(j)=tn+j\) (\(t<k\));
\(M_i=\{c_t(j):t<k,\,j\in S_i\}\cup\{Q+1-i\}\), \(f=\sum_iX^{M_i}\), degree \(d=kr+1\).

**Antichain.** If \(M_i\le M_j\) componentwise: the last coordinate gives \(j\le i\); the others, sorted, are \(c_0(S)\) then \(c_1(S)\), ..., so \(S_i\le S_j\) componentwise,
hence lexicographically, i.e. \(i\le j\). So \(i=j\).

**Values.** (1) \(\mathrm{hs}(\mathrm{supp}f)=\mathrm{hs}(S_1..S_m)\): a copy \(c_t(j)\) maps to \(j\), and \(Q+1-i\) can be replaced by an element of \(S_i\). (2)
\(\mathrm{hs}_k(\mathrm{supp}f)\le\mathrm{hs}(S_1..S_m)\): for a hitting set \(C\) use the \(k\)-sets \(\{c_0(c),\dots,c_{k-1}(c)\}\), \(c\in C\). Hence, by the substitution lemma,
\[\mathrm{hs}\le S_{d-1,1}(f)\le S_{d-k,1^k}(f)\le\mathrm{hs}_k\le\mathrm{hs},\]
all equal to the original hitting-set value.

**Theorem (R093).** For every field, every \(k\ge1\) and every \(d\ge2k+1\), computing \(S_{d-k,1^k}\) of multilinear \(\{0,1\}\)-coefficient polynomials is
NP-hard (NP-complete over finite fields). For \(d=2k+1\) use \(r=2\) (vertex cover); for larger \(d\) multiply each \(M_i\) by fresh variables of its own,
placed in disjoint blocks above all other indices with block of \(i\) below block of \(j\) for \(i>j\) (this replaces the role of \(Q+1-i\)); antichain and the
values are preserved as above. (For \(k=1\) this is R092's slice strength; for \(k=2\), \(d=4\) R092 already has the twin construction.)

**Checks** (`experiments/s22/r523_kslice.py`, `r523_kslice.txt`): antichain property on 300 random instances (\(k\le3\), \(r\le3\)); exact \(S_{3,1,1}\) over \(\mathbb F_2\)
(\(k=2\), \(d=5\)) equals the vertex cover number on 3 small graphs (values 1, 2, 1).

## Round 524: padding made explicit; d = 2k closed by a mirror construction

**Padding (d > kr + 1).** With \(B=kn\), \(p=d-kr\) and sets listed lexicographically, monomial \(i\) is \(\{c_t(j)\}\cup\{B+p(m-1-i)+j:j<p\}\) (its own block of \(p\) fresh
indices; blocks of larger \(i\) lie lower). If \(M_i\le M_j\): the top \(p\) coordinates are the fresh blocks, so block \(i\) is not above block \(j\), i.e. \(j\le i\); the
remaining coordinates give \(S_i\le S_j\) componentwise, so \(i\le j\). Hitting values as before (a fresh index hits one monomial and can be replaced).

**Mirror construction, d = 2k (k >= 2).** From vertex cover: copy \(t\) of vertex \(j\) is \(tn+j\) for even \(t\), \(tn+(n-1-j)\) for odd \(t\); edge \(e\) gives
\(M_e=\bigcup_{t<k}c_t(e)\), degree \(2k\), no extra variable. Antichain: blocks occupy disjoint index ranges, so sorted sequences are block by block; block 0
gives \(u\le u'\), \(v\le v'\), block 1 gives \(n-1-v\le n-1-v'\), \(n-1-u\le n-1-u'\); hence equality. Values: \(\mathrm{hs}(\mathrm{supp})=\mathrm{vc}\) (copies map back),
\(\mathrm{hs}_k\le\mathrm{vc}\) (the \(k\) copies of each cover vertex). This generalizes the BKW twin construction (\(k=2\)).

**R093 extended:** NP-hard over every field for \(k=1,d\ge3\) and for \(k\ge2,d\ge2k\). The range \(k+1\le d\le2k-1\) (e.g. \(d=k+1\): products of \(d\) linear
forms, the Chow-rank type invariant) stays open; the hitting-set/copy method cannot reach it, since a \(k\)-set of copies of one vertex
together with the other endpoint already needs degree \(\ge2k\) when both endpoints must be coverable.

**Checks** (`r524_audit.py`, `r524_audit.txt`): padded and mirror supports are antichains on 300 random instances each; exact \(S_{3,1,1,1}\) over \(\mathbb F_2\) for the
mirror construction (\(k=3\), \(d=6\)) equals the vertex cover number on 2 small graphs (1 and 2).

## Round 525: Chow rank (d = 3, products of three linear forms): literature and a first attempt

**Literature (web search, round 525).** Chow rank (also product or split rank) is the least number of products of \(d\) linear forms summing to \(f\)
(Torrance, arXiv:1508.05546; Xu-Gnang on the permanent, arXiv:2311.05890). Its noncommutative analogue is NP-hard by reduction from tensor
rank (Arvind-Joglekar-Raja, arXiv:1501.00671, encoding \(\sum A_{ijk}x_iy_jz_k\)). A linear-time algorithm exists for low-rank Chow decompositions in
the generic regime (Blomenhofer-Lovitz, arXiv:2509.10450). I found no NP-hardness result for the commutative Chow rank.

**Why the copy method fails for d = 3.** The chain \(\mathrm{hs}\le S_{2,1}\le\mathrm{rk}_{Ch}\) holds on antichain supports (substitution lemma), but the upper bound
needs, for each cover vertex \(c\), the remaining part of the monomials assigned to \(c\) to be a product of two linear forms. With a shared factor
(e.g. \(f=W\sum_{uv\in E}X_uX_v\)) the support is not an antichain and indeed \(S_{2,1}(f)=1\); with private variables per edge the remaining quadrics do not
factor. Commutative tensor encodings \(f=\sum A_{ijk}x_iy_jz_k\) only give \(\mathrm{rank}(A)/6\le\mathrm{rk}_{Ch}(f)\le\mathrm{rank}(A)\) (the trilinear part of \(\prod_j(a_j+b_j+c_j)\) has up to
6 rank-one terms), not equality. Status: open; recorded in OPEN_PROBLEMS (round 524 entry).

## Round 527: Chow rank versus tensor rank for set-multilinear cubics (data)

Idea (a): if the commutative Chow rank of \(f_A=\sum A_{ijk}x_iy_jz_k\) equals the tensor rank of \(A\) for the tensors in a hardness family (Håstad, tensor
rank NP-hard over finite fields), Chow rank of cubics would be NP-hard over finite fields. Exact SAT over \(\mathbb F_2\) (`r527_chow.py`, `r527_exh2.py`):
**all 255 nonzero \(2\times2\times2\) tensors** have Chow rank = tensor rank (ranks 1: 27, 2: 162, 3: 66; including the W-tensor of rank 3); 10 random
instances agree as well (`r527_chow_n2.txt`). For \(3\times3\times3\) the exact computation did not finish within 9.5 minutes (Chow side in 9 variables).

A proof attempt would have to show that products \(\ell_1\ell_2\ell_3\), whose trilinear parts contain up to 6 rank-one terms, cannot be cheaper than rank-one
tensors after the non-trilinear parts cancel. Over \(\mathbb C\) such inequalities are known to fail in general for symmetric rank versus rank
(Shitov), so equality must use the set-multilinear structure. Status: evidence in the smallest case only.

Idea (b) (hitting-set monomials of degree 3 whose per-vertex parts factor): a vertex \(c\) covering edge \(uv\) must contribute a product of two linear forms
containing the edge's other variables; a rectangle structure forces twins of both endpoints into the monomial, i.e. degree \(\ge4\). Not viable for \(d=3\).

## Round 528: the Chow-rank route reduces to a Comon-type question

For a set-multilinear cubic (a 3-tensor \(T\) viewed as a polynomial), the product rank satisfies \(\mathrm{pr}(T)\le\mathrm{tr}(T)\); Ilten-Teitler (Product ranks of
the \(3\times3\) determinant and permanent, arXiv:1503.00822, Canad. Math. Bull. 2016) use this to transfer product-rank lower bounds to tensor rank
(\(\mathrm{tr}(\det_3)=5\), \(\mathrm{tr}(\mathrm{perm}_3)=4\)). The reverse inequality \(\mathrm{pr}(T)\ge\mathrm{tr}(T)\) for all tensors would make Chow rank of cubics NP-hard
over finite fields (Håstad), but it is a Comon-type statement (product versus multilinear decompositions), and the symmetric analogue
(Comon's conjecture) is false in general (Shitov). I did not find it stated or refuted. Evidence: equality on all 255 nonzero \(2\times2\times2\)
tensors over \(\mathbb F_2\) (round 527). A proof attempt via the cancellation identities (degree types (3,0,0), (2,1,0), ... of \(\sum_s\ell_{s1}\ell_{s2}\ell_{s3}\)
must vanish) gives only \(\mathrm{tr}\le6\,\mathrm{pr}\) directly; no exact argument found.

Decision: stop the Chow-rank attempt (F034) and move to the consolidation manuscript as planned in STATUS_CLAUDE_2026-12-01c.md.

## Round 532: no counterexample to pr = tr in small formats over F2

`r532_prtr.py` (SAT for tensor rank; budgeted SAT for a Chow decomposition with \(\mathrm{tr}-1\) products; any SAT answer is re-expanded):
- \(2\times2\times3\), **all 4095 nonzero tensors** (`r532_223.txt`): tr 1: 63, tr 2: 1050, tr 3: 2982; in every case no Chow decomposition with tr \(-1\)
  products (UNSAT, no budget-outs). So \(\mathrm{pr}=\mathrm{tr}\) for all \(2\times2\times3\) tensors over \(\mathbb F_2\) (with round 527: all \(2\times2\times2\)).
- \(2\times3\times3\), 25 random tensors (`r532_233b.txt`): tr 2 (1) and tr 3 (12) UNSAT for tr \(-1\); 12 of tr 4 over the \(10^5\) budget; 5 of these rerun with
  \(3\cdot10^6\) conflicts: all UNSAT (`r532_233_hard.txt`). No counterexample.
Evidence for the Comon-type statement (F034) in small formats; nothing proved.

## Round 533: attempts at pr >= tr, and where they stop

Write \(f_T=\sum_{s\le r}\ell_{s1}\ell_{s2}\ell_{s3}\), \(\ell_{sj}=a_{sj}+b_{sj}+c_{sj}\) (parts in \(x\), \(y\), \(z\)). Then \(T=\sum_s\sum_{\sigma\in S_3}a_{s\sigma1}\otimes b_{s\sigma2}\otimes c_{s\sigma3}\) and all
other multidegree parts vanish, e.g. \((3,0,0)\): \(\sum_sa_{s1}a_{s2}a_{s3}=0\); \((2,1,0)\): \(\sum_s\sum_{\text{pos}}a\,a\,b=0\).
1. *Flattening.* The derivatives \(\partial_{x_i}f_T\) span a space of dimension \(\mathrm{rank}(T_x)\) (the \(x\)-flattening), and each lies in the span of the \(3r\)
   quadrics \(\ell_{sj}\ell_{sk}\); so \(\mathrm{rank}(T_x)\le3r\). This only gives \(\mathrm{pr}\ge\max\text{flattening}/3\), far from tr.
2. *Substitution (as in R092).* Killing the \(a_{sj}\) by a linear substitution in the \(x\)-variables needs up to \(3r\) independent \(x\)-forms and destroys \(f_T\) unless
   \(n_1\) is large; there is no analogue of a single pivot per product because each product carries three linear factors, all of which may involve \(x\).
3. *Pencils (\(n_1=2\)).* For tensors of format \(2\times m\times m\) the tensor rank is determined by the Kronecker canonical form (Ja'Ja'); a matching lower
   bound for pr would need control of how the \((2,1,0)\)- and \((1,2,0)\)-cancellations interact with the canonical blocks. I could not close it.
Conclusion: no proof; the question "is the product rank of every 3-tensor equal to its tensor rank (over finite fields)" stays open in this project,
supported by exhaustive \(2\times2\times2\), \(2\times2\times3\) data over \(\mathbb F_2\). The Chow-rank hardness route stays paused (F034).

## Round 535: partition rank of set-multilinear 4-tensors over F2

Literature check (2026-12-01): Bläser et al. (SODA 2021) prove NP-hardness of slice rank; Brand-Kaski-Wang (arXiv:2607.02241) treat symmetric slice rank and Naslund partition ranks; no NP-hardness result for full partition rank with d >= 4 was found.

Exact SAT (experiments/s22/r535_prk.py, all 7 split types, all multisets of term types):
- 16 random sparse antichain supports (n = 2, 3): partition rank = slice cover in every case.
- Structured instance T = sum x_a y_b z_{n-1-a} w_{n-1-b}: antichain support, slice cover = slice rank = n (n = 2, 3), partition rank 1. So the antichain lower bound does not survive (2,2) terms (F035).

Consequence: the slice-cover reduction behind R092/R093 does not extend directly to partition rank; a reduction needs supports whose pair projections are "non-product" (no rank-1 matrix pattern across any 2|2 split). Next: test supports built from vertex-cover gadgets with distinct indices in all four groups (no shared pair structure) and search for any (2,2) gain.

## Round 536: partition rank on antichain supports, what replaces the slice cover

All computations exact SAT over F2 (r535_prk.ok), experiments/s22/r536_*.py and .txt.

1. Rectangle-free supports. Lemma candidate "if every 2|2 pair-projection of the antichain support is rectangle-free then prk = slice cover" is FALSE. Counterexample (n=3): the product support minus its diagonal, T = {(a,b,2-a,2-b): a != b}. It is rectangle-free for all three splits, slice cover 3, but prk = 2: the {1,3}|{2,4} flattening is J+I (3x3), which has F2-rank 2. The obstruction is algebraic (flattening rank), not combinatorial. Random rectangle-free antichain supports (n=3: 60, n=4: 80 instances, sizes 6 to 14) showed no gap (r536_rf_*.txt), so gaps are rare unless the support is product-derived.
2. Flattening ranks alone do not explain gaps. Among 460 random and product-derived antichain supports, 16 (n=3) and 4 (n=4) gaps have every 2|2 flattening F2-rank >= slice cover; the optimal decompositions mix slice terms and one (2,2) term (r536_flat_*.txt).
3. Mixed bound U1(T) = min over slice sets C and splits S of |C| + rank_S(T restricted to cells not covered by C) is always an upper bound for prk. It equalled prk on all 580 random and product-derived antichain supports (n=3: 500, n=4: 80; r536_mixed_*.txt).
4. U1 is not exact either: the antichain union of two 2x2 product blocks on different splits ({1,3}|{2,4} and {1,2}|{3,4}), n=4, has slice cover 3, U1 = 3, prk = 2 (types (1,3) + (2,2); r536_two2.txt). Non-antichain random supports (m=3, 300) also give one prk < U1 case.

Consequence for hardness of partition rank (d=4). The value on antichain supports behaves like "slices + sum of flattening ranks over a mixed split decomposition", so a reduction from vertex cover must use gadgets whose every sub-support has full flattening rank across all three 2|2 splits over F_q (e.g. supports where every pair-projection restricted to any residual is a permutation-free, full-rank pattern). Next step: prove prk >= slice cover for supports that are "pair-injective" (each cell determined by any two of its coordinates) and test it by SAT.

## Round 537: pair-injective supports and the copy construction for partition rank

Exact SAT over F2; experiments/s22/r537_*.py and .txt.

1. Pair-injective antichain supports (any two coordinates determine the cell): partition rank = slice cover in all 100 random instances (n=4, |T|=6: 60; n=5, |T|=9: 40; covers 3 to 5). Remark: for such supports every 2|2 flattening is a partial permutation matrix of rank |T| >= cover, consistent with F036 (gaps came from low-rank flattenings).

2. Copy construction. For a 3-tensor T3 put C(T3) = sum_{a,b,c} T3_abc x_a y_b z_c w_c (group 4 is a copy of group 3).
   - Upper bound (proved, any field): prk(C(T3)) <= sr(T3). Lift each slice term: l(x)Q(y,z) -> l(x) * sum Q_bc y_b z_c w_c (a (1,3) term), m(y)R(x,z) likewise, p(z)S(x,y) -> (sum_c p_c z_c w_c) * S(x,y) (a (2,2) term for {3,4}|{1,2}).
   - Partial lower bound (proved, any field): contract group 4 with a vector v whose coordinates are all nonzero (v = all-ones over F2). Every term type except l(w)R(x,y,z) becomes a slice term of the scaled tensor T3 diag_z(v), which has the same slice rank as T3. Hence if some minimal partition decomposition of C(T3) has no term l(w)R(x,y,z) with l(v) != 0 (for some admissible v), then prk(C(T3)) = sr(T3). By the 3<->4 symmetry of C(T3) the same holds with group 3 in place of group 4.
   - Evidence for equality prk(C(T3)) = sr(T3): 200 instances n=2, 60 instances n=3, 60 instances n=4 (sr from 1 to 4), no mismatch.
   - Conjecture C537: prk(C(T3)) = sr(T3) over every field. Consequence: partition rank of 4-tensors is NP-hard over every field where slice rank of 3-tensors is NP-hard (Blaeser et al., SODA 2021), since C is a polynomial-time map. The open step is the type l(w)R(x,y,z) terms in the lower bound.

## Round 538: R094, copy construction gives partition rank = slice rank (proof of C537)

**Theorem (R094).** Let F be any field, T3 in F^a x F^b x F^n, and for k >= 1 let
C_k(T3) = sum_{a,b,c} T3_abc x_a y_b z_c w^1_c ... w^k_c (k copies of group 3; a (3+k)-tensor). Then prk(C_k(T3)) = sr(T3).

*Upper bound.* Lift each slice term of a slice decomposition of T3: l(x)Q(y,z) -> l(x) * sum_{b,c} Q_bc y_b z_c w^1_c...w^k_c, similarly m(y)R(x,z), and p(z)S(x,y) -> (sum_c p_c z_c w^1_c...w^k_c) * S(x,y). Each lift is one partition-rank term and the lifts sum to C_k(T3).

*Lower bound, by induction on k (C_0 = T3, prk = sr for 3-tensors).* Take a decomposition C_k(T3) = sum_{i=1}^r P_i into partition-rank-1 terms. Call P_i *bad* if its bipartition has the block {w^k} alone, i.e. P_i = l_i(w^k) R_i(rest); let t be the number of bad terms. Put K = intersection of ker l_i over bad terms, a subspace of F^n of dimension m >= n - t. Choose an information set I of K (|I| = m, projection of K to coordinates I bijective) and v in K with v_c = 1 for c in I. Contract group w^k with v:
 - a bad term gives l_i(v) R_i = 0;
 - a good term has w^k in a block of size >= 2, so contraction leaves a partition-rank-1 term (or a slice-type term when k = 1) of the remaining groups;
 - C_k(T3) contracts to C_{k-1}(T3 diag_z(v)).
Let S = supp(v), |S| >= m >= n - t. T3 diag_z(v) is T3 restricted to z-indices in S followed by an invertible diagonal change on those indices, so prk(C_{k-1}(T3|_S)) = prk(C_{k-1}(T3 diag_z(v))) <= r - t. Each index c outside S contributes C_{k-1}(T3[:,:,c] z_c) = z_c w^1_c...w^{k-1}_c * T3[:,:,c](x,y), one partition-rank-1 term (block {z} vs {x,y} when k=1; block {z,w^1,...,w^{k-1}} vs {x,y} in general). Hence prk(C_{k-1}(T3)) <= (r - t) + (n - |S|) <= r. By induction sr(T3) = prk(C_0) <= prk(C_{k-1}(T3)) <= prk(C_k(T3)). QED.

**Corollary.** For every d >= 4 and every field F over which slice rank of 3-tensors is NP-hard (Blaeser-Ikenmeyer-Lysikov-Pandey-Schreyer, SODA 2021, via the Sawin-Tao vertex-cover connection), deciding prk(T) <= r for d-tensors over F is NP-hard: T3 -> C_{d-3}(T3) is a polynomial-time reduction preserving the value. Over finite fields the problem is in NP (a decomposition is a polynomial-size certificate), hence NP-complete.

Checks (exact SAT over F2, experiments/s22/r537_copy*.txt, r538_*.txt): d = 4: 320 random + 30 adversarial (T3 supported on z-indices of a random l, Hadamard l(z) o R shape) + 5 dense n = 4; d = 5: 100 (n = 2) + 15 (n = 3). No mismatch. Note the key point was choosing v on an information set of K: this works over F2, where a vector with all coordinates nonzero in K need not exist.

## Round 539: R094 consolidation

- Field scope: Blaeser et al. (SODA 2021) Theorem 1.4 / 5.1 fixes an arbitrary field F; the hard instances are {0,1} tensors on antichain-labelled 3-partite hypergraphs and the argument uses only the Tao-Sawin antichain lemma (field independent). Hence R094's corollary is unconditional: partition rank of d-tensors, d >= 4, is NP-hard over every field, NP-complete over finite fields.
- Self-audit of the induction: (i) k = 1: removing w from a block of size >= 2 leaves a bipartition of {x,y,z} into nonempty blocks, i.e. a slice term; (ii) contraction of C_k(T) with v on w^k equals C_{k-1}(T) with z rescaled by diag(v); (iii) diag(v_c^{-1}[c in S]) on z maps it to C_{k-1}(T|_{z in S}) and partition rank does not increase under factorwise linear maps; (iv) the n - |S| <= t missing z-indices are paid by one term each (blocks {z,w^1..w^{k-1}} | {x,y}). No gap found.
- Symmetric / polynomial version (strength of multilinear forms) not attempted this round; left as a next target.
- Short note: papers/partition_rank_hardness.tex (2 pages).

## Round 540: polynomial (strength) version of R094 and approximation transfer

Let F_T = sum T_abc x_a y_b z_c w_c as a polynomial (all variables distinct), str = strength (fewest products G_i H_i of homogeneous forms of degree >= 1).

1. Proved bounds. str(F_T) <= prk(C_1(T)) = sr(T) (partition terms are products). Conversely, taking the multidegree-(1,1,1,1) component of each G_i H_i gives sum over alpha in {0,1}^4 with |alpha| = deg G_i of G_i^alpha H_i^(1-alpha), at most C(4,2) = 6 partition-rank-1 terms; hence sr(T) = prk(C_1(T)) <= 6 str(F_T). (Same argument for cubics: sr(T) <= 3 str(f_T).)
2. The contraction argument does not transfer directly: substituting w_c -> v_c s and taking the s-linear coefficient turns each product G H into G^(0)H^(1) + G^(1)H^(0), two terms, so it only gives str(f_{T,v}) <= 2(r - t). Exactness for strength remains open (it is a case of the strength versus partition rank question).
3. Evidence (exact SAT over F2 in the polynomial ring, r540_str.py): n = 2: 120 instances (two seeds), (sr, str cubic, str copy) = (1,1,1) x36, (2,2,2) x84; n = 3: 3 instances, all (3,3,3) (SAT at n = 3 takes minutes per instance). Conjecture C540: str(F_T) = sr(T).
4. Approximation transfer (trivial from R094): since T -> C_k(T) preserves the value exactly, any inapproximability factor for 3-tensor slice rank transfers verbatim to partition rank of d-tensors, d >= 4. Literature check: no inapproximability result for slice rank found (only for tensor rank: Swernofsky, APPROX 2018). Route to one: Tao-Sawin gives sr = vertex cover for antichain supports, and vertex cover of 3-partite 3-uniform hypergraphs is hard to approximate (Guruswami-Saket type results); the missing step is an antichain relabelling that preserves vertex cover up to a constant factor.

## Round 541: R095, constant-factor inapproximability of slice rank and partition rank

**Theorem (R095).** There is an absolute constant delta > 0 such that, over every field, it is NP-hard to approximate the slice rank of 3-tensors within factor 1 + delta, and (by R094, which preserves values exactly) the partition rank of d-tensors within 1 + delta for every d >= 4. Explicitly delta = eps/(81 B), where (eps, B) are the gap and occurrence bound of a Gap-3SAT with bounded occurrences and perfect completeness (e.g. E3-SAT with every variable in exactly 5 clauses: satisfiable vs at most (1 - eps) m clauses satisfiable; Feige 1998), so delta = eps/405.

*Ingredients from Blaeser-Ikenmeyer-Lysikov-Pandey-Schreyer (SODA 2021, Section 5).* bom-SAT (each variable once in a 3-clause, twice in 2-clauses) from 3-SAT by copy cycles (Z_1 or not Z_2), ..., (Z_m or not Z_1); hypergraph G_phi with one gadget per variable (18 literal nodes on a cycle with alternating polarity, 18 local hyperedges = consecutive literal pair + private free node, 18 free nodes), clause hyperedges on used literal nodes (2-clauses with a private free W node); antichain labelling (their Lemma 5.3); Tao-Sawin: sr(T_H) = VC(H) for antichain edge sets, any field.

*Gap lemma (new).* For every bom formula phi with n variables: 9n + minUnsat(phi)/3 <= VC(G_phi) <= 9n + minUnsat(phi).
Upper: optimal assignment's 9n true-literal nodes plus one node per unsatisfied clause.
Lower: take a minimum cover S; swap each free node for a literal node of its unique hyperedge (size unchanged). In gadget k the 18 local hyperedges form an 18-cycle on the literal nodes, so |S_k| >= 9 with equality only for the two alternating sets. Call gadget k consistent if S_k contains an alternating set (this defines nu(Y_k)); else arbitrary nu(Y_k). Put ex_k = |S_k| - 9 >= 0, with ex_k >= 1 for inconsistent gadgets. An unsatisfied clause hyperedge is covered by a node of S that is a false literal under nu. In a consistent gadget such nodes are outside the alternating set, so there are at most ex_k of them; in an inconsistent gadget there are at most 3 used literal nodes, <= 3 ex_k. Each literal node lies in at most one clause hyperedge. Hence minUnsat <= unsat(nu) <= 3 sum ex_k = 3(VC - 9n).
*Copy-cycle gap.* If the original 3-CNF psi (m clauses, occurrences <= B) has minUnsat(psi) >= eps m, then minUnsat(phi) >= eps m / B: from an assignment nu' of phi set Z := nu'(Z_1); every 3-clause newly falsified uses a copy disagreeing with Z_1, at most B per variable with inconsistent copies, and each such variable violates at least one cycle 2-clause; so unsat(psi) <= unsat_3(nu') + B unsat_2(nu') <= B unsat(nu').
*Conclusion.* phi has n = 3m variables. YES: VC = 9n. NO: VC >= 9n + eps m/(3B) = 9n (1 + eps/(81 B)). With Tao-Sawin and the antichain labelling, sr(T_{G_phi}) = VC(G_phi); then R094.

*Checks* (r541_gap.py; exact VC by SAT with cardinality constraints, minUnsat by RC2 MaxSAT): 36 bom instances (n = 9 to 33), including 6 unsatisfiable ones (minUnsat = 1, VC = 9n + 1): bounds held in all.

*Dependencies / caveats.* Uses BILPS Lemma 5.3 (antichain labelling; their explicit label formulas contain index typos) and the cycle structure of the gadget as described in their Section 5. No new field assumption.

## Round 542: R095 made self-contained (own antichain labelling)

- Constant-sum labelling lemma: if every edge of a 3-partite 3-uniform hypergraph has a private (degree-one) vertex or lies in a matching M, and no two edges with private vertices share both other vertices, then labels injective per part with all edge sums equal to K exist (fresh powers 4^j, M-edges closed to K, private vertices set to K minus the rest; injectivity by uniqueness of balanced base-4 expansions). Constant sums plus injectivity give an antichain.
- Re-partitioned gadget: literal cycle node c_i in part i mod 3 (positive iff i even), private local free node in the third part, 3-clauses on parts 0,1,2, 2-clauses on parts 0,1 plus private node in part 2; three literal nodes per (part, polarity) per variable. The lemma applies with M = 3-clause edges, so BILPS Lemma 5.3 is no longer needed. Gap lemma unchanged.
- Checks: r542_label.py (8 formulas) and r542_two.py (minUnsat = 2, n = 48): 3-partite, constant sums, injective, antichain, and VC = 9n + minUnsat in all cases.
- Paper papers/partition_rank_hardness.tex extended with the inapproximability section (3 pages).

## Round 543: audit of the Tao-Sawin input to R095; link to Karam's Question 5.2

- Hypothesis check. Karam (arXiv:2311.03344, Prop. 1.3, crediting Sawin-Tao Prop. 4) states: for d >= 2, if the support of T is contained in an antichain (no two distinct support points x <= y coordinatewise), then sr(T) equals the slice covering number of the support; statements are uniform in the field, coefficients only need to be nonzero on the support. BILPS (arXiv:1911.02534, Lemma 8.1) use the same form. Our constant-sum labelling places all edges on the plane x+y+z = K with injective labels per part, which is an antichain, so R095's use is within the hypothesis.
- Exact check (r543_ts.py, F2, all-ones coefficients): random subsets of planes x+y+z = k in [n]^3: n = 3: 200 tensors, n = 4: 60 tensors; sr = slice cover in all.
- Constant in R095: with Feige's E3-SAT-5 (B = 5) delta = eps/405 where eps is Feige's (unspecified small) gap; no better explicit constant derived this round. A direct route from k-partite hypergraph vertex cover hardness (Guruswami-Saket type, factor about k/4 for k = 3 is below 1, useless) does not help; recorded as not pursued.
- Literature link. Karam's Question 5.2 asks whether sparsity conditions on the support make R-ranks (e.g. partition rank) equal a covering number, and notes the Sawin-Tao duality fails for partition rank. Our rounds 535-537 give partial answers for d = 4 over F2: antichain support is not sufficient (F035: product antichain with prk 1, cover n), rectangle-free pair projections are not sufficient (F036: J+I example), while pair-injective antichain supports gave prk = slice cover in all 100 exact instances (round 537). Next: try to prove prk = slice cover for pair-injective antichain supports (a positive answer to a case of Karam's question), or find a counterexample.
- Structured pair-injective test (r543_rs.py): antichain subsets of the Reed-Solomon type code {(a,b,a+b,a+2b) mod p}: p = 3: 40 supports, p = 5: 25 supports (covers up to 5): prk = slice cover in all. Conjecture C543 (a case of Karam's Question 5.2): for 4-tensors with pair-injective antichain support, prk = slice covering number (over every field).

## Round 544: C543, proof attempt and adversarial search

Sawin-Tao mechanism (slice rank). In a decomposition, let V_i be the span of the one-group factors in group i, put in echelon form for the label order; P_i = pivot positions, |P_i| = dim V_i. If a support point s has s_i not in P_i for all i, there are functionals psi_i orthogonal to V_i, supported on {t_i >= s_i}, psi_i(s_i) = 1; contracting with psi_1 x ... x psi_d kills the decomposition but gives T(s) != 0 (antichain). So the pivot slices cover the support.

Attempted extension to (2,2) terms with pair-injective support. Assign each (2,2) term to one side, e.g. M in W_12 for split {1,2}|{3,4}. If one could find a pivot set P_12 of pair positions with |P_12| <= dim W_12 such that every support point has s_i in P_i or (s_i,s_j) in P_ij, pair-injectivity would make each pair pivot cost one slice (it hits at most one support point), giving cover <= prk, i.e. C543. Where it breaks:
1. Product functionals psi_1 x psi_2 cannot be made orthogonal to a general matrix space W_12 (bilinear constraint).
2. With a general functional Phi on x1 (x) x2 (supported on the box B(s1,s2) = {a >= s1, b >= s2}, Phi(s1,s2) != 0, Phi orthogonal to W_12 + V_1 (x) F + F (x) V_2), existence holds iff e_(s1,s2) is not in X|_B. The set of pairs q with e_q in X|_{B(q)} is not bounded by dim X, because the product order on pairs is not total: a vector restricting to e_q on B(q) may have support on pairs incomparable to q. This is exactly the step that is free in one dimension.
3. Terms with the other splits ({1,3}|{2,4}, {1,4}|{2,3}) are not killed by a functional of the form Phi(x1,x2) psi_3(x3) psi_4(x4) at all, so a single contraction cannot handle mixed splits.
Status: no proof. Partial reduction noted: it would suffice to bound, for each split, the number of "box pivots" q (e_q in X|_{B(q)}) that are pair projections of support points by dim X.

Adversarial search (r544_adv.py): maximal antichain subsets (|T| = 13) of codes (a,b,a+b,a+3b) and (a,b,a+2b,a+3b) mod 5, 12 supports with covers 3 to 5: deciding prk <= cover - 1 directly (zero terms allowed), no counterexample. Total exact evidence for C543: 177 instances.

## Round 545: R096, the one-split case of C543

**Theorem (R096).** Let F be any field and T a 4-tensor whose support Z satisfies
 (A) Z is an antichain for the order (lex on (x1,x2) with x1 major, <= on x3, <= on x4): no t != s in Z with (t1,t2) >=_lex (s1,s2), t3 >= s3, t4 >= s4;
 (B) the projection Z -> (x1,x2) is injective.
Then any expression of T as a sum of slice terms (any group) and (2,2) terms of the single split {1,2}|{3,4} has at least sc(Z) terms (slice covering number). Since slices give sc(Z) terms, this restricted rank equals sc(Z).

*Proof.* Lead(Y) for a subspace Y of a coordinate space with a total order = set of maximal nonzero positions of its elements; |Lead(Y)| = dim Y, Lead is monotone under inclusion, and if s is not in Lead(Y) there is a functional Phi orthogonal to Y, supported on {q >= s}, with Phi(s) = 1 (else some y in Y restricts to e_s on {q >= s}, so s = lead(y)). Given a decomposition with r_i slice terms in group i (factor spans V_i) and w terms M(x1,x2)N(x3,x4) (M's span W), let P_i = Lead(V_i), and in the pair space with lex order put X = V_1 (x) F + F (x) V_2 + W. With x1-major lex, Lead(V_1 (x) F + F (x) V_2) = L0 := P_1 x [n] U [n] x P_2 (contains both product lead sets and has dimension |L0|). So Lead(X) = L0 U E with |E| <= w.
Claim: every s in Z has s1 in P_1, s2 in P_2, (s1,s2) in E, s3 in P_3 or s4 in P_4. Otherwise take Phi orthogonal to X supported on pairs >=_lex (s1,s2) with Phi(s1,s2) = 1, and psi_3, psi_4 orthogonal to V_3, V_4 supported upward with value 1 at s3, s4. Contracting T with Phi (x) psi_3 (x) psi_4 gives T(s) != 0 by (A); contracting each term gives 0 (x1-, x2-slice terms by Phi orthogonal to V_1 (x) F, F (x) V_2; (2,2) terms by Phi orthogonal to W; x3-, x4-slice terms by psi_3, psi_4). Contradiction.
Cover: slices {x_i = a}, a in P_i (r_1 + ... + r_4 slices), plus for each q in E the at most one point of Z with (s1,s2) = q (by (B)), one slice each: at most r_1 + r_2 + r_3 + r_4 + w slices. QED.

*Checks* (r545_one.py, exact SAT over F2, terms restricted to types slice and {1,2}|{3,4}): (A)+(B) n = 4: 60 supports; plain antichain + (B) but not (A), n = 3: 80 supports; (A) without (B), n = 3: 80 supports. Restricted rank = cover in all 220, so (A) and (B) may be removable.

*Remaining for C543:* mixed splits. A term M(x1,x3)N(x2,x4) is not killed by Phi(x1,x2) psi_3 psi_4. Next idea: for each support point choose a split adapted to it, or use a functional on all of x1 (x) x2 (x) x3 (x) x4 built from three pair functionals.

## Round 546: R096 strengthened (hypothesis (B) removed), sharpness, two-split evidence

- (B) is unnecessary. In the covering step of R096, an extra lead pair q = (q1,q2) in E may be the (x1,x2)-projection of many support points, but all of them lie in the single slice {x1 = q1}. So the cover bound r_1 + r_2 + r_3 + r_4 + w holds with hypothesis (A) only. R096 now reads: any field, support an antichain for (lex(x1,x2), x3, x4) implies rank_{slices + {12|34}}(T) = sc(Z). SAT: (A) without (B): n = 3: 80, n = 4: 50 supports, no gap (r545_lexnoinj.txt, r546_lexnoinj_n4.txt).
- Sharpness. The F035 tensor sum x_a y_b z_{n-1-a} w_{n-1-b} satisfies (A) and (B) (checked n = 2,3,4), so R096 gives rank n for slices + {12|34} terms, while one {13|24} term gives partition rank 1. Hence no hypothesis about the {1,2} pair alone can control mixed splits.
- Two splits ({12|34} and {13|24}): supports that are lex antichains for both (lex(x1,x2),x3,x4) and (lex(x1,x3),x2,x4): n = 3: 80 supports, n = 4 (with (1,3),(2,4) injective): 50 supports; restricted rank = cover in all (r546_two.py). The F035 tensor violates the second lex condition. Conjecture C546: double-lex antichain implies rank_{slices + {12|34} + {13|24}} = sc. Proof obstruction: the contraction Phi(x1,x2) psi_3 psi_4 does not kill {13|24} terms; contracting x4 first turns both (2,2) types into slice terms of a 3-tensor but with factors depending on psi_4.

## Round 547: R097, partition rank = slice covering number when a 3-coordinate projection is an injective antichain

**Theorem (R097).** Let d >= 3, F any field, T a d-tensor with support Z. If the projection pi of Z onto three of the coordinates (say x1,x2,x3) is injective on Z and pi(Z) is an antichain in [n]^3, then prk(T) = sc(Z), the slice covering number of Z.

*Proof (induction on d).* d = 3: Sawin-Tao. d >= 4: prk <= sc trivially. Take a decomposition of T into r partition-rank-1 terms. Let V be the span of the x_d-factors of the terms whose bipartition has the block {x_d} (r_d of them), P = Lead(V) (|P| <= r_d). For each c not in P there is psi^(c) orthogonal to V with psi^(c)(c) = 1 and support in {c' >= c}; choosing psi = sum lambda_c psi^(c) with lambda chosen in increasing order of c (lambda_c in {0,1} suffices, any field) gives psi orthogonal to V with psi(c) != 0 for every c not in P. Contract x_d with psi: terms with block {x_d} vanish; every other term becomes a partition-rank-<=1 term of the remaining d-1 groups. So T' = T contracted has prk(T') <= r - r_d. Since pi is injective, the projection to x1..x_{d-1} is injective on Z, so T'(t_1..t_{d-1}) = T(t) psi(t_d) with no cancellation; supp T' = projection of Z' = {t in Z: psi(t_d) != 0}, which contains every t with t_d not in P, and supp T' still has injective antichain (x1,x2,x3)-projection. By induction sc(supp T') = prk(T') <= r - r_d. Lift those slices to Z (same groups and values) to cover Z'; the slices {x_d = a}, a in P, cover the rest. So sc(Z) <= r. QED.

Remarks. (1) For d = 4 this proves C543-type covering formulas for all three splits at once, on the class "some 3-projection is an injective antichain". Neither pair-injectivity nor lex conditions are needed. (2) The F035 tensor (support (a,b,n-1-a,n-1-b)) fails it: every 3-projection is injective but not an antichain. (3) The copy tensor C_k(T3) of an antichain-supported T3 satisfies it, recovering R094 for such T3 directly. (4) Positive answer to a case of Karam's Question 5.2 (arXiv:2311.03344) for partition rank in every order d.
Checks: r547_proj.py: d = 4, n = 3: 150, n = 4: 50 supports; r547_d5.py: d = 5, n = 2: 60, n = 3: 8; prk = cover in all (exact F2 SAT). r547_a3.py (stronger hypothesis (A3)): 140 supports, no gap.

## Round 548: R097 audit and sharpness

Audit (each step re-derived):
1. psi^(c): if c is not in Lead(V) (Lead = maximal nonzero positions), then e_c is not in V restricted to {c' >= c} (otherwise some v in V vanishes above c and is nonzero at c, so c = lead(v)); hence a functional on {c' >= c} orthogonal to that restriction with value 1 at c exists; extend by 0.
2. psi = sum lambda_c psi^(c): psi(c0) = lambda_c0 + sum_{c < c0} lambda_c psi^(c)(c0), so lambda_c0 in {0,1} can be chosen with psi(c0) != 0 (works over F2).
3. A term P(B) Q(B') with x_d in B, |B| >= 2 contracts to (P psi)(B minus x_d) Q(B'), both blocks nonempty: partition rank <= 1.
4. Choose x_d outside the three projected coordinates (possible for d >= 4); the projection onto the remaining d-1 coordinates is injective on Z, so T'(t without t_d) = T(t) psi(t_d): no cancellation, supp T' = projection of {t: psi(t_d) != 0}, whose 3-projection is a subset of pi(Z): hypothesis inherited.
5. Slices of supp T' lift to slices of Z covering {t: psi(t_d) != 0}, which contains all t with t_d not in P; {x_d = a}, a in P (|P| <= r_d) cover the rest.
No gap found.

Sharpness (r548_sharp.py, exact F2 SAT, d = 4, n = 3):
- Injectivity cannot be dropped: with an antichain 3-projection but repeated triples, 11 of 120 supports have prk < cover; e.g. Z = {(0,0,1,0),(0,0,1,2),(1,2,0,0),(1,2,0,2)}: T = R(x1,x2,x3) (x) (w_0 + w_2), prk 1, cover 2.
- Given an antichain 3-projection, injectivity is equivalent to Z itself being an antichain (two points with the same triple are comparable). So R097 reads: Z antichain and pi(Z) antichain.
- The antichain 3-projection cannot be replaced by "Z antichain + injective 3-projection": the F035 tensor is in that class with prk 1 < cover n (random sampling of that class, 200 supports, found no gap, so the failure is structured).
- For d = 5 a 4-coordinate injective antichain projection does not suffice: F035 (x) w_0 has prk 1, cover n. The number three is essential (base case Sawin-Tao).

Consequence for hardness. For an antichain-supported 3-tensor T3 (e.g. the labelled gadget of R095), the copy C_k(T3) has support {(a,b,c,c,...,c)} whose (x1,x2,x3)-projection is injective and an antichain, so R097 gives prk(C_k(T3)) = sc = VC(G_phi) directly. This reproves the NP-hardness (R094 corollary) and the 1 + eps/(81B) inapproximability (R095) of partition rank for {0,1} d-tensors without the general R094 contraction lemma.

## Round 549: R098, strength of trilinear forms is at least slice rank; cubic strength is hard to approximate

**Lemma (degeneration).** Let K be an infinite field and f a set-multilinear cubic in three groups X, Y, Z of variables (a trilinear form, viewed as a polynomial on X+Y+Z). If f = sum_{i=1}^r L_i Q_i with L_i linear and Q_i quadratic (arbitrary forms in all variables), then sr_K(f) <= r.
*Proof.* f lies in the ideal of the linear forms L_i, so f vanishes on the subspace W = {L_1 = ... = L_r = 0} of codimension <= r. f is multihomogeneous, so f(g v) = lambda mu nu f(v) for g = (lambda, mu, nu) acting by scalars on X, Y, Z; hence f vanishes on every g W. The set of subspaces on which f vanishes is Zariski closed in the Grassmannian, so it contains the limit W0 = lim_{t -> 0} (t^a, t^b, t^c) W for distinct weights a, b, c. That limit is graded: W0 = A + B + C with A in X, B in Y, C in Z and codim W0 = codim W <= r. For a in A, b in B, c in C, f(a + b + c) = f(a, b, c) (set-multilinear), so the trilinear form vanishes on A x B x C; choosing bases adapted to A, B, C gives a slice decomposition with codim A + codim B + codim C <= r terms.
**Theorem (R098).** For every field F and every set-multilinear cubic f: sr_K(f) <= str_F(f) <= sr_F(f), K the algebraic closure of F (strength = Schmidt rank: fewest products of a linear and a quadratic form). If the support Z of f is an antichain (nonzero coefficients), then str_F(f) = sr(f) = sc(Z) (Sawin-Tao, any field). Consequently, by the R095 gadget (antichain {0,1} trilinear forms with sc = VC(G_phi)), it is NP-hard over every field to approximate the strength (Schmidt rank) of cubic forms within 1 + eps/(81 B); NP-complete over finite fields (exact). The exact NP-hardness was already R092 (S_{2,1} = strength for cubics); the approximation gap and the inequality sr_K <= str are new here (the inequality may be known to experts, e.g. from the Adiprasito-Kazhdan-Ziegler circle of ideas; no priority claimed).
*Checks* (r549_str.py, exact strength over F2 in the polynomial ring): d = 3, n = 3, 60 antichain supports: str = cover in all; d = 4, n = 2, 60 supports with injective antichain 3-projection: str = cover in all (evidence for the quartic analogue of R097 for strength, C549).

## Round 550: R098 audit and literature status; quartic analogue

Audit of the degeneration lemma. (i) {W in Gr : f|_W = 0} is closed: in Plucker/Stiefel coordinates, f vanishing on the span of a basis is the vanishing of all coefficients of f(sum u_j b_j) as a polynomial in u, polynomial in the basis. (ii) For a one-parameter subgroup lambda(t) acting with weights a, b, c (distinct) on X, Y, Z, lim_{t -> 0} lambda(t) W exists in the projective Grassmannian and equals the associated graded of W for the weight filtration, a direct sum of its intersections with weight pieces in a suitable sense; it is a single point of the same Grassmannian, so codimension is preserved; it is lambda-fixed, hence graded (A + B + C). (iii) Works in any characteristic over the algebraically closed K; F-decompositions are K-decompositions. (iv) f(a+b+c) = f(a,b,c): every monomial of f has one variable from each group. No gap.
Literature (honest record). Adiprasito-Kazhdan-Ziegler (arXiv:2102.03659, Remark 1.2) state, without proof and without field assumption, that Schmidt rank <= slice rank always and that they coincide for d <= 3 (trilinear forms); they use this equality in the proof of their Theorem 1.9. So the inequality in R098 (even the equality over the same field) is known. What R098 adds: a short written degeneration proof of the (algebraic closure) inequality, and the consequence that cubic strength inherits the 1 + eps/(81B) inapproximability of R095 over every field. Registry row updated accordingly.
Quartic analogue C549. The degeneration works verbatim when every product has a linear factor (f vanishes on a graded subspace A+B+C+D of codimension <= r, giving slice rank <= r). For (2,2) products f lies in the ideal of quadrics G_i; the torus limit of the variety {G_i = 0} is a multicone of codimension <= r, and the needed statement "a multilinear form vanishing on a multicone of codimension r has partition rank <= r" is a sharp form of the strength versus partition rank problem (codimension one: true, irreducible factors of f are multilinear in disjoint groups). Not resolved. SAT: d = 4, n = 3, 8 R097-type supports (covers 1, 2): str = cover; instances with cover >= 3 did not finish in 9 minutes.

## Round 551: link to an open question (str = prk for multilinear forms) and F2 search

Literature. arXiv:2607.21015 ("Lower bounds on the strength of the determinant", Section 6, Question 6.1) asks whether str(f_T) = prk(T) for every multilinear form T, where f_T is the block-multilinear polynomial (str <= prk always). For d = 3 this is the known equality (AKZ Remark 1.2; R098 writes a proof of the needed inequality). Our C540 and C549 are special cases of Question 6.1 for d = 4 (copy tensors; R097-type supports). A positive answer for those classes would give NP-hardness and 1 + eps/(81B) inapproximability of quartic strength over every field (via R097/R095). Bik-Draisma-Lampert-Ziegler (arXiv:2502.10007) study strength and partition rank under limits and field extensions; Baily-Danelon (arXiv:2610.28792) show non-closedness of bounded strength/partition rank loci.
Search for a counterexample to Question 6.1 over F2 (formal polynomial ring), r551_q61.py, exact SAT for both prk (7 split types) and str (all products of homogeneous forms):
- n = 2 (2x2x2x2), 800 random tensors (densities 0.5, 0.3): (prk, str) = (1,1) x122, (2,2) x678. No counterexample.
- n = 3, 8 random tensors with prk 3: str = 3 in all (each certified by UNSAT of strength 2).
Torus-degeneration attempt for (2,2) products (idea (a)): f lies in the ideal I = (G_1..G_r) of chosen factors and, being torus-homogeneous, in the weight-initial ideal in_w(I); in_w(I) is multihomogeneous with the Hilbert function of I but may need more than r generators, so the cubic reduction does not directly give slice rank <= r. Recorded as the precise obstruction.

## Round 552: R099 (linear-factor case for all d) and structured search for Question 6.1

**R099.** For every d >= 3, every field F (K its algebraic closure) and every set-multilinear form f of degree d in groups X_1..X_d: S_{d-1,1}(f) >= sr_K(f), where S_{d-1,1} is the slice strength (fewest products of a linear form and a degree-(d-1) form, all variables allowed). Proof: identical to R098: f vanishes on {L_i = 0} (codim <= r), on its torus translates (d-group torus), hence on the graded limit A_1 + ... + A_d of the same codimension; f(a_1 + ... + a_d) = f(a_1, ..., a_d) gives a slice decomposition with sum codim A_j <= r terms. Consequences: for antichain-supported f, S_{d-1,1}(f) = sr(f) = sc(Z); with the copy construction (the support {(a,b,c,c,...)} of C_k(T3) is an antichain when supp T3 is) and the R095 gadget, slice strength S_{d-1,1} of {0,1} d-forms is NP-hard to approximate within 1 + eps/(81B) over every field, upgrading the exact hardness R092 to inapproximability.
What remains for full quartic strength: products with deg G = deg H = 2. Substituting w := psi s, the s-linear part of G H is G0 l_H + l_G H0 (two cubic products with linear factors), so contraction plus R098 only gives sr(f_psi) <= #(1,3)-products + 2 #(2,2)-products. No choice of psi kills one of l_G, l_H in general (l_G = M_G psi for an n x 3n matrix M_G, whose kernel can be trivial).
Structured F2 search for Question 6.1 (r552_struct.py, n = 3, exact SAT): sum = 0 mod 3 (27 cells): prk 3, str 3; F035: prk 1, str 1; XOR of three products on the three splits ('mixed3', 21 cells): prk 3, str 3; (a = b) xor (c = d): prk 2, str 2; ab + cd = 1 mod 3: prk 3, str 3. No counterexample.

## Round 553: audit of the R099 consequence chain; factor-2 lemma for quartic strength

Audit. (i) If supp T3 is an antichain, so is the copy support {(a,b,c,c,...,c)}: a coordinatewise comparison of copies restricts to one of the triples. (ii) sc(copy support) = sc(supp T3): a slice {w^j = c} covers exactly the points covered by {z = c}, so covers convert both ways. (iii) The copy polynomial has {0,1} coefficients and is set-multilinear. (iv) Hence YES instances have S_{d-1,1} <= sr = VC = 9n and NO instances S_{d-1,1} >= sr_K = sc >= 9n(1 + eps/(81B)). No gap.

Factor-2 lemma (not registered; evidence of how far the method goes). Let f_T be a set-multilinear quartic whose support Z has an injective antichain (x1,x2,x3)-projection. If f_T = sum_{i in A} L_i H_i + sum_{j in B} G_j H'_j with L_i linear and G_j, H'_j quadrics, then sc(Z) <= 2|A| + 2|B|, so str(f_T) >= sc(Z)/2 = prk(T)/2 (by R097). Proof: V = span of the w-parts of the L_i, P = Lead(V), psi orthogonal to V and nonzero off P (as in R097). Substitute w := psi s and take the s-linear coefficient f_psi (trilinear, support = projection of {t: psi(t4) != 0}, no cancellation). An A-product gives L0 H1 (one product with a linear factor), a B-product gives G0 l_{H'} + l_G H'0 (two). By R098, sr_K(f_psi) <= |A| + 2|B|; Sawin-Tao on the antichain support gives a cover with that many slices; add the |P| <= |A| slices {w = a}, a in P. The general multidegree argument only gives str >= prk/6. A factor-2 bound does not transfer the 1 + delta gap, so it gives no new hardness.

## Round 554: attempts to close the factor 2 for quartic strength

(a) Adaptive contraction group. Contracting group g turns a (2,2) product G H' into one cubic product when one factor has no variable of group g, two otherwise. So the method gives sc(Z) <= r + #{(2,2) products both of whose factors involve every group}. Exactness would follow if one could always rewrite a strength decomposition so that each (2,2) product has a factor avoiding some fixed group; no such normal form is known (and the R097 hypothesis fixes which group, x4, may be contracted).
(b) Torus degeneration of the decomposition. Writing G_j(g_t v) = sum_e t^{a.e} G_j^e(v) and rescaling each product, the multilinear part of f collects G^e H^{e'} with e + e' = (1,1,1,1), but individual products may carry components of lower weight that cancel only in the sum; the limit factors can blow up, so one only gets that f lies in the closure of strength <= r forms, which f already does. Equality of border strength and border partition rank for multilinear forms would suffice, but strength and partition rank loci are not closed in general (Baily-Danelon arXiv:2610.28792), so this route needs new input.
(c) More F2 evidence for Question 6.1: 8 further random 3x3x3x3 tensors with prk 3 (densities 0.4, 0.15): str = 3 in all (r554_q61_*.txt). Total: 800 (n = 2) + 16 random + 5 structured (n = 3), no counterexample.
Literature: no NP-hardness result for full strength of quartics found (search round 554); BKW (arXiv:2607.02241, Theorem 4) cover slice and two-slice strength in characteristic 0, extended to all fields by R092 and to inapproximability by R099.

## Round 555: R100, better inapproximability constants via vertex cover on 3-colourable graphs

**Reduction.** Given a graph G with a proper 3-colouring (colour classes V_0, V_1, V_2), build the 3-partite 3-uniform hypergraph H on parts V_c plus private vertices: for each edge uv (colours c_u != c_v) the hyperedge {u, v, p_uv} with a fresh private vertex p_uv in the third part. Every edge has a private vertex and distinct edges have distinct endpoint pairs, so the constant-sum labelling lemma (round 542) makes the edge set an antichain; T_H is a {0,1} 3-tensor. VC(H) = VC(G): a private vertex in a cover can be swapped for an endpoint, and any cover of G covers H. By Sawin-Tao (any field), sr(T_H) = VC(G).
**Theorem (R100).** Over every field: (i) for every eps > 0 it is NP-hard to approximate sr of {0,1} 3-tensors within 100/99 - eps (round 556 audit: arXiv:1612.00156 Lemma 3.5 states 100/99 - eps for VC on 3-regular graphs, attributing it to Chlebik-Chlebikova); (ii) assuming the Unique Games Conjecture, slice rank is hard to approximate within 4/3 - eps. The same factors hold for partition rank of d-tensors (d >= 4, via R094 or R097, value preserving), strength of cubic forms (R098), and slice strength S_{d-1,1} of d-forms (R099). Sources: (i) vertex cover on 3-regular graphs is NP-hard to approximate within 100/99 (Chlebik-Chlebikova), and 3-regular graphs other than K4 have a 3-colouring computable in polynomial time (Brooks' theorem, constructive); (ii) vertex cover on k-partite graphs with the partition given is UG-hard within 2(k-1)/k - eps (arXiv:1612.00156, Section 3.5), 4/3 - eps for k = 3. This supersedes the constant eps/(81B) of R095 (R095's gap lemma remains a valid alternative route).
*Checks* (r555_graph.py): 40 random 3-partite graphs (parts of size 2 to 4): H 3-partite, constant-sum labels injective, edge set an antichain, VC(H) = VC(G) in all; on the small cases exact F2 slice rank = VC(G).

## Round 556: R100 audit; hypergraph route obstruction

Audit. (1) arXiv:1612.00156 (Section 3, Lemma 3.5) states NP-hardness of approximating vertex cover within 100/99 - eps on 3-regular graphs and 53/52 - eps on 4-regular graphs (Chlebik-Chlebikova), and (Sections 3.5-3.6) UG-hardness within 2(k-1)/k - eps for vertex cover on k-partite graphs with the partition given in the input. R100 now states 100/99 - eps. (2) Brooks' theorem is constructive: a connected cubic graph other than K4 has a 3-colouring found in polynomial time (e.g. Lovasz's proof); K4 components are handled directly (VC 3). (3) Exact value transfers: R094 (prk(C_k(T)) = sr(T)), R097 (prk = sc on copy supports of antichain T), R098 (str = sr = sc on antichain trilinear forms), R099 (S_{d-1,1} = sc) all preserve the value, so multiplicative gaps carry over unchanged.
Hypergraph route (to reach UG 3/2 - eps via vertex cover on 3-partite 3-uniform hypergraphs): an edge with a private vertex encodes only a 2-constraint, and edges without private vertices must form a matching for the constant-sum lemma, so general 3-edges must be simulated by vertex gadgets (cycles of length 2 d_u as in Blaeser et al.), which add an additive term of order sum_u d_u = 3|E|; for the UG-hard instances |E| is a constant times VC, so the multiplicative gap shrinks to 1 + O(gap/degree). No VC-preserving antichain transformation for general 3-partite 3-uniform hypergraphs found; recorded as the obstruction to improving 4/3.

## Round 557: R101, inapproximability factors growing with the order d

**Reduction.** G a graph with a given proper d-colouring (classes V_1..V_d). For each edge uv put the hyperedge with u, v in their colour parts and fresh private vertices in the other d - 2 parts; T_G the {0,1} d-tensor on this support Z.
(a) Every edge has a private vertex, the endpoint pairs are distinct, so the constant-sum lemma (all d coordinates) makes Z an antichain; Sawin-Tao: sr(T_G) = sc(Z) = VC(G) (private slices are swapped for endpoints).
(b) For d >= 4: every edge occupies at most two of the parts 1, 2, 3, hence has a private vertex there; the (x1,x2,x3)-projection is injective (private vertices are distinct) and the constant-sum lemma applied to those three coordinates (closing vertex = a private vertex among parts 1..3; the remaining pairs are distinct: endpoint pairs of a simple graph or pairs containing a fresh private vertex) makes it an antichain. R097: prk(T_G) = sc(Z) = VC(G).
(c) R099 on the antichain support of (a): S_{d-1,1}(f_{T_G}) = VC(G).
**Theorem (R101).** Over every field and for every eps > 0: slice rank of {0,1} d-tensors (d >= 3), partition rank of {0,1} d-tensors (d >= 4) and slice strength S_{d-1,1} of {0,1} d-forms (d >= 3) are UG-hard to approximate within 2(d-1)/d - eps (vertex cover on d-partite graphs with the partition given, arXiv:1612.00156), so the UG factor tends to 2; and NP-hard to approximate within 53/52 - eps for d >= 4 (vertex cover on 4-regular graphs, Chlebik-Chlebikova via arXiv:1612.00156 Lemma 3.5; Brooks gives a polynomial 4-colouring except for K5 components) and 100/99 - eps for d >= 3. (53/52 < 100/99 is smaller, so the NP constant stays 100/99 for all d >= 3; padding a 3-coloured instance with private vertices in further parts keeps the value, so 100/99 - eps holds for every d.) [Auditor annotation, run 318, 2026-12-20: the inequality in this parenthesis is false: 53/52 = 1.0192... is LARGER than 100/99 = 1.0101.... So the theorem as stated gives the NP constant 53/52 - eps for every d >= 4 (and 100/99 - eps at d = 3); 'stays 100/99' undersells it. See the Auditor revision of run 318 at the end of this file.]
Checks (r557_dcol.py, d = 4): 40 random 4-coloured graphs: labels injective, projection injective and an antichain, sc = VC(G) in all; tiny cases: exact F2 partition rank = VC(G).

## Round 558: R101 audit; tightness on the graph class; NP constants

Audit. (1) Three-coordinate constant-sum labels: the closing vertex of each edge is a private vertex in parts 1..3; the other two coordinates in parts 1..3 are either an endpoint pair (u,v) (distinct across edges of a simple graph), or an endpoint plus a fresh private vertex, or two fresh private vertices; in all cases the pair determines the edge, so closing labels are distinct and the balanced base-4 argument gives injectivity per part. (2) sc(Z) = VC(G): every slice through a private vertex covers exactly one edge and can be replaced by a slice through one of its endpoints; slices through endpoints cover exactly the incident edges. (3) arXiv:1612.00156 states UG-hardness within 2(k-1)/k - eps for vertex cover on k-partite graphs with the partition given, for every fixed k (Section 3.5). No gap.
Tightness. On the graph-derived class, sr = prk = S_{d-1,1} = VC(G) for a d-coloured G, and vertex cover on k-partite graphs with given partition has a polynomial (2 - 2/k)-approximation (Hochbaum), so R101 is tight on this class under UGC. On the larger class of antichain-supported tensors (support an antichain for the given index orders), sr = sc = VC of a d-partite d-uniform hypergraph, for which Lovasz's LP gives a d/2-approximation; the UG-hardness of d-partite d-uniform hypergraph VC is d/2 - eps (Guruswami-Saket), but transferring it would need antichain-labellable hard instances (round 556 obstruction). For general tensors no approximation algorithm for slice rank or partition rank is known to us.
NP constants. Beyond 100/99 one needs NP-hardness of vertex cover on graphs of bounded chromatic number with a given colouring. Dinur-Safra (1.36) and Khot-Minzer-Safra (sqrt 2) are for general graphs; Austrin-Khot-Safra give UG-hardness 2 - (2 + o(1)) log log D / log D on degree-D graphs (a D-regular graph is (D+1)-colourable greedily, consistent with R101's UG factor). Whether the 1.36 NP-hardness holds on bounded-degree graphs is left to a literature check.

## Round 559: R102, NP constant 1.36 for large order d

Literature. Awasthi-Charikar-Krishnaswamy-Sinop (arXiv:1502.03316, Corollary 15) state: for triangle-free graphs of bounded degree it is NP-hard to approximate vertex cover within any factor smaller than 1.36 (Dinur-Safra hardness on bounded-degree graphs combined with their triangle-free reduction). Hence for every eps > 0 there is a degree bound D(eps) such that vertex cover on graphs of maximum degree D(eps) is NP-hard to approximate within 1.36 - eps. Such graphs are greedily (D+1)-colourable in polynomial time.
**Theorem (R102).** Over every field, for every eps > 0 there is d0(eps) (one can take d0 = D(eps) + 1) such that for every d >= d0: approximating the slice rank of {0,1} d-tensors, the partition rank of {0,1} d-tensors and the slice strength S_{d-1,1} of {0,1} d-forms within 1.36 - eps is NP-hard. Proof: greedy (D+1)-colouring, then the R101 construction (extra parts receive private vertices, value preserved), Sawin-Tao / R097 / R099. Whether sqrt(2) - eps (Khot-Minzer-Safra) holds on bounded-degree graphs was not found in the literature; if it does, the constant improves accordingly.
Hypergraph route (Sachdeva-Saket d/2 - 1 + 1/(2d) NP-hardness for d-partite d-uniform hypergraph VC): their instances are not of the private-vertex/matching form, and the round 556 obstruction (additive overhead of vertex gadgets proportional to the number of edges) applies; not pursued further.

## Round 560: R102 audit; next direction (Question 6.1 for small strength)

Audit of R102. arXiv:1502.03316, Section 5: Corollary 15 states that for unweighted triangle-free graphs with bounded degrees it is NP-hard to approximate vertex cover within any factor smaller than 1.36; the source is Dinur-Safra (Annals 2005), and the paper notes, attributing it to Dinur-Safra, that their construction produces bounded-degree graphs. R102 stands as stated. The sqrt(2) - eps NP-hardness (2-to-2 games, Khot-Minzer-Safra and coauthors) is stated for general graphs; no bounded-degree version was found, so R102 keeps 1.36.
Next direction chosen: Question 6.1 (str(f_T) = prk(T)) for small values over an algebraically closed field.
- str = 1 iff prk = 1 (any field): factors of a multihomogeneous polynomial are multihomogeneous, and multidegree <= (1,...,1) forces a partition of the groups. (Standard.)
- Plan for str = 2, d = 4: if f = G1 H1 + G2 H2 with all factors quadrics, f lies in I = (G1, G2). For a generic weight w on the four groups, if in_w(G1), in_w(G2) form a regular sequence then in_w(I) = (in_w G1, in_w G2) (Groebner-type criterion for weight orders), and f = in_w(f) = A in_w(G1) + B in_w(G2) with multihomogeneous A, B; multidegree bookkeeping (every component of f has multidegree (1,1,1,1)) makes each nonzero summand a partition-rank-one term, so prk(f) <= 2. Remaining case: the initial forms share a common factor for every generic weight. Next round: make this precise, handle the (1,3) and mixed cases, and test prk <= 2 versus str = 2 exhaustively over F2 on small structured families.

## Round 561: Question 6.1 at strength 2 (d = 4): partial results and evidence

Over K algebraically closed, let f be set-multilinear of degree 4 with f = G1 H1 + G2 H2.
- (1,3)+(1,3) (both products with a linear factor): R099 gives sr_K(f) <= 2, hence prk(f) <= 2. Done.
- If G1, G2 (the chosen factors) share a common factor h, then f is in (h), so f has a proper factor, str(f) = 1 and prk(f) = 1 (factors of a multilinear form are multilinear in disjoint groups). So assume G1, G2 coprime.
- Conditional lemma (weight degeneration). Let w be a generic weight on the four groups (distinct multidegrees get distinct weights), and let (q1, q2) be initial forms of a basis of span(G1, G2) with distinct... (a leading-form basis), each a single multihomogeneous component. If q1, q2 form a regular sequence, then in_w(I) = (q1, q2) for I = (G1, G2) (initial forms of a regular sequence generate the initial ideal), f = in_w(f) = A q1 + B q2, and taking the multidegree-(1,1,1,1) component, each surviving summand is a product of two multihomogeneous forms of complementary 0/1 multidegrees, i.e. partition rank one. So prk(f) <= 2. The same argument covers (1,3)+(2,2) with q1 = the initial form of the linear factor.
- Gap: when for every generic weight chamber the leading-form basis has a common (necessarily linear, multihomogeneous) factor, in_w(I) needs a cubic generator and the count fails. Example where one chamber fails but another works: G1 = x1 y1 + z1 w1, G2 = x1 y2 + z2 w2 (chamber w_x + w_y < w_z + w_w gives the common factor x1, the opposite chamber gives coprime z1 w1, z2 w2). Whether some chamber always works is the open step.
Evidence (r561_str2.py, F2, SAT-sampled strength-<=2 multilinear forms with random prescribed cells, then exact prk): n = 2: 200 forms, n = 3: 40 forms, degree patterns (1,3)+(1,3), (1,3)+(2,2), (2,2)+(2,2): prk <= 2 in all (no counterexample to the strength-2 case of Question 6.1).

## Round 562: the chamber claim is false; refined lemma

Chamber claim ("some generic weight chamber gives a coprime leading-form basis of span(G1, G2)") is false for coprime pairs:
- G1 = x1 y1 + x2 z1, G2 = x1 y2 + x2 z2: only the relative order of the y- and z-weights matters; one chamber gives leading forms x1 y1, x1 y2 (common factor x1), the other x2 z1, x2 z2 (common factor x2).
- Found by r562_chamber.py (150 random coprime pairs over Q, 24 chambers each): G1 = 2 z1^2 - y1 z2, G2 = z1 (z2 - y1 - z1); every chamber fails.
In both examples span(G1, G2) is contained in an ideal generated by two linear forms ((x1, x2), resp. (y1, z1)); then f in (G1, G2) is in (l1, l2), f = l1 C1 + l2 C2 has two products with a linear factor, and R099 gives prk(f) <= sr_K(f) <= 2.
Refined lemma (conjectural, the remaining step for Question 6.1 at strength 2, d = 4): for coprime quadrics G1, G2 such that no weight chamber yields a coprime leading-form basis, span(G1, G2) is contained in (l1, l2) for two linear forms. With it: strength 2 implies partition rank <= 2 for multilinear 4-forms over algebraically closed fields. Supporting evidence: SAT sampling of round 561 (240 forms, prk <= 2 in all) and the two failure examples.

## Round 563: evidence for the refined lemma

r563_fail.py (biased generator: 3-4 variables, 2-3 monomials per quadric, 800 random pairs over Q, 24 chambers each): 17 coprime pairs have no chamber with a coprime leading-form basis; in all 17, the chamber common factors are exactly two pure linear forms h, h' (single variables here) and a Groebner-basis check confirms G1, G2 in (h, h'). Examples: (w2^2 + 2 x1 x2, 3 x1^2 - w2 x1) in (w2, x1); (x1 z1 + 3 x1 z2 + z1^2, 2 x1 x2 + x1 z1 + 3 y2 z1) in (z1, x1).
Sharpened conjecture (Lemma C563): if coprime quadrics G1, G2 have no weight chamber with a coprime leading-form basis, then the common factors of the leading pairs over all chambers span at most a 2-dimensional space of linear forms <h, h'>, and G1, G2 lie in (h, h'). Together with rounds 561-562 this would prove: a multilinear 4-form of strength <= 2 over an algebraically closed field has partition rank <= 2 (Question 6.1 at strength <= 2, d = 4).
Proof idea to pursue: chambers adjacent across a wall differ in one comparison of group weights; the leading component changes only if the minimal multidegree changes; track how the common factor h_w persists or switches across walls and show every component of G1, G2 is divisible by one of the (at most two) factors encountered (extremal components of the pencil's Newton polytope must each contain h or h').

## Round 564: Lemma C563, furthest point reached (time-boxed)

Geometric reformulation. With V = V(G1, G2) (codim 2, degree 4, G1, G2 coprime quadrics) and T = (K*)^4 acting by group scalings, f vanishes on every t V and hence on every flat limit V0 = lim_{t -> 0} lambda(t) V (lambda a one-parameter subgroup in a chamber). V0 is T-stable of codim 2 and degree 4; V0 = V(q1, q2) exactly when the leading forms are a regular sequence (good chamber). In a bad chamber V0 has a linear component V(h, h'') and a residual component of degree 3 (typically a determinantal, non-complete-intersection multicone, whose ideal needs three quadric generators); a multilinear form vanishing only on such a degree-3 component could a priori have partition rank 3, which is why the counting needs the linear component to come from V itself.
What C563 amounts to: if every chamber limit has a linear component, then V itself contains the codimension-2 linear space V(h, h'), i.e. span(G1, G2) is in (h, h'). Proved in the special case where both G_i are multihomogeneous (then the chamber limits are V itself, and a common factor of the leading forms is a common factor of G1, G2, excluded by coprimality). General case: not proved within the time box. Status: C563 open with 17/17 + 2 supporting examples; Question 6.1 at strength 2 for d = 4 remains conditional on C563.
Decision: pause this sub-question; next round turns to consolidating the publishable package (papers/partition_rank_hardness.tex: full proofread, bibliography, consistent numbering) before choosing a new research target.

## Round 565: strength versus partition rank constants (literature) and decision

Literature (search round 565): Bik-Draisma-Lampert-Ziegler (arXiv:2502.10007) and Baily-Lampert (arXiv:2410.00248) bound strength and partition rank over a field in terms of the values over its algebraic closure (polynomial in r, constants depending on d, characteristic 0 or > d); Moshkovitz-Zhu and the recent arXiv:2611.30721 compare partition rank and analytic rank over finite fields (the latter claims equivalence up to a constant depending on d). No bound better than the multidegree bound prk(T) <= max_a C(d, a) * str(f_T) (= 6 for d = 4) relating strength of f_T and partition rank of T was located; Question 6.1 (arXiv:2607.21015) asks for equality.
Assessment: improving 6 needs to control the multilinear part of a single (2,2) product, sum over the three splits of G^a H^{a^c} + G^{a^c} H^a, which generically has flattening rank 2 in each split; exact computations would need n >= 6 per group, beyond our SAT range. Not pursued further.
Decision for next round: geometric rank (Kopparty-Moshkovitz-Zuiddam). For antichain-supported tensors, is GR = slice rank = slice cover? If so, R095-R102 transfer to geometric rank (NP-hardness and inapproximability), and over finite fields possibly to analytic rank bounds.

## Round 565b: geometric rank on antichain supports (new direction)

Geometric rank GR (Kopparty-Moshkovitz-Zuiddam, arXiv:2002.09472): GR(T) = codim of Z = {(x,y): T(x,y,.) = 0}; Q(T) <= GR(T) <= SR(T) (their Theorem 1); GR is monotone under restriction and degeneration (Lemmas 4.2, 5.5); GR(T) = min_j codim{x : rank T(x,.,.) <= j} + j (Theorem 3.1); GR(W) = 2, GR(I_r) = r. Cohen-Moshkovitz (arXiv:2102.04657): SR, GR and analytic rank of 3-tensors agree up to an absolute constant. KMZ give no support-based lower bounds.
Experiment (r565_gr.py): for 25 random {0,1} 3-tensors with antichain support (n = 3), dim Z estimated from exact point counts |Z(F_p)| = sum_x p^(n - rank M_x), p in {13,17,19,23}: the estimate of GR equals the slice cover (1, 2 or 3) within 0.15 in all cases.
Conjecture C565: for 3-tensors with antichain support (nonzero coefficients), GR(T) = SR(T) = slice covering number. Consequence if true: GR is NP-hard to compute and NP-hard to approximate within 100/99 - eps (UG 4/3 - eps) over algebraically closed fields, via the R100 instances (and the analogous d-tensor statements for the multilinear generalization of GR).

## Round 566: C565 evidence (n = 4, graph instances); proof routes

r566_gr.py (point counts over F_7, F_11, F_13; GR estimated as 2n minus the fitted exponent): 12 random antichain supports with n = 4 (covers 2 to 4) and 4 graph instances of the R100 type (private vertex per edge, constant-sum labels): rounded GR equals the slice cover in all 16 (max deviation 0.24, attributable to lower-order terms at small p). Total evidence for C565: 41 instances.
Proof routes considered: (i) KMZ Theorem 3.1 with x-strata: need codim{x : rank T(x,.,.) <= j} >= sc - j; on a coordinate stratum E_S the matrix T(x,.,.) has pattern P_S, and if generic rank = term rank on E_S (no cancellation; the antichain should supply a matching with a unique extremal monomial in the determinant), the bound reduces to Koenig-type covering of P_S plus the x-slices outside S; the non-generic points inside each stratum remain to be controlled. (ii) Groebner degeneration of I = (f_c) with a weight making each f_c have one leading monomial gives only codim >= vertex cover of the leading bipartite graph, which can be smaller than sc; further initial monomials from S-pairs are needed. (iii) Lower bounds via monotonicity under restriction and additivity under direct sums (KMZ Lemmas 4.2, 4.3) give GR >= matching number, not the cover. None completed this round.

## Round 567: R103, geometric rank of the graph instances equals vertex cover; hardness of geometric rank

Setup (R100 instances). G a graph with a proper 3-colouring V1, V2, V3. T_G has one cell per edge: an edge uv between V1 and V2 gives the cell (x_u, y_v, z_{p_uv}) with a private z-index; an edge uw (V1-V3) gives (x_u, y_{p_uw}, z_w); an edge vw (V2-V3) gives (x_{p_vw}, y_v, z_w). Over an algebraically closed field, Z = {(x,y): T_G(x,y,.) = 0} is cut out by
 f_{p_uv} = x_u y_v (edges in E12), and f_w = sum_{u in V1, uw in E} x_u y_{p_uw} + sum_{v in V2, vw in E} x_{p_vw} y_v (w in V3);
all other z-indices give no equation.
**Theorem (R103).** GR(T_G) = VC(G).
*Proof.* Stratify Z by A = {u in V1 : x_u = 0} and B = {v in V2 : y_v = 0}; the equations f_{p_uv} force A, B to cover E12. On the stratum S_{A,B} (x_u != 0 for u in V1 minus A, y_v != 0 for v in V2 minus B), each f_w is linear in the private variables y_{p_uw}, x_{p_vw}, each of which occurs in no other equation; its coefficients are x_u (u in V1 minus A) and y_v (v in V2 minus B). So f_w imposes exactly one independent condition if w has a neighbour outside A cup B, and is identically zero otherwise. Hence S_{A,B} is nonempty of codimension |A| + |B| + |W(A,B)|, W(A,B) = {w in V3 : N(w) not inside A cup B}. Minimizing over (A, B) covering E12: A cup B cup W(A,B) is a vertex cover of G (edges at w with an endpoint outside A cup B have w in W), and conversely an optimal cover C gives A = C cap V1, B = C cap V2 with W(A,B) inside C cap V3. So codim Z = min codim S_{A,B} = VC(G). QED.
**Corollary.** Computing geometric rank of {0,1} 3-tensors (over C or any algebraically closed field) is NP-hard; approximating it within 100/99 - eps is NP-hard and within 4/3 - eps is UG-hard (the R100 sources: vertex cover on cubic graphs with Brooks colouring; vertex cover on 3-partite graphs with the partition given). No antichain hypothesis or Sawin-Tao is needed here. Literature check (round 567): no NP-hardness result for geometric rank was found. This also proves C565 for the graph instances; C565 in general remains open.
Consistency: r566_gr.py point-count estimates on graph instances agree with VC(G).

## Round 568: R103 audit by exact counting; R104, analytic rank

Audit of R103 (r568_count.py). The equations come only from z-indices that occur in cells: private z-indices p_uv (edges V1-V2), giving x_u y_v, and vertices w in V3, giving f_w; every private x- or y-variable occurs in exactly one cell, hence in exactly one f_w. On a stratum (A, B) a nonzero linear form in fresh variables has exactly a 1/q fraction of zeros, so |Z(F_q)| = sum over (A,B) covering E12 of (q-1)^{|V1-A|+|V2-B|} q^{F - |W(A,B)|}, F the number of private x/y variables. Brute-force counts over F_2 and F_3 for 20 random small graph tensors agree with this formula in every case. Dimension = max over finitely many strata (each a locally closed set of the stated dimension), so R103 stands.
**Theorem (R104).** Let AR_q(T) = N - log_q |Z(F_q)| be the analytic rank (Gowers-Wolf; N = number of x and y coordinates). For the R100 graph tensors, with n12 = |V1| + |V2|:
 VC(G) - n12 log_q 2 <= AR_q(T_G) <= VC(G) + n12 log_q(q/(q-1)).
Proof: every stratum term is at most q^{N - (|A|+|B|+|W(A,B)|)} <= q^{N - VC(G)} and there are at most 2^{n12} strata; the optimal stratum alone contributes at least (1 - 1/q)^{n12} q^{N - VC(G)}.
**Corollary.** For graphs of maximum degree D without isolated vertices, n12 <= |V| <= 2 D VC(G), so AR_q(T_G) = (1 +- O(D / log q)) VC(G). Hence for every c < 100/99 (resp. c < 4/3 under UGC, c < 1.36 via bounded-degree Dinur-Safra with D = D(c)) there is q0(c) such that for every prime power q >= q0 it is NP-hard (resp. UG-hard) to approximate the analytic rank of {0,1} 3-tensors over F_q within c. (For cubic graphs D = 3.) Literature: Moshkovitz-Zhu and arXiv:2611.30721 relate AR and partition rank up to constants; no hardness result for analytic rank was found. [Auditor annotation, run 164, 2026-12-11: two parts of this Corollary do not follow as written; see G1 (c < 4/3 under UGC: the bounded-degree hypothesis is not in the quoted source; repaired without any degree bound) and G2 (c < 1.36 for 3-tensors: OPEN GAP, the bounded-degree instances are not 3-coloured) in the Auditor revision of run 164 at the end of this file.]
Limitation: for small fixed q (e.g. q = 2) the additive error n12 log_q 2 is of the order of VC and the method gives nothing; padding by direct sums does not help (AR and VC are both additive).

## Round 569: R105, analytic rank over every fixed finite field (restriction of scalars)

**Lemma (restriction of scalars).** Let Q = q^m, T a 3-tensor over F_Q, and T' the F_q-trilinear form T'(x,y,z) = Tr_{Q/q}(T(x,y,z)) on F_Q^n = F_q^{mn} (entries Tr(T_abc e_i e_j e_k) for an F_q-basis (e_i) of F_Q). Then T'(x,y,.) = 0 iff T(x,y,.) = 0 (the trace form is nondegenerate), so Z(T') = Z_{F_Q}(T) and AR_q(T') = m AR_Q(T).
Check (r569_ext.py, q = 2, m = 2): for 7 small graph tensors, |Z(T', F_2)| equals |Z(T, F_4)| (the latter from the R104 stratum formula) and AR_2(T') = 2 AR_4(T) to machine precision.
**Theorem (R105).** For every fixed finite field F_q and every c < 100/99 (c < 4/3 under UGC, c < 1.36 via bounded-degree Dinur-Safra), approximating the analytic rank of 3-tensors over F_q (entries in F_q) within c is NP-hard (resp. UG-hard). [Auditor annotation, run 164, 2026-12-11: the clause 'c < 1.36 via bounded-degree Dinur-Safra' is not supported for 3-tensors (G2, OPEN GAP as stated; an order-d version is in note N6); the clause 'c < 4/3 under UGC' holds after the repair G1. See the Auditor revision of run 164 at the end of this file.]
Proof: take T_G from a bounded-degree (degree D) instance and T' = restriction of scalars from F_{q^m}. By R104 at Q = q^m: m VC(G) - n12 log_q 2 <= AR_q(T') <= m VC(G) + n12 log_q(Q/(Q-1)), and n12 <= 2 D VC(G); so AR_q(T') = m VC(G)(1 +- O(D/m)) and a constant m = m(c, D, q) makes the relative error smaller than any fixed eps. T' is computable in polynomial time for constant m.

## Round 570: audit of R104-R105; R106 (geometric rank for order d); literature

Audit. (i) Normalization: bias(T) = E_{x,y,z} chi(T(x,y,z)) for a nontrivial additive character chi of F_q (chi = e(Tr_{F_q/F_p}(.)/p) for non-prime q); summing over z gives bias = |{(x,y): T(x,y,.) = 0}| / q^N with N = dim of the x and y spaces, so AR = N - log_q |Z|, our convention. For T' = Tr o T over F_q the same identity holds with N' = mN. (ii) Isolated vertices: an isolated u in V1 contributes the factor (q-1) + 1 = q to every term, i.e. no error; so n12 may be taken over non-isolated vertices, and for a graph without isolated vertices |V| <= 2|E| <= 2D VC(G). (iii) T' entries Tr(T_abc e_i e_j e_k) are computable in time poly(n, m, log q) for constant m. No gap.
**R106 (geometric rank, order d).** For the R101 tensors (d-coloured graph, d-2 private vertices per edge) and GR_d(T) = codim{(x_1..x_{d-1}) : T(x_1, ..., x_{d-1}, .) = 0}: GR_d(T_G) = VC(G). Proof sketch: equations come from z-indices (last group): a private z-index of an edge uv gives the monomial x_u x_v times its d-3 private x-variables; a vertex w of the last colour gives f_w = sum over edges uw of x_u times the d-2 private variables of that edge, each private variable occurring in one monomial only. Stratify by the vanishing pattern of the vertex coordinates (and private coordinates): setting a private coordinate to zero covers only its own edge at cost 1, never better than an endpoint; on a stratum f_w is a nonzero polynomial in fresh variables iff w has a live neighbour, imposing codimension 1. Minimizing gives VC(G). Consistency check (r570_d4gr.py, d = 4, F_5, F_7, F_11 point counts): rounded GR estimates equal VC(G) on 15 tiny instances (estimates noisy because product equations have about d/p zeros). Consequence: GR of order-d tensors is UG-hard within 2(d-1)/d - eps and NP-hard within 100/99 - eps (1.36 - eps for large d).
Literature (round 570): Juvekar's survey of tensor rank notions (2022, hosted at rochester.edu) states that exact or approximate hardness results for the non-traditional notions (slice, partition, analytic, geometric rank) were open; Blaeser et al. settled exact slice rank. No hardness result for geometric or analytic rank was found.

## Round 571: complete proof of R106

Setting. G with a proper d-colouring V_1..V_d (d >= 3), T_G the d-tensor with one cell per edge (endpoints in their colour groups, fresh private coordinates in the other d-2 groups). Z = {(x_1..x_{d-1}) : T_G(x_1, .., x_{d-1}, .) = 0} over an algebraically closed field; N = number of coordinates in groups 1..d-1. For an edge e write m_e for the product of its d-1 coordinates in groups 1..d-1. Equations: m_e = 0 for every edge e with no endpoint in V_d (its last coordinate is private), and f_w = sum_{e at w} m_e for w in V_d. Each private coordinate occurs in exactly one m_e.
Lemma. codim Z = VC(G).
Proof. Stratify by the exact zero set S of coordinates (S-coordinates zero, all others nonzero); the stratum has dimension N - |S|. Fix S with Z meeting the stratum. Then S meets every m_e with e avoiding V_d. For w in V_d let L(w) be the edges at w whose m_e has no coordinate in S (surviving terms). On the stratum f_w = sum_{e in L(w)} m_e: if |L(w)| = 1 it is a nonvanishing monomial (impossible on Z), so |L(w)| = 0 or >= 2; if |L(w)| >= 2, f_w is linear in a private coordinate p of one surviving edge with nonvanishing coefficient, and the conditions for different w involve disjoint private coordinates, so Z cap stratum has codimension exactly #{w : |L(w)| >= 2} in the stratum (nonempty: choose the other terms with nonzero sum and solve for p != 0).
Lower bound: build C = (vertices whose coordinate is in S) + {w : L(w) nonempty} + (for each edge hit only through a private coordinate in S, one endpoint, charged to that private coordinate). C is a vertex cover: an edge avoiding V_d is hit by S at an endpoint or at a private coordinate; an edge at w in V_d either survives (w in C) or is hit by S. |C| <= |S| + #{w : L(w) nonempty}, so the codimension of every nonempty piece is >= VC(G).
Upper bound: from a minimum cover C, let S = coordinates of the cover vertices outside V_d, plus, for each w in C cap V_d with exactly one surviving edge, one private coordinate of that edge (cost 1 instead of w). The resulting piece is nonempty of codimension |C|. QED.
So GR_d(T_G) = VC(G), and R106 holds as registered.

## Round 572: subrank of the graph tensors

Literature: the computational complexity of subrank is essentially unexplored ("not much is known about the complexity of computing subrank, asymptotic subrank and asymptotic rank", Christandl-Vrana-Zuiddam circle, arXiv:1905.03148); no NP-hardness result for subrank was found.
Lower bound (proved): Q(T_G) >= nu(G), the matching number. For a matching M, restrict each factor to the coordinates of the edges of M (endpoints and the private index); a cell of T_G lies in this box only if its private index is chosen, i.e. only cells of M, which are pairwise disjoint in every coordinate; the restriction is the unit tensor of size |M|.
Upper bound: Q <= GR(T_G) = VC(G) (KMZ + R103), so nu(G) <= Q(T_G) <= VC(G) <= 2 nu(G).
Exact F_2 subrank by SAT (r572_subrank.py, restrictions A, B, C over F_2): triangle (nu 1, VC 2): Q_F2 = 1; C5 (2, 3): 2; path P3 (1, 1): 1; triangle plus pendant (2, 2): 2; two disjoint triangles (2, 4): 2. In all cases Q_F2 = nu(G).
Conjecture C572: Q(T_G) = nu(G) over every field (the triangle tensor is W-like: GR 2, subrank 1). If true, subrank of this family is polynomial-time computable, so these instances do not give subrank hardness; a different family (e.g. free tensors whose subrank equals an induced matching number) would be needed. Direction paused.

## Round 573: subrank via 'diagonal plus edge cells' families fails

Candidates T_H = sum_v e_v^{(x)3} + edge cells (indices = vertices of H), so that every independent set gives a diagonal restriction (Q >= alpha(H)). Exact F_2 subrank by SAT (r573_alpha.py, r573_alphaE.py):
- symmetric edge cells (u,v,v)+(v,u,u), (u,v,u)+(v,u,v), (u,u,v)+(v,v,u): K2, K3, K4 give Q = 1 = alpha, but P3, C4, C5 give Q = n (3, 4, 5), far above alpha (2, 2, 2);
- one oriented cell per edge ((u,v,v) or (u,v,u) with u < v): the tensor is triangular with invertible diagonal, and Q = n in all tests.
Lesson: tensors that are a unit tensor plus a sparse perturbation tend to have full subrank (triangular perturbations are removed by restriction; over F_2 even symmetric ones often are), so subrank cannot track alpha in this way. Recorded as F037; the subrank direction is paused (see also C572).

## Round 575: R107, geometric rank = vertex cover on the private-vertex/matching class

Class. H a 3-partite 3-uniform hypergraph (parts X, Y, Z) in which every edge has a private vertex (degree one) or belongs to a matching M; T_H = sum_e c_e x_{e_1} y_{e_2} z_{e_3} with nonzero coefficients. (This is the class of the constant-sum labelling lemma and contains the R100 graph tensors and the BILPS-type 3-SAT gadget.)
**Theorem (R107).** GR(T_H) = VC(H).
Proof. Z = {(x,y) : T_H(x,y,.) = 0} is cut out by f_c = sum_{e : e_3 = c} c_e x_{e_1} y_{e_2}, c in Z. If c is the private vertex of an edge, f_c is a monomial. If c is not private, every edge at c is an M-edge (at most one, since M is a matching) or has a private x- or y-coordinate, which occurs in no other edge. Stratify by the exact zero set S of the x- and y-coordinates; let L(c) be the edges at c with both coordinates outside S. On the stratum, f_c restricted is a nonvanishing monomial if |L(c)| = 1 (empty piece), vanishes if L(c) is empty, and if |L(c)| >= 2 some surviving edge has a private coordinate p, so f_c = 0 can be solved for p (with p != 0 after choosing the remaining terms with nonzero sum); distinct c use distinct private coordinates. Hence every nonempty piece has codimension |S| + #{c : |L(c)| >= 2}.
Lower bound: C = (non-private vertices with coordinate in S) + (for each private coordinate in S, one non-private vertex of its edge) + {c : L(c) nonempty} is a vertex cover (an edge with a coordinate in S is hit; otherwise it survives at its z-vertex c, which is non-private since a private c would give a nonvanishing monomial), and |C| <= codimension.
Upper bound: take a minimum cover without private vertices (swap them for another vertex of their edge); S = its x- and y-vertices; for each z-vertex c of the cover with |L(c)| = 1 put a coordinate of the surviving edge into S instead. The resulting piece is nonempty with codimension <= VC(H). QED. [Auditor annotation, run 164, 2026-12-11: as written (one pass, 'a coordinate of the surviving edge') this step can produce an empty piece; it must be iterated. See G3 in the second Auditor revision of run 164 at the end of this file. The theorem is not affected.]
Consequences: (1) C565 (GR = sc) holds on this whole class (sr = VC by Sawin-Tao after the constant-sum labelling); (2) the 3-SAT gadget of R095 also gives GR hardness; (3) GR = SR on these instances.
Checks (r575_class.py): 25 random members of the class (one matching edge plus 1-3 private-vertex edges, random coefficients 1..4), GR estimated from exact counts over F_5, F_7, F_11: rounded GR = VC(H) in all (max deviation 0.20).

## Round 576: R107 audit; C565 is false in general (Levi-Civita tensor)

R107 audit. Edge cases checked: an edge with two private vertices (if its z-vertex is private, f_c is a monomial and the edge must be hit by S); a fully private edge (any of its coordinates may be put into S in the upper bound, at cost 1); a non-private z-vertex whose only edge is the matching edge (|L(c)| <= 1, so nonempty pieces need L(c) empty); matching-edge vertices shared with private-vertex edges (handled because S ranges over all x/y coordinates); a z-vertex with |L(c)| >= 2 always has a surviving edge with a private x/y coordinate (at most one matching edge at c, and c is not private). Coefficients only need to be nonzero. No gap.
**F038: C565 fails for special coefficients.** The Levi-Civita tensor eps = sum over permutations s of {0,1,2} of sign(s) x_{s1} y_{s2} z_{s3} has antichain support (the six permutations, constant sum 3), sr = sc = 3 by Sawin-Tao, but T(x,y,.) = x cross y vanishes exactly on pairs of parallel vectors, a 4-dimensional variety, so GR(eps) = 6 - 4 = 2. Exact counts (r576_eps.txt): log_p |Z| = 4.11, 4.07, 4.04, 4.03 for p = 5, 7, 11, 13. Found by r576_c565.py: an integer coefficient vector that is generic over Q reduces mod 17 to a scaling of eps (cyclic/anticyclic coefficient product ratio = -1 mod 17), giving GR = 2 at p = 17 and GR = 3 at other primes. Over other random coefficient vectors and supports outside the R107 class (15 instances, p in 17, 19, 23), GR = sc except for this phenomenon.
Refined conjecture C576: for an antichain support and generic coefficients, GR = sc (R107 shows that on the private-vertex/matching class every nonzero coefficient vector works). The hardness results R103-R107 are unaffected (their instances lie in the R107 class).

## Round 577: C576, a sub-support lower bound (R108) and its limits

Semicontinuity. For a fixed support Z the coefficient vectors c with GR(T_c) <= r form a Zariski-closed set (GR is monotone under degeneration, KMZ Lemma 5.5; concretely, the fiber dimension of {(c,x,y): T_c(x,y,.) = 0} over c is upper semicontinuous), so the generic value GR_gen(Z) is the maximum over all coefficient vectors, and setting coefficients to zero is a specialization.
**R108.** For every support Z, GR_gen(Z) >= max{VC(Z') : Z' subset Z in the private-vertex/matching class}. In particular, if Z contains a class member Z' with VC(Z') = sc(Z), then C576 holds for Z (GR_gen = sr = sc for antichain Z). Proof: specialize the coefficients outside Z' to 0 and apply R107 to Z'.
Example: the Levi-Civita support contains the matching {(0,1,2),(1,2,0),(2,0,1)} (VC 3), so its generic GR is 3, while the special coefficients of the Levi-Civita tensor give 2 (F038).
Limits (r577_sub.py): for random antichain supports, the bound reaches sc in 187 of 200 cases (n = 3) and 49 of 60 (n = 4); in the remaining cases it falls short by 1. For two such gap supports with n = 3 (e.g. {012, 021, 102, 110, 201}), point counts with random coefficients over F_23, F_29, F_31 (r577_gapgr.py) give GR approximately 2.96, i.e. 3 = sc, so C576 survives and the sub-support bound is not sharp there.

## Round 578: R109 (class W) and improved coverage for C576

Class W: supports Z for which some part g (playing the role of z) satisfies (P): every g-vertex c is private (degree one) or at most one edge at c has no private coordinate in the other two parts.
**R109.** GR(T_Z) = VC(Z) for every Z in W and all nonzero coefficients. Proof: the R107 argument uses only (P): on a stratum with |L(c)| >= 2 at a non-private c, at most one surviving edge lacks a private coordinate, so one can solve for a private coordinate; private coordinates belong to one edge, so different c are independent; the lower-bound charging and the upper-bound adjustment (replace c by a coordinate of its unique surviving edge when |L(c)| = 1; swap private vertices out of the cover, or use a private coordinate if the edge is fully private) are unchanged. GR is symmetric in the three factors (KMZ Theorem 3.2), so any part may be distinguished.
Coverage of R108 with W (r578_W.py): the bound max{VC(Z') : Z' subset Z, Z' in W} reaches sc(Z) for 199/200 random antichain supports with n = 3 and 57/60 with n = 4 (previous class: 187/200, 49/60). Remaining n = 3 gap: the plane {(a,b,c) : a+b+c = 2} in [3]^3 (sc 3, best 2); point counts with random coefficients over F_29, F_31, F_37 give GR approximately 2.98, so C576 holds there too (r578_gapgr.py). Remaining n = 4 gaps (3 supports) recorded in r578_n4.txt.

## Round 579: remaining C576 gap supports

Plane P = {(a,b,c) in [3]^3 : a+b+c = 2}. The torus (scalings of x, y, z) acts on the six coefficients with a character lattice of rank 6, so generic coefficients are equivalent to all ones, i.e. truncated polynomial multiplication: T(x,y,.) = 0 iff x(t) y(t) = 0 mod t^3 for x(t) = x_0 + x_1 t + x_2 t^2, y(t) likewise. Over a field this holds iff v(x) + v(y) >= 3 (v = t-adic valuation), and the locus with v(x) = i has dimension (3 - i) + i = 3; hence dim Z = 3 and GR = 3 = sc. Exact.
n = 4 gap supports (r579_gap4.py, random coefficients, F_13, F_17, F_19): GR estimates 2.95, 3.92, 3.92 against sc = 3, 4, 4. No counterexample to C576 among tested supports.

## Round 580: asymptotic subrank of graph tensors; powers of geometric rank (R110)

Tool. Strassen (Str91 Lemma 5.1, Prop 5.4; restated in Christandl-Vrana-Zuiddam arXiv:1709.07851 Thm 4.4, Cor 4.5): if a 3-tensor f has a tight support Phi (injective u_i : I_i -> Z with u_1+u_2+u_3 = 0 on Phi), then Q~(f) = max_{P in P(Phi)} min_i 2^{H(P_i)}. CVZ: for tight tensors asymptotic slice rank equals asymptotic subrank.
The constant-sum labelling lemma (R100 construction) is exactly a tightness certificate, so for the R100 graph tensors
  Q~(T_G) = asymptotic slice rank(T_G) = 2^{h*(G)},  h*(G) = max_P min_i H(P_i)  (P over edges),
a concave maximization, solvable to additive accuracy eps in time poly(|G|, log 1/eps). [Auditor annotation, run 319, 2026-12-20: h*(G) is a function of the tensor T_G, that is of G TOGETHER WITH its proper 3-colouring (the colouring decides in which part each private index sits), not of G alone. Path with 4 edges: h* = 3/2 for the colouring of the example below, h* = 1 for the 2-colouring; C_6: log2 3 + 1/3 for the cyclic colouring, log2 3 for the 2-colouring. The same holds for SR(T_G (x) T_G) (path: 6 against 4). The cycle formula of round 582 is for the cyclic colouring. No theorem is affected. See M1 of the Auditor revision of run 319 at the end of this file.]

Example T (path with 4 edges, 3x3x3, four 0/1 terms):
  T = x_{v0} y_{v1} z_{p01} + x_{p12} y_{v1} z_{v2} + x_{v3} y_{p23} z_{v2} + x_{v3} y_{v4} z_{p34}.
Tight: labels v0=0, p12=1, v3=2; v1=0, p23=-1, v4=1; p01=0, v2=-1, p34=-3 (all sums 0, injective per part).
(a) sr(T) = GR(T) = Q(T) = 2: the slices at x_{v3}, y_{v1} cover, and {e1, e4} is an induced matching (Q >= 2); Q <= GR <= sr.
(b) Q(T (x) T) >= 6: the six support elements listed in experiments/s22/r580_verify.txt pairwise differ in all three coordinates and are the only support elements in the product of their coordinate sets, so restriction gives the unit tensor <6>. (No induced matching of size 7; n = 3: induced matching of size 14 > 8.)
(c) Hence GR(T (x) T) >= 6 > 4 = GR(T)^2 and sr(T (x) T) >= 6 > sr(T)^2, over every field.
(d) Uniform P gives H(P_i) = 3/2 for all i, so Q~(T) >= 2^{3/2}; numerically h* = 1.5000 (Clarabel), so lim GR(T^n)^{1/n} >= 2^{3/2} > GR(T) = 2. [Auditor annotation, run 165: h* = 3/2 exactly, by hand: see N1 of the Auditor revision of run 165 at the end of the file.]
KMZ show GR is not submultiplicative across different factors (matrix multiplication factored as <m,1,1>(x)<1,m,1>(x)<1,1,m>, Remark 6.3) and that asymptotic GR can be below GR (W tensor, Remark 6.5). (c)-(d) give the opposite direction for powers of a single tight tensor; we did not find this stated.

Graph-tensor data (r580_asym.txt, 20 random 3-partite graphs of max degree 3 with 4 to 20 vertices per part): Q~/nu in [1.35, 1.47], VC/Q~ in [0.71, 0.85]. So the asymptotic quantities exceed VC = sr = GR by about 25 percent and are polynomial-time computable on this family: the NP-hardness of R100/R103 does not survive regularization (assuming P != NP, no reduction through these families can make Q~ or asymptotic slice rank hard).
Small cases (r580_small.txt): paths P_k: Q~ = 1, 2, 2.83, 3, 3.97, 4.74 for k = 2..7 edges; C3: 1.89 (= W-type value 2^{h(1/3)}); C6: 3.78; C9: 5.67 (VC 5); K_{3,3}: 3.

## Round 581: C580 settled (R111)

Theorem (R111). Let T be a 3-tensor over a field F with a tight support Phi, and H(Phi) = max_{P in P(Phi)} min_i H(P_i). Then
  lim_n GR(T^{(x)n})^{1/n} = lim_n SR(T^{(x)n})^{1/n} = Q~(T) = 2^{H(Phi)}.
Proof. Q(T^n) <= GR(T^n) <= SR(T^n) (KMZ, any field). Lower end: Q~(T) = 2^{H(Phi)} for tight T (Strassen Str91 Lemma 5.1, Prop 5.4; CVZ Thm 4.4, Cor 4.5, arbitrary field), and Q(T^n)^{1/n} -> Q~ by Fekete (Q supermultiplicative). Upper end: Tao-Sawin, SR(T^n) <= exp((H(Phi) + o(1)) n) for any tensor with support Phi (as cited in Costa-Dalai arXiv:1905.07355). Squeeze.
Corollary. For the R100 graph tensors (tight by the labelling lemma) the asymptotic geometric rank, asymptotic slice rank and asymptotic subrank all equal 2^{h*(G)}, computable by a concave program in polynomial time, while GR(T_G) = SR(T_G) = VC(G) is NP-hard to approximate within 100/99 (R100, R103).

Exact values for the path tensor T (r581.txt). Powers of a tight support are tight, hence antichains, so SR(T^n) = slice covering number (Sawin-Tao). ILP: sc = 2, 6, 14 for n = 1, 2, 3, equal to the induced matching sizes of round 580. Hence Q = GR = SR on T^n for n <= 3: GR(T (x) T) = 6, GR(T^{(x)3}) = 14 (versus 2^n = 2, 4, 8 and Q~^n = 2.83, 8, 22.6).

Cycles: C_{3k} (k = 1..6) give Q~ = k * 2^{h(1/3)} to 4 decimals, h(1/3) = log2 3 - 2/3; uniform P attains it (each part: k vertices of mass 2/(3k), k private indices of mass 1/(3k)). Upper bound checked numerically only. [Auditor annotation, run 165: the upper bound is proved in round 582 (cycle formula); the last sentence here is superseded.]

## Round 582: fixed powers stay hard (R112); cycle formula

Data (r582_sq.txt): SR(T_G (x) T_G) = sc(Phi_G x Phi_G) is not a function of VC(G) and |E| (two 13-edge graphs with VC = 5 give 25 and 26) and can be below VC^2 (C3: 3 < 4; random 6-vertex graphs: 12 < 16) or above (path with 8 edges: 22 > 16).

Theorem (R112). For every fixed n >= 1, computing SR(T^{(x)n}) and GR(T^{(x)n}) of tight 0/1 3-tensors T is NP-hard (exact computation), while lim SR(T^n)^{1/n} = lim GR(T^n)^{1/n} is computable in polynomial time (R111). [Auditor annotation, run 165: "computable in polynomial time" means: to additive accuracy eps in time poly(size, log 1/eps), as in round 580. The reduction is many-one: VC(G) <= k iff R(T^{(x)n}) < m^n + (nk + 1) m^{n-1}.]
Proof. Take A = T_G (R100, SR(A) = GR(A) = VC(G)) and T = A (+) <m>, a tight 0/1 tensor (direct sums of tight supports are tight). Then T^{(x)n} is, up to permuting factors, the direct sum over j of binom(n,j) m^{n-j} copies of A^{(x)j}. Slice rank is additive over direct sums (arXiv:2105.08394) and so is geometric rank (the zero set of a direct sum is the product of the zero sets). Hence
  R(T^{(x)n}) = sum_j binom(n,j) m^{n-j} R(A^{(x)j}),  R in {SR, GR}.
Every term satisfies binom(n,j) R(A^j) <= 2^n N^n with N = max dimension of A. Choose m = 2^n N^n + 1 (polynomial for fixed n); the base-m digits of R(T^{(x)n}) are binom(n,j) R(A^{(x)j}), and the digit of m^{n-1} is n VC(G).
Check (r582_pad.txt): A = path tensor, m = 3, 7: sc((A (+) <m>)^2) = 27, 83 = m^2 + 4m + 6 as predicted.
Remark: the padding destroys approximation gaps (m^n dominates), so constant-factor hardness for fixed n >= 2 remains open (C582).

Cycle formula (proved). h*(C_{3k}) = log2 k + h(1/3). Rotation by three positions preserves each part, so averaging an optimal P over the rotation group keeps min_i H(P_i) (concavity, invariance). The averaged P gives weight a, b, c to the edges of the three classes, k(a+b+c) = 1; part 0 has k vertices of mass a+c and k private indices of mass b, so H(P_0) = log2 k + h(kb), similarly h(kc), h(ka). With alpha+beta+gamma = 1 one of them is <= 1/3, so the minimum is <= log2 k + h(1/3), attained at the uniform distribution.

## Round 583: product lower bound; gap transfer for squares fails with current bounds (F039)

Lemma. For 3-tensors A, B: SR(A (x) B) >= SR(A) Q(B) and GR(A (x) B) >= GR(A) Q(B). Proof: B restricts to <Q(B)>, so A (x) B restricts to A (x) <q> = q copies of A in direct sum; SR and GR are monotone under restriction and additive over direct sums. (Elementary; recorded as a tool, not registered.)
For graph tensors Q(T_H) >= nu(H) (a matching with its private indices is an induced sub-support), so SR(T_G (x) T_H) >= max(VC(G) nu(H), VC(H) nu(G)).
Data (r583_prod.txt, 36 pairs of small graphs): no violation; equality cases are frequent when one factor is a short path; maximum observed SR(T_G (x) T_H) / (VC(G) VC(H)) = 1.44 (P6 x P6: 13 / 9), minimum 0.75 (C3 x C3: 3 / 4).
Gap transfer attempt for C582 (F039): with T = T_G (+) <m>, SR(T^2) = m^2 + 2m VC + SR(T_G^2) and SR(T_G^2) lies in [VC nu, VC |E|]; on cubic graphs |E| / nu is a constant > 1, so the uncertainty in SR(T_G^2) is a constant factor of VC^2 scale and swamps the 100/99 gap for every choice of m. Needs a two-sided estimate of SR(T_G^2) within 1 + o(1) of a VC-determined quantity, which the data (r582) contradicts.

## Round 584: subrank of graph and hypergraph tensors (evidence only)

C572 (Q(T_G) = nu(G)) data over F_2 (r584_graph_*.txt plus r572): all 9 tested graphs with nu < VC have Q_F2 = nu (SAT: Q >= nu + 1 unsatisfiable). Odd cycles reduce to the W tensor: the triangle tensor is W up to relabelling.
Disjoint triangles: T_{kC3} = W^{(+)k}. Q_F2(2W) = 2, Q_F2(3W) = 3 (r584_W.txt); k = 4 timed out. Subrank is not additive in general (Derksen-Makam-Zuiddam, generic tensors), and the quantum-functional bound only gives Q(W^{(+)k}) <= 2^{h(1/3)} k = 1.89 k, so C572 already contains the open question whether Q(W^{(+)k}) = k for all k (C584).
3-partite 3-uniform hypergraph tensors without private indices (r584_hyper.txt, 25 random 4x4x4 supports): Q_F2 lies between the induced matching number im and the cover number tau and is strictly above im in 9 cases (non-combinatorial restrictions help). So Q is not given by im on this family; a hardness reduction for subrank needs a family where an upper bound below tau is available.
Consequence for strategy: if C572 holds, subrank is polynomial-time on graph tensors (matching), so graph tensors cannot show hardness of subrank; the bottleneck is an upper-bound technique for Q that is sharper than GR and the quantum functionals on non-tight or direct-sum structures.

## Round 585: W-additivity lemma, reduction (R113)

W = e1 f0 g0 + e0 f1 g0 + e0 f0 g1. Target lemma (L): Q(A (+) W) <= Q(A) + 1 for every tensor A. [Auditor annotation, run 165: the target lemma (L) is false over F_2 according to R138 (round 648, below): an instance of case (c) with r = 5 has Q(<5> - S) = 3; that upper bound rests on an exhaustive SAT run, not audited here. The reformulation and cases (a), (b) below are unaffected; the R138 instance has pairwise disjoint supports, as it must.]
Reformulation. (L) holds iff for every r and every restriction S of W into F^r (x) F^r (x) F^r, Q(<r> - S) >= r - 1.
(=>) take A = <r> - S: then A (+) W restricts to A + S = <r> (apply [id | maps of S] on each factor), so Q(A (+) W) >= r and (L) gives Q(A) >= r - 1. (<=) if A (+) W restricts to <r>, write <r> = S1 + S2 with S1 a restriction of A and S2 = p1 q0 s0 + p0 q1 s0 + p0 q0 s1 a restriction of W (p_i, q_i, s_i the images of e_i, f_i, g_i); Q(A) >= Q(S1) = Q(<r> - S2) >= r - 1.
Proved cases of Q(<r> - S2) >= r - 1:
(a) p0 = 0, q0 = 0 or s0 = 0: S2 is rank one, a (x) b (x) c; restricting the x-factor to a^perp kills it, and <r> restricted on one factor to a hyperplane a^perp contains <r-1> (pick i with a_i != 0, use e_m - (a_m/a_i) e_i, m != i, and drop index i on the other factors).
(b) two of supp p0, supp q0, supp s0 meet, say i in supp p0 and supp q0: every term of S2 has p0 in x or q0 in y, so S2 vanishes on p0^perp x q0^perp x F^r; with xi_m = e_m - (p0_m/p0_i) e_i, eta_m = e_m - (q0_m/q0_i) e_i (m != i) and z restricted to indices m != i, the unit tensor restricts to <r-1> (the index-i contributions are dropped on z).
(c) remaining: p0, q0, s0 nonzero with pairwise disjoint supports. Checked over F_2 for r = 3 (512 cases) and r = 4 (8192 cases, two support patterns): always Q(<r> - S2) >= r - 1 (r585_bad.py). Coordinate restrictions alone give only r - 2 here (singleton supports), so a proof must use a non-coordinate change of basis.
Direct tests (r585_*.txt): Q_F2(A (+) W) <= Q(A) + 1 for A = <2>, W (+) <1>, path tensor, C5 and K3+pendant graph tensors.
If (L) holds, Q(W^{(+)k}) = k (C584) and Q(T_G) = nu(G) for disjoint unions of triangles, edges and short paths.

## Round 586: disjoint-support case of R113, partial

Singleton supports p0 = e_i, q0 = e_j, s0 = e_k (i, j, k distinct). T = <r> - S has, besides the diagonal, entries at (m, j, k) (from p1), (i, m, k) (from q1), (i, j, m) (from s1).
r = 3 (proved, every field). Restrict y to q0^perp (drop y-index j). S becomes p0 (x) q1 (x) s0 = q1_i e_i(x)e_i(x)e_k + q1_k e_i(x)e_k(x)e_k on the remaining y-indices {i, k}; the y-slices are y_i: e_i (x) (e_i - q1_i e_k) and y_k: (e_k - q1_k e_i) (x) e_k, both rank one with independent x-vectors and independent z-vectors, so T restricts to <2>. (Matches the SAT witnesses in r586_wit.txt.)
r >= 4: the same restriction leaves, for every index m outside {i, j, k} with q1_m != 0, a slice E_mm - q1_m E_ik of rank two, and a direct computation shows no maps X, Z make all slices E_mm (F040). The SAT witnesses for r = 4 (r586_wit4.txt) mix all coordinates (e.g. x-rows e0+e3, e2, e0+e1). So the general case needs a genuinely non-coordinate construction; still open, true over F2 for r <= 4.

## Round 587: disjoint-support case, one outside index (r = 4)

Setting: indices i = 0, j = 1, k = 2 (supports of p0, q0, s0) and one outside index m = 3; write p, q, s for p1, q1, s1. T = sum_l X_l Y_l Z_l - Y1 Z2 P(X) - X0 Z2 Q(Y) - X0 Y1 R(Z). Note p_0, q_1, s_2 enter only through the single coefficient p_0 + q_1 + s_2 of X0 Y1 Z2 (the gauge of W).
Evidence over F_3 (z3, bit-vector encoding, r587_fp.py): 30 of 30 random instances with p_3, q_3, s_3 != 0 have Q(T) >= 3. F_5: no instance finished within 530 s.
Partial construction (by hand). Substitute X0 = lambda X'3, X_l = X'_l (l = 1, 2, 3); Y1 = Y'1, Y2 = Y'2 + p_2 Y'1, Z2 = Z'2, Z1 = Z'1 + p_1 Z'2; Y3 = Y'3 + lambda s_3 Y'1, Z3 = Z'3 + lambda q_3 Z'2; Y0 = Z0 = 0. The X'1 and X'2 slices become Y'1 Z'1 and Y'2 Z'2, and the X'3 slice becomes Y'3 Z'3 plus a remainder with coefficients
  Y'2 Z'2: -lambda q_2,   Y'1 Z'1: -lambda s_1,   Y'1 Z'2: -(lambda^2 s_3 q_3 + lambda (q_1 + s_2 + p_0 + q_2 p_2 + s_1 p_1) + p_3).
So T restricts to <3> whenever q_2 = s_1 = 0 and the quadratic s_3 q_3 lambda^2 + (q_1 + s_2 + p_0) lambda + p_3 has a nonzero root in F. Using Y0, Z0 to absorb q_2 and s_1 needs (alpha delta = 0, alpha gamma = q_2, beta delta = s_1), impossible when q_2 s_1 != 0; the general case needs a different ansatz. The root condition suggests (L) might depend on the field (quadratic non-residues); to test next: instances over F_3 where that quadratic has no root, and over F_5 with a faster encoding.

## Round 588: (L) field test; hypergraph vertex cover gives linear-in-order hardness (R114)

(L) field test (r588_f3.txt): all 40 F_3 instances with q_2 = s_1 = 0 whose quadratic s_3 q_3 L^2 + (q_1+s_2+p_0) L + p_3 has no nonzero root still satisfy Q >= 3; no field dependence seen. F_5: one instance sat (148 s), one unknown (timeout) (r587_f5.txt). (L) left open; direction switched.

Theorem (R114). Let k >= 3 and D = k + 1. Over every field, the slice rank of {0,1} D-tensors, the slice strength S_{D-1,1} of D-forms, the order-D geometric rank GR_D (codimension of {T(x_1,...,x_{D-1},.) = 0}), and (for D >= 4) the partition rank of D-tensors are
  NP-hard to approximate within k/2 - 1 + 1/(2k) - eps, and UG-hard within k/2 - eps. [Auditor annotation, run 165: at k = 3 the NP factor is 2/3 < 1, so the NP clause has content only for k >= 4 (already recorded by the author: registry row R114, round 942); the UG clause holds for k >= 3.]
Proof. Source: vertex cover on k-uniform k-partite hypergraphs H with the partition given is NP-hard to approximate within k/2 - 1 + 1/(2k) - eps (Sachdeva-Saket; Guruswami-Sachdeva-Saket) and UG-hard within k/2 - eps (Guruswami-Saket). Build T_H with one cell per hyperedge e, coordinates the k vertices of e in parts 1..k and a fresh private index p_e in part D.
(i) Covers: a private index covers only its own cell and can be replaced by a vertex of e, so the slice covering number of supp T_H equals VC(H).
(ii) Antichain: every cell has a private coordinate, so the constant-sum labelling lemma (labels for vertices injective and generic, private label = constant minus the sum) makes the support an antichain; Sawin-Tao (Karam, Prop. 1.3, any field and order) gives sr = VC(H); R099 gives S_{D-1,1} = sr.
(iii) Partition rank: the projection to parts {1, 2, D} is injective (private index), and the labelling lemma on those three coordinates makes it an antichain; R097 gives prk = VC(H). [Auditor annotation, run 165: this step does not follow: two hyperedges with the same vertices in parts 1 and 2 project to comparable cells, so the projection is not an antichain. The author corrected this later (round 634, "Correction (proof of R114, prk part)"): GR_D <= prk <= sr with (i), (ii), (iv). The auditor rechecked that argument: see G1 of the Auditor revision of run 165.]
(iv) Geometric rank: the coefficient of the private variable z_{p_e} in T_H(x_1, ..., x_k, .) is the monomial prod_{v in e} x_v, so the zero set is the union over vertex covers C of the coordinate subspaces {x_v = 0, v in C}; its codimension is VC(H).
Comparison: R101/R102 give factors below 2 (UG) and 1.36 (NP) for graphs; R114 gives factors growing linearly in the order, e.g. NP: 1.6 at D = 6, 2.1 at D = 7 (k = 6: 3 - 1 + 1/12 = 2.08), and approaching D/2 - 3/2.

## Round 589: order 3 without private index (F041); analytic rank version of R114 (R115)

Order 3, no private index. For a 3-uniform 3-partite H let T_H = sum_{(u,v,w) in H} x_u y_v z_w. Then GR and sr can be far below VC(H): H = {0,1}^3 gives the all-ones 2x2x2 tensor (rank one, GR = sr = 1) while VC(H) = 2. Random small H (r589_gr.txt, point counts over F_11, F_13) give GR estimates 1.46-1.95 for VC = 2 and 2.2 for VC = 3, inconclusive but consistent with GR < VC on dense pieces. The hard instances of Guruswami-Saket / Sachdeva-Saket are long-code based and dense, so neither the Sawin-Tao antichain route nor stratification applies; reaching UG 3/2 for order 3 needs a new cover-preserving antichain gadget (F041).

Theorem (R115). For the R114 tensors (k-uniform k-partite H, private index per hyperedge in part D = k+1) over F_q, with N = |V(H)| and AR_q the analytic rank (AR_q = N - log_q |{(x_1, ..., x_k) : T(x_1, ..., x_k, .) = 0}|):
  VC(H) - N log_q 2 <= AR_q(T_H) <= VC(H) + N log_q (q/(q-1)).
Proof. T(x, .) = 0 iff every hyperedge has a vertex with x_v = 0. Grouping points by their zero set Z (necessarily a vertex cover), |Z(F_q)| = sum over covers Z of (q-1)^{N-|Z|}, which is at most 2^N q^{N-VC} and at least (q-1)^{N-VC}.
Corollary. In the Sachdeva-Saket / Guruswami-Saket instances VC(H) >= c_k N for a constant c_k > 0 (a k-partite hypergraph with the partition given and every vertex in some edge has VC >= |E| / max degree; the hard instances have bounded degree after the standard regularization, else use VC >= N/k... if not available, pad with disjoint hyperedges, which preserves the ratio up to 1 + o(1)). Hence for every c below the R114 factors there is q_0 with analytic rank of {0,1} D-tensors over F_q, q >= q_0, NP-hard (resp. UG-hard) to approximate within c. [Auditor annotation, run 166: this Corollary is not proved as written. None of the three suggested routes to VC >= c_k N is carried out (bounded degree is not in the quoted sources; VC >= N/k is false in general; padding destroys the factor, as the author's caveat below says). Two replacements, G1 (a) and (b) of the Auditor revision of run 166: (a) conditional transfer from the gap form of the sources; (b) an unconditional statement with q >= 2^N, where |AR_q - VC| <= 1.]
Caveat recorded: the lower bound VC >= c_k N for the hard instances is asserted via padding: adding M disjoint hyperedges adds exactly M to VC and kN... (padding raises N by kM and VC by M, so VC/N >= M/(N + kM) -> 1/k) but also shrinks the hardness ratio; the clean statement is the two-sided bound above, with the hardness factor transferred whenever VC(H) / N is bounded below on the hard family.

## Round 590: strength of higher-degree forms (R116)

Literature: s(f) <= prk(F) <= binom(d, floor(d/2)) s(f) (Bik-Draisma-Lampert-Ziegler arXiv:2502.10007 Prop 2.1; Baily-Lampert arXiv:2410.00248); the exponential constant would destroy the linear factors of R114, so we use a direct argument.

Lemma (singular locus bound; classical). If f = sum_{i<=r} g_i h_i with homogeneous g_i, h_i of positive degree over a field F, then f and all its partial derivatives lie in the ideal (g_1, ..., g_r, h_1, ..., h_r), whose zero set over the algebraic closure is a nonempty cone of codimension <= 2r. Hence str_F(f) >= codim V(grad f) / 2.

Theorem (R116). Let H be a k-uniform k-partite hypergraph and f_H = sum_{e in H} (prod_{v in e} x_v) z_e (the block-multilinear form of the R114 tensor, degree D = k+1). Over every field,
  VC(H)/2 <= psi(H)/2 <= str(f_H) <= VC(H),
where psi(H) = min over vertex covers S of |S| + #{v in S : some edge e has e cap S = {v}}.
Proof. Upper: the VC slices give a partition-rank decomposition, and str <= prk. Lower: V(grad f) is defined by m_e(x) = prod_{v in e} x_v = 0 (derivatives in z_e) and, for each vertex v, sum_{e ni v} z_e prod_{u in e - v} x_u = 0. Stratify by the zero set S of x; S must be a cover. For v not in S every monomial prod_{u in e - v} x_u contains a zero (e meets S outside v), so the equation is trivial; for v in S the nonzero terms are the edges with e cap S = {v}, giving one nontrivial linear equation in z, and these involve disjoint sets of z-variables. So the stratum has codimension |S| + #{v in S with such an edge}, and codim V(grad f) = psi(H) >= VC(H). [Auditor annotation, run 166: checked; also psi(H) >= 2 nu(H) (matching number), so nu <= str(f_H) <= VC: note N1 of the Auditor revision of run 166.]
Corollary. With R114's sources, the strength of degree-D forms (D = k+1, {0,1} coefficients, block-multilinear) is, over every field, NP-hard to approximate within (k/2 - 1 + 1/(2k))/2 - eps (> 1 for k >= 7, e.g. 1.29 at D = 8 [Auditor annotation, run 166: also > 1 at k = 6, D = 7: (3 - 1 + 1/12)/2 = 25/24; the factor exceeds 1 iff k^2 - 6k + 1 > 0 iff k >= 6], about D/4 - 3/4 in general) and UG-hard within k/4 - eps (> 1 for k >= 5, 1.25 at D = 6). Previously strength hardness was known (here, R098/R099 corollary) only for cubic forms with factor 1 + eps/(81B).
Stratification of V(grad f_H) verified exactly: brute-force point counts over F_7 equal sum_S (p-1)^{N-|S|} p^{E-c(S)} on 6 hypergraphs (r590_psi.txt); slow convergence of log-estimates is due to many top-dimensional strata.

## Round 591: factor 2 in R116 (analysis, F042); border versions (R117)

Factor 2. (a) The variety route fails: V(g_1..g_r) in V(f) only bounds codim from above; V(f) itself is a multihomogeneous hypersurface, so no codim >= VC statement holds for subvarieties of V(f). For degree 3 there is no loss (R098: str = sr = VC on antichains, because one factor in each product is linear). For D >= 4, closing the gap for f_H is an instance of Question 6.1 of arXiv:2607.21015 (str(f_T) = prk(T)?), open. (b) psi(H) can be close to VC(H): complete graphs have psi = n, VC = n - 1; adding a pendant hyperedge per vertex makes psi = 2 VC but forces VC = N (F042). So R116's factor 2 stays.

Theorem (R117, border ranks). For order-D tensors let GR_D(T) = codim {(x_1..x_{D-1}) : T(x_1, ..., x_{D-1}, .) = 0}. Then GR_D <= prk <= sr, the sets {GR_D <= r} are Zariski closed, hence GR_D <= border partition rank <= border slice rank. For a strength decomposition f = sum_{i<=r} g_i h_i, codim V(grad f) <= 2r and {f : codim V(grad f) <= 2r} is closed, hence border strength >= codim V(grad f) / 2.
Proof. A partition-rank-one term G(x_I) H(x_{I^c}) has a factor not involving x_D, which vanishes on a hypersurface of (x_1..x_{D-1})-space where the term contributes nothing; r terms give an intersection of r hypersurfaces, codim <= r. Closedness: upper semicontinuity of fibre dimension of the incidence variety {(T, x) : T(x, .) = 0} -> T, and likewise for {(f, x) : grad f(x) = 0}. [Auditor annotation, run 166: semicontinuity holds on the source, not on the base, for a non-proper map; here the fibres are cones, which closes the argument: note N2 of the Auditor revision of run 166.]
Corollary. On the R100/R101/R114 tensors GR = GR_D = VC = sr = prk, so border slice rank and border partition rank equal VC there; on the R114 forms border strength lies in [psi/2, VC]. Hence border slice rank (order 3: NP 100/99, UG 4/3; order D: the R101, R102, R114 factors), border partition rank (order D >= 4, same factors) and border strength (R116 factors) are hard to approximate over algebraically closed fields.

## Round 593: Chow rank of cubics (F043)

Sandwich. For a 3-tensor T and f_T(a + b + c) = T(a, b, c) on V1 (+) V2 (+) V3: Chow(f_T) <= R(T), and if f_T = sum_{i<=r} l_{i1} l_{i2} l_{i3}, extracting the block-trilinear component (a linear operation, any field) writes T as a sum of 6r rank-one tensors (one for each bijection between the three factors and the three blocks). So R(T)/6 <= Chow(f_T) <= R(T). This loses a factor 6, so neither Hastad's exact hardness nor Swernofsky's 1 + 1/1852 transfers.
Other sandwiches: Chow >= str >= sr_K (R098), so on the R100 tensors Chow(f_{T_G}) lies in [VC(G), R(T_G)] = [VC(G), |E|]; the gap |E| / VC is not controlled. For d >= 4, S_{d-2,1,1}(f_H) lies in [VC(H), |E|] on the R114 forms (lower bound R099), same problem.
Literature: Shitov (arXiv:1611.01559) proves NP-hardness of symmetric (Waring) rank, a different quantity; no hardness of Chow rank found. Recorded as F043; Chow rank stays open (as in Brand-Kaski-Wang Remark 1).

## Round 594: Chow rank vs tensor rank, small cases

SAT over F_2 (r594_chow.py, formal polynomial identities): Chow(f_T) = R(T) for W (3), <2> (2), 5 random 2x2x2 tensors (ranks 1-3) and 3 random 3x3x3 tensors (rank 4). z3 over F_3: Chow(f_W) > 2, so Chow(f_W) = 3 = R(W); F_5 timed out (r594_fp.txt).
Context: Chow(f_T) is the top fan-in of a homogeneous depth-3 (Sigma Pi Sigma) circuit for the set-multilinear polynomial f_T, and R(T) the top fan-in of a set-multilinear depth-3 circuit; the general gap is at most d! (here 6), and for large d separations between homogeneous and set-multilinear depth-3 are known (e.g. iterated matrix multiplication lower bounds), so equality cannot hold for all d. For d = 3 no counterexample is known to us.
Conjecture C594 (block Comon, degree 3): Chow(f_T) = R(T) for every 3-tensor T over a field F (or at least over finite fields). If true over F_q, Hastad's NP-completeness of tensor rank over finite fields transfers verbatim to the Chow rank of cubic forms, answering Brand-Kaski-Wang's Remark 1 over finite fields. A weaker sufficient statement: Hastad's lower-bound argument (substitution method on his SAT tensors) holds for Chow rank.

## Round 595: Hastad's argument vs Chow rank (F044); more evidence for C594

Hastad's tensor (3-CNF with n variables, m clauses): size (2+n+2m) x 3n x (3n+m), slices V_i, S_i, M_i, C_l; rank 4n + 2m iff satisfiable. The lower bound peels off rank-one, linearly independent 1-slices (Hopcroft-Kerr), then uses Lemma 3 (a nonzero second row of some reduced M_i forces rank >= 3n + 1 via 2n + 1 independent 2-slices) and exchange Lemmas 4-5 (WLOG V_i - M'_i and M'_i appear among the rank-one terms), finishing with a clause-covering claim. Every step manipulates rank-one matrices in the span of slices. In a Chow decomposition each product l1 l2 l3 contributes to the 3-slice span a combination of three rank <= 2 matrices (partial derivatives in the third block), so the forced-term and exchange steps have no direct analogue; recorded as F044.
More data (r595_a.txt, r595_b.txt): 10 further random tensors of format 2x2x3, 2x2x4, 2x3x3 over F_2, ranks 2-4: Chow = R in all cases (total 20 cases, no counterexample).

## Round 596: Chow rank of pencils; permanent characterization

Data: Jordan pencils T = x1 (x) I_n + x2 (x) J_n (rank n + 1): Chow_F2 = R_F2 = 3 (n = 2) and 4 (n = 3) (r596_jordan.txt).
Characterization. Write a product of linear forms on V1 (+) V2 (+) V3 as prod_j (alpha_j(a) + beta_j(b) + gamma_j(c)). Its block-trilinear part is the permanent of the 3x3 matrix M with rows (alpha_j, beta_j, gamma_j), a trilinear form whose column k depends on block k. Hence Chow(f_T) = min r such that T = sum_{i<=r} perm(M_i) and all other block-multidegree components of sum_i prod_j (alpha_ij + beta_ij + gamma_ij) vanish.
Improved sandwich (char != 2). Glynn's formula applied to the transpose, perm(M) = 2^{-2} sum_{delta in {+-1}^3, delta_1 = 1} (prod delta) prod_k (sum_j delta_j M_jk), writes each permanent as 4 rank-one tensors (the k-th factor lies in block k). So R(T)/4 <= Chow(f_T) <= R(T) in characteristic != 2 (R(T)/6 in general). Still not enough to transfer hardness; C594 needs the vanishing constraints, which the F2 data indicates are decisive.

## Round 597: C594, derivative bound; direction switched

Bound. All second partial derivatives of a product l1 l2 l3 lie in span{l1, l2, l3}; for f_T with T concise, the second derivatives span V1* (+) V2* (+) V3* (the y-z derivatives give T(., y, z), and so on). Hence Chow(f_T) >= (n1 + n2 + n3)/3, so Chow(f_<n>) = n = R(<n>) (classical catalecticant-type bound; not new). For 2 x n x n pencils it gives only (2n+2)/3 < n + 1. The vanishing constraints of the other block components were not turned into a proof; per plan, C594 is parked (evidence: 23 cases over F2/F3, no counterexample).

## Round 597 (cont.): subrank of hypergraph tensors with private index

T_H for 3-partite 3-uniform H with a private index per edge in part 4 (the R114 tensors, D = 4). SAT over F_2 (r597_q4.py): 16 random H with nu(H) < VC(H) (n = 2: nu = 1, VC = 2; n = 3: nu = 2, VC = 3) all have Q_F2(T_H) = nu(H) (Q >= nu + 1 unsatisfiable; Q >= nu from the matching with its private indices).
Conjecture C597: Q(T_H) = nu(H) for k-partite k-uniform H with private indices (k = 2 is C572). [Auditor annotation, run 166: the parenthesis is inaccurate. For k = 2 (bipartite H between parts 1 and 2, private index in part 3) the statement is a theorem: nu <= Q <= GR = VC = nu by Koenig, or R118 (a) below. C572 concerns the R100 tensors T_G, whose edges lie between all three pairs of parts, and is not the k = 2 case; it stays a conjecture.] Consequence if true: subrank of order-(k+1) {0,1} tensors is NP-hard exactly for k = 3 (3-dimensional matching) and hard to approximate within the factors known for k-dimensional matching (Hazan-Safra-Schwartz, Omega(k / log k)); this would be the first hardness result for subrank, a quantity whose complexity is described as largely unknown. Available sandwich: nu <= Q <= GR = VC <= k nu, too weak for transfer.

## Round 598: reduction of C597 to a term-rank inequality (R118)

Lemma (R118). Let H be a k-uniform k-partite hypergraph and T_H = sum_e (tensor_f e_{v_f(e)}) (x) z_e (private index per edge). For mu in F^E let S_mu = sum_e mu_e tensor_f e_{v_f(e)}, an order-k tensor supported on H. Then Q(T_H) <= max_mu Q(S_mu).
Proof. If (A_1, ..., A_k, C) restricts T_H to <q> (order k+1), apply a functional lambda with all lambda_i != 0 to the last factor: the left side becomes sum_i lambda_i e_i^{(x)k}, equivalent to <q> (order k), and the right side becomes (A_1 (x) ... (x) A_k) S_mu with mu_e = sum_i lambda_i C_{ie}. So S_mu restricts to <q>.
Corollaries. (a) k = 2: Q(S_mu) = rank of a matrix supported on the bipartite graph H, at most its term rank nu(H); hence Q(T_H) = nu(H) (with the matching lower bound). (b) For k >= 3, C597 follows from
  C598 (term-rank inequality for subrank): every order-k tensor S satisfies Q(S) <= nu(supp S), the largest set of support elements pairwise distinct in every coordinate.
Evidence for C598 (k = 3, F_2, 0/1 coefficients; r598_n3.txt, r598_n4.txt): 60 random supports in [3]^3 and 40 in [4]^3, no violation (Q > nu unsatisfiable whenever nu < n). Matrices (k = 2): classical.
Consequence chain: C598 (order 3) => C597 (k = 3) => subrank of order-4 {0,1} tensors is NP-hard (3-dimensional matching, as T_H with Q = nu); for general k, C598 at order k gives Omega(k / log k) inapproximability of subrank of order-(k+1) tensors.

Correction (same round): C598 is FALSE in characteristic != 2. S = x0y0z0 + x0y1z1 + x1y0z1 + x1y1z0 (structure tensor of the group algebra F[Z/2]) has intersecting support {000, 011, 101, 110} (nu = 1), but F[Z/2] = F x F when char != 2, so Q(S) = 2; z3 confirms Q_F3(S) >= 2 and Q_F2(S) = 1 (r598_cex.txt). So the route C598 => C597 fails outside characteristic 2 (F045). C597 itself survives this test: the order-4 tensor T_H for the same H has Q = 1 = nu over both F3 and F2 (z3). R118 (the inequality Q(T_H) <= max_mu Q(S_mu)) and its k = 2 corollary stand.

## Round 599: C597 / C598 tests; exact reformulation of Q(T_H)

C598 in characteristic 2 (0/1 coefficients over F2, which is all that C597 over F2 needs via R118): all 80 supports in [2]^3 with nu = 1 and 261 random supports in [3]^3 with nu < 3 satisfy Q_F2 <= nu (r599_c598.txt).
C597 over F3: H = parity configuration P = {000, 011, 101, 110}: Q_F3(T_H) = 1 = nu; every proper extension of P inside [2]^3 has nu = 2 = max (r599_f3.txt). P (+) P (nu = 2) over F3 timed out (520 s).
Reformulation (exact). Q(T_H) is the largest q such that there are vectors u^f_v in F^q (v a vertex of part f) with
  e_1^{(x)k}, ..., e_q^{(x)k} in span{ u^1_{v_1(e)} (x) ... (x) u^k_{v_k(e)} : e in H }.
(Given such coefficients c_j with sum_e c_{je} a_e = e_j^{(x)k}, the maps A_f e_v = u^f_v and C z_e = sum_j c_{je} e_j restrict T_H to <q>; conversely restrictions give such data.) So the private index forces each diagonal rank-one tensor separately into the span of the edge tensors; in the Z/2 example only their sum lies in the span, which is why C598 fails but C597 survives.

## Round 600: subrank of hypergraph tensors = matching number; NP-hardness of subrank (R119)

Theorem (R119, free-factor matching bound). Let T be an order-(k+1) tensor over any field and fix one factor as 'free' (say the last). Let m(T) be the largest number of support elements that are pairwise distinct in each of the other k coordinates. Then Q(T) <= m(T).
Proof. For Y in (F^q)^{(x)(k+1)} define the polynomial
  Det(Y) = sum_{sigma_1, ..., sigma_k in S_q} prod_f sgn(sigma_f) prod_{i=1}^q Y_{sigma_1(i), ..., sigma_k(i), i}.
For the unit tensor only sigma_1 = ... = sigma_k = id contributes, so Det(<q>) = 1. If Y = (A_1 (x) ... (x) A_k (x) C) T, expanding each Y-entry gives
  Det(Y) = sum over choices (a^i_1, ..., a^i_k, e^i)_{i <= q} of prod_f det(A_f[:, a^1_f, ..., a^q_f]) * prod_i C_{i, e^i} T_{a^i_1, ..., a^i_k, e^i},
because summing over sigma_f produces the determinant of the q x q matrix whose i-th column is column a^i_f of A_f. A term is nonzero only if, for every f <= k, the a^i_f are pairwise distinct (else the determinant has two equal columns) and every (a^i, e^i) is in the support. So Y = <q> forces q support elements pairwise distinct in the first k coordinates. No assumption on the characteristic is used.
Corollary 1 (C597 proved). For a k-partite k-uniform hypergraph H with a private index per hyperedge (free factor = private index), m(T_H) = nu(H), and the matching itself gives Q >= nu(H). Hence Q(T_H) = nu(H) over every field, for every k >= 2.
Corollary 2 (hardness of subrank). Over every field:
  - computing the subrank of {0,1} order-4 tensors is NP-hard (3-dimensional matching, Karp), and APX-hard (3-DM with bounded occurrences is APX-hard, Kann 1991);
  - for order 5, 6, 7 (k = 4, 5, 6) subrank is NP-hard to approximate within 54/53, 30/29, 23/22 - eps (Hazan-Safra-Schwartz);
  - for order k+1, subrank is NP-hard to approximate within Omega(k / ln k) (Hazan-Safra-Schwartz, k-dimensional matching / k-set packing).
Order 3 remains open (the bound reduces to bipartite matching, polynomial).
Checks: r600_bound.txt (Q_F2 <= min over free factors of m(T) on random order-4 tensors, no violation; earlier 16 + 1 instances of Q(T_H) = nu).
Remark: the same Det argument shows Q(T) <= m(T) is a 'term-rank' bound for subrank with one free factor; C598 (all factors constrained) is false in char != 2, consistent with the need for a free factor.

## Round 601: order 3; subrank vs slice rank on hypergraph tensors (R120)

Order 3. For R100 graph tensors, min over free factors of m_f(T_G) equals nu(G) in only 30 of 300 random graphs (r601_mf.txt); smallest gap: 6 vertices, 8 edges, nu = 3, min m_f = 4, while Q_F2 = 3 (r601_ex.txt), so C572 survives but R119 does not prove it. More generally, for order 3 every m_f is a bipartite matching number, computable in polynomial time, so on any family where R119 is tight the subrank is easy: order-3 hardness of subrank needs a different upper bound.

Theorem (R120, subrank vs slice rank and Ryser's conjecture). For a k-partite k-uniform hypergraph H with private indices (order k+1, over any field):
  Q(T_H) = nu(H) (R119),  sr(T_H) = prk(T_H) = GR_{k+1}(T_H) = border sr = VC(H) = tau(H) (R114, R117).
Hence sup_H sr(T_H)/Q(T_H) over this family equals the best constant in Ryser-type bounds tau <= c nu for k-partite hypergraphs. In particular: sr <= 2 Q on all order-4 hypergraph tensors (Aharoni's theorem, Ryser's conjecture for k = 3), and Ryser's conjecture (tau <= (k-1) nu) is equivalent to sr(T_H) <= (k-1) Q(T_H) for all such tensors of order k+1; the ratio k - 1 is attained (projective-plane hypergraphs, when they exist).
The asymptotic value Q~ = 2^{max_P min_i H(P_i)} (R110/R111 apply: the supports are tight) lies between nu and tau. [Auditor annotation, run 167: Strassen's tight formula (R110/R111) is a theorem for order 3 only; the author withdrew the order >= 4 use in round 942 (registry row R121). The sentence is nevertheless correct at every order by the direct argument G2 of the Auditor revision of run 167 at the end of this file (Q~ = lim nu(H^{(x)n})^{1/n} = 2^{max_P min_{f <= k} H(P_f)}), and nu <= Q~ <= tau because nu(H^{(x)n}) <= tau(H^{(x)n}) <= tau(H)^n.]

## Round 602: border subrank, powers and asymptotics of subrank on hypergraph tensors (R121)

(a) Border subrank. In the proof of R119, Det((A_1 (x) ... (x) A_k (x) C) T) is a polynomial in the entries of the maps which is identically zero when m(T) < q (no admissible term). So Det vanishes on the set of all restrictions of T and on its Zariski closure, while Det(<q>) = 1. Hence border subrank <= m(T), and border Q(T_H) = nu(H): border subrank is NP-hard (order 4) with the same inapproximability factors as R119.
(b) Powers. T_H (x) T_H' = T_{H x H'} where H x H' is the k-partite hypergraph on pairs of vertices whose edges are pairs of edges (a private index pair per edge pair). So Q(T_H^{(x)n}) = nu(H^{(x)n}) (R119), the matching number of the n-th Kronecker power. Direct sums are disjoint unions, on which nu is additive; with H (+) M_m (m disjoint edges), nu((H (+) M_m)^{(x)n}) = sum_j binom(n,j) m^{n-j} nu(H^{(x)j}) and base-m digit extraction (m > 2^n |E|^n) shows: for each fixed n, Q(T^{(x)n}) of order-4 {0,1} tensors is NP-hard (the subrank analogue of R112, with no additivity issue since nu is additive).
(c) Asymptotics. supp T_H is tight (labelling lemma), so lim Q(T_H^{(x)n})^{1/n} = 2^{max_P min_{f <= k} H(P_f)} (Strassen's tight formula; the private part has marginal entropy H(P) >= every vertex marginal, so it never attains the minimum). Equivalently lim nu(H^{(x)n})^{1/n} = 2^{max_P min_f H(P_f)}, computable in polynomial time. (The upper bound also follows from an elementary entropy argument: the uniform distribution on a matching of H^{(x)n} has all vertex marginals uniform on |M| values; averaging the n coordinate distributions gives P with min_f H(P_f) >= log|M| / n.) [Auditor annotation, run 167: for k >= 3 (order >= 4) the appeal to Strassen's tight formula is not available (withdrawn by the author in round 942, registry row R121). The statement of (c) itself is true for every k: the lower bound has an elementary proof (maximal matching inside a type class), see G2 of the Auditor revision of run 167 at the end of this file. With it, (c) needs neither tightness nor Strassen.]
So for subrank, as for slice rank and geometric rank: every fixed power is NP-hard, the limit is polynomial-time.

## Round 604: border rank, first assessment

Literature: complexity of border rank still listed as open (ER compendium arXiv:2407.18006, entry A26: 'border rank, whose complexity is still open'; arXiv:1911.02534).
Available lower bound: GR <= border sr <= border rank, so on any family with GR = VC (R103, R106, R114) border rank >= VC. A matching upper bound border rank <= VC would give NP-hardness of border rank (and rank) on that family.
Route via rank-one vertex slices: rank <= sum over a cover C of the matrix ranks of the vertex slices; if every vertex slice had rank one, rank = border rank = GR = VC. A vertex slice x_u (x) M_u has rank one iff the link of u (with coefficients) is a rank-one matrix; with 0/1 coefficients the link must be a rectangle B x C. Antichain supports (needed for GR = sc via R103-type arguments or Sawin-Tao) forbid rectangles with |B|, |C| >= 2 at the same vertex (two comparable elements), so links must be 'lines' (all edges at u share one of the other two coordinates). Natural graph encodings violate the line condition at the vertex-of-G nodes (links of y_u are diagonal sets {(x_e, z_e)}), and it is unclear whether vertex cover stays hard on 'line-link' 3-partite hypergraphs (F046, partial).
Next idea: use degenerations instead of slice decompositions for the upper bound (border rank < rank phenomena, e.g. W-type pieces whose border rank is 2 but whose slices have rank 2), aiming at border rank = VC + c(G) with GR-type lower bound matching.

## Round 605: obstruction for the GR route to border-rank hardness (F047)

Observation. The GR = VC arguments (R103, R106, R114) need a factor (the contracted one) in which every index w has a link that is a single monomial, i.e. every w is private to one edge. Then for a non-private vertex u the slice x_u (x) M_u contains the distinct private vectors z_e of all edges e at u, so rank(M_u) = deg(u). Consequently every decomposition obtained from vertex slices costs sum_{v in C} deg(v) >= |E| (private vertices cost 1 per edge), and indeed rank = border rank = |E| on these tensors (the private flattening has rank |E|). Without private indices GR can drop below VC (F041: H = {0,1}^3). So GR-based lower bounds cannot be matched by slice-based upper bounds on these gadgets: border-rank hardness needs either a different lower bound (Koszul-Young flattenings, substitution method) or upper bounds from genuine degenerations rather than slice decompositions (F047).

## Round 606: mixed free-factor polynomials for C572 (F048)

Generalization of R119 at order 3 (proved, any field): for every split [q] = I1 u I2 u I3 the polynomial
  P(Y) = sum over bijections sigma_1 of I2 u I3, sigma_2 of I1 u I3, sigma_3 of I1 u I2 (signed) of prod_{i in I1} Y_{i, sigma_2(i), sigma_3(i)} prod_{i in I2} Y_{sigma_1(i), i, sigma_3(i)} prod_{i in I3} Y_{sigma_1(i), sigma_2(i), i}
satisfies P(<q>) = 1, and its expansion on (A (x) B (x) C) T forces q support elements labelled by classes with coordinate f pairwise distinct among elements of classes != f. So Q(T) <= B(T) := max q such that every split admits such a configuration.
Test on R100 graph tensors (r606_mixed.txt, ILP): B = nu in 14 of 120 graphs; the 8-edge example has nu = 3, B = 4 = min_f m_f, while Q_F2 = 3. So mixed splits add nothing beyond min_f m_f on these instances; the order-3 hyperdeterminant analogue with all three indices permuted vanishes identically (sign argument). C572 needs higher-degree invariants (F048).

## Round 608: the 8-edge gap example has Q = nu = 3 over every field

SAT/z3 over F3, F5 did not finish (500 s). Hand proof instead. Parts X = {0,1}, Y = {2,3}, Z = {4,5}; edges (0,2),(1,2),(1,3) (private p1,p3,p4 in Z), (0,4),(1,5) (private p2,p5 in Y), (2,5),(3,4),(3,5) (private p6,p7,p8 in X). The Y-space has dimension 4 (coordinates 2, 3, p2, p5), so a restriction to <4> uses an invertible map on Y, and the four Y-slices
  y2: x0 z_p1 + x1 z_p3 + x_p6 z5,  y3: x1 z_p4 + x_p7 z4 + x_p8 z5,  y_p2: x0 z4,  y_p5: x1 z5
must be mapped by (A, C) to four diagonal 4x4 matrices spanning all diagonal matrices. The images of y_p2 and y_p5 are rank <= 1 and nonzero, hence A x0, C z4 are multiples of e_i and A x1, C z5 multiples of e_j (i != j). Diagonality of the image of y2 forces C z_p1 in <e_i>, C z_p3 in <e_j>, A x_p6 in <e_j>; of y3 forces C z_p4 in <e_j>, A x_p7 in <e_i>, A x_p8 in <e_j>. So all four images are supported on {i, j}, spanning at most 2 dimensions: contradiction. Hence Q = 3 = nu over every field, while min_f m_f = 4. [Auditor annotation, run 167: the three memberships 'C z_p1 in <e_i>', 'A x_p6 in <e_j>' (and, for y3, 'A x_p7 in <e_i>') are NOT forced: the off-diagonal entry (i, j) of the image of y2 is a u_j + c w_i (A x0 = a e_i, C z5 = c e_j, u = C z_p1, w = A x_p6), which can vanish with u_j, w_i != 0. What diagonality does force is that the images of y2 and y3 vanish outside rows i and j, hence are supported on the diagonal positions {i, j}; this is all the conclusion uses. Corrected step: G1 of the Auditor revision of run 167 at the end of this file. Conclusion Q = 3 unchanged.]
Pattern: slices at private indices are rank one (x_u z_v) and pin coordinates; a general C572 proof may follow by iterating this pinning (next target).

## Round 609: C572, tools toward a general proof (partial)

(1) Decomposition form. A restriction of T_G to <q> is the same as a rank decomposition <q> = sum_{e in E} (term of e), where the term of an edge e between parts f, g with private index in part h is a_u (x) b_v (x) c_e (factor order adjusted), with a_u, b_v the (shared) column vectors of the restriction maps at the real vertices and c_e a free vector used only by e. Contracting the Y factor with e_j^*: E_jj = sum_t B_{jt} S_t, where for a private Y-index (edge (u, w) between X and Z) S_t = a_u c_w^T has rank one, and for a real Y-vertex v, S_v = sum_{(u,v) in E_Z} a_u c_{(u,v)}^T + sum_{(v,w) in E_X} a_{(v,w)} c_w^T (free private vectors). The 8-edge proof of round 608 is the case where B is invertible.
(2) Lemma (subadditivity against slice rank; elementary): Q(S + R) <= Q(S) + sr(R). Proof: if (A, B, C)(S + R) = <q>, restrict each factor of the target to the annihilator of the image of the vector defining each slice of R (r hyperplane restrictions); a hyperplane restriction of a tensor containing <q> still contains <q-1> (pick a coordinate where the normal vector is nonzero, shear, delete it), so the image of S contains <q - r>.
(3) Consequence for C572: for any vertex set U, Q(T_G) <= |U| + Q(T_{G - U}) (edges touching U have slice rank <= |U|). With the Gallai-Edmonds decomposition (U = A(G)), C572 would follow from: Q(T_{G - A}) <= sum over components of nu, i.e. (a) C572 for factor-critical graphs and for graphs with a perfect matching, and (b) additivity of Q over the direct sum of the component tensors. Neither is proved; (b) is a special case of the non-additivity question (Derksen-Makam-Zuiddam show subrank is not additive in general). Ear-decomposition induction with (2) loses 1 per ear (an odd ear with 2t new vertices has slice rank t + 1 but raises nu by t).
Status: C572 open; the tools (1)-(3) are recorded for later use.

## Round 610: tightness of a support is decidable in polynomial time (R122)

Proposition (R122). Given Phi in I_1 x ... x I_k (each index used), Phi is tight iff for every part f and every pair a != a' in I_f, the solution space L = {u : sum_f u_f(phi_f) = 0 for all phi in Phi} (over Q) is not contained in the hyperplane {u_f(a) = u_f(a')}. This is decidable in polynomial time by Gaussian elimination.
Proof. A Q-vector space is not a finite union of proper subspaces, so L contains u avoiding all these hyperplanes iff none of them contains L; such u is injective on each part, and clearing denominators gives integer labels with zero sums.
Check: 150 random supports in [3]^3, linear-algebra test agrees with a brute-force search for injective labels (r610_tight.txt).
Remarks. Freeness of a support (any two elements differ in at least two coordinates) is trivially polynomial. Hence the support conditions used in R110/R111 are efficiently checkable; the hard part of Strassen-type statements is the existence of a basis making a tensor tight or oblique, whose complexity we leave open (C610).

## Round 611: tightness of a tensor is in randomized polynomial time (R123)

Theorem (R123). Over a field of characteristic 0 (input over Q), deciding whether a 3-tensor T is tight (some bases make its support tight) is in RP (one-sided randomized polynomial time): compute the annihilator Lie algebra g_T = {(X, Y, Z) : (X (x) 1 (x) 1 + 1 (x) Y (x) 1 + 1 (x) 1 (x) Z) T = 0} by linear algebra; T is tight iff a random element of g_T has three characteristic polynomials with nonzero discriminant. [Auditor annotation, run 167: 'tight' here must be read over the algebraic closure (bases with complex entries); the author fixed the registry wording in round 619, this place was not annotated. Over Q itself the test is not a decision procedure: the multiplication tensor of Q(i) over Q has g_T = {(mult by alpha, mult by beta, minus the dual action of alpha + beta)}, a generic element has distinct eigenvalues alpha, conj(alpha), so the test accepts (the tensor is <2> over C), but an element of g_T diagonalizable over Q has alpha in Q, a scalar, so the tensor is not tight over Q. See M1, N1 of the second Auditor revision of run 167 at the end of this file.]
Proof. Conner-Gesmundo-Landsberg-Ventura (arXiv:1811.05511, Section 2.1, citing Strassen) characterize tightness by the existence of a regular semisimple element of g_T (diagonalizable with distinct eigenvalues in each factor). An element whose three components have distinct eigenvalues is automatically semisimple and regular, and the set of such elements is the complement in g_T of the hypersurface disc(X) disc(Y) disc(Z) = 0; it is nonempty iff the polynomial is not identically zero on g_T, which the Schwartz-Zippel lemma tests with a random point (values from a polynomial-size range). Integer weights: a regular semisimple element lies in the Lie algebra of a maximal torus of the stabilizer, where rational (cocharacter) points are dense and regularity is open, so an element with rational, hence after scaling integer, distinct eigenvalues exists; its eigenbases give the tight support.
Checks (r611_tighttest.txt): W, W in a random basis, <3>, <3> in a random basis, <2,2,2>, a tight support with generic coefficients: tight; a generic 3x3x3 tensor: not tight.
Remarks. Obliqueness and freeness of a tensor have no known geometric characterization (CGLV Problem 1.2); their complexity stays open (C610 narrowed).

## Round 612: definitions of oblique / free; paper remark

Definitions (CVZ arXiv:1709.07851): max Phi = maximal points in the product order; a tensor is oblique if some bases make its support equal to its maximal points, i.e. an antichain (for the natural orders of the chosen bases); free if some bases make any two support elements differ in at least two coordinates. tight subset oblique subset free; oblique subset robust.
Assessment: tensor-level obliqueness and freeness are existential statements over bases (in the existential theory of the field); no lower bound obtained. A sub-question that is purely combinatorial: given a support Phi in a FIXED basis, do there exist total orders of the index sets making Phi an antichain ('support-level obliqueness')? For k = 2 this holds iff Phi is a partial matching... (no two elements in the same row or column? no: an antichain of a 2-dimensional grid under some row/column orders exists iff Phi has no 2x2-'comparable' forcing; to be analysed). Support-level tightness is in P (R122) and implies support-level obliqueness. Target for round 613: complexity of support-level obliqueness for k = 3 (ordering CSP; candidate NP-hardness via betweenness).
Paper: remark added in the asymptotic section that the support conditions of Strassen's formula are efficiently checkable (R122, R123).

## Round 613: support-level obliqueness is NP-complete (R124)

Theorem (R124). Given Phi in I1 x I2 x I3, deciding whether there are total orders on I1, I2, I3 making Phi an antichain is NP-complete. (k = 2: polynomial, Phi must be a partial matching; support-level tightness is in P by R122.)
Reduction from NAE-3SAT. For every clause create three fresh 'pair groups' {p, p'}, one in each part, and the two elements (p_1, p_2, p_3), (p'_1, p'_2, p'_3); the orientation of a group (p < p' or not) encodes a literal (swap p, p' for negated literals). Consecutive occurrences of a variable are linked by copy gadgets: for groups A, B in different parts f, g, a fresh singleton c in the third part and the elements (a, b, c), (a', b', c) (aligned or crossed according to the required parity); two elements sharing exactly one coordinate are incomparable iff their orientations in the other two parts are opposite, so the gadget forces orient(B) = orient(A) xor parity. Occurrences in the same part are linked through an intermediate group in another part.
Soundness: any antichain ordering gives orientations satisfying every clause pair (two elements sharing no coordinate are incomparable iff the three orientations are not all equal: the NAE clause) and every copy gadget, hence an NAE assignment.
Completeness: give each group a position number so that the three groups of every element-pair ('triple') have position sum K and positions are injective per part (fresh powers; the third group of a clause triple and the singleton of a copy triple take K minus the others, as in the labelling lemma); order each part by position, and inside a pair group by the assignment. Two elements from different triples: if they share no group, their position differences sum to 0, so not all orientations agree; if they share one group (same or different value), the other two position differences are opposite, as required; two triples sharing two groups coincide. Elements inside a triple satisfy their clause or copy constraint by the assignment.
Check (r613_oblique.txt): 200 random NAE-3SAT formulas (n <= 6, m <= 12): the support is antichain-orderable (SAT encoding with transitivity) iff the formula is NAE-satisfiable, in all 200 cases (149 satisfiable).
Contrast: tight (sum labels) is polynomial, antichain (orders) is NP-complete at the support level; tensor-level obliqueness remains open.

## Round 614: consequences of R124; tensor-level obliqueness (assessment)

Remark (certificates). The Sawin-Tao lemma certifies sr(T) = sc(supp T) through an antichain ordering of the support. By R124, finding such an ordering is NP-hard in general, whereas a tightness certificate (sum labels) is found in polynomial time (R122) and also yields an antichain. So for the supports used in this archive the certificate is always produced through the labelling lemma (tightness), never by searching orders.
Tensor level. For T_Phi with generic coefficients on an R124 support: if the formula is NAE-satisfiable, T_Phi is oblique (the given basis with the constructed orders). The converse would need that every basis making some support an antichain is monomial-equivalent to the given one; no argument yet (C614). Side fact: R124 supports of satisfiable formulas need not be tight: with d_G the label difference inside a pair group, copies force |d| equal along a variable and a clause forces +-w_i +- w_j +- w_k = 0, which fails e.g. for equal weights; so these are oblique-but-not-tight supports, matching the strict inclusion tight < oblique. [Auditor annotation, run 167: explicit instance for the side fact: the formula (x, y, z), (x, y, not z) is NAE-satisfiable (x true, y false), and a tight labelling would give d_x + d_y + d_z = 0 and d_x + d_y - d_z = 0 after transporting the differences along the copy gadgets (aligned copy: d_A + d_B = 0, crossed copy: d_A - d_B = 0), hence d_z = 0, not injective. So that support is antichain-orderable and not tight.]
Paper: R124 remark added.

## Round 615: symmetry of R124 tensors

For generic coefficients on 12 R124 supports (dims 5 to 20 per factor), the annihilator Lie algebra g_T equals the diagonal torus (dimension = dim of the zero-sum solution space, including the 2-dimensional centre) (r615_ann.txt). So these tensors have only torus symmetry. This does not settle C614 (obliqueness is a statement about the existence of bases, not about symmetry), but it rules out hidden continuous symmetries that would move the support. No computable invariant separating satisfiable from unsatisfiable instances was found this round; C614 parked.

## Round 617: explicit constants for subrank; split bound for order 3

Corollary (R125, explicit constants). Chlebik-Chlebikova: Max-3DM is NP-hard to approximate within 95/94 and Max-4DM within 48/47, even with exactly two occurrences of each element. With R119 (Q(T_H) = nu(H) for hypergraph tensors with private indices), over every field: subrank of {0,1} order-4 tensors is NP-hard to approximate within 95/94 - eps, and of order-5 tensors within 48/47 - eps (improving the 54/53 obtained from Hazan-Safra-Schwartz for 4-DM).
Order 3, split bound. From Q(S+R) <= Q(S) + sr(R) and Q = nu for the part-pair pieces (R118, k = 2): Q(T_G) <= min over part pairs (f, g) and A subset of E_fg of nu(A) + tau(E \ A). On 120 random graphs this equals nu in 15 cases and improves on min_f m_f in 18 (r617_split.txt); still not nu in general.

## Round 618: order-3 encoding of 3-dimensional matching fails (F049)

Candidate T = sum_{e=(a,b,c)} x_a (x) y_b (x) (z_c + w_e) (vertex c plus a private w_e in the third factor). On 14 random 3-partite H with nu(H) < nu(projection to parts 1,2), Q_F2(T) equals the bipartite matching number of the projection in all 14 cases, never nu(H) (r618_gadget.txt). Structural reason: at order 3 the R119 bound is a bipartite matching number, and private-type gadgets make it tight; encoding the third coordinate's distinctness needs a different mechanism (F049). Order-3 subrank hardness stays open.

## Round 620: symmetric subrank of symmetrized hypergraph tensors (partial)

Definition (Christandl-Fawzi-Ta-Zuiddam, arXiv:2104.01130): Q_s(f) = max r with <r> = A^{(x)k} f for a single linear map A; Q_s <= Q. No complexity results there.
Construction: S_H = sum_{sigma in S_4} sigma(T_H) on V = V1 + V2 + V3 + E; its quartic form is s = 24 f_H with f_H = sum_e x_a x_b x_c z_e.
(1) Characteristic 2 or 3: s = 0, and indeed Q_s,F2(S_H) = 0 on 10 small H (r620_symsub.txt); the construction needs char >= 5.
(2) Lower bound (char not dividing 24): substituting x_a = x_b = x_c = z_e = y_i for the edges of a matching and 0 elsewhere gives s = 24 sum y_i^4, so Q_s(S_H) >= nu(H).
(3) Upper bound via singular loci (char not dividing 4): if s(Ly) = c sum_{i<=r} y_i^4 then Sing(s o L) contains L^{-1}(Sing s), so r = codim Sing(sum y_i^4) <= codim V(grad f_H) = psi(H) (R116). This gives only nu <= Q_s <= psi, too weak for hardness; the R119 Det bound for the symmetrized tensor is also weak (m(S_H) can be close to |E|).
Status: symmetric subrank hardness open (C620).

## Round 621: C620 is false over algebraically closed fields (F050)

A symmetric restriction <r> = A^{(x)4} S_H is (char >= 5) the same as a linear substitution with f_H(Ly) = c sum_{i<=r} y_i^4. Over an algebraically closed field, y_1^4 + y_2^4 = prod_{j=1}^4 (y_1 - zeta_j y_2) with zeta_j^4 = -1. For a single hyperedge e = (a, b, c), substitute x_a, x_b, x_c, z_e by these four linear forms and every other variable by 0: f_H(Ly) = y_1^4 + y_2^4. Hence Q_s(S_H) >= 2 already when nu(H) = 1, and C620 (Q_s = nu) fails over C (and over fields containing a primitive 8th root of unity; over F5, -1 is not a fourth power, consistent with the inconclusive z3 runs in r621_qs5.txt). For r >= 3 the Fermat quartic is irreducible, so one edge cannot produce more; the natural guess becomes Q_s(S_H) = 2 nu(H) over C, still sandwiched by psi(H) from above. Not pursued further (F050).

## Round 622: squares of hypergraph tensors (subrank version of C582)

Q(T_H^{(x)2}) = nu(H^{(x)2}) (R121). Data (r622_square.txt): over 40 random 3-partite H, nu(H^2) > nu(H)^2 in 6 cases and even exceeds nu*(H)^2 (e.g. nu = nu* = 3, nu(H^2) = 11), so the fractional matching number does not bound the square. In a balanced search (66 instances with nu(H) < n, parts of size 3) one instance has a perfect matching in H^2 while H has none (nu(H) = 2, nu(H^2) = 9). So squaring does not preserve the perfect-versus-imperfect gap of 3DM, and approximation hardness for Q of squares does not follow by squaring (F051). Symmetric-subrank variant over F7 (planned) not run: low value after F050.

## Round 623: deciding tightness of the KMZ sandwich is NP-hard (R126)

Theorem (R126). Over every field, deciding whether Q(T) = GR(T) (equivalently Q = sr, Q = prk, Q = border sr) for {0,1} order-4 tensors T is NP-hard.
Proof. 3-dimensional matching remains NP-complete when every element lies in exactly three triples (Garey-Johnson's 'at most three' version adapted to exactly three; see arXiv:2307.11689). For such H with parts of size n, the weights 1/3 form a fractional perfect matching, so tau(H) >= tau*(H) = nu*(H) = n, while one part is a cover, so tau(H) = n. By R120, Q(T_H) = nu(H) and GR(T_H) = sr(T_H) = prk(T_H) = tau(H) = n. Hence Q(T_H) = GR(T_H) iff H has a perfect matching. [Auditor annotation, run 168: the cited paper (Fitzsimmons, Hemaspaandra, arXiv:2307.11689, Section 3.3) states the 'exactly three' version in one sentence without proof (Garey-Johnson for 'at most three', adapted 'by the approach of Papadimitriou-Yannakakis'). R126 and R127 are conditional on that statement as quoted.]
Remark. The KMZ sandwich Q <= GR <= sr is therefore not only loose in general but its tightness cannot be decided efficiently unless P = NP; deciding GR = sr is trivial on this family (always equal).

## Round 624: deciding Q = Q~ is NP-hard (R127)

Theorem (R127). Over every field, deciding whether Q(T) equals the asymptotic subrank Q~(T) is NP-hard for {0,1} order-4 tensors (and the tensors in question are tight, so Q~ is computable in polynomial time).
Proof. Let H be 3-partite 3-uniform with parts of size n and every vertex in exactly three edges (3DM stays NP-complete). supp T_H is tight (labelling lemma), so Q~(T_H) = 2^{max_P min_f H(P_f)} (Strassen; the private part has entropy H(P) >= every vertex marginal). Each vertex part has n elements, so H(P_f) <= log2 n and Q~ <= n; the uniform distribution on the 3n edges has uniform vertex marginals (each vertex lies in 3 edges), so Q~ = n. With Q(T_H) = nu(H) (R119), Q(T_H) = Q~(T_H) iff H has a perfect matching. [Auditor annotation, run 168: T_H has order 4, where Strassen's tight formula is not available (author's round 942). The value Q~(T_H) = n holds anyway, in two ways: G2 of the Auditor revision of run 167 (lim nu(H^{(x)n})^{1/n} = 2^{max_P min_f H(P_f)} for every k), or the author's direct argument recorded in the registry row R127 (H^{(x)n} is 3^n-regular with parts of size n^n, so tau = n^n, and Aharoni's tau <= 2 nu gives nu(H^{(x)n}) >= n^n / 2). Both rechecked: see the Auditor revision of run 168 at the end of this file.]
On the same family sr = GR = tau = n = Q~ (R126), so all three of 'Q = GR', 'Q = sr', 'Q = Q~' are equivalent to the existence of a perfect matching.
Not registered: 'Q(T^2) = Q(T)^2' (F051 shows H^2 can be perfect while H is not, so this is not equivalent to a perfect matching).


## Round 625: slice rank versus asymptotic slice rank (R128)

Since slice rank is not submultiplicative, the asymptotic slice rank lim sr(T^n)^{1/n} can exceed sr(T); on tight supports (any order) it equals Q~ = 2^{max_P min_f H(P_f)} (Sawin-Tao upper bound, Strassen lower bound), computable in polynomial time. [Auditor annotation, run 168: at order >= 4 'Strassen lower bound' is not available (the author withdrew the order-4 part of R128 in round 942). The formula for the asymptotic slice rank of a tensor with tight support is nevertheless true at every order by an elementary argument (G1 of the Auditor revision of run 168 at the end of this file); the equality with Q~ is not claimed there for order >= 4.]

Remark on the trigger's suggestion: on regular balanced hypergraphs tau = tau* = n = Q~, so sr = asymptotic sr trivially. The right family pins Q~ to the size of one part while tau varies below it.

Theorem (R128). Over every field, deciding whether sr(T) equals the asymptotic slice rank of T is coNP-hard (so not in P unless P = NP) for {0,1} order-4 tensors with tight support.

Construction. Let (G, t) be a vertex cover instance with a proper 3-colouring of G (NP-hard), m = t+1. Hypergraph H with 4 parts:
- hub copies: for each i <= m and each edge uv of G, the edge (z_i, u, v, p_{i,uv}): z_i in part 1, u, v in the parts 1+col(u), 1+col(v), a fresh private p_{i,uv} in the remaining part among 2,3,4;
- stars: m new part-1 vertices a_1..a_m, each in s = 2m edges (a_j, fresh, fresh, fresh).
Every edge has a private vertex and no two edges with private vertices agree outside it, so the labelling lemma gives a constant-sum (tight) antichain support and Sawin-Tao gives sr(T_H) = tau(H).

(1) tau(H) = min(m, VC(G)) + m. Stars contribute exactly m (each needs its own vertex, a_j suffices). For the hub part, let S be the chosen z's. If S misses some z_j, all copies at z_j need u, v or the private vertex, so the cost is >= VC(G) (privates can be swapped for endpoints) and one cover of G handles every copy. Hence the hub part costs min(m, min_{S proper} |S| + VC(G)) = min(m, VC(G)).
(2) Q~(T_H) = 2m. Part 1 has 2m vertices, so Q~ <= 2m. Take P with mass 1/(2m) on each part-1 vertex, spread uniformly over its edges. The 2m^2 fresh star vertices in each part f >= 2 have mass 1/(2m s) = 1/(4m^2) each and total mass 1/2, so H(P_f) >= (1/2) log(4m^2) = log(2m). [Auditor annotation, run 168: read 'asymptotic slice rank' for Q~ in (2); with G1 of the Auditor revision of run 168 the computation proves asymptotic sr(T_H) = 2m, which is all that R128 uses.]
Hence sr(T_H) = asymptotic sr(T_H) iff VC(G) >= m = t+1, i.e. iff (G,t) is a NO instance.

Checks: experiments/s22/r625_srasym.py: 30/30 random cases (tau by ILP, Q~ by convex programming) match tau(H) = min(m,VC)+m and Q~ = 2m.

Not registered: the analogue for partition rank (the projection to three parts is not an antichain with private vertices, so R097 does not apply directly) and for geometric rank at order 4 (the hub edges have no dedicated private part; at order 5 with a dedicated private part the R114 argument gives GR = tau, but asymptotic GR at order 5 is not covered by R111).


## Round 626: order 3 and geometric rank (R129)

Theorem (R129). Over every field, for {0,1} order-3 tensors with tight support, deciding whether sr(T) equals the asymptotic slice rank, and deciding whether GR(T) equals the asymptotic geometric rank, are coNP-hard. On the family below sr = GR and both asymptotic versions equal Q~, so the two questions coincide.

Obstruction to a direct transfer of R128: at order 3 a hub in part 1 leaves the graph in parts 2,3 bipartite (Konig), so the hub must be realised inside a graph tensor (R100) instead.

Construction. Input: any graph G0 on n vertices and t < n. Let G = G0 joined to an independent set Y with |Y| = n - t - 1. Then VC(G) = min(n, |Y| + VC(G0)) (either all of V(G0), or all of Y plus a cover of G0), so VC(G) = n iff VC(G0) >= t+1. Replace every edge of G by a path with two new inner vertices; each such double subdivision raises the vertex cover number by exactly 1, so VC(G'') = VC(G) + |E(G)|. Colour G'' properly with classes A, B, C: V(G0) in A, Y in B; a G0 edge u-v becomes u(A)-x(B)-y(C)-v(A); an edge w-y_j becomes w(A)-x(C)-y'(A)-y_j(B). Take the R100 graph tensor T_{G''} (one cell per edge, private vertex in the third class). Part 1 of the hypergraph is A together with the privates of B-C edges, of size N0 = n + n|Y| + |E(G0)|: exactly one A-vertex or B-C private per subdivided path, plus V(G0). Hence VC(G'') = N0 iff VC(G) = n iff VC(G0) > t, and VC(G'') < N0 otherwise. [Auditor annotation, run 168: take t <= n - 2 (the case t = n - 1 is a trivial instance: VC(G0) <= n - 1 always). For t = n - 1 the set Y is empty and an isolated vertex of G0 is a part-1 index in no cell, so Q~ < 2k and the equivalence can fail: G0 = two isolated vertices, t = 1 gives two disjoint stars with sr = asymptotic sr = 2 although VC(G0) = 0 <= t. With t <= n - 2 every part-1 index lies in a cell and the proof is correct as written.]

Stars: add k = N0 new A-vertices, each a centre of s = 2k graph edges to fresh B-leaves (privates in C). Each star raises VC and |part 1| by 1. Final: sr = GR = VC(G'') + k (labelling lemma plus Sawin-Tao; R103), part 1 has 2k vertices, and the distribution with mass 1/(2k) on each part-1 vertex (spread over its edges) puts total mass 1/2 on 2k^2 fresh atoms of mass 1/(4k^2) in each of parts 2 and 3, so both marginal entropies are >= log(2k). Thus Q~ = 2k, which by R111 is the asymptotic slice rank and the asymptotic geometric rank. So sr = asymptotic sr (and GR = asymptotic GR) iff VC(G0) > t.

Checks: experiments/s22/r626_order3.py: 16/16 random cases (tau by ILP, Q~ by convex programming) match the predicted tau and Q~ = 2k, and equality holds exactly when VC(G0) > t. r625_srasym.py refactored to be importable (still 30/30).

R129 supersedes R128 (lower order, also geometric rank, and G0 arbitrary).


## Round 627: order-3 subrank versus matching number (obstruction, F052)

Question: can R119 (Q(T_H) = nu(H) with a private index) be pushed down to order 3, i.e. is Q = nu(supp T) for tight 0/1 3-tensors, which would give order-3 subrank hardness via 3DM?

Answer: no. Example (every field): T = e000 + e111 + e222 + e102 (3x3x3). Its support is tight (labels alpha = (0,1,5), beta = (10,3,6), gamma = (-10,-4,-11) sum to zero on the support) and contains the perfect matching {000,111,222}, so nu = 3. But Q(T) = 2: Q(T) = 3 in format 3x3x3 would force T to be GL-equivalent to the unit tensor <3>, whose a-slice space is spanned by rank-one matrices; the a-slice space of T is {[[x,0,y],[0,y,0],[0,0,z]]}, whose rank-one elements (y = 0) span only a plane. Q >= 2 from the induced pair {000,222}.

Mechanism: a single extra cell meeting three matching cells in three different coordinates destroys the diagonal. With a private index (order 4) this cannot happen, which is exactly why R119 needs the free coordinate.

Data (r627_tight.py, F2, 63 random tight supports of sizes 4 and 5): Q = nu in 58 cases, Q < nu in 5; Q = nu_ind (largest induced matching) in 62 of 63, one case with nu_ind = 2 < Q = 3 = nu. So neither nu nor nu_ind is the formula at order 3.

Consequence: order-3 subrank hardness needs a different invariant. Correction (same round): a triangular condition does not help either. The F052 cell (1,0,2) is above the diagonal after relabelling, and e000 + e111 + e222 + e012 (extra cell strictly upper triangular) also has Q = 2 by the same slice argument (slice space {[[x,0,0],[0,y,x],[0,0,z]]}, rank-one elements span a plane). So any extra cell inside the box of a matching seems to cost, yet one F2 case has Q = 3 > nu_ind = 2, so nu_ind is not the formula either. Recorded as C627 without a candidate formula. Not registered.


## Round 628: the C627 exception and more data

Exception H = {(0,1,4),(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)} (4x5x5, F2): nu_ind = 2, Q = 3 = nu. Every 3-matching has the extra cell (0,4,1) in its box. The F2 restriction found by SAT (experiments/s22/r628_exc.py) uses the non-monomial a-functionals a2, a1+a3, a0+a3. Mechanism: the cells (1,3,1) and (3,0,1) are the only cells in rows a1 and a3 and share the coordinate c1, so the combination a1+a3 turns them into the single rank-one slice (b0+b3) x c1; the diagonal then uses b-functionals mixing b0, b3, b4 that separate this merged cell from (0,4,1). So two pendant cells sharing one coordinate can be merged into one cell with new basis vectors, which changes the induced structure. nu_ind is therefore only a lower bound, and a correct formula must be closed under such merges.

Data: 177 further random tight supports (r628_a.txt, sizes 5; r628_b.txt, size 4): Q = nu_ind in all 177 (and Q < nu in 6). Total over rounds 627-628: Q = nu_ind in 239 of 240 cases. [Auditor annotation, run 323: the stored outputs contain 70 (r628_a.txt) + 111 (r628_b.txt) = 181 cases, with Q = nu_ind in all 181 and Q < nu in 13 + 6 = 19; with the 63 cases of round 627 the stored total is Q = nu_ind in 243 of 244. The numbers 177 and 6 of this sentence are not those of the stored files (177 = 66 + 111 is the pair of trial counts used in round 629). The qualitative statement is unchanged. See E323 in the Auditor revision of run 323.]

Assessment: the order-3 invariant looks like 'induced matching up to merging pendant cells', which is a plausible NP-hard quantity (induced matching is NP-hard on bipartite graphs, Cameron 1989), but no upper-bound technique at order 3 matches nu_ind: the R119 Det bound needs a free coordinate, and the slice-space argument of F052 only works when the format equals the target. A proof of hardness needs an order-3 upper bound of induced type. Not registered.


## Round 629: can known upper bounds certify Q = nu_ind at order 3? (F053)

Data (experiments/s22/r629_gap.py, the 231 random tight supports of rounds 627-628, sr = slice covering number tau since constant-sum supports are antichains):
(nu_ind, nu, tau) counts: (1,1,1) 14, (1,1,2) 3, (2,2,2) 113, (2,2,3) 21, (2,3,3) 18, (3,3,3) 48, (3,3,4) 5, (3,4,4) 7, (4,4,4) 2.
So Q (= nu_ind on this data, one exception) is below sr in 54 cases; 29 of them have nu_ind = nu < tau (would be explained by C598 over F2, Q <= nu, still open), and 25 have nu_ind < nu = tau, where neither sr, support functionals (Q~ >= nu^(1) on tight supports with a matching) nor the term-rank bound can certify Q. Only the format argument of F052 does, and only when the format equals the target. [Auditor annotation, run 323: nu_ind < tau in 54 cases, but the one exception (round 628, Q = 3 = nu = tau) is one of the 25 supports with nu_ind < nu = tau, so Q < sr in 53 cases, and the second group has 24 supports with Q < sr plus the exception, where sr = Q. The 231 supports are the first 39, 24, 66, 102 cases of the four stored outputs (this also answers note N1 of run 168). F053 is unchanged. See E323.]

Two exact small facts showing that the right invariant is not local:
(a) An extra cell sharing two coordinates with one diagonal cell can be absorbed: e000 + e111 + e001 = e0 x e0 x (e0+e1) + e1 x e1 x e1 has Q = 2 (new basis c' = e0+e1, e1).
(b) Two such absorbable cells can conflict: e000 + e111 + e001 + e110 = (e0 x e0 + e1 x e1) x (e0+e1) has flattening rank 1 in the third factor, so Q = 1.
So the extra cells can be absorbed only along an acyclic pattern, and cells meeting three diagonal cells in different coordinates (F052) are never absorbed in the tested cases.

Conclusion: order-3 subrank hardness via a combinatorial formula needs a new upper-bound technique certifying Q < sr; the standard upper bounds sr and the support and quantum functionals are at least nu on these supports and fail; GR was not computed here (it equals sr on the R107 class). Recorded as F053. Not registered.


## Round 630: geometric and analytic rank on the F053 supports

For the 25 supports with nu_ind < nu = tau (experiments/s22/r630_gr.py, output r630_gr.txt), exact point counts |V(F_p)| = sum_x p^{n_b - rank_p M(x)} for p = 7, 11, 13 give the analytic-rank values N - log_p|V| (N = n_a + n_b). At p = 13 they lie in [2.28, 2.71] for the 18 cases with (nu_ind, tau) = (2, 3) and in [3.09, 3.55] for the 7 cases with (3, 4); they increase with p, and fitting value = GR - L/ln p on p = 11, 13 gives limits about 2.9 for tau = 3 and 3.9 for tau = 4. A top component of dimension N - 2 (resp. N - 3) with p^{dim} points would already force values <= 2 (resp. 3) at p = 13. So, numerically, GR = tau = sr on all 25 cases, and even the F_13 analytic rank exceeds nu_ind = Q on every case. [Auditor annotation, run 323: 'exceeds nu_ind = Q on every case' fails on case 3 of r630_gr.txt, the round 628 exception: there Q_{F_2} = 3 and the F_13 value is 2.692 < 3 (it exceeds nu_ind = 2). It holds on the other 24 cases. All 75 stored values reproduced by an independent program. See E323.]

Conclusion: geometric rank does not certify the order-3 subrank either; it agrees with slice rank on these tight supports (consistent with C576). F053 extended. The missing order-3 upper bound must be genuinely different from GR, slice rank, analytic rank and the spectral functionals.


## Round 631: slice rank of tensor squares of hypergraph tensors (C582)

Observation. For a simple k-partite hypergraph H with a private index per edge, T_H (x) T_H = T_{H^2}, where H^2 is the Kronecker square (parts V_f x V_f, edges = ordered pairs of edges) and the private index of a pair is the pair of private indices, still private. Since H is simple, two pair-edges agreeing in all k non-private parts are equal, so the labelling lemma applies and sr(T_H^{(x)2}) = tau(H^2) (Sawin-Tao), and similarly for every fixed power.

Lemma (proved). tau(H x H') >= max(tau(H) nu(H'), nu(H) tau(H')). Proof: for a cover D of H x H' and an edge e' of a matching M' of H', the set {v : (v, e'_f) in D for the part f of v} covers H (the pair (e, e') is hit at some part f, giving e_f); different e' in M' use disjoint vertex sets of H x H'.

Data (experiments/s22/r631_sq.py, 65 random 3-partite H): the lower bound holds in all cases; tau(H^2) is NOT a function of tau: tau(H^2) > tau^2 in 10 cases (up to 1.5 tau^2, e.g. tau = tau* = nu = 3 with tau(H^2) = 11 or 12) and < tau^2 in 8 cases (when nu < tau). The natural upper bound is only tau(H x H') <= sum_f |C_f| |V'_f| for a cover C of H, which loses a factor up to the part size.

Consequence for C582: squaring hard vertex-cover instances does not obviously preserve constant gaps; one needs hard instances where tau(H^2) is pinned, e.g. tau = nu (then tau(H^2) >= tau^2) together with a matching upper bound such as a minimum cover inside one part (then C x C covers H^2 and tau(H^2) = tau^2). Recorded as F054; not registered.


## Round 632: near-maximal slice rank is a large but non-constructive property (R130)

Theorem (R130). Fix a rational 0 < eps < 1 and a field F. (a) Largeness: over F_q, all but a q^{-eps n^3 + O(n^2)} fraction of n x n x n tensors have sr >= ceil((1-eps) n) (count: a tensor of slice rank <= r is fixed by a choice of directions (3^r) and r pairs (vector, n x n matrix), at most 3^n q^{r(n+n^2)} tensors). (b) Hardness: deciding sr(T) >= ceil((1-eps) n) for {0,1} tensors T in F^{n x n x n} is coNP-hard (its complement is NP-hard). The same holds for geometric rank in place of slice rank (hardness part; largeness of GR not claimed), and for partition rank (equal to sr at order 3).

Proof of (b). Take a vertex cover instance (G, t) with a 3-colouring and the R100 graph tensor T_G (parts of size <= n0). Let S = T_G (+) <m> (+) zero padding, with m the least integer such that m+t+1 >= ceil((1-eps)(n0+m)) and then z >= 0 zero coordinates so that ceil((1-eps) n) = m+t+1 for n = n0+m+z (the values ceil((1-eps)N) hit every integer as N increases, since 1-eps < 1). The support of S is a hypergraph whose edges have a private vertex (graph cells) or form a matching (the m diagonal cells), so the labelling lemma and Sawin-Tao give sr(S) = VC(H_S) = VC(G) + m, and R107 (private-vertex/matching class) gives GR(S) = VC(G) + m. Hence sr(S) >= ceil((1-eps) n) iff VC(G) >= t+1. m = O(n0/eps), so the reduction is polynomial.

Meaning for natural proofs. In the Razborov-Rudich framework (and its algebraic versions, Forbes-Shpilka-Volk, Grochow-Kumar-Saks-Saraf) a lower-bound argument based on a measure uses a property that is large and constructive. 'sr >= (1-eps) n' is large by (a) but, unless P = NP, not constructive in the strict sense (polynomial time in the n^3 entries) by (b). This does not rule out natural proofs through slice rank: a proof may use a smaller constructive sub-property (e.g. a flattening-rank or Koszul-Young bound that certifies high slice rank on many tensors). It says that the measure itself cannot be the constructive test, in contrast with flattening ranks and Koszul-Young flattenings, which are computable by linear algebra.

Checks: experiments/s22/r632_thresh.py: 180/180 constructions (random graphs, eps in {1/2, 1/5, 1/10}, t in {VC-1, VC}) give sr(S) = VC + m (ILP on the slice covering hypergraph) and threshold m+t+1, with the correct answer; the counting bound is printed for n = 10, 50, 200.


## Round 633: analytic rank version of R130 (R131)

Theorem (R131). Let 0 < eps < 1 be rational.
(a) Largeness over every F_q: a uniformly random T in F_q^{n x n x n} has Pr[AR(T) < (1-eps) n] <= 3 q^{-eps n}.
(b) Hardness: given a {0,1} tensor T in F_q^{n x n x n} with q = 2^s given by s in unary (s polynomial in n; F_{2^s} constructed deterministically, Shoup), deciding AR(T) >= ceil((1-eps) n) - 1/2 is coNP-hard.

Proof. (a) bias(T) = Pr_{x,y}[T(x,y,.) = 0]. For x, y both nonzero, T(x,y,.) is uniform in F_q^n, so E[bias] = ((2q^n - 1) + (q^n - 1)^2 q^{-n}) / q^{2n} <= 3 q^{-n}; Markov gives Pr[bias > q^{-(1-eps) n}] <= 3 q^{-eps n}.
(b) Use S = T_G (+) <m> (+) zero coordinates as in R130. Bias is multiplicative under direct sums and unchanged by zero coordinates, so AR(S) = AR(T_G) + m AR(<1>), with AR(<1>) = 2 - log_q(2q-1) in [1 - log_q 2, 1]. For the R100 graph tensor the stratification formula (R104, paper Section 6) gives q^{N-VC}(1-1/q)^{n12} <= |V(F_q)| <= 2^{n12} q^{N-VC}, i.e. AR(T_G) in [VC - n12 log_q 2, VC - n12 log_q(1-1/q)]. With q >= 2^{4(n12+m)} the total error lies in [-1/2, 1/4], so AR(S) >= m+t+1-1/2 iff VC(G) >= t+1, and m+t+1 = ceil((1-eps) n) by the choice of m and padding in R130.

Remarks. Largeness of GR >= (1-eps) n over a fixed F_q is not claimed: the known comparison AR >= (1 - log_q 2) GR (Cohen-Moshkovitz, Prop. 4.1) bounds GR from above, not below. Partition rank at order >= 4: R114 with R097 should carry over to the padded hypergraph (diagonal cells are allowed matching edges in the labelling lemma, and their projections stay injective); not registered here. [Auditor annotation, run 169: the route through R097 does not work (the projection is injective but need not be an antichain: annotation of run 165 at R114 and the author's own correction in round 634). The statement itself is proved in round 634 (R132) by GR_D <= prk <= sr, without R097.]

Checks: experiments/s22/r633_ar.py: AR additivity under direct sums and AR(<1>) = 2 - log_q(2q-1) verified exactly over F_5; sampled mean bias of random tensors (n = 2, q = 3, 5; n = 3, q = 2) matches the exact expectation and is <= 3 q^{-n}.


## Round 634: partition rank near-maximal (R132) and a correction to the proof of R114

Correction (proof of R114, prk part). The paper derived prk(T_H) = VC(H) from R097 via the projection to parts {1,2,D}. That projection is injective (private index) but need not be an antichain: two hyperedges with the same vertices in parts 1 and 2 project to (v1,v2,p) and (v1,v2,p'), which are comparable under any orders. The statement survives with a different proof: GR_D <= prk <= sr (a partition-rank-one term has a factor avoiding x_D, which vanishes on a hypersurface; proof of R117), and GR_D(T_H) = VC(H) (zero set of the monomials prod_{v in e} x_v is the union of coordinate subspaces of vertex covers). So prk = VC(H) on the R114 tensors for every D >= 3; the same argument covers R120. Paper text corrected. The graph constructions of R101 (endpoints in two parts, private vertices elsewhere) are not affected.

Theorem (R132). For every D >= 4 and rational 0 < eps < 1:
(a) Largeness: over F_q, the fraction of tensors in F_q^{n x ... x n} (order D) with prk < ceil((1-eps) n) is at most 2^{Dn} q^{-eps n^D + O(n^2)}. (A partition-rank-one tensor is fixed by a bipartition (< 2^{D-1} choices) and two factors with at most n^{D-1} + n entries.)
(b) Hardness: deciding prk(T) >= ceil((1-eps) n) for {0,1} order-D tensors is coNP-hard over every field; the same for sr and GR_D.
Proof of (b). Take the R114 tensor T_H of a k-partite hypergraph (k = D-1; vertex cover NP-hard) and S = T_H (+) <m> (+) zero coordinates as in R130. The diagonal cells are disjoint edges of size D-1 whose last index is private, so GR_D(S) = VC(H) + m by the monomial argument, and prk(S) <= sr(S) <= slice covering number = VC(H) + m; with GR_D <= prk all three equal VC(H) + m. Choose m and padding so that ceil((1-eps) n) = t+1+m.

Not covered: strength of forms (R116 is only within a factor 2, so the threshold cannot be pinned exactly); largeness of GR over a fixed F_q (only AR >= (1 - log_q 2) GR is known).


## Round 636: largeness of near-maximal rank over extension fields (R133) and the GR obstruction

Theorem (R133). Let T be uniformly random in F_q^{n x n x n} and let j be 1 or a prime with j <= n, Q = q^j. Then E_T[bias_{F_Q}(T)] <= (2 + 16 j^2) Q^{-n}, so Pr_T[AR_{F_Q}(T) < (1-eps) n] <= (2 + 16 j^2) Q^{-eps n}.

Proof. bias_{F_Q}(T) = Q^{-2n} #{(x,y) in F_Q^n x F_Q^n : T(x,y,.) = 0}. For fixed x, y, the condition says that each slice T_c in F_q^{n x n} is orthogonal to the F_q-coordinates of x (x) y; with X = span_Fq{x_a}, Y = span_Fq{y_b} (subspaces of F_Q) and t = dim_Fq XY (span of products), Pr_T = q^{-n t}. By the linear Cauchy-Davenport inequality for prime degree extensions (Eliahou-Lecouvey Thm 6.2; Bachoc-Serra-Zemor; Hou-Leung-Xiang), t >= min(j, a + b - 1) for a = dim X, b = dim Y >= 1. The number of x with dim X = a is at most 4 q^{a(j-a)} q^{an} (Gaussian binomial times vectors in a fixed a-space). So the (a,b) term is at most 16 q^{e} with e = a(j-a) + b(j-b) + (a+b) n - 2jn - n min(j, a+b-1). If a+b-1 >= j: e <= a(j-a) + b(j-b) + (a+b)n - 3jn, increasing in a, b on [1, j] since j <= n, so e <= -jn. If a+b-1 < j: e = a(j-a) + b(j-b) + n - 2jn <= j^2/2 + n - 2jn <= -jn for 2 <= j <= n. Pairs with x = 0 or y = 0 contribute at most 2 Q^{-n}. Sum over at most j^2 pairs (a,b). Markov gives the probability bound.

Checks: experiments/s22/r636_ext.py: the formula E[bias_j] = Q^{-2n} sum q^{-n t(x,y)} agrees with brute force over all 2^8 tensors (n = 2, q = 2, j = 2: 0.235352 both); ratios E[bias_j]/Q^{-n} for (n,j) = (3,2), (3,3), (4,2): 3.71, 4.34, 3.45 (within the bound 2 + 16 j^2).

Why this does not give largeness of GR over a fixed F_q (open, C636). GR = 2n - dim V over the closure, and AR_{F_Q} = 2n - log_Q |V(F_Q)|. Large AR_{F_Q} only says that V has few F_Q-points; a top-dimensional component of V whose Frobenius orbit has size s contributes about Q^{dim V} points only when s divides j (Lang-Weil, and only for Q large compared with its degree, up to 2^{O(n)}). Our bias bound needs j prime and j <= n, so components with orbit size > 1 not dividing j, or of large degree, are invisible. Hence AR over F_Q can exceed GR (consistent with KMZ: liminf_p AR(T_p) = GR, and AR >= (1 - log_q 2) GR, Cohen-Moshkovitz), and the GR largeness over a fixed F_q stays open.


## Round 637: GR largeness for large fields (R134) and the fixed-q obstruction

Reduction lemma. For T in F^{n x n x n} let N(x) = sum_a x_a T_a (so T(x,y,.) = 0 iff N(x) y = 0) and X_r = {x in Fbar^n : rank N(x) <= r}. Then dim V(T) = max_r (dim{x : rank N(x) = r} + n - r). If dim X_{r0} <= s with r0 = floor((1-eps) n), then strata with r <= r0 contribute <= s + n and strata with r > r0 contribute < n + eps n + 1, so GR(T) >= (1-eps) n - 1 when s <= eps n. Moreover, by the projective dimension theorem, dim X_{r0} <= n - l as soon as X_{r0} meets some l-dimensional subspace L only in 0; take L = span(e_1, ..., e_l), l = n - floor(eps n). So:
(*) if every nonzero x in Fbar^l (first l coordinates) gives rank N(x) > r0, then GR(T) >= (1-eps) n - 1.

Theorem (R134). For every eps in (0,1) there are n0(eps) and, for n >= n0, an integer D(n, eps) independent of q such that for every prime power q a uniformly random T in F_q^{n x n x n} has Pr[GR(T) < (1-eps) n - 1] <= D(n, eps) / q. In particular near-maximal geometric rank is a large property over every field with q >= q0(n, eps).

Proof. The bad event of (*) says that the projective system 'all (r0+1)-minors of N(x) vanish, x in P^{l-1}' has a solution. By elimination theory (Macaulay resultant systems), there are universal integer polynomials R_1, ..., R_m in the entries of T, of degree <= D(n, eps), whose common zero set over any algebraically closed field is exactly the set of T for which the system has a solution. Over Fbar_p the bad set is proper: the determinantal cone {rank <= r0} has codimension (n - r0)^2 >= (eps n)^2 in every characteristic, so a generic l-dimensional space of matrices avoids it once l <= (eps n)^2, i.e. for n >= n0(eps); hence some R_i is nonzero mod p. Schwartz-Zippel for that R_i gives the bound. GR >= (1-eps) n - 1 then follows from (*).

Why fixed q stays open (C636 update). Over a fixed F_q the bad set has q^{n^3} D/q points only bounded by its degree, and D(n, eps) is doubly large (resultants of degree-(r0+1) minors), so the bound is useless unless q >= D. The analytic route (R131, R133) controls F_{q^j}-points only for j <= n prime, while Lang-Weil needs Q >= deg(V)^{O(1)} = 2^{O(n)} and j divisible by the Frobenius orbit sizes of the top components of V(T). A proof for fixed q needs either a rationality statement for those components or a direct combinatorial certificate of (*) over the closure.


## Round 639: bipartite-sum supports; tightness separates Q from nu_ind

Family (experiments/s22/r639_bip.py): bipartite graph B, cells (u, v, (a_u + b_v) mod p) with random labels. Over F2 (117 cases, seeds 1, 2): Q = nu_ind in 74, Q > nu_ind in 43; Q equals the graph induced matching number im(B) in 46. Tightness check (r639_tightchk.py, output r639_tc1.txt, r639_tc2.txt): among cases with Q > nu_ind, 42 of 43 supports are NOT tight (the sums wrap around mod p, giving cyclic group-algebra-like structure), and among tight supports Q > nu_ind occurred once in 29.

Conclusion: the C627 pattern Q = nu_ind is specific to tight supports (2 exceptions in about 270 tight cases so far); on non-tight supports Q routinely exceeds nu_ind (consistent with F045: group-algebra tensors have intersecting support and large subrank). The graph induced matching number of B is not the right invariant for these tensors either. For an order-3 hardness proof one needs a tight family where extra cells inside matching boxes correspond to graph edges; with integer sums a_u + b_v this requires many additive coincidences a_ui + b_vj = a_uk + b_vk, which conflicts with keeping the support tight and the labels injective only mildly; not pursued further this round.


## Round 640: the threshold-2 case of C627 (R135)

Theorem (R135). Let T be a 3-tensor over any field whose support Z is tight (injective labels alpha, beta, gamma with alpha(a)+beta(b)+gamma(c) = 0 on Z). Then Q(T) >= 2 iff Z contains an induced 2-matching (two cells e, f with e_i != f_i for all i and no other cell of Z in {e_1,f_1} x {e_2,f_2} x {e_3,f_3}). In particular Q(T) >= 2 is decidable in polynomial time on tight tensors.

Proof. If: restrict each coordinate to the two values; the restricted tensor is c_e e + c_f f with c_e, c_f nonzero, which is equivalent to <2>.
Only if. Two facts about tight supports: (T1) two distinct cells agree in at most one coordinate (if they agree in two, the sum condition and injectivity force the third). (T2) Z contains no 'Fano' quadruple {(x1,x2,e3), (f1,x2,x3), (x1,g2,x3), (f1,g2,e3)} with f1 != x1, g2 != x2, e3 != x3: adding the label equations of the first and last cell and of the second and third gives 2 gamma(e3) = 2 gamma(x3) over the integers, contradicting injectivity.
Lemma A. If nu_ind(Z) <= 1 then Z lies in a slice or in a star {cells agreeing with some point x in >= 2 coordinates}. Proof: if two cells e, f differ in all coordinates, some mixed cell g of their box lies in Z (nu_ind <= 1); g takes two coordinates from one of e, f, contradicting (T1). So any two cells share exactly one coordinate. If Z is not in a slice, pick e; some f shares coordinate i with e and some g shares j != i. Then f and g share the third coordinate k, and x with x_i = e_i, x_j = e_j, x_k = f_k is a common 'center' (each of e, f, g agrees with x in exactly two coordinates). Any further cell h meets e, f, g in exactly one coordinate each; a case check shows that h agrees with x in >= 2 coordinates, except for h = (f1, g2, e3) in coordinates adapted to x, which is excluded by (T2).
Lemma B. A tensor supported in a slice has Q <= sr = 1. A tensor supported in a star has the form T = x (x) y (x) u + x (x) v (x) z + w (x) y (x) z (x, y, z basis vectors of the center; u, v, w arbitrary). Any restriction to format 2x2x2 has the same form with x', y', z', u', v', w'. Its x-slice space lies in span{P, R}, P = y' (x) u' + v' (x) z', R = y' (x) z'. If y', v' are independent and u', z' are independent, then every element sP + tR with s != 0 has rank 2, so the slice space is not spanned by two rank-one matrices and T' is not <2>. If v' is a multiple of y' (or y' = 0) the second flattening of T' has rank <= 1; if u' is a multiple of z' (or z' = 0) the third flattening has rank <= 1; in both cases T' is not <2>. Hence Q(T) = 1.
Lemmas A and B give: nu_ind(Z) <= 1 implies Q(T) <= 1, over every field and for all coefficients.

Checks: experiments/s22/r640_star.py: among random supports with nu_ind <= 1, all 2180 tight ones lie in a slice or a star (non-tight ones often do not, e.g. the Fano quadruple, the support of the F045 group-algebra tensor); Q_F2 >= 2 iff nu_ind >= 2 on 300/300 random tight supports.

Significance: the first proved case of C627 (Q = nu_ind on tight supports); the argument is purely structural and suggests an induction on r using (T1), (T2) and star-like local structure.


## Round 641: C627 fails at r = 3 over every field (F055); cancellation mechanism

Minimal example (experiments/s22/r641_min.py): the tight support H = {(0,2,3), (0,4,1), (1,3,1), (2,4,0), (3,0,1)} (format 4x5x5) has nu_ind = 2, nu = 3, and Q = 3 over EVERY field: with a-functionals (a3, a2, a0 - a1), b-functionals (b0, b3 + b4, b2) and c-functionals (c1, c0, c3) the restriction is exactly <3> over Z (r641_cancel.py). The diagonal cells are (3,0,1), (2,4,0), (0,2,3); the extra cells (0,4,1) and (1,3,1) share c1, and the combinations a0 - a1 and b3 + b4 send both to the same position (2,1,0) with opposite signs, so they cancel.

So Q is not the induced matching number even on tight supports (C627 as stated is false for r >= 3; R135 settles r = 2). The obstruction to an induced-matching formula is algebraic cancellation between extra cells that share one coordinate and whose other coordinates can be merged into common functionals; over F2 this looks like the pendant merge seen in round 628. Any correct invariant must allow signed cancellations (Det-like, compare the R119 bound at order 4), which makes it plausible that order-3 subrank on tight supports is governed by a rank-type quantity rather than by induced matchings.


## Round 642: degree-2 tight supports (C642)

Data (experiments/s22/r642_deg.py; outputs r642_b.txt, r642_c.txt, r642_d.txt): random tight (constant-sum) supports filtered by the maximum number of cells sharing a coordinate value ('degree'):
- degree <= 2: Q_F2 = nu_ind in all 1090 cases (804 of them with Q >= 3);
- degree 3: 5 failures in 260 (Q = nu_ind + 1), e.g. [(0,3,1),(1,1,2),(2,2,0),(1,0,3),(1,2,1)] with nu_ind = 2, Q = 3.
The F055 cancellation uses a coordinate value (c1) shared by three cells, consistent with this split.

Graph reformulation of the degree-2 class. Let Gamma have the cells as vertices and an edge of colour f between two cells sharing their f-coordinate value; Gamma has maximum degree 3 with a proper 3-edge-colouring. A set S of cells is an induced matching of the support iff S is independent in Gamma and no vertex outside S has degree 3 with all three neighbours in S (such a vertex lies in the box of S). So nu_ind = the largest independent set of Gamma that 'surrounds' no vertex.

Conjecture C642: for tight supports of degree <= 2, Q = nu_ind over every field. Open questions: (a) a proof (R135's structure lemma is the r = 2 case; the cancellation of F055 needs a value of degree 3); (b) NP-hardness of the largest non-surrounding independent set in properly 3-edge-coloured graphs of maximum degree 3 realisable as tight supports. Note: if every vertex has degree <= 2 the problem is trivial (paths and cycles); naive reductions from independent set in cubic graphs by subdividing edges do not remove the surround condition (an original vertex outside S with all its original neighbours in S is surrounded in every canonical solution). If (a) and (b) both hold, order-3 subrank is NP-hard.


## Round 643: complexity side of C642 (partial)

Reformulations. For the cell graph Gamma (max degree 3, proper 3-edge-colouring) of a degree-2 tight support:
(i) nu_ind = max |S| over independent S such that every degree-3 vertex outside S has a neighbour outside S; equivalently |V| minus the minimum vertex cover D in which no degree-3 vertex of D is isolated in Gamma[D] (a degree-restricted 'total vertex cover'; Fernau-Manlove: t-total vertex cover is NP-hard on general graphs).
(ii) The hard constraint equals a penalty: OPT = max over independent I of (|I| - s(I)), s(I) = number of degree-3 vertices outside I with all neighbours in I (dropping one neighbour of a surrounded vertex fixes it and creates no new surrounded vertex).
(iii) If every degree-3 vertex lies in a triangle the graph is claw-free and the constraint is vacuous, so nu_ind = alpha(Gamma) is polynomial (Minty, Sbihi). Hardness must use claws.
(iv) Double subdivision of a cubic H maps alpha(H) to |E(H)| + max_I (|I| - s(I)) on H, i.e. the problem reproduces itself; so the standard subdivision reduction from independent set does not remove the constraint. [Auditor annotation, run 169: the formula of (iv) is false as written. Counterexamples: H = K_{3,3} and the prism, where max_I (|I| - s(I)) = 2 but the optimum on the double subdivision is |E(H)| + 1. Correct value: |E(H)| + max over ALL subsets I of V(H) of (|I| - e(I) - c(I)), with e(I) the number of edges inside I and c(I) the number of tree components of H - I all of whose vertices have degree 3 in H. The conclusion (subdivision does not remove the constraint) is unchanged. See the Auditor revision of run 169, second item, at the end of the file.]

Status: NP-hardness of (i) on realisable subcubic 3-edge-coloured graphs remains open; needs a 3-SAT gadget with claws whose leaves are never all chosen in an optimum, or a literature result on total vertex cover in subcubic graphs. Not registered.


## Round 644: nu_ind is NP-hard on degree-2 tight supports (R136)

Theorem (R136). Computing nu_ind (the largest induced matching of the support) of {0,1} 3-tensors whose support is tight and of degree 2 (every coordinate value in at most two cells) is NP-hard; deciding nu_ind >= K is NP-complete. Consequently, if C642 holds (Q = nu_ind on degree-2 tight supports), computing the subrank of {0,1} 3-tensors is NP-hard over every field for which C642 holds.

Reduction from 3-SAT (clauses on three distinct variables). For a variable x with k occurrences take an even cycle C_x of length 4k; occurrence j of x is attached at vertex 4j+1 (positive literal) or 4j (negative literal); the even vertices are 'x true', the odd ones 'x false', so an attachment vertex lies on the side that is chosen when its literal is false. For each clause c add a vertex c adjacent to its three attachment vertices. Edge-colour each cycle properly with colours 1, 2, 3 so that the free colour at the attachment of the i-th literal of a clause is i (a backtracking colouring always exists; experiments/s22/r644_sat.py), and give the edge c - (i-th attachment) colour i. The cell graph is subcubic and properly 3-edge-coloured; realise it as a support (shared coordinate value per edge, private values for missing colours); the support has degree 2 and is tight (generic labels on the edge values: each attachment has a cycle edge not used by any other degree-3 equation, each clause equation leaves two free labels, degree <= 2 cells absorb the constraint in their private value; checked numerically on every instance with the R122/r635 tightness test).
Claim: OPT = sum_x 2k_x iff the formula is satisfiable (OPT = max non-surrounding independent set = nu_ind).
- If satisfiable: take the side of each cycle given by the assignment and no clause vertex. A clause vertex has a true literal, i.e. a neighbour outside S, so it is not surrounded; an attachment outside S has the clause vertex outside S as a neighbour.
- Upper bound. Let d_x = 2k_x - |S cap C_x| >= 0 (deficiency). The outside vertices of C_x form runs between consecutive S-vertices; if the run lengths are g_i then sum (g_i - 1) = L - 2|S cap C_x| = 2 d_x. Outside vertices with an outside cycle neighbour are exactly those in runs with g_i >= 2. Attachment vertices are at distance >= 3 from each other (one per occurrence, at position 4j or 4j+1), so a run of length g >= 2 contains at most ceil(g/3) <= g - 1 of them; hence at most 2 d_x attachments of C_x lie outside S with an outside cycle neighbour. A clause vertex c in S forces its three attachments outside S and, as they have degree 3 and c in S, each needs an outside cycle neighbour, i.e. lies in a gap; distinct clauses use distinct attachments. Hence #(clause vertices in S) <= (2/3) sum d_x and |S| <= sum 2k_x - sum d_x + floor(2 sum d_x / 3), which is < sum 2k_x unless all d_x = 0. If all d_x = 0, every cycle is one full side, which defines an assignment; no clause vertex can be in S (its attachments outside S would be surrounded), and every clause vertex must have a neighbour outside S (non-surrounding), i.e. a true literal. So OPT = sum 2k_x forces satisfiability.

Checks (experiments/s22/r644_sat.py, r644_sat.txt): 80 random formulas (3-5 variables, 4 to 4n+6 clauses): OPT (ILP) = sum 2k_x iff satisfiable, OPT <= sum 2k_x always, all 80 supports tight. Smallest gadget (one clause, 13 cells, format 7x8x9): nu_ind = 6, Q_F2 >= 6 confirmed, Q_F2 >= 7 inconclusive (SAT timeout) (r644_q.py).


## Round 645: C642 for bipartite claw-free cell graphs (R137) and the link to W^{(+)k}

Theorem (R137). Let T be a 3-tensor (any field, any nonzero coefficients) with tight support of degree 2 in which every cell has at least one private coordinate value (cell graph Gamma of maximum degree 2, i.e. a disjoint union of paths and cycles). If Gamma has no odd cycle, then Q(T) = nu_ind = alpha(Gamma).
Proof. The support is an antichain (tight), so sr(T) equals its slice covering number (Sawin-Tao). A coordinate value covers one cell (private) or two adjacent cells (shared), so the covering number is |V| - nu(Gamma) (Gallai), which equals alpha(Gamma) for bipartite Gamma (Konig). With no degree-3 cells nu_ind = alpha(Gamma) (an independent set of Gamma is an induced matching: a box cell would need all three coordinates shared with the set). So alpha(Gamma) <= Q <= sr = alpha(Gamma).
More generally Q = nu_ind whenever nu_ind equals the slice covering number of the support.

Odd cycles are the first open case. A triangle cell graph is the W tensor (cells (0,0,1), (0,1,0), (1,0,0) are tight and pairwise share one coordinate), so C642 implies Q(W^{(+)k}) = k, an open question recorded as C584 (upper bound 1.89k from quantum functionals). F2 SAT (experiments/s22/r645_cyc.py): Q = alpha for cell graphs C5, C7, C3+C3, C3+C3+C3, C5+C3 (alpha = 2, 3, 2, 3, 3; Q >= alpha + 1 false in each).

So the remaining difficulty of order-3 subrank hardness (via R136) contains the additivity of subrank on direct sums of W-type pieces; slice-rank-type bounds (sr, GR, functionals) cannot certify it (sr(C_{2k+1}) = k + 1 > alpha = k).


## Round 646: odd cycles and W (+) W, data over F3

One-hot SAT over F3 (experiments/s22/r646_w.py, r608_sat3.Qge_sat): Q(W (+) W) >= 3 is FALSE over F3 (r646_ww.txt), so Q(W (+) W) = 2 over F2 and F3; Q(C5-tensor) >= 3 is FALSE over F3 (r646_c5.txt), so Q = alpha(C5) = 2 over F2 and F3. Q(W (+) W (+) W) >= 4 over F3 did not finish (540 s).

Why the standard tools stop at sr: for the odd-cycle tensor T_{C_{2k+1}} every decomposition T = S + R with the lemma Q(S + R) <= Q(S) + sr(R), and every Det-type bound with a free coordinate (only the 2k - 1 inner cells have their private value in a common part), gives k + 1 = sr(T). The single extra unit comes from the one colour-3 edge needed to close an odd cycle; any proof of Q = k must use a non-slice argument as for W (format/slice-space argument), which so far works only when the format equals the target (F052, R135). No theorem registered.


## Round 647: a reduction of C584 to a 'star lemma'

Reduction. Suppose W (+) A >= <r> via functionals alpha_i = (alpha_i^W, alpha_i^A) and similarly beta, gamma. The restriction splits as <r> = R_W + R_A with R_A a restriction of A and R_W = u (x) u' (x) w + u (x) v' (x) w' + v (x) u' (x) w', where u = (alpha_i(e0)), v = (alpha_i(e1)), u' = (beta_j(e0)), v' = (beta_j(e1)), w' = (gamma_k(e0)), w = (gamma_k(e1)) (W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0). So Q(A) >= Q(R_A) = Q(<r> - S) for a 'star' S. Hence:
Star lemma (conjectured, C647): for every field, r >= 1 and every star S = u(x)u'(x)w + u(x)v'(x)w' + v(x)u'(x)w' in F^r (x) F^r (x) F^r, Q(<r> - S) >= r - 1.
Star lemma => Q(W (+) A) <= Q(A) + 1 for every tensor A => Q(W^{(+)k}) = k (C584) by induction.

Proved cases of the star lemma. (i) If two of u, u', w' have a common support index i0 (say u_{i0}, u'_{i0} != 0): take alpha_j = e_j^* - (u_j/u_{i0}) e_{i0}^*, beta_j = e_j^* - (u'_j/u'_{i0}) e_{i0}^*, gamma_j = e_j^* for j != i0. These kill u and u', so S restricts to 0, and <r> restricts to <r-1> (the index-i0 term has gamma(e_{i0}) = 0). The pairs (u, w') and (u', w') work the same way, killing all three terms. (ii) If one of u, u', w' is 0, S has rank <= 1 and is killed by one hyperplane through an index in the support of its first vector.
Open case: u, u', w' nonzero with pairwise disjoint supports. One-hyperplane reductions then leave <r-1> minus a rank-one tensor x (x) y (x) z with y, z of disjoint supports, which can have subrank r - 2 (F052: e000 + e111 + e222 + e012), so a finer argument is needed.

Data (experiments/s22/r647_star.py, r647_disj.py): random stars: 0 failures in 400 (F2, r = 3), 300 (F3, r = 3), 150 (F2, r = 4); exhaustive disjoint case over F2 with u = e0, u' = e1, w' = e2, r = 3: 0 failures in 512.


## Round 648: the star lemma fails; explicit superadditivity of subrank with W (R138, F056)

Search (experiments/s22/r648_cons.py): in the disjoint-support case the three one-hyperplane constructions often fail (28/120 at r = 4, 21/40 at r = 5) although Q >= r - 1 holds, and at r = 5 one instance has Q(<5> - S) < 4 over F2:
u = e0, v = (1,0,1,1,1), u' = (0,0,1,0,1), v' = (0,1,1,0,1), w = (0,0,1,1,1), w' = (0,1,0,1,0)  (S = u(x)u'(x)w + u(x)v'(x)w' + v(x)u'(x)w').

Theorem (R138). Let A = <5> - S for this S (a 5x5x5 tensor with entries in {-1, 0, 1}). [Auditor annotation, run 170: the parenthesis is false over Z. S has entries 3 at (0,2,3), (0,4,3) and 2 at (0,2,1), (0,4,1), so A has entries -3 and -2 there (values of A over Z: -3, -2, -1, 1). The theorem is a statement over F_2, where A is the 25-cell 0/1 tensor <5> + S mod 2, and is not affected; in other characteristics 'A' must be read as the integer tensor <5> - S reduced mod p (this is what rounds 649, 650 use). See the Auditor revision of run 170.] Over F2, Q(A) = 3 while Q(W (+) A) = 5 = Q(W) + Q(A) + 1.
Proof. W (+) A restricts to <5> over every field: map (x, y) in F^2 (+) F^5 to M x + y in each coordinate, where M sends the basis of the W-factor to (u, v), (u', v'), (w', w) respectively; there are no cross terms in a direct sum, so the image is S + A = <5> (checked over Z, r648_wa.py). Upper bound Q(W (+) A) <= Q(A) + sr(W) = 3 + 2 (lemma Q(S + R) <= Q(S) + sr(R)). Q(A) = 3 over F2: Q >= 3 true and Q >= 4 false by exhaustive SAT (r648_wa.py; one-hot encoding, r608_sat3).

Consequences. (1) C647 (the star lemma) is false over F2 (F056), so the route 'Q(W (+) A) <= Q(A) + 1' to C584 is closed: subrank can grow by 2 when W is added. (2) This is an explicit, small instance of the non-additivity of subrank under direct sums (Derksen-Makam-Zuiddam proved non-additivity via generic tensors); here one summand is W, of subrank 1. (3) C584 (Q(W^{(+)k}) = k) and C642 remain open; any proof must use the specific structure of the second summand.


## Round 649: field dependence and minimality of R138 (data only)

- Over F3 the decision 'Q(A) >= 4' for the R138 tensor A did not finish in 560 s with the one-hot SAT encoding (r649_f3.py, r649_f3.txt); R138 stays an F2 statement. [Auditor annotation, run 324: decided by an exact search. Over F_3 the tensor A (integer tensor <5> - S reduced mod 3) has Q(A) = 4: explicit maps to <4> in note P3 of the Auditor revision of run 324, and A is not equivalent to <5>. So over F_3, Q(W (+) A) = 5 = Q(W) + Q(A) and this A is not a superadditivity witness in characteristic 3.] Since the coefficients of A differ between characteristics (overlapping cells of S add up), the example may change in characteristic 0.
- Minimality: 600 further random stars at r = 4 over F2 (r649_r4.txt) and the exhaustive disjoint case at r = 3 give no instance with Q(<r> - S) <= r - 2; r = 5 is the smallest size where a failure was found.
- Remark: Q(W (+) A) - Q(A) = 2 = sr(W) is the largest possible jump for a W summand, by Q(S + R) <= Q(S) + sr(R).


## Round 650: is R138 characteristic-free? (data)

Analytic rank of the R138 tensor A (experiments/s22/r650_gr.py): AR_p = 2.63 (p=2), 3.19 (3), 3.61 (5), 3.80 (7), 3.99 (11), 4.05 (13), 4.13 (17). In characteristic 0 GR(A) is therefore at least 4 (the values exceed 4 and still grow), [Auditor annotation, run 170: heuristic, not a proof. Point counts give AR_p >= GR - O(1/log p) but AR_p can exceed GR, so values above 4 at p <= 17 do not bound GR from below. Data remark only, nothing depends on it.] so GR cannot certify Q(A) <= 3 outside characteristic 2, and the F2 example may well have Q(A) = 4 over C (then W (+) A would be additive there).
Search for a characteristic-free example certified by GR (experiments/s22/r650_search.py): among random {-1,0,1}-stars at r = 5, the smallest values (AR_7 ~ 2.9 to 3.2, AR_11 ~ 3.1 to 3.4) all belong to stars where two of u, u', w' share a support index or one vanishes, i.e. the proved cases of the star lemma (Q >= 4), so their GR is >= 4 as well. No candidate with GR = 3.
Open (C650): is there a characteristic-0 tensor A with Q(W (+) A) = Q(A) + 2? R138 settles only characteristic 2.


## Round 652: odd cycles via support functionals (R139)

Det-type bounds. The R119 argument at order 3 gives Q <= m_{fg}, the largest set of cells pairwise distinct in coordinates f, g (any pair f, g). For the odd-cycle tensor C_{2k+1} every m_{fg} >= k + 1 (removing the edges of one colour leaves paths), and for W all m_{fg} = 2; so these bounds never reach alpha. (W has border subrank 1, since its orbit closure is lower-dimensional than that of <2>, so polynomial invariants could separate in principle, but not Det-type ones.)

Theorem (R139). Let T be a 3-tensor (any field, nonzero coefficients) whose support is a cycle of 2k+1 cells, consecutive cells sharing one coordinate value, every cell having a private value, and the edge colours (the coordinate of the shared value) used k, k and 1 times. [Auditor annotation, run 170: read with the standing conventions of round 642: non-consecutive cells share no coordinate value and no value lies in three cells, so for 2k+1 >= 5 the colouring is proper and the two colours used k times alternate along the path left after removing the third; the proof uses exactly this.] Then Q(T) = k = alpha. (For k = 1 this is Q(W) = 1.)
Proof. Q(T) <= 2^{max_P min_f H(P_f)} (Strassen's upper support functionals in the given basis, minimax over theta). Number the cells x_0, ..., x_{2k} so that the edge of the colour used once joins x_{2k} and x_0, and the other edges alternate between the other two colours. In each of these two coordinates the support has exactly k + 1 values (k shared, one private), so H(P_f) <= log(k+1) with equality iff P_f is uniform. Both uniform forces the masses p_0 = p_2 = ... = p_{2k} = 1/(k+1) and p_odd = 0, and then the third marginal has one atom of mass 2/(k+1) and k - 1 atoms of mass 1/(k+1), so its entropy is log(k+1) - 2/(k+1) < log(k+1). By compactness the maximum of min_f H(P_f) is < log(k+1), hence Q(T) < k + 1. The lower bound is alpha (an independent set of cells is an induced matching).
Numerics (experiments/s22/r652_qt.py, r652_bal.py): Q~(C_{2k+1}) with colour counts (1,k,k) is 1.890, 2.982, 3.995, 4.998, ... (k = 1, 2, 3, 4), just below k + 1. For other colourings Q~ >= k + 1 (e.g. C7 with counts (2,2,3): 4.000; C9 with (3,3,3): 5.670), yet Q = k there as well over F2 (r652_sat.py: Q >= k+1 false for C7 (2,2,3) and C9 (3,3,3)); support functionals cannot certify these. Direct sums: Q~(C3 + C3) = 3.78, so they cannot certify Q(W + W) = 2 either.


## Round 653: one-shot reformulation for cycles and W sums (no theorem)

Patterned decompositions. Because the coordinate values of a 0/1 support are distinct basis vectors, a restriction may send them to arbitrary vectors independently. Hence Q(T) >= r iff <r> = sum over cells of a_cell (x) b_cell (x) c_cell (times the coefficients), where cells sharing a coordinate value share the corresponding factor vector and private values give free factors. For C_{2k+1}: Q >= k+1 iff <k+1> is a sum of 2k+1 rank-one terms in cyclic order, consecutive terms sharing the factor in the prescribed coordinate. For W (+) W: Q >= 3 iff <3> = S1 + S2 with S_i = u_i(x)u_i'(x)w_i + u_i(x)v_i'(x)w_i' + v_i(x)u_i'(x)w_i' (stars).
Flattening bounds give Q <= 2k + 1 - max_f c_f; a proper edge colouring of an odd cycle has c_f <= k, so this is >= k + 1 (useless).
For W (+) W: the a-slice space of S1 + S2 is contained in P1 + P2 with P_i = span{u_i'(x)w_i + v_i'(x)w_i', u_i'(x)w_i'}, so the 3-dimensional diagonal algebra D3 would lie in a 4-dimensional space spanned by two pencils, each containing (generically) a single rank-one direction; together with the analogous b- and c-slice conditions this is a finite case analysis that should exclude <3> = S1 + S2 over every field. Not completed this round. F3 decision for C7 with colour counts (2,2,3) timed out (r653_f3.py).


## Round 654: toward Q(W (+) W) = 2 over every field (partial)

Bilinear-form formulation. The a-slices of W (+) W form the 4-dimensional space L of symmetric 4x4 matrices M = diag(N1, N2), N_j = [[s_j, t_j], [t_j, 0]] (coordinates (0,1 | 2,3)). Q(W (+) W) >= 3 iff there are hyperplanes U, V of F^4 (the images of B^T, C^T), bases x_1..x_3 of U and y_1..y_3 of V, and M_1, M_2, M_3 in L with x_j^T M_i y_k = delta_{ijk}. Equivalently the span L' of the M_i is a hyperplane of L whose restriction to U x V is the diagonal algebra D3, the only elements of L' restricting to rank <= 1 being the multiples of the M_i.
Step 1 (proved). Restriction to U x V lowers rank by at most 2, so each M_i has rank <= 3, i.e. t_1 t_2 = 0. Hence each M_i lies in {t_1 = 0} or {t_2 = 0}, and two of them, say M_1, M_2, lie in the same plane L' cap {t_1 = 0} (or {t_2 = 0}), which they span.
Step 2, case A (proved). Every M in {t_1 = 0} is supported on coordinates {0,2,3}, so e_1 lies in its kernel. Suppose e_1 is in U and in V. Writing e_1 = sum c_j x_j, the identity x_j^T M_i y_k = delta_{ijk} gives e_1^T M_i = c_i eta_i on V; for M_1, M_2 (in {t_1 = 0}) the left side is 0, so c_1 = c_2 = 0 and x_3 is a multiple of e_1; symmetrically y_3 is a multiple of e_1. Then 1 = x_3^T M_3 y_3 is a multiple of e_1^T M_3 e_1 = M_3[1][1] = 0, a contradiction.
Step 2, case B (open): e_1 not in U or not in V. Then a rank-3 element of {t_1 = 0} (kernel exactly span(e_1)) keeps rank >= 2 after restriction, so M_1, M_2 have rank <= 2, i.e. s_1 = 0 or t_2 = 0. In that plane, M = diag(s_1 E_00, N_2) with the first block of rank <= 1; one has to show that the restrictions of such M_1, M_2 together with a third M_3 cannot form the diagonal algebra on hyperplanes U, V. F2 and F3 SAT already exclude it. To be continued; no theorem registered.


## Round 655: Q(W (+) W) = 2 over every field (R140)

Theorem (R140). Over every field, Q(W (+) W) = 2.
Proof. Q >= 2 is clear. Suppose Q >= 3. The a-slices of W (+) W form L = {M = diag(N_1, N_2)}, N_j = [[s_j, t_j], [t_j, 0]], coordinates (0,1 | 2,3) (W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0, whose slices are [[phi_1, phi_0], [phi_0, 0]]). A restriction to <3> gives M_1, M_2, M_3 in L and vectors x_1, x_2, x_3 (spanning a hyperplane U) and y_1, y_2, y_3 (spanning a hyperplane V) of F^4 with x_j^T M_i y_k = delta_{ijk}.
Step 1. M_i restricted to U x V has rank 1 and restriction to hyperplanes lowers rank by at most 2, so rank M_i <= 3, i.e. t_1 t_2 = 0 for M_i. By pigeonhole two of them, say M_1, M_2, lie in {t_1 = 0} (the case {t_2 = 0} is the same after swapping the blocks). Such matrices are supported on coordinates {0, 2, 3}; in particular e_1 is in their kernel. Note also that every M in L satisfies e_1^T M e_1 = e_1^T M e_3 = e_3^T M e_3 = 0 and M e_1 = t_1 e_0.
Case A: e_1 in U and in V. Write e_1 = sum c_j x_j; then e_1^T M_i y_k = c_i delta_{ik}, and for i = 1, 2 the left side is 0, so e_1 is a multiple of x_3; likewise of y_3. Then 1 = x_3^T M_3 y_3 is a multiple of e_1^T M_3 e_1 = 0.
Case B1: e_1 in neither U nor V. Since forms in {t_1 = 0} only see coordinates 0, 2, 3 and U, V map isomorphically onto F^4 / e_1, restriction preserves their rank; so M_1, M_2 have rank 1 themselves, hence are multiples of e_0 e_0^T and e_2 e_2^T. Then x_3, y_3 (annihilated by the dual functionals e_0, e_2) lie in span(e_1, e_3), and x_3^T M_3 y_3 = 0 by the zero pattern of L.
Case B2: e_1 in V, not in U (B3 is symmetric since all M are symmetric). Writing e_1 = sum d_k y_k, the conditions for M_1, M_2 give d_1 = d_2 = 0, so y_3 is a multiple of e_1; then 1 = x_3^T M_3 y_3 forces t_1(M_3) e_0(x_3) != 0, and x_j^T M_3 y_3 = 0 forces e_0(x_1) = e_0(x_2) = 0. On span(x_1, x_2) the forms M_1, M_2 act through their second blocks: with p_j, q_k the (e_2, e_3)-components of x_j, y_k (j = 1, 2; k = 1, 2), p_1, p_2 are independent (a combination with zero components would be a multiple of e_1 in U) and p_j^T N^(i) q_k = delta_{ij} delta_{ik}. Hence N^(1) q_2 = 0 != N^(1) q_1 and N^(2) q_1 = 0 != N^(2) q_2, so q_1, q_2 != 0, both N^(i) are singular, t_2 = 0, N^(i) = s^(i) e_2 e_2^T, and q_1, q_2 lie in span(e_3); but then N^(1) q_1 = 0, a contradiction.
All cases are contradictory, so Q(W (+) W) = 2. No assumption on the field is used. (Consistent with F2 and F3 SAT, rounds 646, 584.)

Remark. This is the first case beyond k = 1 of C584 (Q(W^{(+)k}) = k) proved over every field, and the first one-shot proof for a case where every asymptotic method fails (Q~(W + W) = 3.78, F057). The method (slice-space restriction to hyperplanes and case analysis on the kernel vector e_1) might extend to W^{(+)3} (L of dimension 6 in 6 x 6 matrices, restriction to codimension-2 subspaces).


## Round 656: toward Q(W^{(+)k}) = k (partial)

Data: F2 SAT (experiments/s22/r656_w3.py): Q(W (+) W (+) W) >= 4 is false, so Q(W^{(+)3}) = 3 over F2.

General setting: slices L_k = {diag(N_1, ..., N_k)}, N_j = [[s_j, t_j], [t_j, 0]] on coordinates (a_j, b_j). A restriction to <k+1> gives M_1..M_{k+1} in L_k and (k+1)-dimensional U, V in F^{2k} with x_j^T M_i y_l = delta_{ijl}, M_i restricted to U x V = xi_i (x) eta_i (dual bases).
Facts. (i) Rank: restriction to codimension k - 1 lowers rank by at most 2(k-1), so each M_i has rank <= 2k - 1, i.e. some t_j(M_i) = 0 (for k = 2 this was Step 1 of R140; for large k it is weak).
(ii) Isotropic subspace: Z = span(e_{b_1}, ..., e_{b_k}) satisfies z^T M z' = 0 for all M in L_k and z, z' in Z, and M e_{b_j} = t_j(M) e_{a_j}. Since dim Z = k, U cap Z and V cap Z are nonzero. For z in U cap Z, z' in V cap Z and every i: xi_i(z) eta_i(z') = z^T M_i z' = 0. Hence the indices split into I_U = {i : xi_i nonzero on U cap Z} and I_V = {i : eta_i nonzero on V cap Z}, which are disjoint and nonempty. (For k = 2 the case analysis of R140 refines exactly this splitting.)
Plan: an induction Q(W^{(+)k}) <= Q(W^{(+)(k-1)}) + 1 that deletes one block using the splitting; cannot hold for arbitrary second summands (R138), so it must use that all blocks share the isotropic structure. Not completed.


## Round 657: a tempting general lemma is false (F058)

Conjecture tested: if all a-slices of T are symmetric n x n matrices vanishing on Z x Z for a d-dimensional Z, then Q(T) <= n - d (this would give Q(W^{(+)k}) <= k at once). FALSE: random F2 instances (experiments/s22/r657_iso.py, outputs r657_a.txt, r657_b.txt) violate it in 28 of 398 cases, e.g. n = 4, d = 2 with three slices and Q = 3. So the isotropic structure alone does not bound the subrank; a proof of C584 for k >= 3 must use the block-diagonal form of the slices of W^{(+)k} (as R140 does for k = 2).


## Round 658: constant thresholds are easy (R141)

Theorem (R141). (a) For every fixed prime power q and fixed r, deciding Q(T) >= r for T in F_q^{n1 x n2 x n3} can be done in time poly(n)^{O(q r^3)}. (b) Over an algebraically closed field of characteristic != 2, for T given over a subfield (e.g. Q), deciding Q(T) >= 2 is in deterministic polynomial time.
Proof. (a) Q(T) >= r iff there are matrices A, B, C (r x n_f) with R = (A, B, C).T = <r>. The entries of R are trilinear polynomials in the 3rn unknowns. The indicator delta(R) = prod_{ijk} (1 - (R_ijk - [i=j=k])^{q-1}) is a polynomial of degree D = 3(q-1) r^3 in the unknowns, and Q(T) >= r iff delta is not the zero function on F_q^{3rn}. A polynomial is the zero function iff its reduction modulo x^q - x (in every variable) is zero, and the reduction of a degree-D polynomial in m variables has at most (m+1)^D monomials; multiplying out the r^3 factors while reducing takes time (3rn+1)^{O(D)}.
(b) Over an algebraically closed field (char != 2) a 2 x 2 x 2 tensor is equivalent to <2> iff its Cayley hyperdeterminant Det is nonzero. Hence Q(T) >= 2 iff the polynomial P(A,B,C) = Det((A,B,C).T) (degree 12 in 6n unknowns) is not identically zero, which can be checked deterministically by expanding it (O(n^{12}) monomials), or by Schwartz-Zippel.
Remarks. Hardness of subrank (R119, order 4; R136 + C642, order 3) therefore needs the threshold r to grow with n; R119's instances have r = nu(H) ~ n. Open (C658): is 'Q(T) >= r' fixed-parameter tractable in r, or W[1]-hard? (The R119 family itself is FPT in r, since k-dimensional matching parameterised by the solution size is FPT.) Over F_q with r = 2 and q odd the condition is that Det((A,B,C).T) is a nonzero square, which (a) also covers. Over Q, Q(T) >= 2 asks for a rational point where Det is a nonzero square (e.g. the structure tensor of Q(i) has Q = 1 over Q and Q = 2 over C), whose complexity is not settled here.


## Round 659: parameterised complexity of subrank (C658), literature and assessment

- Chen-Ye (arXiv:2506.16132) prove that for order-3 tensors over any field the geometric rank is bounded by a quadratic polynomial in the subrank, i.e. Q(T) >= c sqrt(GR(T)). This suggests a win-win FPT strategy (GR >= C r^2 forces Q >= r; otherwise GR, hence slice rank, is O(r^2)), but GR and slice rank are NP-hard to compute (R100-R103), so it does not give an algorithm; and bounded slice rank does not obviously bound the format.
- Hardness side: the families used so far are FPT in r: order-4 hypergraph tensors (Q = nu, k-set packing is FPT) and the R136 gadgets (bounded degree, where induced matching is FPT). W[1]-hardness would need an unbounded-degree encoding of Induced Matching or Clique, but C642 (Q = nu_ind) is only plausible for degree 2.
- Gap results (Strassen; Christandl-Gesmundo-Zuiddam; Gesmundo-Zuiddam: asymptotic subrank of a nonzero 3-tensor is 1, 1.88, 2 or >= 2.68) concern asymptotic values and do not decide the one-shot question.
No theorem; C658 stays open.


## Round 660: Q(W^{(+)k}) = k over every field (R142); C584 solved

Relation of R138 to Chen-Ye. Chen-Ye (arXiv:2506.16132, Cor. 1.8) bound Q(S (+) T) by C(Q(S)) + C(Q(T)) with C quadratic for order 3, confirming that the quadratic gap of Derksen-Makam-Zuiddam (a generic, non-explicit construction) is optimal in order. R138 is complementary: an explicit 5 x 5 x 5 example with a W summand and gap 1 over F2.

Theorem (R142). Over every field, if <r> is a sum of m restrictions of W, then m >= r. Equivalently Q(W^{(+)k}) = k for all k (C584).
Proof. A restriction of W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0 is a 'star' S = u (x) u' (x) w + u (x) v' (x) w' + v (x) u' (x) w' with arbitrary vectors; a restriction of a direct sum W^{(+)k} by block maps is the sum of the restrictions of the summands, so W^{(+)k} >= <r> iff <r> is a sum of k stars. Induction on r (r = 0 trivial). Let <r> = S_1 + ... + S_m. The (1,1,1) coefficient of <r> is 1, so some star S = S_p has S(1,1,1) = u_1 u'_1 w_1 + u_1 v'_1 w'_1 + v_1 u'_1 w'_1 != 0; hence two of u_1, u'_1, w'_1 are nonzero. If u_1, u'_1 != 0, apply the functionals alpha_l = e_l^* - (u_l/u_1) e_1^*, beta_l = e_l^* - (u'_l/u'_1) e_1^*, gamma_l = e_l^* (l = 2..r). They kill u and u', hence all three terms of S; they map <r> to <r-1> (the index-1 term has gamma(e_1) = 0); and they map every other star to a star. If u_1, w'_1 != 0, use hyperplanes killing u (in the a-factor) and w' (in the c-factor), and the plain projection in the b-factor: the terms with u and the term v (x) u' (x) w' die, and the index-1 term of <r> dies because beta(e_1) = 0. If u'_1, w'_1 != 0, kill u' and w' similarly. In all cases <r-1> is a sum of m - 1 stars, so m - 1 >= r - 1 by induction.
Remarks. (1) R140 is the case k = 2, now with a two-line proof. (2) The argument needs every summand to be a restriction of W: for W (+) A the star may have zero diagonal and cannot be removed (this is exactly what happens in R138, where u, u', w' have pairwise disjoint supports). (3) The same substitution argument works for any tensor B with the property that every restriction S of B with S(1,1,1) != 0 can be killed by a restriction mapping <r> onto <r-1>; it gives Q(B^{(+)k}) <= k. (4) Consequences for C642: cell graphs whose components are triangles (W), paths and even cycles satisfy Q = nu_ind (combine R142 with Q(A (+) B) <= Q(A) + sr(B) and R137). Remaining: odd cycles of length >= 5 with balanced colourings (R139 covers colour counts (1,k,k)) and cells of degree 3.


## Round 661: subrank of supports with cell graphs of maximum degree 2 (R143)

Theorem (R143). Let T be a 3-tensor over any field (any nonzero coefficients) whose support Z has every coordinate value in at most two cells and every cell with at least one private value (equivalently, its cell graph Gamma has maximum degree <= 2: disjoint paths and cycles, any edge colouring). Then Q(T) = alpha(Gamma) = nu(Z) (the largest set of cells with pairwise distinct coordinates). No tightness is needed.
[Auditor note, 2026-12-12, run 171: the word 'equivalently' in the parenthesis is false and the theorem is to be read with the first hypothesis (value degree <= 2 and a private value in every cell), which is what the proof uses. That hypothesis implies maximum degree <= 2, not conversely: the support {(0,0,1), (0,1,1), (1,0,0), (1,1,0)} has value degree 2 and a 4-cycle as cell graph (alpha = 2), no cell has a private value, and T = (e0 (x) e1 + e1 (x) e0)_{a,c} (x) (e0 + e1)_b has Q = 1 over every field. The two hypotheses are equivalent when no value lies in three cells and no two cells share two values, in particular on tight supports of value degree <= 2. See the Auditor revision of run 171 at the end of the file.]
Proof. Lower bound: an independent set S of Gamma is an induced matching, since a cell in the box of S would share all three coordinates with cells of S and so have degree 3; restrict to the box. Upper bound by substitution, induction on |Z|. If T >= <r>, then <r> = sum over cells x of a_x (x) b_x (x) c_x with a_x = a_y whenever x, y share their a-value, etc. (coordinate values are independent basis vectors, so a restriction sends them to arbitrary vectors). The (1,1,1) entry of <r> is 1, so some cell x has a_x(1), b_x(1), c_x(1) != 0. Let f, g be two coordinates containing all the shared values of x (x has at most two). On factor f use the functionals e_l^* - (v_l/v_1) e_1^* (l >= 2) for the f-vector v of x, similarly on factor g, and the plain projection onto indices 2..r on the third factor. This kills every cell whose f- or g-vector is that of x, in particular x and its neighbours in Gamma, maps <r> to <r-1>, and maps the remaining cells to a patterned decomposition over a sub-support of Z - N[x]. By induction r - 1 <= alpha(Gamma - N[x]) (alpha is monotone under deleting vertices), and alpha(Gamma - N[x]) <= alpha(Gamma) - 1 (add x). So r <= alpha(Gamma).
Corollaries. R142 (disjoint triangles: Q(W^{(+)k}) = k), R137, R139 and all odd cycles with any colouring; C642 holds whenever no cell has degree 3.
Degree 3 is genuinely different: for a claw (F052, e000 + e111 + e222 + e102) the substitution bound gives 3 when the covering cell is a leaf, while Q = 2 by the format argument. So the R136 gadgets (which need claws; claw-free instances are polynomial) remain exactly the open part of C642.


## Round 662: why substitution alone cannot finish C642 (F059)

Patterned decompositions over a support with a claw: if c is a cell of degree 3 sharing its a-, b-, c-values with cells l_1, l_2, l_3, then in any patterned decomposition the term of c is a_{l1} (x) b_{l2} (x) c_{l3}; it is determined by its neighbours.
Substitution (R143) shows Q(T) <= 1 + max_x min_{pair} Q(restriction supported on T - N_pair[x]), where x is the cell covering a chosen diagonal entry. Since deletions are forced on us and Q of a restriction with a smaller support is only bounded by invariants that are monotone under deleting cells, the best invariant this argument can certify is mu(T) = max over sub-supports P of nu_ind(P). On the R136 gadgets mu equals sum_x 2k_x for every formula (delete all clause cells: the remaining cycles have alpha = sum 2k_x and no degree-3 cells), so mu does not separate satisfiable from unsatisfiable formulas. The single claw shows the loss concretely: substitution gives Q <= 3, while Q = 2 (F052).
[Auditor note, 2026-12-20, run 326 (E326): the equality 'mu equals sum_x 2k_x for every formula' is false. With mu(T) = max over sub-supports P of nu_ind(P) as defined in this paragraph, mu(T) = alpha(Gamma) (take P = a maximum independent set of cells; conversely nu_ind(P) <= alpha(Gamma(P)) <= alpha(Gamma)), and on an R136 gadget with at least one clause alpha(Gamma) >= sum_x 2k_x + 1: for a clause c take in each of its three cycles the side that does not contain the attachment of c, any side in the other cycles, and c itself. The one-clause gadget has mu = 7 and sum 2k_x = 6 (this is also the value of round 668). What the conclusion uses is only mu >= sum_x 2k_x for every formula (the parenthesis proves exactly this), so 'mu does not separate satisfiable from unsatisfiable formulas' and F059 stand; in fact mu > nu_ind on every gadget. See the Auditor revision of run 326 at the end of the file.]
Conclusion: a proof of C642 on supports with claws must exploit that a claw centre's term is the product of its neighbours' shared factors (as the format argument of F052/R135 does), not just deletions. Recorded as F059.

Addendum (round 662): the format argument works inside the patterned decomposition. For a single claw (centre sharing values with leaves l1, l2, l3), a restriction to <3> gives <3> = a (x) (p (x) p' + b (x) c) + q (x) b (x) q' + s (x) s' (x) c with vectors in F^3. The a-slice space D3 of <3> (diagonal matrices) is then spanned by pp' + bc^T, bq'^T and s'c^T; its only rank-one elements are the lines of E_11, E_22, E_33, so b ~ e_i, q' ~ e_i, s' ~ e_j, c ~ e_j with i != j, and pp' + lambda e_i e_j^T (lambda != 0) must be diagonal with a nonzero third diagonal entry, which forces rank >= 2 for pp', a contradiction. So Q(claw) <= 2 follows from slice-space reasoning in F^r, where the format always equals the target. General framework: group cells by shared a-values (groups of size <= 2), D_r is contained in the span of the matrices M_G = sum over the group of b_x c_x^T, and D_r has exactly r rank-one lines. Developing this for the R136 gadgets is the plan for round 663.


## Round 663: reduction of C642 to a claw-deletion lemma (R144)

Setting: supports Z with every coordinate value in at most two cells. A centre is a cell with no private value (all three values shared). For such Z, an induced matching I (pairwise distinct coordinates, no other cell in the box of I) is an independent set of the cell graph surrounding no centre (a cell outside I with all values covered must be a centre, since a private value is covered only by the cell itself). nu_ind is the maximum size of such I.

Lemma L (C663). For a centre z with neighbour set N(z) (cells sharing a value with z): Q(T_Z) <= max_{y in N(z)} Q(T_{Z-y}).

Theorem (R144). Let Z_cl be the class of such supports whose centres are pairwise non-adjacent (no two centres share a value). Over a fixed field, Q = nu_ind on Z_cl (all nonzero coefficients) iff L holds on Z_cl.
Proof. (=>) nu_ind(Z) <= max_y nu_ind(Z - y): take an optimal I; if z in I, every neighbour is outside I, pick any; if z is outside I, it is not surrounded, so some neighbour y is outside I. In both cases I is valid in Z - y (deleting a cell outside I removes no box-witness requirements, and box cells of I in Z - y are box cells in Z). Then Q(Z) = nu_ind(Z) <= nu_ind(Z - y) <= Q(Z - y) since Q >= nu_ind always (restriction to the box of an induced matching).
(<=) Induction on the number of centres. With none, every cell has a private value and R143 gives Q = alpha(Gamma) = nu_ind. Otherwise pick a centre z; by L, Q(Z) <= Q(Z - y) for some y in N(z); y is not a centre (centres are non-adjacent), and Z - y is in Z_cl with fewer centres (z gains a private value). By induction Q(Z - y) = nu_ind(Z - y). Finally nu_ind(Z - y) <= nu_ind(Z): let I be valid in Z - y; I is independent in Z; a centre c of Z outside I that shares a value with y has that value covered only through y, which is not in I, so c is not surrounded; any other centre of Z is a centre of Z - y with the same values and is not surrounded by assumption. Hence Q(Z) <= nu_ind(Z) <= Q(Z).

Remarks.
- L is exactly what the claw case needs; for the single claw (r = 3) it is the slice-space argument of round 662. Substitution (R143) does not give it (F059).
- F2 checks (experiments/s22/r663_claw.py, r663_*.txt): 35 centres in random supports (tight and non-tight), L holds in all 35.
- Tightness matters for C642: random non-tight supports of value degree 2 with Q_F2 = nu_ind + 1 (two found, recorded in OPEN_PROBLEMS C663). L still held there.
- The R136 gadgets are not in Z_cl: an attachment cell (two cycle edges plus the clause edge) is a centre adjacent to the clause centre. A pendant attachment (cycle vertex - pendant - clause) makes centres non-adjacent but loses the clause constraint, because the pendant can then never enter an optimal set (it would surround its cycle vertex). An NP-hard family for nu_ind inside Z_cl is therefore the second missing piece; together with L it gives NP-hardness of order-3 subrank.


## Round 664: searching for hard instances with non-adjacent centres (F060)

In Z_cl every non-centre has degree <= 2 and every centre has three non-centre neighbours, so removing the centres leaves paths, and the cell graph is a cubic multigraph K on the centres with each edge e subdivided by m_e >= 1 vertices (plus pendant paths). Given S = I cap centres, each subdivided edge is solved independently, and the only coupling is that a centre outside S must have an incident path that does not point at it.
[Auditor note, 2026-12-20, run 326: 'every centre has three non-centre neighbours' needs the support to be linear (two cells share at most one value), which Z_cl as defined in round 663 does not require: in {(0,0,0), (0,0,1), (1,1,0)} the cell (0,0,0) is a centre with two neighbours and the support is in Z_cl. Round 664 is to be read for linear (in particular tight) supports; R144 itself does not use this sentence.]
m_e = 2 for all e: a path u - a - b - w contributes 1 unless both ends are in S (then 0); with both ends outside S it points at one or both ends. So nu_ind(Gamma) = |E(K)| + P(K), P(K) = max_S |S| - #(tree components of K - S). For cubic K, |E(K - S)| = 3n/2 - 3|S|, so #trees >= 2|S| - n/2 and P(K) <= min(|S|, n/2 - |S|) <= n/4, with equality iff |S| = n/4 and every component of K - S is unicyclic (a perfect code gives this, K - S being 2-regular). Numerically P(K) = n/4 for every random cubic graph tried (120 graphs, n = 8, 12, 16), including those without a perfect code, and nu_ind(Gamma) = |E| + P(K) by ILP in all cases (r664_pc.py).
[Auditor note, 2026-12-12, run 171: in P(K) the maximum must be taken over sets S that are independent in K (as the next sentence assumes when it writes |E(K - S)| = 3n/2 - 3|S|), or the term - e(S) (number of edges of K inside S) must be added; the two versions have the same maximum. As literally written (all S) the formula is false: S = V(K) gives |E| + n, while the true value for K4 is 7 = |E| + 1, for K_{3,3} and the prism 10 = |E| + 1. Same slip as in round 643 (iv), corrected in run 169.]
m_e in {1, 3} for all e: a path with both ends outside S gains 1 extra exactly when it points at both ends; feasibility asks for an independent S and a subgraph of K - S of maximum degree <= 2 with |S| + |F| = n, i.e. a 2-factor of K - S. Polynomial.
[Auditor note, 2026-12-12, run 171: this sentence is inaccurate, the conclusion 'Polynomial' is right and in fact trivial. S need not be independent in K (centres are never adjacent in the cell graph), a path with an end in S loses nothing (m = 1 contributes 0, m = 3 contributes 1 in every case), and the extra edges F form a subgraph of K - S of maximum degree <= 2, so |F| <= n - |S|. Hence nu_ind = n + #{e : m_e = 3} for every cubic K and every pattern m in {1, 3}, attained by S = all centres; no 2-factor is needed. Confirmed exhaustively on K4, K_{3,3}, the prism.]
So the hardness of R136 sits on the centre-centre edges and is not reproduced by uniform subdivision. Mixed subdivision patterns are not excluded.


## Round 665: a local lemma that covers the R136 gadgets (R145)

Definitions as in round 663 (value degree <= 2, centre = cell without private value). Let Z* be the tight such supports in which every connected component of the cell graph contains a non-centre. Deleting cells keeps tightness and value degree, and turns every neighbour of a deleted cell into a non-centre, so Z* is closed under deletion. The R136 instances are in Z* (cycle cells away from attachments are non-centres).

Lemma L* (C665). For Z in Z* and a centre z with at least one non-centre neighbour: Q(T_Z) <= max_{y in N(z)} Q(T_{Z_y}), with Z_y = Z - y if y is not a centre and Z_y = Z - {y, z} if y is a centre.

Theorem (R145). Over a field F: Q = nu_ind on Z* (all nonzero coefficients) iff L* holds on Z*.
Proof. Facts about nu_ind (I valid = independent in Gamma, no centre outside I has all its values covered by I; on value degree <= 2 this is exactly an induced matching).
(a) nu_ind(Z_y) <= nu_ind(Z). If y is not a centre: a valid I for Z - y is independent in Z; a centre of Z sharing a value with y has that value covered only via y, which is not in I; other centres keep their neighbourhoods. If y is a centre adjacent to z: the same for centres adjacent to y or z, and z, y themselves are outside I and share a value, so neither is surrounded.
(b) nu_ind(Z) <= max_y nu_ind(Z_y). Let I be optimal. If z in I, its neighbours are outside I; take a non-centre neighbour y0, and I is valid for Z - y0. If z is not in I, some value of z is uncovered; z has no private value, so the neighbour y sharing it is outside I; I is valid for Z - y (y non-centre) or for Z - {y, z} (y centre).
(i) => (ii): Q(Z) = nu_ind(Z) <= nu_ind(Z_y) <= Q(Z_y) for the y from (b) (Q >= nu_ind always).
(ii) => (i): induction on |Z|. With no centre, R143 gives Q = alpha(Gamma) = nu_ind. Otherwise a component with a centre also has a non-centre, and on a path from a centre to a non-centre the last centre has a non-centre neighbour; L* and induction give Q(Z) <= Q(Z_y) = nu_ind(Z_y) <= nu_ind(Z) by (a), and Q >= nu_ind.
Consequence: with R136, L* over F implies that the subrank of {0,1} 3-tensors over F is NP-hard. R144 is the special case of non-adjacent centres; F060 (hard instances with non-adjacent centres) is no longer needed.
Checks (experiments/s22/r665_lstar.py): over F2, random tight value-degree-2 supports with a centre having both a centre and a non-centre neighbour: 24 supports, 61 centres, Q = nu_ind in all, L* in all 61. On random non-tight supports L* failed 4 times, each where Q = nu_ind + 1, as the equivalence predicts. So a proof of L* must use tightness.


## Round 666: where tightness enters (F061)

Observation 1. In a tight support two distinct cells share at most one coordinate value (if they shared two, the constant-sum labelling would give equal labels in the third coordinate, and labels are injective). Every non-tight counterexample of rounds 663-665 to Q = nu_ind has such a doubled pair (e.g. (6,6,4), (6,6,3)).
Observation 2 (F061). Linearity is not enough: the support W8 = {(3,1,3), (0,0,0), (1,3,1), (0,2,3), (1,2,2), (2,1,2), (3,0,1), (2,3,0)} is linear, every value lies in exactly two cells (all cells are centres), its cell graph is the Wagner graph (alpha = 3), nu_ind = 2 (every independent 3-set surrounds a centre), and Q >= 3 over F2 and F3. It is not tight. It lies outside the R145 class (its only component has no non-centre).
[Auditor note, 2026-12-12, run 172: 'Q >= 3 over F2 and F3' is confirmed for the tensor with all coefficients 1 (exact search; Q = 3, since Q >= 4 is false over both fields). Over F3 it depends on the coefficients: rescaling the 12 values changes the sign pattern of the 8 cells by even-weight vectors only (each value lies in two cells, the cell graph is connected), so there are two classes; with an odd number of coefficients -1 the tensor has Q = 2 = nu_ind over F3 (exact search), with an even number Q = 3. So W8 refutes 'Q = nu_ind for linear value-degree-2 supports' for the 0/1 tensor over F2 and F3, not for every choice of nonzero coefficients. Not tight: confirmed (every solution of the labelling equations identifies the a-values 0 and 3, among others).]
Observation 3. Inside the R145 class every random linear support tested (186 non-tight, 63 tight) has Q = nu_ind over F2, and L* held at all 151 centres with a non-centre neighbour.
Consequences. The proof of R145 itself uses tightness only to stay inside the class where C642 is claimed. So the following would suffice for order-3 subrank hardness: L* for linear value-degree-2 supports whose components each contain a non-centre. A proof of L* must use either linearity together with the non-centre condition, or the full labelling; the Wagner example shows that some global ingredient is needed when a component is all centres, so the non-centre neighbour of z (which carries a private value) must play a role in the argument.
Remark on substitution: value deletions (deleting all cells that contain a given value) never increase nu_ind on value-degree-2 supports (two deleted cells sharing the value protect each other), so the sub-supports produced by zero vectors in substitution are harmless; the obstruction of F059 is only the choice of the covering cell (a claw leaf), not the vanishing cells.


## Round 667: which cells obstruct substitution on the R136 gadgets

Substitution step (R143) with a free choice of the covering cell: in a patterned decomposition of <r>, every diagonal index i is covered by at least one cell x (a_x(i) b_x(i) c_x(i) != 0), and we may use any covering cell of any index. Killing two coordinates {f, g} of x through index i maps <r> to <r-1> and deletes exactly the cells containing x's f-value or g-value; zero vectors in the image only delete further values, which never increases nu_ind (round 666). Call x good if some pair {f, g} has nu_ind(Z - cells(x_f) - cells(x_g)) <= nu_ind(Z) - 1.
Data (experiments/s22/r667_good.py, r667_good*.txt; R136 gadgets with 3 variables and 1 to 8 clauses, 27 instances, all satisfiable, nu_ind by ILP):
- every cycle cell, every cell next to an attachment and every attachment cell is good (261 + 522 + 261 checks);
- clause cells are bad in 68 of 87 cases; for a bad clause the best pair gives nu_ind(Z_pair) = nu_ind(Z) exactly (17 of 17 recorded values), never more.
So on a full gadget the substitution step loses only when every diagonal index is covered solely by clause cells, and then it loses at most 1. Two gaps remain before this gives Q <= nu_ind on the gadgets: (1) the sub-supports reached after one step are no longer gadgets, so goodness must be shown for the whole family of value-deleted sub-gadgets (not checked); (2) the case 'all indices covered only by clause cells' must be excluded or charged; note it cannot be excluded for small r (r = 1 via a single clause cell), so any such lemma must use r > nu_ind. Recorded as C667.


## Round 668: the substitution invariant mu (F062)

Computed exactly by memoised recursion over subsets of cells (r668_mu.py): W: mu = nu_ind = 1; C5: mu = nu_ind = 2; claw: mu = 3, nu_ind = 2; one-clause R136 gadget (13 cells): mu = 7, nu_ind = 6. Since value deletions can isolate a claw around any centre and muhat maximises over value deletions, substitution alone loses at least one unit per isolatable claw; this closes C667. The only known argument that handles a claw is one-shot (format / slice space in F^r, round 662). Next: a hybrid step that applies the slice-space argument to the claw around the covering leaf while substitution handles the rest, i.e. L* itself.

Wagner example (F061) made explicit (experiments/s22/r668_wagner.py, r668_wagner.txt): an F2 restriction to <3> maps the a-values 2 and 3 to the same vector (1,0,0) and the b-values 0 and 2 to the same vector (0,0,1). So it factors through the merged support {(0,0,0),(0,0,3),(1,0,2),(1,3,1),(2,0,1),(2,1,2),(2,1,3),(2,3,0)}, which is non-linear (doubled pairs (0,0,0)-(0,0,3) and (2,1,2)-(2,1,3)) and still has nu_ind = 2 but Q >= 3. Thus the linear counterexample reduces to the doubled-pair phenomenon after merging values. A proof of L* must therefore control restrictions that identify coordinate values: in a tight support merging two values destroys the labelling, which is where tightness (not just linearity) should enter, together with the non-centre neighbour that blocks the all-centre Wagner-type configuration.


## Round 669: hybrid certified bound; the claw direct-sum question (C669)

Hybrid bound (experiments/s22/r669_hybrid.py, r669_hybrid.txt), all rules rigorous over every field: substitution (as in mu), Q <= sr <= tau (slice covering number = |Z| - maximum matching of the cell graph), the split rule Q(A (+) B) <= Q(A) + sr(B) (from Q(S + R) <= Q(S) + sr(R)), and Q(claw) = 2 (round 662). Results: claw 2 (= nu_ind), W (+) W 2 (= nu_ind), but claw (+) claw 5 (nu_ind 4) and the one-clause gadget 7 (nu_ind 6). The split rule pays tau = 3 for the second claw, so the hybrid bound fails exactly on direct sums of claws. F2: Q(claw (+) claw) >= 4 (SAT, instant); Q >= 5 did not finish in 9 minutes (r669_claw2.py).

C669 (claw additivity). Is Q(claw (+) X) <= Q(X) + 2 for every tensor (or every support tensor) X? With the substitution and split rules this would let the hybrid bound absorb isolated claws; it is the claw analogue of C584 (Q(W^{(+)k}) = k, solved by R142).
Partial proof (pivot lemma). Let (A, B, C) restrict claw (+) X to <r>, and write the image of the claw as alpha (x) (beta (x) gamma + beta' (x) gamma') + delta (x) beta (x) eps + zeta (x) eta (x) gamma (centre z = alpha beta gamma, leaves sharing alpha, beta, gamma respectively). If some index i has alpha_i beta_i gamma_i != 0 (the centre covers a diagonal index), project each factor along alpha, beta, gamma with pivot i: the claw image is killed (each cell contains one of alpha, beta, gamma in the right factor), and <r> maps to <r-1> + D with D rank one (the pivot term). Projecting once more along the first factor of D, with pivot m != i and dropping coordinate m in the other factors, gives <r-2>. Hence X >= <r-2>, i.e. r <= Q(X) + 2. More generally, if the claw image can be killed by one-dimensional kernels in the three factors whose pivot indices take at most two distinct values, the same bound follows; the bad case is pivots forced onto three distinct indices (the analogue of the disjoint-support case of C647, which R142 avoided by using the cell covering a diagonal index). Remaining case: the centre covers no diagonal index.


## Round 670: the claw lemma (reformulation of C669) and its easy cases

Reformulation. A restriction of claw (+) X to <r> writes <r> = C + Y with Y a restriction of X and C claw-patterned: C = a(x)b(x)g + a(x)b2(x)g2 + d(x)b(x)e + z(x)h(x)g with arbitrary vectors in F^r (centre a b g; leaves sharing a, b, g). Conversely X = <r> - C is allowed. Hence
  C669 (Q(claw (+) X) <= Q(X) + 2 for all X)  <=>  claw lemma: Q(<r> - C) >= r - 2 for every claw-patterned C.
(This is the claw analogue of the star lemma C647, which is FALSE over F2 at r = 5 (R138). The claw lemma behaves differently in all tests.)
Kill certificates of cost 2 (each gives Q(<r> - C) >= r - 2, proofs as in round 669):
- the four 'kill triples' (one vector per factor hitting all four cells) are (a,b,g), (a,h,e), (d,b2,g), (z,b,g2); if in one of them two vectors have intersecting supports, put both pivots at a common index i and the third pivot at any k in the support of the third vector: dropping {i,k} leaves <r-2> (the pivot terms are killed by the dropped coordinates); if all three pivots coincide, <r-1> + rank one, again >= <r-2>; a zero vector kills its cells for free;
- 'drop2': two coordinates D such that every cell has a factor vector supported in D.
Data (experiments/s22/r670_claw.py, r670_cert.py, r670_r4.txt, r670_r5.txt, r670_cert5.txt, r670_cert6.txt; F2, SAT for Q >= r - 2):
- r = 4: 158086 random claw images (131675 with the centre covering no diagonal index): no failure;
- r = 5: 5123 random images, no failure; 1.78 million sparse images classified, 479 without a certificate, all 479 satisfy Q(<r> - C) >= 3;
- r = 6: 1101 certificate-free sparse images, all satisfy Q >= 4.
So the certificate-free cases need absorption rather than killing (e.g. <m> + u(x)e_i(x)e_i is equivalent to <m+1> when u has a component on an unused coordinate). Next: find the general absorption certificate and prove the claw lemma; then the hybrid bound gets the rule Q(claw (+) X) <= Q(X) + 2.


## Round 671: projection certificates do not suffice; a merge-cancellation mechanism

General projection certificates (experiments/s22/r671_cert.py): choose two coordinates U and in each factor a 2-dimensional subspace W_f injective on U, such that every claw cell has a vector in W_f and every e_l (l in U) lies in some W_f; projecting along W_f onto the other coordinates maps <r> - C to <r-2>. On the sparse F2 images that had no simple certificate in round 670, these cover 476/624 (r = 5) and 2188/2745 (r = 6); the rest (148 + 557) are not covered, yet all satisfy Q(<r> - C) >= r - 2.
Explicit uncovered example (r671_ex.py, r671_ex.txt), r = 5: a = b2 = g2 = e2, b = d = e = e4, g = e3, z = e1, h = e0. The leaves l_a = e2^3 and l_b = e4^3 cancel two diagonal terms, leaving <5> - C = e000 + e111 + e333 + e(2,4,3) + e(1,0,3). An F2 restriction to <3> maps factor-1 values 1 and 2 to the same output, factor-2 values 0 and 4 to the same output, and keeps factor 3; the two off-diagonal cells (2,4,3) (the centre) and (1,0,3) (the leaf l_c), which share the factor-3 vector e3, are sent to the same position (1,2,0) and cancel. Over other fields the same works with a sign. So the claw lemma needs a third type of certificate: identify coordinates so that two surviving cells that share a vector cancel (value merging, the same mechanism as in the Wagner example, round 668). Next: a certificate search with projections, drops and merge-cancellations, then a proof organised by which cells cancel diagonal terms.


## Round 672: reducing the claw lemma to two leaves

Step: project along a vector shared by the centre and one leaf (a in factor 1, b in factor 2 or g in factor 3), with a pivot i in its support, and drop coordinate i in the other factors. This kills the centre and that leaf at cost 1 and leaves <r-1> minus the images of the two other leaves. Test on the hard sparse F2 cases (no simple certificate, round 670) (experiments/s22/r672_two.py, r672_t5.txt, r672_t6.txt): some choice leaves Q >= r - 2 in 627/653 (r = 5) and 1008/1026 (r = 6) cases. The 44 failures are cases where two leaves are (up to the shared coordinates) diagonal unit terms, e.g. l_a = e2^3 and l_b = e4^3, which cancel two diagonal entries of <r>; there the remaining centre and third leaf must be removed for free, which is the merge-cancellation of round 671.
A second idea fails: C vanishes on u-perp x v-perp x w-perp for each kill triple (u, v, w), so Q(<r> - C) >= Q(<r> restricted to u-perp x v-perp x w-perp); but for pairwise disjoint supports (e.g. u = e1, v = e2, w = e3) this restriction is only <r-3>.
Planned proof structure: (A) a kill triple with intersecting supports (done, cost 2); (B) otherwise the two-leaf step, which needs a two-leaf lemma: Q(<m> - R1 - R2) >= m - 1 for rank-one R1, R2 unless both are 'diagonal-like' (characterise exactly); (C) the double-cancellation case handled by merging. 


## Round 674: literature check, leaf rule, and a meta-observation

Literature (see LITERATURE.md, round 674): no NP-hardness result for subrank of 3-tensors found; subrank is known to be non-additive (Derksen-Makam-Zuiddam).
Value-deletion rule (rigorous, trivial): for every coordinate value v, the cells containing v form one slice, so Q(Z) <= 1 + Q(Z - cells(v)) by Q(S + R) <= Q(S) + sr(R). The 'leaf rule' Q(Z) <= 1 + Q(Z - x - y) for a leaf x with neighbour y is the case v = shared value of x (85/85 F2 checks, r674_leaf.py, as it must). Adding it to the hybrid recursion does not help claws or the C4 + pendant (both stay at nu_ind + 1).
Meta-observation. On an NP-hard family (such as the R136 gadgets) no polynomial-time computable upper bound on Q can equal nu_ind unless P = NP. This explains why slice covering, flattening ranks, support functionals and the asymptotic subrank (polynomial on tight supports) all fail, and why every working argument so far is either one-shot local (format, slice space) or exponential (substitution invariants). A proof of L* must be of this type: a local exchange argument applied inside an arbitrary restriction, not a computable certificate.


## Round 675: C642 verified on actual R136 gadgets over F2 (format SAT)

Format reduction: if the smallest dimension of T is r, then Q(T) >= r iff there are B, C with B T_p C^T diagonal for every slice T_p in the smallest factor and the r x r matrix of diagonals invertible (A must be invertible, so (I (x) B (x) C) T = (A^{-1} (x) I (x) I) <r>). This removes the A variables and an r x r block of the SAT search. Sanity checks (experiments/s22/r675_gadget.py, r675_gadget.txt): <3> yes; claw no (Q = 2); <3> + e_012 no; W no.
Gadgets (r675_gadget.py, r675_many.py; output r675_gadget.txt and below): for R136 gadgets whose smallest dimension is nu_ind + 1, the check decides Q >= nu_ind + 1 over F2:
- one-clause gadgets (formats 7x8x9 and 7x7x10, nu_ind = 6): Q >= 7 is false in all 10 instances (instant);
- two-clause gadgets (format 13x15x20, nu_ind = 12): Q >= 13 false in both instances (up to 259 s).
With Q >= nu_ind (lower bound) this gives Q_F2 = nu_ind exactly on these 12 gadgets (13 to 26 cells), the first verification of C642 on genuine R136 instances (round 644 only had Q >= 6 and a timeout). Gadgets with smallest dimension >= nu_ind + 2 are out of reach of this trick.


## Round 676: the full-factor case (Lemma F, C676)

Correction of the round 675 plan: making the smallest dimension d equal to target + 1 does not help (unsatisfiable instances need Q <= target - 1). The right padding is d = target T: then Q >= T means Q = d (the tensor is full in its smallest factor), and NP-hardness would follow from
  Lemma F (C676): for a tight value-degree-2 support with smallest dimension d (the a-coordinate), Q(T_Z) = d implies nu_ind(Z) = d.
Evidence (experiments/s22/r676_full.py, r676_t.txt, r676_t2.txt; F2, format SAT): 204351 full random tight supports, nu_ind = d in all. Without tightness it fails (29193 of 160645 non-tight full supports, always with doubled pairs, r676_n.txt).
Structure in the full case. A is invertible, so in a patterned decomposition every a-group matrix M_p = sum over cells x in group p of b_x c_x^T is diagonal, M_p = diag(D_p), with D invertible. A cell with a private a-value therefore has b_x, c_x proportional to the same unit vector e_i. By Cauchy-Binet, det D = sum over selections S (one cell per a-value) of det[b_x o c_x]_{x in S}. Test (r676_det.py, r676_d*.txt): over F2, in 433,000 full supports the selections with nonzero determinant are induced matchings except in 50 supports; in those 50 supports no induced selection has nonzero determinant (odd number of non-induced ones), although an induced matching of size d exists. So the Cauchy-Binet selection argument is not enough as it stands; the choice of the restriction (B, C) must be adjusted (e.g. by row operations preserving the diagonal pattern) or the argument made over the field rather than via one expansion.
Padding obstruction for R136: with the a-coordinate equal to colour 1, d = T forces every a-value to be covered by every satisfying side choice; a cycle cell without a colour-1 edge (unavoidable when a clause takes the colour-1 edge of an attachment, by parity of the remaining path) has a private a-value that both sides would have to cover. So the R136 realisation has d >= T + 1; a gadget redesign with d = T is needed (open).
[Auditor note, 2026-12-20, run 327 (M327): the conclusion d >= T + 1 is correct, but the reason given covers only part of the cases. Count from the definition of round 644, for any colour c used as the a-coordinate: the gadget has 2T + m cells (m = number of clauses) and every colour-c edge identifies two cells, so d_c = T + (U_c + m) / 2, where U_c is the number of cycle cells with no colour-c edge at all (these are the cells with a private value of colour c). Each clause has exactly one colour-c edge, hence d_c >= T + ceil(m / 2) >= T + 1 for every proper colouring, and d_c - T grows with m (used in round 684). A cycle cell with a private a-value is NOT unavoidable: U_c = 0 occurs (two clauses whose colour-c attachments lie at odd distance on the same cycle; then d_c = T + 1 with m = 2, which is the format 13 x 15 x 20 of round 675). Machine check: audits/scripts/audit_r674_r684_pass2.py, test 6.]


## Round 677: toward Lemma F (C676), induction through a private-a cell

Setting: Z tight, value degree <= 2, d a-values, Q(T_Z) = d (full). Then A is invertible, and in the patterned decomposition every a-group matrix M_p = sum_{x in G_p} b_x c_x^T equals diag(D_p) with D invertible. Combinatorial target: in the bipartite graph G_bc (vertices: b- and c-values; one edge per cell, labelled by its a-value; maximum degree 2, no multiple edges by linearity) choose one edge per a-group so that the chosen edges form an induced matching of G_bc (no other edge joins two chosen endpoints); this is exactly an induced matching of Z using all d a-values.
Proved steps (any field):
(1) A cell x alone in its a-group has b_x = lambda e_i, c_x = mu e_i for one output index i (a rank-one diagonal matrix).
(2) If y shares x's b-value then y's a-group has two cells: otherwise M_{p_y} = b_y c_y^T is diagonal with b_y ~ e_i, so c_y ~ e_i and rows p_x, p_y of D are both multiples of e_i^T, contradicting invertibility. The same for the cell w sharing x's c-value.
(3) y and w are in different a-groups, and Z' = Z - {x, y, w} is full with d - 1 a-values: dropping output index i in the second and third factors kills x, y, w (their b- or c-vector is a multiple of e_i) and leaves <d> with e_i^{(x)3} removed; dropping index i in the first factor too gives <d-1> as a restriction of T_{Z'}, so Z' has at least d - 1 a-values, i.e. exactly the d - 1 values other than p_x (if y, w shared a group, only d - 2 would remain). Also Z - x is full with d - 1 a-values by the same projection.
(4) By induction (Lemma F for Z') there is an induced matching I' of Z' using all its a-values; the a-groups of y and w are singletons in Z', so their partners y2, w2 are in I'. I = I' + x has distinct values and the only possible box cells are y (if its c-value partner is in I') and w (if its b-value partner is in I').
Remaining step: an exchange argument choosing I' so that y and w are not surrounded. Data (experiments/s22/r677_priv.py, r677_p1.txt, r677_p2.txt; F2): in 199772 full tight supports every one has a size-d induced matching, and each of the 279860 private-a cells lies in some size-d induced matching, so the induction hypothesis can be strengthened to 'every private-a cell lies in a size-d induced matching'.

Round 677, continued: refining the induction.
(5) Work with Z'' instead of Z': delete every value whose vector (in factors 2, 3) is a multiple of e_i, with all its cells. These cells vanish after dropping output index i, so T_{Z''} still restricts to <d-1>, hence Z'' has the d - 1 a-values other than p_x and is full (value deletions keep tightness and value degree).
(6) Analysis of y's group {y, y2} (b_y ~ e_i): diagonality of M_{p_y} gives either b_{y2} ~ e_i (impossible: then y and y2 both vanish and p_y is lost, contradicting (5)) or b_{y2} supported in {i, j}, c_{y2} ~ e_j for an index j != i, and c_y in span(e_i, e_j) with c_y ~ e_i exactly when b_{y2}(i) = 0.
[Auditor note, 2026-12-12, run 172: in the second alternative c_{y2} is a NONZERO multiple of e_j: if c_{y2} = 0 then M_{p_y} = b_y c_y^T is diagonal, so c_y ~ e_i and the rows p_x, p_y of D are both multiples of e_i^T, contradicting invertibility (the argument of (2)). With b_y = lambda e_i, c_{y2} = mu e_j the row i of M_{p_y} gives c_y = (M_ii e_i - b_{y2}(i) mu e_j) / lambda, where M_ii is the (i,i) entry of M_{p_y}; c_y may be 0 when b_{y2}(i) = 0 (then the c-value of y is deleted in Z'' as well, reading 'multiple' as including 0).]
(7) If b_{y2}(i) = 0, the c-partner t of y has c_t = c_y ~ e_i, so t is deleted in Z'' and y cannot be surrounded by I'' + x. Symmetrically for w.
(8) Remaining case b_{y2}(i) != 0: then c_t = c_y has support {i, j}; after dropping i, y2 is a singleton a-group of Z'' acting as a diagonal cell at index j, and t's c-vector is a multiple of e_j; by the argument of (2), t's a-group has two cells. Here an induced matching of Z'' avoiding t is needed; the natural strengthening of the induction hypothesis is: in a full restriction, a cell whose b- or c-vector is a multiple of the index of a singleton group other than its own neighbour can be avoided. Not yet proved.
[Auditor note, 2026-12-12, run 172: 'c_t = c_y has support {i, j}' should read 'support {j} or {i, j}' (it is {j} when the (i,i) entry of M_{p_y} is 0, by the formula in the note to (6); this happened in all 388 instances of case (8) met in the audit test, d <= 3). The rest of (8) only uses that c_y has a nonzero e_j component and is unaffected. The sentence about t's a-group is about Z'' and presupposes that t survives in Z'' (its b-vector is not a multiple of e_i); if t is deleted, y cannot be surrounded, as in (7).]


## Round 678: a pattern version of Lemma F fails only through characteristic-2 cancellations

Strong F (pattern version): for every full restriction (B, C) there is an induced matching S using all a-values and a permutation sigma with b_x(sigma p) c_x(sigma p) != 0 for the chosen cell x of each group p. F2 test (experiments/s22/r678_strong.py, r678_s1.txt, r678_s2.txt): holds for 204513 of 204535 full restrictions; the 22 failures involve characteristic-2 cancellation inside an a-group, e.g. cells (0,1,4), (0,3,1) with b-vectors e0, e0 + e2 and c-vectors e0 + e2, e2 give M_0 = E00 + 2 E02 + E22 = E00 + E22 over F2, so a group can be diagonal without each cell being 'diagonal-like'. Lemma F itself still held in all these cases. So the pattern version is a plausible route in characteristic != 2 (to be tested over F3), while characteristic 2 needs the weaker statement.
Case census (r678_cases.py, r678_cases.txt): among 80748 full tight supports, 20821 (26%) have no private-a cell (every a-value in two cells), so the induction of round 677 must be complemented by an argument for the all-pairs case; the smallest such examples are 2x2x4 supports with 4 cells (two a-groups, b-values each in two cells).


## Round 679: the pattern version of Lemma F is false in every characteristic; Lemma F holds over F3

F3 format solver (experiments/s22/r679_f3.py, one-hot CNF, returns B and C; r679_f3a.txt, r679_f3b.txt): on random tight value-degree-2 supports (smallest factor first), 42024 full supports, nu_ind = d in all 42017 checked (Lemma F holds), but the pattern version fails 7 times.
Characteristic-free failure: cells (1,0,4), (1,1,2) form an a-group with b-vectors e0 - e2, e2 and c-vectors e0, e0 (any field): M = (e0 - e2) e0^T + e2 e0^T = E00 is diagonal although the second cell covers no output index and the first has an off-diagonal part; over F2 and F3 the same happens with -1 = 1 or 2. So a group can be diagonal through cancellation between its two cells (parallel c-vectors, or parallel b-vectors), and the covered-index pattern of a restriction need not contain an induced matching (round 678's 'characteristic 2' diagnosis was too narrow).
Reformulation for a proof. Lemma F is equivalent to: if no induced matching uses all d a-values, then Q < d. The obstruction is either of Hall type (some k a-groups whose cells meet fewer than k b-values or c-values: then the slice covering number is < d, so Q <= sr < d) or of surround type (every system of representatives with distinct b- and c-values surrounds a centre, as in the claw). In the full case the whole slice space of <d> is the span of the diagonal group matrices M_p, which is exactly the setting where the claw argument of round 662 worked; the task is to turn the surround obstruction into a contradiction with 'all M_p diagonal and D invertible', allowing for cancellations inside 2-cell groups.
[Auditor note, 2026-12-20, run 327 (E327): the dichotomy 'Hall type or surround type' is false with the definition of Hall type given in the parenthesis. Counterexample (tight: a-labels 0, 10, 100, b-labels 1, -9, 5, -95, c-labels -1, -11, -5, -105; value degree 2; linear): Z0 = {(0,0,0), (0,2,2), (1,0,1), (1,1,0), (2,2,3), (2,3,2)}. Every choice of one cell per a-value repeats a b-value or a c-value (so there is no system that could 'surround a centre'), but every set of k a-groups meets at least k b-values and at least k c-values, and the slice covering number of Z0 is 3 = d. So 'Q <= sr < d' is not available for Z0 (its tensor is nevertheless not full over F_2: Q < 3, by two independent exhaustive programs). The obstructions without a system of distinct b- and c-values (the 'Hall obstructions' as counted in round 680) are therefore not all certified non-full by slice covering; only those with covering number < d are. Correct trichotomy for a support without a perfect induced matching: (i) covering number < d (then Q < d, rigorous); (ii) no system with distinct b- and c-values although the covering number is d (Z0); (iii) systems exist and each surrounds a cell. Lemma F asserts non-fullness in (ii) and (iii). Nothing registered uses the false dichotomy: R146 (round 683) treats shared-value conflicts and surround conflicts in one conflict graph. Machine check: audits/scripts/audit_r674_r684_pass2.py, test 5.]


## Round 680: surround obstructions are never full; index structure in the full case

Data (experiments/s22/r680_surround.py, r680_a.txt, r680_b.txt; F2): among random tight value-degree-2 supports (smallest factor first) there were 297085 Hall obstructions (no one-cell-per-a-value system with distinct b- and c-values), 610248 supports with an induced system, and 130852 surround obstructions (systems exist, all surround a cell); every surround obstruction is non-full, as Lemma F predicts. The smallest surround obstructions are the claw (4 cells) and, at 6 cells, the all-centre hexagon-type supports such as {(0,2,1),(1,2,0),(2,1,0),(2,0,1),(0,1,2),(1,0,2)}.
Index structure (proved, any field). Let J_p be the support of the diagonal of M_p (|J_p| = rank M_p in {1, 2}). Since D is invertible, the sets J_p have a system of distinct representatives, so the multigraph on the output indices [d] with one edge (or loop) J_p per a-group has d edges on d vertices and satisfies Hall's condition; hence every component has as many edges as vertices, i.e. it is unicyclic (a loop or a double edge counts as a cycle), and the representative systems are the orientations in which every vertex receives exactly one edge (forced on the trees, two choices on each cycle).
[Auditor note, 2026-12-12, run 173: for a loop the 'two choices' coincide (one orientation); trees hang off the cycle, so a double edge (or a loop) is in general NOT a whole component. Otherwise no gap found.]
For a rank-2 group {x, x'} the vectors b_x, b_x', c_x, c_x' are supported in J_p (rows and columns outside J_p of M_p vanish and c_x, c_x' are independent). For a rank-1 group the two cells have parallel c-vectors (or parallel b-vectors) and may have b-vectors outside J_p that cancel, e.g. (e0 - e2) e0^T + e2 e0^T = E00; these cancellation groups are exactly what breaks the covered-index argument. Next: treat cancellation groups by showing that a value shared with another group forces the corresponding J's to meet, and run the selection along the unicyclic structure.


## Round 681: clean restrictions exist; Lemma F as a sparsification statement

Enumeration (experiments/s22/r681_enum.py, r681_enum.txt; F2): for the 6-cell supports on which a particular full restriction violated the pattern version, all 852 full restrictions (B, C) were enumerated; 804 satisfy the pattern version, and all restrictions of minimum weight (number of nonzero entries of B and C) satisfy it.
Observation (trivial but useful): a full restriction of minimum possible weight 2d has one nonzero per row of B and of C, i.e. it selects one b-value and one c-value per output index; together with invertible A this is a coordinate restriction, which exists iff there is an induced matching using all a-values. So Lemma F is equivalent to: whenever Z is full, it has a monomial full restriction (sparsification). Weight profile of the example: 12 restrictions of weight 6 (all clean), pattern failures only at weights 10, 11, 14.
Local descent fails: in the first example, 36 of the 840 non-minimal full restrictions have no full restriction of smaller weight within Hamming distance 2. So a sparsification proof needs structured moves (e.g. replacing a b-value's vector by a combination along a J-cycle, or exchanging the roles of two cells of a cancellation group), not single-entry flips.


## Round 682: row-replacement move; P2 reformulated as a SAT-type problem

Row replacement (analysis). Replacing row i of B and C by the unit vectors of the b- and c-value of one cell x keeps the restriction full iff (a) the columns of C at c(x) and at c(y) (y the b-partner of x) vanish outside row i, (b) the columns of B at b(x) and at b(w) (w the c-partner of x) vanish outside row i, and (c) (D^{-1})_{i, p(x)} != 0 (Cramer, column i of D becomes e_{p(x)}). Conditions (a), (b) fail in general, so single-row replacement is not a sparsification move; this matches the failure of 2-flip descent.

P2 reformulated. Deciding whether a tight value-degree-2 support has an induced matching using all a-values ('perfect induced matching', PIM) is a satisfiability problem: one binary choice per two-cell a-group (singleton groups are forced); two cells sharing a b- or c-value give a 2-clause (not both chosen); a cell y with mate m, b-partner u and c-partner v gives the 3-clause (y or not u or not v) (y must not be left out with all three values covered). Lemma F would give NP-hardness of order-3 subrank exactly when PIM is NP-hard on tight supports, so P2 = NP-hardness of PIM. First design attempts (variable chains where T_k shares its b-value with F_{k+1}, giving consistent chains with private c-values for literal connections; a clause using the surround 3-clause of a cell q1 whose b- and c-partners are the other two clause groups) fail because the cell carrying the 3-clause has no free value left to be tied to its own literal. A computer search for gadgets (small groups of cells with prescribed external values, brute-force over choices) is the next step.


## Round 683: perfect induced matchings are 2-SAT (R146), closing the full-factor route (F064)

Theorem (R146). Let Z be a support with every value in at most two cells and any two cells sharing at most one value. An induced matching using all a-values exists iff there is a choice of one cell per a-group that is independent in the conflict graph K, where u ~ v iff u and v share a b-value or a c-value, or u and v are the b-partner and the c-partner of a common cell y. Hence the problem is 2-SAT (one Boolean variable per two-cell a-group, singleton groups forced) and polynomial.
Proof. Let S contain one cell from each a-group. Distinct b- and c-values among S are the shared-value conflicts. Every a-value is used, so a cell y outside S has its a-value covered; it lies in the box of S iff its b-value and its c-value are also covered, i.e. iff its b-partner u and its c-partner v are both in S (a value of y in one cell only is never covered by S, since y is not in S). So S is induced iff no shared-value conflict lies in S and, for every y not in S with both partners, not both of u, v are in S. If y is in S then u, v are not in S anyway (shared values), so the last condition may be imposed for every y; it is then the pairwise conflict u ~ v. Equivalently, at each cell y at most one of y, u, v is chosen.
Check (experiments/s22/r683_pim.py, r683_t.txt, r683_n.txt): brute force and the 2-SAT test agree on 828,108 random linear tight supports and 497,963 linear non-tight ones.
Consequences. (i) The plan of rounds 675-682 (gadgets with smallest dimension equal to the target, Lemma F, PIM hardness) cannot work unless P = NP (F064). (ii) If Lemma F holds, deciding Q = d (fullness in the smallest factor) is polynomial on tight value-degree-2 supports, a polynomial island inside the NP-hard regime of R136 (where d >= target + 1). (iii) NP-hardness of order-3 subrank still reduces to L* (C665).


## Round 684: bounded deficiency is polynomial (R147); minimal obstructions

R147. nu_ind >= d - k iff some k a-values can be dropped so that the rest has a perfect induced matching: a cell whose a-value is unused is never surrounded, and the surround conditions of the remaining cells are the same in Z and in Z minus the dropped groups (a partner in a dropped group is unpicked either way). Each test is 2-SAT (R146), so nu_ind is computable in O(d^k poly) when d - nu_ind <= k. Check (experiments/s22/r684_defic.py, r684_a.txt, r684_b.txt): the formula equals brute-force nu_ind on 1429156 random tight supports (deficiencies 0 to 4). Consequence: NP-hardness of nu_ind (R136) and, through C642, of order-3 subrank lives only at unbounded deficiency d - target, which the R136 gadgets have (d - T grows with the number of clauses).
Hereditary fullness. Deleting one a-slice is subtracting a slice-rank-one tensor, so Q(Z[P']) >= Q(Z) - (d - |P'|); hence if Z is full in its a-factor, so is every sub-support on a subset of a-values. Lemma F is therefore equivalent to: every minimal PIM obstruction (minimal set of a-values without a perfect induced matching) is non-full.
Catalogue (r684_minobs.py, r684_m1.txt, r684_m2.txt): greedy minimal obstructions fall into 366 coloured-isomorphism classes in one run (2 to 10+ cells); those whose a-dimension is not the smallest are trivially non-full (Q <= smaller dimension), and every class with a smallest a-dimension that was tested is non-full by the format SAT. There is no small finite list, so Lemma F needs a general argument (e.g. along the 2-SAT implication cycle of the obstruction).


## Round 686: deficiency parameterisation (C685), why the witness constraint is ternary

Encoding attempts. (a) One variable X_p per group: deleting group p must also delete the witness clauses (not u or not v) of its cells y, which do not contain X_p; replacing a witness clause by 2-clauses through X_p is impossible: with the group used, the constraint is 'u and v not both', independent of which cell of p is picked, while every 2-clause through X_p would constrain u or v alone. (b) Two variables per group (s_y, s_m; hard 'not both', soft 'at least one' of cost 1 = clause-deletion Almost 2-SAT): the witness constraint becomes 'u and v imply not s_m' (u already excludes s_y through the shared b-value), a 3-clause. (c) An auxiliary variable W_y with (not u or W_y), (not W_y or not v) makes the witness deletable, but its deletion must be tied to the deletion of group p at no extra cost, i.e. bundle deletion. So the problem is Almost 2-SAT with bounded-size clause bundles (one bundle per a-group: at most 2 shared-value clauses per cell plus the witness clauses of its two cells) on a bounded-degree constraint graph. XP holds (R147); FPT is plausible (bounded bundles, bounded degree, iterative compression) but not established; W[1]-hardness would need long-range interactions that bounded degree makes unlikely.


## Round 687: hitting versus packing of PIM obstructions

The deficiency def(Z) = d - nu_ind is the minimum number of a-groups whose deletion leaves a perfect induced matching (R147), i.e. a hitting number for the family of a-value sets P with no PIM on Z[P]. If Lemma F holds, every such P has Q(Z[P]) <= |P| - 1, and Q(S + R) <= Q(S) + sr(R) gives Q(Z) <= d - 1 from one obstruction; with k group-disjoint obstructions one would want Q(Z) <= d - k, which requires an additivity of losses across obstructions that share b- and c-values. Even granting that, the packing number can be smaller than the hitting number: on 210662 random tight supports with positive deficiency (experiments/s22/r687_pack.py, r687_pack.txt; obstructions enumerated up to 5 groups), deficiency = packing in 206674 cases, deficiency 2 with packing 1 in 3846, deficiency 3 with packing 2 in 141 (one deficiency-1 case had its only obstructions above the size cap). So C642 does not follow from Lemma F plus obstruction packing; the loss must be counted globally (as in L*).


## Round 687 (continued): Lemma F without cancellation groups (R148)

Theorem (R148). Z tight, every value in at most two cells, d a-values. Suppose T_Z has a full restriction in which every two-cell a-group matrix M_p has rank 2. Then Z has an induced matching using all a-values.
Proof. In a full restriction A is invertible and M_p = diag(D_p) with D invertible. Let J_p = supp D_p. Singleton groups: the cell has b, c ~ e_i, J_p = {i}. Two-cell groups have rank 2, J_p = {i, j}, and all four vectors lie in span(e_i, e_j) (rows and columns of M_p outside J_p vanish and the two c-vectors, resp. b-vectors, are independent). As D is invertible there is a bijection sigma with sigma(p) in J_p; the multigraph on [d] with edges J_p is unicyclic in every component (round 680).
Two cells in different groups sharing a value have a common vector, supported in J_p and J_q; it is nonzero (a zero vector would make its group rank < 2 or kill a singleton row of D), so J_p and J_q meet.
Pick in each group p a cell x_p with b(sigma p) c(sigma p) != 0 (exists since D_{p, sigma p} != 0).
(a) If x_p and x_q share a value, the shared vector is nonzero at sigma p and at sigma q, so J_p = J_q = {sigma p, sigma q}: p, q form a double edge, a whole component of the index multigraph.
(b) If x_p, x_q are the b- and c-partners of a cell w in group r (r != p, q by linearity), then sigma p and sigma q lie in J_r, so J_r = {sigma p, sigma q}, and sigma r in J_r contradicts injectivity. So no picked cell is surrounded through partners in different picked groups except inside double edges.
(c) A double-edge component {p, q} with J = {i, j}: all its cells have vectors in span(e_i, e_j), and no other group has an index in {i, j}, so its cells share no value with cells outside (the shared vector would be supported in a disjoint J); hence neither shared-value nor witness conflicts connect it to the rest. Z[{p, q}] is full (fullness is hereditary), tight, with two a-values; by exhaustive enumeration (experiments/s22/r687_d2.py) the 2-a-value supports without a perfect induced matching are two cells sharing a value (second dimension 1, Q <= 1), W (Q(W) = 1 over every field), and the parity support e000 + e011 + e101 + e110, which is not tight; so Z[{p, q}] has a perfect induced matching, and we use it for p and q.
[Auditor note, 2026-12-12, run 173: GAP in (a) and (c), repaired in the Auditor revision of run 173 at the end of this file. A double edge need not be a whole component of the index multigraph (a unicyclic component may carry pendant edges on its cycle), so 'no other group has an index in {i, j}' and 'its cells share no value with cells outside' are false as written, and an arbitrary perfect induced matching of Z[{p, q}] can be surrounded from outside. Example over every field of characteristic != 2 (fields of characteristic 2 with more than two elements were not examined): Z = {P1 = (0,0,0), P2 = (0,1,1), Q1 = (1,2,2), Q2 = (1,3,3), W = (2,0,2), W' = (2,4,4)} (tight), b-vectors e0, e1 - e0, e0 + e1, e1, e2 and c-vectors e0 + e1, e1, e0, -(e0 + e1), e2: M_0 = diag(1,1,0), M_1 = diag(1,-1,0), M_2 = diag(1,0,1), all groups of rank 2, J_0 = J_1 = {0,1}, J_2 = {0,2}; {P1, Q1} is a perfect induced matching of Z[{0,1}], but {P1, Q1, W'} surrounds W. Over F2 a double edge of rank-2 groups cannot occur (both rows of D would be (1,1) on {i, j}), so the argument is complete over F2. The repair (Lemma DE) chooses sigma and the covering cells on each double edge so that they share no value; then (a) never applies, (b) excludes every surrounded cell, and the d = 2 enumeration is not needed. The theorem stands.]
The union of these choices has distinct values and no surrounded cell, i.e. it is an induced matching using all d a-values.
Remaining for Lemma F: full supports all of whose full restrictions contain a rank-1 two-cell group (cancellation, e.g. (e0 - e2) e0^T + e2 e0^T = E00). Enumerations (round 681) suggest minimum-weight full restrictions are cancellation-free; proving that a cancellation-free full restriction always exists would complete Lemma F.


## Round 688: R148 strengthened to clean restrictions

Data: requiring every two-cell group to have rank 2 is too strong: 56295 of 170031 full tight supports (F2) have no such full restriction (r688_rank2.py, r688_a.txt, r688_b.txt), e.g. {(0,3,0),(1,0,2),(0,2,2),(1,1,1)}; indeed a monomial restriction coming from a perfect induced matching sends every unpicked cell to zero, so its groups have rank 1. The right notion: a full restriction is CLEAN if each two-cell group has rank 2 or contains a vanishing cell (a zero b- or c-vector). Clean full restrictions exist in all 173185 full tight supports tested (r688_cleantest.py, r688_clean.py, r688_c.txt, r688_d.txt).
Theorem (R148, strengthened). A clean full restriction implies a perfect induced matching.
Proof (additions to round 687). Non-vanishing cells have both vectors supported in J_p (rank-2 groups as before; in a rank-1 group with a vanishing cell, the other cell carries the rank-one diagonal matrix, so its vectors are multiples of e_i, J_p = {i}). Picked cells (covering sigma(p)) are non-vanishing. (a) Two picked cells sharing a value: the shared vector lies in J_p and J_q and is nonzero at sigma p and sigma q, so J_p = J_q is a double edge (both groups rank 2). (b) A cell w whose b-partner and c-partner are picked has nonzero b- and c-vectors, so it is non-vanishing and J_r contains sigma p and sigma q, contradicting injectivity of sigma. (c) Vanishing cells are never picked and never surrounded: if b_w = 0, its b-partner also has a zero b-vector and is not picked (or w's b-value is private). (d) A double-edge component {p, q} (J = {i, j}) shares values only with vanishing outside cells, because a non-vanishing outside cell with a vector supported in {i, j} would put its J-edge into the component. Choose on {p, q} a perfect induced matching of Z[{p, q}] (full by heredity, tight, two a-values: by r687_d2.py the only obstructions are the 2-cell Hall case, W with Q(W) = 1, and the non-tight parity support). Shared values and witness conflicts between the component's picks and other picks are impossible by (c) and (d). Hence all picks together form a perfect induced matching.
[Auditor note, 2026-12-12, run 173: step (d) below repeats the false claim that a double edge is a whole component (see the note to round 687 (c) and the Auditor revision of run 173, which gives the repaired proof for clean restrictions). Steps (a), (b), (c) are correct.]
Status: Lemma F (C676) <=> every full support admits a clean full restriction. A proof could go through a deformation argument (degenerating a genuine cancellation group into a vanishing cell or a rank-2 group while keeping D invertible).


## Round 689: zero-column moves fail; a torus-degeneration strategy for Lemma F

Data (experiments/s22/r689_moves.py, r689_a.txt, r689_b.txt; F2): among full restrictions found by SAT, 214140 are already clean and 10288 contain genuine cancellation groups; in none of the latter does a BFS of up to 4 zero-column moves (zeroing the B- or C-column of a value of a cell in a cancellation group) reach a clean full restriction: zeroing a column always destroys fullness. Minimum-weight full restrictions (r689_minw.py, r689_mintest.py) have weight exactly 2d (monomial) in all 176157 full supports tested, i.e. they are perfect induced matchings, consistent with Lemma F.
Torus degeneration (proof strategy). Tightness gives a constant-sum labelling L (L_a + L_b + L_c = K on every cell), so the one-parameter torus that scales each value v by t^{L_v} fixes T_Z up to the factor t^K. For a full restriction (A, B, C) and integers mu_i, nu_i put B'(t) = diag(t^{-mu_i}) B diag(t^{L_b}), C'(t) = diag(t^{-nu_i}) C diag(t^{L_c}); then the group matrices become M'_p(t) = t^{K - L_p} diag(t^{-mu}) M_p diag(t^{-nu}), still diagonal, and D'(t)_{p,i} = t^{e_{p,i}} D_{p,i} with e_{p,i} = K - L_p - mu_i - nu_i. With mu_i = m_i = min of L over the support of row i of B and nu_i = n_i (same for C), B'(t), C'(t) converge to B0, C0 supported on the L-minimal entries of each row, all e_{p,i} >= 0 where D_{p,i} != 0, and det D'(t) = t^E det D with E = sum_p (K - L_p) - sum_i (m_i + n_i) >= 0 (the same for every permutation in the support of D). Hence if E = 0, (B0, C0) is again a full restriction (D0 = lim D'(t) has det D0 = det D), with smaller support; iterating with generic L ends in a monomial full restriction, i.e. a perfect induced matching. So Lemma F follows if, for every non-monomial full restriction, some constant-sum labelling L that is non-constant on the support of some row of B or C has E(L) = 0 (equivalently: there are a permutation sigma in the support of D and cells x_p in G_p covering sigma(p) whose b- and c-values minimise L on the supports of rows sigma(p) of B and C). This is a polyhedral feasibility question (the zero set of the convex piecewise-linear function E on the labelling space), to be tested next.


## Round 690: testing the torus-degeneration shrink step

Validity over any field: with integer labels, B'(t), C'(t), D'(t) have entries in F[t]; the restriction identities and det D'(t) = t^E det D hold in F(t), so for E = 0 the specialisation t = 0 is a full restriction over F itself (no limits needed; this works over finite fields too).
LP test (experiments/s22/r690_lp.py, r690_a.txt, r690_b.txt; F2): for a full restriction, enumerate permutations sigma in supp(D) and covering cells x_p, and solve the LP 'constant-sum labelling L with L(b(x_p)), L(c(x_p)) minimal on the supports of rows sigma(p), maximising the total slack' (strict shrink iff optimum > 0; enumeration capped at 200 x 200 choices). Starting from the first SAT solution and iterating: 216899 restrictions reached a monomial (perfect induced matching) restriction, 14667 got stuck. For 600 stuck supports, other full restrictions (up to 40 further SAT solutions) degenerate to a monomial one in 588 cases (r690_retry.py, r690_ra.txt, r690_rb.txt); 12 were not rescued within 40 solutions.
Conclusion: the torus degeneration is a valid, field-independent tool (every success is a proof that Z has a perfect induced matching), but from an arbitrary full restriction it does not always make progress; a proof of Lemma F along these lines must either choose the initial restriction suitably (e.g. a general point of a suitable component of the variety of full restrictions) or combine the torus with other moves. The 12 unrescued examples are the test cases for the next attempt.


## Round 691: status document; the deficiency-k lemma

Status summary written to proofs/STATUS_SUBRANK_ORDER3_CLAUDE.md.
Deficiency-k lemma (target: Q(Z) >= d - k implies that deleting some k a-groups leaves a full support). Given a restriction with A of rank r = d - k, choose columns P with A_P invertible; writing a_p = sum_{q in P} lambda_{pq} a_q for p not in P turns the restriction into one of the tensor whose slices are M_q + sum_p lambda_{pq} M_p, i.e. of Z with a-values merged, not of Z[P]. So the lemma is immediate only when ker A is a coordinate subspace. A torus degeneration on the a-factor moves ker A towards a torus-fixed (coordinate) subspace for weights generic on the Plucker coordinates, but the weights must come from constant-sum labellings, and the whole restriction must have a finite limit with nonzero determinant-type exponent (as in round 689), which is exactly where the full-case degeneration got stuck in about 6% of starts. Recorded as the precise form of the missing step; not attempted further this round.


## Round 692: reduction of Lemma F to all-pairs, cancellation-bound supports (R149)

Fix a full restriction R of T_Z (A invertible, all a-group matrices diagonal, D invertible). A singleton-group cell x has b_x, c_x proportional to e_i (its index); distinct singletons have distinct indices.
Claim S(Z, X). For a set X of singleton-group cells of Z (w.r.t. R) there is a perfect induced matching I of Z with X in I such that no cell of I outside X has a b- or c-vector proportional to e_i for an index i of X. (S(Z, {x}) gives Lemma F for Z whenever a singleton exists.)
Induction on |Z| (assuming Lemma F, i.e. S(., empty), for smaller supports). Take x in X with index i, b-partner y, c-partner w.
1. Z'' := Z minus all cells containing a value whose vector is a multiple of e_i (this removes x, y, w and possibly other cells). Dropping output index i gives a full restriction R'' of Z'' to <d-1> (round 677 (5)); Z'' has exactly the d - 1 a-values other than that of x, so no a-group disappears.
2. y's group {y, y2}: y2 survives, so b_{y2}, c_{y2} are nonzero and not multiples of e_i (a vanishing y2 or c_{y2} ~ e_i would make D singular); diagonality gives c_{y2} ~ e_j for some j != i, b_{y2} supported in {i, j}, and c_y in span(e_i, e_j). Case (i) b_{y2}(i) = 0: c_y ~ e_i, so y's c-partner t is deleted in Z''. Case (ii) b_{y2}(i) != 0: in R'' the cell y2 is a singleton with index j and t (if present) has c-vector proportional to e_j. Put y2 into X'' in case (ii); likewise w2 for w. Let X'' = (X - x) + these cells; their indices are distinct (rows of the invertible D'').
3. By induction S(Z'', X'') gives I''; set I = I'' + x.
Checks. Distinct values: the values of x have vectors ~ e_i, their other cells are deleted. A cell u with both partners in I: if one partner is x then u = y or w; y has its a-value covered by y2 (the only cell of its group in Z'') and its b-value by x, but its c-partner t is either deleted (case (i)) or has a vector ~ e_j with j an index of X'', so t is not in I'' (t != y2 by linearity). Same for w. If no partner is x and u is in Z'', I'' is induced in Z''. If u was deleted (a value ~ e_i) and u is not y or w, that value is not covered. Avoidance: cells with a vector ~ e_i were deleted; the property for the other indices of X comes from S(Z'', X''); y2, w2 have their pure vector at j, j' which are not indices of X.
Vanishing cells. If R sends a cell x' to zero, say b_{x'} = 0, then its b-partner also has a zero b-vector; deleting the cells of that b-value (a value deletion) keeps tightness, R stays a full restriction of the smaller support Z', and x''s mate becomes a singleton, so S applies; a perfect induced matching of Z' is one of Z, since the deleted cells share an uncovered value.
[Auditor note, 2026-12-12, run 174: second AI audit of round 692: no gap found. Reading conventions used by the proof: in step 1 'multiple of e_i' includes the zero vector (note of run 172 to round 677 (6)); the avoidance clause of S may be read with nonzero multiples only or with multiples including 0, the induction step holds for both. The partners y, w need not exist. For a minimal counterexample the vanishing-cell paragraph needs only Lemma F for the smaller support Z' (the mates of x' and of its partner are not deleted, by linearity). Details: Auditor revision of run 174 at the end of this file.]
Consequence (R149). A minimal counterexample to Lemma F has all a-groups of size two and no full restriction with a vanishing cell; by R148 every full restriction contains a genuine cancellation group (rank one, both terms nonzero). This is a narrow, explicit class to attack next (or to search for counterexamples in).


## Round 693: the R149 induction verified as an algorithm

experiments/s22/r693_s.py implements S(Z, X) over F2 (delete values whose vector is a multiple of e_i; add the partners' mates in case (ii); delete vanishing values; when no singleton and no vanishing cell is left, fall back to brute force) with internal assertions for every claim of the proof (the singleton covers exactly one index; Z'' loses exactly one a-value; other singletons survive; the partners' mates survive). Runs on random full tight supports (r693_a.txt to r693_d.txt): 367960 runs, all outputs are perfect induced matchings, no assertion ever failed; case (i) 265030 times, case (ii) 19347 times, vanishing deletions 262267 times. The brute-force fallback on a nonempty remainder (all a-groups of size two, no vanishing cell, a genuine cancellation group in the inherited restriction) was needed in 2976 of the last 146644 runs (about 2%); in the other 98% the construction itself certifies a perfect induced matching from the restriction.
Corollary of R149 and the monomial restriction of a PIM (every unpicked cell has an uncovered b- or c-value, so its column is zero): Lemma F is equivalent to 'every full all-pairs tight value-degree-2 support has a full restriction with a vanishing cell'.


## Round 694: the hard core of Lemma F

Local repair (experiments/s22/r694_repair.py, r694_a.txt, r694_b.txt; F2): for the all-pairs remainders where the R149 algorithm falls back (no singleton, no vanishing cell, a genuine cancellation group {x, x'} in the inherited restriction), a full restriction in which x or x' vanishes exists in all 4101 cases (no columns fixed), in 4089 cases already when only the columns of the values of x, x' and of their partners may change (N1), and in 326 cases when only the four columns of x, x' change (N0). So the repair is local in 99.7% of cases, but not always within N1 (12 cases need more), and the explicit small repairs seen (r694_show.py, r694_show.txt) are on 2-group remainders where N1 is everything.
Component sizes (r694_sizes.py, r694_s1.txt, r694_s2.txt): connected components of the hard-core remainders have 1 to 5 a-values (counts 19, 3129, 261, 22, 2 for d = 1..5). Components with d <= 2 are settled by the d = 2 enumeration (R148 proof), and fullness and perfect induced matchings split over components, so Lemma F is open exactly for connected all-pairs cancellation-bound supports with d >= 3.
d = 3 census (r694_d3.py, r694_d3.txt): up to relabelling there are 19 tight all-pairs supports with three a-values, all dimensions >= 3 and no perfect induced matching (212 further non-tight ones). Lemma F says none is full; the rigorous hybrid bound of round 669 (r694_cert.py, r694_cert.txt) certifies Q <= 2 for only 3 of the 19, so even the d = 3 base needs a new argument (or a per-instance proof that no full restriction exists over any field).
[Auditor note, 2026-12-20, run 328 (M328, MINOR): '19' is a count of classes up to relabelling (permutations of the a-, b-, c-values, no exchange of b and c; 12 classes if b and c may be exchanged), confirmed by an independent enumeration; '212' is NOT a count of classes: it is the number of labelled non-tight supports met by the normalised loop of r694_d3.py. Up to relabelling there are 4 non-tight all-pairs linear value-degree-2 supports with three a-values and no perfect induced matching (3 if b and c may be exchanged). 'All dimensions >= 3' is automatic for linear all-pairs supports with three a-values. No consequence. See the Auditor revision of run 328.]


## Round 695: the cancellation step

No computer algebra system is available here (no Singular, Macaulay2, msolve), so the planned Groebner check of the 19 d = 3 obstructions was replaced by a structural step.
Cancellation deletion lemma (proved). Let {x, x'} be a genuine cancellation group of a full restriction (rank one, both terms nonzero). Then c_x, c_x' are both multiples of the same e_i (or b_x, b_x' are), because b_x c_x^T + b_x' c_x'^T = delta E_ii with both terms nonzero forces parallel c-vectors (or b-vectors), and then the common direction is e_i. Deleting every value whose vector is a multiple of e_i and dropping output index i gives a restriction of the rest to <d - 1>; x and x' both vanish, so the a-value of the group disappears, hence the rest has exactly d - 1 a-values and is full. (Data: 'not pure-parallel' never occurred; the a-value count was always d - 1.)
Extension test (experiments/s22/r695_canc.py, r695_canc2.py, r695_a.txt to r695_d.txt): in hard-core remainders, adding x or x' to a perfect induced matching of the rest gives one of the remainder for the first matching found in 8402 of 8444 cancellation groups and for some matching in 8417; per remainder, some cancellation group works in 4284 of 4309 remainders, and in 25 remainders no cancellation group admits such an extension. The obstruction is the same as in R149: the b-partner y of x may be picked in the rest, or the deleted c-partner u of x may become surrounded; in R149 this was cured by adding the partners' group mates to the set X, here the partner y has a non-pure vector, so the cure must be different. This step and the d = 3 obstructions remain the open core of Lemma F.


## Round 696: why the cancellation extension fails

Classification of the 25 failures (experiments/s22/r696_why.py, r696_a.txt, r696_b.txt): in every failure and for every perfect induced matching I'' of the rest, adding x fails because x's free-coordinate partner y (the cell sharing x's b-value in the c-parallel case) is picked, and adding x' fails because x''s free-coordinate partner y' becomes surrounded (it is unpicked, its a- and c-values are covered by I'', and x' covers its b-value). Deleted cells are never the ones surrounded.
Example: remainder {(0,4,3),(3,0,2),(3,2,1),(0,5,2),(2,0,4),(2,5,0)}, cancellation group a = 2: {(2,0,4),(2,5,0)}. The rest {(0,4,3),(3,0,2),(0,5,2)} has the single perfect induced matching {(0,4,3),(3,0,2)}, and neither (2,0,4) (b-conflict with (3,0,2)) nor (2,5,0) (surrounds (0,5,2)) extends it; but the remainder has the perfect induced matching {(0,4,3),(3,2,1),(2,5,0)}, which uses (3,2,1), a cell deleted in the cancellation step because one of its vectors is a multiple of e_i.
Diagnosis: unlike the singleton step of R149 (where deleted cells can never be needed), the cancellation step deletes pure-e_i cells of other groups that a perfect induced matching may need. A correct step must keep those cells available, e.g. by treating the cancellation group as a virtual singleton with effective vectors kappa e_i (b) and e_i (c) and deleting only the values that conflict with that virtual cell, or by choosing, among the cells with pure e_i vectors, the one to pick for index i. Open.


## Round 699: Lemma K for a fixed (B, C)

Set Psi(x) = sum_p x_p M_p (M_p = B T_p C^T, the a-group matrices). With B, C fixed, the valid A are those whose rows u_i satisfy Psi(u_i) = E_ii, an affine family u_i^0 + ker Psi. Hence a restriction with a zero column p (a restriction of Z - G_p) is reachable without changing B, C iff column p of A is already zero or some k in ker Psi has k_p != 0.
Lemma K' (proved). If some optimal restriction to <r>, r < d, has all a-group matrices diagonal, then Q(Z - G_p) >= r for some p: Psi maps onto the diagonal space D_r (it contains Psi(row space of A) = D_r) and has rank r < d, so ker Psi contains some k with k_p != 0, and u_i' = u_i - (u_i(p)/k_p) k still satisfy Psi(u_i') = E_ii and have zero p-th coordinate.
Data (experiments/s22/r699_K.py, r699_a.txt, r699_b.txt; F2, r = nu_ind < d): the first SAT restriction already has a zero A-column in 86413 of 91053 cases, a zero column is reachable with B, C fixed in 87301, and span{M_p} has dimension r (all M_p diagonal) in 55176, r + 1 in 35026, r + 2 in 851.
Diagonal restrictions (r699_diag.py, r699_d1.txt, r699_d2.txt): B, C with all M_p diagonal and rank-r diagonal matrix exist in every full case (172930) but only in 268490 of 331566 non-full cases: a monomial restriction coming from an induced matching of size r < d has off-diagonal terms from cells whose a-value is unused, so Lemma K' does not cover everything; the remaining cases need B and C to change together with A.


## Round 700: Lemma K data at scale

experiments/s22/r700_K.py (r700_a.txt, r700_b.txt; F2, random tight value-degree-2 supports with r = nu_ind < d): the first optimal restriction found by SAT already has a zero A-column in 11181 cases; in the remaining 614 a restriction of some Z - G_p to <r> exists (SAT). Lemma K held in all 11795 cases (together with round 698: 12152 checks, no failure).


## Round 701: Lemma K as a conciseness question (R150)

Setting: (A, B, C) restricts T = T_Z (first dimension d) to <r>, r < d. Write M_p = B T_p C^T (r x r) and, for each index pair (j, k), m_jk = (M_p[j, k])_{p} in F^d. The identity sum_p a_p (x) M_p = <r>, read entrywise in (j, k), says A m_jk = delta_jk e_j.

Proposition (R150). Let S = span{m_jk} and W = span{m_jk : j != k}. Then W is in ker A, m_11, ..., m_rr are independent modulo ker A, S = <m_jj> (+) W, and the following are equivalent:
(a) there is a restriction (A', B, C) of T to <r> with a zero A'-column;
(b) A has a zero column, or S != F^d;
(c) A has a zero column, or the M_p are linearly dependent, i.e. (I (x) B (x) C)T is not concise in its first factor;
(d) A has a zero column, or W != ker A.
Proof. (A', B, C) is a restriction iff every row satisfies Psi(A'_i) = E_ii, Psi(x) = sum_p x_p M_p, i.e. A'_i in A_i + ker Psi. Psi(x)[j, k] = x . m_jk, so ker Psi = S^perp. If A has no zero column, a zero column p is reachable iff some kappa in S^perp has kappa_p != 0 (take A' = A - A[:, p] kappa^T / kappa_p), iff e_p not in (S^perp)^perp = S; such p exists iff S != F^d. S^perp = 0 iff the d vectors vec(M_p) are independent, giving (c). Since A m_jj = e_j, the m_jj are independent and meet ker A trivially, so dim S = r + dim W and S = F^d iff dim W = d - r = dim ker A, giving (d). Valid over any field. QED.

Corollaries. (1) Lemma K holds when d > r^2 (dim S <= r^2). (2) Lemma K holds if some optimal restriction has an a-group p all of whose cells vanish (M_p = 0). (3) Lemma K' (round 699) is the case W = 0: then S has dimension r < d.

Data (experiments/s22/r701_K.py, r701_a.txt, r701_b.txt; F2): among 10411 first SAT solutions without a zero column, S != F^d in 1948 (1865 diagonal, 83 non-diagonal with W a proper subspace of ker A) and S = F^d in 8463 (W = ker A of dimension 1 in 8135, 2 in 328); the identity kerPsi = 0 <=> dim W = dim ker A held in all cases. For the 8463 cases a different (B, C) is needed; F068 shows that changing only one of B, C is not enough in 36% of them.

Next: Lemma K is now: if Q(T) = r < d, some restriction to <r> has a (B, C)-image that is not 1-concise. A natural route is a dimension count on the set of all (B, C)-parts (the variety of restrictions), or showing that among optimal restrictions one with W = 0 (diagonal, Lemma K') exists in the non-full case; round 699 data says diagonal restrictions exist in only 81% of non-full cases, so the count must allow W != 0.


## Round 702: codimension one (R151)

Proposition (R151). Hard case of R150 with d = r + 1: A has rank r (Psi(A_i) = E_ii are independent), so ker A = <kappa>. Every off-diagonal pattern m_jk (j != k) lies in ker A, so m_jk = lambda_jk kappa; put L = (lambda_jk) with zero diagonal. Then M_p[j, k] = kappa_p L[j, k] off the diagonal, i.e. M_p = D_p + kappa_p L. L != 0 since otherwise S = <m_jj> has dimension r < d. dim S = r + 1 = d, so m_11, ..., m_rr, kappa is a basis; in the dual coordinates the image tensor sum_p e_p (x) M_p = sum_i m_ii (x) E_ii + kappa (x) L becomes <r> + e_0 (x) L. Replacing (B, C) by (G B, H C) with G, H invertible keeps M_p independent, so a zero column needs (B, C) with a different row space. If |supp kappa| = 1, say {p}, then A kappa = 0 forces A[:, p] = 0, excluded; so |supp kappa| >= 2. Over any field. QED.
[Auditor note, 2026-12-12, run 174: ERROR in the sentence 'Replacing (B, C) by (G B, H C) with G, H invertible keeps M_p independent, so a zero column needs (B, C) with a different row space'. Independence of the G M_p H^T only says (R150) that the unique A' belonging to (G B, H C) cannot be modified; that A' can itself have a zero column. Counterexample over F2 (optimal, codimension one, single entry L = E_12): Z = {(0,0,0), (1,1,1), (2,2,1)} (tight, Q = 2, d = 3), b-vectors e1, e2, e1 + e2, c-vectors e1 + e2, e2, A = [[1,1,1],[0,1,0]]: M_0 = E_11 + E_12, M_1 = E_22, M_2 = E_12 + E_22 are independent, A has no zero column, kappa = (1,0,1); with H = [[1,0],[1,1]] the triple (A', B, H C), A' = [[1,0,0],[0,1,0]], is a restriction with zero column p = 2 and the same row spaces. The rest of the proposition (kappa, L, M_p = D_p + kappa_p L, the normal form <r> + e_0 (x) L, |supp kappa| >= 2) is correct. Corrected statement for L = E_jk in the Auditor revision of run 174 (rounds 699 to 703) at the end of this file.]

Data (experiments/s22/r702_cod1.py, r702_a.txt, r702_b.txt; F2, 4536 codimension-one hard cases): L has rank 1 in 3673 (a single nonzero entry in 2855), rank 2 in 852, rank 3 in 11; |supp kappa| ranges 2..5.
Which groups can be deleted (r702_which.py, r702_c.txt partial 150 cases (that run was cut by the timeout on a slow SAT call), r702_d.txt 340 cases; Q(Z - G_p) >= r by SAT): Lemma K held in all 490; some deletable group lies in supp kappa in 487, only outside supp kappa in 3; in 405 cases some singleton a-group is not deletable. So 'delete a group of supp kappa' is right in 99.4% but not always, and a proof must choose p beyond kappa.


## Round 703: local row moves in the single-entry case (F069)

L = E_jk (R151). Since every restriction of the image <r> + e_0 (x) E_jk itself has invertible B', C' and hence (R150) no zero column, a new restriction of T_Z must use rows outside the row spaces of B, C: the move genuinely uses the support. Data (F069): one free row (B_j or C_k) suffices in 66%, the pair (B_j, C_k) in 98.6% (p in supp kappa) and 98.8% (any p), the four rows j, k of B and C in 58 of 59 of the remaining cases. A proof candidate would be: change row j of B and row k of C using the partner cells of the cells carrying the entry (j, k); the 1.2% failures show it needs a recursive (non-local) version.
[Auditor note, 2026-12-12, run 174: the first sentence is false (same error as in round 702, see the note there): restrictions (A', G B, H C) with G, H invertible can have a zero A'-column, and for r = 2 they always do in the single-entry hard case. The moves 'free row j of B' and 'free row k of C' of F069 contain these basis changes (row j of B minus s times row k; row k of C minus t times row j), so the data of F069 are not affected; only the explanation 'must use rows outside the row spaces of B, C' is wrong.]


## Round 704: Lemma F for d = 3 by exact Groebner bases (R152)

Round 695 assumed no computer algebra was available; sympy 1.14 is, and its groebner suffices. For each of the 19 d = 3 obstructions of r694_d3.txt (tight, all-pairs, value degree 2, all dimensions >= 3, no perfect induced matching), full (Q = 3) means: A invertible with sum_p A[i,p] M_p = E_ii, i.e. every M_p = B T_p C^T is diagonal and the three diagonals are independent. experiments/s22/r704_gb.py builds the ideal I = (off-diagonal entries of M_0, M_1, M_2; t * det(diagonals) - 1) in the entries of B, C and t over Q; its reduced grevlex Groebner basis is [1] for all 19 (times 2.4 s to 219 s; r704_gbA.txt, r704_gbB.txt, r704_gb18.txt). By the Nullstellensatz no full restriction exists over any field of characteristic 0; since 1 in I over Q with finitely many denominators, the same holds over F_p for all but finitely many p; over F2 the direct SAT check r704_gfq.py also finds none (r704_gfq.txt; the GF(3), GF(5), GF(7) runs did not finish in the time budget). Supports with a dimension < 3 cannot be full with d = 3. Together with the d <= 2 case and the R149 reduction (minimal counterexamples are all-pairs and cancellation-bound), Lemma F holds for d <= 3 in characteristic 0 and over F2.
Next: the same Groebner test for the d = 4 census (enumerate tight all-pairs connected supports with 4 a-values, dims >= 4, no PIM), and extracting the exceptional primes (cofactor denominators) to cover every characteristic.


## Round 705: d = 4 census and small characteristics (R153)

d = 4 census (r705_d4.py): cells 0..7 in a-groups {0,1}, {2,3}, {4,5}, {6,7}; b-values and c-values are partial matchings of the cells avoiding group mates, with no pair matched in both (linearity). Of 182064 connected linear labellings, 101904 have no perfect induced matching (R146 2-SAT) and 96960 of those are tight; up to isomorphism (b, c roles kept) there are 312. Validation: the same code with 6 cells (r705_dn.py 6) gives exactly the 19 d = 3 obstructions of round 694. All dimensions are >= 4 automatically (8 cells, values of degree <= 2). None of the 312 is full over F2 (SAT, r705_f2.txt, r705_f2b.txt: 145 + 167 'not full'). Since fullness and perfect induced matchings split over components and minimal counterexamples are all-pairs (R149), Lemma F holds over F2 for d <= 4.
Groebner over Q for d = 4 was not attempted this round (about 48 variables and a 4 x 4 determinant; the d = 3 cases already took up to 219 s).
Small characteristics for d = 3 (r705_gfp.py, sympy groebner with modulus = p): basis [1] for p = 2 and p = 3 on all instances except 14 (timeout 240 s), for p = 5 on instances 0-13, 15 (14 timed out, 16-18 not reached), for p = 7 on instances 0-2 (run stopped). So for d = 3 the exceptional characteristics are excluded for p in {2, 3} except instance 14.


## Round 706: case-split certificate, Lemma F for d <= 4 in characteristic 0 (R154)

Two-cell group lemma (any field). Let M = b_x c_x^T + b_y c_y^T be diagonal and nonzero with support S. If |S| = 2, rank M = 2 forces [b_x b_y] and [c_x c_y] to have rank 2 with column space of M = span{b_x, b_y} and row space = span{c_x, c_y}, both equal to span{e_i : i in S}. If S = {i}: if b_x, b_y are dependent, the column space of M (= <e_i>) is contained in their span, which is one-dimensional, so b_x, b_y are multiples of e_i; otherwise M = [b_x b_y][c_x c_y]^T with an injective left factor, so rank [c_x c_y] = 1 and the row space <e_i> equals span{c_x, c_y}: both c's are multiples of e_i. So every full restriction lies in a case given by (S_p, and for |S_p| = 1 a choice b or c), in which many coordinates vanish. Permuting output indices permutes cases, so one case per orbit suffices; the S_p need distinct representatives (det != 0); a value shared by two rank-2 groups needs meeting supports.
Computation (r706_case2.py): for each case, Groebner basis over Q of (off-diagonal entries, delta_p[k] for k not in S_p, t*det - 1) after zeroing. d = 3: 60 cases per instance, all [1] for all 19 obstructions in about 0.6 s each (including instance 14 that timed out in the direct computation), agreeing with R152; over GF(p) for p = 2, 3, 5, 7, 11, 13 also all 19 (r706_case3.py with MODP). d = 4: all [1] for all 312 obstructions of r705_d4.txt (r706_d4a.txt, r706_d4b.txt: 156 + 156 lines 'all [1]: True'; 405 cases for instance 0, about 8 s each). Positive control (r706_ctrl.py): 30 random tight all-pairs 6-cell supports with a perfect induced matching are all reported as having some case ideal != [1], as they must (monomial restrictions).
Conclusion: Lemma F holds for d <= 4 over every field of characteristic 0 and over F2; for d = 3 also over every field of characteristic 3, 5, 7, 11, 13.
pequalnp recheck (round 706): the topic distribution of open-goat/pequalnp-proofs is unchanged (meta-complexity dominates, V_meta grew); no subrank work seen. (The local clone's pull failed on divergent shallow history; a fresh clone is needed next time.)


## Round 707: field-free propagation certificate (R155) and conjecture C707

The Groebner contradictions of R154 are all combinatorial. experiments/s22/r707_prop.py assigns each coordinate of each b-value and c-value vector a status (zero, nonzero, unknown) and applies sound rules (see R155): case zeroing; diagonal entries on S_p need a cell with both factors nonzero; every other entry of M_p is a two-term sum that vanishes, so a lone possibly-nonzero term vanishes; rank-2 groups have four nonzero vectors with independent b's and c's. Results: 0 of 1140 d = 3 cases and 0 of 172848 d = 4 cases survive (r707_d4.txt), so the obstructions are not full over any field (characteristic-free strengthening of R152-R154). Control (r707_ctrl.py): 200 random d = 3 and 100 d = 4 all-pairs supports with a perfect induced matching all keep a surviving case.
Backtracking version (r707_prop2.py: assign groups one by one, propagate, partial Hall check, group 0 uses index 0 by symmetry) on random connected tight all-pairs supports (r707_d5.py): 'some case survives' agrees exactly with 'has a perfect induced matching': d = 3: 4855 yes/yes, 15571 no/no; d = 4: 91 yes/yes, 1414 no/no; d = 5: 6 yes/yes, 387 no/no; d = 6: 35 no/no. This is conjecture C707; its 'only if' direction is Lemma F in general.
Proof idea for C707 (next): in a consistent case the forced-nonzero pattern should define the matching: for each group pick the cell carrying the forced-nonzero diagonal entry at the representative index; the propagation rules for off-diagonal entries are exactly the conflicts of an induced matching (shared values, surround).


## Round 708: reading off the matching (F070, C708)

Tested whether a single consistent case (or a single full restriction) determines a perfect induced matching by the natural read-off (SDR of diagonal supports, one carrying cell per group). It does whenever at most one a-group has a rank-2 matrix, in all data, and it can fail with two or more rank-2 groups (F070 has the counts). Hence the plan C708: (a) prove the read-off lemma for at most one rank-2 group; (b) show that rank-2 groups can be traded away (some consistent case or full restriction with at most one rank-2 group exists). For (a) with all groups rank one, the case zeroing already gives most induced-matching conditions: if x_p and x_q (p != q) share a b-value v and group p is of type b, then b_v is a multiple of e_p, so b_v[q] = 0 and x_q could not carry e_q; the remaining conflicts (both groups of type c sharing a b-value, and surrounded cells) must come from the two-term off-diagonal rule, where the propagation is weak; this is where an actual restriction may be needed.


## Round 709: the carrier read-off fails (F071)

Attempted proof of C708(a) for all-rank-1 full restrictions. If carriers x_p, x_q (p != q) share a b-value v then b_v[p], b_v[q] != 0, so neither group is of type b; both are of type c, and the identity gamma b_v + gamma' b_{y_p} = delta_p e_p forces the other cell y_p of group p to have gamma' != 0 and b_{y_p}[q] = -gamma b_v[q] / gamma' != 0, symmetrically for q. This is realised: F071 gives an explicit integer full restriction of the d = 2 support {(0,0,0), (0,1,1), (1,0,2), (1,2,3)} where the carriers clash and the perfect induced matching consists of the two non-carriers. So matchings in full restrictions are not carried by the nonzero diagonal terms in general; the right object is the propagation-level status (not forced zero), or a different choice rule (e.g. in a type-c group whose carrier clashes, take the partner cell). Next: prove the propagation-level read-off for all-rank-1 assignments, using that in a type-c pair of groups as above both cells are possible carriers.
[Auditor note, 2026-12-12, run 175: 'the perfect induced matching consists of the two non-carriers' is imprecise: this support has three perfect induced matchings, {(0,1,1), (1,2,3)}, {(0,0,0), (1,2,3)} and {(0,1,1), (1,0,2)}; only the pair of the two carriers fails. The conclusion (the carrier read-off fails) is unaffected. See the Auditor revision of run 175 at the end of the file.]


## Round 710: conflict lemma for all-rank-1 cases (R156)

PIM is 2-SAT (R146, r683_pim.py): one cell per a-group, independent in the conflict graph K (shared b- or c-value; b- and c-partners of a common cell). R156 (proof in the registry row): in a consistent all-rank-1 case, possible cells never form a surround conflict, and shared values between possible cells only join two type-c groups (b-values) or two type-b groups (c-values). Data (r710_rank1.py): d = 3: 5766 b-shares all between type-c groups, 5866 c-shares all between type-b groups, 0 surround conflicts; d = 4: 540 and 498, 0. Also, at the propagation level, consistent <=> consistent all-rank-1 <=> PIM on all 51704 (d = 3: 25858 yes, 25846 no) and 2781 (d = 4: 702 yes, 2079 no) supports.
Remaining for (a): an unsatisfiable 2-SAT among possible cells has an implication cycle, which here is an alternating cycle x_1, x_1', x_2, x_2', ... (mate edges inside a group, share edges between groups) through type-c groups and their b-values. For type-c groups the actual relations are gamma b_{w} + gamma' b_{w'} = delta e_{i_p} (the two b-values of the group); along a cycle these give b_{w_0} = lambda b_{w_0} modulo span{e_{i_p}}; at the propagation level the two-term off-diagonal rule only fires when one factor is forced nonzero, which is too weak to exclude such cycles directly. Next: either strengthen propagation by a cycle rule (sound: along an alternating type-c cycle the off-diagonal entries force a dependency) or prove (a) with actual vectors plus the R156 structure.


## Round 711: uniform rank-one restrictions (R157)

Full proof in the R157 registry row. Key mechanism: in a type-c group q, the vanishing off-diagonal entry (i_p, i_q) reads gamma b_w[i_p] + gamma' b_{w'}[i_p] = 0, so a nonzero i_p-coordinate travels along the path of type-c groups linked by shared b-values; a forced group (one vanishing cell) pins its b-value to its own unit vector, so two forced groups at the ends of a path cannot both point inward. This replaces the failed carrier read-off (F071): the matching is an orientation of the b-value graph, not the set of carriers. In the F071 example both orientations are matchings.
Data (r711_typec.py): d = 3: 1599 all-type-c and 1481 all-type-b F2 restrictions, d = 4: 7 all-type-c; a distinct-value choice of non-vanishing cells always exists and is always a PIM. Mixed-type all-rank-1 restrictions are common (5967 at d = 3, 48 at d = 4) and are the next target: there a b-value can be shared by a type-b cell (b pinned to e_{i_q}) and a type-c cell, so the type-b group's choice consumes vertices of H_c.


## Round 712: mixed types (R158)

Mixed all-rank-1 restrictions: a value-distinct choice of non-vanishing cells always exists in F2 data, but can surround a cell (r712_mixed.py: 12 such choices among 6018 d = 3 restrictions; example {(0,0,1),(0,1,0),(1,2,2),(1,0,3),(2,3,0),(2,4,1)}: choosing (1,0,3) surrounds the type-b cell (0,0,1) whose b-value it shares). Fix: forbid bad cells (non-vanishing cells sharing their 'free' value with a non-vanishing cell of the other type). R158 (registry row has the proof): bad cells are at most one per group and their mates are usable; the restricted choice has no surround and no cross-type conflicts, and exists by the R157 orientation argument with forced ends of two kinds. Data (r712_rule.py): d = 3: 5952 mixed restrictions (132 with a bad cell), d = 4: 32 (2); the rule always yields a choice and every such choice is a PIM.
Status: Lemma F holds for all full restrictions without rank-2 group matrices. The remaining case has a group with M_p of rank 2 (diagonal on two indices, all four vectors in a coordinate plane).
[Auditor note, 2026-12-12, run 175: R157 and R158 are stated and proved for all-pairs supports (every a-group has exactly two cells); the sentence above is to be read with that hypothesis.]


## Round 713: rank-2 groups; Laplace deletion (R159, F072)

Basis changes cannot remove rank-2 groups: if G D_p H^T is diagonal for all p and the D_p span all diagonal matrices, then G e_i (H e_i)^T is diagonal for every i, so G and H are monomial. Any reduction must change the row spaces of B and C.
R159 (Laplace deletion): fullness passes to Z - G_q for a suitable q, for every choice of output index i. The natural induction (Lemma F for Z - G_q, then extend) fails without control of the matching (F072: in 84% of valid (i, q) pairs at d = 3 some PIM of the rest does not extend). A workable inductive statement must carry vector information, e.g. 'every full restriction (A, B, C) has a PIM consisting of non-vanishing, non-bad cells' (true in the rank-one case by R157/R158); the next step is to define the right notion of admissible cell for rank-2 groups and test that strengthened statement, which would be inductive under R159.


## Round 714: admissibility with rank-2 groups (F073)

Goal: extend the R158 read-off (non-vanishing, non-bad cells, value-distinct choice) to restrictions with rank-2 groups. Four rules tested (F073). The interaction to control: a rank-2 group with a pure cell z (b_z = c_z = e_k) can be surrounded by a type-c cell sharing z's b-value and a type-c cell sharing z's c-value (both pinned to e_k). R3 (forbid every rank-1 cell sharing its free value with a rank-2 cell) removes all surrounds but sometimes leaves no choice; R2 keeps a choice but allows the surround. Next: make badness vector-dependent: a type-c cell x sharing its b-value w with a rank-2 cell z is bad only if b_w is a pure unit vector e_k with k in S_q and k != i_p (so that, as in R158, the mate of x carries the k-coordinate), and test; then try to redo the R158 proof with rank-2 groups as edges in both H_c and H_b carrying their SDR index.


## Round 715: vector-pinned badness (F074)

R4 badness (a cell is bad when its shared free vector is pinned to a unit vector e_k other than its group's index) is the natural generalisation of R158 and is safe for rank-1 groups (the mate carries coordinate k, at most one bad cell per group since delta e_{i_p} cannot lie in span{e_k, e_k'} with k, k' != i_p). With rank-2 groups picking their SDR-index carrier it fails only in 12 of 1463 d = 3 cases, all of the 'index swap' kind: the PIM needs the rank-2 group to take the rank-1 group's index and the rank-1 group to take the rank-2 group's other index. Next idea: treat the SDR as part of the choice: allow any SDR-like assignment where a rank-1 group may use an index k when its cell's vectors are pinned to e_k (a pinned bad cell behaves like a carrier of k), i.e. choose cells and indices jointly (a bipartite matching between groups and indices compatible with the cells' pinned or carried coordinates), then require value-distinctness.


## Round 716: joint index/cell choice (F075, C710)

Following F074 (index swaps), indices and cells are chosen together. Rule R8 (F075) is the best so far: perfect on all d = 3 data (9015 all-rank-1 and 1378 rank-2 F2 restrictions) and on d = 4 all-rank-1 data; one d = 4 failure with rank-2 groups, explained by a bad cell occupying two indices (its group's index through its type-pinned vector and the index it carries). Next: add 'occupied index' bookkeeping (a picked bad cell occupies both its own group index and its carried indices; require occupied sets of picked cells to be disjoint where pure vectors are involved) and collect more d = 4 rank-2 data (they are rare in F2 samples: use a generator biased toward rank-2 groups, e.g. SAT with the constraint that a chosen group matrix has two nonzero diagonal entries).


## Round 717: biased d = 4 data for R8 (F076)

A SAT generator forcing a rank-2 group (r717_bias.py) gives many d = 4 restrictions with rank-2 groups; R8 passes 404 of 405. The single failure is a double swap: two R8-bad cells of two rank-1 groups carry each other's group index. Refinement to test next (R9): a bad rank-1 cell may carry an index k only if k belongs to the support S_q of a rank-2 group or its carried vector is pinned (R4-type), and no two picked bad cells may carry each other's group indices; re-run on all data sets (d = 3 random, d = 4 random and biased).


## Round 718: R9 and a structural alternative

R9 (F077) still fails on the double swap. Structural alternative (to develop): Laplace reduction of rank-2 groups. If p is a rank-2 group with S_p = {i, j}, apply R159 at index j: there is q with D[q, j] != 0 and Z - G_q full via (A'', B and C without row j). If q != p, group p restricted to the remaining indices becomes rank one (its vectors lie in span{e_i, e_j}); every other group's rank does not increase. Iterating removes all rank-2 groups at the cost of deleting groups, ending in an all-rank-1 full restriction of a sub-support Z' to which R158 applies with a vector-tied PIM. The open step is then a vector-tied extension lemma: re-insert the deleted groups one at a time using the deleted index's coordinates (b, c entries at index j) to choose the cell, which is exactly where the old row j carries information that the plain induction of F072 ignored.


## Round 719: Laplace reduction tested (F078)

The Laplace reduction removes a rank-2 group's second index cheaply, but the re-insertion is not controlled by the deleted row: about 5% of (restriction, step) pairs have an R158-admissible matching of the reduced support that does not extend via the row-j cell, and about 1% have one that extends via no cell. Lemma F's rank-2 case therefore remains open after two strategies (read-off rules F073-F077, Laplace reduction F078). Status of Lemma F: proved for d <= 4 over every field (R155) and for all-rank-1 full restrictions of any size (R157, R158). A cheap way to extend the certified range is the R155 propagation certificate for d = 5 (needs a faster census of d = 5 obstructions).


## Round 721: toward Lemma F for d = 5 (census by symmetry)

r721_d5.py enumerates b-matchings up to the symmetry group of the group structure (permutations of groups and swaps inside groups: 3840 elements for d = 5) and all c-matchings, keeps connected linear supports without a PIM and runs the R155 propagation backtracking (alive_case). d = 4 reproduction: 10 b-orbits, 3321 connected linear supports, 1745 without PIM, one with a surviving case (non-tight, not full; recorded under C707). d = 5: 6345 partial matchings, 16 b-orbits; orbit 0 has 2304 connected supports, all with a PIM; the next orbits did not finish within 9.5 minutes because alive_case must exhaust many cases on each no-PIM support. Next: make the run resumable per (orbit, c-matching range) and speed up alive_case (order groups by fewest options, propagate the forced statuses once per partial assignment, cache per-support data), then finish d = 5 over several rounds.
pequalnp recheck (round 721): open-goat/pequalnp-proofs at 'L-meta-130519 (#146329)': L_meta 52407, V_meta 30914, R_meta 3949, L_lib 2959, L_pcx 535, L_gct 108, L_clb 106; tensor paths only Defs/TensorRank.lean. No overlap.


## Round 722: Lemma F for d <= 5 over every field (R160)

The propagation search of R155 (r707_prop2.alive_case) takes seconds per d = 5 support. Replaced by a SAT encoding of the same necessary conditions on the zero pattern (r722_sat.py), which is stronger (it asks for a total pattern) and takes milliseconds: it reproduces R155 (all 331 d <= 4 obstructions UNSAT) and accepts every tested support with a PIM (500 controls). The d = 5 census (b-matchings up to symmetry, 16 orbits, times all c-matchings; r722_chunk.py, both cores, about 16 minutes CPU in total): 64341 connected linear supports, 43095 without PIM, 6 with a pattern, all non-tight. Hence Lemma F for d <= 5 over every field (R160).


## Round 723: C711 and the d = 6 census set-up

C711 (pattern-level Lemma F) agrees with PIM on all random tight supports tested for d = 6, 7, 8 (OPEN_PROBLEMS C711). d = 6 census: 93255 partial matchings of 12 cells (counts 513, 6345, 93255, 1584555 for 8, 10, 12, 14 cells), 29 b-orbits under the 46080-element symmetry, about 2.7 million (b-orbit, c-matching) pairs. r723_chunk.py (fast 2-SAT r723_fast.py, verified against r683_pim.twosat on 2176 random supports) processes 5000 c-matchings of a dense orbit in about 130 s; the cost is dominated by building the SAT pattern instance for supports without PIM (about 0.15 s each at d = 6). Estimated total: many CPU hours; next: speed up the SAT construction (build clauses once per support shape, or filter by tightness first if cheaper) and run in resumable chunks.


## Round 724: certificate families (C712) and d = 6 cost

All d = 6 supports without PIM met in a sample are tight (193 of 193; tight_lp costs 2 ms), so tightness does not filter. A leaner encoder (r724_sat.py, verified: same answers as r722_sat on 2762 random d = 5 connected supports and on all d <= 4 obstructions) is only 2.2 times faster (about 70 ms per d = 6 support), so the full d = 6 census (about 2.7 million pairs) would take tens of CPU hours; postponed. Instead the certificate was analysed (r724_fam.py): rank-2 independence and out-of-support diagonal pairing are never needed; zero, diagonal carrier and SDR are always needed; off-diagonal pairing is needed for about two thirds of the d = 4 obstructions. This gives the leaner combinatorial target C712.


## Round 725: R161 and pattern-level rank reduction (F079)

R161: inspecting the R157/R158 proof shows it only uses the four C712 rule families, so a reduced-system solution with all groups rank one already yields a PIM. Lemma F (over every field) is therefore implied by pattern-level rank reduction: a solution of the reduced system can be transformed into one with only rank-1 cases. Data (F079): freezing all other groups and changing one rank-2 group works for about 91% of rank-2 groups and for some group in 99.5% of solutions; greedy iteration reaches all-rank-1 in 99.4% (d = 4) and 99.0% (d = 5). The failures need simultaneous changes of neighbouring groups; next: allow the neighbours (groups sharing a value with p) to change too and test whether that always works, then look for the exchange rule.


## Round 726: radius-1 exchange (C713)

Pattern-level rank reduction is local in all data: freeing a rank-2 group together with its neighbours always allows making it rank one while decreasing the number of rank-2 groups (C713). The radius-1 cases seen are pairs of rank-2 groups sharing an index: both drop to rank one on their other indices simultaneously. Proof plan for C713: (a) if a rank-2 group p on {i, j} has, at its SDR index i, a carrier cell whose vectors can be pinned to e_i without breaking the four rules on neighbours, take p rank one (radius 0); (b) otherwise the obstruction is a neighbour q that needs index i or a shared vector supported on j; show that q is then rank two on {i, k} or rank one at i, and that the pair (p, q) can be re-assigned to ({j}, {k}) or swapped; formalise as an alternating-path argument on the bipartite graph groups-indices given by the supports.


## Round 727: anatomy of the exchange (F080)

Zeroing one coordinate of p's shared vectors only ever breaks constraints of neighbouring groups (their diagonal carrier or an off-diagonal pairing that used the deleted coordinate), never of p itself. Proof direction for C713: show that a neighbour q broken by the deletion of coordinate j of a shared vector v can itself be repaired, by setting the partner term in its pairing to zero (zeroing a coordinate of q's other vector) or by moving q's carrier to its other cell, and that such repairs do not propagate beyond radius 1 when the rank-2 count is allowed to drop (C713 data: radius 1 always suffices). The case to understand first: neighbour q of rank 2 sharing index j with p (the radius-1 pattern of round 726).


## Round 728: read-off and index moves (F081, F082)

Direct carrier read-off from reduced solutions fails (F081), consistent with F071. The radius-1 exchanges have a clean structure (r728_r1.txt): two rank-2 'pure pair' groups whose pure cells at index k share a value, with k owned (SDR) by a rank-1 group; zeroing the shared coordinate makes both cells vanish and both rank-2 groups drop to their SDR indices. The global index-k move (F082) covers about 97% of solutions; the rest need additional status changes. Status: C713 (local exchange) remains true on all data; candidate explicit moves cover 96% (F080) and 97% (F082); a proof will have to combine deletion with re-optimisation of statuses at neighbours.


## Round 729: Lemma K revisited

Remark: by monotonicity of Q under adding groups, Lemma K for all subsupports is equivalent to 'block-fullness': if Q(Z) = r then some r groups form a full subsupport (iterate Lemma K; conversely, deleting a group outside a full r-subset keeps Q >= r). With Lemma F the full r-subset has a PIM, which is an induced matching of Z of size r, so Lemma K + Lemma F give C642 (as known). With (B, C) fixed, block-fullness is reachable iff the group matrices span only r dimensions (R150 iterated), i.e. the diagonal case of Lemma K' (81% of non-full F2 cases, round 699); the rest needs new (B, C).
[Auditor note, 2026-12-20, run 330 (E330): the 'iff' of the last sentence is false in the 'only if' direction. With (B, C) fixed, a full r-subset of groups exists iff SOME r of the group matrices M_p span the diagonal space D_r; the other M_p need not be diagonal. Example: Z = {(0,0,0), (1,1,1), (2,0,1)}, B = C = I_2, r = Q(Z) = 2 < d = 3: M_0 = E_00, M_1 = E_11, M_2 = E_01 span 3 dimensions, and the groups 0, 1 are full through (B, C) (the valid A is unique and has a zero column, the first alternative of R150 (b)). 'All M_p diagonal' is sufficient, not necessary, so the 81% of round 699 is a lower bound for the cases settled without changing (B, C). The first sentence of the remark (Lemma K for all subsupports <=> block-fullness) is not affected and nothing later uses the second. See the Auditor revision of run 330 at the end of the file.]
Data (experiments/s22/r729_K.py, r729_a.txt): 147 random tight connected two-cell-group d = 5 supports without PIM (all of deficiency 1): Lemma K holds in all (F2 SAT). The d = 6 run produced no completed case within the time budget (F2 SAT for Q >= r is slow there).
pequalnp recheck (round 729): open-goat/pequalnp-proofs at 'L-meta-131357 (#147096)': L_meta 52776, V_meta 31102, R_meta 3949, L_lib 2965, L_pcx 535, L_gct 108, L_clb 106; tensor path only Defs/TensorRank.lean; no overlap.
Next for Lemma K: a pattern-level analogue. In the hard case of R150 the d group matrices M_p (rank <= 2, r x r) are independent; look for zero-pattern necessary conditions of a restriction to <r> (sum_p A[i,p] M_p = E_ii, off-diagonal patterns in ker A) that force dependence of the M_p (then R150 gives a deletable group), and test them by SAT on small non-full supports.


## Round 731: one rank-2 group (C714)

With exactly one rank-2 group, all other groups are rank one with fixed cases, so the radius-0 re-solve is an all-rank-1 solution and R161 applies: C714 (data: always possible). The re-solve changes p's case to rank one at its SDR index and typically rewrites the statuses of p's four value vectors (example in r731_c.txt: b-values 1, 2 and c-values 0, 1 of p change from supports in {3, 4} to supports in {3} or {4}), sometimes also neighbours' statuses. Idea for the next attempt (pattern-level Laplace induction): in a reduced solution, delete the index j and its SDR owner q: every rank-2 group containing j becomes rank one, all four rules survive on Z - G_q, so by induction Z - G_q has a PIM; the open step is again the extension by a cell of G_q (compare F072, F078), now with pattern information at coordinate j available.


## Round 733: dual direction, locality of the contradiction (C715)

Dual approach to C712: no PIM gives an implication cycle of the 2-SAT (R146); the reduced system's contradiction is always contained in the rules of the cycle's groups and their neighbours (C715, all data d = 3, 4, 6, 7). This is the analogue of a 'local certificate': the proof should process the cycle step by step. Elementary steps to analyse next: (a) shared b-value between cells x in G_p and z in G_q: choosing x forces not z, i.e. the mate z' of z; in the reduced system, the diagonal carrier and SDR of q together with the pairing at the shared vector should force a status that 'selects' z'; (b) surround: the b- and c-partners of y cannot both be chosen; in the reduced system this corresponds to the pairing rule at the entry (i_b, i_c) of y's group. Next: make this precise on the smallest d = 3 obstructions (19 supports, cycle = all 3 groups in 18 of them): write their contradictions by hand from the four rules, then generalise.


## Round 734: cores (F085)

Minimal cores are large (about 60 rule instances at d = 3, about 120 at d = 4) because every case of every group must be excluded; pairing is used comparatively little (about 7 and 20 instances). Several d = 3 cores use no pairing at all, i.e. zeroing + carrier + SDR alone are contradictory there. Idea for the next round: characterise exactly when zeroing + carrier + SDR (no pairing) are satisfiable: this is a purely combinatorial 'index assignment' problem (each group chooses a support of size 1 or 2 with distinct representatives, each chosen index needs a cell whose b- and c-values can both carry it, and pinned values cannot carry two different indices). If this sub-system has a clean characterisation (e.g. via matchings / Hall's theorem on a bipartite graph of cells and indices), the role of pairing can be isolated afterwards.


## Round 735: pairing-free subsystem (R163)

The pairing-free subsystem has a clean description (R163) and its all-rank-1 part is a 2-SAT type problem; but it is much weaker than PIM (it is satisfiable for most supports without PIM), so the pairing rule is essential. In R158's proof the pairing rule supplies exactly the orientation constraints along the b-value graph H_c of type-c groups and the c-value graph H_b of type-b groups: picking a type assignment (2-SAT) plus orientations of the paths and cycles of H_c and H_b with the forced ends. So for all-rank-1 cases: reduced system SAT <=> some type assignment admits valid orientations <=> PIM. The remaining question (C712) is the role of rank-2 cases: they relax the type problem (a rank-2 group zeroes both factors outside a 2-set) and change the orientation constraints.


## Round 736: anatomy of rank-2 groups in reduced solutions

Data (experiments/s22/r736_owner.py, r736_a.txt, r736_b.txt; random tight supports with PIM, solutions with a rank-2 group; for a rank-2 group p on {i, j} with SDR index i, q = SDR owner of j):
- carrier structure: one cell of p carries exactly one of i, j and the other cell carries exactly the other in 178784 of 182595 rank-2 groups at d = 5 (59534 + 119250; the two counts differ only by the numeric order of i and j) and 52287 of 53223 at d = 6; both cells carry both indices in the rest (3811 and 936). So a rank-2 group is almost always a 'split' group: x carries i, y carries j.
- the owner q of the other index j is a neighbour of p in 171740 of 182595 (d = 5) and 49711 of 53223 (d = 6) cases; q is itself rank 2 in 32051 and 10315 cases.
Interpretation: a split rank-2 group lends its cell y to index j, which q also carries; the local exchange (C713) has to decide which of p's cells survives. This is the configuration to analyse exhaustively next (a split rank-2 group, the owner of its other index, and their shared values).
pequalnp recheck (round 736): 'L-meta-125384 (#147297)': L_meta 52933, V_meta 31128, R_meta 3949, L_lib 2973, L_pcx 535, L_gct 108, L_clb 108; tensor path only Defs/TensorRank.lean; no overlap.


## Round 737: d = 6 census running (Lemma F for d = 6)

The split-lemma idea (replace a split rank-2 group by two one-cell groups) does not fit the framework (it changes the balance of groups and indices), so this round started the d = 6 census instead: r723_chunk.py now uses the faster encoder r724_sat.py; r737_drive.py runs missing chunks (29 b-orbits x 93255 c-matchings, 696 chunks of 4000 c-matchings) resumably. After two 9-minute batches on both cores: 106 of 696 chunks done (the easy, sparse ones first); 194976 connected linear supports checked, 60766 without PIM, none with a feasible zero pattern so far. To be continued in later rounds; when complete with no tight pattern, Lemma F holds for d <= 6 over every field.


## Round 738: d = 6 census progress; note on split rank-2 groups

Census: 157 of 696 chunks done (r723_out/), 319708 connected linear supports, 123214 without PIM, no feasible zero pattern. Throughput about 25 chunks per 9-minute double batch on the denser chunks; the remainder needs about a dozen rounds.
Note on the split configuration (round 736 anatomy): p rank 2 on {i, j}, x carries only i, y carries only j, q owns j. Pairing in p at (i, j) and (j, i) says b_x[i] c_x[j] <=> b_y[i] c_y[j] and b_x[j] c_x[i] <=> b_y[j] c_y[i]. Since y does not carry i, not both b_y[i], c_y[i] are nonzero, and similarly for x at j. If b_y[i] = 0 and c_x[j] = 0 (one 'diagonal' choice), both (i, j) products vanish; the four sign patterns of (b_x[j], c_x[j], b_y[i], c_y[i]) split the split groups into classes; the class where x's vectors are pure e_i and y's are pure e_j (pure pair) is exactly the radius-1 configuration of round 728. A proof of C713 for split groups could go by these classes: pure pairs reduce by deleting the shared pure value (F082 move), mixed classes by deleting a single coordinate (F080 move), with the failures of each move landing in the other class.


## Round 739: census progress, F086

d = 6 census: 181 of 696 chunks done (r723_out/), 380244 connected linear supports, 166042 without PIM; 20 of them admit a zero pattern, all non-tight (Lemma F concerns tight supports), so no tight counterexample so far. Class-wise moves for split rank-2 groups (F086) do not close C713.


## Round 741: Lemma K absorption (F087)

Changing B, C on the values of the groups carrying the off-diagonal term (supp kappa) yields a zero A-column in about 97% of codimension-one hard cases; adding their neighbour groups' values gives 5710 of 5711. A radius-2 or global argument is needed for the last cases; the single failure is a candidate for a structural study (it might be an instance where only a different optimal restriction, not reachable by local changes, has a zero column).


## Round 745: synthesis of route B after rounds 700-744, and the next proof target

Goal: NP-hardness of order-3 subrank (over every field) via C642 (Q = nu_ind on tight degree-2 supports) and R136 (nu_ind NP-hard). Route B: C642 <= Lemma K (C698) + Lemma F (C676).

Proved (all PENDING AUDIT):
- Lemma K side: R150 (with B, C fixed, a zero A-column exists iff the group matrices are dependent), R151 (codimension-one normal form <r> + e_0 (x) L), R159 (Laplace deletion keeps fullness).
- Lemma F side: R154 (two-cell group lemma: a full restriction gives cases S_p of size 1 or 2, rank-2 groups live in coordinate planes, rank-1 groups have type b or c), R155/R160 (Lemma F for d <= 5 over every field: SAT zero-pattern certificate + symmetry-reduced census), R157/R158/R161 (Lemma F whenever all group matrices have rank one, any d; the proof uses only the four pattern rules), R162 (pattern-level Laplace deletion), R163 (pairing-free subsystem; all-rank-1 part is a 2-SAT type problem).

Combinatorial core (open, true on all data):
- C712: for tight two-cell-group supports, the four-rule system (case zeroing, diagonal carrier, SDR, off-diagonal pairing) is satisfiable iff a PIM exists. Implies Lemma F for every d over every field.
- C713: a rank-2 group can be made rank one, decreasing the number of rank-2 groups, by changing it and its neighbours only (radius <= 1). C714: with exactly one rank-2 group, radius 0 always works. C715: the contradiction is local to a shortest 2-SAT contradiction cycle and its neighbours.
- C716 (Lemma K): in the hard case (independent group matrices) a zero A-column is reachable by changing values within distance <= 2 of supp kappa.
Computational status: Lemma F certified for d <= 5 (every field); d = 6 census about 42% done with no tight counterexample.
Failed shortcuts (F070-F088): read-off rules, explicit exchange moves, Laplace induction with re-insertion, class-wise moves, pattern relaxation for non-full restrictions, private-value criteria: each covers 96-99% of cases.

Most promising next proof attempt: C714 (exactly one rank-2 group). Reason: with one rank-2 group p on {i, j} (SDR index i, j owned by q), every other group is rank one with a fixed type, so the whole structure is R158's typed orientation problem except at p. Reformulation: after fixing the other cases, a solution with p rank one exists iff for some type t of p the typed orientation problem (H_c on b-values of type-c groups, H_b on c-values of type-b groups, bad cells, forced ends) is solvable. The given solution with p rank two tells us: p's two cells x (carrier of i) and y (carrier of j, sharing index j with q) satisfy the pairing rules at (i, j), (j, i) and the rules with all neighbours. Plan: (1) enumerate, by SAT on small local configurations (p, q and the groups sharing values with p's cells, all other values private), the possible local status patterns of a one-rank-2-group solution; (2) for each, give the explicit rank-one replacement of p (type and which coordinates of p's vectors change) and check that it extends unchanged outside radius 0; (3) collect the finitely many local configuration types into a lemma. If the local configuration types are finite and each has an explicit replacement, C714 is proved, giving Lemma F for full restrictions with at most one rank-2 group.

## Round 747: a global orientation argument for C714; proof when q has no cross-type contact with p (R164)

Setting. A reduced C712 solution (four pattern rules) on a support Z with two cells per group, exactly one group p
with a rank-2 case S_p = {i, j} (SDR index of p is i), all other groups rank-1 with types; q is the group whose SDR
index is j. Write x, y for the cells of p. Pattern facts used (all from the four rules, as in R161):
(F1) b_x, b_y, c_x, c_y vanish outside {i, j} (case zeroing of the rank-2 case); both cells are non-vanishing.
(F2) a non-vanishing cell w of a type-b group g has b_w supported on {i_g}; of a type-c group, c_w on {i_g}.
(F3) R158/R161 propagation: if a group f of a path of H_c is forced and the groups between f and a vertex v of the
     path are free type-c groups, then the b-vector at v is nonzero at i_f (pairing rule on the vanishing
     (i_f, i_g) entries). Dually in H_b.

Definition. q has cross-type contact with p if q is of type b and a non-vanishing cell of q shares its b-value with
a cell of p, or q is of type c and a non-vanishing cell of q shares its c-value with a cell of p.

Observation 1 (all exceptional interactions go through q). By (F1) and (F2), a non-vanishing cell w of a type-b
group g sharing its b-value with a cell of p has i_g in {i, j}; i_g != i (distinct representatives), so g = q.
Dually for type c and c-values. Hence, without cross-type contact: the b-values of p are shared only with cells of
type-c groups (so p is an extra edge e_c = (b_x, b_y) of H_c), the c-values only with type-b groups (p is an
extra edge e_b = (c_x, c_y) of H_b), and neither cell of p is bad.

Selection rule. Pick one cell per group: a non-vanishing non-bad cell in every typed group (as in R158) and any
cell z of p. As in R158 part (2), an unpicked cell with both partners picked is non-vanishing and gives a
contradiction unless it involves p; by Observation 1 the only remaining condition is
(ii) the unpicked cell zbar of p must not have both its b-value and its c-value taken by other picked cells.
So a PIM exists iff the two orientation problems on H_c' = H_c + e_c and H_b' = H_b + e_b (components other than
those of e_c, e_b are solved by R158) have orientations with the same choice z at p satisfying (ii).

Lemma (one path). Let P be the component of H_c' through e_c and suppose P is a path. Removing e_c splits P into a
left part ending at b_x and a right part starting at b_y. p can take b_y iff no edge of the right part is forced
toward p, and can take b_x iff no edge of the left part is forced toward p; within each part the remaining
orientation problem has no p-edge, so it is solvable by R158 (a sub-path with both ends forced inward gives the
R158 contradiction). If neither choice is possible, take the forced edges f (right) and g (left) nearest to p;
the groups between are free, and (F3) gives b_y[i_f] != 0 and b_x[i_g] != 0, so by (F1) i_f, i_g in {i, j}, i.e.
f = g = q, impossible. If exactly one choice is possible (P is "one-sided"), the forcing group is q, and q has
type c. Moreover, if p is not one-sided in P, the set of feasible positions of the uncovered vertex is an interval
containing both b_x and b_y, so for either choice z the vertex b_zbar can be left uncovered. If p is one-sided,
say only z = x is possible (forced by q on the left), then b_y can still be left uncovered: an edge of the right part
forced toward p would by (F3) be a second forcing group with index in {i, j}, i.e. q again, but q is one edge.
So in every case some z is allowed with b_zbar uncovered, and when P is not one-sided both z are.
The same holds for H_b' with c-vectors, where a one-sided path needs q of type b.
[Auditor note, 2026-12-12, run 176: the three sentences from 'If p is one-sided' to 'So in every case some z is allowed with b_zbar uncovered' are FALSE as written: in a one-sided path the value of the cell that p cannot take is covered in every orientation (it is taken by q or by a free group between q and p). The parts 'some z is allowed', 'when P is not one-sided both z are allowed and b_zbar can be left uncovered' and 'a one-sided path is blocked by q, of type c' are correct. The only use of the false part is the free-cycle sub-case of Case 2 of R164 below, which is repaired by Lemma C of the Auditor revision of run 176 at the end of this file (a cycle through e_c forces q to have type c, so P_b is not one-sided). Theorem R164 stands.]

Theorem R164 (C714 without cross-type contact). If q has no cross-type contact with p and the edges e_c, e_b do
not both lie on cycles of H_c', H_b', the support has a perfect induced matching.
Proof. q has one type, so at most one of P_c, P_b is one-sided (in the path case) or carries a forced group (in
the cycle case: a forced group on the cycle propagates by (F3) to a vertex of p, so it is q). Case 1: both are
paths. Say P_b is not one-sided (the other case is symmetric). Choose z allowed by P_c (exists by the Lemma),
orient P_c accordingly, and orient P_b with p taking c_z and c_zbar uncovered (possible: P_b's feasible interval
contains c_x and c_y). Then (ii) holds. Case 2: P_c is a cycle and P_b a path (or the dual). If the cycle has a
forced group it is q of type c, so P_b is not one-sided; otherwise both orientations of the cycle are possible.
If the cycle has a forced group, choose z by the cycle (b_zbar is then covered) and leave c_zbar uncovered in
P_b, possible since P_b is not one-sided. If the cycle is free, choose z allowed by P_b with c_zbar uncovered (exists by
the Lemma) and orient the cycle so that p takes b_z. QED (PENDING AUDIT).

Data (experiments/s22/r747_glob.py, r747_cross.py; random tight connected supports with a PIM; the selection rule is
checked by brute force over all picks). The selection rule finds a PIM in every reduced solution with exactly one
rank-2 group: 92645 of 92645 (d = 5, r747_a.txt) and 22719 of 22719 (d = 6, r747_b.txt). Both e_c and e_b on cycles
never occurred. R164's hypothesis (no cross-type contact) holds in 10724 of 25660 (d = 5, r747_c.txt) and 2643 of
6356 (d = 6, r747_d.txt), about 42%. So C714 is reduced to the cross-type configurations, which are local to the
pair (p, q): q's cell w shares a value with a cell of p, which forces that cell's vector to be a multiple of e_j.
This contrasts with F089: the replacement is not local, but the obstruction to the direct global construction is.
Next: (a) prove the selection rule in the cross-type case by a local p-q analysis plus the Lemma; (b) rule out
both edges on cycles (or treat it).

Round 747 addendum (experiments/s22/r747_avoid.py, r747_e.txt, d = 5): in every sampled one-rank-2 solution with
cross-type contact (31352), exactly one cell of p has contact with q, and a PIM exists by the selection rule with p
picking the other cell (31352 of 31352); without contact (22524) both cells are contact-free and the rule succeeds.
Conjecture for next round: in the cross-type case p can always take its contact-free cell; this would complete C714.
Census (round 747 workers): 400 of 696 chunks, 630707 supports without PIM, 40 admit a zero pattern, none tight.

## Round 748: the cross-type case of C714; C714 proved (R165)

Notation as in round 747 (p the unique rank-2 group, S_p = {i, j}, SDR index i; q with SDR index j; x, y the cells
of p). By duality (swap the roles of b and c) assume q has type b and a non-vanishing cell w of q has b_w = b_x.

Lemma S (structure). b_x is supported on {j} (by (F2), b_w is), c_y on {i}, c_x contains j, b_y contains i, and y
has no contact with q. Proof (pattern rules on M_p, a diagonal matrix supported on {i, j}): b_x[i] = 0, so the
diagonal carrier at i is y: b_y[i] c_y[i] != 0. The (i, j) entry pairs b_x[i] c_x[j] = 0 with b_y[i] c_y[j], so
c_y[j] = 0, and with (F1) c_y is supported on {i}. The rank-2 rule (for each l in S_p one of c_x[l], c_y[l] is
nonzero) gives c_x[j] != 0. A cross contact of y would need b_y to be a multiple of e_j (q type b) but b_y[i] != 0.
So exactly one cell of p has contact. Data: all 23138 (q type b) and 20277 (q type c, dual statement) cross-type
solutions at d = 5, and 4325 and 3802 at d = 6, satisfy Lemma S (experiments/s22/r748_struct.py, r748_a.txt,
r748_b.txt).

Selection. p takes y. All interactions outside R158 go through q (Observation 1 of round 747), and y has none, so
the only extra condition is (ii) for the unpicked cell x: not both b_x and c_x taken. b_x is held only by x and w,
so b_x is taken iff q picks w.
H_c': the vertex b_x has no other H_c edge (its only other holder w is of type b), so e_c ends at b_x. p can take b_y:
a forced edge toward b_y would by (F3) put its index into supp b_y within {i, j}, i.e. be q, which is not in H_c.
H_b' (path case): p takes c_y. No edge beyond c_y is forced toward p (its index would lie in supp c_y = {i}). On the
c_x side, if no edge is forced toward p, orient that side away from p: c_x stays uncovered and (ii) holds. Otherwise
the nearest forced edge is q (index j), with free type-b groups g_1, ..., g_k between c_w' or c_w and c_x.
 - If q's cell toward p is the other cell w', q picks w', b_x is not taken, and (ii) holds.
 - If it is w, then w' is vanishing or bad (q is forced). The (j, l) entries of M_q give supp c_w within {j}
   (w' vanishing) or {j, r} with r the index of the type-c group making w' bad. k = 0 would give c_w = c_x, i.e. w and
   x share both values, impossible in a support. For k >= 1: in a free type-b group g the (i_g, l) entries pair the
   c-vectors at its two vertices outside i_g, and the diagonal carrier puts i_g into one of them; as i_1 is not in
   supp c_w, it lies in the far vertex of g_1 and is never removed by later groups, so i_1 is in supp c_x, contradicting
   supp c_x within {i, j}. So this case does not occur.
H_b' (cycle case): orient so that p takes c_y. A forced group pointing against this direction would propagate to c_y,
impossible; one pointing with it propagates to c_x, so it is q. The same support-toggling argument around the cycle
(starting from supp c_y = {i}) shows that every group on the cycle other than p has its index in {i, j}, so the cycle is
p, q with c_w = c_y and c_w' = c_x; then q takes c_w' (w' is non-vanishing by the (j, i) entry of M_q and not bad, as
c_x is held only by x and w'), b_x is not taken, (ii) holds. Data: whenever p's H_b' component is a cycle it consists
of p and q (720 at d = 5, 103 at d = 6).
Both-cycles case of R164 (no cross contact): the toggling argument on H_c' from b_y around to b_x shows that a cycle
through e_c contains only p and possibly q; then q is of type c and not in H_b, so a cycle through e_b would contain
only p, impossible. Vanishing cells on a cycle: the carrier then lies in the other cell and the pairing rule forces that
cell's vector into the coordinate of its group, after which the same argument applies (sketch).
[Auditor note, 2026-12-12, run 176: (1) the sentence 'a cycle through e_c contains only p and possibly q' is FALSE when the cycle has vanishing cells (3-group example and counts in the Auditor revision of run 176); what is true, and enough, is that q lies on every cycle through e_c (so q has type c), and that a cycle without forced groups is exactly p, q (Lemma C there). (2) In the cross-type H_b' cycle case above, the toggling argument is valid only after vanishing cells on the cycle have been excluded; this is done in Lemma D there, so the conclusion 'the cycle is p, q with c_w = c_y, c_w' = c_x' is correct. (3) The 'sketch' for vanishing cells is replaced by Lemmas C and D. Theorem R165 stands (second AI audit: gap repaired).]

Theorem R165 (C714). In a reduced C712 solution with exactly one rank-2 group the support has a perfect induced
matching. Hence Lemma F holds over every field for full restrictions with at most one group matrix of rank 2 (with
R158 for none). Status PENDING AUDIT; the cycle and vanishing-cell steps are given as sketches and are consistent with
all data (the direct selection rule with p taking its contact-free cell succeeds in every sampled solution:
43415 cross-type and 31208 contact-free at d = 5 in r748_a.txt, 8127 and 5994 at d = 6 in r748_b.txt).

Round 748 addendum (next target, two rank-2 groups): the same direct selection rule (non-vanishing non-bad cell in
every typed group, any cell of each rank-2 group) gives a PIM in all sampled reduced solutions with exactly two rank-2
groups: 503 of 503 (d = 5, experiments/s22/r748_two.py, r748_c.txt) and 287 of 287 (d = 6, r748_d.txt). This suggests
the global orientation method extends: each rank-2 group is an extra edge of both H_c and H_b, and forcing of its choice
can only come from the owner of its second index.
Census (round 748 workers): 447 of 696 chunks, 727720 supports without PIM, 53 admit a zero pattern, none tight.

## Round 749: toward any number of rank-2 groups; the segment lemma (R166)

Setting: a reduced C712 solution, P the set of rank-2 groups, for p in P: S_p = Pi_p = {i_p, j_p} with SDR index i_p and
owner q_p (the group with SDR index j_p; q_p may itself be in P). Every rank-2 group is an edge of H_c' (b-values of
type-c groups and of P) and of H_b' (c-values of type-b groups and of P). A typed group is free if both its cells are
non-vanishing and not bad.

Lemma T (segment lemma, R166). Let v_0 - g_1 - v_1 - ... - g_k - v_k be a walk in H_c' with v_0 a b-value of p in P,
v_k a b-value of p' in P (p' = p allowed), and g_1, ..., g_k free type-c groups. Then {g_1, ..., g_k} is contained in
{q_p, q_p'}; in particular k <= 2 (k <= 1 if p' = p). Dually in H_b'.
Proof. For a free type-c group g with cells u, u' at consecutive vertices, c_u and c_u' are supported on {i_g} and
nonzero there. For l != i_g the (l, i_g) entry of M_g vanishes, and the pairing rule makes b_u[l] c_u[i_g] and
b_u'[l] c_u'[i_g] both zero or both nonzero: the b-vectors at the two vertices agree outside i_g. The diagonal carrier
at i_g puts i_g into one of them. The indices i_{g_t} are distinct (SDR) and differ from i_p, i_p'. Fix t and l = i_{g_t}.
If l is in supp v_{t-1}, walking back to v_0 only groups with indices != l act, so l is in supp v_0, which lies in Pi_p,
hence l = j_p and g_t = q_p. Otherwise l is in supp v_t and the same argument forward gives g_t = q_p'. QED.

Consequences. (1) A cycle of H_c' through p in P containing no other group of P and no forced group consists of p
and possibly q_p; this makes the free part of the cycle step of R165 rigorous. (2) With the propagation lemma (a forced
group oriented toward a vertex of p, through free groups, is q_p), every constraint on the choice z_p of a rank-2 group
comes from its owner or from a rank-2 group reachable through at most two owners. So the choices {z_p} form a 2-SAT
instance with local clauses: for consecutive rank-2 edges on a path, "not both pointing into the segment" (a segment
of k free edges and k + 1 vertices cannot absorb two extra taken endpoints), unit clauses from owners forced toward p,
and the (ii) conditions for unpicked cells of P (contact only through owners, as in Lemma S). Remaining for Lemma F in
general: show this local 2-SAT is satisfiable, i.e. rule out its contradiction cycles by the carrier/pairing rules
(a structured form of C715).

Data (experiments/s22/r749_conf.py, r749_seg.py). Exactly two rank-2 groups: the most common configuration is a shared
owner (j_p1 = j_p2): 231 of 284 at d = 5 and 55 of 108 at d = 6, and in 227 and 53 of these the two groups share
exactly one of a b-value or a c-value (r749_a.txt, r749_b.txt). Lemma T on solutions with 2 or 3 rank-2 groups: every walk from a rank-2 edge
through free typed groups that reaches another rank-2 edge has interior within the two owners (1056 walks at d = 5,
350 at d = 6; lengths 0 or 1 observed; r749_c.txt, r749_d.txt).
Plain selection rule (any cell for rank-2 groups) with two or three rank-2 groups (experiments/s22/r749_any.py):
d = 5: 552 of 552 (two) and 42 of 42 (three), r749_g.txt; d = 6: 164 of 164 and 11 of 11, r749_h.txt. The greedy
non-degenerate rule fails in a few of them (F090), so the choice is genuinely a 2-SAT, not a local read-off.
Census (round 749 workers): 490 of 696 chunks, 832057 supports without PIM, 54 admit a zero pattern, none tight.

## Round 750: the feasible set of rank-2 choices; interactions only along owner relations (C717)

For a reduced solution with rank-2 groups P (|P| >= 2), let F be the set of choices z (one cell per rank-2 group) for
which the plain selection rule (non-vanishing non-bad cell in each typed group) gives a PIM (brute force over picks;
experiments/s22/r750_feas.py, r750_feas2.py).
- F is nonempty and 2-SAT definable (equal to the set cut out by its 2-projections) in all sampled solutions: 599 at
  d = 5 (2 or 3 rank-2 groups, r750_a.txt) and 169 at d = 6 (2 to 4, r750_b.txt).
- F is usually a single point: |F| = 1 in 595 of 609 (d = 5, r750_c.txt) and 143 of 151 (d = 6, r750_d.txt). F is a
  product of its 1-projections except in 6 (d = 5) and 4 (d = 6) solutions.
- Interacting pairs (2-projection not a product) occur only along owner relations: all 8 at d = 5 have q_p = p' or
  q_p' = p (4 of them mutual), all 4 at d = 6 are mutual owners (S_p = S_p'); in every case p and p' share a value and
  the 2-projection is an equality or a disequality. Two rank-2 groups with the same typed owner never interact.
- Rule: a rank-2 group whose owner is typed takes its non-degenerate cell (degenerate = b- or c-vector supported
  exactly on {j_p}; at most one by Lemma S) if it has one; rank-2 groups whose owner is rank-2 take any cell. With the
  typed groups as in R158 this finds a PIM in 582 of 582 (d = 5, r750_e.txt) and 175 of 175 (d = 6, r750_f.txt)
  solutions with 2 or 3 rank-2 groups. Compare F090: applying the non-degenerate rule also to groups with rank-2
  owners fails.

Conjecture C717. (a) A rank-2 group with a typed owner can take its non-degenerate cell regardless of the other
rank-2 groups (the R165 argument applied locally). (b) The owner map p -> q_p restricted to P has components that are
paths ending at a typed owner or cycles; within such a component the choices are coupled by equalities/disequalities
on shared values, and some choice is consistent. (a) and (b) together give Lemma F in general.
Plan: prove (a) by rerunning the R165 argument with the other rank-2 groups present, using R166 to show that another
rank-2 group p' can affect p only if p' = q_p or p = q_p'; then (b) is a finite local analysis of owner chains and
cycles (mutual owners S_p = S_p' first).

### Round 750 (cont.): no owner relations inside P (R167, C717 part (a) in this case)

Theorem R167. In a reduced C712 solution in which no rank-2 group is the owner of another rank-2 group, the support
has a perfect induced matching: every rank-2 group takes its non-degenerate cell if it has one (otherwise a cell
chosen as in R164), typed groups as in R158.
Proof sketch. Let p != p' be rank-2 groups with p' != q_p and p != q_p'. Their planes meet only if j_p = j_p' (same
owner), in the line <e_j>.
(1) Shared values: a value shared by p and p' has a vector in Pi_p cap Pi_p'; it is nonzero (rank-2 cells are
non-vanishing), so j_p = j_p' and both cells are degenerate; neither is taken, so the shared value is never taken by
them and causes no collision; and a cell of p can never have a value taken by p' (that would be a non-degenerate cell
of p' with vector in <e_j>).
(2) Segments (R166): interior within {q_p, q_p'}, typed. Length 2 (g_1 = q_p, g_2 = q_p', distinct, so j_p != j_p'):
the middle vertex agrees with v_0 outside j_p and with v_2 outside j_p', so its support lies in
({i_p} u {j_p}) cap ({i_p'} u {j_p'}) = empty, i.e. its cells vanish, impossible for free groups. Length 1 (g = q_p,
say, index j_p): v_0 and v_1 agree outside j_p; v_0 lies in {i_p, j_p} and v_1 in Pi_p', which does not contain i_p, so
neither contains i_p; hence v_0 lies in <e_{j_p}> (degenerate for p), and v_1, agreeing with v_0 outside j_p, lies
in <e_{j_p}>, which needs j_p in Pi_p', so j_p = j_p' and v_1 is degenerate for p'. Neither takes its end of the segment,
so the segment is oriented freely. Length 0 is case (1).
[Auditor note, 2026-12-12, run 176: step (2) treats length 2 only in the order g_1 = q_p, g_2 = q_p'. The other order g_1 = q_p', g_2 = q_p is allowed by R166 and DOES occur (example in the Auditor revision of run 176, second item); there the middle vertex has support {j_p, j_p'} and both ends are degenerate (v_0 in <e_{j_p}>, v_2 in <e_{j_p'}>), so the conclusion 'neither rank-2 group takes its end of the segment' still holds. R166: 'walk' is to be read as a path (distinct groups g_1, ..., g_k).]
(3) Hence the rank-2 groups do not constrain each other, and each is handled by the one-group argument: R164 if p has
no degenerate cell; if it has one (say b_x in <e_j>), Lemma S gives c_y in <e_i>; no forcing reaches c_y (index would be
i); a forcing toward b_y comes from q_p of type c through free groups, and the carrier/pairing chain argument of R165
puts the first chain index, or for an empty chain the index set of b_w (in {j} or {j, r}), into b_y, contradicting
i in supp b_y within {i, j}; finally the unpicked x has b_x and c_x both taken only if q_p forces toward both b_x and
c_x, impossible since q_p has one type. QED (PENDING AUDIT; same sketched steps as R165 for cycles and vanishing cells).

Data (experiments/s22/r750_rule2.py): the rule succeeds in all 436 (d = 5, r750_g.txt) and 97 (d = 6, r750_h.txt)
sampled solutions with 2 or 3 rank-2 groups and no owner relation inside P; also in all 67 (d = 5) and 33 (d = 6)
solutions with an owner relation when groups with rank-2 owners take any suitable cell.
Remaining (C717 (b)): owner relations inside P (q_p = p'): chains and cycles of rank-2 groups, including mutual owners
(S_p = S_p'), where the choices are coupled by equalities/disequalities.
Census (round 750 workers): 522 of 696 chunks, 908269 supports without PIM, 54 admit a zero pattern, none tight.

## Round 751: owner relations inside P; the rule "non-degenerate unless on an owner cycle" (C717 refined)

Setting: rank-2 groups P; for p in P the owner q_p (group with SDR index j_p). The owner map restricted to P is a
functional graph: chains p_1 -> p_2 -> ... ending at a typed owner, and owner cycles (mutual owners S_p = S_p' are the
2-cycles).

Lemma S2 (owner pair). If p' = q_p is rank-2 (S_p = {i, j}, S_p' = {j, k}, k != i), the planes meet in <e_j>. A value
shared by p and p' has its vector in <e_j> (nonzero, rank-2 cells are non-vanishing): it is degenerate for p
(supported on j_p = j) and NOT degenerate for p' (j_p' = k). So the two degeneracy notions are compatible: p' may take
the shared value, p never does. If p and p' are mutual owners (k = i), the planes coincide and no such separation
exists.

Data (experiments/s22/r751_pair.py, r751_a.txt, r751_b.txt; supports relative to S_p = {i, j}, S_p' = {j, k}):
66 (d = 5) and 37 (d = 6) solutions with owner pairs, F nonempty in all. In non-mutual pairs the typical signature is
p = {(i, i), (j, j)} (a cell on <e_i> and a degenerate cell on <e_j>), p' = {(j, j), (k, k)}, sharing one value on
<e_j>; the feasible choice is p on its <e_i> cell and p' on its <e_j> cell (both non-degenerate). In mutual pairs the
feasible set has one or two points, often with vectors supported on both indices.

Rule V3: every rank-2 group not on an owner cycle takes its non-degenerate cell (if it has one); rank-2 groups on owner
cycles take any cell; typed groups as in R158. V3 finds a PIM in 513 of 513 (d = 5, r751_c.txt) and 139 of 139
(d = 6, r751_d.txt) solutions with 2 or 3 rank-2 groups (rank-2 groups: 1068 at d = 5, of which 45 have a rank-2 owner
off a cycle and 36 lie on owner cycles; 291 at d = 6, of which 18 and 10).

Refined C717: (a') every rank-2 group off owner cycles can take its non-degenerate cell (R167 is the case without owner
relations); (b') owner cycles admit a consistent choice. Proof plan for (a') on a chain p -> p' = q_p: by Lemma S2 the
shared values are degenerate for p, so p takes its other cell and p' may take the shared value; the unpicked degenerate
cell x of p then has one value taken by p', and the other value of x must stay free; this is the situation of R165's
cross-type case with the typed q replaced by p', and the chain argument must be redone with p' choosing (not forced).

Potential obstruction to V3 (to be tested next round). Owner chain p -> p' -> q' (q' typed, type b, index k), with
p = {x = (b, c) on (<e_j>, <e_j>), y on (<e_i>, <e_i>)} (forced when both vectors of x lie on <e_j>, since then
b_y c_y^T must be diagonal), y' a cell of p' with b_y' = b_x and c_y' supported on {j, k}, and q' with cells at c_x and
c_y'. The pattern rules on M_p, M_p', M_q' do not visibly exclude it: (k, j) and (k, k) entries of M_q' are consistent,
and x' carries (k, k) and cancels the (j, k) entry of y'. In it, V3 (p takes y, p' takes its non-degenerate cell y')
fails: q' must take c_x (making x induced, since b_x is taken by y') or c_y' (collision with p'). If such solutions
exist, (a') must allow p' to take its degenerate cell x' in this configuration. Test: search small supports containing
this configuration with the reduced model (zassign fixing the listed statuses) and check whether a full solution
exists and whether V3 fails there.
Result: the obstruction is realized (F091, explicit tight d = 3 support). Rule V4: rank-2 groups that own no rank-2
group take their non-degenerate cell; rank-2 groups that own another rank-2 group take any cell. V4 succeeds in the F091
example and in 549 of 549 (d = 5, r751_e.txt) and 154 of 154 (d = 6, r751_f.txt) sampled solutions; in these samples
every rank-2 group owning no rank-2 group has exactly one degenerate cell. C717 restated: (a'') leaves of the owner
forest take their non-degenerate cell; (b'') the owners of rank-2 groups (chains above the leaves, and cycles) admit a
consistent choice, which is a propagation along the owner forest from the leaves.
Caveat on sampling: the samplers take the SAT solver's first model of the reduced system, which under-samples special
status patterns; F091 was found only by fixing statuses (zassign). At d = 3 the first models never had owner relations
(V4: 4244 of 4244, r751_g.txt; V3: 3170 of 3170), at d = 4 V4 succeeds in 1101 of 1101 (r751_h.txt). Next: test V4
against ALL reduced solutions of small supports (enumerate models with blocking clauses on cases and statuses), not
only first models.
Census (round 751 workers): 560 of 696 chunks, 1001677 supports without PIM, 54 admit a zero pattern, none tight.

## Round 752: all reduced solutions, not only first models

experiments/s22/r752_enumlib.py enumerates all models of the reduced system projected to (cases, SDR, statuses of all
value-vector coordinates) by blocking clauses, with a cap per support; r752_all.py checks every model with rank-2
groups against the plain selection rule and the rule of the relevant theorem: R165 (exactly one rank-2 group: it takes
its non-degenerate cell), R167 (no owner relations: every rank-2 group takes its non-degenerate cell), V4 (owner
relations: rank-2 groups owning no rank-2 group take their non-degenerate cell, owners any cell).

| d | supports | cap | one rank-2 (R165 rule) | no owner relation (R167 rule) | owner relation (V4) | failures |
|---|---|---|---|---|---|---|
| 3 | 972 (144 capped) | 3000 | 351871 | 45780 | 130452 | 0 |
| 4 | 1176 (268 capped) | 3000 | 576339 | 167199 | 235815 | 0 |
| 5 | 2304 (all capped) | 400 | 389651 | 117218 | 124146 | 0 |
| 6 | 2038 (all capped) | 300 | 213161 | 122296 | 102767 | 0 |

(r752_a.txt to r752_d.txt; per d the model counts including rank-1-only models sum to supports x cap where all are
capped: 921600 at d = 5, 611400 at d = 6.) The plain rule also succeeds in every model. Totals: 1531022 models with one
rank-2 group, 452493 without owner relations, 593180 with owner relations; no failure.
Non-vacuity check (r752_vac.py, r752_e.txt, d = 3): the greedy rule "every rank-2 group takes its non-degenerate cell"
fails in 5351 of 130295 owner-relation models (F090/F091 type), so the test detects failures; V4 fails in none.
The two d = 3 runs both reached exactly 972 distinct supports, suggesting the sampler saturates the labelled d = 3
supports, but 144 of them hit the model cap, so this is not an exhaustive verification.

Proof outline for C717 (a'') (to be completed): process the owner forest from the leaves. A leaf p (owns no rank-2 group)
takes its non-degenerate cell y; by Lemma S2 y shares no value with p' = q_p, and by R166 any segment from y's values to
a rank-2 group ends at a degenerate vertex unless it passes through q_p. Then p behaves for the rest of the system like
a typed group of the owner's index class, and the owner p' faces the one-group situation of R164/R165 with p in the role
of its contact group; F091 shows that p' may then be forced onto its degenerate cell, which is allowed in V4.
Uncapped d = 3 run (r752_f.txt, cap 100000 never reached): on the 972 supports, all 2499840 reduced solutions were
enumerated (909504 rank-1 only); the R165 rule holds in all 1128672 one-rank-2 models, the R167 rule in all 131040,
V4 in all 330624, and the plain rule in all 1590336 models with rank-2 groups. So on these 972 supports every reduced
solution satisfies the rules (complete for these supports; whether they are all labelled d = 3 supports of this
sampler is not proved).
d = 4 with cap 30000 (r752_g.txt): 923 supports (844 fully enumerated, 79 capped), 5442072 solutions; R165 rule 2215423,
R167 rule 648487, V4 915430 models, no failure.
Census (round 752 workers): 588 of 696 chunks, 1073077 supports without PIM, 60 admit a zero pattern, none tight.

## Round 753: V4 for one owner pair (R168)

Setting: exactly two rank-2 groups p, p' with p' = q_p (S_p = {i, j}, S_p' = {j, k}) and q' = q_p' typed (index k).
Cells x, y of p, x', y' of p'.

Step 1 (p's non-degenerate cell is invisible to p'). If p has no degenerate cell, p and p' share no value (a shared
vector lies on <e_j>) and every R166 segment between them has length 1 through q' with ends agreeing outside k, which
puts i (in the end at p, as p's vectors are not on <e_j>) into Pi_p' = {j, k}: impossible; so p, p' do not interact
and R164/R165 apply to each. Otherwise let x be the degenerate cell (say b_x on <e_j>; c is dual) and y the other;
p takes y. y shares nothing with p' and, by the same computation, no segment joins a value of y to p'. Cross contacts
of p with typed groups need index in {i, j}, i.e. p itself or p': none. So p constrains the rest only through
condition (ii) for x (not both values of x taken).

Step 2 (who can take x's values). By Lemma S (applied to p with b_x on <e_j>): c_y on <e_i>, c_x contains j. A typed
forcing toward a value of x would need index in supp, within {i, j}: none (i is p, j is p'). So b_x or c_x is taken only
(a) directly, by a cell w of p' sharing that value (vector on <e_j>), or (b) through q', when p' takes a value adjacent
to q' whose other value is b_x (q' type c, then the b-vector of w is {j, k}: agreement outside k and the carrier) or
c_x (q' type b, then c_x is on <e_j> and the c-vector of w is {j, k}). Call w a killer if taking w takes both b_x and
c_x.
[Auditor note, 2026-12-12, run 177: (1) Step 2 lists the FORCED ways in which a value of x gets taken. A FREE typed group holding a value of x can also take it by choice (for example q' free of type c with cells at b_x and at a value not held by p', or a type-b group other than q' with a cell at c_x); such admissible picks with x surrounded exist (Auditor revision of run 177, item 2), so 'b_x or c_x is taken only (a) or (b)' is to be read as 'is forced to be taken only'. (2) In (b) the cell of q' at the value of x is assumed non-vanishing; this always holds in a killer configuration (item 1 of the same revision).]

Step 3 (at most one killer). A killer takes one value of x directly and the other through q' (two direct shares would
make x and w share both values; two through q' would need q' of both types). The other cell of p' cannot also take b_x
directly (the value b_x has only two holders, x and the first killer) nor through q' (wrong type). So at most one cell
of p' is a killer.

Step 4 (with a killer w, p' takes w-bar). Say w shares b_x (b_w on <e_j>) and q' (type b) joins c_w = {j, k} to
c_x (on <e_j>). The rules on M_p' (diagonal on {j, k}): b_w[k] = 0 gives the carrier at k in w-bar, and the (k, j)
pairing gives c_wbar[j] = 0, so c_wbar is on <e_k>; the (j, k) pairing (b_w[j] c_w[k] != 0) forces b_wbar[j] != 0, so
b_wbar = {j, k}. Forcing toward c_wbar would need index k, i.e. q', whose two values are c_x and c_w, so a chain from
q' to c_wbar passes through p' itself: none. Forcing toward b_wbar needs index j or k: j is p', k is q' (type b, not in
H_c): none. Cross contact of q' with w-bar would need b_wbar on <e_k>: no. The unpicked w has b_w = b_x untaken (its
holders x and w are both unpicked). So p' can take w-bar (this is the F091 situation, w-bar degenerate).

Step 5 (no killer). Then x is safe whatever p' takes, and p' is in the one-group situation with owner q': R164/R165 give
an allowed cell (its non-degenerate cell when it has exactly one).
[Auditor note, 2026-12-12, run 177: OPEN STEP. 'x is safe whatever p' takes' is proved only against forced takings. What is needed is an orientation of the typed groups (R158) and a cell of p' (R164/R165) that SIMULTANEOUSLY leave a value of x free; this compatibility is not argued here, in Step 4 (where q' and the other typed holders must also avoid surrounding w and x), or in Step 1 (where R164/R165 are quoted for p although its owner p' is not typed). This is the gap the research session later recorded as F109 / A1 (round 835, 'first sentence of Lemma 4.2 (R168)') and addressed in R204, R205 (PENDING AUDIT, not audited in this run). No counterexample: see the Auditor revision of run 177.]

Theorem R168. In a reduced C712 solution with exactly two rank-2 groups p, p' where p' owns the second index of p and
the second index of p' is owned by a typed group, the support has a perfect induced matching (rule V5: p takes its
non-degenerate cell; p' takes the other cell of its killer if a killer exists, otherwise its R165 cell). Status PENDING
AUDIT (sketch; inherits the sketched steps of R165).

All-model checks (experiments/s22/r753_pair.py; all reduced solutions with exactly such a pair):
| d | supports | cap | pair models | killers | C1 (<= 1 killer) | C2 (w-bar shape) | C3 (V5 gives PIM) |
|---|---|---|---|---|---|---|---|
| 3 | 972 | 100000 | 188064 | 288 | all | 288 of 288 | 188064 of 188064 |
| 4 | 2024 | 3000 | 183303 | 167 | all | 167 of 167 | 183303 of 183303 |
| 5 | 4642 | 400 | 91201 | 202 | all | 202 of 202 | 91201 of 91201 |
| 6 | 4064 | 300 | 74595 | 24 | all | 24 of 24 | 74595 of 74595 |
(r753_a.txt to r753_d.txt; models where p has no degenerate cell, 4032, 1142, 314, 78, are covered by Step 1.)

Owner-forest shapes over all reduced solutions with an owner relation (experiments/s22/r753_shape.py; d = 4 cap 3000 on
998 supports, r753_e.txt; d = 5 cap 400 on 1736 supports, r753_f.txt). The single owner pair of R168 (two rank-2 groups,
one owner edge, chain of length 2) is the largest class (88334 at d = 4, 29065 at d = 5), but owner cycles are very
common: solutions with an owner cycle are 81031 of 197440 (d = 4) and 29141 of 86207 (d = 5) owner-relation solutions, mostly 2-cycles (mutual owners), including solutions where
every group is rank 2 and the owner map is a permutation (e.g. 8209 at d = 4 with four rank-2 groups and two 2-cycles
or one 4-cycle). Cycles of length 3, 4, 5 also occur. So C717 (b''), owner cycles, is the main remaining case for Lemma
F; chains of length >= 3 (up to 4 seen) are next. In a solution where all groups are rank 2 there are no typed groups at
all, and the PIM must come from the rank-2 groups alone: a natural next target (a rank-2 analogue of R158).
Census (round 753 workers, interrupted by an environment restart and resumed): 611 of 696 chunks, 1130435 supports without PIM, 60 admit a zero pattern, none tight.

## Round 754: an isolated mutual owner pair is decoupled from the rest (R169)

Setting: exactly two rank-2 groups p, p' with S_p = S_p' = {i, j} (SDR i for p, j for p'); all their vectors lie on
the plane {i, j}. Cells x1, x2 of p and y1, y2 of p'.

Data first (experiments/s22/r754_mut.py, all reduced solutions; d = 3 cap 100000 on 841 supports, r754_a.txt; d = 4
cap 3000 on 1065 supports, r754_b.txt). Let F be the set of choices (z_p, z_p') for which the plain selection rule
gives a PIM, and L the pair-local feasibility: the two picks have distinct b- and c-values, and neither unpicked cell
of the pair has both values among the picks' values. Then F = L in all 60972 (d = 3) and 53103 (d = 4) models, and
F is nonempty in all (sizes 1 to 4).

Theorem R169. In a reduced C712 solution on a tight support with exactly two rank-2 groups, which are mutual owners,
the support has a perfect induced matching. More precisely the feasible choices of the pair are exactly L, and L is
nonempty.
Proof sketch. (Decoupling.) A typed forcing toward a value of p or p' would carry its index into a vector on {i, j},
so the forcing group would have SDR index i or j, i.e. be p or p': there is none. A cross contact of a typed group with
the pair also needs index i or j: none. R166 segments between p and p' have interior within {q_p, q_p'} = {p', p}, so
they have length 0 (shared values). Hence in each component of H_c' or H_b' the typed edges can be oriented away from
the values chosen by the pair (no forced edge points toward the pair), which leaves every unpicked pair value
uncovered unless it is taken by the other pair group: a path through one pair edge leaves the unpicked end uncovered;
a path through both pair edges (adjacent at a shared value v) leaves either v or the unpicked end of the group that
took v uncovered; a 2-cycle of H_c' formed by the pair (both b-values shared) is covered by the two picks, which is
compatible with L. Typed-only components are solved by R158. So F = L.
(L nonempty.) Enumerating the possible sharings among the four cells (a partial matching between {x1, x2} and
{y1, y2} on b-values and another on c-values, no pair of cells sharing both), L is empty exactly when both matchings
are perfect and crossed: x1 = (b1, c1), x2 = (b2, c2), y1 = (b1, c2), y2 = (b2, c1). These four cells form the support
{(0,0,0), (0,1,1), (1,0,1), (1,1,0)}, which is not tight (alpha + beta + gamma = 0 on it forces gamma_0 = gamma_1), and
a subset of a tight support is tight. So on tight supports L is nonempty. QED (PENDING AUDIT; sketch).
Remark: this is the place where tightness enters Lemma F; the parity support above is the local reason why C707 needs
tightness.
Data on the sharing types (r754_a.txt, r754_b.txt): one shared value gives |F| = 3, two shared values |F| = 2, three
shared values |F| = 1, the crossed four-share never occurs.

### Round 754 (cont.): owner cycles decouple; reduction of cycles to the all-rank-2 case (R170)

Theorem R170. Consider a reduced C712 solution in which every rank-2 group lies on an owner cycle, and let Z_P be the
sub-support formed by the cells of the rank-2 groups. Then the choices of the rank-2 groups that extend to a perfect
induced matching of Z (with typed groups as in R158) are exactly the perfect induced matchings of Z_P. Moreover the
restriction of the solution to the groups P and the coordinates I_P = {i_p : p in P} is a reduced C712 solution of Z_P
in which every group has rank 2. Hence: if every all-rank-2 reduced solution on a tight support has a perfect induced
matching (C718), then so does every reduced solution all of whose rank-2 groups lie on owner cycles.
Proof sketch. Owner cycles are closed under the owner map, so every plane Pi_p (p in P) lies in I_P. (1) Decoupling:
a typed forcing toward a rank-2 value, or a typed cross contact, would need an index in I_P, i.e. a group of P; an R166
segment between rank-2 groups has interior among their owners, which are in P, so it has length 0. Hence in H_c' and
H_b' the rank-2 edges form runs of consecutive edges, typed edges never lie between two rank-2 edges, a cycle containing
a rank-2 edge consists of rank-2 edges only, and the typed edges at the ends of a run can be oriented away from the
run (no forced edge points toward it). So a rank-2 value is taken iff a rank-2 pick takes it, and the conditions on
the rank-2 picks are exactly: distinct values and no unpicked rank-2 cell with both values taken, i.e. a PIM of Z_P.
Typed cells are handled as in R158: an unpicked typed cell whose partners include a rank-2 pick would need its group's
index in I_P. (2) Restriction: the four rules for p in P involve only coordinates in S_p and entries indexed by I_P, and
the SDR restricted to P is a bijection onto I_P; tightness passes to subsets. QED (PENDING AUDIT; sketch).

Corollary (structure of the all-rank-2 case). Vectors of groups in different owner cycles live on disjoint index sets,
so they share no values (a shared vector would be zero). Hence on a connected support an all-rank-2 solution has a
single owner cycle: the groups are p_1, ..., p_d with S_{p_t} = {i_t, i_{t+1}} (indices mod d). d = 2 is R169 (the pair
is the whole support). C718 is therefore the statement: a tight connected support with a reduced solution whose owner
permutation is one d-cycle has a perfect induced matching.

Data (experiments/s22/r754_cyc.py; models where every rank-2 group lies on an owner cycle): F equals the set of PIMs of
Z_P and is nonempty in all 66948 (d = 3, of which 6132 all rank 2; r754_c.txt), 54162 (d = 4, 457 all rank 2;
r754_d.txt), 16973 (d = 5, 10 all rank 2; r754_e.txt) and 6618 (d = 6; r754_f.txt) models.
Census (round 754 workers): 650 of 696 chunks, 1222504 supports without PIM, 60 admit a zero pattern, none tight.

## Round 755: owner cycles of length >= 3 (R171); C718 proved; all-cycle case of Lemma F

First a negative check: the combinatorial skeleton alone is not enough. Supports with two cells per group whose values
are shared only between cyclically adjacent groups are often tight without a PIM (experiments/s22/r755_cyc_comb.py: 732
of 1746 sampled supports at d = 3, 25609 of 36537 at d = 4, 69530 of 80298 at d = 5). The pattern rules must be used.

Structure lemma (one rank-2 group p, S_p = {i, j}; rules on the diagonal M_p only). (S1) If b_x is supported in {i}
then c_y is supported in {j} (y the other cell): the carrier at j is y, and the (j, i) pairing kills c_y[i]. Likewise
with b and c, i and j exchanged in all four ways (Lemma S is one of them). (S2) No mixed cell: a cell with b on {j} and
c on {i} (or b on {i} and c on {j}) is impossible: by (S1) the other cell y would have b_y in {j} and c_y in {i}, but
the carrier at j needs c_y[j] != 0. (S3) Hence at most one cell has a vector supported exactly on {i} (call it the
i-cell), at most one has a vector exactly on {j} (the j-cell), and they are different cells.

Theorem R171. In a reduced C712 solution, let C = (p_1, ..., p_m), m >= 3, be an owner cycle of rank-2 groups
(S_{p_t} = {i_t, i_{t+1}}, indices mod m). Then picking in every p_t its non-i-cell (the cell without a vector
supported exactly on {i_t}; either cell if there is none) gives a perfect induced matching of the cells of C.
Proof. Values shared by two groups of C have their vector in both planes; for m >= 3 the planes of p_s and p_t meet
only if they are adjacent, in <e_{i_{t+1}}> for (p_t, p_{t+1}). So a value of p_t can be shared backward (with
p_{t-1}) only through a vector exactly on {i_t}, i.e. by the i-cell of p_t, and forward (with p_{t+1}) only through a
vector exactly on {i_{t+1}}, which for p_{t+1} is its i-cell. Distinctness: two picked cells sharing a value would be
p_t's picked cell and p_{t+1}'s picked cell, but the latter is not the i-cell of p_{t+1}. Inducedness: an unpicked cell
u of p_t is its i-cell; by (S2) its other vector is not exactly on {i_{t+1}}, so u shares values only backward, with
cells of p_{t-1}; it cannot share both values with one cell, so at most one of its values is taken by a pick.  If
p_t has no i-cell, its unpicked cell has no vector exactly on {i_t}, so it shares only forward, with the i-cell of
p_{t+1}, which is unpicked. QED.
Tightness is not used; it is needed only for 2-cycles (R169).
[Auditor note, 2026-12-12, run 178: tightness is indeed not used, but LINEARITY of the support is (no two cells share both their b-value and their c-value; step 'it cannot share both values with one cell'). Linearity is part of the standing setting (tight supports are linear) but must be kept as a hypothesis if R171 is quoted without tightness: on Z = {(0,0,0), (0,1,1), (1,1,1), (1,2,2), (2,2,2), (2,0,0)} with b_v = c_v = e_v the four rules hold with the owner 3-cycle S_t = {t, t+1}, the non-i-cells are (0,1,1), (1,2,2), (2,0,0), and they surround every unpicked cell; this support has no perfect induced matching at all. See the Auditor revision of run 178 at the end of the file.]

Corollary (C718 and the all-cycle case). Combining R169 (2-cycles: the pair-local set is nonempty on tight supports),
R171 (cycles of length >= 3) and R170 (owner cycles decouple; different cycles share no values, so PIMs of the cycles
combine): every reduced C712 solution on a tight support whose rank-2 groups all lie on owner cycles gives a perfect
induced matching. In particular C718 holds. Lemma F is now open only for solutions with a rank-2 group off the owner
cycles that is not covered by R167/R168 (chains of length >= 3, several chains, chains hanging into cycles).

Data (experiments/s22/r755_rule.py, r755_rule2.py; all reduced solutions, capped): the structure lemma holds and the
rule gives a PIM of the cycle in all 7404 (d = 3), 3375 (d = 4), 1354 (d = 5) and 975 (d = 6) owner cycles of length
>= 3 (lengths 3 to 5 observed; r755_a.txt to r755_d.txt). Non-vacuity (r755_mix.py, d = 4): flipping the pick in one
group of the cycle gives a PIM in only 124 of 3380 cases.

Coverage of the proved cases over all reduced solutions (experiments/s22/r755_cov.py; d = 4 cap 3000 on 1068 supports,
r755_e.txt; d = 5 cap 400 on 1862 supports, r755_f.txt):
| class | d = 4 | d = 5 |
|---|---|---|
| all rank 1 (R158) | 424721 | 235992 |
| one rank-2 group (R165) | 528902 | 315671 |
| no owner relation (R167) | 145303 | 94214 |
| one owner pair, two rank-2 groups (R168) | 97493 | 37093 |
| all rank-2 groups on owner cycles (R169-R171) | 56101 | 15265 |
| not yet covered | 59152 (4.5%) | 46565 (6.3%) |
| total | 1311672 | 744800 |
The uncovered solutions have at least three rank-2 groups with an owner relation not all on cycles: chains of length
>= 3, chains hanging into cycles, or owner pairs together with further rank-2 groups.
Census (round 755 workers): 679 of 696 chunks, 1294733 supports without PIM, 60 admit a zero pattern, none tight.

## Round 756: a uniform rule for all configurations (RC5) and a proof sketch of Lemma F in general (R172)

Tests on the uncovered class (>= 3 rank-2 groups, an owner relation, not all on cycles; experiments/s22/r756_chain*.py,
all reduced solutions, capped). F = feasible rank-2 choices (plain rule for typed groups). Candidate rule sets:
- RC1 (leaves of the owner forest non-degenerate; cycle groups of cycles >= 3 take the non-i-cell): meets F in all
  141301 (d = 4, r756_a.txt) and 117994 (d = 5, r756_b.txt) models.
- RC2 (additionally every off-cycle group non-degenerate): fails in 1567 of 141301 (d = 4) and 361 of 117994 (d = 5);
  the failing groups are those with a typed owner (F091 type).
- RC4 (every off-cycle group with a rank-2 owner non-degenerate; groups with typed owner and children free): meets F in
  all 145570 (d = 4, r756_c.txt).
- RC5 (fully deterministic except 2-cycles): off-cycle groups with a rank-2 owner and all leaves take their
  non-degenerate cell; cycle groups of cycles >= 3 their non-i-cell; a non-leaf group p with typed owner q takes its
  non-i-cell if its i-cell kills a child (shares a value with the child's degenerate cell while q joins the other values),
  otherwise its non-degenerate cell. RC5 meets F in all 151537 (d = 4, r756_d.txt) and 104742 (d = 5, r756_e.txt)
  models.

Proof sketch of RC5 (R172), assembling R164-R171.
(a) Shielding. If p is rank-2 and its owner q_p is rank-2, both indices of Pi_p are SDR indices of rank-2 groups, so no
typed forcing, typed cross contact or R166 segment through a typed group reaches the values of p: p interacts only by
direct shares of single-coordinate vectors with its owner (on e_{j_p}) and with its children (on e_{i_p}).
(b) Who touches whom. By the structure lemma S1-S3 a group has at most one i-cell (vector exactly on its SDR index) and
one j-cell (vector exactly on its second index), and they differ; shares with the owner go through the j-cell, shares
with children through the i-cell. The non-degenerate cell is the non-j-cell.
(c) Shielded and leaf groups take their non-j-cell. Picks never collide: a pick shares no value with its owner's cells
(it has no vector exactly on e_{j_p}), and a child's pick shares nothing with p (the child's pick is its non-j-cell).
The unpicked j-cell x of p has values only toward its owner (and toward siblings, whose picks are non-j-cells and do not
share it); the owner's pick takes at most one value of x unless a typed route exists, which by (a) needs the owner to have
a typed owner.
(d) Groups with typed owner q. Typed forcing and cross contact reach them only through q (R164/R165). A child's
degenerate cell can lose both values only to the i-cell w of p, with one value shared directly and the other joined
through q (the killer of R168; the direct share is on e_{i_p}, so the killer is the i-cell). If so, p takes its other
cell, whose shape ({i_p, j_p} and e_{j_p}) prevents forcing and cross contact (R168 Step 4); otherwise p takes its R165
cell, the non-degenerate one.
(e) Owner cycles. Cycles of length >= 3 take non-i-cells (R171); attached children share only with a cycle group's
i-cell, which stays unpicked and loses at most one value (to its cycle predecessor); 2-cycles take a pair-local choice,
nonempty by tightness (R169).
(f) Typed groups: as in R158; their interactions with rank-2 groups go only through owner relations (Observation 1).
This gives Lemma F for every full restriction of a tight two-cell-group support over every field, hence (with R149) Lemma
F in general. Status PENDING AUDIT: steps (c)-(e) with several children, 2-cycles with attached chains, and vanishing
cells are sketched only; the data above are the evidence that the rule is right.
[Auditor note, 2026-12-12, run 178: two sentences of the sketch are false as written, beyond the steps listed as sketched. (1) In (a), 'no ... R166 segment through a typed group reaches the values of p' fails when the owner r = q_p has a typed owner g = q_r: a free g can have one cell at a value of the j-cell of p and the other at a value of r (this is all that Lemma T allows, and it occurs: 1333 times in the sample of run 178). (2) In (c), 'the unpicked j-cell x of p has values only toward its owner (and toward siblings)' ignores the typed groups that hold a value of x on their edge side (type c at b_x, type b at c_x; 4307 occurrences); what (a) proves is that none of them is FORCED toward x, not that the R158 orientations can be chosen away from x together with all other requirements. This is the gap the research session recorded later as F109 / A1 (round 835) and treats in R204, R205, R214 (not audited in this run). No counterexample to RC5: see the Auditor revision of run 178 at the end of the file.]

## Round 756: d = 6 census complete (R173)

All 696 chunks (29 b-orbits x 93255 c-matchings, experiments/s22/r737_drive.py over r723_chunk.py, outputs in
r723_out/) are DONE: 1711989 connected linear supports with two cells per group, 1337124 without a perfect induced
matching; the four-rule zero-pattern system is satisfiable on 60 of these, and none of the 60 is tight. With R149
(minimal counterexamples are connected with two cells per group) and the argument of R160, Lemma F holds for d = 6 over
every field (R173). This is a computer-checked case independent of the sketch R172.

## Round 757: assembled proof of Lemma F written (proofs/LEMMA_F_PROOF_CLAUDE.md)

The proof of R172 is written as a sequence of lemmas (single-group structure lemma, sharing lemma, propagation, segment
and shielding lemmas, one-group lemma, killer lemma for several children, cycles, assembly) with three explicit gaps:
G1 (2-cycles with attached children: the pair-local choice must also protect the children; data: a protecting choice
exists in all 17670 critical cases at d = 4, r757_g1.py), G2 (vanishing typed cells on mixed paths, bookkeeping), G3
(typed-owner group with killed and non-killed children combined with cross contact). Checks: RC5 meets the feasible set
in all 4221758 (d = 5) and 3092170 (d = 6) reduced solutions with rank-2 groups (capped enumeration over 15484 and 14367
supports); the structure lemma holds for all 6370996 and 5295903 rank-2 groups.

## Round 759: toward Lemma K with the Lemma F method

F092: the generic zero-pattern relaxation of (A,B,C).T = <r> is satisfiable on all sampled tight supports with
nu_ind < r, even for r = d; the Lemma F rules owe their strength to the structure lemma R154 (diagonal group matrices
with independent diagonals), so Lemma K needs its own structure lemma.

Codimension-one normal form (d = r + 1). Choose r groups p_1..p_r whose A-columns are independent and normalize
A = [I | N] (q the remaining group, N in F^r). The defining identity becomes
[Auditor note, 2026-12-12, run 178: this normalization is not without loss of generality; the author's own correction is in round 767 below and in F096 (the targets are independent diagonal matrices D_p, not the units E_kk). Rounds 759 to 766 are to be read for the special case 'A_R monomial'.]
  M_{p_k} + N_k M_q = E_kk  (k = 1..r),
where M_p = sum over cells x of p of b_x c_x^T (r x r, rank <= 2). So groups with N_k = 0 have M_{p_k} = E_kk (rank-one
diagonal, exactly the typed cases of R154), and groups with N_k != 0 are determined by M_q: M_{p_k} = E_kk - N_k M_q,
of rank <= 2, which forces strong restrictions on M_q (rank(E_kk - N_k M_q) <= 2 for every k in K = supp N). Lemma K in
this case asks for another optimal restriction with a zero A-column, equivalently (R150) one with dependent M's.
Plan (next round): (1) classify M_q by rank and by its interaction with K: rank M_q <= 2; if |K| >= 2 then for k != k'
in K, M_{p_k} - (N_k/N_k') M_{p_k'} = E_kk - (N_k/N_k') E_k'k', a rank-2 diagonal matrix from 4 cells, a strong local
constraint (two groups whose combination is a two-cell-like rank-2 diagonal group, as in Lemma F); (2) derive the
zero-pattern rules this gives (the analogue of R154 for codimension one) and test whether, with tightness, they force
either nu_ind >= r or a deletable group, by SAT on d = 4, 5 supports; (3) compare with the F2 data of R151/C716.

Codimension-one data (F2, the hard case of r742: d = r + 1, all A-columns nonzero, group matrices independent;
experiments/s22/r759_codim1.py, r759_e.txt, r759_f.txt). After normalizing A = [I | N] (q the extra group, K = supp N):
in r759_e.txt (2270 cases) |K| = 1 in 1421, and rank M_q = 1 in most cases; ranks of M_{p_k} (k in K) are 1 or 2.
Which group is deletable (r759_codim1b.py, r759_g.txt, r759_h.txt; existence of an optimal restriction with a zero
A-column at p, B and C free): some group of {q} u {p_k : k in K} is deletable in 864 of 868 cases (361 of 365 and 503
of 503); in the 4 others (all |K| = 1) only a group outside is deletable. So the deletion almost always happens inside
the "merged" groups q, p_k (k in K), whose matrices satisfy M_{p_k} + N_k M_q = E_kk.
Next: the case |K| = 1 (the majority): slice k is produced by the 4-cell merged group G = p_k u q with
M_{p_k} + N_k M_q = E_kk, all other slices by single groups with M_{p_l} = E_ll (rank-one diagonal, typed by R154).
Coordinate k is touched only by G (other groups have matrices E_ll with zero row and column k), which should make a
Lemma-F-type analysis of G possible: find a restriction in which G is replaced by p_k or q alone.

## Round 760: Lemma K, codimension one

Reformulation. With Lemma F (R172 or, for d <= 6, R173): in codimension one (Q(Z) = r = d - 1) Lemma K holds iff
nu_ind(Z) >= r: deleting a group p keeps Q = r iff Z - G_p has a full restriction iff (Lemma F, Z - G_p is tight of
degree 2) Z - G_p has a PIM, and a PIM of Z - G_p is an induced matching of Z of size r (cells of p have an unused
a-value). So codimension-one Lemma K is exactly C642 for d = r + 1: a "near-full Lemma F".
Structure data (F2 hard cases with |K| = 1, experiments/s22/r760_k1.py, r760_a.txt, r760_b.txt): M_q is often nonzero
outside row and column k; no simple normal form for the merged group G = p_k u q.
F093: merging p_k and q into one a-value gives a full restriction of a support with a 4-cell group, where Lemma F fails.
Codimension-one pattern system with case structure (experiments/s22/r760_pat1.py; R154 cases for the r - 1 single
groups with M = E_ll, 4-term rules for the merged pair; all choices of q, k and index bijection): on tight connected
d = 4 supports with nu_ind = 2 it is unsatisfiable in 2258 and satisfiable in 2222 of 4480 (r760_h.txt). So it captures
about half; the merged pair needs an algebraic structure lemma (the analogue of R154 for M_{p_k} + N M_q = E_kk with two
rank <= 2 matrices), not only pattern rules.
Exceptional deletions (r760_exc.py): in 826 further hard cases (r760_e.txt, r760_f.txt) the deletable group was always
among {q} u {p_k : k in K}.

## Round 761: Lemma K codimension one, |K| = 1: what the restricted image can and cannot do

Image-level deletion lemma (elementary). In the normal form (I, B, C).T has slices E_ll (l != k), X = M_{p_k},
Y = M_q with X + N Y = E_kk. If Q(<r-1> + e_k (x) X) = r then q is deletable (compose the restriction of this
r x r x r tensor with (A restricted to the groups other than q, B, C)); likewise for Y and p_k. Special cases: if X has no
nonzero off-diagonal entry outside row and column k and X[k,k] != 0, shears from coordinate k clear row and column k
and mixing A with the slices E_ll clears the remaining diagonal (extended pivot).
[Auditor note, 2026-12-12, run 178: ERROR in the 'special cases' sentence (the lemma itself, 'Q(<r-1> + e_k (x) X) = r implies q deletable', is correct). The shears that clear row and column k of X fill the positions (m, m') with -X[m,k] X[k,m'] / X[k,k], so the result is diagonal only if X[m,k] X[k,m'] = 0 for all m != m' outside k. Counterexample (r = 3, k = 0, every field): X = E_00 + E_02 + E_10 vanishes outside row and column k, X[k,k] = 1, rank X = rank(E_kk - X) = 2, but the tensor with slices E_11, E_22, X is not equivalent to <3> (over F2: complete search over GL_3 x GL_3). With the extra condition the statement is true, and for X[k,k] != 0 the condition is also necessary. The same error is in the description of the 'pivot trick' and 'extended pivot' in F094; the counts given there are counts of the hypothesis, not of verified deletions. No later result uses the pivot. See the Auditor revision of run 178 (second item) at the end of the file.]
F094: on F2 data this explains only about 40% of the hard |K| = 1 cases (495 of 1245, 463 of 1181); the rest need
B, C changed beyond the image. Conclusion: Lemma K is not a statement about the restricted tensor alone; the structure
lemma must be formulated on the group tensors (cells, value vectors and their sharing), as Lemma F was.

Spurious pattern solutions of the codimension-one system (experiments/s22/r761_show.py). Example: support
{(0,1,3), (0,2,0), (1,0,0), (1,1,2), (2,0,1), (2,3,2), (3,3,3), (3,2,1)}, q = 0, p_k = 2, k = 1. In the pattern solution
the merged pair has two cells with b-support {0,1}, c-support {1,2} and two with b {2}, c {0}; the first two must
produce E_11 on the block rows {0,1} x columns {1,2}. Algebraically this is impossible: two rank-one terms with
independent b's and independent c's sum to a rank-2 matrix, and if the b's (or c's) are parallel the sum has column
(row) space spanned by a vector of full support {0,1} ({1,2}), not e_1. So the pattern system lacks the two-cell rule
of R154 applied inside the merged pair (and more generally Sylvester: for the 4 cells, rank of the b-vectors plus rank
of the c-vectors is at most 5).
Plan: a CEGAR loop for codimension one: solve the pattern system, check the merged-pair subsystem (and each single group)
for algebraic feasibility exactly (Groebner basis over Q, plus small primes), block infeasible local patterns, repeat;
aim to show unsatisfiability on all tight d = 4 supports with nu_ind = 2.

## Round 762: CEGAR for codimension one (|K| = 1), first runs

experiments/s22/r762_cegar.py: for each tight d = 4 support with nu_ind = 2 and each (q, k, index bijection), solve the
codimension-one pattern system of r760_pat1.py; for each solution, decide whether the merged pair (p_k, q) admits vectors
with exactly that zero/nonzero pattern and M_{p_k} + N M_q = s E_kk (N, s nonzero), by a Groebner basis over Q (nonzero
coordinates enforced by inverse variables), and, when infeasible over Q, also over GF(2), GF(3), GF(5), GF(7); block
locally infeasible patterns and repeat (cap 60 iterations per system).
Results so far (short runs): the support of round 761 (r761_show.py example) and the next supports all end with every
system unsatisfiable; e.g. in one support five systems needed refinement (8 blocked local patterns each) and all became
unsatisfiable; no locally feasible pattern was found in any refined system; in two parallel 10-minute runs one further
support was fully certified (192 cached local verdicts). Field coverage of a certificate: characteristic 0 and 2, 3, 5,
7 (a Groebner basis over Q equal to {1} also excludes all but finitely many further characteristics; the exceptional
primes are not yet controlled).
Bottleneck: each Groebner call takes about 3 s (up to 24 coordinates plus inverses). Next: normalize the torus action
(scale one nonzero coordinate of each value vector to 1 where the scaling can be compensated within the pair),
precompute verdicts for all local patterns up to symmetry once (the merged pair has 4 cells and r = 3, so the number of
local pattern classes is finite and moderate), then run the CEGAR loop with table lookups only. Also needed for a full
d = 4 statement: |K| >= 2 (q enters several merged pairs; the local check must treat q together with all p_l, l in K).

## Round 763: codimension-one CEGAR, |K| = 1 settled on all sampled d = 4 supports

Speed-up (experiments/s22/r763_cegar.py): local verdicts only over Q during the search, canonical keys up to swapping
the two cells inside each group, prime checks deferred. Run r763_a.txt (one worker, 1440 s): 534583 sampled supports,
6912 distinct tight connected d = 4 supports with nu_ind = 2; for every one, every choice of (q, k, index bijection)
of the |K| = 1 normal form ends unsatisfiable after refinement; no locally feasible pattern and no cap or timeout.
Only 72 local pattern classes of the merged pair had to be blocked (r763_cache_61.pkl); all 72 are infeasible over Q
and over GF(2), GF(3), GF(5), GF(7) (r763_primes.py, r763_d.txt). Consequence (computer-assisted, PENDING AUDIT): on
these 6912 supports no rank-3 restriction to <3> has a codimension-one normal form with |K| = 1 over fields of
characteristic 0, 2, 3, 5 or 7 (for other characteristics a Groebner basis {1} over Q excludes all but finitely many
primes; the exceptional primes are not controlled yet).
|K| >= 2 (experiments/s22/r763_kgen.py, all nonempty K, q's cells shared by the merged pairs): much harder; in a
250-second test 2 supports gave a refinement cap (60 iterations) and a Groebner timeout (20 s), no feasible pattern.
Next: (1) enumerate all d = 4 tight connected supports with nu_ind = 2 exhaustively (orbit enumeration as in the d = 6
census) instead of sampling; (2) for |K| >= 2 precompute local verdicts for q together with the p_l (l in K) by
decomposing: each equation M_{p_l} + N_l M_q = E_ll involves q and one p_l, so first block per-pair patterns with the
|K| = 1 table (each pair (p_l, q) must satisfy the single-pair condition up to replacing E_ll), then add joint checks;
(3) control all characteristics by extracting the denominators of a Q-certificate (or computing over Z).

## Round 764: |K| >= 2 and infeasibility cores

r764_kgen.py first checks each merged pair (p_l, q), l in K, against the single-pair condition M_{p_l} + N_l M_q = s_l E_ll
(an equation involving only these two groups), and blocks infeasible pair patterns before any joint check.
Infeasibility cores (experiments/s22/r764_core.py): greedily relax literals of an infeasible exact pattern (24 zero/
nonzero literals for the 4 cells' b- and c-vectors at r = 3) while the Groebner basis over Q stays {1}. Example (the
round 761 pair): a core of 6 literals out of 24 (c-vectors of the two cells with c-values 2 and 0 vanish at coordinates
1, 2; b-value 1 nonzero at 0; c-value 3 nonzero at 2), i.e. a clause excluding 2^18 patterns at once. In the runs the
cores had size 6 or 7. Cost: about 40-70 s per core.
Status: the |K| >= 2 systems still stall (two 10-minute runs did not finish the first |K| = 2 system of their first
support), so no |K| >= 2 certificate yet. Next: derive human-readable local rules from the cores (the analogue of the
two-cell group lemma R154 for a merged pair) and encode them directly as clauses, removing Groebner calls from the loop.

## Round 765: speed experiments for the merged-pair checks

- Rabinowitsch with a single variable (prod of nonzero coordinates times T = 1) instead of one inverse per coordinate:
  0.03 s versus 0.3 s for the exact check of the round 761 pair (experiments/s22/r765_speed.py).
- Cores (r765_core.py): cost is dominated by relaxed trials that hit the Groebner time limit; with a 1-second trial limit
  cores have 6 to 15 literals (one fell back to the full 24), about 1 minute per |K| = 1 system that needs refinement.
- Fixed a signal-handler clash between the core module and the search script (each Groebner call now installs its own
  SIGALRM handler); the round 764 runs were not affected (no search-level timeout occurred there).
- |K| >= 2 systems still do not finish within 7 minutes (r765_a.txt, r765_b.txt). The Groebner-in-the-loop approach is
  not viable for |K| >= 2; the next step must be explicit rules (mathematical structure lemma for a merged pair) or a
  different formulation.

## Round 766: the Sylvester rule for a merged pair (R174) settles |K| = 1 on sampled d = 4, 5 supports, every field

Lemma (Sylvester rule). Let p, q be two-cell groups with M_p + N M_q = s E_kk (N, s nonzero, any field, any r). Write
the four terms as B W C^T with B = [b_1 .. b_4] (r x 4), C likewise, W = diag(1, 1, N, N) invertible. Sylvester's
inequality gives 1 = rank(B W C^T) >= rank B + rank C - 4, so rank B <= 2 or rank C <= 2. The column space of s E_kk is
<e_k> and lies in the column space of B, so if rank B <= 2 then all b_i lie in a plane <e_k, w>, hence their
projections away from coordinate k are all multiples of one vector: the b-vectors with some nonzero coordinate outside
k have the same support outside k. Dually for C. (Pattern rule: one of the two sides has equal supports outside k.)

Test (experiments/s22/r766_rule.py; all q, K, index bijections; R154 cases for the single groups, carrier and
never-exactly-one rules for the merged pairs, plus the Sylvester rule): on 4216 sampled tight connected d = 4 supports
with nu_ind = 2 (r766_a.txt) no |K| = 1 normal form is pattern-satisfiable; without the Sylvester rule (r766_b.txt)
|K| = 1 remains satisfiable on 2596 of 5216. At d = 5 (r766_d.txt, 522 supports with nu_ind = 3, rule plus the
two-pair virtual rule below) no |K| = 1 normal form is satisfiable either. Since every rule is valid over every field,
this certifies the |K| = 1 case on these supports over every field (replacing the round 763 CEGAR result, which covered
characteristics 0, 2, 3, 5, 7 only).
|K| >= 2: still satisfiable on all sampled d = 4 supports, also with the added "virtual pair" rules (for l, m in K,
N_m M_{p_l} - N_l M_{p_m} is diagonal with support {l, m}: carriers at (l,l), (m,m), never exactly one elsewhere;
r766_rule2.py, r766_c.txt: 3942 of 3942 supports still satisfiable for |K| in {2, 3}); at d = 5 |K| = 2 becomes
unsatisfiable on 71 of 522. Missing for |K| >= 2: the fact that q's matrix is shared by all pairs (e.g. if two pairs both
use the b-side, q's b-vectors span the intersection of the two planes <e_l, w_l> and <e_m, w_m>).

## Round 767: |K| = 2 obstructions are local to the circuit

Rank rules from the circuit. For any coefficients alpha on K, sum over l of alpha_l M_{p_l} + (sum alpha_l N_l) M_q =
sum alpha_l s_l E_ll, so Sylvester applies to every weighted subfamily: alpha = e_l gives R174 for the pair (p_l, q);
alpha with sum alpha_l N_l = 0 (|K| = 2) gives a 4-cell family (p_l, p_m) whose weighted sum is diagonal of rank 2 on
{l, m}, hence rank B + rank C <= 6 and <e_l, e_m> lies in both column spaces; for r = 3 these add nothing beyond the
pattern rules of F095.
Exact test (experiments/s22/r767_circ.py; 12 sampled tight d = 4 supports with nu_ind = 2, one |K| = 2 pattern solution
each from the rule set of r766_rule3.py; Groebner over Q with a single Rabinowitsch variable, 30 s limit): the circuit
subsystem alone (equations of slices l, m from the groups q, p_l, p_m with the solution's zero pattern) is infeasible in
10 of 12 cases (2 timeouts); the full system is infeasible in 5 and timed out in 7. So the |K| = 2 obstruction is
already present in the three circuit groups, as the |K| = 1 obstruction was in the merged pair (R174). Next: classify the
circuit by the low-rank sides of its two pairs (bb, bc, cb, cc) and the rank of q's vectors, derive the analogue of the
Sylvester rule for each case (expected: forced single-coordinate vectors, as in R154), and encode it.

Round 767, correction: the F2 side statistics (experiments/s22/r767_k2data.py, r767_a.txt) show merged pairs where
neither the b- nor the c-vectors are parallel outside l, impossible under the target s E_ll; tracing this back showed
that the normal form A = [I | N] of round 759 is not WLOG (see F096). Correct normal form: M_p + N_p M_q = D_p,
D_p independent diagonal matrices (p in R), so codimension-one Lemma K is "Lemma F with one extra group q added to the
circuit groups". The |K| = 1 results of rounds 763 and 766 are withdrawn as proofs.

## Round 768: corrected codimension-one setting

Sanity check of F096 on F2 hard codimension-one restrictions (experiments/s22/r768_check.py, r768_a.txt, r768_b.txt):
D_p = M_p + N_p M_q is diagonal and the D_p are independent in all 1070 + 1153 cases, and all D_p are single units
only in 315 + 65 and 328 + 74 + 4 of them (about a third): the old normal form covered only that special case.
Corrected pattern system (experiments/s22/r768_sys.py): Lemma F's rules for groups outside the circuit K, for circuit
groups the 4 cells of p and q summing to a diagonal D_p (never exactly one nonzero term off the diagonal, carrier at the
SDR index), SDR over R; all q and all K (including K empty, i.e. q deleted). On 4925 + 4947 sampled tight connected
d = 4 supports with nu_ind = 2 (r768_c.txt, r768_d.txt): K empty is never satisfiable (as Lemma F requires: a full
restriction of Z - G_q would give an induced matching of size 3), |K| = 1 is satisfiable on about half (2460 and 2473),
|K| = 2, 3 on all. So the corrected setting is "Lemma F with one extra group q whose two cells are added, with weights
N_p, to every circuit group p"; the pattern rules see almost nothing of the extra structure.
Next: transfer R172's proof (shielding, owner structure) to this setting: q's two cells are shared by all circuit
groups; a circuit group has 4 cells, but two of them (q's) are common to all, which is much more rigid than a 4-cell
group. Look for the analogue of the two-cell group lemma: for each circuit group p, D_p = M_p + N_p M_q with D_p
diagonal; subtracting two such equations, (D_p / N_p) - (D_p' / N_p') = M_p / N_p - M_p' / N_p' eliminates q.

Adding the Sylvester rule for circuit groups whose D_p is supported on the SDR index only (r768_sys2.py) changes
nothing: |K| = 1 stays satisfiable on 1904 of 3753 and 1861 of 3722 sampled supports (r768_e.txt, r768_f.txt); the
solver uses D_p with two-element support, where Sylvester is void at r = 3.

Reformulation of the |K| = 1 case (codimension one). With circuit {p, q}, the groups of R give a FULL restriction of
the support Z' in which p and q are merged into one 4-cell group G (target D_p diagonal), and Q(Z) >= Q(Z') = r. An
induced matching of Z of size r may use a cell of p or of q for G, and inducedness in Z ignores the other part of G
(its a-value is unused). So |K| = 1 needs "Lemma F with merged groups and relaxed inducedness": a full restriction of a
tight support whose groups are unions of at most two original two-cell groups yields an induced matching of the original
support using one cell per merged group. (F093 shows plain Lemma F fails for such 4-cell groups, so the relaxation is
essential.) For |K| >= 2, q's cells belong to several merged groups with different weights N_p.
Plan: adapt R172's machinery (structure lemma, shielding, owners) to merged groups: classify a merged group by the
cases of D_p (support size 1 or 2 by SDR and independence) and the two original pairs inside it.

F2 data on the merged group G = p u q in the |K| = 1 case (experiments/s22/r768_merge.py, r768_g.txt, r768_h.txt;
768 and 764 hard cases): |supp D_p| = 1 in 536 and 542, 2 in 215 and 208, 3 in 17 and 14 (so a merged group can carry
three indices, unlike a two-cell group); each index of supp D_p is carried (b[i] c[i] != 0) by exactly one of the four
cells except in 23 and 23 cases; carriers come from p or from q. Next: structure lemma for a merged group with diagonal
target (support size 1 to 3), then the relaxed-inducedness version of Lemma F.

## Auditor revision (second AI audit, run 57, 2026-12-06): lines 1 to 140 (R092, R093, round 524)

No statement is changed. Three notes (MINOR) on the first part of this file.

1. (Characteristic-free Lemma.) Conventions used by the proof, implicit in the statement: the l_i are homogeneous
   linear forms; the Gale order compares monomials of the same degree (as multisets of indices, sorted), and the
   support elements b may be non-multilinear. Since the substitution phi is homogeneous of degree 0, only support
   elements of degree |a| can contribute to the coefficient of X^a, so f need not be homogeneous. The step "then
   after sorting b_i <= a_i" is the standard fact that a bijection between two multisets which does not decrease any
   element gives componentwise domination of the sorted sequences.
2. (Round 524, padding.) The formulas of this paragraph are 0-based: vertices j in {0, ..., n - 1}, sets
   i in {0, ..., m - 1}, copies c_t(j) = tn + j in {0, ..., kn - 1}, fresh block of i = {B + p(m - 1 - i) + j : j < p}
   with B = kn (this is also the convention of r524_audit.py). With the 1-based convention of the R093 construction
   above (S_i in [n], copies tn + j up to kn) the index B = kn would be both the copy c_{k-1}(n) and a fresh index of
   the last set; use B = kn + 1 there.
3. (Theorem R092, dependence on arXiv:2607.02241.) The proof quotes the constructions of Lemmas 9 and 10 of that
   paper. The audit could not read the paper; it checked the constructions as they are described in the self-audit
   of round 521 (Lemma 9: S_i u {q + 1 - i} with the sets listed lexicographically; Lemma 10: (u, v, q + 1 - v,
   q + 1 - u)), for which antichain, hs = original value and the upper bounds are proved in this file. Read that
   way the NP-hardness proof is self-contained (source problems: vertex cover for d = 3 and for the twin
   construction, hitting set with sets of size d - 1 >= 3 otherwise).

Verdict for lines 1 to 80 (Lemma, R092, R093, round 524): second AI audit: no gap found. Not PROVEN.

## Auditor revision (second AI audit, run 163, 2026-12-11): lines 233 to 336 (rounds 541 to 550: R095 to R098)

No theorem is changed. One sentence is false as written (E1), three MINOR points, two sharpenings. Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 163), audits/scripts/audit_slice_strength_fq_r541_550.py.

E1. (Round 542, first item; ERROR in the summary of the labelling lemma, no consequence.) The hypothesis "no two
   edges with private vertices share both other vertices" is too weak: it must also exclude an edge with a private
   vertex that shares its two other vertices with an M-edge. Counterexample: parts {p, t}, {u, u'}, {v, v'}; edges
   {p, u, v} (p private), {t, u, v} (the matching M), {t, u', v'} (u', v' private): equal sums force
   label(p) = label(t). Read the hypothesis as in papers/partition_rank_hardness.tex, Lemma "constant-sum labelling":
   no edge with a private vertex shares all of its other vertices with another edge. The gadget satisfies it (two
   distinct edges share at most one vertex), see M3.
M1. (Round 545, Claim in the proof of R096.) The Claim is a disjunction: s1 in P_1, or s2 in P_2, or (s1, s2) in E,
   or s3 in P_3, or s4 in P_4. In "V_1 (x) F + F (x) V_2" the letter F stands for the whole coordinate space F^n.
M2. (Round 548, second sharpness item.) "Injectivity is equivalent to Z itself being an antichain; so R097 reads: Z
   antichain and pi(Z) antichain" holds for d = 4 only. For d = 5 the support
   {(0,0,1,0,1), (0,0,1,1,0), (1,2,0,0,1), (1,2,0,1,0)} is an antichain with antichain 3-projection, and the tensor
   (e_001 + e_120) (x) (e_01 + e_10) has partition rank 1 and slice cover 2. The statement of R097 (injective
   antichain 3-projection) is the correct one for all d.
M3. (Rounds 541, 542, gadget.) The two literals of a 2-clause must belong to different variables of phi; for copy
   cycles this requires every variable of psi to occur at least twice (a cycle of length one gives (Z_1 or not Z_1),
   and its clause edge can share two nodes with a local edge, which is incompatible with any injective constant-sum
   labelling). True for E3-SAT with exactly five occurrences per variable, the source problem of R095.
N3. (Round 541, gap lemma; sharpening.) VC(G_phi) = 9n + minUnsat(phi) exactly: in an inconsistent gadget read the
   value of the variable from the majority polarity of its (at most three) used literal nodes in the cover; then at
   most one used node of that gadget in the cover is a false literal, and ex_k >= 1. So minUnsat <= sum ex_k, and the
   factor of R095 (and of R098 and the later results that quote the R095 gadget) can be taken as 1 + eps/(27 B)
   instead of 1 + eps/(81 B). The stated factor remains correct.
N4. (Round 549, degeneration lemma; sharpening.) The inequality sr_F(f) <= str_F(f) holds over every field F itself
   (also finite, also F_2), without the algebraic closure and without limits. With W = {L_i = 0}, put
   A = {w_X : w in W}, B = {w_Y : w in W, w_X = 0}, C = W cap Z. For a = w_X (w = a + y + z in W), b (w' = b + z' in
   W) and c in C, f vanishes at w + s w' + t c for s, t in {0, 1}, i.e. G(s, t) = f(a, y + s b, z + s z' + t c) = 0;
   G(s, 1) - G(s, 0) = f(a, y + s b, c), and its difference between s = 1 and s = 0 is f(a, b, c) = 0. Since
   codim A + codim B + codim C = codim W <= r, bases adapted to A, B, C give a slice decomposition over F with at
   most r terms. Hence str_F(f) = sr_F(f) for every trilinear form over every field (as stated without proof by
   Adiprasito-Kazhdan-Ziegler, see round 550). Tested over F_2 on 300 subspaces.

Verdict for lines 233 to 336: second AI audit: no gap found (R095 conditional on the quoted gap theorem of Feige and
on the Sawin-Tao lemma; SAT data not re-run). Not PROVEN.

## Auditor revision (second AI audit, run 163, 2026-12-11): lines 337 to 402 (rounds 551 to 560: R099 to R102)

No statement is changed; no gap found (R100 to R102 conditional on the quoted vertex-cover hardness theorems, which
the auditor did not read). Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (second pass of run 163).

N5. (Round 552, R099; sharpening.) As in N4 above, the inequality holds over F itself: S_{d-1,1}(f) >= sr_F(f) for
   every field F. With W = {L_i = 0} and A_j = {w_j : w in W, w_1 = ... = w_{j-1} = 0}, choose for a_j in A_j a vector
   w^(j) in W with zero components in the groups before j and j-th component a_j. The function
   s -> f(sum_j s_j w^(j)) vanishes on {0,1}^d, and the coefficient of s_1 ... s_d in its multilinear reduction is
   f(a_1, ..., a_d) (a monomial s_{j_1} ... s_{j_d} with j_i <= i contains all d variables only if j_i = i). So f
   vanishes on A_1 x ... x A_d, and sum codim A_j = codim W <= r.
M4. (Round 556 (2), K_4 components.) Removing the K_4 components (cover number 3 each) keeps the gap: if
   VC >= alpha c with alpha >= 1, then VC - 3k >= alpha (c - 3k).

## Auditor revision (second AI audit, run 164, 2026-12-11): lines 403 to 497 (rounds 561 to 572: R103 to R106)

Original text is kept; two annotations were appended to the Corollary of R104 (round 568) and to the statement of
R105 (round 569). Details and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 164),
audits/scripts/audit_slice_strength_fq_r561_572.py.

G1. (GAP, repaired. Round 568 Corollary and round 569, R105: the case c < 4/3 under UGC.) Both proofs take a
   bounded-degree instance to get n12 = O(VC(G)). The UG source quoted in round 556 (vertex cover on k-partite
   graphs with the partition given, arXiv:1612.00156, Sections 3.5 and 3.6) is quoted without a degree bound, so
   n12 = O(VC) is not available for it as written. Repair, with no degree hypothesis at all: apply the
   Nemhauser-Trotter preprocessing first. In polynomial time (a maximum matching of the bipartite double cover gives
   a half-integral optimum x of the vertex cover LP) one finds V = V_0 + V_1 + V_half (x = 0, 1, 1/2) with
       VC(G) = |V_1| + VC(H),   VC(H) >= |V(H)| / 2,   H = G[V_half]
   (Nemhauser and Trotter 1975; the second inequality holds because the all-1/2 vector is an optimal LP solution
   of H). H is an induced subgraph, so the given 3-colouring (and any degree bound) restricts to H. The gap
   survives: if VC(G) <= a then VC(H) <= a' := a - |V_1|, and if VC(G) >= alpha a with alpha >= 1 then
   VC(H) >= alpha a - |V_1| >= alpha a' (if a' < 0 the instance is decided). So all vertex-cover sources of
   R100 may be assumed to satisfy |V| <= 2 VC(G). Then R104 gives
       (1 - 2 log_q 2) VC(G) <= AR_q(T_G) <= (1 + 2 log_q(q/(q-1))) VC(G),
   so the Corollary of R104 holds for c < 100/99 (NP) and c < 4/3 (UGC) with q0 depending on c only, and R105 holds
   for these two constants with m = m(c, q) (relative error at most 2 / (m log_2 q)). Test T4 (283 graphs).

G2. (OPEN GAP as stated. Round 568 Corollary, round 569 R105, registry rows R104 and R105: the clause
   'c < 1.36 via bounded-degree Dinur-Safra' for 3-tensors.) R104 is a statement about the R100 tensors, which need
   a graph with a proper 3-colouring given in the input. The bounded-degree instances behind 1.36 (round 559,
   arXiv:1502.03316 Corollary 15) come only with a greedy (D + 1)-colouring; that is why R102 is stated for order
   d >= D(eps) + 1 and not for order 3 (round 558: 'Beyond 100/99 one needs NP-hardness of vertex cover on graphs
   of bounded chromatic number with a given colouring'). Double subdivision of the edges makes a graph 3-colourable
   but adds |E| to the cover number and does not keep the factor. So NP-hardness of analytic rank of 3-TENSORS
   within every c < 1.36 is not proved by rounds 568, 569. What is missing: NP-hardness of vertex cover within
   1.36 - eps on 3-colourable graphs with the colouring given. papers/partition_rank_hardness.tex (Theorems R104,
   R105 there) states only 100/99 and 4/3, which is the supported form. The order-d replacement is N6.

N6. (Auditor note, new text, not itself audited by anyone else: analytic rank of the order-d graph tensors of
   rounds 557 and 571.) Setting and notation of round 571 over F_q, q >= 3; AR_q(T) = N - log_q |Z(F_q)|, N the
   number of coordinates in groups 1..d-1 (the bias of a d-linear form is the probability that
   T(x_1, .., x_{d-1}, .) = 0). Claim:
       VC(G) - N log_q 2 <= AR_q(T_G) <= VC(G) + N log_q(q/(q-1)) + VC(G) log_q 2.
   Proof. For an exact zero set S that is admissible (every edge avoiding V_d is hit by S, and no |L(w)| = 1) the
   piece has exactly
       (q-1)^{N - |S| - sum_w |L(w)|} prod_{w : |L(w)| >= 2} a_{|L(w)|},   a_k = ((q-1)^k + (-1)^k (q-1)) / q
   points: pick one private coordinate p_e of every surviving edge e at V_d; for fixed nonzero values of the other
   coordinates p_e -> m_e is a bijection of F_q^* and different edges have different p_e, and a_k is the number of
   k-tuples of nonzero elements with sum zero. For k >= 2, a_k <= (q-1)^{k-1}, so every piece has at most
   (q-1)^{N - |S| - #{w : |L(w)| >= 2}} <= q^{N - VC(G)} points (lower bound of round 571), and there are at most
   2^N pieces. For q >= 3 and k >= 2, a_k >= (q-1)^k / (2q), so the piece of the upper bound of round 571
   (|S| + #{w} = VC(G)) has at least (1 - 1/q)^N q^{N - VC(G)} 2^{-VC(G)} points. QED. (Over F_2 one has a_k = 0
   for odd k; use restriction of scalars from F_{2^m}, m >= 2, as in round 569; the trace lemma is the same for
   d-linear forms.) With maximum degree D and |V| <= 2 VC(G) (G1): N <= |V| + (d-2)|E| <= (2 + (d-2) D) VC(G), so
   AR_q(T_G) = VC(G)(1 +- O(d D / log q)). Consequence, conditional on the quoted Corollary 15 as R102 is: for
   every c < 1.36 there is d0(c) such that for every d >= d0 and every fixed finite field F_q, approximating the
   analytic rank of order-d tensors over F_q within c is NP-hard. The piece formula is tested against brute-force
   counts for d = 3, 4 and q = 2, 3 (test T1).

M5. (Round 568 Corollary.) 'q0(c)' as written depends on the degree bound as well; after G1 it depends on c only.
M6. (Round 571, upper bound.) The case of a cover vertex w in V_d with no surviving edge does not occur for a
   minimum cover (C minus w would be a cover); in general the piece has codimension at most |C|.
M7. (Round 565b.) The formula GR = min_j (codim{x : rank <= j} + j) is equivalent to the form with rank = j.

Checked with no finding: R103 (round 567; the proof is characteristic-free and every stratum is nonempty), the
stratum formula and the two bounds of R104, the audit items of round 570, the restriction-of-scalars lemma of
round 569, R106 (round 571, both bounds), the matching bound of round 572 (the triangle tensor is the W tensor).
Rounds 561 to 566 are notes and conjectures (C563 open; C565 is refuted later, round 576); their examples were
checked by hand. Not re-run: experiments/s22/r561 to r572 scripts (SAT and Groebner tools), the cited theorems of
Kopparty-Moshkovitz-Zuiddam and the vertex-cover hardness sources (quoted, not read).

Verdict for lines 403 to 497: R103, R106: second AI audit: no gap found (hardness corollaries conditional on the
quoted vertex-cover theorems). R104 (the two bounds): no gap found. R104 Corollary and R105: second AI audit: gap
repaired for 100/99 and 4/3 (G1); OPEN GAP for the 1.36 clause at order 3 (G2). Not PROVEN.

## Auditor revision (second AI audit, run 164, 2026-12-11, second item): lines 498 to 538 (rounds 573 to 579: R107, F038, R108, R109)

Original text is kept; one annotation was appended to the upper-bound step of R107 (round 575). Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (second pass of run 164), audits/scripts/audit_slice_strength_fq_r573_579.py.

G3. (GAP in one step, repaired; the statements of R107 and R109 are unchanged. Round 575 upper bound, reused in
   round 578.) The recipe 'S = the x- and y-vertices of a minimum cover; for each z-vertex c of the cover with
   |L(c)| = 1 put a coordinate of the surviving edge into S instead' does not always give a nonempty piece: the
   new zero coordinate can kill an edge at another z-vertex c' and bring |L(c')| from 2 down to 1. Example (in the
   class of R107): edges (x1, y1, c), (x1, p, c'), (x2, p', c'), (q, y1, c''), (q', y2, c'') with p, p', q, q'
   private; VC = 3 and {c, c', c''} is a minimum cover; S = empty has |L(c)| = 1, and after putting x1 (resp. y1)
   into S one gets |L(c')| = 1 (resp. |L(c'')| = 1), an empty piece. (Test T1b.)
   Repair. Start with S = the x- and y-vertices of a minimum cover C and repeat: while some z-vertex c has
   |L(c)| = 1, put a coordinate of its surviving edge into S (a private one if the edge has one; then no other
   edge is affected). Since S only grows, L(c) only shrinks. A z-vertex outside C has L(c) empty from the start
   (all its edges are covered by x- or y-vertices of C), so every treated c lies in C; a treated c has L(c) empty
   afterwards, so it is treated once and is not among the c with |L(c)| >= 2 at the end. The loop stops with
   |L(c)| != 1 for all c, so the piece is nonempty (round 575), of codimension
       |C cap (X + Y)| + #treated + #{c : |L(c)| >= 2} <= |C cap (X + Y)| + |C cap Z| = VC(H).
   The swap of private vertices out of the cover is not needed for this argument. The same repair serves R109
   and, with 'private coordinate of that edge' as the choice, it is what round 571 already does for R106.

M8. (Round 575, lower bound.) 'one non-private vertex of its edge' has no meaning for a fully private edge; take
   any vertex of the edge (round 576 mentions the case). The parenthesis 'which is non-private since ...' is not
   needed: a surviving edge puts its z-vertex into C whether private or not, and |L(c)| != 1 on a nonempty piece
   gives |C| <= |S| + #{c : |L(c)| >= 2}.
M9. (Round 579.) Rank 6 of the exponent matrix makes EVERY nonzero coefficient vector on the plane a + b + c = 2
   torus-equivalent to all ones over an algebraically closed field, not only generic ones; so GR = 3 for all
   nonzero coefficients there.

Checked with no finding: the piece analysis of R107 (existence of a private coordinate when |L(c)| >= 2; the
conditions 'other terms have nonzero sum' are nonzero polynomials not involving the solved coordinates, so they
hold on a dense open set of the stratum torus), the lower bound, round 576 audit list, F038 (Z = pairs of parallel
vectors, |Z(F_p)| = p^4 + p^3 - p, GR = 2), the semicontinuity argument and R108 (round 577), R109 (round 578),
the valuation count of round 579 (|Z(F_p)| = 4p^3 - 3p^2). Not re-run: experiments/s22 scripts r573 to r579 (SAT,
point-count fits); the n = 4 gap supports of rounds 578, 579 were not examined. Quoted, not read: KMZ Lemma 5.5
and Theorem 3.2, Sawin-Tao.

Verdict for lines 498 to 538: R107, R109: second AI audit: gap repaired (G3, upper-bound step). F038, R108: second
AI audit: no gap found. Not PROVEN.

## Auditor revision (second AI audit, run 165, 2026-12-12): lines 539 to 633 (rounds 580 to 588: R110 to R114)

Original text is kept; six annotations were appended in place (lines 552, 567, 573, 598, 627, 631). Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 165), audits/scripts/audit_slice_strength_fq_r580_583.py,
audits/scripts/audit_slice_strength_fq_r584_588.py.

G1. (GAP in step (iii) of the proof of R114, already corrected by the author in a later round; statement unchanged.)
   The projection of supp T_H to parts {1, 2, D} is injective but not an antichain as soon as two hyperedges have
   the same vertices in parts 1 and 2 (cells (v1, v2, p), (v1, v2, p') are comparable for any orders), so R097
   does not apply. Valid replacement (author, later "Correction (proof of R114, prk part)"; rechecked here): a
   partition-rank-one term a(x_S) b(x_{S^c}) with D in S^c vanishes, as a function of x_D, wherever the form a
   vanishes; a is a nonzero multilinear form of positive degree in the variables x_1, ..., x_{D-1}, so over the
   algebraic closure its zero set is a hypersurface through 0. For prk(T) = r the set {T(x_1, ..., x_{D-1}, .) = 0}
   contains an intersection of r hypersurfaces through 0, hence has a component of codimension <= r: GR_D <= prk.
   Partition rank does not increase under field extension, so GR_D <= prk_F for every field F. With (i), (ii), (iv):
   VC(H) = GR_D <= prk <= sr = VC(H).

N1. (Round 580 (d): h*(path with 4 edges) = 3/2 exactly; the note only says "numerically".) With weights
   (a, b, c, d) on e1, ..., e4 the marginals are x: (a, b, c + d), y: (a + b, c, d), z: (a, b + c, d). The
   reversal e1 <-> e4, e2 <-> e3 exchanges the x- and y-marginals and fixes the z-marginal up to relabelling, so by
   concavity an optimum can be taken with a = d, b = c. Put t = 2a in [0, 1]: H_x = H_y = 1 + h(t)/2 and
   H_z = h(t) + t. For t <= 1/2, H_z <= h(1/2) + 1/2 = 3/2 (h(t) + t is increasing on [0, 2/3]); for t >= 1/2,
   H_x <= 3/2. At t = 1/2 all three equal 3/2. Hence Q~(T) = 2^{3/2} exactly (given Strassen's tight formula).

N2. (Round 583, F039.) The upper bound SR(T_G (x) T_G) <= VC(G) |E| used there: for a cover vertex c in part i and
   an edge e take the slice (c, e_i) of part i, where e_i is the coordinate of the cell of e in part i; these
   at most VC |E| slices cover supp(T_G) x supp(T_G).

N3. (Round 587.) The condition "nonzero root" can be relaxed: if p_3 = 0 the root lambda = 0 also gives <3>
   (X0 = 0, and the X'3 slice is Y'3 Z'3). No consequence (the round is a partial construction).

Verdict. R110, R111 (conditional on the quoted theorems of Strassen / Christandl-Vrana-Zuiddam, Tao-Sawin,
Kopparty-Moshkovitz-Zuiddam, not read by the auditor), R112, the lemma of round 583, R113 (the equivalence and
cases (a), (b) only; the target lemma (L) is refuted over F_2 by R138 if its SAT computation is right), round 586
(r = 3): second AI audit: no gap found. R114: second AI audit: gap repaired (by the author's later correction,
rechecked; conditional on the quoted hardness of vertex cover on k-partite hypergraphs). Not PROVEN.

## Auditor revision (second AI audit, run 166, 2026-12-12): lines 634 to 665 (rounds 589 to 591: F041, R115, R116, F042, R117)

Provenance: recurring audit session (an AI session of the same family as the author; this is not the independent
human review required for PROVEN). Original text kept; four annotations inserted in rounds 589 to 591. Details and
tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 166; script audits/scripts/audit_slice_strength_fq_r589_591.py.

G1 (GAP in the Corollary of R115, round 589; the two-sided bound of R115 itself is correct). The Corollary needs
VC(H) >= c N on the hard instances and offers three routes, none of which is a proof: "bounded degree after the
standard regularization" is not a property stated in the quoted sources; "VC >= N/k" is false (a star: all edges
through one vertex); padding with disjoint hyperedges lowers the hardness factor (the author's own caveat). The
registry row R115 is worded conditionally ("on hard families with VC(H)/N bounded below") and is correct as worded;
papers/partition_rank_hardness.tex does not state this Corollary. Replacements:

(a) Conditional transfer. Suppose the source theorem is a gap statement at linear scale: for constants 0 < a < b it
is NP-hard (UG-hard) to distinguish VC(H) <= a N from VC(H) >= b N on unweighted k-uniform k-partite H with N
vertices and the partition given. Then by R115, AR_q(T_H) <= (a + log_q(q/(q-1))) N in the first case and
AR_q(T_H) >= (b - log_q 2) N in the second, so for every c < b/a there is q_0(a, b, c) such that approximating AR_q
within c is hard for every fixed q >= q_0. No lower bound on VC/N for all instances is needed. Status of the
hypothesis: the auditor had the reduction of Sachdeva-Saket (arXiv:1105.4175, Section 4) looked up in this run; its
completeness and soundness are indeed fractions of the total weight (about 1/k and k/(2(k+1)) for (k+1)-partite
instances), but the instances are vertex-WEIGHTED. Weights are removed by replicating a vertex v into w(v) copies
(every edge replaced by all choices of copies): if a cover of the blow-up misses one copy of each vertex of an edge
then it misses an edge, so {u : all copies of u are in the cover} is a cover of H and VC(blow-up) = min weight of a
cover of H; k-partiteness is kept. This needs integer weights of polynomial size, which the auditor did not verify
in the source (nor the UG source at all). So (a) is: second AI audit: gap repaired conditionally on (i) gap form at
linear scale and (ii) polynomially bounded integer weights in the sources.

(b) Unconditional variant with growing field. For q >= 2^N the bound of R115 gives VC(H) - 1 <= AR_q(T_H) <= VC(H) + 1
(N log_q 2 <= 1; and N log_q(q/(q-1)) <= 1). Instances with VC <= 1/eps are solved by enumeration in time
N^{O(1/eps)}; on the others AR_q is within a factor 1 +- eps of VC. Hence: analytic rank of {0,1} D-tensors over
F_q, with q >= 2^N part of the input (for instance q = 2^s, s = N; the input is the {0,1} tensor and s, and AR_q
depends on q only), is NP-hard to approximate within k/2 - 1 + 1/(2k) - eps (k >= 4) and UG-hard within k/2 - eps,
with no hypothesis beyond the R114 sources. This is weaker than "every fixed q >= q_0" in the field and stronger in
that it is unconditional.

M1 (MINOR, Corollary of R116). The NP factor (k/2 - 1 + 1/(2k))/2 exceeds 1 already at k = 6 (25/24 at D = 7), not
only for k >= 7; "(> 1 for D >= 8)" in the registry row R116 is true but not sharp. No consequence.

N1 (auditor note, sharpening of R116; statement of R116 unchanged). psi(H) >= 2 nu(H) for every hypergraph, where
nu is the matching number: let S be a cover and M a matching. For e in M, either |e cap S| >= 2, contributing 2 to
|S|, or e cap S = {v}, and then v contributes 1 to |S| and 1 to #{v in S : some edge meets S only in v}; the
contributions of different edges of M are disjoint. Hence max(VC, 2 nu) <= psi <= 2 VC and
nu(H) <= str(f_H) <= VC(H) over every field. For k = 2 (bipartite graphs, Koenig) this gives str(f_H) = VC(H)
exactly, in agreement with R098. Confirmed on 400 random hypergraphs (88 of them with psi < 2 VC).

N2 (MINOR, proof of R117). "Upper semicontinuity of fibre dimension" gives closedness of
{(T, x) : dim_x of the fibre >= m} in the incidence variety; to descend to the base one uses that every fibre is a
cone in x (stable under scaling each x_i, resp. under scaling x), so every irreducible component of a fibre contains
x = 0 and the fibre dimension equals the local dimension at (T, 0); the set {T : GR_D(T) <= r} is then the preimage
of a closed set under the section T -> (T, 0). Same for f -> (f, 0). With this the proof is complete.

Checked without finding: F041 (the all-ones 2x2x2 example: rank one, VC = 2); the two-sided bound of R115 (exact
count sum over covers Z of (q-1)^{N-|Z|}); the singular-locus lemma; R116 (upper bound identity, stratification,
codimension |S| + c(S), disjointness of the z-equations, field independence); F042 examples (K_n: psi = n;
pendant edge at every vertex: psi = 2 VC and VC = number of original vertices); R117 inequalities
GR_D <= prk <= sr and the border versions; Corollary of R117 given R103, R106, R114 (as audited in runs 164, 165,
including the OPEN GAP for the 1.36 clause at order 3, which the wording "order 3: NP 100/99, UG 4/3" avoids).

Verdict. R115 (two-sided bound), R116, R117: second AI audit: no gap found (hardness corollaries conditional on the
quoted vertex-cover theorems). Corollary of R115 as written in round 589: second AI audit: gap repaired in the forms
(a) (conditional) and (b) (unconditional, q >= 2^N); the form "every fixed q >= q_0" without the hypotheses of (a)
stays an OPEN GAP. Not PROVEN.

## Auditor revision (second AI audit, run 166, 2026-12-12, second item): lines 666 to 716 (rounds 593 to 599: F043, C594, F044, permanent characterization, derivative bound, C597, R118, C598 / F045, reformulation of Q(T_H))

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). Original text kept; one annotation inserted in round 597 (cont.). Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, second pass of run 166; script audits/scripts/audit_slice_strength_fq_r593_599.py.

M1 (MINOR, round 597 cont.). "(k = 2 is C572)" is inaccurate: see the annotation. The k = 2 case of C597 is proved
(R118 (a); also directly from nu <= Q <= GR = VC and Koenig); C572 is about graphs on three parts.

N1 (auditor data for C594, no claim changed). Chow(f_T) = R(T) holds for ALL 255 nonzero 2 x 2 x 2 tensors over F_2
(formal polynomial identities; exhaustive, by a set of all 43680 products of three linear forms in six variables;
no SAT solver): 27 tensors of rank 1, 162 of rank 2, 66 of rank 3, Chow equal in every case.

N2 (auditor data for C597, no claim changed). By the exact reformulation of round 599, exhaustively over all
choices of the vectors u: Q_{F_2}(T_H) = 1 for all 80 supports H in [2]^3 with nu(H) = 1, and Q_{F_3}(T_P) = 1 for
the parity configuration P (in agreement with the z3 report of round 598).

Checked without finding: R/6 <= Chow <= R and the two "other sandwiches" of round 593; the permanent
characterization and the Glynn bound R/4 <= Chow in characteristic != 2 (round 596); the second-derivative bound
Chow(f_T) >= (n_1 + n_2 + n_3)/3 for concise T (round 597); R118 and its corollary (a); the counterexample to C598 in
characteristic != 2 (the support of F[Z/2] is pairwise intersecting, Q = 2 by the two idempotents; over F_2 the
algebra is local); the logic of the consequence chain; the reformulation of Q(T_H) (both directions).
Rounds 594, 595 and the data sentences are conjectures, assessments and SAT reports: read, not proofs, SAT runs not
repeated.

Verdict. R118 with corollary (a), the sandwiches and bounds of rounds 593, 596, 597, the refutation of C598 outside
characteristic 2 (F045) and the reformulation of round 599: second AI audit: no gap found. Not PROVEN.

## Auditor revision (second AI audit, run 167, 2026-12-12): lines 717 to 789 (rounds 600 to 610: R119, R120, R121, F046 to F048, the 8-edge example, the tools of round 609, R122)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). Original text kept; three annotations inserted (round 601 last sentence, round 602 (c), round 608).
Details and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 167; script
audits/scripts/audit_slice_strength_fq_r600_610.py.

G1 (GAP in a step, repaired; round 608, conclusion unchanged). Notation of round 608: A x0 = a e_i, C z4 = a' e_i,
A x1 = b e_j, C z5 = c e_j with a, a', b, c != 0 and i != j (this part of the original proof is correct: the images of
y_p2 and y_p5 are nonzero diagonal matrices of rank one, and they are not proportional because the four images are
linearly independent). Image of y2: N = a e_i u^T + b e_j v^T + c w e_j^T with u = C z_p1, v = C z_p3, w = A x_p6.
Row r of N for r not in {i, j} is c w_r e_j^T, and N is diagonal, so w_r = 0 and row r of N is zero. Hence N is a
diagonal matrix whose rows outside {i, j} vanish: N in span(E_ii, E_jj). (Row i gives a u + c w_i e_j in <e_i>, which
does not give u in <e_i>: in characteristic 2, u = e_i + e_j, w = e_i, v = e_j, a = b = c = 1 gives N = E_ii + E_jj.)
Image of y3: N' = b e_j v'^T + w' (a' e_i)^T + w'' (c e_j)^T with v' = C z_p4, w' = A x_p7, w'' = A x_p8. Row r of N'
for r not in {i, j} is a' w'_r e_i^T + c w''_r e_j^T, which is diagonal only if it is zero. Hence N' in
span(E_ii, E_jj). So the four images lie in a space of dimension 2, contradiction with their spanning all diagonal
4 x 4 matrices. Q(T_G) <= 3, and Q >= nu = 3.

G2 (GAP, repaired by a different proof; round 602 (c) and the last sentence of round 601, order >= 4). The proof of
the lower bound in (c) quotes Strassen's tight formula, which is a theorem for tensors of order 3; for k >= 3 the
tensor T_H has order k + 1 >= 4. The author withdrew the claim in round 942 (registry row R121) without annotating
this place. The claim is true for every k >= 1; proof that uses only R119:
Claim. Let H be a k-partite k-uniform hypergraph with at least one edge, h = max_P min_{f <= k} H(P_f) (P over
probability distributions on E(H), P_f the marginal on part f, entropy in bits). Then nu(H^{(x)n}) <= 2^{nh} for
every n and lim nu(H^{(x)n})^{1/n} = 2^h. Hence, by R119 / R121 (b), lim Q(T_H^{(x)n})^{1/n} = 2^h over every field.
Upper bound: the parenthesis of (c) (correct: for the uniform distribution on a matching M of H^{(x)n}, the part-f
projection is injective, so log|M| = H(X_f^1, ..., X_f^n) <= sum_j H(P^{(j)}_f) <= n H(P_f) for the average P of the
n coordinate distributions, by subadditivity and concavity).
Lower bound: let P have rational values with common denominator d and let d | n. Let T be the set of sequences in
E(H)^n of type P, and T_f the set of sequences of vertices of part f of type P_f. The part-f projection maps T onto
T_f, equivariantly for S_n, and S_n is transitive on T_f, so every fibre has the same size D_f = |T| / |T_f|. Let M
be a maximal matching of H^{(x)n} inside T. Every element of T has the same part-f projection as some element of M
for some f, so |T| <= |M| sum_f D_f <= |M| k |T| / min_f |T_f|, that is |M| >= min_f |T_f| / k. With
|T_f| >= (n + 1)^{-|V_f|} 2^{n H(P_f)}: nu(H^{(x)n}) >= 2^{n min_f H(P_f)} / (k (n + 1)^{|V|}). The sequence
nu(H^{(x)n}) is supermultiplicative (product of matchings), so the limit exists (Fekete) and is at least
2^{min_f H(P_f)} for every rational P, hence at least 2^h by continuity. QED.
Consequences: R121 (c) and the sentence 'Q~ lies between nu and tau' of round 601 hold at every order without
tightness (nu(H^{(x)n}) <= tau(H^{(x)n}) <= tau(H)^n gives the upper inequality). The claim is new auditor text and
has not been checked by anyone else. Small check: truncated Fano plane (4 edges on [2]^3): h = 1, nu(H) = 1,
nu(H x H) = 4 = 2^{2h}.

M1 (MINOR, round 600 Corollary 2). The sources were looked up (ECCC TR03-020, Hazan-Safra-Schwartz): the
O(k / ln k) bound and the factors 54/53 - eps, 30/29 - eps, 23/22 - eps are stated there for k-DM with k = 4, 5, 6,
as used. The '- eps' applies to all three factors and to the statement at order 5, 6, 7.

N1 (reading note, round 606). 'bijections sigma_1 of I2 u I3' are permutations of the set I2 u I3 (similarly
sigma_2, sigma_3); with this reading P(<q>) = 1 and the expansion are correct.

Checked without finding: R119 (expansion of Det, both corollaries; Q >= nu by the coordinate projection onto the
matching); R120 (Aharoni for k = 3, truncated projective planes for the ratio k - 1); R121 (a) (identical vanishing
of the composed polynomial also covers the F[[eps]] definition of border subrank) and (b) (product structure,
M_m (x) H = m disjoint copies, digit extraction with m > 2^n |E|^n); rounds 604, 605 (assessments; the facts used
are correct); F048 (identity and expansion); round 609 (2) and (3) (hyperplane restriction of <q> contains <q-1>;
Gallai-Edmonds count nu(G) = |A| + nu(G - A); ear count); R122.

Verdict. R119 with Corollaries 1 and 2 (conditional on the quoted hardness theorems), R120, R121 (a), (b), F048,
the lemma of round 609, R122: second AI audit: no gap found. Round 608 (Q = 3 for the 8-edge example over every
field): second AI audit: gap repaired (G1). R121 (c) at order >= 4: second AI audit: gap repaired (G2, new proof).
Not PROVEN.

## Auditor revision (second AI audit, run 167, 2026-12-12, second item): lines 790 to 826 (rounds 611 to 617: R123, definitions, R124, rounds 614, 615, R125)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). Original text kept; two annotations inserted (R123 statement, round 614). Details:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, second pass of run 167. No new script (hand audit).

M1 (MINOR, R123). The statement decides tightness over the algebraic closure, not over Q (annotation; registry
already says 'over C' since round 619). Example: the multiplication tensor of Q(i) over Q.

N1 (simplification, R123, no claim changed). The step 'integer weights exist' does not need the density of
cocharacters: if (X, Y, Z) in g_T has distinct eigenvalues in each factor, then in eigenbases the support Phi of T
satisfies u_1(a) + u_2(b) + u_3(c) = 0 on Phi for the complex eigenvalue labels u, which are injective on each part.
The solution space L of this system is defined over Q, and L (x) C lies in none of the hyperplanes
u_f(a) = u_f(a'); so neither does L, and R122 gives injective integer labels. Conversely integer labels give a
diagonal element of g_T with distinct eigenvalues. So 'tight over C iff g_T contains an element with three
squarefree characteristic polynomials' is elementary in characteristic 0, and the quoted characterization is only
needed as a cross-check. One-sidedness: a non-tight tensor is never accepted; for a tight one the product of the
three discriminants is a nonzero polynomial of degree at most n_1^2 + n_2^2 + n_3^2 on g_T (Schwartz-Zippel).

N2 (R124, reading notes). (i) Membership in NP: the three orders. (ii) Injectivity of the positions per part: the
free parameters are two positions per clause triple and one per intermediate group; every other position is an
affine form in them (K minus two positions), distinct groups of one part have distinct forms, so generic (for
instance fast-growing) values are injective. (iii) Two different triples share at most one group because clause
groups are fresh and each copy gadget has a fresh singleton; a pair of groups is linked by at most one gadget.

Checked without finding: R123 (linear algebra for g_T; automatic semisimplicity; RP); the definitions of round 612;
R124 (the three atomic facts: no common coordinate: incomparable iff orientations not all equal; one common
coordinate: iff the other two orientations are opposite; two common coordinates: always comparable; soundness;
completeness with position sums; k = 2); round 614 (certificates; the side fact, with the explicit instance of the
annotation); R125 (constants as quoted from Chlebik-Chlebikova, not looked up; split bound from the round 609 lemma
and R118 at k = 2). Round 615 and the data sentences are reports: read, not re-run.

Verdict. R123 (read over the algebraic closure), R124, R125 and the split bound: second AI audit: no gap found.
Not PROVEN.


## Auditor revision (second AI audit, run 168, 2026-12-12): lines 827 to 895 (rounds 618 to 626: F049, C620, F050, F051, R126, R127, R128, R129)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). Original text kept; five annotations inserted (rounds 623, 624, 625 twice, 626). Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 168; script audits/scripts/audit_slice_strength_fq_r618_626.py.

G1 (GAP, repaired by a different proof; round 625, R128 at order 4). The proof uses 'on tight supports (any order)
the asymptotic slice rank equals 2^{max_P min_f H(P_f)} (Sawin-Tao upper bound, Strassen lower bound)'. Strassen's
theorem is for order 3; the author withdrew the order-4 part of R128 in round 942 (registry row R128). The formula
is true at every order, with a proof that uses only the Sawin-Tao antichain theorem (any order and field, as quoted
in round 588) and counting:
Claim. Let T be a tensor of order k >= 2 over a field whose support Gamma (a k-partite k-uniform hypergraph on the
index sets V_1, ..., V_k) is tight in the given bases: injective maps alpha_f : V_f -> Z with
sum_f alpha_f(e_f) = K for every e in Gamma. Let h = max_P min_{f <= k} H(P_f), P over the probability
distributions on Gamma. Then sr(T^{(x)n}) = tau(Gamma^{(x)n}) for every n, and lim sr(T^{(x)n})^{1/n} = 2^h.
Proof. (i) Powers are tight: shift the alpha_f to be nonnegative, take M > max alpha, and put
alpha_f^{(n)}(v_1, ..., v_n) = sum_j M^{j-1} alpha_f(v_j); this is injective (base-M digits) and constant on
Gamma^{(x)n}. A tight support is an antichain for the orders induced by the labels (comparable cells with equal label
sums are equal). The support of T^{(x)n} is Gamma^{(x)n} (products of nonzero coefficients). Sawin-Tao gives
sr(T^{(x)n}) = tau(Gamma^{(x)n}).
(ii) Upper bound. Every edge of Gamma^{(x)n} (a sequence of n edges) has a type P, a distribution on Gamma with
denominators n; there are at most (n+1)^{|Gamma|} types. For each type P choose f(P) with H(P_{f(P)}) minimal and
put into the cover all sequences in V_{f(P)}^n of type P_{f(P)}: at most 2^{n H(P_f)} <= 2^{nh} vertices. An edge
of type P has part-f projection of type P_f, so this is a cover: tau(Gamma^{(x)n}) <= (n+1)^{|Gamma|} 2^{nh}.
(iii) Lower bound. tau >= nu, and nu(Gamma^{(x)n}) >= 2^{n min_f H(P_f)} / (k (n+1)^{|V|}) for every P with
denominators dividing n: this is the lower bound of G2 of the Auditor revision of run 167, whose proof (maximal
matching inside the type class) is purely about a k-partite k-uniform hypergraph and uses no private vertices.
nu(Gamma^{(x)n}) is supermultiplicative (products of matchings), so lim nu^{1/n} exists (Fekete) and is at least
2^{min_f H(P_f)} for every rational P, hence at least 2^h by continuity. With (ii):
limsup tau^{1/n} <= 2^h <= lim nu^{1/n} <= liminf tau^{1/n}. QED.
Application to round 625: the support of the order-4 tensor is tight (labels: distinct powers of 4 on all
non-private vertices and on two of the three fresh vertices of every star edge, the remaining vertex of each edge
gets minus the sum; privates of the same part are distinct because distinct edges differ outside the private
vertex; machine-checked on 108 instances). (1) is correct (tau = min(m, VC(G)) + m; brute force on the same 108
instances). In (2) the distribution gives h = log(2m), so the asymptotic slice rank is 2m. R128 as stated (order 4,
tight support, coNP-hard) follows. The equality 'asymptotic sr = Q~' at order 4 is not proved and not needed.
The claim is new auditor text and has not been checked by anyone else.

G2 (GAP of the same kind, already repaired; round 624, R127). 'Q~(T_H) = 2^{max_P min_f H(P_f)} (Strassen)' at order
4. Two repairs, both rechecked: (a) G2 of run 167 gives Q~(T_H) = lim nu(H^{(x)n})^{1/n} = 2^h with h = log n here;
(b) the author's round 942 argument (registry row R127; not written in round 624): H^{(x)n} is 3-partite, 3-uniform,
3^n-regular with parts of size n^n; weights 3^{-n} are a fractional perfect matching, so tau(H^{(x)n}) = n^n;
Aharoni: nu >= tau / 2; with Q(T_H^{(x)n}) = nu(H^{(x)n}) (R121 (b)) this gives n^n / 2 <= Q(T_H^{(x)n}) <= n^n.
The parenthesis of the theorem ('Q~ is computable in polynomial time') holds by (a) for every T_H.

M1 (MINOR, missing case; round 626, R129). The construction needs t <= n - 2. For t = n - 1 the set Y is empty,
and a vertex of G0 that is isolated is an index of part 1 lying in no cell; then the distribution of the proof does
not exist and Q~ <= 2k minus the number of such vertices. Counterexample to the equivalence as written: G0 = two
isolated vertices, t = 1: G'' is empty, N0 = k = 2, the tensor is two disjoint stars, sr = asymptotic sr = 2, but
VC(G0) = 0 <= t. Since VC(G0) <= n - 1 always, instances with t = n - 1 are trivial and can be excluded; the
theorem is unaffected. Annotated.

M2 (MINOR, source; round 623). The 'exactly three occurrences' version of 3DM is stated in arXiv:2307.11689
(Fitzsimmons, Hemaspaandra, Section 3.3) in one sentence without proof. R126 and R127 are conditional on it.

Checked without finding: round 618 (Q(T) equals the bipartite matching number of the projection over every field:
R119 with the third factor free, and the restriction w_{e_i} -> g_i on a matching of the projection; so the '14
cases' are a theorem); round 620 (s = 24 f_H; lower bound with scalars alpha beta gamma delta = 1/24, no fourth
root needed; singular-locus bound over the algebraic closure); round 621 (factorization over fields with a
primitive 8th root of unity); round 622 (the 9-edge instance: nu = 2 and a perfect matching of H^2 found
independently); R126 (tau = n from the weights 1/3 and one part; R120); R128 (1), (2); R129 (VC of the join, double
subdivision, the colouring, N0, stars, entropies; order 3, so Strassen and R111 apply; 179 instances by brute
force).

Verdict. R126, R127 (with G2), R129 (with t <= n - 2): second AI audit: no gap found (R126, R127 conditional on the
quoted 3DM statement; R129 on R111 and its sources). R128 at order 4: second AI audit: gap repaired (G1, new proof;
this restores the statement withdrawn in round 942). Not PROVEN.


## Auditor revision 2026-12-12 (run 169): lines 940 to 1011 (rounds 631 to 637)

Second AI audit (same model family as the author; not an independent human review). Full report:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 169. Original text is kept; one annotation was added in the
Remarks of round 633 (the R097 route to partition rank is the one corrected in round 634).

No gap found in the round 631 lemma, R130, R131, the correction of R114 in round 634, R132, R133, R134. Two reading
notes, no change of statement: (N1) in R134 the reduction lemma gives GR(T) >= (1 - eps) n under (*) (the '- 1' is
slack: strata with r > r0 contribute at most 2n - r0 - 1 < n + eps n), and n0(eps) = ceil(1 / eps^2) suffices;
(N2) R133 at j = 1 is R131 (a) with the constant 18 in place of 3.


## Auditor revision 2026-12-12 (run 169, second item): lines 1012 to 1075 (rounds 639 to 644)

Second AI audit (same model family as the author; not an independent human review). Full report:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 169 (second item). Original text is kept; one annotation was
added at item (iv) of round 643.

E1 (ERROR in an unregistered remark, no consequence; round 643 (iv)). 'Double subdivision of a cubic H maps alpha(H)
to |E(H)| + max_I (|I| - s(I))' is false: for H = K_{3,3} (and for the prism) max_I (|I| - s(I)) = 2, while the
largest non-surrounding independent set of the double subdivision has |E(H)| + 1 vertices (exhaustive).
Correct statement, with proof. Let H'' replace each edge ab by a path a, p_ab, p_ba, b, and let S be independent in
H'' with I = S cap V(H). An edge ab contributes at most one subdivision vertex, and none when a, b are both in I; if
a is in I and b is not, the only possible one is p_ba (on the side of b). For an edge ab inside V(H) minus I either
side can be chosen; call the edge 'directed away from a' when p_ba is chosen. A vertex v of degree 3 outside I is
not surrounded iff some edge at v contributes nothing or is directed away from v; edges from v to I never help.
In a component K of H - I each edge can help one endpoint, so all degree-3 vertices of K can be helped at no cost
iff K contains a cycle or a vertex of degree < 3 in H (orient a spanning tree towards a root on the cycle, or
towards the vertex of small degree); otherwise K is a tree with |K| - 1 edges and |K| vertices to help, and exactly
one edge must be given up. Hence
  OPT(H'') = |E(H)| + max over all subsets I of V(H) of (|I| - e(I) - c(I)),
e(I) = number of edges inside I, c(I) = number of tree components of H - I with all vertices of degree 3 in H.
For independent I one has c(I) >= s(I) (an isolated vertex of H - I is such a component), with strict inequality
possible (K_{3,3}, I = two vertices of one side: H - I is a star). Confirmed exhaustively on six graphs. The
sentence that follows in the text (the subdivision reduction does not remove the constraint) remains true.

No gap found in R135 (T1, T2, Lemmas A and B), in F055 (round 641), in the graph reformulation of round 642, in
items (i) to (iii) of round 643 and in R136. Two reading notes on R136, no change of statement: (N1) the proper
edge colouring exists for every instance without search: the two cycle edges at an attachment take the two colours
other than the free one in either order, and consecutive attachments are joined by a path of at least three edges,
whose inner edges can always be coloured; (N2) tightness holds for every instance, not only numerically: take the
labels of the first two edges of every clause cell and of one cycle edge at every attachment and of every cycle edge
not at an attachment as free parameters; the remaining labels (third clause edge, second cycle edge of each
attachment, private values) are then linear forms that are pairwise distinct and distinct from the free ones,
because two attachments are never at distance 2 and two cells never share two edges, so generic integer values give
injective labels.


## Auditor revision 2026-12-12 (run 170): lines 1076 to 1167 (rounds 645 to 655)

Second AI audit (same model family as the author; not an independent human review). Details, tests and outputs:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, section of run 170; script audits/scripts/audit_slice_strength_fq_r645_655.py.

Changes made to the text above (three annotations, no original text deleted):
1. R138 (round 648): the parenthesis 'entries in {-1, 0, 1}' is false over Z (A has entries -3 at (0,2,3), (0,4,3) and
   -2 at (0,2,1), (0,4,1)). No consequence for the theorem, which is over F_2. Two side remarks:
   (a) Q(A) >= 3 over every field needs no computation: W (+) A restricts to <5> and Q(W (+) A) <= Q(A) + sr(W) = Q(A) + 2.
   (b) Q_F2(A) <= 3 was re-established without a SAT solver: Q >= 4 would need a kernel line in each coordinate (31^3 triples)
       whose quotient 4x4x4 tensor is equivalent to <4>; none is (equivalence test: independent slices, exactly four rank-one
       points in the slice span, sum of rank 4). Positive controls of the same shape pass.
2. Round 650: 'GR(A) >= 4 in characteristic 0' is an extrapolation from analytic ranks, not a proved statement (annotation).
   The five values AR_p for p = 2, 3, 5, 7, 11 were reproduced (2.634, 3.187, 3.608, 3.797, 3.988) with A read as the
   integer tensor reduced mod p.
3. R139 (round 652): the implicit hypotheses (induced cycle, proper colouring) are spelled out.

Remarks without change of text:
- R137: tightness and the Sawin-Tao equality are not needed. Only Q <= sr <= slice covering number is used, and the
  covering number is an upper bound for the slice rank of any tensor. So R137 holds for every support of value degree <= 2
  in which every cell has a private value and whose cell graph is bipartite.
- R140: all four cases and the pigeonhole reduction were rechecked line by line; in Case B1 the two rank-one forms M_1, M_2
  are independent (their restrictions are E_11, E_22), which is why one is a multiple of e_0 e_0^T and the other of
  e_2 e_2^T. Q(W (+) W) >= 3 is false over F_2 and F_3 by the exact kernel enumeration (15^3 and 40^3 triples).

Verdict: R137, the proved cases of round 647, R138 (with F056), R139, R140: second AI audit: no gap found. One false
parenthesis in the statement of R138 annotated. Not PROVEN.


## Auditor revision 2026-12-12 (run 171): lines 1168 to 1265 (rounds 656 to 665)

Second AI audit (same model family as the author; not an independent human review). Details, tests and outputs:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, section of run 171; script audits/scripts/audit_slice_strength_fq_r656_665.py.

Changes made to the text above (three annotations, no original text deleted):
1. R143 (round 661): 'equivalently, its cell graph has maximum degree <= 2' is false, and with that reading the theorem
   is false: Z = {(0,0,1), (0,1,1), (1,0,0), (1,1,0)} has a 4-cycle as cell graph, alpha = 2, Q = 1 over every field
   (T is a rank-2 matrix in the coordinates a, c tensored with one vector in b; exact enumeration over F_2, F_3 agrees).
   The theorem as proved needs: every value in at most two cells, every cell with a private value. Under these
   hypotheses the proof is complete (lower bound: a cell in the box of an independent set would have no private value;
   upper bound: the two killed factors contain all shared values of x, so x and all its neighbours die, and what is left
   is a restriction of T with the cells N[x] removed, which satisfies the same hypotheses). The registry row of R143
   states the hypotheses correctly. All later uses (R144 base case, R145 base case) are inside value degree <= 2 with
   no centre, so they are not affected.
2. Round 664 (F060), m_e = 2: P(K) must be a maximum over independent S (or carry - e(S)). Proof of the corrected formula
   nu_ind = |E| + max_S (|S| - e(S) - #tree components of K - S): a path u - a - b - w with both ends in S contributes 0.
   With u in S and w outside it contributes 1 through b, which points at w. With both ends outside S it contributes 1 and
   points at exactly one end. A centre outside S needs an incident path that does not point at it, and paths from S point at
   it, so the used paths inside K - S must form an orientation of out-degree >= 1 at every vertex. A component with a
   cycle has one; a tree component has one after leaving a single path empty (orient towards it), and not otherwise.
   Removing from S a vertex with a neighbour in S changes |S| - e(S) by at least 0 and does not create a tree component
   unless all three neighbours were in S (then e(S) drops by 3), so it never
   lowers the value, so the maximum is attained at an independent S. The bound P <= n/4 and its equality case are correct
   for this P.
3. Round 664, m_e in {1, 3}: the description (independent S, 2-factor) is wrong; nu_ind = n + #{e : m_e = 3} always.
   The conclusion of F060 (uniform or {1,3} subdivisions give no hardness) is unaffected.

Remarks without change of text:
- R141 (b): the restriction to characteristic != 2 is not needed over an algebraically closed field (in characteristic 2
  Det is the square of the middle coefficient b of det(x A_0 + y A_1), and the pencil has two distinct roots iff b != 0);
  not used anywhere. The remark for F_q, q odd (Det a nonzero square) was confirmed on all 6561 tensors over F_3 and
  20000 random ones over F_5, F_7.
- R142: every case of the substitution step was rechecked by hand and on 1021 random stars over F_2, F_3, F_5, F_7.
  Remark (4) uses Q(A (+) B) <= Q(A) + sr(B), proved in round 648 (audited in run 170).
- R144, R145: the proofs are complete. In R144 (<=) the cell y itself cannot lie in the box of I because it is not a
  centre (one line the text leaves implicit). R144 does not use tightness, R145 states it; R144 is the special case of
  R145 only up to that. The combinatorial facts (induced matching = independent set surrounding no centre;
  nu_ind(Z) <= max_y nu_ind(Z - y); (a), (b) of R145) hold on 4000 random supports of value degree <= 2.
- Round 664, first sentence: 'every centre has three non-centre neighbours' needs that two cells share at most one value
  (true on tight supports); otherwise a centre can have two neighbours.
- L (C663) and L* (C665) are conjectures; nothing in this audit supports or refutes them. A small non-tight support of
  value degree 2 with Q_F2 = 3 > nu_ind = 2 (consistent with 'tightness matters' of round 663):
  {(0,0,1), (0,1,1), (1,2,0), (1,3,2), (2,0,2), (2,3,0)}.

Verdict: R141, R142, R143 (with the first hypothesis), R144, R145, F058, the round 662 addendum: second AI audit: no gap
found. False 'equivalently' in the statement of R143 and two false formulas in round 664 (unregistered) annotated.
Not PROVEN.

## Auditor revision (2026-12-12, run 172, second AI audit of rounds 666 to 672 and 674 to 677)

No statement was deleted. Three auditor notes were inserted (marked '[Auditor note, 2026-12-12, run 172: ...]'):
- Round 666, Observation 2 (F061): the claim Q >= 3 over F3 holds for the 0/1 tensor on W8 and for the coefficient patterns with an even number of -1; for an odd number of -1 the tensor has Q = 2 = nu_ind over F3. Over F2 nothing changes.
- Round 677 (6): the case c_{y2} = 0 is excluded by the invertibility of D (one line added); explicit formula for c_y.
- Round 677 (8): the support of c_y is {j} or {i, j}, not always {i, j}; t may be absent from Z''.
Remarks without annotation: (a) the remark of round 666 (value deletions never increase nu_ind) holds for every support, not only for value degree 2, because a deleted cell contains the deleted value and so is never in the box of a set of surviving cells; (b) the numbers of 'hard sparse cases' differ between rounds 670 (479, 1101), 671 (624, 2745) and 672 (653, 1026); they are different samples and were not reproduced.
Details, scope and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 172); scripts audits/scripts/audit_slice_strength_fq_r666_672.py and audit_slice_strength_fq_r674_677.py.

## Auditor revision (2026-12-12, run 173, second AI audit of rounds 678 to 690)

No statement was deleted. Three auditor notes were inserted (marked '[Auditor note, 2026-12-12, run 173: ...]'): round 680 (index structure), round 687 continued (step (c)), round 688 (step (d)).

GAP found in the proof of R148 (rounds 687 and 688) and repaired. The proofs treat a double edge J_p = J_q = {i, j} as a whole component of the index multigraph and conclude that its cells share values only with vanishing outside cells; this is false over every field of characteristic != 2 (larger fields of characteristic 2 not examined; example in the note to round 687 (c); checked by audits/scripts/audit_slice_strength_fq_r678_690.py t5 over F3, F5, F7), and with it the recipe 'use any perfect induced matching of Z[{p, q}]' can produce a surrounded cell. Over F2 double edges of rank-2 groups do not exist, so the original argument is complete there. Repaired proof, any field (new auditor text, not checked by anyone else):

Setting. Z tight, every value in at most two cells, d a-values, (B, C) a clean full restriction: M_p = sum_{x in G_p} b_x c_x^T = diag(D_p), D invertible, J_p = supp D_p. A non-vanishing cell of group p has both vectors nonzero and supported in J_p (rounds 687, 688). Call a cell x of G_p a cover of i if b_x(i) c_x(i) != 0; if D_{p,i} != 0 then G_p contains a cover of i, and covers are non-vanishing.

Lemma DE (double edges). Let p != q be rank-2 groups with J_p = J_q = {i, j}. Then there are a bijection tau: {p, q} -> {i, j} and covers x_p of tau(p) in G_p, x_q of tau(q) in G_q which share no value.
Proof. Work in span(e_i, e_j). Write G_p = {x, x'}, B_p = [b_x b_x'] (2 x 2, invertible because M_p has rank 2), Delta_p = det B_p, D_p = (alpha_i, alpha_j) with alpha_i alpha_j != 0. From M_p = B_p C_p^T: c_x = (b_x'(j) alpha_i, -b_x'(i) alpha_j) / Delta_p and c_x' = (-b_x(j) alpha_i, b_x(i) alpha_j) / Delta_p. Hence x covers i <=> x' covers j <=> b_x(i) b_x'(j) != 0 (call this 'p is direct'), and x covers j <=> x' covers i <=> b_x(j) b_x'(i) != 0 ('p is crossed'); Delta_p != 0 gives at least one of the two. The same statements hold with b and c exchanged (transpose), and for G_q = {y, y'} with D_q = (beta_i, beta_j), where alpha_i beta_j - alpha_j beta_i != 0 because rows p, q of D are supported in {i, j} and D is invertible. Name the cells so that p and q are direct. Then (x, y') (tau: p -> i, q -> j) and (x', y) (tau: p -> j, q -> i) are pairs of covers. Suppose each of them shares a value (exactly one, as tight supports are linear). Cells sharing a value have the same vector there.
(bb) x, y' share their b-value and x', y share their b-value: b_x = b_y' and b_x' = b_y; directness of p and q gives b_x(i), b_x'(j), b_x'(i), b_x(j) all nonzero, so p and q are also crossed, and (x, y), (x', y') are pairs of covers as well (tau: p -> j, q -> i, resp. p -> i, q -> j). The b-value of x lies in x and y' only, so x, y can only share a c-value, and likewise x', y'; if both pairs did, the four cells would be the parity support (b: x = y', x' = y; c: x = y, x' = y'), which is not tight. So one of these two pairs shares no value.
(cc) The same with b and c exchanged.
(bc) x, y' share their b-value and x', y share their c-value: b_y' = b_x = (s, t) with s != 0 (p direct) and t != 0 (q direct), and c_x' = (-t alpha_i, s alpha_j) / Delta_p equals c_y = (t beta_i, -s beta_j) / Delta_q, so (alpha_i, alpha_j) and (beta_i, beta_j) are proportional: contradiction.
(cb) The same with b and c exchanged. This proves the lemma.

Proof of R148 (clean restrictions). Since D is invertible there is a bijection sigma with D_{p, sigma p} != 0. Three groups cannot have the same two-element J (three rows of D supported in two columns), so the double edges are pairwise disjoint pairs of groups; on each of them replace sigma by the bijection tau of Lemma DE (still D_{p, sigma p} != 0, because J_p = {i, j}) and pick the two covers given by the lemma. In every other group pick any cover x_p of sigma(p). Let S be the set of picked cells.
(1) Two picked cells x_p, x_q sharing a value have a common vector, supported in J_p and J_q and nonzero at sigma p and at sigma q; so J_p = J_q = {sigma p, sigma q} is a double edge (both groups of rank 2), contradicting the choice made there. So S has pairwise distinct b- and c-values (and uses every a-value once).
(2) Let y not in S, in group r, lie in the box of S. Then its b-value is the b-value of a picked cell u = x_s and its c-value the c-value of a picked cell v = x_t; s != t (u != v by linearity, one pick per group) and r != s, t (linearity). b_y = b_u is nonzero at sigma s and c_y = c_v is nonzero at sigma t, so y is non-vanishing, its vectors are supported in J_r, J_r = {sigma s, sigma t}, and sigma r in J_r contradicts the injectivity of sigma.
Hence S is an induced matching using all d a-values. The d = 2 enumeration (r687_d2.py) is no longer used.

Other remarks, rounds 678 to 690 (no annotation):
- R146 (round 683): no gap found. Linearity is used (the b-partner and the c-partner of y are different cells); with doubled pairs the conflict graph as defined gives wrong answers (639 of 13326 selections on non-linear supports in the audit test), in agreement with the hypothesis in the statement.
- R147 and hereditary fullness (round 684): no gap found; the hypotheses are those of R146 (registry row R147 states them).
- Round 681 (minimum weight 2d <=> monomial <=> perfect induced matching), round 682 (row replacement conditions (a), (b), (c)), rounds 689 / 690 (torus degeneration: identities, E >= 0, the case E = 0, validity over F[t]): checked by hand, no gap found; row replacement and the case E = 0 also confirmed numerically.
- Data lines (counts of rounds 678 to 681, 683, 684, 687 to 690) and rounds 686, 687 first part (heuristic discussion) were not reproduced.
Details, scope and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 173); script audits/scripts/audit_slice_strength_fq_r678_690.py.

## Auditor revision (2026-12-12, run 174, second AI audit of rounds 691 to 696)

No statement was deleted or changed. One auditor note was inserted after the paragraph 'Vanishing cells' of round 692.

R149 (round 692), the corollary of round 693, the component statement of round 694 and the cancellation deletion lemma of round 695: second AI audit: no gap found. Points a reader has to supply (all checked):
- R'' lives on the index set of R minus i: row p_x of D is lambda mu e_i^T, so det D = +- lambda mu det D'' with D'' = D without row p_x and column i. The indices of X'' in R'' are the indices in R; the avoidance clause depends on this.
- 'Multiple of e_i' in step 1 includes 0; 'proportional to e_i' in S may be read either way (nonzero multiples, or multiples including 0): in case (ii) the R''-vector of t is a nonzero multiple of e_j, which is what the check uses, and the conclusion holds in the same reading as the hypothesis.
- The induction is on |Z| for 'S(Z, X) for every full restriction and every X', with S(., empty) = Lemma F assumed for smaller supports only; this is what registry row R149 states.
- Vanishing cells: Z' is tight, full with the same d a-values (a zero row of D is impossible, so x' and its partner have mates, and the mates are not deleted by linearity), so Lemma F for Z' gives a perfect induced matching of Z', which is one of Z.
- Round 694: fullness passes to a connected component because the component is Z[P] for its set P of a-values (heredity); the d <= 2 statement was re-enumerated (tight linear supports with two a-values and no perfect induced matching: two cells sharing a value, and W).
- Round 696: the example exists over F2 (852 full restrictions, 156 without vanishing cell, 12 of them with cancellation group a = 2 and the rest stated in the file); the remainder has a second perfect induced matching {(0,4,3),(3,2,1),(2,0,4)}, which also uses the deleted cell (3,2,1).
Tests: the induction step was checked universally (for every I'' satisfying S(Z'', X'') the set I'' + x satisfies S(Z, X)) on 37732 steps over F2, F3, F5 with sampled, partly non-monomial restrictions. Not reproduced: the data lines of rounds 693 to 696. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 174); script audits/scripts/audit_slice_strength_fq_r691_696.py.

## Auditor revision (2026-12-12, run 174, second AI audit of rounds 699 to 703)

No statement was deleted. Two auditor notes were inserted (round 702 after the proposition R151, round 703 after its paragraph).

Lemma K' (round 699), R150 (round 701) with its three corollaries, and the normal form of R151 (round 702): second AI audit: no gap found. Every step of R150 was rederived (A m_jk = delta_jk e_j; ker Psi = S^perp; e_p not in S iff some kappa in S^perp has kappa_p != 0; dim S = r + dim W, dim ker A = d - r) and the equivalences (a) to (d) were confirmed by brute force over all valid A' on 6000 random instances over F2, F3.

ERROR in the last clause of R151 (round 702) and in the first sentence of round 703: 'a zero column needs (B, C) with a different row space' / 'every restriction of the image has invertible B', C' and hence (R150) no zero column'. R150 has two alternatives in (b), (c), (d): 'A has a zero column, or ...'. For (G B, H C) the matrices G M_p H^T are independent, so the valid A' is unique, but nothing prevents this A' from having a zero column. Counterexample: see the note in round 702 (F2, r = 2, d = 3, checked on the tensor T_Z itself by audits/scripts/audit_slice_strength_fq_r699_703.py t2).

Corrected statement (new auditor text, not checked by anyone else). Hard case of R150 with d = r + 1 and L = lambda E_jk (single entry, j != k), so M_q = D_q + kappa_q lambda E_jk; put lambda = 1. Then a restriction (A', G B, H C) with G, H invertible and zero column p exists if and only if e_p lies in span(m_jj, m_kk, kappa) but not in span(m_jj, m_kk), i.e. kappa - t m_jj - s m_kk is a nonzero multiple of e_p for some scalars t, s.
Proof. (A', G B, H C) is a restriction with zero column p iff the r matrices G^{-1} E_ii H^{-T} = g_i h_i^T (g_i, h_i the columns of G^{-1}, H^{-1}) lie in U_p = span{M_q : q != p}, a hyperplane of V = D_r + <E_jk> (dimension r because the M_q are independent); they are independent, so they span U_p. Rank-one elements of V: multiples of E_ii; delta E_jj + tau E_jk = e_j (delta e_j + tau e_k)^T; delta E_kk + tau E_jk = (delta e_k + tau e_j) e_k^T (a matrix of V with tau != 0 and a nonzero diagonal entry outside {j, k}, or with delta_j delta_k != 0, has rank >= 2). The g_i form a basis and so do the h_i; the left and right vectors available with a component outside span(e_j, e_k) are only the e_i, i not in {j, k}, so all these E_ii are used, and the two remaining elements have independent left vectors and independent right vectors in span(e_j, e_k): this leaves exactly {E_jj + t E_jk, E_kk + s E_jk} up to scalars (t, s arbitrary, including 0). Hence U_p = U_{t,s} := span(E_ii (i not in {j, k}), E_jj + t E_jk, E_kk + s E_jk) = {delta + (t delta_j + s delta_k) E_jk}, and conversely every U_{t,s} is G^{-1} D_r H^{-T} with G^{-1} = I + s E_jk, H^{-1} = I + t E_kj. Finally M_q in U_{t,s} for all q != p means kappa_q = t D_q[j] + s D_q[k] for q != p, i.e. kappa - t m_jj - s m_kk is supported in {p}; it is nonzero because m_jj, m_kk, kappa are independent. QED.
Consequences. (1) For r = 2 the span is all of F^3 and some e_p is outside the plane span(m_11, m_22): in the single-entry codimension-one hard case with r = 2 a group can always be deleted by a basis change of B and C alone. (2) The basis changes are G = I - s E_jk (row j of B minus s times row k) and H = I - t E_kj (row k of C minus t times row j): special cases of the row moves of F069.
Test: criterion against brute force over GL_r x GL_r, 590 random hard cases (F2 and F3 with r = 2, F2 with r = 3), 0 mismatches; a zero column is reachable in every case with r = 2 and in 24 of 40 cases with r = 3 (script t3).
Not reproduced: all data lines of rounds 699 to 703 (r699 to r703 programs and outputs, F069 percentages); rounds 697 and 698 are not in this file. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 174, second item).

## Auditor revision (2026-12-12, run 174, second AI audit of rounds 704 to 707)

No statement was deleted or changed and no note was inserted. Two-cell group lemma (round 706), soundness of the four rules of R155, and the chain 'R149, components, census, certificate' for Lemma F with d <= 4 over every field: second AI audit: no gap found. Reproduced with own code (audits/scripts/audit_slice_strength_fq_r704_707.py): the census numbers 19 (d = 3) and 182064 / 101904 / 96960 / 312 (d = 4); the propagation certificate with the four rules only: d = 3, all 6498 case assignments with a system of distinct representatives, none survives; d = 4, one representative per class, 195000 cases with the normalisation 'index q represents group q' (sound: permute the output indices so that the system of distinct representatives is the identity), none survives. Controls: supports with a perfect induced matching keep a case; on 2500 sampled full restrictions over F2, F3, F5 the actual case survives and every forced status agrees with the restriction. Reading remark: the induction through R149 stays inside d <= 4 because the smaller supports of R149 have at most d a-values. Not reproduced: the Groebner computations of R152 and R154 (no computer algebra in the audit container; they are implied by R155), the SAT runs, the data of C707. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 174, third item).


## Auditor revision (2026-12-12, run 175, second AI audit of rounds 708 to 713 and 714 to 729)

No statement was changed. Two inline notes were added (round 709: the F071 example has three perfect induced matchings, not one; round 712: the all-pairs hypothesis of the status sentence). Reading notes, with the details in audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 175):
1. R157 step (2) and R158 step (3), 'no orientation exists => minimal sub-path with both end groups forced inward and free interior groups'. The complete argument is Hall's theorem on the bipartite graph (groups, usable b-values): a minimal violating set S of groups is a set of m consecutive edges e_1, ..., e_m of a path or cycle of H_c with |N(S)| = m - 1. If an interior e_j were forced to v_j, then N(e_1..e_{j-1}) lies in {v_0..v_{j-1}} and N(e_j..e_m) in {v_j..v_m}; these are disjoint, so |N(S)| >= (j - 1) + (m - j + 1) = m by minimality, a contradiction; the same count shows e_1 may not use v_0 and e_m may not use v_m. When S is a whole cycle (v_m = v_0), some b-value is usable by no group; cut the cycle at that vertex (this, rather than 'cutting at a forced edge', is the cut that makes the path argument apply verbatim; the vertices v_1, ..., v_{m-1} used by the propagation are then distinct).
2. R158 (2), 'a surrounded y is non-vanishing': because the b-value of y is the b-value of a picked (non-vanishing) cell and the c-value of y is the c-value of a picked cell, both vectors of y are nonzero. The b-partner and the c-partner of y lie in two different groups, both different from the group of y (linearity).
3. R158 (3), distinct values across types: two picked type-b cells never share a b-value (the vector would be a multiple of two unit vectors, so both cells vanish); a picked type-c cell and a picked type-b cell sharing a b-value would make the type-c cell bad; a picked type-c cell and a picked type-b cell sharing a c-value would make the type-b cell bad; two picked type-c cells never share a c-value. A group that is of both types may be given either type; the statement holds for every such choice (tested).
4. Round 713, 'basis changes cannot remove rank-2 groups': this is already immediate from rank(G M_p H^T) = rank(M_p) for invertible G, H; the monomiality of G, H is correct but not needed for the sentence.
5. R161: rederived at the pattern level by the auditor (each step of R158 uses only case zeroing, the diagonal carrier rule and off-diagonal pairing of the entries (j, i_p), j != i_p); no gap found. Tightness is not used in R157, R158, R161.
6. Rounds 714 to 728 otherwise record experiments and failed rules (F073 to F082) and conjectures (C710 to C713); these data were not reproduced (no SAT library in the audit environment). The counts 513, 6345, 93255, 1584555 and the orbit numbers 10, 16, 29 of rounds 721 and 723 were reproduced.
Verdict: second AI audit: no gap found (R156, R157, R158, R159, R161, round 729 remark); the census of R160 (d = 5) was not reproduced by the auditor.

## Auditor revision (2026-12-12, run 176, second AI audit of rounds 731 to 748)

No statement was deleted. Two inline notes were inserted (round 747 after the one-path Lemma, round 748 after the both-cycles paragraph). Scope, tests and outputs: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 176); script audits/scripts/audit_slice_strength_fq_r731_748.py. Notation of rounds 747 and 748: p the rank-2 group, S_p = {i, j}, SDR index i, cells x, y; q the group with SDR index j.

Pattern facts for a type-c group g with index i_g and cells u, u' (from case zeroing, the diagonal carrier at i_g and the pairing of the entries (k, i_g), k != i_g; dually for type b with b and c exchanged):
(N) if both cells are non-vanishing, then c_u[i_g] and c_u'[i_g] are nonzero, so supp b_u and supp b_u' agree outside i_g, and i_g lies in at least one of them;
(V) if u' is vanishing (b_u' = 0 or c_u' = 0), then b_u[i_g] c_u[i_g] != 0 and b_u[k] c_u[i_g] pairs with 0 for k != i_g, so supp b_u = {i_g}; nothing is known about supp b_u' when c_u' = 0;
(B) if u is bad, b_u is pinned to e_r with r the index of a type-b group, and by (N) supp b_u' = {i_g, r}.
So a forced group g takes a vertex whose b-vector contains i_g, with support {i_g} or {i_g, r}, r the index of a type-b group.

A. ERROR in the one-path Lemma of round 747 (last three sentences), with correction.
Corrected Lemma. Let P, the component of e_c in H_c', be a path; left part ending at b_x, right part starting at b_y. (a) p can take b_y iff no edge of the right part is forced toward p, and b_x iff no edge of the left part is forced toward p; an edge forced toward p with free groups between it and p is q (and then q has type c); at most one side has such an edge, so some z is allowed. (b) If both z are allowed (P not one-sided), then for either z the value b_zbar can be left uncovered (orient the part behind zbar away from p). (c) If only one z is allowed (P one-sided), then b_zbar is covered in EVERY orientation: say q in the right part is forced toward p, with free groups g_1, ..., g_m between b_y = v_0 and q (g_n joins v_{n-1} and v_n, q takes v_m). Then g_m cannot take v_m, so it takes v_{m-1}, and so on down to g_1, which takes v_0 = b_y; for m = 0, q itself takes b_y.
The original text claimed in case (c) that b_zbar can still be left uncovered. Example (auditor, d = 3, indices i = 0, j = 2): Z = {(0,0,1), (0,1,5), (1,2,4), (1,3,3), (2,0,0), (2,2,2)}, p = 0 of rank 2 on {0, 2}, group 1 of type b, q = 2 of type c; pattern supports (b; c): (0,0,1): ({2}; {2}), (0,1,5): ({0}; {0}), (1,2,4): ({1}; {0,1,2}), (1,3,3): ({1}; {0,1,2}), (2,0,0): ({2}; {2}), (2,2,2): ({1}; empty). q is forced (its cell (2,2,2) is vanishing) and takes the b-value 0 of p's cell (0,0,1); p can only take (0,1,5), and the b-value of the other cell is covered by q. Brute force over all orientations: among 8274 one-sided paths met (d = 3, 4, 5), the value of zbar is covered in every orientation in all 8274; among 47553 paths that are not one-sided, both z are allowed with the value of zbar uncovered in all.
Effect on R164. Case 1 uses only (a), (b) for the path that is not one-sided: correct as written. Case 2 (P_c a cycle, P_b a path), sub-case 'the cycle is free', quotes 'choose z allowed by P_b with c_zbar uncovered (exists by the Lemma)': this needs P_b not one-sided, which follows from Lemma C below (q has type c, and a one-sided P_b needs q of type b).

B. ERROR in round 748 ('a cycle through e_c contains only p and possibly q'), with the correct statement.
Counterexample (auditor, d = 3, no cross-type contact; i = 0, j = 2): Z1 = {(0,1,0), (0,0,1), (1,0,2), (1,2,3), (2,2,4), (2,1,5)}, p = 0 of rank 2 on {0, 2}, groups 1 and 2 of type c, q = 2. Pattern (b; c as 0/1 strings over the indices 0, 1, 2): (0,0,1): (100; 100), (0,1,0): (001; 001), (1,0,2): (100; 000), (1,2,3): (010; 010), (2,2,4): (010; 000), (2,1,5): (001; 001). All four rules hold (script t5), all c-values are private, and the cycle of H_c' through e_c is p, group 1, q: it contains group 1, which is neither p nor q. (Z1 is tight and has a PIM, so R164 is not contradicted.) In random data: of 3035 cycles through an edge of p without cross-type contact (d = 3, 4, 5), 1646 contain a third group; all of these have a forced group.

Lemma C (auditor; cycles through p without cross-type contact). Let e_c lie on a cycle b_y = v_0, g_1, v_1, ..., g_k, v_k = b_x of H_c' (k >= 1; g_m of type c with index i_m, joining v_{m-1} and v_m). Then (1) q is one of the g_m, so q has type c; (2) if no g_m is forced, then k = 1 and the cycle is p, q; (3) all forced groups of the cycle point the same way round, so the cycle has an orientation.
Proof. (2): all groups satisfy (N). The indices i_m are distinct, so supp v_{n-1} and supp v_n agree at i_m for n != m; hence i_m in supp v_{m-1} iff i_m in supp v_0, and i_m in supp v_m iff i_m in supp v_k. By (N), i_m lies in supp b_y or supp b_x, both inside {i, j} by (F1); i_m != i (SDR), so i_m = j and g_m = q for every m; k = 1.
(1) with a forced group: every vertex of a cycle is held by two cells of cycle groups, so no cell of the cycle is bad (a bad cell shares its b-value with a type-b cell), and forced groups are forced by a vanishing mate; by (V) a forced g_m takes a vertex with b-support {i_m}. Reversing the cycle if necessary (this exchanges x and y), some forced group points forward (takes v_m). Let g_n be the last forced group that points forward. A forced group g_l, l > n, pointing backward (taking v_{l-1}) is impossible: for the first such l the groups strictly between are free, (N) carries i_n from supp v_n to supp v_{l-1} = {i_l}, and i_n != i_l. So g_{n+1}, ..., g_k are free, i_n is in supp v_k = supp b_x inside {i, j}, hence g_n = q.
(3): by the proof of (1), behind the last forward-pointing forced group there is no backward-pointing one, and that group is q; symmetrically the first backward-pointing forced group has no forward-pointing forced group before it and is q. q points one way only, so forced groups pointing both ways do not exist. QED.
Consequences for R164: (i) the hypothesis 'e_c and e_b do not both lie on cycles' is always satisfied (a cycle through e_c needs q of type c, a cycle through e_b needs q of type b, by Lemma C and its dual); (ii) in Case 2 the path P_b is never one-sided, the cycle has an orientation by (3), p's cell z is the one the orientation gives (either one if the cycle is free), and P_b is oriented with p taking c_z and c_zbar uncovered (corrected Lemma (b)); then (ii) of the selection rule holds. Data: q lies on the cycle with the matching type in 3035 of 3035 cycles; the 397 cycles without a forced group are all p, q; both edges on cycles: 0 of 96680 solutions.

C. GAP repaired: the cycle case and the vanishing-cell 'sketch' of round 748 (cross-type case; q of type b, w a non-vanishing cell of q with b_w = b_x).
Lemma D (auditor). If e_b lies on a cycle c_y = v_0, g_1, v_1, ..., g_k, v_k = c_x of H_b' (g_m of type b with index i_m), then no cell on the cycle is vanishing, k = 1, g_1 = q, c_w = c_y and c_w' = c_x.
Proof. By Lemma S, supp v_0 = {i} and supp v_k is inside {i, j}. Use (N), (V) in the dual form (c-vectors of type-b groups). No cell of the cycle is bad (as in Lemma C).
Step 1: no g_m has its vanishing cell at v_m. Otherwise take the smallest such m; then supp v_{m-1} = {i_m} by (V). If some g_n, n < m, has its vanishing cell at v_{n-1}, take the largest such n: supp v_n = {i_n}, the groups between satisfy (N) and their indices differ from i_n, so i_n is in supp v_{m-1} = {i_m}, impossible. If there is none, g_1, ..., g_{m-1} satisfy (N), so i_m in supp v_{m-1} iff i_m in supp v_0 = {i}, impossible since i_m != i.
Step 2: no g_n has its vanishing cell at v_{n-1}. Otherwise take the largest such n: supp v_n = {i_n} and g_{n+1}, ..., g_k satisfy (N) (step 1). Then i_n is in supp v_k, so i_n = j and g_n = q. For m > n, (N) puts i_m into supp v_{m-1} or supp v_m; the first would give i_m in supp v_n = {i_n}, the second i_m in supp v_k, i.e. i_m = j = i_n; both impossible, so n = k. Thus q joins v_{k-1} and c_x, its cell at c_x is non-vanishing and its other cell is vanishing. The contact cell w is non-vanishing, so w is the cell at c_x: c_w = c_x and b_w = b_x, two cells x != w with the same b- and c-value, impossible in a linear support.
Step 3: all groups satisfy (N), and the argument of Lemma C (2) gives k = 1, g_1 = q. c_w = c_x is impossible as in step 2, so c_w = c_y and c_w' = c_x. QED.
Selection in the cycle case: p takes y (hence c_y), so q must take c_x, i.e. pick w'. w' is non-vanishing (Lemma D) and not bad (c_x is held only by x and w'), so the pick is admissible; b_x is held only by x and w, w is not picked, so (ii) holds. This replaces 'the same support-toggling argument around the cycle' (which is not valid before vanishing cells are excluded) and the sentence marked '(sketch)'. Data: in the cross-type case the component of p's edge is a cycle in 966 sampled solutions (d = 3, 4, 5) and is p, q in all of them.
The path case of round 748 was checked line by line and is complete; the one point not written there: i_1 is not in supp c_w = {j} or {j, r} because i_1 != j (SDR) and r is the index of a type-c group while g_1 has type b.

D. Wording (MINOR). Round 747, selection rule: 'So a PIM exists iff the two orientation problems ...' is to be read as 'a PIM of this form (non-vanishing non-bad cells in the typed groups, a cell z of p) exists iff ...'; only the direction 'if' is used. Tested: over 179207 admissible picks with pairwise distinct values (p's cell: any without cross-type contact, the contact-free one with contact), 'the pick is a PIM' is equivalent to (ii) without exception.

E. R162 (pattern-level Laplace deletion) and R163 (pairing-free subsystem): proofs of the registry rows checked by hand, no gap; R162 tested on 6523 one-rank-2 solutions and all output indices (30663 deletions, both types for p when its second index is deleted): the four rules always survive. R164 and R165 do not assume tightness; a complete search found no solution with exactly one rank-2 group on any of 6000 (d = 3, 4) and 4300 (d = 5) random supports without PIM, tight or not, nor on the non-tight support of C707.

Verdict. R162, R163: second AI audit: no gap found. R164: second AI audit: gap repaired (false auxiliary claim in the one-path Lemma; repaired by Lemma C; the cycle hypothesis of R164 is vacuous). R165 (C714): second AI audit: gap repaired (false auxiliary claim on cycles through e_c replaced by Lemma C; cycle and vanishing-cell steps, given as sketches, completed by Lemma D). The statements of R164 and R165 are unchanged. Not reproduced: the data of rounds 731 to 745 (C713 to C716, F085 to F087, the d = 6 census) and the sample counts of rounds 747, 748 at d = 5, 6 (the auditor's own samples are at d = 3, 4, 5).

## Auditor revision (2026-12-12, run 176, second item: second AI audit of rounds 749 and 750)

No statement was deleted; one inline note in round 750, step (2). Details and outputs: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 176, second item); script audits/scripts/audit_slice_strength_fq_r749_750.py.

1. R166 (Lemma T): no gap found. The proof needs the groups g_1, ..., g_k to be distinct (the index i_{g_t} must be untouched by the other steps), so 'walk' means path; in H_c' (maximum degree 2) a walk that does not turn back is a path or runs once round a cycle, which is the intended reading. Tested: 45062 walks between rank-2 edges through free typed groups (d = 3, 4, 5; with and without owner relations), interior always inside {q_p, q_p'}.

2. R167, step (2), length 2: GAP (missing case), repaired. Lemma T gives {g_1, g_2} = {q_p, q_p'} but not the order. The text treats g_1 = q_p, g_2 = q_p' (impossible: the middle vertex would be zero). The order g_1 = q_p', g_2 = q_p is possible. Auditor's argument for it (hypotheses of R167: p != p' rank-2, p' != q_p, p != q_p', q_p != q_p', all three groups of the segment free type c): write j = j_p, j' = j_p'. v_1 agrees with v_0 outside j' (group g_1 = q_p' has index j'), so supp v_1 is inside {i_p, j, j'}; v_1 agrees with v_2 outside j (g_2 = q_p), so supp v_1 is inside {i_p', j', j}; i_p != i_p', and i_p is not j or j' as an SDR index of another group, so supp v_1 is inside {j, j'}. Then supp v_0 = supp v_1 minus j' up to the coordinate j', and j' is not in Pi_p = {i_p, j} (j' != j; j' != i_p because p is not q_p'), so supp v_0 is inside {j}; it is nonzero, so the cell of p at v_0 has b-vector in <e_j>: degenerate. Symmetrically supp v_2 = {j'} and the cell of p' at v_2 is degenerate. So neither p nor p' takes its end of the segment, exactly as in the length-1 case, and the two free groups are oriented freely (three vertices, two edges, no end taken). Example (d = 4): Z = {(0,2,2), (0,3,7), (1,1,6), (1,2,4), (2,0,5), (2,1,1), (3,0,0), (3,4,3)}, p = 0 on {0, 2}, p' = 3 on {3, 1}, groups 1 and 2 of type c; b-supports along the segment: cell (0,2,2): {2}; group 1 = q_p': (1,2,4): {2}, (1,1,6): {1,2}; group 2 = q_p: (2,1,1): {1,2}, (2,0,5): {1}; cell (3,0,0): {1}. Data: 52 length-2 segments between distinct rank-2 groups without owner relation in the auditor's sample, all in the crossed order, all with both ends degenerate.

3. R167, step (3), last sentence ('the unpicked x has b_x and c_x both taken only if q_p forces toward both b_x and c_x'): incomplete as worded. When q_p has type b and a non-vanishing cell w of q_p shares b_x (cross-type contact), b_x is taken by w directly, not by a forcing in H_c'; this is the main case of R165 (q_p forced toward c_x through w is impossible by the chain argument, through w' leaves b_x free), and that argument carries over unchanged because it only uses supp c_x inside {i, j}, Lemma S and R158. With this reading, and with Lemmas C and D of the first item of run 176 for cycles and vanishing cells (R167 says itself that these steps are 'the same sketched steps as R165'), the auditor found no further gap in the sketch; steps (1) and (2) (lengths 0 and 1) were checked line by line. Not written out by the author or the auditor: the simultaneous orientation of a component of H_c' containing several rank-2 edges separated by forced groups (it follows from R158's two-forced-ends argument applied between consecutive forced groups, but there is no written proof).

4. Tests of R167 as a statement: the rule (typed groups: non-vanishing non-bad cell; rank-2 group with a degenerate cell: the other cell; otherwise any cell) yields a PIM in all 9318 sampled solutions without owner relation (d = 3, 4: 8022; d = 5: 1296; 2 to 4 rank-2 groups); no rank-2 group has two degenerate cells; a value shared by two rank-2 groups always has the same owner and two degenerate cells (3078 of 3078). Complete search: no solution without owner relation on 3150 random supports without PIM (tight or not).

5. Remark for the later rounds (not a finding against rounds 749, 750): tightness is needed as soon as owner relations are allowed. The non-tight support Z = {(0,0,0), (0,1,1), (1,2,2), (1,3,3), (2,0,1), (2,1,0)} (d = 3, no PIM) has reduced C712 solutions with groups 0 and 2 of rank 2 on the same plane {0, 2} (mutual owners) and group 1 of either type. So any proof for owner cycles (R169 onward) must use tightness in an essential way; all 27 sampled solutions without PIM are of this non-tight mutual-owner kind.

Verdict. R166: second AI audit: no gap found. R167: second AI audit: gap repaired for the missing length-2 case and the contact wording; the proof remains a sketch for the simultaneous orientation with several rank-2 edges (stated above), so R167 should stay PENDING AUDIT with that step marked as not written. Data of rounds 749, 750 (r749_*, r750_*, C717, F090, census) not reproduced.

## Auditor revision (2026-12-12, run 177: second AI audit of rounds 751 to 753)

Scope: Lemma S2, the rules V3 / V4 and F091 (round 751), the reading of round 752, and R168 (round 753). The SAT enumerations of rounds 751 to 753 were not re-run; the statements were tested with the auditor's own complete solver (audits/scripts/audit_slice_strength_fq_r751_753.py). Two inline notes were added in round 753; no original text was changed. Statements unchanged.

1. Completion of Steps 2 (b) and 4 of R168 (vanishing cells of q'). Let w in p' be a killer with b_w = b_x (vector on <e_j>) and q' of type b (index k) with cells u at c_w and u' at c_x. Since c_x lies in {i, j} and k is not in {i, j}, the carrier of q' at k is u: b_u[k] c_w[k] != 0, so u is non-vanishing and k is in supp c_w. If u' were vanishing (b_u' = 0), the (k, l) pairing of q' for l != k would give c_w[l] = 0, so c_w = <e_k>; then on M_p' the carrier at j must be w-bar (b_w[j] c_w[j] = 0), the carrier at k must be w-bar (b_w[k] = 0), so b_wbar and c_wbar both contain j and k, and the (k, j) entry has b_w[k] c_w[j] = 0 against b_wbar[k] c_wbar[j] != 0: contradiction. So u' is non-vanishing, the two c-vectors of q' agree outside k, c_x = <e_j> and c_w = {j, k}, as Step 2 (b) asserts. Neither cell of q' is bad (a bad type-b cell has its c-vector on the index of a type-c group, and neither j nor a subset of {j, k} of size 2 is such a vector). So q' is free in every killer configuration (dual statement for the other killer shape). Test: 152 killers in the sample, q' free in all, shapes of w and w-bar as in Step 4 in all, w-bar degenerate for p' in all, at most one killer per solution.

2. The open step of R168 (orientation compatibility). Step 2 and Step 5 exclude that a value of x is FORCED to be taken, except by a killer. They do not show that the free typed groups holding the values of x (q' itself, or typed groups of either type) can be oriented away from x in a way compatible with the R158 orientation of the rest and with the cell of p' chosen by R164/R165. That admissible picks surrounding x exist is confirmed: in 1123 of 61834 sampled solutions with a degenerate x (d = 3, 4, 5), some pick 'typed groups on non-vanishing non-bad cells with distinct values, p on y, p' on its V5 cell' has both values of x taken; in 43 of them both values of x are held by typed cells, in 3 of these neither holder is q'. In all 1123 a perfect induced matching that leaves a value of x free also exists, so the statement of R168 is not in doubt in the sample; what is missing is the argument. The same remark applies to Step 4 (the typed neighbours of w and of x must be oriented compatibly) and to Step 1 when p has no degenerate cell (R164 / R165 are stated for a typed owner; p's owner is p'). The research session found this gap itself later (F109, finding A1, rounds 834 to 839) and claims a repair in R204 / R205 (walk lemma: the maximal walk of free groups from a value of the j-cell can be reversed). R204 / R205 are PENDING AUDIT and were not audited in this run; until they are, R168 is a sketch with this step open.

3. Checked without finding: Lemma S2 (the planes {i, j} and {j, k} meet in <e_j>; 37171 shared values, all with support {j}); Lemma S in the form used (b_x = <e_j> implies c_y = <e_i> and j in supp c_x: direct from the carrier at i and the (i, j) pairing on M_p, no typed owner needed); at most one degenerate cell in p and in p'; y shares no value with p'; no non-vanishing typed cell has cross contact with p; Step 3 (uses value degree <= 2 and linearity of the support); Step 4 shapes; every cell w of p' that cannot be completed to a PIM with y for a reason located at x is a structural killer. F091: a tight d = 3 support with a killer where the greedy rule (both groups on their non-degenerate cell) fails was found independently: Z = {(0,1,2), (0,3,0), (1,0,3), (1,2,2), (2,1,3), (2,4,1)}, group 0 on {0, 2}, group 2 on {2, 1}, group 1 of type b. The greedy rule fails exactly in the solutions with a killer (152 of 152, and in no other).

4. R168 as a statement: rule V5 gives a PIM in all 65372 sampled solutions of the R168 setting (d = 3: 53694, d = 4: 9090, d = 5: 2588; up to 40 solutions per case at d = 3); a complete search over all R168 cases on 440 supports without PIM (d = 3, 4, 5; tight and non-tight) finds no solution. Note that R168 is stated without a tightness hypothesis and the test did not need one.

Verdict. Lemma S2, F091, Steps 1 to 4 as local statements: second AI audit: no gap found (one vanishing-cell case written out, item 1). R168: second AI audit: OPEN GAP as a written proof at this point of the file (orientation compatibility, item 2; known to the research session as F109 / A1, claimed repaired by R204 / R205, not yet audited); no counterexample found.

## Auditor revision (2026-12-12, run 177, second item: second AI audit of round 754)

Scope: R169, R170 and the Corollary of round 754. No original text changed; the data runs r754_* were not re-run.

1. Reading note on the decoupling step of R169 and R170 (1). 'R166 segments have length 0' covers walks whose interior groups are all free. A walk of typed groups between two rank-2 values whose interior contains non-free groups is not a segment in the sense of R166 and needs one more line: let g_t be the non-free group nearest to the end v_0 and g_s the one nearest to the end v_k. By (F3) a forced group pointing toward an end through free groups would put its index into a rank-2 vector, i.e. into I_P: impossible. So g_t is forced away from v_0 and g_s away from v_k; for t = s this is a contradiction, and for t < s two consecutive non-free groups are forced toward each other through free groups, which is a configuration of typed groups only and is excluded by the Hall argument of R158 (Auditor revision of run 175). With this line the sentence 'typed edges never lie between two rank-2 edges' holds for all walks. Test: no typed group has its two cells at values of rank-2 cells on its edge side (0 of 42470 solutions), and F = PIMs of Z_P in all of them.

2. Checked without finding: the enumeration of 'L nonempty' (35 labelled linear sharing patterns of the four cells; L is empty exactly for the crossed four-share); the crossed four-share is not tight over Q (the four equations give beta_0 = beta_1 and gamma_0 = gamma_1) and tightness (existence of injective u_1, u_2, u_3 with u_1 + u_2 + u_3 = 0 on the support) passes to subsets; restriction to (P, I_P) satisfies the four rules; cells of different owner cycles share no value.

3. Tests (audits/scripts/audit_slice_strength_fq_r754.py; d = 3, 4, 5; tight and non-tight supports; 42470 solutions in which every rank-2 group lies on an owner cycle, 5183 of them all rank 2): F = set of PIMs of Z_P in all; F empty in 628 solutions, all on non-tight supports (620 of them the crossed four-share of a mutual pair); on tight supports F is never empty; no crossed four-share inside a tight support among 20000 random supports.

Verdict. R169, R170, Corollary: second AI audit: no gap found (sketch level: the orientation of the typed part relies on R158; one line added in item 1).

## Auditor revision (2026-12-12, run 178: second AI audit of rounds 755 and 756)

Scope: structure lemma S1 to S3, Theorem R171, the Corollary (C718 and the all-cycle case), the rule RC5 and the sketch R172, the logic of R173. No original text changed; two inline notes added (after R171, after R172). Not re-run: all experiments/s22 programs of the two rounds (r755_*, r756_*), the coverage table of round 755, the d = 6 census of R173.

1. Structure lemma: complete check. One rank-2 group with cells x, y and vectors on {i, j} has 2^8 zero patterns; exactly 7 satisfy the diagonal carrier at i and j and the pairing rule at (i, j), (j, i). On all 7: S1 in its four forms (also when the vector 'supported in {i}' is zero, which then cannot happen), S2 and S3 hold. Moreover the group has an i-cell if and only if it has a j-cell (the seven patterns have either no vector on a single index, or exactly one i-cell and one j-cell, in different cells). So 'the non-i-cell' is the j-cell whenever an i-cell exists, and 'the non-j-cell' is the i-cell whenever a j-cell exists.

2. R171: no gap found, with the hypothesis made explicit that the support is linear. Uses of the hypotheses, in the order of the proof: (i) rank-2 cells are non-vanishing (F1), so a shared value has a nonzero vector in both planes; (ii) m >= 3 and distinct SDR indices: two planes of the cycle meet in at most one index, and only for cyclically adjacent groups; (iii) S2 and S3 for the unpicked i-cell; (iv) linearity: the only pick that can share a value with the unpicked i-cell u of p_t is the pick of p_{t-1}, and one cell shares at most one value with u. Without (iv) the statement is false: the example of the inline note (six cells, b_v = c_v = e_v, M_t = E_tt + E_{t+1,t+1}) satisfies the four rules and has no perfect induced matching. That example is not tight and not linear, so nothing downstream is affected.

3. Corollary (C718): no gap found, relative to R169 and R170 (audited at sketch level in run 177). The perfect induced matchings of Z_P are the products of those of the single owner cycles because cells of different cycles share no value; 2-cycles use tightness through 'L nonempty', longer cycles use R171.

4. R172 is a sketch, and is recorded as such: second AI audit: OPEN GAP as a written proof at this point of the file. Besides the steps the author lists as sketched, two sentences are false as written (inline note): the shielding of (a) does not exclude a free typed group g = q_{q_p} joining the j-cell of p to a cell of its owner, and the j-cell of (c) does share values with typed groups. What is proved in (a) is: no non-vanishing typed cell has cross contact with a group whose owner is rank 2 (0 in 165575 such groups), no forced group propagates to its values, and a free typed group joining a value of p to a value of another rank-2 group p' is g = q_{q_p} with p' = q_p (1333 of 1333). (b) holds as stated (a value shared with a rank-2 owner, not mutual, sits in the j-cell of the child and the i-cell of the owner: 56604 of 56604). The missing argument is the simultaneous orientation of the typed groups away from every unpicked j-cell (the same open step as in R168; the research session's F109 / A1, with R204, R205, R214 as claimed repairs in proofs/LEMMA_F_PROOF_CLAUDE.md, which this pass did not read).

5. RC5 as a statement: no counterexample. Implemented from the text (non-j-cell for leaves and for groups with a rank-2 owner; non-i-cell on cycles of length >= 3; all choices on 2-cycles; for a non-leaf group with typed owner q the non-i-cell if its i-cell shares a value with the j-cell of a child while q has cells at the two other values, otherwise the non-j-cell; 'either cell' read in every possible way) and compared with the feasible set F (rank-2 choices that extend to a perfect induced matching with typed groups on non-vanishing non-bad cells), on tight supports, with random case assignments having any number of rank-2 groups: RC5 meets F in 194293 of 194293 solutions (d = 3, 4), 5030 of 5030 (d = 5), 404 of 404 (d = 6); 27348 of them contain an off-cycle owner chain of two rank-2 groups; 190 killers. In solutions without a 2-cycle every reading of 'either cell' lies in F (the rule is deterministic up to irrelevant choices there). R171 on 6978 owner cycles of length 3 or 4: the rule never fails; picking the i-cell in one group of the cycle keeps a perfect induced matching of the cycle's cells in 8012 of 20970 cases (the author's 124 of 3380 is for his sampler; the rule is not vacuous in either count).

6. R173: the counts 93255 (partial matchings of the 12 cells with no pair inside a group: inclusion-exclusion over the involution numbers) and 29 (orbits under the group of order 2^6 6! = 46080, equal to the number of disjoint unions of paths and cycles, a double edge counting as a 2-cycle, on 6 vertices) are confirmed by hand. The census itself is not reproduced; the deduction 'Lemma F for d = 6' rests on R149 and on the soundness of the zero-pattern certificate of R160 (run 175: rules sound, census not reproduced).

7. Negative check of round 755 (the skeleton alone is not enough): reproduced qualitatively with an own sampler: supports with values shared only between cyclically adjacent groups that are tight without a perfect induced matching: 551 of 1500 (d = 3), 535 of 1500 (d = 4), 409 of 1500 (d = 5).

Tests: audits/scripts/audit_slice_strength_fq_r755_756.py (t0 structure lemma; t1 the non-linear example; t2 sampled solutions; t3 negative check). Details and commands: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 178.

Verdict. Structure lemma, R171 (linear supports), Corollary: second AI audit: no gap found. R172: second AI audit: OPEN GAP as a written proof in this file (sketch; items 4, 5); the rule RC5 itself survives every test. R173: logic no gap found; computation not reproduced.

## Auditor revision (2026-12-12, run 178, second item: second AI audit of rounds 757 to 768)

Scope: the statements with a proof in rounds 757 to 768: the reformulation of round 760, the image-level deletion lemma and the algebraic remark on the spurious pattern (761), the Sylvester rule R174 (766), the rank rules and the corrected normal form (767), the reformulation of the |K| = 1 case (768). Round 757 is a pointer to proofs/LEMMA_F_PROOF_CLAUDE.md (not read). All data lines, the CEGAR and Groebner runs and the author programs of rounds 759 to 768 were NOT reproduced or read (except r761_pivot2.py, read to see what its counter means). No original text changed; two inline notes added (rounds 759, 761).

1. ERROR in round 761, 'special cases' of the image-level deletion lemma (pivot and extended pivot). Let the slices be E_ll (l != k) and X with X[k,k] != 0. With P = I - sum_m (X[m,k] / X[k,k]) E_mk and Q = I - sum_m (X[k,m] / X[k,k]) E_mk (sums over m != k) one has P E_ll Q^T = E_ll for l != k and P X Q^T = X[k,k] E_kk + S, where S lives on the coordinates other than k and S[m,m'] = X[m,m'] - X[m,k] X[k,m'] / X[k,k]. The claim of the round needs S diagonal, which is not implied by 'X has no nonzero off-diagonal entry outside row and column k'.
   Corrected statement. Let X[k,k] != 0. The tensor with slices E_ll (l != k) and X is equivalent to <r> if and only if S is diagonal off row and column k, that is: X[m,m'] X[k,k] = X[m,k] X[k,m'] for all m != m' outside k. In particular, when X has no nonzero off-diagonal entry outside row and column k, the condition is X[m,k] X[k,m'] = 0 for all m != m' outside k (for example: row k or column k of X vanishes off the diagonal).
   Proof. If S is diagonal, subtracting S[l,l] E_ll from the slice X[k,k] E_kk + S (a change of A) gives X[k,k] E_kk. Conversely, if the tensor is equivalent to <r>, the slice space V = <E_ll (l != k), X[k,k] E_kk + S> equals P' Diag Q' for invertible P', Q', so for every invertible M_0 in V the matrices M_0^{-1} M (M in V) commute. An invertible element is M_0 = c X[k,k] E_kk + S' with c != 0 and S' = c S + diag(a) invertible on the other coordinates. For l != m outside k, N_l = M_0^{-1} E_ll = (S'^{-1} e_l) e_l^T and N_l N_m = (S'^{-1})[l,m] (S'^{-1} e_l) e_m^T, N_m N_l = (S'^{-1})[m,l] (S'^{-1} e_m) e_l^T; these two rank-one matrices have different row spaces unless they vanish, so S'^{-1} is diagonal, hence S' and the off-diagonal part of S vanish. QED.
   Counterexample to the original sentence: r = 3, k = 0, X = E_00 + E_02 + E_10 (zero outside row and column k, so it also contradicts the plain 'pivot trick' as described in F094), rank X = 2 and rank(E_00 - X) = 2, so X and Y = E_00 - X are admissible group matrices; S[1,2] = -1. Over F2 the complete search over GL_3(F2) x GL_3(F2) finds no simultaneous diagonalization for exactly the 28 of 64 matrices X with the hypothesis that violate the corrected condition (16 of them with rank X <= 2 and rank(E_kk - X) <= 2); over F3 the commutation test agrees with the corrected condition for all 729 such X.
   Effect: none on registered results. F094 quotes the pivot counts (163 of 959, 361 of 1014) as 'covered' cases; the program r761_pivot2.py counts the hypothesis only, so those cases are not verified deletions. The image-level analysis was withdrawn by the author for another reason (F096).

2. Round 759 normal form: the error is the author's own finding (round 767, F096); an inline pointer was added at the place of the error. The corrected normal form of round 767 (M_p + N_p M_q = D_p with D_p = sum_k (A_R^{-1})[p,k] E_kk, a basis of the diagonal matrices) was rederived: no gap found.

3. Round 760 reformulation (codimension-one Lemma K <=> nu_ind >= r): no gap found, conditional on Lemma F for the supports Z - G_p (R172 is a sketch with an open step, see the first item of run 178; Lemma F for d - 1 <= 6 rests on the computer checks R160, R173). Both directions checked: a PIM of Z - G_p is an induced matching of Z of size r because the cells of p have an unused a-value; conversely an induced matching of size r = d - 1 misses exactly one group p and is a PIM of Z - G_p, which gives Q(Z - G_p) >= r by the monomial restriction. Only the direction 'Lemma K implies nu_ind >= r' uses Lemma F.

4. Round 761, image-level deletion lemma (first sentence) and the remark on the spurious pattern: no gap found. Round 766, Sylvester rule R174: no gap found (rank(B W C^T) >= rank(B W) + rank(C) - 4; e_k lies in the column space of B and of C; if rank B <= 2 all b_i lie in <e_k, w>). Complete check over F2 for r = 3: among the 204480 solutions (b_1, c_1, ..., b_4, c_4) of M_p + M_q = E_kk, none has rank B + rank C > 5 and none violates the pattern rule. As the registry row says, only the lemma stands; its use for Lemma K was withdrawn in round 767. Round 767 rank rules: no gap found.

5. Reading note on round 768 (reformulation of |K| = 1): 'a full restriction of the support Z' in which p and q are merged' is a restriction of the WEIGHTED tensor (cells of q with coefficient N_p); over F2 this is the support tensor, over other fields the weight cannot in general be absorbed, so 'Lemma F with merged groups' must be formulated for tensors with nonzero coefficients on a support (Lemma F for two-cell groups is insensitive to this, a merged-group version need not be).

Tests: audits/scripts/audit_slice_strength_fq_r757_768.py (t1 pivot over F2 by complete search; t2 pivot over F3 by the commutation criterion; t3 Sylvester rule over F2). Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 178, second item.

Verdict. Round 760 reformulation (conditional on Lemma F), image-level deletion lemma, R174, rank rules and corrected normal form of 767: second AI audit: no gap found. 'Special cases' sentence of round 761 (pivot, extended pivot): ERROR, corrected statement with proof in item 1; no registered result depends on it.

## Auditor revision (second AI audit, run 316, 2026-12-20): lines 1 to 140, pass 2

No statement is changed. One note (MINOR, citations). The published version of Brand, Kaski, Wang ("Partition Rank
and Algebraic Circuit Lower Bounds", ESA 2026, LIPIcs 388, Article 63) was read this run through a fetch agent
(machine report, not by the auditor directly). In that version the numbering differs from the one used at the top
of this file: the upper bound S_{d-1,1} <= hs(supp f) is Lemma 10, the lower bound S_{d-1,1} >= hs(max supp f)
is Lemma 11, the hitting-set reduction (sets of size d - 1, d >= 3, S'_i = S_i + {q + 1 - i}, q = n + m, sets
listed along a linear extension of the componentwise order) is Lemma 12 and the vertex-cover reduction
(d >= 4, q = 2n, monomial X_u X_v X_{q+1-u} X_{q+1-v}, padding by fresh variables per edge for d >= 5) is Lemma 14;
"Lemma 7, 8, 9, 10" of this file are these four (presumably the arXiv numbering, not checked). The constructions
agree with the descriptions in the self-audit of round 521, and Section 3 of the paper does assume characteristic
zero, as stated here. The orientation of the Gale order in the paper ("max supp") could not be compared reliably
with the orientation of the Lemma of this file (minimal elements for sorted index sequences); this does not
matter for R092 / R093, whose supports are antichains.

## Auditor revision (second AI audit, run 317, 2026-12-20): lines 141 to 336, pass 2

No statement is changed. One note (MINOR, citations). Rounds 538, 539 and 541 quote Blaeser, Ikenmeyer, Lysikov,
Pandey, Schreyer as "SODA 2021, Theorem 1.4 / 5.1", "Section 5", "Lemma 5.3". The arXiv version
(arXiv:1911.02534v1) was read this run through a fetch agent (machine report, not by the auditor directly, and
only the introduction and the end of the paper verbatim). There the slice rank hardness is Section 8.1, without a
numbered theorem; the Tao-Sawin statement, the vertex cover lemma and the antichain labelling are Lemmas 8.1,
8.2, 8.3 (round 543 already uses "Lemma 8.1"). The introduction poses the problem for T in F^n x F^n x F^n with
no hypothesis on F and describes the reduction from bom-SAT (every variable three times, once in a 3-clause and
twice in 2-clauses), as in round 541. The numbers "5.x" are presumably those of the proceedings version (not
seen). The field-independence used in the Corollary of R094 (round 539) is therefore supported by the problem
statement and the introduction; Section 8.1 itself has still not been read verbatim by any auditor run.
Details and the new tests (R094 at slice rank 3, R097 at d = 4, n = 3, cover 3: no mismatch in 6000 + 6000 cases
over F_2): audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass 2 sections of run 317.

## Auditor revision (run 318, 2026-12-20, recurring audit session, pass 2 of rounds 551 to 572)

No original text deleted; one bracketed annotation added in round 557 (statement of R101).

E318. (ERROR in a parenthetical remark of round 557; the theorem R101 itself is not affected.) The remark says
   '53/52 < 100/99 is smaller, so the NP constant stays 100/99 for all d >= 3'. Arithmetic: 53/52 = 1.01923...,
   100/99 = 1.01010..., so 53/52 > 100/99. Consequence: the first clause of R101 ('NP-hard within 53/52 - eps for
   d >= 4') is the stronger one, and the correct summary is
       NP constant 100/99 - eps at d = 3 and 53/52 - eps for every d >= 4
   for slice rank, partition rank (d >= 4) and slice strength S_{d-1,1}, conditional on the quoted statement for
   4-regular graphs (Chlebik-Chlebikova as quoted through arXiv:1612.00156 Lemma 3.5; NOT read by the auditor: the
   web fetch of arXiv:1612.00156 was refused in this run). The argument, checked: a connected 4-regular graph other
   than K_5 has a 4-colouring computable in polynomial time (Brooks, constructive); a K_5 component has cover
   number 4 and is removed, and a multiplicative gap alpha >= 1 survives the removal of a fixed additive part
   (if VC <= c then VC - 4k <= c - 4k, and if VC >= alpha c then VC - 4k >= alpha (c - 4k)); then the R101
   construction with d = 4 (value preserved: Sawin-Tao, R097, R099), and padding with private vertices for d > 4.
   The same constant transfers to the later results that only quote 'the R101 instances' at order d >= 4
   (R106 geometric rank of order d: round 570 says 100/99, which is true but weaker). The registry row R101 and
   papers/partition_rank_hardness.tex (table: '100/99; 1.36 for large d') state 100/99 for every d: true, not
   optimal; 53/52 could be stated for 4 <= d < d_0. No status changed.

Checked with no finding in pass 2 (details in audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md): R099, the factor-2 lemma
of round 553, R100, R102, R103, R104, the restriction-of-scalars lemma, R106 (round 571), the bound of round 572,
the repair G1 and the auditor note N6 of run 164 (N6 rederived line by line and tested by brute-force counts).
G2 of run 164 (clause 'c < 1.36' for 3-tensors in the Corollary of R104 and in R105) is still an OPEN GAP.


## Auditor revision (second AI audit, run 319, 2026-12-20, pass 2): lines 498 to 588 (rounds 573 to 583: R107 to R112)

Original text is kept; one annotation was appended in place (round 580, after the definition of h*(G)). Details and
tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass 2 of run 319),
audits/scripts/audit_slice_strength_fq_r573_583_pass2.py.

M1. (MINOR, rounds 580 to 583; no theorem affected.) The quantities written h*(G), Q~(T_G) and SR(T_G (x) T_G)
   depend on the proper 3-colouring used to build T_G, not on the graph G alone, because the colouring decides
   the part of each private index. Two exact examples.
   (a) Path v0 v1 v2 v3 v4. Colouring (X, Y, Z, X, Y) (the example T of round 580): h* = 3/2 (N1 of run 165).
       2-colouring (X, Y, X, Y, X), all private indices in Z: the Y-part has only the two indices v1, v3, so
       H(P_Y) <= 1 for every P, and the uniform P has marginals (1/4, 1/2, 1/4), (1/2, 1/2), uniform on 4:
       h* = 1, so Q~ = 2 = VC against 2^{3/2}. The slice covers of the squares are 6 and 4.
   (b) C_6. Cyclic colouring: h* = 1 + h(1/3) = log2 3 + 1/3 (round 582). 2-colouring: the X- and Y-parts have
       three indices each, so h* <= log2 3, attained by the uniform P: Q~ = 3 = VC against 3.78. The slice
       covers of the squares are 12 and 9.
   Reading: every statement of R110, R111, R112 is about a tensor (a coloured graph) and is correct as such. The
   data lines of rounds 580 to 583 that name a graph only ('paths P_k', 'C3, C6, C9', the registry sentence
   'h*(C_{3k}) = log2 k + h(1/3)' in row R112) are for the colouring i -> i mod 3 along the path or cycle
   (K_{3,3}: its 2-colouring); the proof of the cycle formula uses this ('rotation by three positions preserves
   each part'). The observation of round 582 that SR(T_G (x) T_G) is not a function of VC(G) and |E| has (a) as its
   smallest instance: the same graph with two colourings.

Checked with no new finding in pass 2: R107 and R109 with the repair G3 of run 164 (the piece analysis was turned
into an exact count of Z(F_q), which agrees with counts from the definition for q = 2, 3, 5, 7 on 120 instances,
and whose degree in q is N - VC(H) on all of them), F038, R108, round 579 (with M9 of run 164), R110 (ii), R111
(conditional on the quoted theorems, still not read by any auditor run), R112 (digit argument rederived; padding
formula tested with the triangle tensor), the cycle formula, the lemma of round 583 (63 pairs), N2 of run 165.

## Auditor revision (second AI audit, run 320, 2026-12-20, pass 2): lines 589 to 665 (rounds 584 to 591: R113 to R117)

Provenance: recurring audit session (an AI session of the same family as the author; not the independent human
review required for PROVEN). No statement and no earlier text changed; notes only. Details and tests:
audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 320), audits/scripts/audit_r585_r648_subrank_exact_pass2.c,
audits/scripts/audit_r590_psi_lt_2vc_pass2.py.

P1 (round 585, case (c), and the annotation of run 165 that (L) is false over F_2). Both now have a check that does
not use a SAT solver. For an r x r x r tensor T over F_2, Q(T) >= r - 1 holds iff there are an (r-1) x r matrix A
with independent rows, a vector u != 0 and rows B_b such that the vectors w_ab = B_b (sum_i A_ai T_i) satisfy
w_ab in {0, u} for a != b and w_00, ..., w_{r-2,r-2}, u are linearly independent (u spans the orthogonal of the row
space of C; C is then the dual basis). This search is exhaustive and small. Results: (i) r = 3, all 512 cases of
(c): Q >= 2. (ii) r = 4: all 60 triples (p0, q0, s0) of nonzero vectors with pairwise disjoint supports and all
4096 choices of (p1, q1, s1), 245 760 cases (the author's run covers 8192, two patterns up to symmetry): Q >= 3 in
every case, each witness verified from the definition. (iii) The R138 tensor A = <5> + S mod 2 (25 cells):
Q(A) >= 4 is false over F_2 and Q(A) >= 3 is true (already on the coordinate restriction deleting index 0 in
every factor). So Q_F2(A) = 3 as R138 states, and the target lemma (L) of round 585 is false over F_2; the words
'if its SAT computation is right' in the verdict of run 165 can be dropped for F_2. Other fields: not tested.

P2 (R116). The stratification of V(grad f_H) was confirmed by exact point counts over F_2 and F_3 on 3-partite
and 4-partite hypergraphs with psi(H) < 2 VC(H) (all with VC = 2, psi = 3), the case pass 1 had left to the
combinatorial formula. Smallest example: parts {a1, a2}, {b1, b2}, {c1, c2}, edges a1b1c1, a1b1c2, a1b2c1, a2b1c1:
VC = 2 (cover {a1, b1}), psi = 3 (cover {a1, b1, c1}, every edge meets it twice), so R116 gives str(f_H) = 2 = VC.

Still open from pass 1: Corollary of R115 in the form 'every fixed q >= q_0' (OPEN GAP; repairs G1 (a), (b) of run
166 stand); the hardness theorems for vertex cover on k-partite hypergraphs behind R114 to R117 remain unread by
any auditor run (a fetch of arXiv:1105.4175 was refused again in this run).

Verdict (pass 2). R113 (equivalence, cases (a), (b)), round 586 (r = 3), R114 with the repair G1 of run 165, R115
(two-sided bound), R116, R117: second AI audit: no gap found. Corollary of R115: unchanged (gap repaired in forms
(a), (b); original form OPEN GAP). Not PROVEN.

## Auditor revision (second AI audit, run 321, 2026-12-20): pass 2 of lines 666 to 789 (rounds 593 to 610)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). No statement changed; notes only. Details and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of
run 321; programs audits/scripts/audit_r594_chow_2x2x3_pass2.c, audits/scripts/audit_r596_r610_pass2.py.

P1 (auditor data for C594, round 594). Chow(f_T) = R(T) for all 4095 nonzero 2 x 2 x 3 tensors over F_2
(exhaustive, formal polynomial identities, no solver): 63 of rank 1, 1050 of rank 2, 2982 of rank 3.
P2 (auditor data, rounds 598 to 600). Q_{F_3}(T_H) = 1 for every pairwise intersecting support H in [2]^3
(exhaustive through the reformulation of round 599), in agreement with R119.
P3. The repair G2 of run 167 (R121 (c) at every order) has now been read a second time, by another run of the
same audit session: no gap found; its two inequalities were also tested on small hypergraphs.
N2 (reading note, round 609 (2)). 'restrict each factor of the target to the annihilator' means: compose with
a corank-one quotient of the target factor that kills the image of the slice vector.

Verdict: second AI audit: no gap found (pass 2). Not PROVEN.

## Auditor revision (second AI audit, run 323, 2026-12-20): pass 2 of lines 896 to 1011 (rounds 627 to 637)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). No theorem changed. Three bracketed annotations were added to data sentences of rounds 628, 629, 630
(original text kept). Details and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 323; programs
audits/scripts/audit_r627_r630_pass2.py, audits/scripts/audit_r630_pointcount_pass2.c,
audits/scripts/audit_r631_r637_pass2.py.

E323 (ERROR in data sentences of unregistered rounds; no consequence for F052, F053 or any registered result).
(i) Round 629: 'Q is below sr in 54 cases' and '25 [cases] where neither sr ... can certify Q'. The exception of
round 628 (Q = 3 = nu = tau, nu_ind = 2) is one of these 25 supports (case 3 of r630_gr.txt), so the counts are 53
and 24; on the exception sr certifies Q. (ii) Round 630: 'the F_13 analytic rank exceeds nu_ind = Q on every case'
fails on the same support (2.692 < Q = 3). (iii) Round 628: '177 further supports, Q < nu in 6, total 239 of 240'
does not match the stored outputs (181 further cases, Q < nu in 19, total 243 of 244).
P1 (auditor data, round 627). Q = 2 for e000 + e111 + e222 + e102 and for e000 + e111 + e222 + e012 confirmed over
F_2, F_3, F_5, F_7 by an exhaustive search over all frames of the first factor (no SAT, no slice-space argument);
facts (a), (b) of round 629 confirmed the same way over F_2 to F_11.
P2 (auditor data, round 628). The exception support is tight (exact linear algebra; pass 1 had not checked it), as
are all 231 sample supports.
P3 (auditor data, round 630). On the 25 supports the ratio |V(F_p)| / p^(N - tau) stays between 2 and 12 for
p = 7, 11, 13, 17, 19, 23, which is what dim V = N - tau predicts; this is numerical support for GR = tau, not a proof.
P4 (auditor data, R134). First machine test, at toy size n = 4, eps = 1/2 (r0 = 2, l = 2): the bad event of (*)
(a pencil of 4 x 4 slices containing a nonzero matrix of rank <= 2 over the algebraic closure, decided by gcd of
the 3 x 3 minors) has frequency between 1.0 and 2.5 times p^-3 for p = 2 to 11 (4000 samples each), so the bad set is proper and the bound D / q is
far from sharp there; it is detected on 300 of 300 planted tensors with dim X_2 = 3. For n = 3, eps = 1/3 the bad
event always holds (l = 2 > (n - r0)^2 = 1), so the hypothesis n >= n0(eps) is necessary for this proof; the exact
condition is n - floor(eps n) <= (n - floor((1 - eps) n))^2, true for all n >= 4, 9, 16, 81 at eps = 1/3, 1/4,
1/5, 1/10.

Verdict: F052, F054, R130, R131, R132 with the corrected proof of R114, R133, R134: second AI audit: no gap found
(pass 2). R133 remains conditional on the cited linear Cauchy-Davenport theorem (not read; tested exhaustively by
run 169 in three small fields). Not PROVEN.

## Auditor revision (second AI audit, run 324, 2026-12-20): pass 2 of lines 1012 to 1130 (rounds 639 to 650)

Provenance: recurring audit session (same family as the author; not the independent human review required for
PROVEN). No theorem changed, no error found. One bracketed annotation was added at the first bullet of round 649
(original text kept). Details and tests: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, passes of run 324; programs
audits/scripts/audit_r639_r644_pass2.py, audits/scripts/audit_r648_q_fp_pass2.c,
audits/scripts/audit_r645_r650_pass2.py.

P1 (note on R135). Lemma A uses only (T1) and (T2), not tightness: it holds on all supports of [3]^3 and
[3] x [3] x [4] with (T1), (T2) (exhaustive; many of them are not tight). Lemma B was confirmed universally in the
format 2 x 2 x 2 over F_2 and F_3 (no star-form tensor is in the orbit of <2>). So R135 holds for every support
with (T1) and (T2).
P2 (note on F055). The cancellation works for arbitrary nonzero coefficients t_1, ..., t_5 on the cells
(0,2,3), (0,4,1), (1,3,1), (2,4,0), (3,0,1): replace a_0 - a_1 by t_3 a_0 - t_2 a_1; the restriction is
diag(t_5, t_4, t_1 t_3). So Q = 3 > nu_ind = 2 for every tensor with support H over every field.
P3 (new datum for rounds 649, 650; not a correction). Over F_3 the R138 tensor A = <5> - S (mod 3) has Q(A) = 4.
Witness (rows are functionals on F_3^5, coordinates e_0..e_4):
  alpha = (0,0,1,0,1), (0,0,2,0,1), (0,2,0,1,0), (1,1,2,0,2)
  beta  = (0,2,2,1,2), (0,0,2,0,1), (0,0,0,2,0), (1,0,0,0,0)
  gamma = (0,1,0,0,0), (0,1,2,0,2), (0,1,0,2,0), (1,0,0,0,0)
give (alpha (x) beta (x) gamma) A = <4> over F_3 (verified from the definition of A). Q(A) = 5 is excluded (the
slice span of A contains one rank-one point). The exact search (all 121^3 triples of kernel lines) finds 6
triples; the same program finds none over F_2 (third confirmation of Q_F2(A) = 3). Consequence: over F_3,
Q(W (+) A) = Q(W) + Q(A); the superadditivity of R138 is specific to F_2 for this tensor, and C650 (and target
G1 of proofs/SUBRANK_GAIN_CLAUDE.md) remain open. Characteristic 0 is not decided by this.
P4 (note on R136). With an exact solver on 75 formulas (19 unsatisfiable): OPT = sum 2 k_x iff satisfiable, and
on every unsatisfiable instance tested OPT = sum 2 k_x - 1.

Verdict: R135, F055, R136, R137, the proved cases of round 647, R138 (over F_2): second AI audit: no gap found
(pass 2). Not PROVEN.



## Auditor revision (run 326, 2026-12-20): pass 2 of rounds 661 to 672

Second AI audit, pass 2 (details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 326). No statement of a registered result is changed; two bracketed annotations were inserted (rounds 662 and 664); no original text was deleted.

E326 (ERROR in a remark of round 662, F059; no consequence). The sentence 'On the R136 gadgets mu equals sum_x 2k_x for every formula' is false: with the definition of that paragraph, mu = alpha(Gamma), and alpha(Gamma) >= sum_x 2k_x + 1 on every gadget with a clause (construction in the annotation). Checked on gadgets built from the definition of round 644: one clause, 13 cells: sum 2k = 6, nu_ind = 6, alpha = 7; two clauses: sum 2k = 12, nu_ind = 12, alpha = 13 and 14. The conclusion of F059 needs only mu >= sum 2k_x and is unaffected.

M326 (MINOR, round 664). 'Every centre has three non-centre neighbours' presupposes a linear support; annotated. F060 is an exploration of the linear case and is unaffected.

P1 (note on R143). In the lower bound, 'a cell in the box of S would ... have degree 3' should read 'would have no private value' (it may share two values with the same cell of S); with the first hypothesis of the theorem this is the contradiction used. In the upper bound the three maps kill every cell of N[x], so they also restrict the tensor of the deleted support Z - N[x] onto <r-1>, and Z - N[x] satisfies the hypotheses; the induction can be applied to it directly.

P2 (machine tests of this pass, programs audits/scripts/audit_r661_r672_qf2_pass2.c and audit_r661_r672_pass2.py, written from the statements). R143 over F_2 on 80 random supports (15 with a doubled pair, 15 not tight): Q = alpha in all. The nu_ind facts (a), (b) of R145 at 2513 centres and those of R144 at 394 centres of 1146 random supports of value degree <= 2: no violation. R136 gadgets built from the definition (1 and 2 clauses): value degree 2, tight, in Z*, not in Z_cl. W8: Wagner graph, alpha = 3, nu_ind = 2, linear, not tight, Q >= 3 over F_2; the merged support of round 668 is the image of W8 under a: 3 -> 2, b: 2 -> 0 and has nu_ind = 2, Q >= 3. Example of round 671: the merge restriction (with a sign in odd characteristic) maps <5> - C onto <3> over F_2, F_3, F_5, F_7. The four kill triples of round 670 are the only ones. Claw lemma at r = 4 over F_2: 3977 random tensors <4> - C, all with Q >= 2.

Verdict: R143 (first hypothesis), R144, R145, claw addendum, pivot lemma, kill certificates, equivalence C669 <=> claw lemma: second AI audit: no gap found (pass 2). L, L*, C669 remain conjectures. Not PROVEN.

## Auditor revision (2026-12-20, run 327, second AI audit, pass 2 of rounds 674 to 677 and 678 to 684)

Second AI audit, pass 2 (details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 327). No statement of a registered result is changed; two bracketed annotations were inserted (rounds 676 and 679); no original text was deleted.

E327 (ERROR in a remark of round 679; no consequence for a registered result). The reformulation 'the obstruction is either of Hall type (some k a-groups whose cells meet fewer than k b-values or c-values: then the slice covering number is < d, so Q <= sr < d) or of surround type' is not exhaustive: the tight linear value-degree-2 support Z0 of the annotation has no system of representatives with distinct b- and c-values, satisfies Hall's condition in the b- and in the c-coordinate, and has slice covering number 3 = d. In a random sample of 6000 tight supports with d <= 4, 272 have no such system; 77 of them satisfy both Hall conditions and 60 of these have covering number d (all 77 are non-full over F_2, in agreement with Lemma F). Consequence: the sentence of round 680 'every surround obstruction is non-full' was the only fullness test reported for obstructions; for the class (ii) of the annotation the non-fullness is also only empirical.

M327 (MINOR, round 676, padding obstruction). d >= T + 1 holds for every R136 gadget and every colour, by the count d_c = T + (U_c + m) / 2 >= T + ceil(m / 2); the argument of the text (a cycle cell with a private a-value) does not apply when U_c = 0, which occurs. Annotated.

P1 (notes, no annotation). (a) Round 675, format reduction: rederived; note that it needs A to be square, i.e. the smallest dimension equal to r, and then Q >= r iff the a-slices can be made simultaneously diagonal with invertible matrix of diagonals; the equivalence was confirmed against the definition of Q on 120 supports. (b) Round 676, 'by Cauchy-Binet': the expansion used is multilinearity of det D in the rows D_p = sum over the cells x of group p of b_x o c_x (entrywise product); correct. (c) Round 677 (8): over all full restrictions of 1540 supports with d <= 4 the support of c_y is {j} in exactly half of the instances of case (8) and {i, j} in the other half (the note of run 172 saw only {j} because it looked at one normalised restriction per support), and the cell t of case (8) never survived in Z'' (21172 instances); so no instance of the unproved avoidance step of (8) exists in these formats. (d) Round 681, observation: a full restriction of weight 2d has one nonzero entry per row of B and of C; that the selected b-values (and c-values) are pairwise distinct is not said in the text but follows: D is then a matrix with at most one nonzero entry per column (the unique cell with values beta(i), gamma(i), by linearity), hence monomial, and beta(i) = beta(l) with i != l would put the cell of index l at the off-diagonal position (i, l). (e) Round 682, row replacement: rederived; conditions (a), (b), (c) are exactly the vanishing of row i and column i off the diagonal and det D' = det D (D^{-1})_{i, p(x)}; confirmed as an equivalence on 5.9 million (restriction, cell, row) triples. (f) R146, R147, hereditary fullness, index structure of round 680: rederived by hand, no gap found; R146 confirmed on ALL linear value-degree-2 supports inside [3]^3 and [2] x [4] x [4].

P2 (machine tests of this pass, programs audits/scripts/audit_r674_r684_full_pass2.c and audit_r674_r684_pass2.py, written from the statements). The C program enumerates every full restriction (B, C) over F_2. Steps (1), (2), (3), (5), (6), (7), (8) of round 677 (with the notes of run 172), the index structure of round 680 (unicyclic components, number of representative systems, supports of rank-2 groups, parallel vectors in rank-1 groups), the weight observation of round 681 and the row replacement criterion of round 682 hold for every one of 377814 full restrictions of 1432 full supports with d <= 3 and 1728 full restrictions of 21 full supports with d = 4: no violation. Lemma F (C676) over F_2: full iff perfect induced matching on 3000 tight supports with d = 3 and 3000 with d = 4 (first test at d = 4). Without tightness: 458 of 1026 full supports have no perfect induced matching, none of them linear (as round 676 says). The pattern version of round 678 fails for 5160 of the 377814 restrictions (the text reports failures; counts are not comparable).

Verdict: steps (1) to (8) of round 677, format reduction, index structure, row replacement, R146, R147, hereditary fullness: second AI audit: no gap found (pass 2). Lemma F (C676) remains a conjecture. Not PROVEN.

## Auditor revision (2026-12-20, run 328, second AI audit, pass 2 of rounds 686 to 690 and 691 to 696)

Second AI audit, pass 2 (details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, pass of run 328). No statement of a registered result is changed; one bracketed annotation was inserted (round 694, M328); no original text was deleted.

R148 with the repair of run 173 (Lemma DE and the selection argument (1), (2)): rederived line by line; second AI audit: no gap found (pass 2). The formulas c_x = (b_x'(j) alpha_i, -b_x'(i) alpha_j) / Delta_p, c_x' = (-b_x(j) alpha_i, b_x(i) alpha_j) / Delta_p, the equivalences 'x covers i <=> x' covers j', and the four cases (bb), (cc), (bc), (cb) are correct. Points a reader has to supply: (i) on a double edge {p, q} any bijection sigma has {sigma p, sigma q} = {i, j}, so replacing sigma by tau keeps sigma a bijection; (ii) two groups cannot share a one-element J (two rows of D proportional), so 'double edge' always means two rank-2 groups; (iii) tightness is used only through linearity and through the exclusion of the parity support in case (bb).

Items left open by run 173, now closed. (a) Characteristic 2: the original steps 687 (a), (c) / 688 (d) fail over GF(4) as well. Example (w a generator of GF(4)): the support of the note to round 687 (c), b-vectors e0, e0 + e1, e0 + w e1, w e1, e2 (b-values 0 to 4), c-vectors e0 + e1, e1, e0, e0 + e1, e2 (c-values 0 to 4): M_0 = diag(1,1,0), M_1 = diag(1,w,0), M_2 = diag(1,0,1), det D = w + 1 != 0, a clean full restriction with J_0 = J_1 = {0,1}, J_2 = {0,2}; {P1, Q1} is a perfect induced matching of Z[{0,1}] and {P1, Q1, W'} surrounds W. So the original proof is complete exactly over F_2; over F_2 more is true: the index multigraph of a full restriction has no cycle of rank-2 groups at all (the rows e_i + e_i' along a cycle sum to zero), so sigma and the covers of rank-2 groups are unique (observed on 84030 clean restrictions). (b) Lemma DE was verified exhaustively over GF(3), GF(4), GF(5) without any normalisation and over GF(7), GF(8), GF(9) after the normalisation b_x(i) = b_x'(j) = alpha_i = 1 (188 million configurations over GF(9)): for every configuration and every linear, non-parity sharing pattern compatible with the vector equalities there is a pair of covers of distinct indices without a shared value; configurations in which some pair of covers does share a value exist over every one of these fields, so the lemma is not vacuous. (c) Planted test with double edges and pendant edges over F_3, F_5, F_7 (12542 tight clean full restrictions, d = 3, 4, 5): the repaired selection gave a perfect induced matching in 94869 of 94869 selections; the original recipe (any perfect induced matching of Z[{p, q}] on the double edge) failed in 146 of 178870. (d) grep: no later file quotes the double-edge step or Lemma DE.

Torus degeneration (rounds 689, 690): identities, e_{p,i} >= 0 on supp D, det D'(t) = t^E det D, the case E = 0 and the equivalence with covering cells whose values minimise L rederived by hand; no gap found (pass 2). Rounds 686, 687 first part, 691: heuristic discussion, read, nothing claimed.

R149 (round 692), the corollary of 693, the component statement of 694, the cancellation deletion lemma of 695, the example of 696: rederived; second AI audit: no gap found (pass 2). New test of the STATEMENT S(Z, X) (pass 1 tested the induction step on sampled restrictions): for ALL full restrictions over F_2 (exhaustive enumeration; d = 3 and d = 4) of 443 full tight supports, S(Z, X) holds for every nonempty set X of singleton cells in both readings of 'proportional' (215308 instances), every claim of step 2 holds (case (i) 28080 times, case (ii) 23832 times), the induction step holds for every I'' (298250), and the cancellation deletion lemma holds on all 80037 genuine cancellation groups (b-parallel 42830, c-parallel 37207). The d <= 2 enumeration (two cells sharing a value; W; the non-tight parity support) and the census '19' of round 694 were reproduced with independent code; none of the 19 (12 up to the exchange of b and c) is full over F_2 by exhaustion.

M328 (MINOR, round 694): see the annotation; '212 further non-tight ones' is a labelled count, the number of non-tight classes is 4.

Not done: data lines of rounds 686 to 696 other than the census (counts of r687_pack, r688, r689, r690, r693, r694 repair and sizes, r695, r696) not reproduced; author programs not read except r694_d3.py (to explain 212); S(Z, X) at d = 5 (the enumerator stops at d = 4); nothing exhaustive over F_3 for R149; GF(16) for Lemma DE.

Verdict: R148 (with Lemma DE), torus degeneration, R149, corollary of 693, cancellation deletion lemma: second AI audit: no gap found (pass 2); the repair of run 173 still has no independent human reader. Lemma F (C676) is not proved by these rounds. Not PROVEN.

## Auditor revision (2026-12-20, run 329, second AI audit, pass 2 of rounds 699 to 707)

No statement was deleted or changed and no note was inserted in the text. Rounds 699 to 703: Lemma K', R150 and the normal form of R151: second AI audit, pass 2: no gap found; the ERROR of run 174 (last clause of R151, first sentence of round 703) stands. The corrected criterion of the Auditor revision of run 174 (single entry L = E_jk, d = r + 1: a zero column p is reachable with (G B, H C) iff e_p lies in span(m_jj, m_kk, kappa) and not in span(m_jj, m_kk)) was rederived independently by a later auditor run and tested on restrictions of actual supports (535 hard cases over F_2, F_3, F_5, brute force over GL_r x GL_r, 0 mismatches); it remains auditor text without a human reader. Reading remark: for general invertible G, H the pair (G B, H C) is not the (B, C)-part of any restriction; the criterion concerns exactly those that are. Rounds 704 to 707: second AI audit, pass 2: no gap found; the 19 census supports of d = 3 have no full restriction over F_2, F_3, F_5, F_7 and the 312 of d = 4 none over F_2 (132 of them also none over F_3), by exhaustion over B without Groebner bases, SAT or propagation. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 329).

## Auditor revision (2026-12-20, run 330, second AI audit, pass 2 of rounds 708 to 713 and 714 to 729)

No statement was deleted. One inline note was inserted (round 729, E330; later lines shift by 1). Details, commands and outputs: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 330); programs audits/scripts/audit_r708_r713_rank1_pass2.c, audit_r708_r713_pass2.py, audit_r721_r722_counts_pass2.py, audit_r729_pass2.py.
1. Rounds 708 to 713 (R156 to R159): second AI audit, pass 2: no gap found. Pass 1 used a sampler that constructs all-rank-1 restrictions and was thin at d >= 4. This pass has no sampler: every full restriction over F_2 was listed by exhaustion for all 199 all-pairs linear supports of value degree <= 2 with d = 3 (up to the symmetry of the group structure on the b-side; 2600916 full restrictions, 1151868 with all groups of rank one) and for all 1743 such supports with d = 4 and at most 5 b-values (1989816 and 529416), plus 60 random supports with d = 4 and 6 b-values and 6 c-values. On every all-rank-1 restriction and every valid type assignment: R158 (1), (2), (3) and the R157 form hold without exception. R159 was verified directly on all 2600916 full restrictions of d = 3 (every index i, every q with D[q, i] != 0 and nonzero minor: the restriction without row i is a full restriction of Z - G_q).
2. One fact used silently by R158 ('give each group a type') and now written: in a full restriction, a two-cell group with M_p = b_x c_x^T + b_y c_y^T = delta E_ii, delta != 0, has a type. Proof: M_p = [b_x b_y][c_x c_y]^T has rank 1. If b_x, b_y are independent, the row space of M_p is span(c_x, c_y), so both c-vectors are multiples of e_i (type c). If c_x, c_y are independent, dually type b. If both pairs are dependent, write b_x = alpha b, b_y = beta b, c_x = gamma c, c_y = eps c with (alpha gamma + beta eps) b c^T = delta E_ii, so b and c are multiples of e_i whenever they occur with a nonzero coefficient; the only escape is a zero vector with an arbitrary partner (b_x = 0, c_x arbitrary), and then b_y c_y^T = delta E_ii makes b_y a multiple of e_i and b_x = 0 is one too (type b), dually. Test: no_type = 0 on 1681284 restrictions.
3. Round 729, second sentence of the remark: ERROR E330 (false 'only if'; see the inline note). Correct statement: with (B, C) fixed, some r-subset S of groups is full through (B, C) iff the matrices M_p, p in S, span D_r (if: A' = inverse of the r x r matrix of diagonals; only if: A' gives D_r inside the span of r matrices). 'span{M_p : all p} has dimension r' implies this and is not implied by it (5756 of 20000 random valid cases over F_2 with Q(Z) = r have a full r-subset through (B, C) and a span of dimension > r). No registered result and no later text depends on the sentence.
4. Rounds 721, 722: the input side of the censuses is reproduced by an independent program: d = 4: 10 b-orbits, 3321 connected linear supports, 1745 without PIM; d = 5: 16 b-orbits, 64341 connected linear supports, 43095 without PIM. The SAT side of R160 (which of the 43095 have a zero pattern; '6, all non-tight') is still NOT reproduced by any audit run.
Verdict: R156, R157, R158, R159: second AI audit, pass 2: no gap found. Rounds 714 to 729: no gap found in the hand statements except E330 (a remark, no consequence); R160 census not reproduced. Not PROVEN.

## Auditor revision (2026-12-21, run 331, second AI audit, pass 2 of rounds 731 to 748 and of rounds 749, 750)

No statement was deleted or changed and no note was inserted in the text (line numbers unchanged). Details, commands and outputs: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 331); programs audits/scripts/audit_r747_r748_lemmasCD_pass2.c, audit_r749_r750_segments_pass2.py.
1. Rounds 747, 748 (R164, R165) with the auditor Lemmas C, D of run 176: reread cold by a later auditor run, every step rederived ((N), (V), (B), corrected one-path Lemma, Lemma S, path case of round 748, Lemmas C and D): second AI audit, pass 2: no gap found. New test, not on sampled supports: all solutions of the rules of the cycle groups and of p on an abstract cycle v_0, g_1, ..., g_k, v_k closed by p (k <= 6, one or two coordinates off the cycle, private pinned values) were enumerated; this is a relaxation of the reduced system, so it covers every reduced solution containing such a cycle. Lemma C (1), (2), (3) and Lemma D hold on all of them; with the pairing rule dropped the same program reports violations (control).
2. Remark (sharpening of Lemma C, not needed for R164 / R165). On a cycle b_y = v_0, g_1, ..., g_k, v_k = b_x of H_c' through e_c without cross-type contact, q is g_1 or g_k; if the cycle has a forced group, then all forced groups point the same way and q is the last group in that direction, it is forced and takes a b-value of p (so the cell of p is determined: the other one). Proof: in the proof of Lemma C (1), let g_n = q be the last forced group pointing forward, with g_{n+1}, ..., g_k free. For m > n, (N) puts i_m into supp v_{m-1} or supp v_m; the first propagates back through the free groups g_{n+1}, ..., g_{m-1} to supp v_n = {i_n}, impossible; the second propagates forward to supp v_k inside {i, j}, so i_m = j = i_n, impossible. Hence n = k. (This is step 2 of Lemma D.) The enumeration agrees: for k >= 2 the solutions exist only for q = g_1 (all forced groups pointing backward) and q = g_k (all pointing forward), 2^(k-1) each; none for the other positions of q.
3. Round 749 (R166, Lemma T) and step (2) of R167 (lengths 1 and 2, with the crossed order added by run 176): rederived; second AI audit, pass 2: no gap found. Exhaustive test on abstract segments between two rank-2 groups (k <= 4 free type-c groups): every interior group is q_p or q_p'; k >= 3 has no solution; k = 2 has exactly one support pattern, the crossed one (g_1 = q_p', g_2 = q_p, middle vertex {j_p, j_p'}, ends {j_p}, {j_p'}); k = 1 without owner relation has exactly one (j_p = j_p', both ends on <e_j>).
4. R167, step (3): the open step of run 176 stated more precisely; the parenthesis of run 176 ('it follows from R158's two-forced-ends argument applied between consecutive forced groups') is NOT sufficient as written and is withdrawn. What step (3) proves is, for each rank-2 group p separately, that an admissible orientation of the runs next to p exists (p takes its non-degenerate cell y; no group is forced onto b_y or c_y; and the two values of the unpicked cell x are not both forced to be taken). What a proof needs is one simultaneous choice. Cut each component of H_c' and of H_b' at the forced groups and at the rank-2 edges into runs of free groups (a run with m edges has m + 1 vertices, so it can leave at most one of its two end vertices uncovered, and if m >= 1 it cannot leave both uncovered). The conditions are: (a) no run has both end vertices taken from outside (by a forced group or by the picked cell of a rank-2 group); (b) for every rank-2 group p with unpicked cell x, not both b_x and c_x are taken. Checked in this pass: (a) for the pairs forced / forced (R158), rank-2 / rank-2 (step (2): both end cells are degenerate, hence unpicked) and forced / picked cell of p (the forced group would be q_p; excluded by the chain argument of step (3) when p has a degenerate cell, and avoided by the choice of the cell as in R164 when it has none). NOT written by the author or by any auditor run: (b) simultaneously for all p. Condition (b) for p is a demand 'leave the end b_x of its run in H_c' uncovered, or leave the end c_x of its run in H_b' uncovered, or (with cross-type contact) q_p does not pick the contact cell'. Nothing written excludes that two such demands meet (no instance was exhibited by the auditor): on a run of length 1 or 2 between degenerate cells of two rank-2 groups (the run cannot leave both ends uncovered, so one of the two groups must be served in the other graph), and at a common owner q that has contact cells with two rank-2 groups (q picks one cell). In the sub-cases the auditor worked out by hand (common owner q of type c free, joining b_x and b_x'; q_p of type c and no contact at c_x: the run of c_x in H_b' then ends at a path end, at a forced group pointing away, or c_x is shared with a degenerate cell) the demands are compatible, but there is no complete case analysis. So R167 as a written proof still has this open step; as a statement it is supported by the tests of run 176 (rule successful on 9318 solutions; no solution on 3150 supports without PIM). The later files on Lemma F (LEMMA_F_PROOF_CLAUDE.md, LEMMA_F_COMPLETE_CLAUDE.md, Appendix B of papers/subrank_complexity.tex) have their own audit rows; this note concerns only the sketch of round 750.
Verdict. R162 to R166: second AI audit, pass 2: no gap found (R164, R165 through the repairs of run 176). R167: second AI audit: OPEN GAP as a written proof (simultaneous compatibility of the (ii) conditions of several rank-2 groups; steps (1), (2) and the per-group part of (3): no gap found). Not PROVEN.

## Auditor revision (2026-12-21, run 332, second AI audit, pass 2 of rounds 751 to 753 and of round 754)

No statement was deleted or changed and no note was inserted in the text (line numbers unchanged). Rounds 751 to 753: Lemma S2 and Steps 1 to 4 of R168 as local statements: second AI audit, pass 2: no gap found (exhaustive on the abstract triple p, p', q' over all sharing patterns; 16 killer patterns, all of the F091 shape; in a killer configuration no cell of q' vanishes). R168 as a written proof: OPEN GAP of run 177 unchanged (Steps 1, 4, 5: compatibility of the typed orientations with (ii) for x); the final proof of Lemma F is Appendix B of papers/subrank_complexity.tex, not this sketch. Round 754: R169, R170, Corollary: second AI audit, pass 2: no gap found. The decoupling step of R169 / R170 (1) uses three facts that the sketch does not state; they are recorded here with proofs (auditor text, no human reader yet).

(D1) Every value has at most two holders, so H_c' and H_b' have maximal degree 2 and every component is a path or a cycle. This is what makes 'the typed edges can be oriented away from the values chosen by the pair' meaningful: a typed run hanging off a rank-2 value is a path ending at a leaf, never a branch leading to a typed cycle.

(D2) Growth lemma. Let h be a type-c group with index t and cells u (at b-value v) and u' (at b-value v'). (a) If u vanishes, then supp b_u' = {t}: the carrier at t lies in u', so c_u' = {t} and t is in supp b_u'; for l != t the (l, t) entry of u is zero, so b_u'[l] = 0. (b) If u is bad (non-vanishing, supp v = {s} with s the index of a type-b group), then supp v' = {s, t}: by pairing v' agrees with v outside t, and the carrier at t cannot lie in u. (c) If both cells are non-vanishing, v and v' agree outside t and t lies in at least one of them (round 749). Consequence: on a run v_0 - h_1 - v_1 - ... - h_m - v_m of type-c groups in which the cell of h_1 at v_0 is vanishing or bad and all later cells are non-vanishing, supp v_t = supp v_1 + {i_2, ..., i_t} for t >= 1 (induction: i_{t+1} is not in supp v_t, which lies in {s, i_1, ..., i_t}, so it is in supp v_{t+1}); in particular i_1 lies in supp v_t for all t >= 1. Hence (i) two forced groups never face each other through free groups (read from the other end, supp v_{m-1} lies in {s', i_m}, which does not contain i_1); (ii) if v_m is a value of a rank-2 group p, then i_1 lies in Pi_p, so a typed group forced toward a value of p through free groups has its index in S_p (the propagation lemma of round 749 in the form used in round 754; both kinds of forcing covered). Dually in H_b'.

(D3) A typed group h adjacent to a value v of a rank-2 group p, with index outside S_p, is free or forced away from v. Proof for type c, cell u at v: v is nonzero. If c_u = 0, (a) gives that h must take u' (forced away). Otherwise both cells are non-vanishing, supp b_u' = supp v + {t} has at least two elements, so u' is not bad; u is bad only if supp v = {s} for a type-b group s holding v, a cross contact, which needs s in S_p.

With (D1) to (D3) the decoupling reads: let the pair (or, in R170, the groups of P) pick. On a component of H_c' containing rank-2 edges, the rank-2 edges are consecutive (R166; walks with non-free interior groups: note of run 177 and (D2)(i)); a typed run on either side is a path from a rank-2 value v to a leaf; orient every group of the run toward the leaf. This is allowed for every group of the run: otherwise take the group forced toward v that is nearest to v; the groups between it and v are free (a forced one would be forced toward the leaf, and the two would face each other: (D2)(i)), so its index lies in S_p by (D2)(ii), i.e. it is a group of P: contradiction. So no typed group takes a rank-2 value, as claimed.

Correction of a sentence of R170 (1) (MINOR, no consequence). 'An unpicked typed cell whose partners include a rank-2 pick would need its group's index in I_P' is true for a cross-side partner (type-c cell sharing its c-value, type-b cell sharing its b-value) and false for a same-side partner: a type-c cell u holding a b-value v of a rank-2 group exists (it is the first cell of a typed run as above). What is needed and true: such a u, unpicked, with v taken by a rank-2 pick, never has its c-value taken. Proof: if u is non-vanishing, c_u = {t}, t the index of its group; another holder of this c-value is not rank-2 (t is not in I_P), not of type c (its c-vector would be on its own index), and if it is a non-vanishing type-b cell it is bad (it shares its c-value with the non-vanishing type-c cell u), hence not picked. If u vanishes, c_u = 0 (b_u = v is nonzero), every other holder of this c-value vanishes and is not picked.

Tests: audits/scripts/audit_r751_r753_ownerpair_pass2.py, audit_r754_mutualpair_pass2.py, audit_r754_forced_runs_pass2.py; outputs in audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 332).

## Auditor revision (2026-12-21, run 333, second AI audit, pass 2 of rounds 755 and 756)

No statement was deleted or changed and no note was inserted in the text (line numbers unchanged). Structure lemma S1 to S3, Theorem R171 (linear supports, as noted by run 178) and the Corollary of round 755: second AI audit, pass 2: no gap found. R171 was tested exhaustively on the abstract owner cycle (all local patterns, all sharings, values of any degree) for lengths 3, 4, 5, 6; the mirror rule (non-j-cells) also gives a perfect induced matching of the cycle. Remark: an i-cell exists iff a j-cell exists, so a cycle group that has an i-cell picks its j-cell.

Correction of sentence (e) of the sketch R172 (MINOR; the sketch as a whole stays an OPEN GAP, see the note of run 178). 'Attached children share only with a cycle group's i-cell, which stays unpicked' is false as written: a child k of the cycle group p_t (plane {i_k, i_t}) can share the value with vector e_{i_t} with the j-cell of the cycle predecessor p_{t-1} (plane {i_{t-1}, i_t}), and that cell is the pick of p_{t-1} under R171. Instance: p_{t-1} and k both with cells x = (b, c) = ({j}, {j}), y = ({i}, {i}) and the two x-cells sharing their b-value. The same oversight is in (c) ('siblings, whose picks are non-j-cells': true for off-cycle siblings only). Corrected statement, with proof: the unpicked j-cell x of a child of a cycle group loses at most one value to rank-2 picks. Say b_x = e_{i_t}; by S1 the index i_t is in c_x, so a rank-2 cell sharing c_x has c-vector e_{i_t}; the rank-2 holders of a vector e_{i_t} are the i-cell of p_t and the j-cells of off-cycle children of p_t (all unpicked) and the j-cell of p_{t-1} (a single cell by S3), which on a linear support cannot share both values with x. So (e) should read: 'attached children share with the cycle group's i-cell, which stays unpicked, and possibly with the picked j-cell of the cycle predecessor, to which the child's j-cell loses at most one value'. Consequence for the open part: the typed groups holding the other value of such a j-cell must be oriented away from it; none is forced toward it ((D3) of run 332), the simultaneous compatibility is the open point already recorded for (c).

Tests and outputs: audits/scripts/audit_r755_r756_cycle_children_pass2.py; audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 333).

## Auditor revision (2026-12-21, run 334, second AI audit, pass 2 of rounds 757 to 768)

No statement was deleted or changed and no note was inserted in the text (line numbers unchanged). Round 760 reformulation (conditional on Lemma F), image-level deletion lemma and remark on the spurious pattern (761), Sylvester rule R174 (766), rank rules and corrected normal form (767), reformulation of the |K| = 1 case (768): second AI audit, pass 2: no gap found. Data lines, CEGAR / Groebner runs and author programs of these rounds: not reproduced (as in run 178).

Completion of the corrected pivot criterion of run 178 (MINOR). Run 178 treated X[k,k] != 0 only. If X[k,k] = 0, the tensor with slices E_ll (l != k) and X is never equivalent to <r>: if the slice space V were P Diag Q, its rank-one elements would be, up to scalars, r matrices u_i v_i^T with independent u_i and independent v_i; the E_ll (l != k) are r - 1 of them, so the last one u v^T has u_k != 0 and v_k != 0, a nonzero (k,k) entry, while every element of V has (k,k) entry 0. Complete criterion: the tensor with slices E_ll (l != k) and X is equivalent to <r> if and only if X[k,k] != 0 and X[m,m'] X[k,k] = X[m,k] X[k,m'] for all m != m' outside k. Confirmed on all X over F_2 (r = 3, 4) and F_3 (r = 3) and on samples over F_5 (r = 3) and F_3 (r = 4), by a method independent of run 178 (rank-one points of V).

R174: complete enumerations over F_2 at r = 4 (740160 solutions) and over F_3 at r = 3 (31901040 solutions for each weight N): rank B + rank C <= 5 always, attained; pattern rule never violated; in most solutions only one side has equal supports. The weights N, s can be absorbed in the vectors. F093 example of round 760: tight, no PIM, and its full restriction exists over every field (b_2 = -e_j).

Tests and outputs: audits/scripts/audit_r761_r766_pivot_sylvester_pass2.py, audits/scripts/audit_r766_sylvester_pass2.c; audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 334).
