# Explicit exterior lower bounds: Phase B, second batch

Scope: restricted quadratic-product strength σ over F_2. Baseline c094b01; concurrent updates to cac588c preserved (R007 cross-check and HARD02 manuscript). No SAT algorithm exploration, hardness/FPT optimization, deadline, ETH assumption or P versus NP claim. A generic Boolean solver below is only a finite certificate search for exterior strength.

## LB05: recovery of historical Theorem M (NOT a new theorem)

For V=span(z)⊕W, T∈Λ³W, σ(zT)≥h_gamma(T). This is Theorem M, round 56, §6bd in sources/claude-session/NOTES.md, with the same cancellation mechanism. Rediscovered before the historical source was checked; no novelty credit is assigned. The disjoint-triples consequence below is also in that source. The following presentation records the argument in a form extending to LB06.

Suppose Q=Q_0+zT=Σ_{i≤t}A_i B_i, where A_i=za_i+F_i, B_i=zb_i+G_i, a_i,b_i∈W, F_i,G_i∈Λ²W. Comparing bidegrees gives Q_0=Σ P_i, P_i=F_iG_i, and T=Σ(a_iG_i+b_iF_i). R010 applies to homogeneous positive-degree elements: Γ of a product is 1+τ times the product, and Γ is multiplicative under addition. Therefore
$$\Gamma(T)=\prod_i(1+\tau a_iG_i)(1+\tau b_iF_i).$$
In any term contributing to γ_j(T), let D,S,U be the disjoint sets of double, single and unused indices, respectively, of sizes d,s,u. Thus j=2d+s, t=d+s+u. Its double-index factors contain Π_{i∈D}P_i. The product of the original single-index factors annihilates P_i for i∈S because F_i²=G_i²=0.

When Q_0=0, Σ_{i∈D}P_i=Σ_{i∉D}P_i. Taking γ_d gives
$$\prod_{i\in D}P_i=\sum_{\substack{J\subseteq S\cup U\\|J|=d}}\prod_{i\in J}P_i.$$
If j>t, d>u and every J intersects S. Multiplying by the other original factors annihilates the entire sum. Consequently every γ_j(T) with j>t is zero, proving the claim. This argument uses the arbitrary-positive-degree product formula in R010 and needs no high-rank hypothesis.

For T=Σ_{i≤m}a_i b_i c_i on 3m independent variables, γ_m(T) is the nonzero top monomial. With z fresh, the explicit m products (za_i)(b_ic_i) give σ(zT)=m whereas h_gamma(zT)=1 for m≥1. The ratio (n−1)/3 with n=3m+1 is unbounded, but the strength is only linear. This is a calibration family, not a superlinear target. For graph cubics the matching number lower bound and bipartite exact value are likewise already consequences of historical Theorem M; no new graph line is opened.

## LB06: residual divided-power ideal certificate

**Claim.** For Q=Q_0+zT and σ(Q)≤t, for every integer j>t,
$$\gamma_j(T)\in(\gamma_{j-t}(Q_0),\gamma_{j-t+1}(Q_0),\ldots)\subseteq\Lambda W.$$
In particular σ(Q)≥h_gamma(T)−h_gamma(Q_0). This is a generalization of Theorem M; originality is unassessed, and the historical source search was not exhaustive.

**Proof.** Use the same decomposition and index sets as above, now with possibly nonzero Q_0. The equality Σ_{i∈D}P_i=Q_0+Σ_{i∉D}P_i and R010 yield
$$\prod_{i\in D}P_i=\sum_{\ell=0}^d\gamma_\ell(Q_0)\sum_{\substack{J\subseteq S\cup U\\|J|=d-\ell}}\prod_{i\in J}P_i.$$
Multiplication by the original single-index factors kills every term with J∩S nonempty, hence a surviving summand requires d−ℓ≤u. Therefore ℓ≥d−u=j−t. The original linear factors at the double indices do not change divisibility. Every surviving summand belongs to the specified ideal. Summing proves the claim. For j>t+h_gamma(Q_0) every generator vanishes, proving the numerical corollary. Q_0=0 recovers Theorem M. The argument works for any fixed choice of basis/complement; each such choice gives a necessary condition.

One may test membership in degree 3j by linear algebra: columns are γ_ℓ(Q_0) times all degree-(3j−4ℓ) monomials, omitting negative degrees. Failure of membership is an unconditional certificate against length t. The certificate is not claimed polynomial time for arbitrary j, and its degree limitation j≤floor(dim W/3) prevents it alone from producing a superlinear lower bound.

