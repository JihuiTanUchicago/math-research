# Explicit tensor rank lower bounds (queue item 40)

Opened round 1074. Goal: explicit order-3 tensors T in F^n (x) F^n (x) F^n with rank >= (3 + eps) n, and methods
that are neither rank methods (flattenings) nor slice substitution. Motivation: Strassen and Raz (TR10-002) turn
strong explicit tensor rank bounds into arithmetic formula lower bounds (order r <= log n / log log n, rank
n^{r(1-o(1))}); linear constants for r = 3 are a first frontier, not the Raz regime.

## 1. Literature map (round 1074)

| Method | Best explicit bound, n x n x n | Ceiling of the method | Source |
|---|---|---|---|
| Slice substitution (Gaussian elimination) | 3n - Theta(log n), any field, 0/1 tensor | each step removes one slice, so at most n_A + n_B + n_C = 3n | Alexeev-Forbes-Tsimerman 2011, Cor. 5.7 |
| Rank methods (flattenings, Koszul) | about 2n for border rank (2.02n, Landsberg-Michalek) | no rank method proves > 8n for 3-tensors | Efremenko-Garg-Oliveira-Wigderson 2018 |
| Dimension expanders | (2 - eps) n for D x n x n, D = poly(1/eps), also border rank | n + t - s <= 2n | Dvir 2025 (arXiv 2511.02670) |
| Code argument (Hamming distance of the slice code) | mu_2(n) >= 3.52 n - o(n) over F_2 for multiplication in F_{2^n}; mu_q(n) >= 3n - o(n), q >= 3 (Kaminski) | length of q-ary [r, n, >= n] codes | Brown-Dobkin 1980 (polynomial multiplication); Kaminski-Bshouty 1989; Boyar-Find 2014 state it for field multiplication |

Observation (no new mathematics, but it changes the target). The multiplication tensor of F_{2^n} over F_2 is an
explicit n x n x n tensor (irreducible polynomial found deterministically in poly(n) time, or AFT's explicit
x^{2 3^l} + x^{3^l} + 1). Its F_2-rank is at least 3.52n - o(n), which exceeds 3n. So the open problem "explicit
(3 + eps) n" (AFT 2011; Dvir 2025; arXiv 2505.09824, Problem 2, stated over a finite field) is open only in the
field-independent form (rank bound valid over every field, or over large fields). AFT Appendix D proves only
(2q-1)/(q-1) n - Theta(log_q n) for this tensor, which is exactly the Plotkin-bound value of the code argument.

## 2. The code argument and its ceiling

Lemma (classical). If T has A-slice space in which every nonzero element has matrix rank >= d, and
T = sum_{l <= r} a_l (x) b_l (x) c_l, then x -> (a_l(x))_l is an injective linear map onto an [r, n_A, >= d]_q code.
Proof: T(x) = sum_l a_l(x) b_l (x) c_l has rank <= #{l : a_l(x) != 0}.

So rank(T) >= N_q(n_A, d), the least length of a q-ary linear code of dimension n_A and distance d. For MRD slice
spaces (d = n_A = n, e.g. field multiplication) the asymptotic value is r/n >= 1/delta* where delta* solves
R(delta) = delta for an upper bound R on the rate. experiments/s27/r1074_lp.py:

| q | Plotkin | Elias-Bassalygo | MRRW (first LP) |
|---|---|---|---|
| 2 | 3.0000 | 3.2857 | 3.5276 |
| 3 | 2.5000 | 2.6774 | 2.8273 |
| 4 | 2.3333 | 2.4549 | 2.5711 |

