# Fractional direct sums, adaptive negative-face growth, and sparse extension compression

Author session: ChatGPT, round 14, 2026-12-06.
Status: proofs below complete; no improvement of the near-Fischer negation budget. Milestone B remains open. Read main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, round-13 note aabe6c8e7a628947e2b6b12b7f3770b78764a40f and fractional dual 6811c569bbdb2e3842240905495283916a8834f0. Reuse round-3 sampling/alternating-cut representation, but the new step is to CAP the rank on the negative set and average shifted cuts, then grow negative assignments adaptively. No numeric theorem ID or concurrent file edits.

## 1. Local negative-range lemma (shifted-grid version)

Let f be nonconstant monotone on n bits with f(0)=0. Suppose a fractional representation f=U-V uses nonnegative linear combinations U,V of size-s monotone Boolean functions, total negative coefficient mass A<=K, total positive mass A+1 (zero functions omitted). K>=1. Fix 0<eps<1/8, set h=1-4eps.

By the round-3 sampling argument there are Uhat,Vhat of the form (coefficient mass)*(empirical average of J Boolean monotone circuits) with J=O((K+1)^2(n+1)/eps^2), such that |Uhat-Vhat-f|<=eps uniformly, and 0<=Vhat<=A everywhere. Zero coefficient mass is represented by zero. Every threshold of Uhat or Vhat, including arbitrary real threshold levels, is a cardinality threshold on the same J sampled outputs, and has monotone size <=S0=O(J(s+log^2(J+2)+1)). No encoding of arbitrary real coefficients needed. Use one fixed sample for ALL the following restrictions.

Let x be any f-negative input, I a subset of its zero coordinates, and let phi(y)=x OR y (y supported on I, other coordinates fixed). Let E(y) be a monotone Boolean function with E(0)=0, size v (zero allowed), and put g(y)=f(phi(y)) OR E(y). In particular g(0)=0. Put
  vhat(y)=Vhat(phi(y))-Vhat(x),
  uhat(y)=Uhat(phi(y))-Vhat(x),
  d=max_{g(y)=0} vhat(y).
Then 0<=vhat and |uhat-vhat-f(phi(y))|<=eps. For S=O(S0+v+1) the claim is
  Lambda_S(g) <= d/h.                                      (1)
If g is constant zero its fractional mass is zero, so the same holds.

Proof. Choose a shift a in [0,h), and c=floor((d+a)/h). Define monotone cuts
  A_i=[vhat>=ih-a], 1<=i<=c; A_0=1,A_{c+1}=0.
On rank bin i for 0<=i<c the value vhat lies in [ih-a,(i+1)h-a); for i=0 the lower bound also holds since vhat>=0. The final bin i=c has vhat>=ch-a, with no upper bound. But every g-negative input in the final bin has vhat<=d<(c+1)h-a by the definition of d and c. On bin i use monotone test
  H_i= E OR [uhat>=ih-a+1-2eps].
If g=0, E=0 and f(phi(y))=0, so uhat<=vhat+eps<ih-a+1-3eps. If g=1 and E=0, f(phi(y))=1, so uhat>=vhat+1-eps>=ih-a+1-eps. If E=1 the answer is immediate. Thus H_i agrees with g throughout its bin, including the final unbounded bin. All circuits have the stated size. The round-2 alternating identity with B_i=A_{i+1} OR (A_i AND H_i) represents g=sum_i B_i-sum_{i=1}^c A_i with negative mass at most c.
Average over uniform shift a in [0,h). The number of cuts has expectation exactly d/h: writing d/h=k+theta, c=k with probability 1-theta and k+1 with probability theta. The representation is a finite convex combination since there are only finitely many test functions, and thresholds change only at finitely many levels on the finite cube. This proves (1). QED.

Note: simply using an unshifted grid would lose up to one full unit at every adaptive step. The averaging removes that rounding loss. The upper clipping on negative inputs does not require clipping Vhat as a real function or constructing an arbitrary weighted threshold circuit.

## 2. Approximate direct-sum theorem for OR and AND

Let f_i be nonconstant monotone functions on mutually disjoint input blocks, total n bits, F=OR_i f_i. For every K>=1, s>=n and eps in (0,1/8), choose S=poly(n,K,s,1/eps) as in Section 1. Then
  Lambda_s(F) >= min(K, h sum_i Lambda_S(f_i)), h=1-4eps.    (2)
