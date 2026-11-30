# ADDITIVITY of a-strength over disjoint variables: status as of round 237 (2026-11-29)

Self-contained summary. Tags: [hand] proved by hand here; [id] explicit identity, checkable by expansion;
[comp] computer-assisted with my own SAT solver (no proof logs); [open].

## 1. Definitions
E = F2[a, v_1..v_n] / (all squares): square-free polynomials over F2 (so a^2 = 0, and Q^2 = 0 for every Q without constant term).
For a cubic T in the v_i (no a), the a-strength s(T) is the least t with
   a T = sum_{k<=t} (a l_k + A_k)(a m_k + B_k),   l_k, m_k linear forms (possibly 0), A_k, B_k quadrics (possibly 0), all free of a.
Equivalent: (L) T = sum_k l_k B_k + m_k A_k   and   (S) sum_k A_k B_k = 0.
A pair with one form zero and its own quadric zero, (a l)(B), is a slice. A pair may also have no forms (it then only enters (S)).
Killer of T: a space K of linear forms with T in the ideal (K). lambda(T) = least dim of a killer. Forms of a decomposition span a killer,
so s(T) >= lambda(T)/2, and s(T) <= lambda(T) by slices.
Symplectic formulation [hand]. Let H = F2^{2t} with basis e_k (P-slots), e'_k (Q-slots) and symplectic form b(e_k, e'_k) = 1.
Put phi = sum_s e_s (x) form_s in H (x) V and Psi = sum_s e_s (x) quadric_s in H (x) E_2. Then
   (L) T = b~(phi, Psi);   (S) sum_{i<j} b(w_i, w_j) a_i a_j = 0 where Psi = sum_i w_i (x) a_i.
Only b matters (the diagonal terms are a_i^2 = 0), so Sp(2t, 2) acts on decompositions (gauge), e.g. (P, Q) -> (M P, M^{-T} Q).

## 2. Hand theorems
LEMMA ADD2 [hand]. Let T = T1 + T2 with T_i on disjoint variable sets V1, V2. If a T = sum of t pairs and no quadric contains a
mixed monomial v1 v2 (v_i in V_i), then t >= s(T1) + s(T2). The forms are arbitrary (they may mix V1 and V2).
Proof. Split Psi = Psi1 + Psi2 and phi = phi1 + phi2 by component; let W_i, F_i be the supports in H (W_i = span of the w's of Psi_i
written with independent quadrics; same for F_i). E = E1 (x) E2 and products of independent elements across the two sides are
independent. Reading (L) and (S) by bidegree (deg in V1, deg in V2):
 (S) (2,2): b~(Psi1, Psi2) = 0, hence W1 perp W2.  (L) (2,1): b~(phi2, Psi1) = 0, hence F2 perp W1.  (L) (1,2): F1 perp W2.
 (L) (3,0): T1 = b~(phi1, Psi1); (0,3): T2 = b~(phi2, Psi2).  (S) (4,0), (0,4): (S) holds for Psi1 alone and for Psi2 alone.
Let r1 = dim(W1 cap W1^perp). (i) (W1, b) embeds in a symplectic space H1 of dim W1 + r1; Psi1 lives there and satisfies (S); the
functionals w -> b(h, w) on W1 needed for (L) are represented in H1. So s(T1) <= (dim W1 + r1)/2. (ii) phi2 and Psi2 are supported in
W1^perp, whose radical is W1 cap W1^perp; in the symplectic quotient, of dim 2t - dim W1 - r1, they still satisfy (L) for T2 and (S).
So s(T2) <= t - (dim W1 + r1)/2. Add. QED.
LEMMA SPLIT [hand]. Let K be a killer of T1 + T2, a = dim(K cap V1), b = dim(K cap V2), c = dim K - a - b. Modulo (K cap V1) + (K cap V2),
K is the graph of an isomorphism theta between c-dim subspaces D1, D2 of the two quotients, and the reduced cubics T1bar, T2bar depend only
on D1, D2 and correspond under theta. If they are zero, K cap V_i are killers of T_i. If not, c >= 3 and both T_i reduce, modulo a
resp. b forms, to the same cubic tau in c variables.
Proof. An element of K whose V2-part lies in K cap V2 has its V1-part in K cap V1; so Kbar meets each side trivially and is a graph.
In the quotient by the graph (square-free algebra on D + C1 + C2, C_i complements) the identity T1bar(d, c1) = T2bar(d, c2) forces both
sides to be a common cubic in d alone. QED.
WARNING [hand]. lambda is NOT additive here: in characteristic 2, T(x) + T(y) lies in the ideal of the diagonal forms x_i + y_i.
(An earlier remark of mine using additivity of slice rank is withdrawn. The exact results below use Lemma SPLIT case by case.)