(Kaminski's 3n - o(n) for q >= 3 uses Hankel-matrix structure beyond the plain code bound.) The ceiling of the
single-direction code argument is the true value of N_q(n, n); for q >= 7 Gilbert-Varshamov gives codes of length
about 2.9n (Kaminski-Bshouty), so the plain code argument cannot give 3n for large q.

## 3. Questions for item 40

Q1 (multi-directional codes). A rank-r decomposition of the multiplication tensor gives three codes C_A, C_B, C_C of
length r, each [r, n, >= n], plus the star-product condition: for x != 0 the support S(x) of a(x) must carry
an information set of C_B and of C_C (the restriction of sum b_l (x) c_l to S(x) is invertible). Does the joint
condition force r >= (3.5276 + eps) n over F_2? Known related tools: squares of codes (Cascudo, Cramer, Xing,
Randriambololona) and their use for upper bounds on mu_q(n).

Q2 (field-independent (3 + eps) n). Is there an explicit 0/1 tensor whose rank over every field is >= (3 + eps) n?
Substitution alone stops at 3n; a combination of a code-type argument (needs small fields) and substitution is the
natural candidate.

Q3 (relevance check). Linear constants for order 3 do not reach the Raz regime. Record after each sub-result whether
it extends to order d with exponent growing in d; if not, the item stays a calibration exercise.

## 4. Round 1075: ceiling of the slice-code argument at growing order (answers self-critique 1 of round 1074)

Setting. T in F_q^{k} (x) V, V any tensor space (order d - 1); D = min over nonzero x of rank(T(x)) (rank of the
order-(d-1) slice). The slice-code argument gives rank(T) >= N_q(k, D). Elementary bounds already give
rank(T) >= max(k, D) (flattening and one slice).

Proposition (ceiling, GV). Let rho_q(t) = inf{a : 1/a <= 1 - H_q(t/a), t/a < 1 - 1/q} and
g_q = rho_q(1). Then N_q(k, D) <= (g_q + o(1)) max(k, D) as k -> infinity with D/k bounded below, and g_2 = 4.4035,
g_3 = 3.5530 (experiments/s27/r1075_gv.py).
Proof. Gilbert-Varshamov gives a linear [N, k, >= D] code once k/N <= 1 - H_q(D/N) - o(1). Put t = D/k and
delta = D/N. The condition reads delta / t <= 1 - H_q(delta), i.e. phi(delta) := delta / (1 - H_q(delta)) <= t.
phi is increasing on (0, 1 - 1/q), so the largest admissible delta, delta(t), increases with t, and
N/D = 1/delta(t) decreases with t. For t >= 1: N/D <= 1/delta(1) = g_q, so N <= g_q D = g_q max(k, D). For t <= 1:
N = rho_q(t) k <= rho_q(1) k = g_q max(k, D), since rho_q is increasing in t. (Finite check, q = 2:
GV lengths 81, 168, 256 for k = D = 20, 40, 60, ratios 4.05, 4.20, 4.27 < 4.4035.)

Consequence. One application of the code argument multiplies the elementary bound by at most g_q (4.40 over F_2).
Iterating over the order (each slice bounded by the same argument one order down) gives at most g_q^{d-2} n for an
order-d tensor with sides n. In the Raz regime d <= log n / log log n this is n^{1 + o(1)}, far from n^{d(1-o(1))}.
So code-type amplification is calibration only for the P vs NP route (recorded as F132).

## 5. Round 1075: field multiplication cannot answer Q2

Over large fields the multiplication tensor has small rank: for q = 2^r >= 16, mu_q(n) <= 3(1 + 4/(q - 3)) n
(Ballet et al., arXiv math/0410193, Theorem 21), and mu_{q^2}(n) <= 2(1 + o(1)) n type bounds hold for square q
(Chudnovsky-type, arXiv 1107.1184). So the field-multiplication tensor has rank close to 2n to 3n over large fields;
a field-independent (3 + eps) n tensor must be of a different kind. Next: Q1 only over F_2, Q2 needs a new family.

## 6. Round 1076: small data for Q1 (code bound vs exact mu_2(n))

Exact least lengths N_2(k, k) of binary linear [N, k, >= k] codes by integer programming over column multiplicities
(experiments/s27/r1076_codes.py, output r1076_codes.txt):

| n | N_2(n, n) (computed) | Griesmer | mu_2(n) (literature) | joint structure gain |
|---|---|---|---|---|
| 2 | 3 | 3 | 3 (2n-1, n <= q/2 + 1) | 0 |
| 3 | 6 | 6 | > 2n-1 = 5 (Winograd / de Groote), so >= 6 | 0 if mu_2(3) = 6 |
| 4 | 8 | 8 | 9 (Barbulescu-Detrey-Estibals-Zimmermann 2012; Ballet et al. survey, Remark 9.3) | +1 |
| 5 | 13 (proved optimal) | 12 | not checked this round | ? |
| 6 | 15 found, dual bound 14 after 400 s (open in this run) | 14 | 15 (Ballet et al. survey: obtained from a code-length bound) | 0 if N_2(6,6) = 15 |

Observation. At n = 4 the code bound is not tight: the unique [8, 4, 4] code (extended Hamming / RM(1,3)) cannot be
the A-code of a rank-8 decomposition. So the joint B/C conditions do cut at least one rank unit in small cases.
Candidate mechanism (to be proved next): if a(x) has weight exactly n, then {b_l : l in S(x)} and {c_l : l in S(x)}
are bases and the slice is a sum of n rank-one terms in "diagonal" position; an [r, n, n] code with many
minimum-weight words then forces many simultaneous diagonalisations of multiplication maps M_x, M_x', which fails
when x' x^{-1} is not in a small subfield. If this can be quantified it gives a correction term over the plain code
bound; whether it survives asymptotically (MRRW-extremal codes need not have many minimum-weight words) is the
real question.

Calibration for Q2. A tensor with rank > 3n needs n large: the generic rank of n x n x n tensors over C is
ceil(n^3 / (3n - 2)) for n != 3 (Lickteig, quoted from memory; to verify), which exceeds 3n only from n = 9
(n = 8 gives 24 = 3n). So Q2 cannot be tested by exact small computation; a candidate family must come with a proof.

## 7. Round 1077: why the natural families stop at 3n, and what is needed to pass it (F133)

Substitution scheme. A substitution certificate eliminates s_A, s_B, s_C slices (each step: one variable is
replaced by a linear combination of the others, chosen by the unknown decomposition; rank drops by at least 1 if the
current tensor is concise in that direction), and ends with a lower bound f on the residual tensor R, which is
(alpha (x) beta (x) gamma) T for surjections alpha, beta, gamma onto spaces of dimensions a = n - s_A, b = n - s_B,
c = n - s_C. Since the substitutions are chosen by the decomposition, f must bound every such R:

  rank(T) >= (3n - a - b - c) + min over (alpha, beta, gamma) of f((alpha (x) beta (x) gamma) T).      (*)

Proposition (ceiling). If f(R) <= max(a, b, c) for every residual (true for flattening rank and for any single-slice
argument), the right side of (*) is at most 3n - a - b - c + max(a, b, c) <= 3n. AFT's 3n - Theta(log n) is of this
type, and so is every argument that only uses one flattening at the end.

Exceptions. (i) Over F_2 the code argument is a residual bound with f up to g_2 max(a, b, c) (F132), which is how
field multiplication passes 3n there; it is field-dependent and fails over large fields (Section 5). (ii) Border-rank
methods (Koszul flattenings, 2.02n of Landsberg-Michalek) bound f by about 2 max(a, b, c), but only for the specific
residual, not uniformly over all restrictions.

What (*) needs to reach (3 + eps) n field-independently. Take a = n, b = c = t (substitute only in B and C).
Then (*) gives 2n - 2t + min_{beta, gamma} rank((id (x) beta (x) gamma) T), and (3 + eps) n follows from

  Q2' (restriction-robust rank): an explicit T in F^n (x) F^n (x) F^n and t = O(sqrt n) such that every
  (id (x) beta (x) gamma) T, beta, gamma : F^n -> F^t surjective, has rank >= (1 + eps) n + 2t.

Since such a residual has rank <= t^2, Q2' needs t >= sqrt((1 + eps) n).
Random tensors satisfy Q2' over F_q (counting): there are at most q^{2tn} pairs (beta, gamma); a restriction of a
uniformly random T is uniformly random in F_q^{n x t x t} for fixed (beta, gamma); the number of tensors of rank <= R
in that space is at most q^{R(n + 2t)}. The union bound succeeds when 2tn + R(n + 2t) < n t^2, i.e. for
R < (t^2 - 2t) n / (n + 2t). With t = ceil(2 sqrt n) this allows R about 4n - O(sqrt n) > (1 + eps) n + 2t.
So Q2' is a rigidity-type explicit-construction problem (in the spirit of Valiant's matrix rigidity), true for random
tensors and open explicitly; it is the precise form in which the substitution route can pass 3n.
Growing order: the same scheme for order d gives at most sum of the side lengths with a residual bound bounded by the
largest residual side, so it stays linear; it does not reach the Raz regime by itself (calibration).

