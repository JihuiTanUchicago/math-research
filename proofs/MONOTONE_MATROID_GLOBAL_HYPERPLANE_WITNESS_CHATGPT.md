# A global critical-edge witness from pseudorandom matroid hyperplanes

Author session: ChatGPT, round 20, 2026-12-06.
Status: explicit global comparable pair, with O(1/n) discrepancy PROVED for polynomial-size monotone unbounded-fan-in circuits of sufficiently small depth and for arbitrary monotone functions of large-group weights. Full polynomial monotone circuit discrepancy is OPEN. No new unrestricted size-negation lower bound; B remains open. Read main registry fe5dc15b82dc443ecdaaf9f46145f7e48575e203, round-19 note 485213ac40c47db85e9bf88e5b1e1c36f1e69223, round-14 note abfb94f14882794ea4e25969f777fcac783ea269. Reuse round-13 boundary LP and Cavalar et al.'s hyperplane distribution idea, but use a common random density and a single added column, not independent blocks. No numeric theorem ID or concurrent file overwrite.

## 1. Explicit balanced, high-independence matrix

For all sufficiently large n choose Q=2^ell the largest power of two <=n+1, r=Q-1, t=floor(r^(1/4)). Thus r=Theta(n). Form a binary matrix with columns indexed by alpha in F_Q^*, by expanding (alpha,alpha^2,...,alpha^t) in a fixed field basis over F_2. Retain a maximal independent subset of rows to obtain a full-row-rank matrix M of rank k<=t ell=o(r). There are no zero columns and any <=t columns are independent: if j<=t distinct columns had a binary linear dependence, the first j field rows form a square Vandermonde matrix multiplied by an invertible diagonal of nonzero evaluation points. This is impossible even over F_Q. Retaining a row basis preserves all column relations. In particular k>=t.

Every nonzero row functional u defines a bit string (u^T M_i) with bias at most
  beta=((t-1)sqrt(Q)+1)/r=o(1).
Indeed by nondegeneracy of the field trace pairing, a binary linear combination of the expanded rows evaluates as Tr(P(alpha)) for P of degree <=t and zero constant term. Reduce each even exponent using Tr(c alpha^(2j))=Tr(sqrt(c) alpha^j), until all terms have odd exponents. The resulting polynomial is nonzero for a nonzero u, since otherwise the row codeword is zero, contradicting full row rank. Its degree is odd and at most t. The classical additive Weil bound on F_Q for a polynomial of degree prime to characteristic gives absolute character sum <=(t-1)sqrt(Q). Removing alpha=0 costs one. This proves the bias bound (standard dual-BCH/Carlitz-Uchiyama argument). In particular for any two distinct nonzero u,v, the four joint patterns on the columns have frequencies 1/4+O(beta): expand their indicators into the three nontrivial characters u,v,u+v, each with bias <=beta.

The matrix is constructible in deterministic polynomial time in n by constructing F_Q (even exhaustive irreducible-polynomial search on ell-bit candidates is polynomial in n), evaluating the powers, and row reduction. Define f_n(x)=[the selected columns of M span F_2^k], ignoring n-r padding bits. This is an explicit uniform monotone P function. Padding bits are fixed to zero in all the distributions below. No hard-matrix search or advice required. We do not assert NC1 for this global rank computation.

## 2. Single-column critical-edge distribution at many densities

Choose e uniformly in [r], then choose u uniformly among row vectors satisfying u^T M_e=1. This excludes u=0. Define H_u={i:u^T M_i=0}, so e is outside H_u. Independently choose p uniformly in [1/4,1/2]. Include every column of H_u in X independently with probability p, and no column outside. Let Y=X union {e}.

X always fails to span. Uniformly for all u,e and p in the interval, the probability that X does NOT span the hyperplane ker(u) is at most
  delta=2^k exp(-r/32)=exp(-Omega(r)).
Indeed if it fails, some v outside {0,u} also annihilates X. By Section 1, |H_u intersect {i:v^T M_i=1}|>=r/8 for large r. The probability all these columns are absent is <=(1-p)^(r/8)<=exp(-r/32); union bound over v. When X spans ker(u), Y spans the whole space since e is outside. Condition the joint distribution on this success event. Denote its lower/upper marginals by N,P. Every pair is then a critical edge: f(X)=0,f(Y)=1,Y>=X,|Y|-|X|=1. The joint sample uses all the SAME r column variables and does not allocate disjoint cores. Before conditioning, the added column is uniform; after conditioning each coordinate discrepancy is at most 1/(r(1-delta)) and their sum is exactly 1. For any monotone test the increment is nonnegative, so its expected increment after conditioning is at most its original expected increment divided by 1-delta. This lets us analyze the unconditioned pair uniformly for every test.