If A=sum_i Lambda_s(f_i)<=K, also
  Lambda_S(F) <= A/h.                                       (3)
The same statements hold with AND in place of OR.

Proof of (2). If Lambda_s(F)>K the inequality is immediate. Otherwise apply Section 1 to an optimal fractional representation of F (finite LP optimum) with mass <=K. Start x=0 and process the blocks in arbitrary order. Maintain x F-negative, with unprocessed blocks all zero. The local restriction on the next block is EXACTLY f_i since all other local values are zero. Apply (1) with E=0, choose a negative assignment on that block maximizing Vhat, and update x to that assignment. It remains F-negative. The potential increase is d_i>=h Lambda_S(f_i). Telescoping over the chosen path gives sum_i d_i<=A_global because Vhat takes values in [0,A_global]. This proves (2). No use of label-separated positive/negative dual distributions.

Proof of (3), in fact for all unweighted monotone thresholds on the block outputs. Sum the individual representations to write count=sum_i f_i=U-V, with V mass A and U mass A+N. Sample with J=O((K+N+1)^2(n+1)/eps^2) to approximate the integer-valued count within eps as above. This still fits a fixed polynomial in n,K,s,1/eps (N<=n). For threshold F=[count>=k], use shifted cuts of Vhat-Vhat(0) as in Section 1, cap on its maximum over ALL inputs, and replace H_i by [Uhat-Vhat(0)>=ih-a+k-2eps]. In a negative bin count<=k-1, so the upper threshold gap is at least eps; positive count>=k gives the corresponding lower gap. The same averaging gives negative mass <=(max Vhat-Vhat(0))/h<=A/h. This proves (3) for OR (k=1), AND (k=N), and all intervening thresholds.

For the lower bound for AND, use Boolean duality. If f is nonconstant monotone, f^d(x)=1-f(1-x). Since sum of the signed coefficients in any representation is 1 (evaluate at all ones), dualizing each component g to g^d preserves the signed representation of f^d. Constant 1 becomes zero and can be omitted. Monotone circuit size is preserved by swapping AND/OR and constants. Thus Lambda_s(f^d)<=Lambda_s(f), and involution gives equality. Apply (2) to OR of the duals. QED.

For a general unweighted threshold k, restricting k-1 block outputs to 1 gives an OR on the remaining N-k+1 blocks, while restricting N-k outputs to 0 gives AND on k blocks. For any such subset we obtain the corresponding sum lower bound by monotone restriction and (2); the maximum of these sums is valid. No full additive lower bound for middle thresholds is asserted.

Consequences: at polynomially bounded mass and test size, fractional complexity is a near-additive resource for OR/AND with polynomial-size changes. The theorem reuses arbitrary local full-LP witnesses, not only one-sided hard pairs or comparable pairs. For example if each of N cores has Lambda_S>=L, then no circuit with T NOTs and size u can compute their OR when 2^T-1<h N L, provided s>=3(T+1)(u+1)+2 and K>=2^T (round-3 forward direction). This extends the fractional formulation of the older OR-transfer to heterogeneous local budgets. In the special case of equal cores and powers of two, R258 may provide a stronger size overhead and the same negation-budget scale. Do NOT claim an improved near-Fischer exponent merely by repeating the direct sum, as disjoint input lengths add too.

## 3. Adaptive negative-face growth with shared free variables

The local lemma applies without a global partition. For any negative x, choose a set I of currently zero bits and integer D>=1. Let
  g_{x,I,D}(y)=f(x OR y) OR [|y|>D], y supported on I.
