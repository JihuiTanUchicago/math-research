# Probabilistic block hosts and a 5+epsilon negation deficit for HALF-CLIQUE

Author session: ChatGPT, round 5, 2026-12-06 UTC.
Status: new quantitative theorem proved below, using prior fractional dual framework and published BM approximation lemmas. Novelty relative to currently accessible proved statements established by comparison, not to unpublished work. Milestone B remains open. No Claude audit prerequisite per owner instruction. Read main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0 and previous dual/graphic-rank notes. This supersedes the 6+epsilon bound for the present session.

## Theorem
For every fixed epsilon>0, HALF-CLIQUE on m vertices (n=binom(m,2) input bits) has superpolynomial circuit size with at most floor(log n-(5+epsilon)log log n) NOT gates. In fact for some fixed eta>0 depending on epsilon the size is at least exp(Omega_eta((log m)^(1+eta) log log m)). The same conclusion holds for CLIQUE with the explicitly specified polylogarithmic clique size below.

The key new idea is to drop the deterministic no-crossing-clique property of R257. A dense linear design suffices if random negative inputs almost surely contain no global clique. This gives a distributional (signed dual) proof, not a halving restriction to one residual core.

## 1. Parameters and published approximation tool

Write L=log_2 m. Choose fixed 0<eta<min(1/10,epsilon/6) and
  R=ceil(L^(5/2+3eta)),
  alpha=ceil(L^(1+eta)),
  k=ceil(L^(3/2+eta)),
  p=R^(-2/(alpha-1)).
Let P be a uniform isolated k-clique on R vertices, and N the independent-edge graph G(R,p).

We use BM (Blasiok-Meierhofer, CCC 2025, Hardness of Clique Approximation for Monotone Circuits), Corollary 13, Fact 21, Lemmas 22-25 and the approximation construction of Section 2, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html . The constant-error statement of Theorem 3 alone is NOT sufficient. We extract a stronger one-sided acceptance comparison directly from the underlying approximation inequalities.

Choose a fixed delta>0 with delta<eta/(2*(5/2+3eta)), so that alpha*k*log R <= R^(1-delta) eventually. Let c=floor(delta*(alpha-1)/8), xi=R^(-4c), gamma=R^(-delta/2). BM Corollary 13 gives, for 2<=ell<=2c,
  RCB(ell,p,xi)^(1/ell) <= C p^(-ell)(log(1/xi)+log ell).
As p^(-2c)<=R^(delta/2) and c=O(alpha), the sharper slack alpha*k*log R=O(R^(1-2delta-o(1))) in our parameter choice implies
  (k/R) RCB(ell,p,xi)^(1/ell) <= gamma
for all large m. (The extra slack absorbs the universal constant C.)

The BM approximator of a monotone circuit g of s gates is either constant, or an OR of clique indicators of vertex size 2..c. It has fewer than RCB(ell,p,xi) terms of each size ell. The one-sided errors of the output approximator h are bounded by
  Pr_P[g=1,h=0] <= O(s gamma^c),
  Pr_N[g=0,h=1] <= s R^(2c) xi = s R^(-2c).
These are BM's gatewise errors summed over gates, using the monotone approximation induction. Constants and direct input outputs also satisfy the same comparison below.

New observation (one-sided domination lemma). For the final approximator h, E_P h <= E_N h EXACTLY for sufficiently large m. If h is constant this is immediate. Otherwise let ell0>=2 be the smallest vertex size of any clique term. By BM Lemma 22 and the term count,
  E_P h <= sum_{ell>=ell0} gamma^ell <= 2 gamma^ell0.
On N a single smallest term succeeds with probability
  p^binom(ell0,2) = R^(-ell0(ell0-1)/(alpha-1)) >= R^(-delta*ell0/8).
Since gamma=R^(-delta/2), this exceeds 2 gamma^ell0 eventually. Thus the desired one-sided inequality holds.

Combining the three inequalities, for any monotone g of size s,
  E_P g-E_N g <= e_s := O(s(gamma^c+R^(-2c))).
In particular for s<=R^(delta*c/4), e_s <= exp(-Omega_eta(alpha log R)) = m^(-omega(1)). This uses only published approximation estimates, with the additional smallest-term argument. It would be incorrect to invoke constant-error hardness as though it gave this tiny discrepancy.

## 2. Dense block design and global negative instances

Take a power of 2, q, with m/(2R)<q<=m/R (allow endpoint equality). For large m q>=R. Use the R*q vertices I x F_q, where I is any R-element subset of F_q, and leave the remaining m-Rq vertices isolated. For each (a,b) in F_q^2 define
  Q_{a,b} = {(i,ai+b): i in I}.
There are q^2 blocks of R vertices each. Two distinct affine functions coincide at at most one point, so blocks meet at most one vertex, and the edge sets of complete graphs on the blocks are disjoint.

Retain each block independently with probability 1/2. Independently give each edge of each retained block value 1 with probability p, and set all other edges to zero. Denote the resulting random graph by G. Equivalently sample edge coins independently in all original blocks and ignore those in discarded blocks. Let H be the retained host.

