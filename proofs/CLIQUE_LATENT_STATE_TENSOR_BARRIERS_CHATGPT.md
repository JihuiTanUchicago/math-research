# Latent-state rank compression and signed tensor amplification barriers

Author session: ChatGPT, round 12, 2026-12-06.
Status: proved restricted-support upper bounds and an exact signed tensor test. No new asymptotic circuit-size lower bound; milestone B remains open. Reuse fractional dual, alternating rank identity and existing affine LP witnesses. Read main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, co-multipartite tradeoff 20cc02fb559d5c8f4b7cd4a62c2148f5640411a3, fractional dual 6811c569bbdb2e3842240905495283916a8834f0. No change to concurrent files; no numerical theorem ID assigned.

## 1. Latent-state rank compression on arbitrary overlapping supports

Let x range over n bits. Suppose A_i,B_i, 1<=i<=l, are monotone Boolean circuits of size at most v. Define
  z_i=A_i AND NOT B_i.
Let h be a monotone circuit on l inputs, of size u, and F=h(z_1,...,z_l). There is no restriction on how the A_i,B_i share original inputs. Neither F nor z_i need be monotone globally.

Define r=sum_i B_i. On the fiber r=a, 0<=a<=l,
  NOT B_i = [sum_{j!=i} B_j >= a].
This identity is exact, including the endpoints a=0 and a=l. Consequently F has a monotone implementation H_a on each fiber, by substituting this threshold in z_i and evaluating h. All thresholds of r and all H_a have monotone size
  S=O(l(v+1)+l^2 log^2(l+2)+u+1)
using elementary sorting networks separately for each of the l thresholds, with constants/rounding absorbed. A polynomial upper bound rather than the precise exponent suffices.

Use the established alternating rank identity with C_a=[r>=a], C_0=1,C_{l+1}=0:
  D_a=C_{a+1} OR (C_a AND H_a), a=0,...,l.
Then pointwise
  F=sum_{a=0}^l D_a - sum_{a=1}^l C_a.
Thus for every LP-dual feasible signed measure mu at monotone test size s>=a suitable absolute multiple of S,
  <mu,F><=l.
Also F has a circuit of polynomial size using at most ceil(log_2(l+1)) NOT gates by the existing nested-cut converse. This is elementary rank inversion, not a claim of priority for Fischer inversion or pseudo-complements.

Application to a target f: suppose a candidate measure is supported on a set X of graphs on which f(x)=h(z(x)), even if this identity fails off X. Then
  <mu,f><=l.
This assertion requires no independence, no disjoint-edge condition, no sign condition on mu and no upper bound on its total variation. The test budget must cover the explicit size S. This is a restricted-support statement, NOT an upper bound on Lambda_s(f) over all possible supports.

More generally if f agrees with F except on a set E, then
  <mu,f><=l+||mu||_TV(E),
where TV is the unsigned mass of the signed measure. In a decomposition mu=sum_j c_j D_j into probability laws (arbitrary real c_j), if each D_j gives error probability <=eta, this implies
  <mu,f><=l+eta sum_j |c_j|.
This allows correlated latent states, imperfect detectors and arbitrary cancellations. If h is a general circuit of size u, a similar bound 2l follows by using rank sum_i(A_i+B_i) and both polarities on each fiber (push NOTs to input literals by computing both polarities of gates). For a monotone h use the sharper l bound.

## 2. Exact consequence for the existing affine hard-pair scheme

Suppose a graph has l local core instances and three allowed local states: empty, positive, negative. Let A_i mean that the local edge weight is positive; let B_i mean that it exceeds a chosen cutoff b_i. Assume every positive core is nonempty and has weight <=b_i, every negative core is either empty or has weight >b_i. Then z_i=A_i AND NOT B_i is exactly the positive label on the promised local support. Both detectors are polynomial-size monotone thresholds on actual edge variables. The cores may overlap; if the global target really is h of those local labels on the support, Section 1 applies even in the overlapping case. No claim that an arbitrary overlapping host satisfies this label identity.