## LB07: odd cyclic AP forms do not belong to the natural pair-sum-color image

Let n≥9 be odd. Q_AP(n) is the sum of distinct quartic monomials supported on four-element arithmetic progressions in Z/n, counted once irrespective of how many ordered representations exist. For s∈Z/n define A_s as the sum of pair monomials x_i x_j (i≠j, each unordered pair once) with i+j=s. There is no symmetric binary array h with
$$Q_{\rm AP}(n)=\sum_s h_{ss}\gamma_2(A_s)+\sum_{s<t} h_{st}A_s A_t.$$

Proof. The linear map from arrays to quartics is equivariant under translation of labels. The target is translation invariant. Since n is odd, summing the translates of a hypothetical array yields another representation, invariant under simultaneous shift of both pair labels by 2a for every a∈Z/n. As 2 is invertible, write this array h_{st}=g(s−t), where g(v)=g(−v). Its coefficient at {a,b,c,d} is g(u)+g(v)+g(w), with
$$u=a+b-c-d,\quad v=a+c-b-d,\quad w=a+d-b-c.$$
The four-by-four transform consisting of the total sum and u,v,w has inverse one fourth times its transpose (Hadamard matrix); 4 is invertible modulo odd n. Pairwise distinctness of a,b,c,d is equivalent to the three sign classes [u],[v],[w] being distinct: the six differences are (u±v)/2, (u±w)/2, (v±w)/2 up to sign. Every triple of distinct sign classes is realized.

