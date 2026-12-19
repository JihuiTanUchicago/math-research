# Rigidity of q-term slice decompositions of <q>, and splitting of cover-tight restrictions (R198, R199)

Status: PENDING AUDIT. Round 816 (queue item 3 of RESEARCH_PROTOCOL.md). Any field, any order-3 tensor.

Notation. <q> = sum_{j=1}^q e_j (x) e_j (x) e_j in F^q (x) F^q (x) F^q. A slice term of leg 1 is alpha (x) A with alpha
in F^q (leg 1) and A in F^q (x) F^q (legs 2, 3); similarly for legs 2, 3 (beta in leg 2, gamma in leg 3). For a set J
of indices, F^J = span{e_j : j in J}.

## R198 (rigidity lemma)

**Lemma.** Let F be any field and

    <q> = sum_{i in I_1} alpha_i (x) A_i + sum_{i in I_2} beta_i (x)_2 B_i + sum_{i in I_3} gamma_i (x)_3 C_i     (*)

with |I_1| + |I_2| + |I_3| = q. Then there is a partition [q] = J_1 u J_2 u J_3 with |J_l| = |I_l| such that the
alpha_i (i in I_1) form a basis of F^{J_1}, the beta_i a basis of F^{J_2} and the gamma_i a basis of F^{J_3}.

*Proof.* First let F be infinite. Let U_1 = {v in F^q : <alpha_i, v> = 0 for i in I_1} (standard pairing), so
dim U_1 >= q - |I_1|. Contracting (*) in leg 1 with v in U_1 kills the I_1 terms and gives
diag(v) = sum_{I_2} beta_i (x) b_i(v) + sum_{I_3} c_i(v) (x) gamma_i, a sum of |I_2| + |I_3| = q - |I_1| matrices of rank
<= 1. Hence |supp v| = rank diag(v) <= q - |I_1| for every v in U_1. Let J be the union of the supports of the vectors of
U_1. For each j in J the coordinate function v -> v_j is a nonzero linear form on U_1; since F is infinite, finitely
many nonzero linear forms have a common non-vanishing point, so some v in U_1 has support exactly J. Thus
|J| <= q - |I_1| <= dim U_1 <= |J| (as U_1 lies in F^J). So U_1 = F^J and |J| = q - |I_1|. The annihilator of U_1 is
span{alpha_i} and also F^{J_1} with J_1 = [q] \ J; it has dimension |I_1|, so the alpha_i are a basis of F^{J_1}.
The same argument gives J_2, J_3 for legs 2, 3, with |J_l| = |I_l|, so the sizes add up to q.
Covering: if j lies in none of J_1, J_2, J_3, contract (*) in leg 1 and leg 2 with e_j. Since alpha_i[j] = 0 and
beta_i[j] = 0, the I_1 and I_2 terms vanish and e_j = sum_{I_3} (scalar) gamma_i lies in F^{J_3}, impossible as
j is not in J_3. So J_1 u J_2 u J_3 = [q], and by the size count the union is disjoint.
Arbitrary F: the decomposition (*) is also one over the algebraic closure K. The lemma over K gives J_l with
span_K{alpha_i} = K^{J_1}. Each alpha_i lies in F^q and in K^{J_1}, hence in F^{J_1}; the alpha_i are K-linearly
independent, hence F-linearly independent, and |I_1| = |J_1| of them span F^{J_1}. Same for legs 2, 3. QED

Remark. Over a finite field the generic-vector step fails (over F_2 the plane spanned by e_1 + e_2 and e_2 + e_3 has all
supports of size <= 2), which is why the proof passes to the algebraic closure.

## R199 (splitting of cover-tight restrictions)

**Theorem.** Let T be an order-3 tensor over any field F and T = T_1 + ... + T_q with each T_s supported in one slice
(a coordinate value v_s of a leg l(s)). If Q(T) >= q (so Q(T) = q, as slice rank is at most q), then for each leg l
the tensor T^{(l)} = sum_{s : l(s) = l} T_s has Q(T^{(l)}) = |I_l|, where I_l = {s : l(s) = l}; that is, T^{(l)} is
full in leg l (its support meets exactly |I_l| slices of leg l, at most).

