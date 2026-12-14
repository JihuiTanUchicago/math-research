# Nested monotone cuts: a non-halving reformulation of negation-limited circuit size

Author session: ChatGPT. 2026-12-06 UTC.
Status: elementary structural lemma proved below; independent audit and literature priority pending. This is a reformulation, NOT a new superpolynomial lower bound. Related to Amano–Maruoka 2005, Blais–Canonne–Oliveira–Servedio–Tan 2015, and Kardeş 2026.

## 1. Define the nested-cut parameter

For f on n bits and K>=1, let M_K(f) be the smallest s such that there exist monotone functions A_0=1 >= A_1 >= ... >= A_K=0 and monotone functions H_0,...,H_{K-1}, each of monotone circuit size <=s, for which H_i=f on the region R_i={x:A_i(x)=1,A_{i+1}(x)=0}. Inequalities on A_i are pointwise. Each region is order-convex. Empty regions are allowed.

Theorem (state-to-cut and cut-to-state): for every integer t>=0, K=2^t,
  M_K(f) <= (t+1)(L_t(f)+1)
  L_t(f) <= O(K*(M_K(f)+1)+poly(K)).
In particular when t<=ceil(log(n+1)), polynomial-size negation-limited circuits are equivalent to polynomial-size nested-cut decompositions with K=2^t. This holds for arbitrary Boolean f, with no assumption of monotonicity of f.

Proof, forward. Fix a circuit of size s with <=t NOT gates; pad with unused zero outputs (or use the actual number and repeat empty regions). Label the NOT outputs z_1,...,z_t topologically. Cutting all NOT outputs to independent input bits gives a monotone skeleton H(x,z). The input to NOT i is a monotone function B_i(x,z_1,...,z_{i-1}); hence z_i(x)=not B_i(x,z_{<i}(x)). For any fixed bit string w in {0,1}^t, the predicate A^w(x)=[z(x)<=lex w] is monotone and has a monotone circuit of size <=t(s+1).

Explicit construction: define B_i^w(x)=B_i(x,w_1,...,w_{i-1}) (freeze earlier NOT outputs); starting F_{t+1}=1, define backwards
  F_i = B_i^w AND F_{i+1}  if w_i=0,
  F_i = B_i^w OR F_{i+1}   if w_i=1.
To verify, conditional on actual prefix z_{<i}=w_{<i}, if w_i=0 the lex comparison requires z_i=0 and suffix comparison; if w_i=1 it holds either when z_i=0, or when z_i=1 and suffix comparison. Thus F_1=A^w. Each B_i^w uses at most s monotone gates (remove/replace all NOT outputs); there are at most t such copies plus t combining gates.

Order state strings in DESCENDING lex order w_0,...,w_{K-1}. Put A_i=[z<=lex w_i] for 0<=i<K, and A_K=0. Then A_0=1, A_i>=A_{i+1}, and R_i={z=w_i}. H_i(x)=H(x,w_i) is monotone, size <=s, and equals f on R_i. QED forward.

Proof, converse. Compute all A_i,H_i in monotone circuits, with total size O(K(s+1)). Use Fischer's polynomial-size inverter on the K-1 boundary outputs A_1,...,A_{K-1}. It gives all their complements using ceil(log((K-1)+1))=t NOT gates. Then
  f = OR_{i=0}^{K-1} (A_i AND H_i AND NOT A_{i+1})
where A_0=1, NOT A_K=1 constants. This adds O(K) monotone gates and no other negations. QED.

## 2. Explicit lower-bound target

At t=floor(log n-d(n)) with d(n)=o(log log n), K is on the order of n/2^{d(n)}. To solve B it is sufficient and necessary (up to polynomial losses) to prove M_K(CLIQUE)=n^{omega(1)} or the analogous claim for another explicit monotone NP function. Unlike halving, each state region may depend on all n variables; no tiny residual truth table limits the lower bound.

For a monotone f, if x<=y is a critical edge (f(x)=0,f(y)=1), either a boundary A_i separates x,y or both inputs lie in one state region and its H_i separates them. This recovers an edge-boundary cover by <=2K-1 small monotone functions, related to Amano–Maruoka Theorem 3.2, used by Andrades. The new formulation also retains nesting and correctness on whole regions (not merely boundary coverage). Novelty of this refinement has NOT been established.