## 8. Round 1078: tight-support lemma and mu_2(4) >= 9 (R236; Q1 pivot)

Decision on round 1077 self-critique 1: Q2' cannot be tested at small sizes (restrictions n x t x t with
t about 2 sqrt n need n >= 9 before rank can exceed 3n), so item 40 pivots to Q1, where a gain over the code bound is
visible.

Lemma (tight support). Let T in A (x) B (x) C with dim A = dim B = dim C = n be nonsingular in direction A, i.e.
rank T(x) = n for every nonzero x in A^*. Let T = sum_{l <= r} a_l (x) b_l (x) c_l. Then
(i) C_A = {(x(a_l))_l : x in A^*} is an [r, n, >= n] code (classical);
(ii) if x(a) := (x(a_l))_l has weight exactly n with support S, then {b_l : l in S} is a basis of B and
{c_l : l in S} is a basis of C; equivalently S is an information set of C_B = {(y(b_l))_l} and of C_C.
Proof. T(x) = sum_{l in S} x(a_l) b_l (x) c_l has rank n and is a sum of n rank-one terms, so the b_l (l in S) are
independent, hence a basis; same for c_l. A set S is an information set of C_B exactly when {b_l : l in S} spans B. QED.

Application (n = 4, q = 2). Multiplication in F_16 is nonsingular in all three directions (x -> xy invertible; the
trace form (x, y) -> Tr(xyz) nondegenerate). Suppose r = 8. Each of C_A, C_B, C_C is an [8, 4, >= 4] binary code with no
zero coordinate (a zero coordinate would give a rank-7 decomposition, below N_2(4,4) = 8), hence the extended Hamming
code (unique), and they differ by coordinate permutations. Its weight-4 supports are the 14 affine planes of AG(3,2);
a 4-set is an information set iff it is not a plane. By the lemma applied in all three directions, the plane families
P_A, P_B, P_C (images of the 14 planes under the permutations) are pairwise disjoint. Exhaustive check
(experiments/s27/r1078_tight.py): 10752 of the 40320 permutations pi give P disjoint from pi(P), forming 8 distinct
families, and no two of these 8 are disjoint from each other. Hence no rank-8 decomposition: mu_2(4) >= 9.