For an AP of step d' the three sign classes are [0],[2d'],[4d']. Conversely, reorder to arrange w=0, so a+d=b+c. Write r=a−d, s=b−c. Then u=r+s, v=r−s. If [u]=[2v] or [v]=[2u], it follows that r=±3s or s=±3r. Thus the unordered four labels form an AP with those endpoints/middle points. This proves the claimed characterization, including composite odd n with no division by 3.

Since an AP must have a zero sign class, any triple of distinct nonzero sign classes forces g(u)+g(v)+g(w)=0. There are (n−1)/2≥4 such classes. Comparing triples with two common classes forces all nonzero-class values to be equal; substituting gives that common value zero in F_2. Consequently every triple containing [0] has predicted coefficient g(0). However the graph on nonzero sign classes joining distinct [q] and [2q] has degree at most two since doubling permutes the classes; it has an edge (e.g. [1],[2]) and a nonedge, since there are at least four vertices. Triples formed with [0] and an edge or nonedge give respectively an AP and a non-AP, requiring different coefficients. Contradiction.

This is a precise obstruction to LB04 using pair-sum colors only. It does not rule out other color rules or arbitrary O(n) strength decompositions, and is not a superlinear lower bound.

## Phase B exact/certified computations

Definitions of S4, XOR and AP as in Phase A. Existing R011 proves σ(S4)=floor(n/4). The common-factor disjoint-triples example is the third explicit family. Smaller ambient cases not listed here retain their prior status.

| family | n | h_gamma | certified σ |
|---|---:|---:|---|
| S4 | 4–7 | 1 | 1 |
| S4 | 8–10 | 2 | 2 |
| XOR | 7 | 1 | 2 (prior exhaustive exclusion and witness) |
| XOR | 8 | 2 | 2 (new witness) |
| XOR | 9 | 2 | 2 (label 8 unused, retract/extend XOR8) |
| XOR | 10 | 2 | [2,3] (XOR8 plus one product, below) |
| AP | 7 | 1 | 2 (prior exhaustive exclusion and witness) |
| AP | 8 | 2 | 2 (new witness) |
| AP | 9 | 2 | [2,3] |
| AP | 10 | 2 | [2,4] |
| common factor zΣ disjoint triples | 4,7,10 | 1 | 1,2,3 by Theorem M |

Bitmask certificates use lexicographic pair order on 0-based indices; each pair (A,B) specifies one product. Every found witness was checked by exterior multiplication.
- XOR8: [(194854378,200736540),(167406023,64723380)].
- AP8: [(17143679,268365815),(255831966,67085295)].
- AP9: [(54978324990,2154448524),(1570841905,64820323202),(22337377411,7225336377)].
- AP10: [(16927699409632,17804038074058),(31084403343859,32699133681257),(10674648473551,8101626134381),(24768387392369,16644953474249)].

For XOR10, any four-set with XOR zero using labels 8 or 9 must use both, and the other two labels have XOR 1. Thus XOR10=XOR8+x_8x_9(x_0x_1+x_2x_3+x_4x_5+x_6x_7). This proves the stated three-product upper bound. XOR9 equals XOR8 extended by an unused variable.

Actual computation:
- Finite Boolean equations encode all coefficients of Σ A_iB_i=Q, no restriction on factors. Z3 (system libz3.so.4 via ctypes) gave SAT for AP8 and XOR8 at t=2; returned witnesses independently verified. At t=2 AP9, AP10, XOR10 returned unknown at a 5-second timeout. At t=3 the same three returned unknown at a 5-second timeout. None is an UNSAT proof.
- Low-dimensional lifting: choose t first factors in n−1 variables; solve a linear system for second factors with a randomized kernel vector; then solve the z-coefficient equation T=Σ(a_iG_i+b_iF_i) linearly for 2t(n−1) coefficients. This is a witness search only. AP9 t=3 found on trial 55 (36 pure solutions); AP10 t=4 found on trial 1980 (1793 pure solutions). XOR10 t=4 failed in 20000 trials (18099 pure solutions); AP10 and XOR10 t=3 had zero pure solutions in 10000 trials each. These failures have no exclusion significance, and the direct XOR10 upper bound is stronger.
- LB06: 120 actual ideal-membership comparisons on planted decompositions, 61 with Q_0=0 and 59 with Q_0≠0, all pass. This verifies the finite computations, not a substitute for the proof.
- Common-factor family checked for m=1,...,5 (n=4,7,10,13,16), h_gamma(Q)=1 and h_gamma(T)=m with verified m-product upper certificates.
- Pair-sum-color membership tested by binary linear elimination for odd n=5,7,9,11,13,15,17,19; exists at 5,7 and absent at 9 through 19, as predicted by LB07.

## Literature and next phase

Read T. Karam, "The interplay between bounded ranks of tensors arising from partitions", arXiv:2310.11356v1, §1.2 Question 1.2, §1.3 Theorem 1.4, https://arxiv.org/html/2310.11356v1. The paper is uniform over fields. Question 1.2 asks for superlinear lower bounds for a two-balanced-partition rank on a product of two identity tensors; its 2023 discussion records no known explicit power-superlinear lower bound for that two-partition measure. Theorem 1.4 gives a small power bound for products of identity tensors not refined by allowed partitions, not a superlinear lower bound. Our R_{2,2} allows all three balanced bipartitions; the identity-pair tensor of Question 1.2 has R_{2,2}=1, so this candidate cannot be imported. A superlinear lower bound for all three would imply one for the two-partition measure as well. This is a useful difficulty calibration, not a current comprehensive state-of-the-art claim.

LB05 is a duplicate of historical Theorem M and not counted as a new result; LB06 and LB07 await independent audit and novelty comparison. Phase B remains incomplete for AP9 and AP10 and XOR10. S4, XOR and the common-factor family have linear upper bounds and cannot serve as superlinear targets. AP is not eliminated by LB07, but no general superlinear lower bound has been proved. Continue with a restricted-balanced-rank candidate that does not admit any known O(n) representation, and with precise lower-bound certificates, within the same exterior line.

## Auditor revision (2026-12-04, second AI audit, remarks only)

No statement was changed. Blob audited: 5dff670aa4. Details and tests:
[audit file](../audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_B.md).

1. LB05 and LB06 use Lemmas 2 and 3 of DIVIDED_POWER_BOUND.md, which are
   stated there for arbitrary elements of E^+ (so for the cubic T and the
   degree-three products a_iG_i, b_iF_i); γ_j(T) and γ_j(Q_0) do not depend
   on the basis of W by Lemma B1 of BASIC_IDENTITIES.md.
2. LB06, corollary. "Every generator vanishes for j>t+h_gamma(Q_0)" uses
   only the definition h_gamma=max{j: γ_j≠0}; no monotonicity of the
   vanishing of γ_j is needed.
3. LB07. In the averaging step the translate by a of the form attached to h
   is the form attached to the array (s,t)↦h(s−2a,t−2a), because the
   translation sends A_s to A_{s+2a}; the sum of the n translates represents
   n·Q_AP=Q_AP since n is odd. The criterion "AP iff the sign classes are
   {[0],[q],[2q]}" was confirmed by enumeration for every odd n from 5 to 27.
4. Not checked by the auditor: the historical source of Theorem M, the
   sentence on graph cubics, the Z3 runs, and the content of the cited paper.
