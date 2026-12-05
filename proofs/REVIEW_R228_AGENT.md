# Independent review of R228 (round 965): reduction of C572 to factor-critical components; the prism over F3

Reviewer: independent referee agent, 2026-12-05.
Scope: THEOREM_REGISTRY.md row R228; proofs/PRIVATE_VALUE_CLAUDE.md, section "Round 965"; experiments/s24/r963_gfp.py;
definition of T_G in papers/term_rank_char2.tex, Section 5 ("Consequences").

**Overall verdict: correct.** All four claims hold. Two required fixes concern the justification of the symmetry
reduction in r963_gfp.py (the argument given, S_q plus vertex rescaling, is not sufficient over F_p with p >= 3; the
reduction is nevertheless valid because of the diagonal torus) and a misleading code comment. The rest are minor wording fixes.

## (a) Deleting a vertex slice lowers Q by at most one, over every field — CORRECT

Write T_G = B + C, where C is the part of T_G supported in the slice of v (the cells of the edges at v; all lie in the slice
of the index v in the part of colour c(v)) and B = T_G - C. Then sr(C) <= 1. If <r> <= T_G via (A1, A2, A3), then
<r> = (A1,A2,A3)B + (A1,A2,A3)C and sr((A1,A2,A3)C) <= sr(C) <= 1, so the general form of R220 ("<r> = B' + C' with
sr(C') <= s implies <r - s> <= B'") gives <r - 1> <= (A1,A2,A3)B <= B. Hence Q(T_G) <= Q(B) + 1. Note that the needed form
is the sum form of R220, not the direct-sum corollary Q(X (+) Y) <= Q(X) + sr(Y) (B and C share coordinates); the write-up
says "R220 with a slice-rank-one summand", which is the right form. The step is field-independent.

## (b) After deleting the slice of v the tensor is T_{G - v} up to unused indices — CORRECT

B consists exactly of the cells of edges not incident to v, with their coefficients. Its index set still contains v and the
private indices of the edges at v, but these indices carry zero slices in B; deleting zero slices does not change Q (restrict
to / extend by zero). The remaining tensor is T_{G - v} with the induced (still proper) 3-colouring. Coefficients are
irrelevant anyway: every cell has a private index, so rescaling that index normalises each coefficient to 1.

## (c) Iteration, Gallai's lemma, reduction of C572 — CORRECT

If v lies in every maximum matching, nu(G - v) = nu(G) - 1; combined with (a)/(b), Q(T_G) - nu(G) <= Q(T_{G-v}) - nu(G-v).
The process terminates in a graph F (an induced subgraph, so max degree is not increased and the colouring stays proper) in
which every vertex is missed by some maximum matching of F. For a component K and v in K, a maximum matching M of F missing
v restricts to a maximum matching of K missing v, so every component is connected with nu(K - v) = nu(K) for all v; by
Gallai's lemma K is factor-critical (isolated vertices are K1, factor-critical by convention). Thus
Q(T_G) <= nu(G) - nu(F) + Q(T_F), and together with nu(G) <= Q(T_G) (matchings are induced, Cor. 5.1 of
term_rank_char2.tex) the statement of R228 follows. T_F of a disjoint union is the direct sum of the component tensors, so
the remaining cases are exactly (i) the factor-critical case and (ii) additivity-type bounds over direct sums of such tensors,
as stated. Also valid for the max-degree-3 version of C572, since F is a subgraph of G (worth saying explicitly).

## (d) The prism over F3 — CORRECT (with fixes to the justification of the SAT normalisation)

Graph data. The colouring of 'prism' in r963_gfp.py (0:1, 1:2, 2:3, 3:2, 4:3, 5:1) is proper on all 9 edges, nu = 3
(perfect matching 03, 14, 25). Deleting vertex 0 removes edges 01, 02, 03 and leaves 12, 34, 45, 35, 14, 25 = triangle 3,4,5
plus the path 4-1-2-5, exactly as listed in 'prism-v0'. Checked by hand: G - u has a perfect matching for each of the 5
vertices u (G-1: 25,34; G-2: 14,35; G-3: 12,45; G-4: 12,35; G-5: 12,34), so it is factor-critical with nu = 2. Vertex 0 lies in
every maximum matching (perfect matching), though claim (a) alone already gives Q(T_prism) <= 1 + Q(T_{prism-v0}).

Decomposition model. A restriction <q> = (A1,A2,A3) T_G is the same as <q> = sum_e x_u (x) x_v (x) c_e with x_w = A_{c(w)} e_w
and c_e = A_h e_{p(e)}; conversely any choice of the vectors defines the A_c. Since every vertex and every private index is
its own column, all x_w and c_e are independent free vectors: the model is exact. Zero vertex vectors are allowed: the only
vertex constraint is "if all earlier entries are 0 and entry i is nonzero, then entry i = 1" (the code comment
"vertex vector nonzero" is wrong, the code is right).

Normalisation 1 (first nonzero entry of each x_w equals 1): valid. Rescaling x_w by lambda^{-1} and c_e by lambda for every
edge e at w preserves the sum; c_e is free per edge.

Normalisation 2 (entries of x_{w0}, w0 = smallest vertex, nonincreasing as integers 0..p-1): **valid, but not for the
reason given.** S_q (simultaneous coordinate permutation) plus vertex rescaling is NOT enough over F_p, p >= 3: e.g. over F3
the orbit of x_{w0} = (1, 2, 0) under permutations and scalars contains no vector that is both sorted nonincreasing and has
first nonzero entry 1 (combined, the two constraints force x_{w0} in {1...1 0...0} over F3). The reduction is valid because
<q> is also invariant under the diagonal torus (D1, D2, D3) with D1 D2 D3 = I: scale coordinate i of the factor of colour
c(w0) by d_i = (x_{w0})_i^{-1} on its support (d_i = 1 elsewhere) and coordinate i of another factor by d_i^{-1}. This makes
x_{w0} a 0/1 vector; then permute to sort it, and finally re-apply normalisation 1 to all other vertices (which only rescales
edge vectors). Hence every restriction can be brought to the normal form, and an UNSAT answer is a proof.

Reruns (experiments/s24, Glucose4, this machine):

| command | result | time |
|---|---|---|
| r963_gfp.py 3 3 200 prism-v0 | Q >= 3 False | 2.6 s |
| r963_gfp.py 3 2 100 prism-v0 | Q >= 2 True | 0.0 s |
| r963_gfp.py 2 3 100 prism-v0 | Q >= 3 False | 0.0 s |
| r963_gfp.py 3 2 / 3 3 60 C5 | True / False | 0.0 / 0.3 s |
| r963_gfp.py 3 1 / 3 2 60 triangle | True / False | 0.0 s |
| r963_gfp.py 3 3 120 prism | Q >= 3 True | 1.9 s |
| r963_gfp.py 2 4 120 prism | Q >= 4 False | 1.7 s |

All reported numbers reproduce.

Independent checks (scratch scripts in /tmp/ref228, not committed):

| check | result |
|---|---|
| Generic restriction model over F_p (one-hot matrices A1, A2, A3, **no normalisation or symmetry breaking**, CaDiCaL), T_{prism-v0} of format 4x4x3 built independently from the edge list | F3: Q >= 2 True, Q >= 3 **False** (23 s); F2: Q >= 3 False |
| same, with coefficients 2 on two cells (arbitrary nonzero coefficients) | F3: Q >= 3 False |
| r963 model with sym=False (only normalisation 1) on prism-v0, F3, q = 3 | False |
| 40 random 3-coloured graphs on 3-6 vertices, F2, q = 1.. until first False: r963 (sym on), r963 (sym off), generic model, r949_gain.Qge (s23) | 81 instances, all four agree (71 True, 10 False) |
| 25 random graphs, F3, same without r949 | 39 instances, all three agree |
| 20 random graphs on 4-5 vertices, F3, q = nu and q = nu + 1 | 21 instances, all agree; Q = nu in every case |

So Q_F3(T_{prism - v0}) = 2 is confirmed by a model with no symmetry reduction, and Q_F3(T_prism) <= 1 + 2 = 3 = nu,
hence Q_F3(T_prism) = 3.

## Required fixes

1. r963_gfp.py header comment and PRIVATE_VALUE_CLAUDE.md round 963 ("S_q broken by sorting the first vertex vector"):
   state that the combination of sorting x_{w0} with the first-nonzero normalisation is justified by the torus action
   (D1 D2 D3 = I) together with S_q and vertex rescaling, as above; S_q plus rescaling alone does not justify it for p >= 3.
2. r963_gfp.py: the comment "vertex vector nonzero, first nonzero entry = 1" should read "first nonzero entry = 1 (zero
   vectors allowed)"; the code already allows zero vectors.
3. R228 / round 965 wording: cite the sum form of R220 (<r> = B + C, sr(C) <= s implies <r - s> <= B), not
   Q(X (+) Y) <= Q(X) + sr(Y); mention that deleted indices leave zero slices (T_{G-v} "up to zero slices"); mention that
   the reduction stays within max degree 3 and that isolated vertices count as factor-critical components.
4. Optional: record the independent confirmation (generic unnormalised model, 23 s over F3) next to the 2.2 s result.

No issues found with the "over F5 undecided" and numerical-over-R statements (not re-run; they are stated as data only).