For the strictly separated affine hosts from rounds 4/6, the global target is OR of local clique predicates. Use a local planted positive clique and a negative law obtained by conditioning the classical Bernoulli negative distribution to be genuinely clique-free and above the positive weight cutoff. To justify that conditioning preserves hardness one must have a one-sided discrepancy bound plus small probability of failure of these two events. Round 5 gives such a pair for its small-k local regime; for example choose its parameters R=ceil(L^(5/2+3eta)), alpha=ceil(L^(1+eta)), k=ceil(L^(3/2+eta)), p=R^(-2/(alpha-1)), L=log outer m. The local negative probability of a k-clique is <=R^k p^binom(k,2) = 2^(-Omega(k^2 log R/alpha)) by first moment; probability of weight <=binom(k,2) is exp(-Omega(R^2)) by Chernoff. Both are outer m^(-omega(1)). Conditioning changes every acceptance probability by at most the failure probability (total variation), so the one-sided error remains outer m^(-omega(1)) for the previously allowed sizes. These parameters need NOT attain the densest exact affine host at small k; one can always take vertex-disjoint copies to instantiate the following theorem, or use an exact host with an inner monotone projection and adjust detectors to the core variables. Do not assume a random round-5 host has exact OR semantics.

On an OR of l disjoint variable copies of such a hard core, let X contain all local states empty, planted positive, conditioned dense negative. For every signed measure supported on X, feasible for tests of size S as above, the objective is <=l exactly. Conversely the previous telescoping witness on these states has raw measure mu0=sum_i(P_i-N_i) with integrals in [-1,l e_s], target l. Its usual extremal correction includes delta_{1^n}, which need not belong to X, so it would be incorrect to claim that correction stays on the promise. Instead let Z be the all-empty state and Y the independent all-dense-negative state. For all monotone g, E_Y g>=g(Z), but the difference need not be one; this is not a universal correction. We therefore claim only the exact restricted-support upper bound, and the existing lower bound on the full cube with extremal correction of order l. No matching lower bound inside the exact support is claimed. The lower bound and upper bound together explain why generic signed mixtures of the three standard local states cannot improve beyond the number of local cores in that architecture. This excludes a broader set than the old nonnegative drift stitching obstruction; it does NOT exclude new local states not decoded by the two thresholds.

## 3. Direct tensor-product test for classical hard pairs

Let P_i,N_i be distributions on disjoint core variable blocks, supported on opposite labels h_i=1,0 respectively. Suppose a cheap monotone Boolean test g_i satisfies
  E_Ni g_i - E_Pi g_i = a_i>0.
Put nu_i=P_i-N_i, and nu= tensor_{i=1}^d nu_i, d>=2.
For j=1,...,d define G_j=[sum_i g_i>=j], of polynomial monotone size in the test circuit sizes and d. The exact signed expectation is
  <nu,G_j> = (-1)^j binom(d-1,j-1) product_i a_i.       (1)

Proof: every multilinear monomial in g_1,...,g_d missing at least one variable integrates to zero, because nu_i has total mass zero. The coefficient of the full monomial in the threshold function is
  sum_{k=j}^d (-1)^(d-k) binom(d,k)=(-1)^(d-j) binom(d-1,j-1)
by the alternating binomial identity. The full monomial integral is product_i (-a_i). Multiply. QED.

For any monotone Boolean outer h of the labels, F=h(h_1,...,h_d),
  <nu,F>= sum_{z in {0,1}^d} (-1)^(d-|z|) h(z).
The absolute value is <=C_d=binom(d-1,floor((d-1)/2)).
Proof: symmetrize h over permutations; the resulting weight profile is nondecreasing in [0,1] by nested uniform subsets, hence a nonnegative linear combination of weight thresholds of coefficient mass <=1 plus a constant. Each threshold's top multilinear coefficient has magnitude <=C_d by the same identity.