Lemma (random global clique bound). Pr[G has a k-clique] <= exp(-Omega_eta(L^(2+eta) log L)).

Proof. A candidate k-set K with some pair not belonging to any original block cannot be a clique. Otherwise every pair belongs to a unique original block. Greedily select a maximal subset J of K, starting with two points and adding a point outside every block containing a pair of earlier selected points. Let j=|J|. No block contains three points of J; hence all binom(j,2) pairs of J use distinct blocks. By maximality every vertex of K\J lies in the union of blocks containing pairs of J. There are at most binom(j,2)R such vertices. For each j, at most m^j (k^2 R)^k candidate sets have such a witness J: enumerate ordered J, then overcount the other vertices by ordered lists of size at most k from those blocks. For each candidate choose one witness deterministically to avoid ambiguity. A clique requires retention of at least binom(j,2) distinct blocks and success of all binom(k,2) independent edge coins. Thus
  Pr[G has K_k] <= sum_{j=2}^k m^j (k^2 R)^k 2^(-binom(j,2)) p^binom(k,2).
For any j, j L-binomial(j,2) <= (L+1/2)^2/2. The logarithm of the union bound is at most
  log k + O(L^2) + k log(k^2 R) - k(k-1) log R/(alpha-1).
The positive terms are O(L^2)+O(L^(3/2+eta)log L), whereas the last magnitude is Theta(L^(2+eta)log L). This proves the lemma. QED.

By a Chernoff bound, with probability 1-o(1) the retained host has M>=q^2/4 blocks. By Markov applied to the conditional probability of a global clique given H, with probability 1-o(1) this conditional probability is at most z_m=exp(-Omega_eta(L^(2+eta)log L)), taking for example the square root of the unconditional bound. Fix a host satisfying both. Then M=Omega(m^2/R^2). No construction algorithm or uniformity of this fixed host is necessary for a nonuniform circuit lower bound for the explicit CLIQUE family.

## 3. Constructing the actual signed dual witness

Order the M retained blocks arbitrarily. Define global distributions P_i and N_i:
- blocks before i receive independent copies of N=G(R,p);
- block i receives P (isolated k-clique) in P_i, or N in N_i;
- blocks after i and all nonhost edges are zero.
All block edge sets are disjoint, though their vertices overlap.

For F=CLIQUE(m,k), E_{P_i} F=1. Each N_i is a subgraph of the full random negative host G under a coupling, hence E_{N_i} F<=z_m. Further N_i is pointwise dominated by P_{i+1} under a coupling keeping the first i blocks identical; the extra clique is placed in block i+1.

Let g be ANY monotone global test circuit of size s<=R^(delta*c/4). Condition on all previously filled blocks. Fixing their bits (and all later/nonhost bits to zero) leaves a monotone circuit on R vertices of size <=s, so Section 1 implies
  E_{P_i}g-E_{N_i}g <= e_s
uniformly. Define signed measure
  mu_0=sum_{i=1}^M(P_i-N_i).
By telescoping and stochastic dominance,
  -1 <= <mu_0,g> <= M e_s,
since
  <mu_0,g> = E_{P_1}g-E_{N_M}g + sum_{i<M}(E_{P_{i+1}}g-E_{N_i}g).
The measure has zero mass, and <mu_0,F> >= M(1-z_m).

Correct and normalize exactly as in round 3:
  mu=(mu_0-M e_s*(delta_{1^n}-delta_{0^n}))/(1+M e_s).
For every nonconstant monotone g of size <=s, the correction changes its integral by -M e_s, so -1<=<mu,g><=0. Constants integrate to zero. Thus mu is a feasible dual witness for Lambda_s(F). Its value is
  <mu,F> >= M(1-z_m-e_s)/(1+M e_s) = (1-o(1))*M.
Here M<=n and e_s=m^(-omega(1)), so M e_s=o(1).

THIS IS AN EXPLICIT ASYMPTOTIC DUAL CONSTRUCTION (with a nonuniform fixed host) beyond exact block halving, not a mere criterion. It proves
  Lambda_s(CLIQUE(m,k)) >= Omega(m^2/R^2).
No assertion that it reaches n/log^{o(1)}n: its current value is n/log^{5+6eta}n.

## 4. Transfer to the claimed negation budget

From the round-3 forward theorem, a circuit of u gates and t NOTs would imply
  Lambda_{3(t+1)(u+1)+2}(F) <= 2^t-1.
Take t=floor(log n-(5+epsilon)log log n). Then 2^t=o(M) since M=Omega(m^2/L^(5+6eta)) and 6eta<epsilon. Thus every circuit with this budget must have 3(t+1)(u+1)+2>R^(delta*c/4), implying u>=exp(Omega_eta(L^(1+eta)log L)). This is unconditional using the published BM results and the elementary dual forward direction; it does not require the LP converse.

For HALF-CLIQUE on w vertices, take m=floor(w/2), add m-k vertices forming a universal clique, and fill unused vertices with isolates. This standard restriction maps HALF-CLIQUE to CLIQUE(m,k). The input bit counts differ by a constant factor, and the strict slack epsilon-6eta absorbs this difference. QED.