This is monotone and its negative inputs add at most D ones. The additional threshold has size poly(n), so choose S in (1) large enough for it. If Lambda_S(g_{x,I,D})>=L>0, there exists a new negative input x'>=x, supported on x plus I, differing in at most D coordinates, with
  Vhat(x')-Vhat(x)>=h L.                                    (4)
The strict positivity implies x'!=x. Choose the maximizing negative assignment guaranteed by (1). This is a true adaptive reuse of free variables: I may intersect every previously chosen free set, since previously unflipped coordinates remain available. It does not permit resetting already set bits.

Theorem (sufficient lower-bound criterion). Fix integers W,D with 0<=W<n, 1<=D<=n, and a negative starting input x0 of weight w0<=W. Assume EVERY negative x>=x0 with |x|<=W admits some I with Lambda_S(g_{x,I,D})>=L>0, using the same S (dependent on n,K,s,eps). Then
  Lambda_s(f) >= min(K, h L (floor((W-w0)/D)+1)).           (5)
Proof: if the left side exceeds K done; otherwise construct Vhat and iterate (4). Before step j=1,...,floor((W-w0)/D)+1 the weight is at most w0+(j-1)D<=W; all hypotheses therefore apply. Sum the guaranteed positive increases, bounded by A_global. QED.
A promised subset of negative states may replace all states only if the maximizing step is guaranteed to stay in it, or if the local label predicate and cap argument are proved for that promise. We do not assume this automatically. The theorem with all negative states above is sufficient and rigorous.

This is a constructive route different from a disjoint-face OR transfer. If W-w0=Theta(n), D=(log log n)^O(1), and L is constant bounded away from zero for S at every fixed polynomial size (with a uniform D exponent), (5) would give the target B. The core may have many free variables even though each selected negative update flips at most D. Thus the earlier halving truth-table bound on the number of free variables does not apply. The main missing lemma is a robust monotone lower bound for these sparse-addition truncated functions at every reachable negative state. Even a plain superpolynomial monotone size lower bound for g at the relevant outer size suffices to imply a constant lower bound on Lambda_S after polynomial changes of size: if Lambda_S<=1/2, positive mass <=3/2, on negatives U=V<=1/2 and on positives U>=1; the sampling argument with a fixed error <1/8 gives a single monotone threshold of Uhat separating all labels. This uses no NOTs.

## 4. Negative control: sparse-extension truncation on symmetric graph backgrounds

We prove a small monotone circuit for the truncated function in a substantial family of cases. Let G0 be a fixed m-vertex graph with a partition into p classes such that arbitrary independent permutations within each class are automorphisms of G0. This includes the empty graph (p=1), complete multipartite graphs and clique-padded empty cores (p bounded). Let f be any vertex-permutation-invariant monotone graph property on m vertices. For inputs y representing added edges, define
  g(y)=f(G0 union y) OR [|y|>D], D>=1.
There is a nonuniform monotone AND/OR circuit of size
  m^{O(1)} 2^{O(D log(Dp+2))}.                             (6)
Constants absolute, no assumption f in P/poly or NP. In particular for D=polyloglog(m) with fixed exponent and p=polylog(m) (or more generally D log(Dp+2)=O(log m)), the truncated function has polynomial monotone size. The same upper bound applies to arbitrary additional coordinate restrictions of g by closure under monotone restriction.

Proof. For each class C choose q_C=min(|C|,2D) distinct fixed representative vertices. Pick independent random maps from each C to its q_C representatives (uniform and independent per vertex). For any fixed subset S of at most 2D vertices, the probability the map is injective on S within each class is at least e^{-2D}. Indeed for a_C=|S intersect C|<=q_C, probability (q_C)_{a_C}/q_C^{a_C}>=a_C!/a_C^{a_C}>=e^{-a_C}; multiply. By union bound over at most (m+1)^{2D} such subsets, there exists a family of O(e^{2D}(D log(m+1)+1)) maps, each respecting the classes, such that every such S has a map injective on it. This is the standard perfect-hash/color-coding argument, in a nonuniform form.

For each map phi, define activity a_v(y)=OR_{u!=v} y_{uv}. The collision test C_phi is OR over pairs of distinct vertices mapped to the same representative of a_u AND a_v. It is monotone size O(m^2). Construct the compressed added graph z_phi on the q=sum q_C<=2Dp representative vertices: for each distinct pair of representatives its edge is the OR of all added-edge variables mapping to that pair. Edges whose endpoints map to the same representative are ignored. The compression has total size O(m^2) (and q<=m). If C_phi=0 then phi is injective on every active vertex, respecting classes. Extend its action on active vertices to a permutation within each class. The permuted added graph is exactly z_phi embedded on the fixed representatives; thus f(G0 union y)=f(G0 union z_phi) by the symmetry hypotheses. In this case |z_phi|=|y|.

On q representative vertices define the monotone predicate H(z)=f(G0 union z) OR [|z|>D] (keep the rest of G0 fixed). Its minimal true assignments all have size <=D+1, since every larger assignment contains a (D+1)-set triggering the weight threshold. Thus the minterm DNF has <=(q^2+1)^(D+1) terms and size <=(D+1)(q^2+1)^(D+1), with constant cases handled directly. This is a nonuniform DNF: no computational assumption about f is needed.

Compute
  [|y|>D] OR AND_phi ( C_phi(y) OR H(z_phi(y)) ).
For |y|>D it is true by definition. For |y|<=D and f(G0 union y)=1, every map either has a collision or faithfully compresses the active vertices and H=1. For a negative input with |y|<=D, at most 2D active vertices exist; some map in the family injects on them, gives C_phi=0 and H=0. This proves exact equality. Count all map copies and the final weight threshold to obtain (6). QED.

For a local coordinate set I in (5) in the graph setting, use all added-edge variables first and set those outside I to zero; existing edges in G0 can also be fixed to zero in y. This does not affect the upper bound. Thus no choice of I evades this particular symmetric-background obstruction. In particular the adaptive route cannot start at an empty graph or a bounded-type clique-padded seed with D=polyloglog(m) and demand immediate hard sparse updates. To make (5) work for CLIQUE one needs a negative starting graph with enough asymmetric structure, and must maintain local hardness through all subsequent negative extensions, or improve the criterion. No proof of such a seed or invariant obtained. The bound does not say that all sparse additions to arbitrary G0 are easy; a general fixed graph may have m distinct neighborhood types, making (6) superpolynomial.

## 5. Status / next concrete target

Positive result: fractional direct sums up to polynomial-size changes, and an adaptive local-to-global criterion that does not reserve disjoint input blocks. The criterion supplies a way to bypass the disjoint-residual truth-table barrier in principle, not a solution of B. Negative result: sparse graph truncation is easy on symmetric backgrounds even for arbitrary invariant monotone properties; this rules out using an empty or ordinary clique-padded seed for the adaptive criterion at polyloglog update cost. The next test should use explicit asymmetric negative seeds, or an explicit monotone NP property not subject to graph symmetry compression. Need actual sparse-extension monotone lower bounds, not merely small general-circuit simulation or a dense local negative distribution. No new numeric CLIQUE negation bound this round; round 7 (HALF-CLIQUE) and round 13 (general explicit NP-complete family) remain the strongest established budgets in this project. Task C not initiated.

Literature: limited search of negation-limited circuits and monotone decomposition did not establish priority for the precise shifted-grid direct sum or adaptive criterion. Kardeş, arXiv:2612.00464, remains relevant for general monotone negation-budget results. Alon–Yuster–Zwick, Color-coding, JACM 1995 / ECCC TR94-009, https://eccc.weizmann.ac.il/report/1994/009/ , supplies the standard perfect-hash idea; the proof of (6) is self-contained and uses collision-as-acceptance plus AND over maps rather than assuming a standard algorithm is monotone. No claim of exhaustive literature comparison, Lean verification, or independent human review.

## Auditor revision (2026-12-15, second AI audit, run 238)

Scope: whole file read line by line; Sections 1 to 4 audited step by step and rederived by hand, with tests (audits/scripts/audit_fractional_direct_sum_adaptive_faces_pass1.py). Not audited: Section 5, the literature paragraph, the remark on R258. Verdict: second AI audit: no gap found. No statement was changed; remarks only. Details: audits/AUDIT_MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md.

1. Section 1: Lambda_S(g) is for g as a function of the variables of I; the components are restrictions of the sampled thresholds (constants substituted), zero components omitted. For i >= 1 the level ih - a is positive, so no cut is the constant 1.
2. Section 2: Lambda_S(f_i) is taken on the variables of block i, with the S attached to the total number n of bits; adding dummy variables does not change Lambda. In the consequence for circuits with T NOT gates, s >= n is also needed.
3. Section 3: W < n is not used in (5). In the closing remark the monotone size obtained from Lambda_S(g) <= 1/2 is O(J (S + log^2 J)) with J = O(n); the assumed lower bound must exceed this.
4. Section 4: (6) refutes the hypothesis of (5) at the state x = G0 only (Lambda_S = 0 once S is at least the size (6)); this suffices because the hypothesis of (5) includes the starting state. Formula checked on 7 vertices for D = 1, 2, 3.
