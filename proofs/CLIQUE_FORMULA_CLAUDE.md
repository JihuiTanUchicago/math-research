# De Morgan formula size of Clique via edge-stored Andreev functions (queue item 49, from round 1114)

Route link. De Morgan formula size is the classical frontier for explicit lower bounds (n^(3-o(1)) for Andreev's function,
Hastad 1998, Tal 2014); a superpolynomial formula lower bound for an NP-complete problem would separate NP from NC^1.
For K-Clique on N vertices (M = C(N,2) inputs), projecting the balanced Andreev function (R241 Lemma 1, N = Theta(n))
gives only N^(3-o(1)) = M^(3/2 - o(1)). The edge-storage projection of R244 (truth table on edges between two address
classes) stores T = Theta(N^2) truth-table bits with a parity part of length Theta(N), which raises this to M^(2-o(1)).

## 1. Round 1114: Theorem (R253)

Let A = A_{k1,k2,L} (truth table T = 2^k, k = k1 + k2 parity blocks of length L) and let L(.) denote De Morgan formula
size (number of leaves). Then L(A) = Omega(T L^2 / (log T * log^2 k)). Consequently every De Morgan formula deciding
K-Clique on N-vertex graphs (K ~ N/4) has size Omega(N^4/polylog N) = Omega(M^2/polylog M).
Proof. Fix x to a function h: {0,1}^k -> {0,1} with L(h) >= T/(c log T) (exists by counting formulas). Apply a p-random
restriction to the a-variables with p = 2 ln(k)/L. Each block keeps a live variable except with probability
<= k (1 - p)^L <= 1/k; extra live variables are fixed arbitrarily (a further restriction). If every block keeps a live
variable, the restricted function is h(z xor c), so its formula size is >= L(h). By the shrinkage theorem (Hastad;
Tal: E[L(F|rho)] <= O(p^2 L(F) + p sqrt(L(F)))), and Markov, with probability >= 1/2 - 1/k the restricted size is
<= 2 E[...]; hence O(p^2 s + p sqrt(s)) >= T/(c log T), which gives s = Omega(T L^2/(log T log^2 k)) (the p sqrt(s) branch
gives the larger s >= T^2 L^2 / polylog). For Clique use the projection of R244 Lemma 5 with k1 = k2 = k/2,
L = floor(2^(k/2)/k): T ~ N^2/16, L ~ N/(4k), k ~ 2 log N; formulas are closed under projections (leaf literals are
replaced by literals or constants, size does not increase). QED.
Checks: the projection (Lemma 5) was verified exhaustively and by sampling in round 1098 (experiments/s31/r1098_unbalanced.py)
and in audit run 58; the regular half-density version (R247 padding) also applies, so the bound holds under that promise.
Ceiling of the method: T L^2 <= (C(N,2) + N) * (N + k)^2 / k^2 (R241 Lemma 2), so this route cannot exceed N^4 polylog = M^2.
Literature: no De Morgan formula lower bound for Clique beyond the balanced transfer was found by web search (round 1114);
the shrinkage theorem is cited from Hastad (SIAM J. Comput. 1998) and Tal (ECCC TR14-048), abstracts only.
Bearing on P vs NP: direct (formula lower bound for an NP-complete problem), quadratic in the input length, below the cubic
frontier for explicit functions but above the M^(3/2) given by the standard transfer.

## 2. Round 1115: full binary basis (R254); Nechiporuk does not apply to address functions; literature

