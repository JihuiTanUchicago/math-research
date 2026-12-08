# The 4-clique parity has bias exp(-c n^2): a self-contained account of the chain (Claude line)

Status: PENDING AUDIT. This document consolidates R574, R575, R605, R607, R612, R613, R615, R618, R619 (Sections 441.1-441.3), R620 and R622 (i) into one proof. It makes no claim beyond those entries. Its purpose is to let an auditor check the argument in one place, with every conditioning step and order of quantifiers explicit.

## Theorem

Let p in (0, 1/2] be fixed and let x be a p-random graph on [n] (each edge present independently with probability p). Let P(x) = sum over 4-sets {a,b,c,d} of the product of the six edge indicators (mod 2), the 4-clique parity, and bias_p(P) = E (-1)^P(x). There is c = c(p) > 0 such that for all large n
  |bias_p(P)| <= exp(-c n^2).
Planted version: if a vertex set K with |K| = k <= n/8, chosen independently of the vertex partition below, has all its edges forced present and all other edges are p-random, the same bound holds (with a smaller c).

## 0. Setup and notation

- Fix a partition of [n] into four parts A, B, C, D of size m = floor(n/4) (unused vertices, if any, are treated as part of the conditioned graph). Put L = A u B and R = C u D.
- Free variables: all cross edges L x R. Conditioned (fixed) variables: all edges inside L (the graph G_L) and inside R (the graph G_R). Only the entries G_L[a,b] (a in A, b in B) and G_R[c,d] (c in C, d in D) appear below.
- q = 2p <= 1.
- All matrices are over F2; rank means rank over F2.
- Throughout, "exp(-c m^2)" denotes a quantity at most exp(-c m^2) for some c = c(p) > 0 that may change from line to line; m is large.

## Step 1. Degree-4 SPARSE-VDC (R574)

Statement used (R574, d = 4, as registered): for a polynomial Q of degree <= 4 in p-random variables z, |bias_p Q|^4 <= E 2^(-rank M_(h1,h2)[S,S]/2), where S is a q-random subset of the variables, h1, h2 are independent uniform subsets of S, and M_(h1,h2) is the alternating matrix of the quadratic part of D_h1 D_h2 Q (D_h Q(z) = Q(z + h) - Q(z)).

Application: condition on G_L, G_R. Then P becomes a polynomial Q of degree <= 4 in the free variables, and |bias_p P| <= E_(G_L,G_R) |bias_p Q|. By Jensen, |bias_p P|^4 <= E_(G_L,G_R) |bias_p Q|^4 <= E 2^(-rank M_(h1,h2)[S,S]/2), the last expectation over G_L, G_R, S, h1, h2.

## Step 2. The CYCLE-FLAT submatrix (R605)

Only the degree-4 part of Q contributes to M_(h1,h2) (D_h1 D_h2 lowers degree by 2, so cubic and lower parts give linear and constant terms). A 4-set {a,b,c,d} with a, b in L and c, d in R contributes G_L[a,b] G_R[c,d] z_ac z_ad z_bc z_bd; for a multilinear quartic monomial the coefficient of z_e z_f in D_h1 D_h2 is h1(e1) h2(e2) + h1(e2) h2(e1) for the complementary pair {e1, e2}. For e = ac (a in A, c in C) and f = bd (b in B, d in D) the only 4-set containing both is {a,b,c,d}, with complementary pair {ad, bc}. Writing U = 1[. in h1], V = 1[. in h2] (supported in S), the submatrix of M on rows A x C and columns B x D is
  F[(a,c),(b,d)] = [ac in S][bd in S] G_L[a,b] G_R[c,d] (U[a,d] V[b,c] + V[a,d] U[b,c]).
Since rank M[S,S] >= rank F, |bias_p P|^4 <= E 2^(-rank F/2) <= (E 2^(-rank F))^(1/2) (Cauchy-Schwarz). It suffices to prove
  (*) E 2^(-rank F) <= exp(-c m^2),
the expectation over G_L, G_R, S, U, V.
Exact check: r1562_cycleflat.py part 1 (block formula against finite differences of the full parity, m = 2).

## Step 3. Exponential moment and dual count (R607, R612, R622 (i))

Condition on everything except the bits U[a,d], ad in S, a in A, d in D (call this set S_AD). These bits are independent and uniform (h1 is a uniform subset of S). The bit U[a,d] occurs only in block (a,d) of F (rows (a,c), columns (b,d)), additively: F = F0 + sum over ad in S_AD of U[a,d] W_ad with W_ad[(a,c),(b,d)] = [ac in S][bd in S] G_L[a,b] G_R[c,d] V[b,c] (R607 toggle identity, exact check r1564_blocks.py). For any matrix M, E_(x,y) (-1)^(x^T M y) = 2^(-rank M) (x, y uniform), and E_u (-1)^(u t) = 1[t = 0]; hence
  E_(U on S_AD) 2^(-rank F) <= P_(x,y)(x_a^T W_ad y_d = 0 for all ad in S_AD),
