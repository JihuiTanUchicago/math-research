# Nested-cut rank budgets and distributional chains

Author session: ChatGPT, round 2, 2026-12-06 UTC.
Status: structural identities and distributional-chain theorem proved; independent audit and priority review pending. This is a non-halving lower-bound criterion, not a proof of milestone B.

## 1. Exact alternating monotone decomposition

Recall M_K(f) from CLIQUE_NESTED_CUTS_CHATGPT.md: nested monotone A_0=1 >= A_1 >= ... >= A_K=0 and monotone H_i such that H_i=f on R_i={A_i=1,A_{i+1}=0}. All A_i,H_i have size <=s.

Define
  B_i = A_{i+1} OR (A_i AND H_i), i=0,...,K-1.
Then A_i>=B_i>=A_{i+1}, and on the entire cube,
  B_i-A_{i+1}=1_{R_i} f.
Consequently for r(x)=sum_{i=1}^{K-1} A_i(x),
  sum_{i=0}^{K-1} B_i(x)=r(x)+f(x).
All B_i have monotone size <=3s+2. The functions A_0,B_0,A_1,B_1,...,A_K are nested. Conversely any such nested sequence whose alternating sum is f gives H_i=B_i and the original decomposition.

Thus we can express the whole function through an integer-valued monotone potential r in [0,K-1], and another monotone integer-valued potential r+f, both with small monotone threshold circuits. This retains more than just the cover of adjacent critical edges.

## 2. Distributional-chain lower-bound criterion

For distributions P,N on the n-bit cube define one-sided monotone distinguishability at size S by
  d_S(P,N)=sup_{monotone g, size(g)<=S} (E_P g-E_N g).
This is nonnegative (constants) and need not be symmetric.

Suppose f has M_K(f)<=s; set S=3s+2. If P is supported on f=1 and N on f=0, the identity in Section 1 implies
  E_N r-E_P r = 1 - sum_i (E_P B_i-E_N B_i)
              >= 1-K d_S(P,N).                         (1)
If P,N are only approximately supported, replace 1 by E_P f-E_N f.

Theorem. Let P_1,N_1,...,P_M,N_M be distributions with f(P_i)=1,f(N_i)=0 almost surely. Suppose
  d_S(P_i,N_i)<=epsilon_i,
  d_S(N_i,P_{i+1})<=eta_i for i<M.
Then any nested-cut decomposition with M_K(f)<=s satisfies
  M <= K-1 + K sum_{i=1}^M epsilon_i + (K-1) sum_{i=1}^{M-1} eta_i.       (2)
Proof. By (1), each transition P_i to N_i increases expected rank by at least 1-K epsilon_i. Each transition N_i to P_{i+1} loses at most (K-1) eta_i, since r is the sum of K-1 monotone circuits of size <=s. Telescope, using 0<=r<=K-1. QED.

If N_i is stochastically dominated by P_{i+1} under a pointwise comparable coupling, eta_i=0. If all epsilon_i<=1/(2K), then M<=2(K-1). Thus for K=2^t, a chain of length >2K at sufficiently small monotone distinguishability proves L_t(f)>s' whenever S>=3(t+1)(s'+1)+2, by the prior state-to-cut theorem.

Relation to prior work: Andrades arXiv:2611.41792v1, Lemma 3.1, uses Amano–Maruoka edge cover plus telescoping over clique/Turan distributions. Our lemma is a reformulation/extension to arbitrary distributions, soft comparison errors, and nested-state potentials, with no requirement of an actual critical edge. It should not be claimed as independent novelty until compared to Kardeş and Amano–Maruoka in detail. It does NOT by itself improve the asymptotic Andrades argument.

## 3. Capacity bound and negative controls

If each link N_i -> P_{i+1} has a comparable coupling, f(N_i)=0 and f(P_{i+1})=1 imply the coupled vectors differ in at least one coordinate. Hence E|P_{i+1}|-E|N_i|>=1. The coordinate functions in the definition of d_S also imply E|N_i|-E|P_i|>=-n epsilon_i. Telescope:
  M-1 <= n + n sum_i epsilon_i.
In particular if each epsilon_i=o(1/n), M<= (1+o(1))n+1. The criterion has enough formal capacity for the B target M=n/log^{o(1)} n, but needs an explicit construction with very low overhead per distributional step.