*Proof.* Let (A, B, C) restrict T to <q>. Then (A (x) B (x) C) T_s = (A e_{v_s}) (x) M_s for s in I_1 (leg 1), and
similarly for legs 2, 3, so <q> = sum_s (A (x) B (x) C) T_s is a decomposition (*) with I_l as above. Take J_1, J_2,
J_3 from R198. For j, k in J_1: contracting <q> in leg 2 with e_j and in leg 3 with e_k kills the leg-2 terms
(beta_i[j] = 0 as j is not in J_2) and the leg-3 terms (gamma_i[k] = 0), so

    sum_{s in I_1} (A e_{v_s}) M_s[j, k] = <q>(., e_j, e_k) = delta_jk e_j,

and every A e_{v_s} (s in I_1) lies in F^{J_1}. So the restriction (A, P B, P C), with P the coordinate projection
onto J_1, maps T^{(1)} = sum_{s in I_1} T_s to <J_1> = <|I_1|>. Hence Q(T^{(1)}) >= |I_1|; and Q(T^{(1)}) <= |I_1|
because T^{(1)} has slice rank <= |I_1|. Same for legs 2, 3. QED

## Consequence for C642 (degree-2 tight supports)

For a support Z with every value in at most two cells, a minimum slice cover of Z has size s(Z) = n - mu(Gamma), where
Gamma is the cell graph (cells adjacent if they share a value) and mu its matching number (Gallai's edge-cover
formula, private values as loops). Assign each cell to one cover slice. If Q(T_Z) = s(Z) (zero deficiency with
respect to the cover), R199 says each leg part Z^{(l)} is full in leg l; Lemma F (R172) then gives each part a
perfect induced matching. What remains for "Q = s(Z) implies nu_ind = s(Z)" ("mixed Lemma F") is a gluing step: the
cross contractions <q>(., e_j, e_k) = 0 for j in J_1, k in J_2 etc. must force the three matchings to combine into
one induced matching of Z. Note that deciding nu_ind(Z) = s(Z) is a 2-SAT question (as in R146: each cover slice
contributes exactly one chosen cell, and an unchosen cell's surround condition reduces to "not both" of its other two
partners), so mixed Lemma F alone gives no hardness; its use is as the deficiency-zero base case of C642.
Application in view: the one-clause R136 gadget has s = 7 and nu_ind = 6, so mixed Lemma F would give Q <= 6 over every
field, the first R136 gadget settled over all fields.

Literature: Tao's proof that slice rank of <q> is q uses the contraction-with-v step; Karam (ITCS 2024, arXiv
2308.07101) studies the structure of minimal-length slice rank decompositions in general. We did not find R198 or
R199 stated; to be checked further.

## R202 (cross-block vanishing), round 824

In the setting of R199 let s be a leg-1 part and N_s = B T_s C^T (legs 2, 3). For j in J_1 u J_3 and k in J_1 u J_2,
contract <q> in leg 2 with e_j and in leg 3 with e_k. Since j is not in J_2, beta_i[j] = 0 for every leg-2 term; since k
is not in J_3, gamma_i[k] = 0 for every leg-3 term. What remains is sum over leg-1 parts s of (A e_{v_s}) N_s[j, k],
which equals <q>(., e_j, e_k) = delta_jk e_j. If j != k, or j = k in J_3 (then e_j is not in F^{J_1}, while the left side
is), the coefficients vanish: N_s[j, k] = 0 for all leg-1 parts s, because the A e_{v_s} are linearly independent.
So the leg-1 part images live in the blocks (J_1 u J_3) x J_3, J_2 x (J_1 u J_2 u J_3) and the J_1 diagonal.

## R203 (carriers with distinct indices), round 827

Setting of R199: T = T_1 + ... + T_q, part s inside the slice of value v_s of leg l(s), a restriction (A, B, C) of T
to <q>, blocks J_1, J_2, J_3 (R198). For a leg-1 part s put a_s = A e_{v_s} and N_s = B T_s C^T, so that for a cell
x = (v_s, b, c) of s the contribution is b_x c_x^T with b_x = B e_b, c_x = C e_c.

**Lemma.** There is a bijection sigma from the leg-1 parts to J_1 such that every leg-1 part s has a cell x with
b_x[sigma(s)] c_x[sigma(s)] != 0 (a carrier of s at index sigma(s)); likewise for legs 2 and 3. So every part has a
carrier, and the carriers of each leg sit at pairwise distinct indices of that leg's block.