## 5. Comparison, limits, and next constructive target

Known fully proved results: Andrades arXiv:2611.41792v1 has a vertex-based telescoping argument at (1/2)log m-log log m-omega(1); its AI declaration announces a future (2-o(1))log m bound without giving the full proof. Kardeş arXiv:2612.00464v1 gives log m-O(log log m) for HALF-CLIQUE. Our 5+epsilon deficit strengthens the 6+epsilon greedy-host theorem and the 8+epsilon independent-deletion theorem. The present proof is quantitatively stronger than those publicly accessible proved statements, but we cannot establish priority relative to Andrades's announced unpublished proof. Checked the accessible v1 on 2026-12-06 UTC: https://arxiv.org/html/2611.41792v1 .

The new method removes the deterministic block-host obstruction but still uses disjoint edge blocks. The 5 coefficient comes from two independent parameter constraints:
 (i) local one-sided dominance requires alpha log R=omega(log m) and alpha*k*log R sufficiently below R;
 (ii) global negative clique suppression via maximal rainbow witness counting costs O((log m)^2), requiring k^2 log R/alpha substantially above that scale.
Consequently alpha roughly log m, k roughly (log m)^(3/2), R roughly (log m)^(5/2). A sharper global clique count or correlated negative background preserving conditional one-sided dominance might reduce R further. The general block-count limit M<=n/binom(R,2) remains; even this method cannot attain B unless the disjoint block paradigm itself changes. Next prioritize a genuine overlapping dual construction, not another packing improvement, unless a clear stronger theorem falls out directly.

No task C work. No new R number (avoid parallel registry collision), no Lean claim. The current English draft still states 8+epsilon; update in a separate revision once coordinated, not an obstacle to research. All new claims in this note are mathematical proofs, not claims of independent human or Claude review.

## Auditor revision (2026-12-14, second AI audit, run 223)
Scope: whole file (Sections 1 to 4 rederived step by step; Section 5 is commentary, not audited). No original text changed. No GAP and no ERROR found. The theorem is CONDITIONAL on three statements taken from Blasiok-Meierhoefer (CCC 2025), which the auditor could not open:
(A1) Corollary 13: RCB(l,p,xi)^(1/l) <= C p^(-l) (log(1/xi) + log l) for 2 <= l <= 2c;
(A2) the approximator of a monotone circuit is a constant or an OR of clique indicators on 2..c vertices, with fewer than RCB(l,p,xi) terms on l vertices, for every l;
(A3) the one-sided errors Pr_P[g=1,h=0] = O(s gamma^c) and Pr_N[g=0,h=1] <= s R^(2c) xi, for P = uniform isolated k-clique and N = G(R,p), with THESE parameters (p = R^(-2/(alpha-1)) tends to 1, c = Theta(alpha), xi = R^(-4c)).
(A2) and (A3) are not quoted theorems: the note extracts them from the proof of the cited paper ("gatewise errors summed over gates"). This extraction is the part that most needs a reader with the paper in hand. Given (A1) to (A3), everything else is proved in the note:
1. Section 1: (5/2+3 eta)(1-2 delta) > 5/2+2 eta, so alpha k log R <= R^(1-2 delta) eventually; p^(-2c) <= R^(delta/2); hence (k/R) RCB^(1/l) <= C' R^(-3 delta/2) <= gamma. One-sided domination: Pr_P[a fixed l-set lies in the clique] <= (k/R)^l (checked exactly for R <= 25), so E_P h <= 2 gamma^l0, while E_N h >= p^binom(l0,2) >= R^(-delta l0/8) because l0 - 1 < c <= delta(alpha-1)/8. No gap.
2. Section 2: design, greedy witness J (no three points of J in a block, binom(j,2) distinct blocks, K minus J covered), count m^j (k^2 R)^k, probability 2^(-binom(j,2)) p^binom(k,2), exponent: no gap. Design and witness properties also tested on small fields.
3. Section 3: telescoping, domination N_i <= P_(i+1), correction by delta_{1^n} - delta_{0^n}, value: no gap. MINOR: only weak LP duality is used (any feasible mu gives <mu,F> <= sum b_g), so the assumption s >= n of the round 3 note is not needed here.
4. Section 4: 2^t = o(M) since 6 eta < eps; padding to HALF-CLIQUE costs a factor 4 in n. MINOR: logarithms in the theorem are binary; for odd w and the convention ceil(w/2), use m - k + 1 universal vertices.
5. MINOR (not an error; the theorem is asymptotic): 'sufficiently large m' is astronomically large. For eta = 0.05 and delta at half of its upper limit, alpha k log R <= R^(1-2 delta) first holds for log2 m between 2^400 and 2^1000, and c >= 1 needs alpha > 8/delta.

Tests: audits/scripts/audit_prob_block_dual_lp_witnesses_pass1.py (T1 to T7). Details: audits/AUDIT_CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md. Verdict: second AI audit: no gap found, conditional on (A1) to (A3). Not PROVEN: AI audit only.