Status: mu_2(4) = 9 is known (literature value); the content is the short joint-support proof, which is exactly the
mechanism of Q1. Next: quantify the lemma asymptotically. For r near the MRRW length, does every extremal code have
enough weight-n words whose supports must be information sets of the other two codes? Calibration only (order 3).

## 9. Round 1079: does the tight-support lemma scale?

Computation (experiments/s27/r1079_n5.py): N_2(5, 6) = 14 and N_2(6, 7) = 17 (both proved optimal by the integer
program). Hence every [13, 5, >= 5] binary code has minimum distance exactly 5, so at r = 13 = N_2(5, 5) the A-, B- and
C-codes of a hypothetical rank-13 decomposition of F_32 multiplication all have weight-5 words and R236 applies; the
full n = 5 test (pairwise information-set compatibility of the weight-5 supports of three [13, 5, 5] codes on common
coordinates) is set up for the next round.

Scaling limit (analysis, not yet a theorem). R236 constrains only words of weight exactly n. For words of weight
w > n the lemma weakens to: supp a(x) contains an information set of C_B and of C_C (the b_l over the support span B).
As soon as r >= N_q(n, n + 1), the three codes can have distance >= n + 1 and only the weak spanning condition is
left. So the tight-support lemma can raise the plain code bound only to about N_q(n, n + 1); a linear gain eps n
requires (a) the weak spanning condition to be restrictive for near-extremal codes, or (b) N_q(n, n + 1) - N_q(n, n)
to grow linearly (it does not in the data: 3, 6, 8, 13 versus 14 at n = 5, 17 versus 15 at n = 6 is +2). For random-
like codes a support of size n + Omega(1) contains an information set with high probability, so (a) is doubtful.
Provisional conclusion: R236-type arguments give additive O(1) gains (small cases), not (3.5276 + eps) n.