*Proof.* By the proof of R199, for j, k in J_1: sum_s a_s N_s[j, k] = delta_jk e_j, the sum over leg-1 parts. The a_s
form a basis of F^{J_1}; let (c_{s, j}) be the coordinates of e_j in this basis (the inverse of the matrix [a_s]). Then
N_s[j, j] = c_{s, j} for j in J_1. The matrix (c_{s, j}) is invertible, so some term of its determinant expansion is
nonzero: there is a bijection sigma with c_{s, sigma(s)} != 0 for all s. Then N_s[sigma(s), sigma(s)] =
sum over cells x of s of b_x[sigma(s)] c_x[sigma(s)] != 0, so some cell x of s has b_x[sigma(s)] c_x[sigma(s)] != 0.
Legs 2 and 3 are symmetric. QED

What remains of the read-off conjecture (OPEN_PROBLEMS, mixed Lemma F): that sigma and the carriers can be chosen so
that the carrier cells form an induced matching of Z (no shared values across parts, no surrounded cell). For one leg
(all parts in leg 1) this is Lemma F (R164-R173), whose proof is long; the three-leg case contains it.

## Partial write-up of mixed Lemma F (round 828)

Statement (open). Let Z be a tight support in which every coordinate value lies in at most two cells, s(Z) its slice
cover number (n - mu of the cell graph). If Q_F(T_Z) = s(Z) for some field F, then nu_ind(Z) = s(Z).

Proved steps (any field): for a restriction of T_Z to <s> and a minimum cover decomposition T = T_1 + ... + T_s,
(1) R198: the leg vectors of the parts form bases of coordinate blocks J_1, J_2, J_3 partitioning [s];
(2) R199: the parts of each leg form a tensor that is full in that leg, so (with Lemma F, R172, pending audit) each leg
part has a perfect induced matching as a support by itself;
(3) R202: the images of the leg-1 parts vanish on (J_1 u J_3) x (J_1 u J_2) off the J_1 diagonal (legs 2, 3 alike);
(4) R203: each leg has carriers at pairwise distinct indices of its block.
Missing: the carriers (or the per-leg perfect matchings) can be chosen to form one induced matching of Z. This
contains Lemma F (all parts in one leg). A restriction kills nothing algebraically visible about cells of other legs
(projecting onto J_1 sends the leg-2 and leg-3 parts to 0), so the gluing has to use R202 directly; no reduction to the
one-leg Lemma F is known.
Evidence: 226 tight supports over F_2 with Q = s (experiments/s22/r826_glue.py), mixed Lemma F and the read-off
gluing hold in all; the evidence also covers C642 on these supports.
Use: mixed Lemma F is the deficiency-0 case of C642; R200 is an instance (the one-clause gadget has s = 7, nu_ind = 6,
and R200 shows Q < s directly).

## Auditor revision (2026-12-05, audit run 38)

Second AI audit (audits/AUDIT_COVER_RIGIDITY_CLAUDE.md): no gap found in R198, R199, R202, R203; mixed Lemma F
remains open as stated. Nothing above was changed. Remarks:
1. R199, statement: the parenthesis should read "its support meets at most |I_l| slices of leg l".
2. R202: the case "j = k in J_3" cannot occur (k lies in J_1 u J_2); j = k forces j in J_1. The conclusion is as
   stated.
3. R198 confirmed exhaustively over F_2 (q <= 4) and F_3 (q <= 3) for all sets of pairwise non-proportional leg
   vectors (audits/scripts/audit_acyclic_cover.py, mode r198).

## Auditor note (2026-12-19, audit run 300, pass 2)

Second AI audit, pass 2 (audits/AUDIT_COVER_RIGIDITY_CLAUDE.md): no gap found in R198, R199, R202, R203. Nothing
above was changed. Notes:
1. R198 is equivalent to a statement on Hadamard products: for subspaces U, V of F^q,
   dim(U * V) >= dim U + dim V - q, with equality (and dim U + dim V >= q) only for coordinate subspaces whose
   supports cover [q] (U, V, (U * V)^perp are the annihilators of the leg vectors). In this form R198 was confirmed
   exhaustively for q <= 6 over F_2, q <= 5 over F_3, q <= 4 over F_4, F_5, F_7, F_8, q <= 3 over F_9
   (audits/scripts/audit_cover_rigidity_pass2.py), degenerate leg vectors included.
2. Step (2) of the partial write-up: the hypotheses of Lemma F hold for each leg part (a sub-support of a tight
   support is tight). The audited written proof of Lemma F is Appendix B of papers/subrank_complexity.tex.
3. experiments/s22/r826_glue.py: its counter "r202ok" tests the block partition of R198, not the vanishing
   pattern of R202; that pattern and the identity of R203 were tested by the auditor on full solution spaces of (*)
   over F_2, F_3, F_5 (q = 3, 4).