Formulas over B2 (all binary gates; size = number of leaves). Under a p-random restriction every leaf whose variable is
fixed disappears, so E[L_B2(F|rho)] <= p L_B2(F) (shrinkage exponent 1, trivial and tight for B2).
Theorem (R254). L_B2(A_{k1,k2,L}) = Omega(T L/(log T log k)); hence every B2 formula deciding K-Clique on N vertices
(K ~ N/4) has size Omega(N^3/polylog N) = Omega(M^(3/2)/polylog M), also under the regular half-density promise. The
balanced Andreev transfer gives only N^2/polylog = M/polylog.
Proof. As R253 with exponent 1: fix x to h with L_B2(h) >= T/(c log T) (counting B2 formulas on k variables: at most
(c k)^s formulas of size s); p = 2 ln k/L; with probability >= 1/2 - 1/k every block keeps a live variable and
L_B2(F|rho) <= 2 p L_B2(F); so 2 p s >= T/(c log T). Projection closure as before. QED.
Why Nechiporuk does not help here: for any block of variables of A (a parity block or a set of truth-table bits), the
subfunctions obtained by fixing the other variables are constants, a single variable, or a parity of the block and its
negation, i.e. O(1) or O(|block|) many, so Nechiporuk's sum is O(n log n) for A; Nechiporuk-type bounds for Clique need
indirect-addressing structure (Schurfeld 1983 proved non-linear Nechiporuk bounds for k-clique-related functions; the
exponent could not be read from the abstract).
[Auditor, run 61: ERROR. The paragraph above considers only parity blocks and sets of truth-table bits; Nechiporuk's
method allows any partition. For the L transversals (one variable from each parity block) the sum is T L, which gives
L_B2(A) = Omega(T L) without logarithmic factors. See 'Auditor revision (run 61)', item 1.]
Literature (web search, two phrasings): no general De Morgan or B2 formula lower bound for Clique beyond the balanced
transfer was found; monotone bounds (Razborov, Alon-Boppana) and Schurfeld's Nechiporuk-type bounds are the closest.
Bearing: direct (NP vs NC^1 direction), modest exponents (M^2 De Morgan, M^(3/2) B2).

## 3. Round 1116: the M^2 ceiling holds for every edge-stored address composition (F142); item 49 closed

Setting. f = an address function x[b(g_1(a_1), ..., g_k(a_k))] with truth table T bits and inner functions g_i on blocks
of length L_i, projected into K-Clique on N vertices; lower bound by fixing x to a hard h and applying a p-random
restriction to the a-variables (the route of R253; KRW-type inner functions included).
(i) DNF constraint (DNF half of R241 Lemma 2, valid after audit run 60): for x = e_b, f = AND_i [g_i(a_i) = b_i] on
disjoint variables, whose minimum DNF size is the product of the minimum DNF sizes of the factors; [Auditor, run 61: false in general (explicit
counterexample 24 < 5 * 5); the inequality survives with an additive O(k log N): see 'Auditor revision (run 61)', item 2.] hence
sum_i log2 DNF(g_i^{b_i}) <= log2 C(N,K) <= N for every b, i.e. sum_i log2 DNF(g_i) <= N and sum_i log2 DNF(not g_i) <= N.
(ii) Survival. For one block, Pr_rho[g|rho non-constant] <= p I(g) (union over live variables: a restricted function is
non-constant only if some live variable is influential at the random point; summing influences gives p I(g)), [Auditor, run 61: ERROR,
the inequality is false (OR of 3 variables, p = 1/2: 13/32 > 12/32); replaced by a switching-lemma bound with the same
consequence p >= Omega(1/log DNF(g)): see 'Auditor revision (run 61)', item 3.] and by
Boppana's bound the total influence of a function with a DNF of size S is O(log S); so the restriction must have
p >= Omega(1 / max_i I(g_i)) >= Omega(k/N) for most blocks to survive.
(iii) Shrinkage then gives at most s >= T/p^2 <= T * O(N/k)^2, and T <= C(N,2) + N (every truth-table bit is an input).
So any such argument gives at most O(N^4/k^2) = O(M^2) for De Morgan formulas (and O(T N/k) = O(M^(3/2)) for B2 formulas),
which R253 and R254 reach up to polylog factors. Parity is the optimal inner function here (I = L with log DNF = L).
Beyond M^2 would need either a different restricted object than a random function on k = O(log N) live bits, or a
non-shrinkage method (KRW-type composition theorems for a hard outer function whose truth table is not stored bitwise).
FAILED_APPROACHES F142. Item 49 closed (R253, R254); written into papers/clique_threshold_depth2.tex (formula section).

## Auditor revision (2026-12-06, second AI audit, run 61)

Scope: whole file (rounds 1114 to 1116). R253 and R254: second AI audit: no gap found (conditional on the cited shrinkage
theorem of Hastad and Tal, and on R244 Lemma 5 and the R247 padding, audited in run 58). Three statements outside the two
theorems are wrong; original text kept, bracketed notes inserted. Details, tests: audits/AUDIT_CLIQUE_FORMULA_CLAUDE.md.