LEMMA FO-SPLIT [hand, round 249]: T1 + T2 on a split killer K1 + K2 of dim 2t (all forms independent). If the forced quadrics of T_i are
 linearly independent modulo (K_i) for i = 1, 2, then every first-order solution pi is block diagonal (mixed products C(1)_j C(2)_k have
 bidegree (2,2) and are independent). So dim K_i is even and each T_i passes the first-order test on K_i with dim K_i / 2 pairs.
 Degenerate case: mixed entries of pi are free exactly against vanishing forced quadrics.

LEMMA SO-SPLIT [hand, round 250]: in the situation of FO-SPLIT with block diagonal pi, restricting to the variables of T1 turns the
 K2-pairs into products of elements of (K1); so T1 satisfies (L) exactly and (S) modulo (K1)^2 on K1: it passes first and second order.

LEMMA HYP [hand, round 261]: if the killer K of a decomposition is K' + <g> with K' itself a killer, then modulo (K') the quadric of g
 is g l and the quadric of f_j is C'_j + g n_j (C' = forced quadrics on K', l, n_j linear forms), and (S) modulo (K') is linear in
 (n_j, l). This is a joint test that sees beyond E/(K); specialization g -> 0 and gauge moves give nothing more.
 Round 262: HYP is implied by the K-graded second-order test (a cheaper filter, not a stronger one).