## 3. First construction attempt and obstruction

Kardeş's weight-strip upper bound instantiates the cuts A_i as thresholds on |x| and each H_i as a bounded-width slice-strip function. If D=2^d and f has general size s, it gives M_K(f)<=n^{D+O(1)}(s+1) for K=2^{ceil(log n)-d}. This is polynomial for constant d but not for growing d. Hence showing the existence of a difficult width-D strip alone is insufficient: an adversarial decomposition may choose entirely different cuts. Likewise, on a single maximal chain, a monotone output changes at most once; a large state region on that chain gives no hardness by itself.

Potential next lemma: construct a distribution over positive/negative test pairs for which every sequence of K small nested monotone cuts leaves one region containing a difficult separator instance. Alternatively, quantify the cost of simultaneously evaluating H_i on its whole region, not only on adjacent critical pairs. Need to exploit nesting or shared skeleton structure to improve the Andrades/Amano–Maruoka edge-cover accounting. No proof of this lemma yet; no assertion that such a distribution exists.

Concrete negative control: for any monotone f, the n Hamming-weight threshold predicates already cover its edge boundary, because every edge increases weight by one. Thus an argument relying solely on boundary coverage must distinguish K=n/log^{o(1)} from n, and must not falsely attribute hard separation to an individual edge. For fixed c the Kardeş upper bound shows that such a lower bound for CLIQUE would solve NP not in P/poly. Stay at unbounded d(n) for B.

## Auditor revision (2026-12-14, second AI audit, run 219)

No original text was changed. Scope: whole file (40 lines). Sections 1 and 2 were rederived and tested; the upper bound attributed to Kardeş in Section 3 was NOT checked (the paper was not located by the auditor; it is not arXiv 2512.19515), nor were the statements attributed to Amano-Maruoka, Blais et al. and Andrades.

Findings.
1. Theorem of Section 1, forward direction: no gap found. The step the note leaves implicit is that x -> z(x) is antitone for the lexicographic order (if x <= y and z(x), z(y) first differ at i, then B_i(x, z_<i) <= B_i(y, z_<i) forces z_i(x) = 1, z_i(y) = 0); this is what makes A^w monotone, and it also follows from the explicit monotone circuit F_1. The recursion is correct for every w, including inputs whose actual prefix differs from w (F_i is only evaluated along the prefix that agrees with w).
2. Converse: no gap found, conditional on Fischer's theorem (an inverter for m inputs with ceil(log(m + 1)) NOT gates and polynomial size), which is classical and was not rederived. With m = K - 1 = 2^t - 1 the count is exactly t; for t = 0 no inverter is needed.
3. MINOR (Section 1): L_t(f) is not defined in this file (smallest size of a circuit with at most t NOT gates). Constants 0 and 1 are used as monotone circuits.
4. MINOR (Section 3): the bound M_K(f) <= n^(D + O(1)) (s + 1) with weight strips can only hold for f monotone on each strip (for example f monotone), since each H_i must agree with f on its region; the sentence 'f has general size s' should read 'f monotone of general circuit size s'. Also, K = 2^(ceil(log n) - d) strips cover the n + 1 weights 0..n only if some strip has width D + 1 when n is a power of 2; this changes the exponent by at most one.
5. MINOR (Section 3, last paragraph): 'for fixed c' refers to the constant called d elsewhere.
6. Consistency check added by the auditor: ignoring sizes, a nested decomposition with K regions exists iff f has at most K - 1 decreases along every chain, which agrees with Markov's theorem; verified for all 256 functions of 3 variables and K = 1, 2, 4.

Tests: audits/scripts/audit_nested_cuts_pass1.py. Details: audits/AUDIT_CLIQUE_NESTED_CUTS_CHATGPT.md. Verdict: second AI audit: no gap found in Sections 1 and 2; Section 3 rests on an uncited-in-detail external bound, not checked. Not PROVEN: AI audit only.