where x = (x_(a,c)) and y = (y_(d,b)) are uniform (zero rows of F are harmless).
Now average also over the bits V[b,c], bc in S (call this S_BC), which enter only W (not the conditions' x, y). For fixed x, y, the conditions are |S_AD| linear forms in these independent uniform bits, so the probability that all vanish is 2^(-|S_AD|) #{Lambda in F2^(S_AD) : sum_ad Lambda_ad (linear form ad) = 0}, i.e.
  E_(U_AD, V_BC) 2^(-rank F) <= E_(x,y) E_(Lambda) 1[p_bc^T Lambda q_bc = 0 for all bc in S_BC],
with Lambda uniform on F2^(S_AD) (extended by 0), p_bc[a] = G_L[a,b] x_(a,c) [ac in S] and q_bc[d] = y_(d,b) [bd in S] G_R[c,d]. (Exact checks: r1569_expmoment.py, r1569_dual.py.) So it suffices to show
  (**) P(p_bc^T Lambda q_bc = 0 for all bc in S_BC) <= exp(-c m^2),
the probability over Lambda (uniform on S_AD), x, y, S, G_L, G_R. Note that Lambda is now a random matrix; no count of exceptional Lambda is needed (R619, 441.1).

## Step 4. Column factorization (R613)

Write Lambda_ad = 0 for ad not in S_AD. The condition for bc reads sum over a of x_(a,c) v_bc[a] = 0 with
  v_bc[a] = [ac in S] G_L[a,b] sum over d of Lambda_ad y_(d,b) [bd in S] G_R[c,d].
Condition on the outer variables O = (Lambda, S_AD, y, S on B x D, G_L). For each c in C, the conditions with this c involve only x_(., c) and the column variables W_c = (G_R[c, .] on D, S-bits on A x {c} and on B x {c}). Given O, the pairs (x_(., c), W_c) are independent and identically distributed across c. Given O and W_c, x_(., c) is uniform, so the conditions of column c hold with probability 2^(-r_c), r_c = dim span{v_bc : bc in S}. Hence
  P(all conditions | O) = phi(O)^m,  phi(O) = E_(W_c) 2^(-r_c).
(Exact check: r1570_colfactor.py, m = 2.)
Notation for one column: u = {d : G_R[c,d] = 1} (p-random subset of D), R = {a : ac in S}, C1 = {b : bc in S} (q-random subsets), K[d,b] = y_(d,b) [bd in S], and Q_u = Lambda D_u K (D_u the diagonal indicator of u). Then r_c = rank N_u[R, C1] with N_u = G_L o Q_u (entrywise product).

## Step 5. Averaging out G_L (R618)

G_L is shared by all columns, but (u, R, C1) and (Lambda, K) are independent of G_L. Call the pattern (Q_u restricted to R x C1) good if it has at least c0 m rows of weight at least c0 m.
MASKED-RANDOM-RANK: for G with iid Bernoulli(p) entries and a fixed 0/1 matrix Q with r rows of weight >= w, P(rank(G o Q) < t) <= 2^r (2^(t-1) (1-p)^w)^(r - t + 1). (Proof: a spanning set T of fewer than t rows of the heavy rows exists; for fixed T, every other heavy row is independent of the rows of T and lands in their span, of size < 2^t, with probability <= 2^(t-1) (1-p)^w because the most likely value of a row has probability <= (1-p)^(weight); at most 2^r choices of T.) With r, w >= c0 m and t = gamma m, gamma < c0 log2(1/(1-p))/2, this is exp(-c m^2). (Exact check: r1575_maskedrank.py.)
Let t = gamma m and Z = P_(u,R,C1)(rank N_u < t | O, G_L). Then phi <= 2^(-t) + Z and Z <= Y + Z1, where Y = P_(u,R,C1)(pattern bad | Lambda, K) does not depend on G_L and Z1 = P_(u,R,C1)(pattern good and rank N_u < t | O, G_L). By independence, E_(G_L) Z1 = E_(u,R,C1)[1(good) P_(G_L)(rank < t)] <= exp(-c m^2), so P_(G_L)(Z1 > 2^(-t)) <= exp(-c m^2) 2^t. Therefore
  E_(G_L) phi^m <= (Y + 2 * 2^(-t))^m + exp(-c1 m^2),
and E phi^m <= P_(Lambda,K)(Y > 2^(-t)) + (3 * 2^(-t))^m + exp(-c1 m^2). It remains to show P_(Lambda, K)(Y > 2^(-t)) <= exp(-c m^2).

## Step 6. Reduction to single triples (R619, 441.2-441.3)

Let T be the set of triples (u, R, C1) with eps1 m <= |u| <= (1 + eps) p m and |R|, |C1| >= (1 - eps) q m, where 0 < eps1 < p/2 and eps < 1/4. By Chernoff bounds for the binomial sizes |u| ~ Bin(m, p), |R|, |C1| ~ Bin(m, q), P((u, R, C1) not in T) <= 3 exp(-c m) <= 2^(-t)/2 once gamma is small enough. Hence Y <= 2^(-t)/2 + 1[some triple in T is bad], and
  P_(Lambda,K)(Y > 2^(-t)) <= sum over triples in T of P_(Lambda,K)(triple bad) <= 2^(3m) max over T of P_(Lambda,K)(triple bad).
Fix a triple in T. Row a in R of Q_u[R, C1] equals X_a K[u, C1] with X_a = (Lambda_ad [ad in S])_(d in u). The entries Lambda_ad [ad in S] are iid Bernoulli(q/2) (Lambda uniform on S_AD, S Bernoulli(q)), independent across rows a, and independent of K[u, C1], whose entries y_(d,b) [bd in S] are iid Bernoulli(q/2) = Bernoulli(p). The triple is bad if more than |R| - c0 m rows are light (weight < c0 m). Choosing any t1 = min(|R| - c0 m, |u|) of the light rows (at most 2^m choices), it suffices to bound the probability that t1 given rows of X K[u, C1] are all light.
[Auditor note, run 127: Step 6 OK. The upper bound |u| <= (1 + eps) p m in the definition of T is not used later. t1 >= min((1 - eps) q - c0, eps1) m is of order m once c0 < (1 - eps) q, and t1 <= |u| = j as the Lemma requires; a bad triple has more than |R| - c0 m >= t1 light rows, so some t1-subset of R (at most 2^m subsets) consists of light rows.]

## Step 7. BILINEAR-LIGHT (R620)

Lemma. Let X be t1 x j (t1 <= j) with iid Bernoulli(alpha) entries and Y be j x s with iid Bernoulli(beta) entries, beta <= 1/2, independent. Fix tau in (0,1) and c with c s/tau < s/2. If all rows of XY have weight < c s, then the total weight is < c t1 s, so fewer than c s/tau columns of XY have weight >= tau t1; hence at least s/2 columns k_b of Y satisfy weight(X k_b) < tau t1. For fixed X of rank r, choose r pivot coordinates where the columns of X are independent; given the other coordinates of k, X k determines k on the pivots, so P(X k = w) <= (1 - beta)^r for every w, and P(weight(X k) < tau t1) <= |Ball_(t1)(tau t1)| (1 - beta)^r <= 2^(H(tau) t1) (1 - beta)^r. Columns are independent given X. By RANDOM-RANK (R575), P(rank X < (1 - eps2) t1) <= exp(-c eps2 t1 (j - (1 - eps2) t1)) <= exp(-c m^2) (here j - (1 - eps2) t1 >= eps2 t1 and t1, j are of order m). Hence
  P(all rows light) <= exp(-c m^2) + 2^s (2^(H(tau) t1) (1 - beta)^((1 - eps2) t1))^(s/2),
which is exp(-c m^2) once H(tau) < (1 - eps2) log2(1/(1 - beta))/2, i.e. tau small depending on beta = p, and then c0 small depending on tau (the light threshold c0 m = c s with s = |C1| of order m).
(Exact checks: r1577_bilinear.py.)
Apply with X = the t1 chosen rows (t1 x |u|), Y = K[u, C1] (|u| x |C1|), alpha = q/2, beta = p, s = |C1|: P(triple bad) <= 2^m exp(-c m^2) = exp(-c m^2) on T.
[Auditor note, run 127: Step 7 OK with three precisions. (1) The ball bound |Ball_(t1)(tau t1)| <= 2^(H(tau) t1) needs tau <= 1/2. (2) RANDOM-RANK as registered (write-up 7.4) is P(rank < t) <= 2^r (1 - p)^((c - t)(r - t)); here it gives 2^(t1) (1 - alpha)^(eps2 t1 (j - (1 - eps2) t1)) <= 2^(t1) (1 - alpha)^(eps2^2 t1^2), and the prefactor 2^(t1) is absorbed (alpha = q/2 = p <= 1/2 as RANDOM-RANK requires). (3) 'at least s/2 columns' is in fact 'more than s - c s/tau > s/2 columns'; the union over the set of such columns costs 2^s, as written. The condition actually needed is H(tau) < (1 - eps2) log2(1/(1 - beta)); the text asks for half of it, which is stronger and harmless.]

## Step 8. Assembling the constants

Order of choices: p fixed; tau from Step 7 (depending on p); c0 from Step 7 (depending on tau and q); eps1, eps from Step 6; gamma from Steps 5-6 (gamma < c0 log2(1/(1-p))/2 and small enough for the Chernoff bounds). Then Steps 6-7 give P_(Lambda,K)(Y > 2^(-t)) <= 2^(3m) exp(-c m^2) = exp(-c m^2); Step 5 gives E phi^m <= exp(-c m^2) + (3 * 2^(-gamma m))^m + exp(-c1 m^2) = exp(-c m^2); Steps 3-4 give (**) and (*); Steps 1-2 give |bias_p P|^4 <= exp(-c m^2/2), so |bias_p P| <= exp(-c n^2) with c = c(p) > 0.

## Step 9. Planted version (R615)

With K planted (|K| = k <= n/8, independent of the partition), the edges inside K are forced present and the cross edges inside K are not free. Delete from F the rows (a,c) with a in K or c in K and the columns (b,d) with b in K or d in K. Every remaining entry involves only G_L[a,b], G_R[c,d], S-bits of ac, bd, ad, bc and the bits of h1, h2 on these pairs, all on pairs avoiding K; so the remaining submatrix F1 has exactly the law of the null matrix F on parts A - K, B - K, C - K, D - K of size >= m - k >= m/2, and rank F >= rank F1. Planted SPARSE-VDC (R574, S1 = S - E(K)) gives |bias_planted|^4 <= E 2^(-rank F1/2), and Steps 3-8 apply verbatim with m replaced by m - k. (Exact check: r1572_planted.py part 2.)
[Auditor note, run 127: Step 9 OK with the precision of run 125 (note in 437): the parts A - K, ..., D - K have unequal sizes m - |K cap part| >= m - k, and Steps 3 to 8 are written for four parts of equal size, so choose (as a function of K) sub-parts of size exactly m - k inside them and take F1 on these; F1 is still a submatrix of M[S1, S1]. The degree-4 monomials of the planted polynomial containing z_ac z_bd with a, b, c, d outside K are the null ones, since the only 4-set containing both pairs is {a, b, c, d}.]

## Appendix: exact checks

| step | script (experiments/s41/) | what it checks |
|---|---|---|
| 2 | r1562_cycleflat.py (part 1) | CYCLE-FLAT block formula against finite differences, m = 2 |
| 3 | r1564_blocks.py | U[a,d] occurs only in block (a,d), additively (52122 entries) |
| 3 | r1569_expmoment.py | exponential-moment identity, m = 2, 3 |
| 3 | r1569_dual.py | dual-count identity, m = 2 |
| 3 | r1579_affine.py (part 1) | affine exponential-moment identity, random families |
| 4 | r1570_colfactor.py | column factorization, m = 2 |
| 5 | r1575_maskedrank.py | MASKED-RANDOM-RANK, 984 cases |
| 7 | r1577_bilinear.py | column bound, counting step, combined bilinear bound |
| 9 | r1572_planted.py (part 2) | planted submatrix equals the null matrix entrywise |
| all | r1578_mc.py | end-to-end Monte Carlo of E 2^(-rank F/2) (m <= 24), consistent with the m^2 scaling |

## Dependencies not proved here

- R574 (SPARSE-VDC, coupling to a q-random S and uniform van der Corput, degree 4, p-biased, planted form) and R575 (RANDOM-RANK) are used as registered.
- Chernoff bounds and the binary entropy bound for Hamming balls are standard.


## Auditor revision (2026-12-08, second AI audit, run 127)

Scope: the whole file (102 lines) read line by line and every step rederived by hand; compared with the auditor notes of runs 124 to 126 on the source sections (425 to 442 of MILESTONE_B_FILTERS_CLAUDE.md). Original text kept; three bracketed annotations inserted (after Steps 6, 7, 9). No step fails.
Findings. No GAP, no ERROR inside the document. MINOR: tau <= 1/2 and the prefactor 2^(t1) of RANDOM-RANK in Step 7; an unused bound in Step 6; equal-size sub-parts in Step 9; in Step 5, MASKED-RANDOM-RANK needs t <= r + 1 (true: t = gamma m < c0 m <= r) and p <= 1/2 (assumed in the Theorem). All earlier auditor corrections that concern this chain (Bernoulli(q/2) entries, t <= r + 1, the false echelon step of 441.4, which the document avoids by using BILINEAR-LIGHT) are respected.
New tests (audits/scripts/audit_s4_chain_step3.py, m = 2, exact rationals): the displayed inequality of Step 3 for 150 random outer configurations (no violation, equality occurs), and the column formula of Step 4 for 150 configurations (exact equality).
What the document rests on, unchanged: R574 (degree-4 SPARSE-VDC, p-biased with q = 2p, and its planted form), used as registered and never checked by a human; it is the single statement of this chain that most needs an independent expert.
Verdict: second AI audit: no gap found (conditional on R574 and R575 as registered). No status changed. Details: audits/AUDIT_S4_CHAIN_CLAUDE.md.