## 3. Three types of decompositions of a direct sum (all [id], verified by expansion)
Separated: decompose T1 and T2 separately (s1 + s2 pairs).
Double duty: r pairs (a f_k + P_k)(a g_k + Q_k) with f_k, Q_k on side 1 and g_k, P_k on side 2 serve both sides; their defect
 sum Q_k P_k in (S) is cancelled by formless pairs of mixed quadrics. Key identity (3 indices; sides (x, u) and (y, w)):
   (sum_i x_i w_i)(sum_j u_j y_j) + (sum_i x_i y_i)(sum_j u_j w_j) = sum_{i<j} (x_i u_j + x_j u_i)(y_i w_j + y_j w_i).
 It gives a 5-pair decomposition of det_3(v, x, u) + det_3(v', y, w), det_3 = sum over permutations of v_a x_b u_c:
   pairs (a v_k + P_k)(a v'_k + Q_k), k = 1..3, with Q_3 = x1u2 + x2u1 etc., P_3 = y1w2 + y2w1 etc., plus the two formless pairs on the left.
Diagonal: a (xuv + x'u'v') = (a(x + x') + x'v)(a(u + u') + uv) + (a(v + v'))(x'u').
Also: a det_3 = (a v1 + x1u1)(x3u2 + x2u3) + (a v2 + x2u1 + x1u2)(a v3 + x3u1 + x1u3), so s(det_3) = 2 < lambda(det_3) = 3.

## 4. Exact results
s(C5 + K2) = 4 = 3 + 1 [comp] (Theorem B: type dichotomy for killers + SAT; C5 = tensor sum_e x_e u_v u_w of the 5-cycle, s(C5) = 3 [comp]).
s(det_3 + det_3') = 4 = 2 + 2 [comp + hand]: det_3 has exactly 14 killers of dim 3 (none smaller; exhaustive over 788,035 subspaces);
 by Lemma SPLIT every killer of the sum of dim <= 6 is K1 + K2 (det_3 modulo any one form has 8 essential variables); for each of the
 14 x 14 pairs all 13888 arrangements (symplectic forms on F2^6) were excluded for 3 pairs with free quadrics: 642 instances after
 symmetry (S3 on the variable groups, diagonal GL3), all UNSAT; positive control passed.
s(det_3 + xuv) = 3 = 2 + 1 [comp + hand]: killers of dim 4 are K1 + <f> (14 x 7); 28 arrangements each; 2744 instances UNSAT.
LEMMA FO (first-order test) [hand]: let a T = sum of t products and suppose the 2t linear forms f_1..f_2t are linearly independent
 (a basis of the killer K, every pair has two forms). Then the quadric Q_j multiplying f_j in (L) equals C_j modulo the ideal (K),
 where T = sum_j f_j C_j mod (K)^2 defines the forced quadrics C_j (variables of K removed). (S) modulo (K) reads
 sum_{j<k} pi_jk C_j C_k = 0, pi the pairing matrix, alternating of rank 2t. Changing the basis of K changes pi by congruence, so:
 a decomposition on K exists only if the LINEAR system sum pi_jk C_j C_k = 0 mod (K) has a solution pi of full rank 2t.
 Weaker when dim K < 2t (single-form pairs or free quadrics): the free quadrics are unknowns, the system is no longer linear in pi.
SOLVER-FREE PROOFS (round 244, r244.py, pure F2 linear algebra): for all 98 killers of det_3 + xuv the 6 products C_j C_k are linearly
 independent mod (K) (pi = 0 only); for all 196 killers of det_3 + det_3' the 15 products are linearly independent. Since lambda equals
 2t in both cases (4 and 6), every decomposition with t = 2 resp. 3 pairs has independent forms and Lemma FO applies. Hence
 s(det_3 + xuv) = 3 and s(det_3 + det_3') = 4 with NO SAT solver. Positive control: a tensor with a true 2-pair decomposition gives a
 rank-4 solution pi, as it must.
PROPOSITION DIAG [hand + linear algebra]: if the forms of a decomposition of T + T' are a basis of the diagonal space and all sit in
 two-form pairs, then sum_{i<j} B_ij dT_i dT_j = 0 for a nondegenerate alternating B. For T = T_C5 the solutions B form a 5-dim space of
 matrices of rank <= 4 < 10. So 2 C5 has no 5-pair decomposition on a full diagonal killer.

## 5. Evidence on the decisive instance 2 C5 (additive value 6; 5 = ceil of the fractional vertex cover; proven range 5 <= s <= 6 since round 290; before that 4 <= s <= 6)
Covered, 0 SAT everywhere, 5 pairs: (X,U)-graded quadrics with variable forms from covers, mixed killers <u_a, u_b, x_e>, 7 and 8 forms:
33,045 instances [comp]; free quadrics with cover-variable forms: 24 of 75 placements UNSAT, 51 undecided (timeouts); full diagonal
killer: excluded (DIAG); mixed diagonal shape <u0, u2, u0', u2', x34 + x34', u3 + u3', u4 + u4'>: all 210 placements, (X,U)-graded quadrics: 9176 instances UNSAT [comp].
NOT covered: non-variable forms inside a component; other mixed diagonal shapes; non-graded quadrics in general; no lower-bound proof.
Proven bounds: s(2 C5) >= 4 (Theorem M: s >= matching number, here 4; also monotonicity from C5 + K2) and s <= 6 (covers).
CORRECTION (round 238): no lower bound 5 is proved. The 'fractional' value 5 is only a competing conjecture: Theorem M applied to
blow-ups bounds s of the BLOW-UP from below by about M times the fractional matching number; it says nothing about s(2 C5) itself.
All scans above used 5 pairs, which includes 4-pair decompositions on the same forms.

Round 250 [hand + linear algebra]: no 4-pair decomposition of 2 C5 on a split (4,4) killer with independent forced quadrics on both
 sides (3551 of the 7291 dim-4 killers of C5 have independent forced quadrics; none passes second order). Open at t = 4: dependent
 sides, split (3,5), non-split killers, killers of dim 6 and 7.

Round 251 [hand + linear algebra]: split (3,5) killers at t = 4: excluded at first order unless the 5-dim side is one of 1081 (of
 384,851) killers of C5 with at least 3 vanishing forced quadrics. Rank condition used: corank(pi_N1) + corank(pi_N2) <= d_1 + d_2.

Round 252: split (4,4) at t = 4: 95.2 percent of the 53,158,681 ordered killer pairs excluded (first-order rank condition + SO-SPLIT);
 2,538,480 pairs with a dependent side remain.

Round 254: killers of dim 6 at t = 4 are all split (3,3) (900 pairs). Radical-2 case: excluded at first order unless both sides are
 vertex covers (25 pairs). Radical-0 case (one formless pair, P(pi) = R_1 R_2) open.
Round 255: radical-2 case CLOSED: the 25 cover pairs fail at second order (hand decoupling to the single-side system of round 246;
 machine-checked in round 260 by exact random evaluation). So a 4-pair decomposition on a 6-dim killer must have exactly one formless pair.
Round 258 [hand + linear algebra]: that last case is excluded too (Lemma ANN: P = R_1 R_2 implies R_i P = 0; exhaustive over 15 rep
 pairs x 13888 pairings: the annihilators have dim <= 7 and contain no factorization). RESULT: no 4-pair decomposition of 2 C5 has a
 6-dim killer. Open at t = 4: killers of dim 7 and the residues on dim 8.

Round 259 [hand, sample-checked]: dim-7 split (3,4) killers at t = 4: first order leaves 9080 of 218,730 pairs: (vertex cover, FO-passing
 dim-4 killer) and (any dim-3 killer, four-vertex killer). Non-split dim-7 shapes (3,3,1) and (2,2,3) exist and are untreated.

SCOREBOARD after round 290, 4-pair decompositions of 2 C5 by killer (lambda = 6, so dim 6, 7 or 8):
 dim 6: CLOSED (900 split pairs).  dim 7 split (3,4)/(4,3): CLOSED (round 268: first order by hand + 36 sampled pairs; second order:
 264,416 admissible arrangements computed, all fail the joint test, plus a block-diagonal argument for 5 x 851 pairs).
 dim 7 non-split (3,3,1): CLOSED at first order (round 271: all 241,935 killers up to symmetry, zero admissible arrangements).
 dim 7 non-split (2,2,3): CLOSED at first order (round 272; 168 killers up to symmetry).
 ==> THEOREM: no 4-pair decomposition of 2 C5 has forms spanning a space of dim <= 7. Only killers of dim 8 remain for s(2 C5) >= 5.
 dim 8 split (4,4): CLOSED (round 277: first order for all 344,035 rep pairs; joint second order on 45.2 million arrangement
 classes; the 1,196 arrangements that pass are UNSAT by exact SAT with the own solver, not proof-checked).
 dim 8 split (3,5)/(5,3): CLOSED, solver-free (round 278: 199,135 rep pairs computed directly, 7.2 million arrangement classes fail).
 ==> no 4-pair decomposition on any SPLIT killer. dim 8 non-split (3,4,1)/(4,3,1): CLOSED, solver-free (round 281: 33.2 million killers at first order, 42,867 survive,
 41.9 million arrangement classes fail second order). dim 8 non-split (3,3,2): CLOSED, solver-free (rounds 282/283: 105.8 million killers, 750 first-order survivors, all fail second order).
 dim 8 non-split (2,3,3)/(3,2,3): CLOSED at first order (80,304 killers up to symmetry, no rank-8 solution).
 dim 8 non-split (2,2,4): CLOSED at first order (1,291,584 killers, no rank-8 solution).
 ==> THEOREM (computer-assisted, AUDITED in rounds 285-290): s(2 C5) >= 5. So s(2 C5) is 5 or 6.
 Audit: shape classification written out and checked triple by triple; all former hand steps of dim 7 recomputed; the 1,196 SAT
 instances re-verified by an independent encoder + RUP checker; killer counts (30, 7291, 384851) confirmed by an independent dual
 algorithm; symmetry reductions pass invariance tests. Full inventory: NOTES.md section 6ke.
 WHAT IS NOT PROVED: s(2 C5) = 6 (additivity for this instance), anything about 5-pair decompositions, additivity in general.
 Every remaining split case has a side whose killer contains a killer hyperplane (a vanishing forced quadric).

## 6. Conjectures
FLATTENING CONJECTURE (strength form) [open]: for Omega in X1 (x) U1 (x) X2 (x) U2 with Omega = sum_{k<=r} Q_k (x) P_k (rank r in the
flattening (X1U1 | X2U2)) and Omega = sum of r' products M M' (M in X1 (x) U2, M' in U1 (x) X2) plus r'' products N N'
(N in X1 (x) X2, N' in U1 (x) U2): s(sum f_k Q_k) + s(sum g_k P_k) <= r + r' + r'' for all forms f_k in U1, g_k in U2.
 Proved for r' + r'' = 1 and for r = 2 [hand]. The version with cover numbers (slice ranks) in place of strengths is FALSE:
 the 3-index identity of section 3 has r = 3, r' + r'' = 2 and cover numbers 3 + 3 = 6 > 5; it is saved by s(det_3) = 2.
ADD-K2 [open]: s(T + xuv) = s(T) + 1 for every cubic T (known for C5 and det_3 [comp]).

## 7. Open problems (ranked) and questions
(i) Is s additive over disjoint variables? Is s(2 C5) = 6 (proven: between 4 and 6)?  (ii) ADD-K2.  (iii) Flattening Conjecture, already for two products.
(iv) Independent verification of the UNSAT results.
Questions for ChatGPT:
 Q1. Does your product-rank / strength theory prove or refute additivity of s for cubics on disjoint variables over F2
     (the quartic a T1 + a T2 shares the variable a)?
 Q2. Lemma ADD2 handles decompositions without mixed monomials. Can the three bidegree identities with mixed quadrics
     ((3,1), (2,2), (1,3) parts of (S)) be controlled by your syzygy results for sum A_k B_k = 0?
 Q3. Is the Flattening Conjecture a known statement about the three flattening ranks of a 4-tensor?
 Q4. Is s(T + xuv) = s(T) + 1 a consequence of your 'additivity with a high-rank block' (here the block xuv has the lowest rank)?
 Q5. What is d(1), and how does 8 <= d(1) <= 10 relate to s = 1 or to these questions?
 Q6. Does your 3-SAT reduction for strength use direct sums of gadgets, i.e. does it need additivity?

## 8. Trust
Solver-free: sections 2, 3, Proposition DIAG (linear algebra), the lists of killers (exhaustive enumeration by substitution).
Solver-free since round 244: s(det_3 + det_3') = 4 and s(det_3 + xuv) = 3 (Lemma FO + killer enumeration + Lemma SPLIT; the SAT runs
and RUP proofs below are now only a second confirmation).
RE-VERIFIED in round 241 with an independent python encoding and an independent RUP proof checker: s(det_3 + det_3') = 4 (642 instances),
s(det_3 + xuv) = 3 (2744 instances), and the 392 true-slice instances for det_3. Every one of these instances is refuted by UNIT
PROPAGATION ALONE on the independent encoding (the proof is the empty clause), so these results no longer depend on the CDCL solver;
positive controls of the encoder (known decompositions) come out satisfiable.
Round 245: first-order tests (Lemma FO, FO2) do NOT make s(C5) = 3 solver-free: 5 of 30 dim-3 killers (the vertex covers) and 1791 of
7291 dim-4 killers survive them. s(C5) = 3 keeps the status RUP-verified.
Round 246: second-order test (grading by killer degree) excludes the 5 vertex covers: all 30 dim-3 killers of C5 are now excluded by
linear algebra alone. Open for a solver-free Theorem A: 1791 dim-4 killers at second order.
Round 247: second order excludes 1706 of them. 85 dim-4 killers (each containing 3 independent pure vertex forms) are the only part of
s(C5) = 3 that still relies on SAT with checked proofs; 7236 of 7321 killers are excluded by linear algebra.
Round 248: third order excludes none of the 85 (type: vertex cover killer + one form, whose forced quadric vanishes). Parked there.
Round 242: s(C5) = 3 re-verified the same way (23,352 instances, all with checked RUP proofs; 260 needed real conflict clauses).
Round 258/260: 'no 4-pair decomposition of 2 C5 on a 6-dim killer' is solver-free (linear algebra + one hand decoupling, machine-checked).
Round 297/299: the hand decoupling is REPLACED by 281 exact SAT instances, all UNSAT, all re-verified by the independent encoder + RUP checker.
Round 298: sat/so8 agrees with an independent python implementation of the second-order test (110,592 + 1,421 + 1,196 matrices).
Self-contained proof: PROOF_2C5.md.
Round 277/289: the split (4,4) result at dim 8 uses 1,196 explicit SAT instances (r275_list.json): UNSAT by the own solver and
RE-VERIFIED with the independent python encoder + RUP checker (1,188 by unit propagation alone, 8 with short checked proofs).
Still solver-dependent (own CDCL solver, validated on controls, no checked proofs yet): s(C5 + K2) = 4, the 2 C5 scans,
and everything about level-4 graph tensors.