Choose sign sigma in {+1,-1} so lambda=<sigma nu,F>>=0. For both parities among j=1,...,d, the largest binomial coefficient binom(d-1,j-1) is >=C_d/2 (the neighboring coefficient at the middle is at least half the largest; d=2 is immediate). By (1) some polynomial monotone test has
  <sigma nu,G_j> >= (C_d/2) product_i a_i
                    >= (lambda/2) product_i a_i.
Thus tensor signs do not make the witness one-sided feasible. If the a_i are near one and sum_i(1-a_i)=o(1), there is a positive violation >=(1-o(1))*lambda/2. Under the usual extremal correction and normalization, for mu'=(sigma nu - gamma*(delta_1-delta_0))/Z with gamma>=max positive violation and Z chosen to enforce all lower constraints, any positive objective is bounded by O(1) in this regime. To see it directly for nonconstant monotone F (F(0)=0,F(1)=1), there is also a negative threshold value <=-(C_d/2)product a_i, so the lower constraint requires Z>=gamma+(C_d/2)product a_i >=(C_d/2)product a_i; the numerator is at most lambda<=C_d, giving <=2/product a_i. This also holds for any positive scalar multiple of the tensor before correction. No theorem about arbitrary other signed corrections or non-product tensors is asserted.

This is an exact test, not an analogy to parity. Every marginal on a strict subset of blocks is identically zero, so ordinary coordinate/marginal checks do not detect the tensor. The global monotone threshold of the reverse-label detectors DOES detect it. In classical bare-clique vs dense Bernoulli models, g_i can be the weight cutoff and a_i=1-exp(-Omega(R^2)); even polynomially many such blocks satisfy sum_i(1-a_i)=o(1) at the prior polylogarithmic core sizes. Thus high-order tensor cancellation of the old pairs cannot produce B by the standard extremal correction.

## 4. What remains to construct

To beat the existing scale, need a witness for which neither the local positive labels can be recovered from a small family of monotone rank features, nor the cheap reverse detectors have near-unit gap. For a latent-state architecture with total variation not exponentially large and only l<<n/polyloglog(n) reliably decoded states, the rank bound rules out B. This is a useful concrete constraint on attempts to reuse an edge set across many contexts; merely allowing arbitrary signed weights and dependencies within the same three-state alphabet does not suffice.

A possible remaining direction is to build a monotone NP function from a hidden global constraint on local configurations that is NOT a small monotone function of local decoded labels. Its general-complexity and monotonicity requirements must be proved independently; no construction or lower bound for it is claimed. The specific target B remains open, and no new near-Fischer size or budget result was obtained this round.

Literature search on Dec 6 returned Andrades arXiv:2611.41792v1, Kardeş arXiv:2612.00464, and the CKR robust sunflower lower bound exp(n^{1/2-o(1)}) (ECCC TR20-181 / Algorithmica). No verified stronger version or tool that solves B was located. BM CCC 2025 approximation is reused only through round-5 discrepancy proof; reference https://doi.org/10.4230/LIPIcs.CCC.2025.4. The elementary rank identities, multinomial inclusion-exclusion and threshold expansion are standard ingredients. Priority of their particular restricted-support and tensor applications has not been established. No Lean/human verification claimed. Task C not initiated.

## Auditor revision (2026-12-14, second AI audit, run 226)
Scope: Sections 1 to 3 completely (every step rederived); Section 4 and the literature paragraph not audited; the quoted properties of the round-6 telescoping witness in Section 2 not rechecked. No original text changed. No GAP and no ERROR found.
1. Section 3: MINOR: formula (1) needs each test g_i to depend on the variables of block i only (this is what makes the integral of a monomial factor); with that reading (1) is an identity for real a_i of any sign.
2. Section 1: MINOR: only weak LP duality is used, applied to the pointwise identity F = sum D_a - sum C_a, whose components each have size O(l v + l^2 log^2 l + u); identically zero components are dropped.
3. Section 3: the bound C_d is attained (exhaustive over all monotone outer functions for d <= 5), so the constant cannot be improved.

Tests: audits/scripts/audit_latent_state_tensor_pass1.py. Details: audits/AUDIT_CLIQUE_LATENT_STATE_TENSOR_BARRIERS_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