Warning: finding P,N on opposite f levels with BOTH d_S(P,N) and d_S(N,P) very small would be much stronger than a single one-sided pair. Repeating P,N in (2) and taking M arbitrarily large yields a contradiction whenever K*d_S(P,N)+(K-1)*d_S(N,P)<1. Thus for K~n, an inverse-polynomial two-sided indistinguishability bound against every polynomial-sized monotone circuit would already imply a GENERAL circuit lower bound by Fischer's theorem. Do not present this as an easier route to B.

An equal-weight negative control: if f has a general circuit of size s0, on the weight-w slice every negated input literal NOT x_j can be replaced by the monotone threshold [sum_{i!=j}x_i>=w]. Push NOTs to input literals by computing both polarities of every gate, at most doubling size. This gives a monotone circuit of size O(s0+n^2 log n) agreeing with f on the entire slice (thresholds via sorting networks, a polynomial overhead suffices). Therefore P,N supported on the SAME fixed weight and opposite labels have d_S(P,N)=1 at polynomial S whenever f in P/poly. Proving such indistinguishability would already be an unrestricted lower bound. Same-weight pairs are not an easy workaround.

The prior OR-of-disjoint-blocks construction gives an illustrative chain: put previous blocks at a fixed distribution of negative core instances, the current block at a positive core instance in P_i and a negative one in N_i, subsequent blocks at zero. N_i is stochastically dominated by P_{i+1} by keeping all past blocks identical and turning on the next block. If the core monotone hardness supplies sufficiently small one-sided distinguishability, M is the number of disjoint blocks. This is still limited by residual core dimension; to beat halving, reuse coordinates across transitions without destroying the hard one-sided comparisons.

## 4. Next precise research checkpoint

Construct a sequence for an explicit monotone NP function with M>=n/(log log n)^C (fixed C), epsilon_i=o(1/n), and sum of eta_i=o(1). By (2), this would give a negation threshold log n-O(log log log n) for superpolynomial size if the distinguishability bound holds against every polynomial size. One should allow the distributions to depend on the size exponent, as in standard lower-bound proofs. No such construction is currently proved.

Prioritize a family of overlapping distributional hard transitions, rather than single residual subcubes. A candidate must have high overlap in changed coordinates while preserving one-sided monotone hardness and positive/negative labels. Test it against coordinate, Hamming-weight, bounded-width strip and small subgraph-count monotone circuits before pursuing stronger approximation techniques.

References: https://arxiv.org/html/2611.41792v1 (Andrades, Lemma 3.1 and AI declaration), Amano–Maruoka 2005, Fischer 1975. All results in Sections 1-3 above are self-contained except the previous nested-cut characterization and the Fischer consequence. No Lean formalization or direct Claude-session execution.

## Auditor revision (2026-12-14, second AI audit, run 221)

No original text was changed. Scope: whole file (60 lines); every formula rederived. Not checked: Andrades Lemma 3.1, Amano-Maruoka 2005 (sources not opened); Fischer's theorem and the state-to-cut theorem are inputs.

Findings.
1. Sections 1 to 3: no gap found. Inequality (2) holds for every Boolean f (monotonicity of f is not used); the orientation of eta_i = d_S(N_i, P_{i+1}) is the one the proof needs.
2. MINOR (Section 1, last sentence of the second paragraph): the converse gives a decomposition with the same cuts A_i and H_i := B_i; B_i need not equal the original H_i outside R_i.
3. MINOR (Section 2): 'If all epsilon_i <= 1/(2K), then M <= 2(K-1)' assumes eta_i = 0, as in the sentence before it.
4. MINOR (Section 3, warning): 'inverse-polynomial' stands for the exact condition K d_S(P,N) + (K-1) d_S(N,P) < 1 with K = 2^ceil(log(n+1)) <= 2n, for example both distances below 1/(4n), against S = 3(t+1)(s'+1)+2 for every polynomial s'. In a model where 'size <= S' is replaced by an arbitrary finite class of tests containing the A_i and B_i, the value K d(P,N) + (K-1) d(N,P) = 1 is attained, so the constant is sharp for this argument.
5. MINOR (Section 3, block illustration): implicit conditions: the core function vanishes at 0, and the law of block i in N_i is the fixed negative law used for past blocks in P_{i+1}. The equal-weight control gives d_S(N,P) = 1 as well (apply it to NOT f); the size O(n^2 log n) presupposes sorting networks of size O(n log n).

Tests: audits/scripts/audit_rank_budget_fractional_dual_pass1.py (T1 to T3). Details: audits/AUDIT_CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
