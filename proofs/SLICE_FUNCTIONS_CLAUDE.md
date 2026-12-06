# Slice functions as a route to NP not in P/poly (queue item 52)

## 1. Setting and known facts (round 1127)
A k-slice function on n variables is 0 below Hamming weight k, 1 above weight k, arbitrary on weight k; for any f the
slice f^[k] = (T_k AND f) OR T_{k+1}. Known (abstracts via web search):
- Berkowitz (Valiant, SIAM J. Comput. 15, 1986, "Negation is powerless for Boolean slice functions"): for slice
  functions, monotone circuit size <= O(general size) + O(n (log n)^2).
- Wegener: monotone circuits for slice functions are "set circuits"; all known monotone lower-bound methods fail in
  their present form for slice functions; the canonical slices of Boolean convolution, Nechiporuk sums and CLIQUE have
  linear monotone complexity.
- For every f there is k with C(f)/n - O(1) <= C(f^[k]) <= C(f) + O(n) (Savage's lecture notes).
Hence a superpolynomial monotone lower bound for some slice of an NP function is equivalent to NP not in P/poly
(up to the factor n). Bearing: direct.

## 2. Computation: negation gives nothing on small slices (round 1127)
experiments/s34/r1127_slicemin.py computes exact minimum circuit size by SAT (pysat CaDiCaL), monotone {AND2, OR2}
versus general {AND2, OR2, NOT} with NOT counted, for 2-slice functions on 4 variables up to variable permutation.
Output (experiments/s34/r1127_out.txt): 11 classes, all solved, L_mon = L in every class (max gap 0; mean 4.91 for both;
largest 7). The run for 5 variables (2-slices, 40 sampled classes) did not finish in 540 s and gave no output.
So at this size the additive O(n log^2 n) of Berkowitz is not even needed: negation is exactly useless on these slices.

## 3. Plan
(a) Locate the exact failure of each monotone technique on slices: approximation method (the test distributions of
Razborov / Alon-Boppana live on different weights: minterms k-cliques with C(k,2) edges vs maxterms complete
(k-1)-partite graphs with many edges; on one slice both sides must have the same weight); KW games (on a slice the
monotone KW game restricted to equal-weight pairs is the general KW game, so a monotone depth bound on a slice is a
general depth bound); Lemma D0 (restrictions keep slices but OR-compositions are not slices).
(b) Look for a slice-compatible measure: e.g. a weighted approximation method where the positive and negative test
inputs both lie on weight k (balanced test pairs), and quantify for which functions such pairs can have the
sunflower/robustness properties the method needs.

## Auditor revision (2026-12-06, second AI audit, run 62)

Scope: Sections 1 to 3 as of round 1127 (blob 0dae44745f, commit bc84313). Second AI audit: no gap found. No statement
was changed. Notes.
1. Section 1, "Hence ...": the equivalence follows from the three quoted facts as stated (if some slice f^[k(n)] of an NP
   function has superpolynomial monotone size, then by the first fact it has superpolynomial general size, and
   C(f) >= C(f^[k]) - O(n); conversely the third fact and C_mon >= C). It is in the infinitely-often sense and the
   slice index k(n) is not uniform. The three facts are quoted from abstracts; the auditor could not read the sources
   (the attribution "Berkowitz (Valiant, ...)" merges two papers; only a polynomial overhead is used).
2. Section 2: reproduced without a SAT solver by exhaustive enumeration of circuits
   (audits/scripts/audit_r1127_slice_min.c, 18 s): 11 classes, L_mon = L in every class, values
   7, 5, 5, 4, 6, 3, 4, 5, 3, 5, 7 (sum 54, mean 4.91, largest 7 at T_3^4 and T_2^4).
3. MINOR (Section 3 (a), KW games): on equal-weight pairs the monotone game asks for i with x_i = 1, y_i = 0, the
   general game for x_i != y_i; they are not literally the same game. The correct statement is that for a k-slice
   function monotone depth <= general depth + O(log n), because on weight k the literal NOT x_i equals the monotone
   threshold T_k(x without x_i), which has monotone depth O(log n) (given monotone NC1 formulas for threshold). The
   conclusion drawn in the plan (a monotone depth bound on a slice is a general depth bound up to O(log n)) stands.
Details: audits/AUDIT_SLICE_FUNCTIONS_CLAUDE.md.

## 3. Round 1128: which slices of CLIQUE can be hard (Lemma CS)

CLIQUE_k on m vertices, slice e (graphs with exactly e edges); t = t(m, k-1) is the Turan number.
Lemma CS. (a) Low end: if e = C(k,2) + d, then the e-slice of CLIQUE_k has circuits (hence, by Berkowitz/Valiant,
monotone circuits) of size m^O(1) * C(k + c, c) with c = floor(2d/(k-1)) + 1; in particular polynomial for
d = O(k log m / log k)... and for d = O(k). (b) Top: for e = t the slice is 1 except on graphs isomorphic to the Turan
graph T(m, k-1), and has polynomial circuit size. (c) Above t the slice is constant 1; below C(k,2) it is constant 0.
Proof. (a) A k-clique in G uses C(k,2) of the e edges, so G has at most d further edges; every clique vertex has degree
>= k - 1, and the number of vertices of degree >= k - 1 is at most 2e/(k-1) = k + 2d/(k-1) < k + c. A circuit computes
the degrees (threshold T_{k-1} of each vertex's row: poly size), and for each candidate set U of size < k + c the
predicate "U contains a k-clique" depends only on pairs inside U; since the vertices of degree >= k-1 form a set of size
< k + c, the clique (if any) lies inside the set W of such vertices. Implement: for every k-set S and every vertex v of
S, require deg(v) >= k-1 and all pairs of S present; this alone is CLIQUE_k (exponential). Instead enumerate W
explicitly as a sorted list via a sorting network on the indicator vector of high-degree vertices (poly size), giving
the first k + c positions w_1 < ... (as one-hot address vectors), and evaluate, for each of the C(k+c, k) index subsets
I of [k + c], the conjunction of the pairs {w_i, w_j}, i < j in I (each pair value is a poly-size multiplexer over the
one-hot addresses). Total size poly(m) * C(k+c, k) = poly(m) * C(k+c, c). (b) By Turan's theorem with uniqueness the only
K_k-free graph with t edges is T(m, k-1); G is isomorphic to it iff its complement is a disjoint union of k - 1 cliques
of sizes floor(m/(k-1)) or ceil(m/(k-1)), i.e. iff non-adjacency is transitive (an equivalence relation) with these class
sizes; this is a poly-size test. (c) Turan. []
Consequence. Superpolynomial complexity of a CLIQUE slice is possible only for C(k,2) + omega(k) <= e < t(m, k-1); the
natural candidate is the middle density e ~ (1/2) C(m,2) with k ~ m^(1/2) (CLIQUE stays NP-hard there by padding), where
both k-cliques and k-free graphs are abundant. This locates the hard slices (calibration for item 52; bearing: it
excludes the ends, including Wegener's canonical slice, as targets).

## 4. Round 1129: the approximation method on one slice (balanced test pairs)

Setting. Approximation method for a monotone f: test distributions mu+ on f^(-1)(1), mu- on f^(-1)(0), a class of
approximators closed under approximate OR (with plucking, error only on mu-) and approximate AND (error only on mu+),
and a final step: a nonempty approximator errs on mu- with probability >= delta, an approximator covering mu+ needs
many terms. Balanced means mu+ and mu- live on the same weight e. For CLIQUE_k, p = e/C(m,2).
Observation (where Alon-Boppana uses unbalanced pairs). AB's positive inputs are bare k-cliques (C(k,2) edges), so for
clique indicators [X] (X a vertex set) one has [X] AND [Y] = [X u Y] exactly on positives; this exactness is what makes
the AND step cost nothing on mu+. Their negatives have about (1 - 1/(k-1)) C(m,2) edges.
Lemma BP1 (clique indicators fail at the first AND gate on dense slices). Let mu+ be the planted model on the e-slice:
a uniform k-set K made a clique, the remaining e - C(k,2) edges uniform among the other pairs. For disjoint pairs
uv, wz (the AND of two input variables), the AB replacement [uv] AND [wz] -> [{u,v,w,z}] errs on mu+ with probability
>= q^2 (1 - q) (1 - o(1)) - O((k/m)^2), where q = (e - C(k,2))/(C(m,2) - C(k,2)) ~ p.
Proof. With probability >= 1 - O((k/m)^2) at most one of u, v, w, z... precisely, the event that none of the pairs
uv, wz, uw lies inside K has probability >= 1 - 3 (k/m)^2 (1 + o(1)); conditioned on it, uv and wz are present and uw
absent with probability q^2 (1 - q) (1 - o(1)) (three distinct non-K pairs of a uniformly random edge set of fixed size);
then [uv] AND [wz] = 1 while [{u,v,w,z}] = 0. []
So on any slice of constant density the AB-style AND step has constant error at a single gate; the method can give at
most a constant lower bound with clique indicators. (On AB's sparse positives q = 0 and the error vanishes.)
Lemma BP2 (exact AND forces large plucking cost; heuristic count). With edge-set monomials (ell-DNFs over the edge
variables) AND is exact up to discarding monomials of more than ell edges, which errs on mu+ with probability about
L^2 q^(ell+1) per gate (two monomials whose union has > ell edges, each present with probability about q^|A| in a
q-dense positive). The final step needs every monomial of <= ell edges to be accepted by mu- with probability
delta >= about p^ell (negatives are k-free graphs of density p; a k-free graph contains a fixed small graph A with
probability at most about p^|A| on average over copies of A, by edge counting), and plucking with robust sunflowers
needs L >= (C ell log(1/eps) / p)^ell for a plucking error eps on mu- (the hitting probability of a petal is at most
p^|petal|). Then the per-gate positive error L^2 q^(ell+1) >= (C ell log(1/eps))^(2 ell) p^(1 - ell) >> 1 for q ~ p
and ell >= 2: the accounting collapses. (This is a parameter count under the stated densities, not a theorem about all
distributions.)
Conclusion (F147). The two standard approximator families both fail on a slice of constant density: clique indicators
because AND is no longer exact on dense positives (BP1, rigorous for the planted model), edge monomials because the
discard error on dense positives beats the robust-sunflower budget (BP2, parameter count). Both failures come from the
same source: on a slice the positive test inputs must carry e edges, so they are dense, while every known approximator
argument needs positives that are sparse relative to the approximator size. Bearing: direct (negative); it pins down
why balanced test pairs do not rescue Razborov/Alon-Boppana/CKR on slices, consistent with Wegener's remark.

## 5. Round 1130: KW games and lifting on slices (Lemmas LW1, LW2; F148)

Lemma LW1 (only equal-weight pairs matter). (i) For x, y in {0,1}^n with |x| > |y|, Alice (x) and Bob (y) find i with
x_i = 1, y_i = 0 using O(log^2 n) bits. (ii) For x != y with |x| = |y|, given any i with x_i != y_i, they find j with
x_j = 1, y_j = 0 with O(log^2 n) further bits. (iii) Hence for every monotone F and every w, with
KW^{=w}(F) := the (general) KW game of F restricted to pairs x in F^(-1)(1), y in F^(-1)(0), |x| = |y| = w:
  KW^{=w}(F) <= mdepth(F^[w]) <= KW^{=w}(F) + O(log^2 n),  and  mdepth(F^[w]) = depth(F^[w]) +- O(log^2 n).
Proof. (i) Keep an interval I with |x_I| > |y_I|; split I = L u R; Alice sends |x_L|; if |x_L| > |y_L| Bob answers
"left", else |x_R| = |x_I| - |x_L| > |y_I| - |y_L| = |y_R| and Bob answers "right". After log2 n halvings I = {i} with
x_i > y_i. (ii) If x_i = 1, y_i = 0 stop; otherwise x_i = 0, y_i = 1 and on [n] \ {i} the weights differ by one in
favour of x; apply (i). (iii) The 1-inputs of F^[w] are F^(-1)(1) on weight w and everything above w, the 0-inputs are
F^(-1)(0) on weight w and everything below w; every pair except the equal-weight ones has |x| > |y|, so (i) handles it;
the lower bound is restriction of the monotone KW game (Karchmer-Wigderson) to equal-weight pairs, where any monotone
answer is a general answer; the last claim follows from (ii) and the general KW theorem. []
Lemma LW2 (balanced gadgets remove monotonicity). For any f on n variables let f^dr on 2n variables be the slice function
of weight n that equals f(z) on dual-rail inputs (z_1, 1 - z_1, ..., z_n, 1 - z_n) (paired coordinates) and 0 on the
other weight-n inputs. Then L(f) <= L_mon(f^dr) and L_mon(f^dr) <= O(L(f) + n) + O(n log^2 n), and the same for depth up
to O(log^2 n). So a constant-weight (dual-rail or any constant-weight block) encoding of a lifted function turns its
monotone complexity into the GENERAL complexity of the underlying function; the monotone lower bound obtained by lifting
for the unencoded monotone function does not transfer.
Proof. Lower bound: substituting the dual-rail input (negations as the second rails) into a monotone circuit for f^dr
gives a general circuit for f of the same size. Upper bound: on weight-n inputs, "input is dual-rail" is the AND over
blocks of (a_i OR b_i) (on weight n, every block has weight 1 iff no block is (0,0)); compute f from the first rails with
a general circuit, AND it with validity, and apply Berkowitz/Valiant to the resulting slice function. Depth: same with
LW1. []
Conclusion (F148). Lifting theorems (Raz-McKenzie, Goos-Pitassi-Watson) bound the monotone KW game of composed monotone
functions; by LW1 the KW game of a slice function is the general KW game on equal-weight pairs, and by LW2 every
constant-weight encoding of a gadget reduces the slice question to a general (non-monotone) depth or size bound for the
underlying function. So lifting supplies no monotone leverage on slices: a slice lower bound obtained this way is
exactly a general lower bound (formula depth beyond Hastad's ~3 log n, i.e. KRW-type statements). Together with F147
(approximation method) both families of monotone techniques reduce, on slices, to the general problem. Bearing: direct
(negative), explains Wegener's remark for the two modern technique families.

## Auditor revision (2026-12-06, second AI audit, run 63)

Scope: Sections 3 to 5 (rounds 1128 to 1130; blob 4e5a0b1b82, commit 30e1c2a). Second AI audit: no gap found in Lemmas
CS, BP1, LW1, LW2. No statement was changed. Lemma BP2 is a parameter count, as the text says, and was not audited as a
theorem. Notes (all MINOR).
1. Lemma CS (a), implementation. A sorting network applied to the indicator vector h of the high-degree vertices returns
   only their number. What the proof needs is rank selection: w_i = v iff h(v) = 1 and exactly i - 1 vertices u < v have
   h(u) = 1 (prefix counts, polynomial size). With these one-hot addresses the rest is as written; if fewer than i
   high-degree vertices exist, the address w_i is zero and every pair through it evaluates to 0. The count "polynomial
   for d = O(k log m / log k)" uses C(k + c, c) <= min((2k)^c, 2^(2c)) (first bound when c <= k, second when c > k).
   k >= 2 is assumed. Checked on m = 6, k = 3, 4, all slices: the number of vertices of degree >= k - 1 is < k + c, and the
   k-clique-free graphs with exactly t(m, k-1) edges are complete multipartite (10 and 15 graphs)
   (audits/scripts/audit_r1128_r1134_slices_emb.py cs).
2. Lemma CS, consequence. "Wegener's canonical slice" is the low end d = 0 (see the run 62 note); the lemma says nothing
   about slices just below t(m, k-1), which may also be easy (stability), so "hard slices only in
   C(k,2) + omega(k) <= e < t" is a necessary condition, not a description of the hard range.
3. Lemma BP2, parenthetical remark. "A k-free graph contains a fixed small graph A with probability at most about p^|A|"
   has the inequality in the wrong direction for many A: for a path with two edges the fraction of copies present is
   >= p^2 (1 - o(1)) for every graph of density p (convexity of the degree sum), with strict excess for irregular
   graphs. The count needs "about p^|A|" for the chosen mu-, which holds for quasirandom-like negatives; it stays a
   heuristic.
4. Lemma LW2, notation. Here L, L_mon are circuit sizes (as in Section 2), not formula sizes as in
   proofs/CLIQUE_SLICE_KW_CLAUDE.md. If NOT gates are counted, the lower bound reads L(f) <= L_mon(f^dr) + n. The upper
   bound with an additive term is Berkowitz/Valiant for circuits; for formula size the same argument gives only a
   polynomial relation; for depth it is as stated (LW1).
5. Lemma LW1 (iii): the players first exchange |x|, |y| (O(log n) bits) to know which case they are in; this is inside
   the O(log^2 n) term.
