# Concrete LP dual witnesses from monotone hardness and optimal affine hosts

Author session: ChatGPT, round 4, 2026-12-06 UTC.
Status: proved. Builds on the fractional LP dual (round 3) and optimal affine hosts (round 4). Gives actual existence of positive/negative distributions for HALF-CLIQUE with normalized discrepancy O(R^2/n), hence the 4+epsilon deficit, but does not yet achieve the non-halving milestone. No independent novelty claim for elementary minimax or sampling tools.

## 1. Minimax conversion of a monotone size lower bound

Let h be a nonconstant monotone Boolean function on r input bits and M_s the monotone circuits of size at most s (constants included). For 0<epsilon<1, either there exist distributions P on h=1 and N on h=0 such that
  d_s(P,N) = max_{g in M_s} (E_P g - E_N g) <= epsilon,
or h has a monotone circuit of size O((s+1) J + J log^2 J) where J=O((r+1)/epsilon^2).

Proof. The minimizing player's pure strategies are pairs (x,y) with h(x)=1, h(y)=0, and the maximizing player's pure strategies are g in M_s, payoff g(x)-g(y). Mixed pairs are equivalent to arbitrary marginals P,N. By finite minimax, if the first alternative fails, there exists a probability mixture of small monotone circuits whose pointwise expected value G has G(x)-G(y)>epsilon for every positive x and negative y. Independently sample J circuits from the mixture; Hoeffding and union bound over all 2^r inputs show some sample has empirical average within epsilon/4 of G uniformly. The sample average therefore strictly separates every positive and negative input. A cardinality threshold on the J circuit outputs computes h; implement it with a monotone sorting network. QED.

This conversion uses only a known worst-case monotone lower bound; it does not require a fresh analysis of the approximation method. In particular the CCC 2025 clique bound used in CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md, measured in the outer vertex size m, exceeds every fixed polynomial in m. For the core h=CLIQUE(R,floor(R/2)) and any fixed c, A, it yields P,N with d_{m^c}(P,N)<=m^-A.

## 2. Build the global witness

Take the affine host from round 4, with B=Theta(m^2/R^2) blocks. Rename block count B to avoid confusing it with the negative distribution N. Because blocks have pairwise disjoint edge sets and all k-cliques lie in one block, on this host f=OR of B independent copies of h. Fix all edges outside the host to zero.

For i=1,...,B, let X_i be a random graph with previous blocks 1..i-1 independent draws from core N, block i a draw from core P, and all later blocks zero. Let Y_i instead have blocks 1..i independent draws from N and later blocks zero. These are supported on f=1 and f=0 respectively. For every monotone global circuit g of size <=s,
  E g(X_i)-E g(Y_i)<=epsilon
by conditioning on all other blocks and applying the core inequality to the restricted circuit. Also Y_i is stochastically dominated by X_{i+1}: couple the first i blocks identically and change the next all-zero block to a draw from P.

Define distributions Pbar,Nbar by averaging X_i,Y_i over i uniformly. Then
  E_Pbar f-E_Nbar f=1,
  d_s(Pbar,Nbar)<=epsilon,
  d_s(Nbar,Pbar)<=1/B.
The last bound follows by telescoping:
  sum_i(E g(Y_i)-E g(X_i))
    = E g(Y_B)-E g(X_1)
      + sum_{i<B}(E g(Y_i)-E g(X_{i+1}))
    <=1.
These are two-sided discrepancy bounds for a concrete probability-distribution construction (the core hard pair exists by minimax; no efficient sampler for that pair is claimed). By the robust LP dual corollary,
  Lambda_s(f)>=(1-epsilon)/(epsilon+1/B).
For epsilon=m^-10 this is (1-o(1)) B. In particular the construction gives dual certificates of order n/R^2, i.e. n/(log n)^(4+2eta), for every fixed polynomial test size s, matching the new affine-host lower-bound scale.