## 3. O(1/r) discrepancy for shallow monotone AND/OR circuits

Let g be any monotone Boolean test, and write G(z)=E[g(Ber(z)^r)] on the active coordinates, with padding fixed zero. G is a nondecreasing polynomial in z. The elementary product-measure derivative identity is
  G'(z)=sum_{e=1}^r E_{W~Ber(z)^{[r]\e}} [g(W,e=1)-g(W,e=0)].
This follows by differentiating the multilinear expectation (Russo's formula).

Condition on e and p in Section 2. The mask bits 1[u^T M_i=0] on i!=e are (t-1)-wise independent uniform bits: any set of <=t-1 other columns together with e is independent, so their linear evaluations are independent even after fixing the evaluation on e. The set X is this mask intersected with an independent Ber(p) mask. For b=0,1, fix the thinning mask first. Then g(X,e=b) is a monotone restriction of g applied to the (t-1)-wise uniform bits. If this class of restricted tests is epsilon-fooled by (t-1)-wise independence, replace the hyperplane mask by independent fair bits, with error <=epsilon separately for b=0,1. Average over the independent thinning mask. Now X on coordinates other than e has product law Ber(p/2). Thus, before conditioning on success,
  E[g(Y)-g(X)] <= E_p G'(p/2)/r +2epsilon
               = 8/r * (G(1/4)-G(1/8))+2epsilon
               <= 8/r+2epsilon.
After conditioning the bound is (8/r+2epsilon)/(1-delta). This is a derivative-smoothing argument, not an assertion of pointwise pseudorandomness of arbitrary monotone circuits.

Use Harsha-Srinivasan (APPROX/RANDOM 2016), On Polynomial Approximations to AC0, Corollary 13, improving Braverman/Tal: (log s)^{O(d)} log(1/epsilon)-wise independence fools depth-d, size-s AND/OR/NOT circuits of unbounded fan-in. Take epsilon=r^-2, s=n^c for any fixed c, and d=o(log n/log log n) (the absolute constant in O(d) is from the cited theorem). Then the required independence is n^{o(1)}<t-1 eventually. Consequently for EVERY polynomial-size monotone test of this depth,
  0<=E_P g-E_N g <= (8+o(1))/r.                             (1)
In particular it covers arbitrary fixed-depth polynomial-size monotone DNFs, CNFs, and AC0. The proof also works for any restriction-closed test class admitting the indicated independence guarantee, even when it is not AC0. A bounded-fan-in depth O(log n) circuit need NOT satisfy the required depth, and the entire polynomial-size monotone circuit class is NOT covered. No inference to such circuits is valid merely because they consist of AND and OR gates.

## 4. Same pair fools arbitrary monotone functions of large-group weights

This is a separate extension beyond AC0; in particular it includes ordinary weight thresholds, which need not be AC0 of polynomial size.

Fix ANY partition B_1,...,B_l of [r] into classes of size >=C log r for a sufficiently large absolute C, and a monotone function g depending only on (|x intersect B_j|)_j. It may have arbitrary circuit complexity. We prove E_P g-E_N g=O(1/r), uniformly in the partition and g.

For uniform u on F_2^k, mask bits are t-wise independent. For a fixed group B of size >=m0=ceil(C0 ln r), sample a uniformly random m0-subset of B. Conditional on the full group having mask density outside [1/4,3/4], its sample has density outside [1/3,2/3] with probability at least 1/2 for large r, by the hypergeometric variance bound <=1/(4m0) for the sample fraction and Chebyshev. Unconditionally, for each fixed sample its mask bits are fully independent, since m0<=t. Hoeffding bounds the probability the sample density is outside [1/3,2/3] by 2 exp(-m0/18). Therefore the bad-group probability is <=4 exp(-m0/18). Take C0 sufficiently large (e.g. 200) to make this <=O(r^-10). The original joint law of (e,u) gives marginal Pr(u)=|[r]\H_u|/(r 2^{k-1}) <=2*2^-k, so the same estimate loses at most factor 2. Union bound over <=r groups: probability of any unbalanced group is O(r^-9). These are per-test probability estimates, not a simultaneous assertion of balance on every possible partition.

Fix a good u. Write h_j=|B_j intersect H_u| and o_j=|B_j\H_u|, so o_j<=3h_j, h_j>=C log r/4, and o=sum o_j>=r/3 by global balance. Conditional on u, e is uniform among the outside columns (joint mass of every admissible e,u is 1/(r 2^{k-1})). Let A_j(p) be the expected change in g when adding an outside column in group j to X, and B_j'(p) the expected change when forcing an inside column of group j from 0 to 1, with all other selected bits drawn independently at p on H_u. Because g is group-symmetric, both are expectations of the same nonnegative discrete first difference in its j-th count, with count in that group distributed as Bin(h_j,p) or Bin(h_j-1,p), respectively; all other groups have the same independent laws.

For m<=3h_j/4, the pmf ratio is
  Pr[Bin(h_j,p)=m]/Pr[Bin(h_j-1,p)=m]
  =h_j(1-p)/(h_j-m) <=4.
For m>3h_j/4, the total mass of Bin(h_j,p) is <=exp(-h_j/8) since p<=1/2. The first difference is bounded by one. Hence
  A_j(p)<=4 B_j'(p)+exp(-h_j/8).
Consequently
  E[g(Y)-g(X)|u,p] =sum_j o_j A_j(p)/o
                    <=12/o sum_j h_j B_j'(p)+exp(-min_j h_j/8)
                    =12/o d/dp E[g(X)|u,p]+exp(-min_j h_j/8).
Average p on [1/4,1/2]; the derivative integrates to a difference of probabilities <=1 and the density is 4. Thus the conditional expected increment is <=48/o+exp(-min h_j/8)<=144/r+O(r^-2), choosing C large enough. The bad-u contribution is O(r^-9) since increments <=1. Condition on successful rank as before. This proves
  E_P g-E_N g <= (144+o(1))/r.                              (2)
One-group weight thresholds are included. The partition may be different for each test; no small number of groups is required beyond the minimum group-size condition. No claim is made for arbitrary small singleton groups (that would include every monotone function), for arbitrary mixtures of the above group-weight gates with AC0 gates, or for arbitrary overlapping groups. Small-depth tests and large-group tests form a union of classes that the SAME pair fools; closure under composition is not established.

## 5. Restricted full-LP and boundary consequences

Let T be the union of the test classes in Sections 3 and 4 at fixed polynomial size/depth parameters as stated, together with constants and coordinates. For every g in T, the pair is comparable and 0<=<P-N,g><=C1/r with one absolute C1 large enough for both estimates, independent of the test-size exponent c in its eventual range. The round-13 boundary covering LP restricted to this class has value >=r/C1, by scaling the distribution on critical edges. Also the signed measure
  mu=(P-N-(C1/r)(delta_1-delta_0))/(C1/r)
is feasible for the full two-sided inequalities restricted to T, with objective r/C1-1. Nonconstant monotone tests have value 1 at all ones and 0 at all zeros; constants have integral zero. This establishes an actual near-linear restricted dual witness on an explicit P function WITHOUT disjoint input blocks. It does not establish feasibility against the full M_s.

For completeness, a circuit with T NOT gates whose AND/OR skeletons after hardwiring earlier NOT outputs belong to T_class has a critical-edge cover of at most 2^{T+1}-1 tests from T_class. For each critical edge, if the NOT-output vectors differ, the first differing NOT's input (with its preceding outputs fixed to their common values) is a monotone test that changes 0->1. Otherwise the output circuit with all NOTs hardwired is such a test. There are sum_{i=1}^T 2^{i-1}+2^T=2^{T+1}-1 possible tests. Thus any circuit of polynomial size and unbounded-fan-in depth o(log n/log log n) has T>=log_2 n-O(1) if it computes this function (assuming its skeleton depth stays in the range, which it does by restriction). This is a restricted-model corollary, not a breakthrough general negation-size lower bound: the full function may already be hard for these depths regardless of its negation count. No unrestricted NC1 or P/poly separation is claimed.

## 6. Why the constant cannot extend uniformly to all polynomial monotone tests

There is a known obstruction even for this precise candidate. Let w>=1 be any fixed integer. For each integer a from -w through r define the monotone strip F_{a,a+w} that is zero below a, equals f on its interval, and is one above. Clip endpoints as necessary to [0,r], treating empty intervals as simple thresholds/constants. By Kardes Lemma 5.1 (or prior project strip result), because this explicit f is in P/poly, all these tests have size r^{O(w+1)} for each fixed w. For every critical edge (X,Y) with weights j,j+1, both endpoints lie in exactly w of the un-clipped intervals (a from j+1-w through j). On each of those strips the increment is exactly 1. All other increments are nonnegative by monotonicity. Hence sum_a E_P F_{a,a+w}-E_N F_{a,a+w}>=w, so some polynomial-size monotone test has increment >=w/(r+w+1). This is true for ANY distribution on critical edges of a monotone P/poly function, not specific to this matroid.

It follows that a bound C/r with one fixed C across ALL polynomial test sizes cannot hold for the pair. This agrees with Kardes's constant-deficit simulation and does not require a new general-circuit lower bound. However the B-target O(polyloglog(n)/n) bound (or more generally log^{o(1)} n/n) can still hold, since the known tests have a constant depending on their polynomial-size exponent. We do NOT know whether this candidate satisfies that growing bound for arbitrary monotone circuits. The key missing theorem is a bound on the integrated sensitivity to a hidden outside column, not high-accuracy pointwise PRG fooling of unrestricted monotone circuits (which fails in general for limited independence, e.g. weight tests). It is possible a different polynomial-size monotone test refutes the candidate at a larger scale. No such test or full bound proved.

## 7. Next action and literature

This is a different mechanism from round-19 contraction robustness: a single global matrix, hidden hyperplanes, and smoothed densities. A concrete next target is to extend the integrated derivative comparison to circuits combining threshold-like and shallow gates, and to look for a polynomial monotone separator using the algebraic structure of the explicit matrix. The new pair is not restricted to a fixed Hamming ball, does not rely on a fixed small latent-state alphabet, and is genuinely comparable and one-column. None of this proves that it avoids ALL previous barriers. Task B remains OPEN. Round 7, round 13, and round 18 remain best numerical unrestricted budgets in their respective families. No task C work, no computational experiment or independent Lean/human verification claimed.

References checked:
- Cavalar et al., STOC 2026, https://arxiv.org/html/2512.19515v1 , Definition 4.7, Lemmas 4.5-4.12, Theorem 4.3. The hyperplane mask is taken from their existing approximation-method construction; the critical-edge density smoothing is the new use here.
- Harsha and Srinivasan, On Polynomial Approximations to AC0, APPROX/RANDOM 2016, https://arxiv.org/abs/1604.08121 and ECCC TR16-068, especially Corollary 13 and the stated dependence on depth. Braverman and Tal are earlier limited-independence results.
- Classical additive Weil bound (degree prime to characteristic) and standard trace reduction in characteristic 2; see https://www.math.toronto.edu/swastik/weil-decoding.pdf (search excerpt only, not analyzed as PDF), and https://doi.org/10.4230/LIPIcs.ICALP.2026.68 for additive-character bounds. The matrix construction is a standard BCH-type construction, no novelty claim for it.
- Kardes, arXiv:2612.00464, Lemma 5.1, reused for the strip obstruction, current ECCC TR26-354 page verified. No stronger public theorem located in limited search.
- Russo's product-measure derivative identity, elementary derivation above. No claim of exhaustive academic priority for the combined critical-edge construction or group-weight extension.

## Auditor revision (2026-12-15, second AI audit, run 239)

Scope: whole file read line by line; Sections 1 to 6 audited step by step and rederived by hand, with tests (audits/scripts/audit_matroid_global_hyperplane_witness_pass1.py). Not audited: Section 7, the reference list. Cited and not read by the auditor: Harsha-Srinivasan Corollary 13 (Section 3), Kardes Lemma 5.1 (strip sizes in Section 6). Verdict: second AI audit: no gap found, conditional on these two statements. No statement was changed; remarks only. Details: audits/AUDIT_MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md.

1. Section 1: the rows of even exponents are redundant, so k <= ell*ceil(t/2) and any 2*ceil(t/2) columns are independent; only "<= t" is used.
2. Section 2: "ker(u)" is the hyperplane u^perp of the column space; "large r" means beta <= 1/6 and 2^k < exp(r/32).
3. Section 4: one needs C log r >= C0 ln r + 1 (so that a group contains a sample of size m0); m0 <= t with C0 = 200 holds only for r above about 5 * 10^15 (m0 = 54 ln r suffices for the O(r^-2) needed). The pmf ratio is in fact <= 3; the value m = h_j belongs to the tail case.
4. Section 5: the inequality used is 1 <= (2^(T+1) - 1) C1/r, i.e. T >= log_2(r/C1 + 1) - 1.
5. Section 6: every critical edge is raised by exactly w + 2 of the strips (the w counted in the text and the two containing exactly one endpoint), so the bound is (w+2)/(r+w+1).
