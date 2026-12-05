# Independent review of R227 (round 957 consequences of R226)

Scope: section "Round 957: order d and consequences (R227)" and the paragraph "Strengthenings noted by the review
(part of R227)" in proofs/TERM_RANK_F2_CLAUDE.md; the R227 row of THEOREM_REGISTRY.md; the R100 construction
(proofs/SLICE_STRENGTH_FQ_CLAUDE.md, round 555). All claims are over fields of characteristic 2.

Summary verdict: (i) correct; (ii) correct (the lower bound holds over every field); (iii) correct, but it is not
new (C584 was already solved over every field by R142); (iv) correct, with one wording error in the registry row and in
the parenthetical of the notes ("odd number of transversals" is right only over F2). No mathematical gap.

## (i) Order d: Q(T) <= nu(supp T) for d-tensors. Verdict: correct

P_d(S) = sum_{sigma_2..sigma_d} prod_i S[i, sigma_2(i), ..., sigma_d(i)].

First factor. P_d((A x I x ... x I) X) = sum_{phi: [q] -> [n1]} prod_i A[i, phi(i)] N(phi), with
N(phi) = sum_{sigma_2..sigma_d} prod_i X[phi(i), sigma_2(i), ..., sigma_d(i)]. If phi(i) = phi(i') (i != i'), the map
(sigma_2, ..., sigma_d) -> (sigma_2 o (i i'), ..., sigma_d o (i i')) is an involution; it has no fixed point because
already sigma_2 o (i i') != sigma_2 (d >= 2 suffices; one permutation would be enough to make it fixed-point-free); it
preserves the product, since the factors for rows i and i' are swapped: row i now reads X[phi(i), sigma_k(i')...] =
X[phi(i'), sigma_k(i')...] because phi(i) = phi(i'). All d-1 permutations must be composed simultaneously, which the
text says ("compose all sigma_k"); composing only one would not preserve the product. With a canonical choice of the
pair (i, i') from phi the pairing is well defined, so N(phi) = 0 in characteristic 2. For injective phi with image J,
substituting sigma_k -> sigma_k o pi for all k shows N(phi) = P_d(X[J, ...]); summing prod_i A[i, phi(i)] over the
bijections onto J gives per A[:, J] = det A[:, J].

Factor k >= 2. Expanding gives sum over psi: [q] -> [n_k] of prod_i X[i, ..., psi(i), ...] times
sum_{sigma_k} prod_i B[sigma_k(i), psi(i)] = per of the matrix with columns B[:, psi(i)] = its determinant (char 2),
zero if psi repeats and det B[:, J] otherwise (a column permutation only changes a sign). Grouping injective psi by
image J gives P_d of the restriction to J in factor k. Correct.

Conclusion. If <q>_d = (A_1 x ... x A_d) T then 1 = P_d(<q>_d) (only all sigma_k = id survive), so some
P_d(T[J_1, ..., J_d]) != 0, giving sigma_2..sigma_d with all q cells (j1_i, j2_{sigma_2(i)}, ...) in the support;
these are pairwise distinct in each coordinate. Correct. For d = 2 this is rank <= term rank.

The proof only uses that the ring is commutative of characteristic 2, so the identity holds over F[[eps]] and
F[eps]/(eps^N) as well (relevant for (iv)).

Check (experiments in /home/claude/scratch/r227_check.py, not in the repository): the order-d identity
P_d((A_1 x ... x A_d)T) = sum prod_k det A_k[:, J_k] P_d(T[J]) on random instances, (q, d) in {(2,4), (3,4), (2,5),
(3,3)}, rectangular formats up to 3x4x3x3: 0 mismatches out of 145 instances each over F2, F4 and the ring
F2[e]/(e^4); F3 control (signless P_d, signed det): 58 mismatches out of 145, as expected.

## (ii) Q(T_G) = nu(G) for the R100 graph tensors. Verdict: correct

Construction (round 555): G properly 3-coloured (V_0, V_1, V_2); for an edge uv the cell has u, v in their colour
parts and a fresh private index p_uv in the third part. Coordinate f therefore ranges over V_f together with the
private indices of edges between the other two colours, and these index sets are disjoint.

Coordinate-disjointness. Suppose two distinct cells c_e, c_e' agree in coordinate f. The common value is either a
private index, which occurs in only one cell (impossible for e != e'), or a vertex of V_f, which is then an endpoint of
both edges. Conversely, if e, e' share a vertex w, then w has the same colour f in both cells and both cells carry w in
coordinate f. Edges whose endpoints lie in different colour pairs (e.g. e in V_0 x V_1, e' in V_1 x V_2) are no
exception: a shared vertex has one colour, hence one coordinate; a private index of e can never equal a vertex or
another edge's private index. So two cells are coordinate-disjoint iff the edges are disjoint, and
nu(supp T_G) = nu(G). (A proper colouring is needed: an edge inside a colour class would not fit the construction;
R100 assumes a proper 3-colouring.)

Lower bound nu(G) <= Q(T_G) over every field and for any nonzero coefficients on the cells. Take a matching M and
J_f = the values in coordinate f of the cells of M. Any cell in the sub-box J_1 x J_2 x J_3 has its private
coordinate in J_f, and that private index belongs only to its own cell, so the cell is in M. Hence T_G[J_1, J_2, J_3]
is a diagonal tensor with |M| nonzero entries, which rescales to <|M|>. This matches the earlier record (C572 status:
"nu(G) <= Q(T_G) <= VC(G)").

So Q(T_G) = nu(G) in characteristic 2, and it is computable in polynomial time (Edmonds' matching; G is a general
3-colourable graph, not bipartite). The remark "graph tensors cannot give hardness of order-3 subrank in characteristic
2" is right for this family. The parenthetical "(they can only in characteristic != 2, where C572 is open)" should read
"(they could only in characteristic != 2, where C572 is open)". R119 does not settle C572: the free-factor bound needs
every private index in one fixed coordinate.

Check (r227_tg.py): 281 random properly 3-coloured graphs on 3 to 8 vertices: nu(supp T_G) (brute force) = nu(G) in
all cases, and the sub-box of a maximum matching contained exactly the matching cells in all cases.

## (iii) Q(W^{(+)k}) = k. Verdict: correct, not new

supp W = {(1,0,0), (0,1,0), (0,0,1)} is intersecting (any two cells share a 0); cells of different blocks of the direct
sum use disjoint index sets, so nu(supp W^{(+)k}) = k, and R226 gives Q <= k. The bound Q >= k comes from restricting
each block to <1>. Correct.

However, C584 was already SOLVED over every field by R142 (OPEN_PROBLEMS.md, "C584 SOLVED (round 660)"; README R142).
Item (b) of the notes and (iii) of the registry say "C584 holds" as if this were new; the text also cites "the
earlier F2 values Q(2W) = 2, Q(3W) = 3" and omits R140/R142. Required fix: state this as a short alternative proof in
characteristic 2 of R142, and cite R142.

## (iv) Q <= border subrank <= pq(T) <= nu(supp T). Verdict: correct; wording fix needed

Definition used: <q> is a degeneration of T if there are matrices A(eps), B(eps), C(eps) with entries in F[eps] and
h >= 0 with (A x B x C) T = eps^h <q> + eps^{h+1} R(eps). Definitions that allow Laurent entries reduce to this after
multiplying each matrix by a power of eps (this shifts h). Definitions via the Zariski closure of the orbit over the
algebraic closure are equivalent to this one over an algebraically closed field (standard, Buergisser-Clausen-
Shokrollahi Ch. 20 / Strassen). Since each P(T[J]) is an element of F, it is zero over F iff zero over the closure, so
pq does not depend on the choice.

Valuation. Every monomial of P is a product of exactly q entries (P is homogeneous of total degree q in the entries;
equivalently, of degree q in each factor matrix). Hence P(eps^h Y) = eps^{hq} P(Y), and with
Y = <q> + eps R we get P(Y) = P(<q>) = 1 mod eps. So P((A x B x C)T) = eps^{hq} (1 + O(eps)) != 0. The identity of
(i) holds over the commutative characteristic-2 ring F[eps] (checked on F2[e]/(e^4) above), with the minors
det A[:, J](eps) in F[eps] and the coefficients P(T[J]) in F. If all P(T[J1, J2, J3]) with |J_f| = q vanished, the right
side would be 0. So border subrank <= pq. Q <= border subrank (take h = 0), and pq <= nu because P(T[J]) != 0 gives a
transversal of the support. The same argument works in order d with P_d.

Wording error. "the number of transversals of that sub-box is odd" (notes) and "a q x q x q sub-box having an odd
number of transversals (P != 0)" (registry row and README row) are right only over F2, where entries are 0/1 and P counts
transversals mod 2. Over F4 and larger fields P(T[J]) = sum over transversals of the product of the entries, which can
vanish with an odd count or be nonzero with an even count. Required fix: define pq by P(T[J1, J2, J3]) != 0 and give
the odd-count reading as the F2 special case.

Remark (not required): pq can be strictly smaller than nu. Over F2, T = (e0 + e1) x (e0 x e0 + e1 x e1) has cells
000, 011, 100, 111, nu = 2, two transversals, P = 0, so pq = 1 = Q. Check (r227_qpq.py): 400 random 3x3x3 F2 tensors,
Q >= 2 (exhaustive restriction search) and pq >= 2 agreed in all 400 (368 both true, 32 both false); no case with
pq >= 2 > Q appeared in this sample (W itself has pq = 1).

## Other points in the section

- Item (c) is garbled ("nu(supp) is an upper bound computable... only for order 3 is nu a 3-dimensional matching
  number"). Suggested text: "For d = 2 nu is a bipartite matching number (polynomial); for d >= 3 computing nu is NP-hard
  (3DM), so R226 bounds Q by an NP-hard combinatorial quantity; equality holds on the R100 graph tensors (char 2) and
  on the R119 private-index hypergraph tensors (every field)."
- Item (d) (R136 gadgets, nu(supp) = alpha(cell graph) > t) was not checked in this review.
- The "Strengthenings" paragraph sits inside the R226 review paragraph; it should be labelled clearly as part of R227
  so the R226 review record is not mixed with new claims.

## Required fixes

1. (iii)/(b): C584 was already proved over every field (R142); restate as an alternative characteristic-2 proof and
   cite R140/R142.
2. (iv): replace "odd number of transversals" in the registry row, the README row and the notes by "P(T[J1, J2, J3])
   != 0"; the odd-count reading holds only over F2.
3. (iv): state the border definition used (polynomial A, B, C in eps; result eps^h <q> + O(eps^{h+1})) and note that
   the char-2 Cauchy-Binet identity holds over any commutative ring of characteristic 2.
4. (ii)/(a): "they can only" -> "they could only"; note that the lower bound nu(G) <= Q(T_G) holds over every field.
5. Rewrite the garbled item (c).

Check scripts (outside the repository): /home/claude/scratch/r227_check.py, r227_tg.py, r227_qpq.py.