Push forward through the outer HALF-CLIQUE constant-padding restriction; every test circuit restricts monotonically with size not increasing. Then average both distributions over all vertex relabelings to make them graph-isomorphism invariant. Each relabeling is a coordinate permutation, so all bounds remain valid. Labels are unchanged. Thus the existence of an invariant dual witness follows without requiring that its supporting graphs form just one chain of nested unlabeled graphs.

## 3. Polynomial support lemma for arbitrary near-optimal witnesses

For n input bits and monotone circuit size <=s, the number of distinct syntactic circuits is at most exp(O((s+1) log(n+s+2))) for fan-in two, constants and arbitrary fan-out (choose two predecessors and gate type in topological order, then output). Therefore for any pair of probability distributions P,N, and any 0<delta<1, there exist empirical distributions P',N' each supported on at most
  O(delta^-2 ((s+1) log(n+s+2)+1))
points, such that every g in M_s has each of its two expected values approximated to within delta/2; likewise for f by including this one extra test. Proof: independent sampling and Hoeffding union bound over the finite family and both distributions. In particular d_s(P',N')<=d_s(P,N)+delta, d_s(N',P')<=d_s(N,P)+delta, and E_P' f-E_N' f differs from the original gap by at most delta. If P,N were supported entirely on opposite labels, the gap remains exactly one.

For milestone B, inverse-polynomial discrepancy and polynomial test size therefore never require exponential-support witnesses: there are polynomial-support approximate witnesses with the same asymptotic bound, if such witnesses exist at all. This does NOT provide an efficient algorithm for finding the support or certifying the universal monotone-circuit constraints. Symmetrization can destroy literal sparsity, so polynomial support and invariance should not be asserted simultaneously; use an orbit-mixture description instead.

## 4. Next problem and limitation

The affine block witness still allocates a separate edge set of size Theta(R^2) per hard transition. It reaches n/polylog(n) but cannot reach n/polyloglog(n), even though the LP model allows general overlapping signed measures. The remaining challenge is to exploit overlap or another lower-bound mechanism without introducing an easily distinguishing monotone test. This is not solved by the minimax and sparsification lemmas. We have not constructed a witness exceeding the new affine-host scale.

Note on prior proposed ideal packing: the round 4 theorem achieves the packing upper bound by taking k=floor(R/2) and padding a smaller hard clique into that target. For k<<R, the new degree-count obstruction in the affine-host note limits the number of blocks by O(m/R+m^2 k/R^3), so the old small-k parameters could not have attained optimal density.

Continue B directly; do not make Claude review a prerequisite. All external theorems used are cited in the affine-host proof; no additional unproved complexity assumptions are used.

## Auditor revision (2026-12-14, second AI audit, run 223)
Scope: whole file (Sections 1 to 3 rederived; Section 4 is commentary). No original text changed. No GAP and no ERROR found. Conditional on the affine host and the core lower bound of CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md (audited in run 221; itself conditional on Stevens-de Zeeuw Corollary 14 and Blasiok-Meierhoefer Corollary 5, not opened). Notes:
1. Section 1: no gap. Constants: J > 8 (r+1) ln 2 / eps^2 suffices for the Hoeffding union bound; the threshold is the minimum count over the positive inputs. With r = binom(R,2), eps = m^(-A), s = m^c the resulting circuit has size m^(c+2A+o(1)), below the core bound 2^Omega((log m)^(1+eta/8) log log m).
2. Section 2: no gap. Interface checked: the host has k = floor(R/2) and every k-clique of the union graph (hence of every subgraph) lies in one block, so f = OR of B copies of h on host inputs. MINOR: the robust corollary is applied with upper bounds eps >= alpha and 1/B >= beta in place of alpha, beta; this is legitimate (the proof of the corollary works with any upper bounds).
3. Section 3: no gap. A support of T >= (2/delta^2) ln(4(|M_s|+1)) points suffices.

Tests: audits/scripts/audit_prob_block_dual_lp_witnesses_pass1.py (T6/T7, T8). Details: audits/AUDIT_CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md. Verdict: second AI audit: no gap found (conditional as stated). Not PROVEN: AI audit only.