## Auditor revision (2026-12-05, run 55): whole file, rounds 1074 to 1079

Second AI audit (same model family as the author, not an independent human review). No statement above was changed.
Details and commands: audits/AUDIT_TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md.

1. Section 7, "(3 + eps) n follows from Q2'": small gap, repaired. Formula (*) is stated under the proviso that the
   current tensor is concise in the direction of each substitution, and Q2' as stated does not say that
   (id (x) beta) T stays concise in direction C. The implication holds without any conciseness assumption:
   let T = sum_{l <= r} a_l (x) b_l (x) c_l. If dim span{b_l} <= n - t, choose a surjection beta : F^n -> F^t whose
   kernel contains all b_l; then (id (x) beta (x) gamma) T = 0, against Q2'. So there are n - t independent vectors
   b_l, l in L_B; let beta have kernel span{b_l : l in L_B}. The surviving terms are indexed by L' (r - (n - t) of them
   at most). If dim span{c_l : l in L'} <= n - t, a gamma killing them gives residual 0, against Q2'. Otherwise pick
   n - t independent c_l, l in L_C, a subset of L', and gamma with that kernel. The residual is a sum of at most
   r - 2(n - t) rank-one terms, so r >= 2n - 2t + (1 + eps) n + 2t = (3 + eps) n.
2. Section 5: a simpler and stronger form of the same conclusion. For a field K containing F_{2^n} the algebra
   F_{2^n} (x) K splits as K^n, so the multiplication tensor of F_{2^n} over F_2 has rank exactly n over K. The cited
   bounds on mu_q(n) apply to K = F_{2^m} with gcd(m, n) = 1 (then F_{2^n} (x) K is the field F_{2^{mn}}). The two
   citations of this section were not checked by the audit.
3. Section 6: N_2(6, 6) = 15 is now proved (the table left the dual bound 14 open): exhaustive search finds no
   [14, 6, >= 6] code (audits/scripts/audit_code_minlen.c, 2.6 million nodes, 3 s). The values N_2(n, n) = 3, 6, 8, 13
   for n = 2..5, N_2(5, 6) = 14 and N_2(6, 7) = 17 are confirmed by the same program, independent of the integer
   program (for [16, 6, 7]: parity extension would give [17, 6, 8], whose residual at a word of weight 8 is
   [9, 5, >= 4], which does not exist; a [17, 6, 7] code is printed by audit_code_climb.py).
4. Section 6, calibration for Q2: the generic rank formula bounds generic tensors; the maximal rank over C can be
   larger, so "rank > 3n needs n >= 9" is established only for generic tensors. The conclusion drawn from it (no
   exact small-case test of Q2) is not affected.
5. Section 4: the "GV lengths 81, 168, 256" depend on the form of the bound; Varshamov's form gives 78, 165, 253.
   Both are below 4.4035 k. If D / k is unbounded the entropy form needs a word (k / N may be below the o(1) term);
   there N_q(k, D) <= (q / (q - 1) + o(1)) D by repeated simplex codes, so the proposition holds.
6. Sections 2, 4 (table, g_2, g_3; also g_7 = 2.8755), Section 7 (counting) and Section 8 (10752 permutations,
   8 families, no disjoint pair; information sets = non-planes) were recomputed: all agree.