1. ERROR (Section 2, "Why Nechiporuk does not help here", and the title of Section 2). Nechiporuk's bound holds for every
   partition of the variables. Take Y_j = {a_{1,j}, ..., a_{k,j}} (the j-th variable of every parity block), j = 1..L.
   Fixing all other variables (x = h, the other a-variables with block parities c) leaves y -> h(y xor c) on Y_j, and
   distinct h give distinct subfunctions, so Y_j has at least 2^T subfunctions and sum_j log2 c_j >= T L. Hence
       L_B2(A_{k1,k2,L}) >= c0 * T * L   (c0 the absolute constant of Nechiporuk's theorem; 1/4 in Wegener's book, quoted
       from memory),
   which is R254 without the factor 1/(log T log k), and is tight up to a constant (multiplexer formula with parities:
   O(T L) leaves). With R244 Lemma 5 (T ~ N^2/16, L ~ N/(8 log2 N)): B2 formulas (and De Morgan formulas) for K-Clique have
   size Omega(N^3/log N). So Nechiporuk does apply to address functions with parity blocks, and for the basis B2 it is
   slightly stronger than the restriction argument of R254. The count "O(1) subfunctions for a parity block, |Y| + 2 for
   a set of truth-table bits" is correct for those blocks. (Checked by enumeration: k = 2, 3 and L = 2, 3.)
   The registry sentence "Nechiporuk's method gives only O(n log n) for address functions" (R254 row) is false.

2. ERROR in a supporting claim, conclusion repaired (Section 3 (i)). Minimum DNF size is not multiplicative for AND on
   disjoint variables: f(a,b,c,d) with ones {2,3,5,6,7,9,10,11,12,14} (bit i = variable i; prime implicants ~ab, b~c,
   b~d, ac~d, a~cd, ~acd) has minimum DNF size 5, and f(u) AND f(w) has a DNF with 24 < 25 terms (certificate:
   audits/scripts/audit_r1116_dnf_product_cert.py, standard library only).
   Repair. Let tau*(g) be the fractional cover number of the ones of g by implicant subcubes. (a) tau* is
   supermultiplicative for disjoint AND: an implicant of AND_i g_i (not identically 0) is a product of implicants, and a
   product of fractional packings is a fractional packing; so DNF(AND_i g_i) >= prod_i tau*(g_i). (b) Lovasz's greedy
   bound: DNF(g) <= tau*(g) (1 + ln 2^(L_i)) <= tau*(g) (1 + L_i). Therefore
       sum_i log2 DNF(g_i^{b_i}) <= log2 C(N,K) + sum_i log2(1 + L_i) <= N + k log2(N^2)   for every b.
   The extra term k * 2 log2 N changes "average log DNF <= N/k" into "<= N/k + 2 log2 N" and does not change the ceiling.

3. ERROR, repaired (Section 3 (ii)). "Pr_rho[g|rho non-constant] <= p I(g)" is false: for g = OR of 3 variables and
   p = 1/2 the left side is 13/32 and the right side 12/32 (and the ratio is unbounded: for OR_n and p = 1/2 it is
   about (3/4)^n against n 2^(-n)). The justification confuses "non-constant" with "sensitive at the random completion".
   Replacement (same consequence). Let g have a DNF with S >= 4 terms and let w = 2 log2 S. A term of width > w is not
   falsified by rho with probability <= ((1+p)/2)^w, so all wide terms are falsified except with probability
   <= S ((1+p)/2)^w <= exp(2 p log2 S)/S; then g|rho is the restriction of a DNF of width <= w, which is non-constant with
   probability <= 5 p w (Hastad's switching lemma with s = 1). So
       Pr_rho[g|rho non-constant] <= 10 p log2 S + exp(2 p log2 S)/S,
   which is < 0.52 for p <= 1/(40 log2 S). With item 2, most blocks have log2 DNF(g_i) <= 2(N/k + 2 log2 N), so most
   blocks survive only if p >= Omega(1/(N/k + log N)), and (iii) gives s <= O(T (N/k + log N)^2) = O(N^4) = O(M^2) for
   De Morgan formulas and O(T (N/k + log N)) = O(M^(3/2)) for B2. The statement of F142 stands with this proof; "max_i"
   in (ii) should read "for most i". F142 remains a statement about one proof scheme, not a lower-bound barrier theorem.
   The same sentence in papers/clique_threshold_depth2.tex (section 'Formula size': "block survival needs p >~ 1/I(g)")
   has a tex comment pointing here.
