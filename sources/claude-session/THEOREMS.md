# Two computer-assisted theorems on quadric-pair strength over F2

Status: not peer reviewed. Hand lemmas are short; all counts are reproducible with the listed scripts. Last update 2026-11-28.

## 1. Setting
- Algebra: E = F2[x_1..x_n]/(x_i^2). It is the exterior algebra in characteristic 2: commutative, GL_n-invariant, squares of all
  elements without constant term vanish.
- Strength s(Q) of a quartic Q: least t with Q = sum_{i<=t} P_i Q_i, P_i, Q_i quadrics (no linear factors allowed).
- Graph tensor: T_G = sum over edges e = vw of x_e u_v u_w (cubic), R_G = a T_G (quartic, a a new variable).
- a-formulation. a T = sum (a l_i + A_i)(a m_i + B_i) with l_i, m_i linear and A_i, B_i quadrics free of a
  iff (L) T = sum l_i B_i + m_i A_i and (S) sum A_i B_i = 0.   (Compare coefficients of a; a^2 = 0.)
- Killer: a subspace K of linear forms with T in the ideal of K (equivalently T * k_1 * ... * k_d = 0 for a basis). By (L) the span
  Lsp of the forms l_i, m_i is a killer. lambda(T) = least dimension of a killer.
- Symmetry: Sp(2t, F2) acts on the 2t-tuple (P_1, Q_1, ..., P_t, Q_t) preserving sum P_i Q_i (transvections P_i += P_j, Q_j += Q_i, etc.).
  For independent forms the invariant is the alternating form pi on Lsp with pi(l_i, m_i) = 1.

## 2. Theorem A.  s(R_{C5}) = 3.
Upper bound: a vertex cover of size 3 gives 3 slices. Lower bound nu = 2 is not enough; we show 2 terms are impossible.
Killers of T_{C5} (10 variables), by exhaustive enumeration of ALL subspaces in reduced echelon form (sat/killers.c):
  dim 2: 0 of 174,251;  dim 3: 30 of 6,347,715;  dim 4: 7291 of 53,743,987.
  (An earlier enumeration found 7290; the missing one is K0 = <u0+u1, u0+u2, u0+u3, u0+u4>. All results below were re-run for K0.)
A 2-term decomposition has forms spanning a killer of dimension r <= 4:
  r = 4: forms are a basis; all 28 symplectic structures on each 4-dim killer (828 dihedral representatives + K0): 23,184 + 28 instances.
  r = 3: kernel of the form tuple is a line; Sp(4,2) is transitive on nonzero vectors, so WLOG m_2 = 0; all 168 ordered bases (l_1, m_1, l_2)
         of each 3-dim killer (5 dihedral representatives): 840 instances.
  r <= 2: no killer.
Every instance is a fixed-form system (L) + (S) in the unknown quadric coefficients, encoded to CNF and refuted by the CDCL solver
(sat/cdcl4.c). All UNSAT. Script: r97.py, r99a.py. An older, independent proof (order-by-order syzygy tests, rounds 62 to 70) agrees.

## 3. Theorem B.  s(R_{C5+K2}) = 4.
T = T1 + xuv, T1 = T_{C5} on V1 (10 variables), x, u, v new. Upper bound 4 = vertex cover. We show 3 terms are impossible.

### Hand lemmas
B1 (type dichotomy). Let K be a killer of T, K1 = K cap V1.
  Type A: x, u, v are dependent modulo K. Then K1 kills T1.  [V1/K1 injects into V/K, and xuv = 0 mod K.]
  Type B: x, u, v independent modulo K. Then K = <x+al, u+be, v+ga> + K1 and T1 = al be ga modulo K1, nonzero decomposable.
          [T1 = xuv mod K lies in Lambda^3 of the image of V1 and has support <x,u,v>, so x, u, v are congruent to elements of V1.]
B2 (normalisations). GL3 on <x,u,v> fixes xuv (det = 1 over F2). In type A with j extra forms w_i + de_i: xuv = 0 mod K forces the
  map <x,u,v> -> V1/K1 to have rank <= j - 1; so the extra forms can be taken as (x+d, u) for j = 2, x for j = 1, and a rank <= 2 image for j = 3.
B3 (degenerate kernels). If the six forms span r < 6 dimensions the kernel of the tuple is a subspace of F2^6 of dimension 6 - r:
  r = 5: a line, WLOG m_3 = 0.  r = 4: a plane, totally isotropic (WLOG m_2 = m_3 = 0) or hyperbolic (WLOG l_3 = m_3 = 0).  [Witt.]
B4 (gauges). r = 5: P_3 += P_1, Q_1 += Q_3 and P_3 += Q_1, P_1 += Q_3 keep m_3 = 0 and move l_3 by l_1 or m_1; so the radical is fixed
  once ker(nu) = <l_1,m_1,l_2,m_2> is fixed. r = 4 isotropic: only H = <l_1, m_1> matters.
B5 (4-dim killer lemma). r = 6, type A, dim K1 = 5 (so x in Lsp): the forced quadric of x is uv and no other forced quadric involves u, v.
  The order-zero syzygy splits, giving sum_k pi(x,k) C_k = 0, hence K1' = K1 cap ker pi(x, .) kills T1 (dimension 4).
B6 (shear normal form). In B5 let z be the partner of x. The complement of <x,z> is a graph over K1'; the symplectic shear
  w -> w + pi(w,x) h + pi(w,h) x removes it. So WLOG two pairs form a symplectic basis of K1' and the third pair is (x, z), z in V1 \ K1'.
  Order zero then reads z * G_w = 0 for the quartic G_w = A_1^0 B_1^0 + A_2^0 B_2^0 on V1/K1'.

### Case tree (r = dim Lsp; all counts are instances; "dead" = refuted)
| Case | Objects | Tests | Result | Scripts |
|---|---|---|---|---|
| r <= 3 | none: all 3,269,560,515 subspaces of dim 3 and 11,180,715 of dim 2 in 13 variables tested, 0 killers | exhaustive | impossible | sat/killers3.c, r101.py |
| r = 4 | 5 Lsp = K1(3) + x | isotropic: 35 H each, SAT; hyperbolic: 28 forms each, exact product test G = XY, then SAT with X fixed (216 each) | 175 UNSAT; 136 fail product test; 4 x 216 UNSAT | r89b, r89d, r91 |
| r = 5 | 1469 + 1 Lsp (K*, K1(4)+x incl. K0+x, K1(3)+<x+d,u>) | order zero linear in (pi, A_3^0), then SAT | 33,084 + 448 candidates, all UNSAT | r88d, r99b |
| r = 6, type B | 4285 Lsp (the 15 inside K0 are among them; re-run separately as a check) | first order, order one | 64,800 + 800 forms, none passes order one | r79b, r99b |
| r = 6, A, dim K1 = 3 | 13,975 Lsp | first order, order one, joint order two | 1,226,176 forms; 24,576 pass order one; 0 pass order two | r80 |
| r = 6, A, dim K1 = 4 | 52,992 + 64 Lsp | same, both orientations, then SAT | about 5.15 M forms; 448 reach SAT; all UNSAT | r81, r81q, r83b, r86c, r99b |
| r = 6, A, dim K1 = 5 | 4,198,656 + 28,224 candidates (normal form B6) | order one, then SAT | 3,779,456 die at order one; 447,424 UNSAT; 0 SAT | r90c, r92, r99c |

### Tests used
- First order: sum_{j<k} pi_jk C_j C_k = 0 for the forced quadrics C_j; linear in pi; all nondegenerate solutions enumerated.
- Order one: linear system for the Lsp-degree-1 parts (L in degree 2, S in degree 1).
- Joint order two: (S) in Lsp-degree 2 together with (L) in degree 3, relaxed linearly (products of order-one parameters as free monomials);
  refutation = the relaxation derives 0 = 1. Run in both orientations of each pair. Sound but not complete; survivors go to SAT.
- SAT: exact (L) + (S) for fixed forms: 468 coefficient variables, one AND variable per product, chunked XOR constraints.

### Controls
Planted decompositions of every shape (6, 5, 4 forms; isotropic and hyperbolic) are found and verified by multiplication including the
variable a; a planted instance with the pairing hidden by a random basis change is recovered through the whole r = 5 pipeline; planted
instances are never killed by the order tests (r79.py); off-ideal perturbations are UNSAT; the solver agrees with brute force on 200
random 3-SAT instances and refutes pigeonhole instances; the K* + u2 family is refuted both by the order-two test and by SAT.

### Trust assumptions
1. Hand lemmas B1 to B6 above (each a few lines).
2. Killer enumeration (sat/killers.c, sat/killers2.c; cross-checked: dim 3 identical to the old list, dim 4 = old list + K0; gluing lists 5 and 4285 re-derived by direct enumeration of all subspaces; 829 dihedral orbits, sizes 1 + 198 x 5 + 630 x 10 = 7291).
3. Linear order tests (Python, exact arithmetic over F2).
4. Own CDCL solver; UNSAT answers are not proof-logged.
5. Dihedral reduction of killers; GL3, Sp and gauge reductions as stated.
Known weaknesses: no second implementation of the r = 6 enumerations; no DRAT certificates.

## 4. Consequences and context
- nu(C5) = 2 < s = 3 = vc; nu(C5+K2) = 3 < s = 4 = vc. Strength is additive for C5 plus a disjoint edge.
- Additivity under direct sums: true for slice rank (Gowers), false for tensor rank (Shitov), open for partition rank.
  Theorem B is one exact data point for a partition-rank-type quantity in characteristic 2.
- Open: s = vc on all triangle-free graphs versus s = ceil(fractional vertex cover); first separating instance 2 C5 (20 variables).


## THEOREM C (computer-assisted, round 126): a 9-variable cubic with a-strength >= 3 and matching number 2
Cubic C on x1..x9 over F2 (24 monomials, written as index triples):
123 + 234 + 125 + 126 + 137 + 147 + 257 + 457 + 467 + 128 + 258 + 568 + 178 + 378 + 578 + 139 + 149 + 159 + 569 + 179 + 479 + 579 + 679 + 489
(file r117_C.json; first cubic from r116.py's generator, seed 116, with d <= 2 and no 3-dim killer; not hand-picked.)

Claims.
1. d(C) = 2: the divided power C^(3) = 0 (the number of partitions of the 9 variables into three monomials of C is even), computed by expanding prod(1 + m).
2. C has no killer of dimension <= 3 and exactly 3247 killers of dimension 4 (slice rank exactly 4). Two independent enumerations agree as sets of subspaces: sat/kgen and sat/kind.c (fresh program, RREF enumeration of all 511 / 43435 / 788035 / 3309747 subspaces, test by substitution). Symmetric difference 0. Script r126.py.
3. a*C is not a sum of 2 quadric pairs: s(aC) >= 3 > d(C).
Proof of 3. If aC = sum_(i=1,2) (a l_i + A_i)(a m_i + B_i) then C = l1 B1 + m1 A1 + l2 B2 + m2 A2 and A1 B1 + A2 B2 = 0, so <l1,m1,l2,m2> is a killer of dimension <= 4, hence by claim 2 of dimension exactly 4 and (l1,m1,l2,m2) is a basis of one of the 3247 killers. Sp(4,2) acts on the tuple preserving decompositions, and bases of a 4-space modulo Sp(4,2) form 20160/720 = 28 classes (list F28 in r113b.py). For each of the 3247 x 28 = 90916 (killer, class) pairs the existence of quadrics A_i, B_i is a SAT instance (sat/cdcl4, fixed forms). All 90916 are UNSAT: r117.py, r118.py (first pass, 5 s cap), r122.py (31 slow instances at 30 s), r123.py (killers 0..679 rerun at 30 s). No unknowns remain.

Control (r125.py, r125b.py, r125_control.json): a planted cubic with a verified 2-pair decomposition, no 3-dim killer, 3803 killers of dim 4 (both enumerations agree): the planted killer is listed, exactly 1 of its 28 classes is SAT, and 144 of the first 7840 instances in shuffled order are SAT.

Trust assumptions: own CDCL solver, UNSAT answers not proof-logged; coordinatise / recoordk and the fixed-form encoder (cdcl4) have one implementation, validated only by the control and by earlier rounds; F28 completeness (28 = |GL4(2)|/|Sp4(2)| checked by count). Confidence about 90%.

Open: is s(aC) exactly 3; what invariant explains the bound; fraction of d <= 2, lambda = 4 cubics with s >= 3 (1069 of 3691 random cubics are in the class; planted s = 2 members appeared once in about 2750 attempts).

## Lemma O (orbit-dimension obstruction) and Conjecture O9 (round 138)
Setting. k = algebraic closure of F2, E = k[x1..xn]/(x_i^2). In characteristic 2, (sum c_i x_i)^2 = sum c_i^2 x_i^2, so the ideal (x_i^2) is the ideal generated by all squares of linear forms; hence GL_n(k) acts on E by linear substitution, and on the cubics E_3. For a cubic C, a-strength <= t means a C = sum_{i<=t} (a l_i + A_i)(a m_i + B_i), equivalently C = sum l_i B_i + m_i A_i and sum A_i B_i = 0. Let S_t(n) be the Zariski closure in E_3 of the cubics of a-strength <= t over k. It is GL_n-stable.

Lemma O. For every C in S_t(n): dim {A in gl_n : A.C = 0} >= n^2 - dim S_t(n), where A acts on E as the derivation D_A with D_A(x_i) = sum_j A_ij x_j.
Consequently, for a cubic C with coefficients in F2: if dim_F2 {A in gl_n(F2) : A.C = 0} < n^2 - dim S_t(n), then the a-strength of C over F2 is > t.

Proof. (1) D_A is well defined on E: D(l^2) = 2 l D(l) = 0, so derivations of k[x] preserve the ideal of squares. (2) The orbit map f: GL_n -> E_3, g -> g.C has image the orbit O(C), an irreducible locally closed set contained in S_t(n) (S_t is stable and closed), so dim O(C) <= dim S_t(n). (3) dim O(C) = n^2 - dim Stab(C), where Stab(C) is the scheme-theoretic stabiliser. (4) For any group scheme G over a field, dim Lie(G) >= dim G. (5) Lie(Stab(C)) is the kernel of the differential of f at the identity; the differential sends A to the coefficient of eps in (1 + eps A).C, which is D_A(C). So dim{A : A.C = 0} >= dim Stab(C) = n^2 - dim O(C) >= n^2 - dim S_t(n). (6) For C over F2 the linear system A.C = 0 has coefficients in F2, so its solution space has the same dimension over F2 and over k; and a decomposition over F2 is one over k, so strength <= t over F2 puts C in S_t(n). QED.
Numeric check of step (5): stabiliser by the derivation formula equals 81 minus the rank of the eps-coefficients of actual substitutions x_i -> x_i + eps x_j, on the Theorem C cubic (0), the control in two coordinate systems (6, 6) and a top-component point (2). Script r138.py.

Known pieces.
- Slice-rank-2 component of S_2(n): dimension C(n,3) - C(n-2,3) + 2(n-2) = n(n-2); so such cubics have stabiliser >= 2n. At n = 9: tangent dim 63, stabiliser exactly 18 in the bulk of 15000 samples.
- t = 1, n = 9 (A = pq, B = pr + qr'): tangent dim 37, stabiliser 45 >= 44.
- Top sampled component of S_2(9): slice rank 3, C = l1 B1 + m1 A1 + l2 B2 with A1 B1 in B2 * E_2; tangent dim 80, stabilisers 2 and 4, so its dimension is 79 or 80.

Conjecture O9. dim S_2(9) <= 80. Consequence: every cubic on 9 variables over F2 with trivial Lie stabiliser has a-strength >= 3 (47% of random cubics; includes the Theorem C cubic, giving a SAT-free proof of Theorem C).
Evidence: about 1250 cubics with s <= 2 from six constructions (rounds 128 to 137), minimum stabiliser 2, no violation of stab >= 81 - tangent in 327 checked points; 4 of 12 generic slice-rank-3 cubics have s <= 2 (prediction 1/4 for dim 80, 1/2 for dim 81).
Missing step: an upper bound for the dimension of every component of the image of {(l,m,A,B) : A1B1 = A2B2}; in particular the slice-rank-4 components (only one sampled point, orbit dim 75).
Limits: one-way test (large stabiliser says nothing); useful only when dim S_t(n) < n^2, which at n = 9, t = 2 holds with margin 1 or 2 and is expected to fail for large n once components with 3-dim killers are present (their dimension grows like a multiple of n^2). Structured explicit tensors (graph tensors) tend to have large stabilisers, so the lemma favours generic cubics.

## THEOREM D (computer-assisted, round 145): the house graph has s = 3
Graph tensors: T_G = sum over edges e = vw of x_e u_v u_w on n = |E| + |V| variables; R_G = a T_G; s(R_G) = least t with a T_G = sum of t quadric pairs.
General bounds, any graph G:  nu(G) <= s(R_G) <= stc(G).
- nu = matching number: lower bound by Theorem M (divided powers: T^(k) != 0 for a matching of size k).
- stc = least number of stars and triangles whose edge sets partition E(G): a star at v is u_v * (sum x_e u_w), one pair with A = 0; a triangle has s = 1 (SAT witness on a 2-dim killer, round 140; explicit formula still to be printed and checked by hand); decompositions of edge-disjoint pieces add.
- On triangle-free graphs stc = vc.
House graph H: 5-cycle 0-1-2-3-4-0 plus chord 0-2, n = 11. nu = 2, vc = 3, stc = 3.
Claim: s(R_H) = 3.
Proof (computer-assisted). Upper bound: three stars. Lower bound: a 2-pair decomposition gives a killer of dim <= 4 spanned by its linear forms. T_H has no killer of dim 1 or 2 (2047 and 698,027 subspaces), 19 of dim 3 (of 50,955,971), 7155 of dim 4 (of 866,251,507 = [11,4]_2, parts sum exactly). Lsp of dim 3: 168 ordered bases per killer, 3192 instances, all UNSAT. Lsp of dim 4: 28 classes per killer, 200,340 instances, all UNSAT, no unknowns.
Checks: the dim-4 killer list from sat/kind3 (RREF enumeration + substitution) equals the list from sat/kgen (older bitset program) as sets of subspaces, symmetric difference 0; all 7174 listed subspaces satisfy the product criterion T*k1*...*kd = 0 (Python). Positive control for the dim-4 stage: 2K3 (n = 12, s = 2), 23 SAT in 1120 instances. Rank-3 stage control: K3 + K2 found SAT in round 140.
Scripts: r141a.py, sat/kind3.c, r142a.py, r142.py, r143.py, r144.py, r145.py. Trust: own CDCL solver without proof logging; one implementation of coordinatise / recoordk / cdcl4 encoder; sat/kgen is wrong for n <= 5 (unused here). Confidence about 92%.

Conjecture STC: s(R_G) = stc(G) for every graph G.
Confirmed: bipartite graphs (nu = vc by Konig), K3 (1), K3 + K2 (2), paw (2), C5 (3, Theorem A), C5 + K2 (4, Theorem B), house (3, Theorem D). In the last three nu < stc.
Follows from the bounds: K4 = 2 (triangle + star, nu = 2), diamond = 2, 2K3 = 2, butterfly = 2.
Open small cases with nu < stc: bull (nu 2, stc 2: fine, not a test), K5 (nu 2, stc 3, n = 15), C7 (3 vs 4, n = 14), K4 + pendant path cases, the 5-wheel, Petersen (5 vs 6).

## Triangle formula and THEOREM E (round 147)
Triangle K3 with edges x1 = 01, x2 = 12, x3 = 02 (vertices u1,u2,u3 for 0,1,2): T = x1 u1 u2 + x2 u2 u3 + x3 u1 u3.
   a T = (a u1 + u2 u3)(a x2 + x1 u2 + x3 u3).
Check by hand: the a-coefficient is u1 (x1 u2 + x3 u3) + x2 u2 u3 = T, and the a-free part u2 u3 (x1 u2 + x3 u3) = 0 because u2^2 = u3^2 = 0. So s(R_K3) = 1. (Exhaustive Python search, r147.py: 28 of the 35 two-dim killers of T carry a strength-1 decomposition; 7 do not, among them <u1,u2> and <u1+u2,u1+u3>, which is why round 146 found nothing.)

Monotonicity: for a subgraph H of G, s(R_H) <= s(R_G) (substitute x_e = 0 for deleted edges; deleted vertices lose all their edges).

THEOREM E. For every graph G: min(s(R_G), 3) = min(stc(G), 3), where stc is the least number of stars and triangles partitioning E(G). Explicitly:
 s = 0 iff no edges; s = 1 iff G is a star or a triangle (plus isolated vertices); s = 2 iff E(G) is the union of two stars/triangles and not one; s >= 3 otherwise.
Proof. Upper bound s <= stc: stars are single slices, the triangle formula above, and sums over edge-disjoint pieces. Lower bounds: s >= nu by Theorem M. nu = 1 forces a star or triangle (classical), so s = 1 implies stc = 1. If stc >= 3 then either nu >= 3, giving s >= 3, or nu <= 2 and then G contains a 5-cycle (Graph lemma), giving s >= s(R_C5) = 3 by monotonicity and Theorem A.
Graph lemma: a graph with nu <= 2 and stc >= 3 contains C5. Status: verified exhaustively for all graphs on at most 6 vertices (r146b.py: 218 and 1308 labelled graphs, no exception); for more vertices it follows from the Tutte-Berge formula (a graph with nu = 2 is, apart from isolated vertices, either on at most 5 vertices, or has a vertex whose removal leaves a star or triangle plus isolated vertices, or has a 2-vertex cover, or is a disjoint union of two graphs with nu = 1; in the last three cases stc <= 2). The Tutte-Berge case analysis is to be written out in full.
Dependencies: Theorem A (computer-assisted, s(R_C5) = 3), Theorem M [given by ChatGPT, machine-checked here only in special cases]. Theorem D is a corollary (house contains C5) and its direct computation is an independent check.
Corollary: Conjecture STC holds for all graphs with stc <= 3, e.g. s(R_K5) = 3, s(R_K4) = 2, s(R_{K_{3,3}}) = 3.
First open level: s >= 4. Known: C5 + K2 (Theorem B). The analogous graph lemma would list the minimal graphs with nu <= 3 and stc >= 4 (C5 + K2, C7, K... to be enumerated); each needs s >= 4.

## Graph lemma for Theorem E, written out (round 148)
Lemma G3. If nu(G) <= 2 and stc(G) >= 3 then G contains a 5-cycle.
Proof. Remove isolated vertices. nu <= 1 means star or triangle, stc <= 1. Let nu = 2. Tutte-Berge: there is S with 2 nu = |V| + |S| - o(G - S), o = number of odd components; so o = |V| + |S| - 4. Since o <= |V| - |S|, |S| <= 2.
 |S| = 2: o = |V| - 2 equals the number of vertices outside S, so G - S has no edges, S is a vertex cover, stc <= 2.
 |S| = 1, S = {v}: the |V| - 1 other vertices form o = |V| - 3 odd components plus possibly even ones; sum over odd of (c - 1) plus sum over even of c equals 2. So G - v has exactly one component with edges, of size 2 or 3: an edge, a path or a triangle, i.e. a star or a triangle. With the star at v: stc <= 2.
 |S| = 0: sum over odd components of (c - 1) plus sum over even of c equals 4; no isolated vertices, so odd components have c >= 3. Cases: one component of size 5; two of size 3 (each a star or triangle); sizes 3 and 2; one of size 4; two of size 2. In all cases except the first two-component ones G lives on at most 5 vertices; the two-component cases have stc <= 2.
 Remaining: G on at most 5 vertices. Exhaustive check (r146.py: 33 isomorphism types on 5 vertices): stc >= 3 exactly for the 8 types containing C5. QED.

Level 4 (r148, sat/lvl4.c): exhaustive over all 2^21 labelled graphs on 7 vertices, the edge-minimal graphs with stc >= 4 are exactly four types (counts match the automorphism groups):
 C5 + K2 (6 edges, n = 13; 252 labelled), C7 (7 edges, n = 14; 360), the triangular prism (9 edges on 6 vertices, 2 triangles, n = 15; 420), the 5-wheel W5 (10 edges on 6 vertices, n = 16; 504).
Lemma G4 (status: 7 vertices exhaustive; the Tutte-Berge reduction for nu = 3 to at most 7 vertices not yet written): if nu(G) <= 3 and stc(G) >= 4 then G contains one of these four.
Level-4 statement to prove: min(s, 4) = min(stc, 4) for all graphs. Needs s >= 4 for C7, prism and W5 (C5 + K2 is Theorem B).

## Splitting Lemma and Theorem S (round 153, proved by hand, machine-checked)
Setting: G a graph, T = T_G = sum_e x_e q_e with q_e = u_v u_w for e = vw; X = span of the x_e, U = span of the u_v. A killer is a subspace K of X + U with T in ideal(K).
Splitting Lemma. Let K be a killer, K_U = K ∩ U and pi(K) the projection of K to X along U. Then K_U + pi(K) is a killer of the same dimension.
Proof. Choose a basis of K consisting of a basis of K_U and forms k_j = a_j + b_j (j = 1..r) with a_j in X, b_j in U. The a_j are independent (a combination with zero x-part lies in K_U), so dim(K_U + pi(K)) = dim K_U + r = dim K. Work in E' = E/(K_U), an algebra of the same kind on X and U' = U/K_U. Extend a_1..a_r by f_1..f_s to a basis of X. T is linear in X, so T = sum_j a_j Q_j + sum_i f_i P_i with Q_j, P_i quadrics in U'. The forms a_j + b_j, f_i and a basis of U' are coordinates of E', and E'/(k_1..k_r) is the algebra on the f_i and U'. There T becomes sum_j b_j Q_j + sum_i f_i P_i, whose part of degree 1 in f_i is f_i P_i. So T in ideal(K) forces P_i = 0 for all i, i.e. T = sum_j a_j Q_j in E', i.e. T in ideal(K_U + <a_j>). QED.
(Converse data: K is a killer iff K_U + pi(K) is one and sum_j b_j Q_j = 0 modulo K_U.)
Theorem S (slice rank of graph tensors). The least dimension of a killer of T_G is
   lambda(T_G) = min over subspaces K of U of [ dim K + dim span{ u_v ^ u_w mod K : vw in E } ],
the span taken in the second exterior power of U/K.
Proof. By the lemma a minimal killer may be taken split, K_U + A with A in X. Modulo K_U, T = sum_e x_e (q_e mod K_U) is an element of X (x) L2(U/K_U), and it lies in ideal(A) iff it lies in A (x) L2, iff A contains its left support, whose dimension is the rank dim span{q_e mod K_U}. QED.
Machine check (r153.py): 0 violations of the lemma on all killers of K3 (dims 2, 3: 35 and 691), K3 + K2 (dim 3: 245), C5 (dims 3, 4: 30 and 7291); for C5 the formula gives minimum 3 with 5 + 10 minimising subspaces, matching the 15 split killers among the 30.
Observation: lambda(T_G) = vc(G) for all graphs on 5 vertices (33 invariant classes). Conjecture L: lambda(T_G) = vc(G) for every graph, i.e. dim K + rank of the edge 2-forms modulo K is at least vc(G) for every subspace K of F2^V. (Upper bound: K spanned by a vertex cover.)

## THEOREM L (round 154, proved by hand): slice rank of a graph tensor is the vertex cover number
Theorem L. For every graph G, lambda(T_G) = vc(G): the least dimension of a subspace K of linear forms with T_G in ideal(K) equals the vertex cover number.
Proof. Upper bound: the vertex variables of a cover. Lower bound: by Theorem S it suffices to show, for every subspace K of U = F2^V, that dim K + rank{u_v ^ u_w mod K : vw in E} >= vc(G). Let W = U/K and w_v the image of u_v. The w_v span W, so choose B inside V with {w_b : b in B} a basis of W; then |V minus B| = dim K. For edges bb' inside B the bivectors w_b ^ w_b' are distinct members of the standard basis of L2(W), hence independent, so the rank is at least |E(G[B])| >= vc(G[B]). A cover of G[B] together with V minus B covers G, so vc(G) <= dim K + vc(G[B]) <= dim K + rank. QED.
The argument uses nothing about F2 beyond Theorem S, whose proof (Splitting Lemma) works over any field for the exterior algebra and for E = F2[x]/(x_i^2) alike.
Sanity check: 19859 random (graph, vectors) pairs on 4 to 8 vertices, minimum of dim K + rank - vc is 0 (r154.py).
Corollary. Deciding lambda(C) <= k for cubics C in E (cubic 'slice rank' = minimal number of linear forms generating an ideal containing C) is NP-hard, already for the cubics T_G with 3 x number-of-edges... precisely one monomial per edge, by reduction from Vertex Cover. (To be compared with the literature and with ChatGPT's NP-completeness result for sigma before any novelty claim.)
Relation to strength: lambda(T_G) <= 2 s(R_G) only (a t-pair decomposition gives a killer of dim <= 2t), so Theorem L yields s(R_G) >= vc(G)/2, weaker than Theorem M's nu(G) in general (nu >= vc/2). The triangle shows s can be below vc. Strength needs a splitting statement for pairs, not just killers.

## Conjecture P (pair splitting), stated round 159
Conjecture P. Let K be the span of the linear forms of a t-pair decomposition of a T_G. Then the split killer K' = (K ∩ U) + pi_X(K) (a killer by the Splitting Lemma) is also the span of the forms of some t-pair decomposition.
If true, minimal decompositions can be sought with all forms in X or in U, and Conjecture STC becomes a statement about split decompositions.
Evidence (decomposable = carries a t-pair decomposition with that exact span; fixed-form SAT, own solver; the t = 1 case also by exhaustive Python):
 K3, t = 1, dim 2: 35 killers, 28 decomposable, 7 barren (exactly the killers inside U); 21 mixed decomposable killers, all with decomposable K'.
 K3 + K2, t = 2, dim 3: 245 killers, 196 decomposable (112 with dim pi_X = 2, 84 with dim pi_X = 1), 49 barren (21 inside U; 28 with dim pi_X = 1, of which 7 split and 21 mixed); 168 mixed decomposable killers, all with decomposable K'. 0 failures.
 K4, t = 2, dim 3: 155 killers, 140 decomposable (all with dim pi_X = 1), 15 barren (exactly the killers inside U); 105 mixed decomposable, 0 failures (2 instances timed out).
 2K2 and P4 (t = 2, dims 3 and 4): every killer decomposable, so P holds vacuously.
Pattern: a killer inside U never carries a minimal decomposition when s < lambda; triangle blocks need an edge form.
Not tested: 4-dim killers for K3 + K2 (17283 killers) and K4; any graph at t = 3.
Proof status: none. The grading argument (x -> s x) yields 2t graded products, not t.

## THEOREM F (round 172): Conjecture STC is FALSE. The triangular prism has s = 3 < stc = 4
Prism P: triangles 0-1-2 and 3-4-5, matching edges 0-3, 1-4, 2-5 (15 variables). nu(P) = 3, vc(P) = 4, stc(P) = 4.
Claim: s(R_P) = 3.
Lower bound: nu = 3 (Theorem M). Upper bound: the explicit identity
 a T_P = (a (u1 + u2) + u0u1) (a (x01 + x02 + x35) + x02u0 + x12u1 + x25u5)
       + (a (u0 + u3) + u0u3 + u0u4) (a x34 + x03u0 + x14u1 + x34u3 + x34u4 + x45u5 + x35u5)
       + (a (u1 + u5) + u0u1 + u3u5 + u4u5) (a (x45 + x14) + x45u0 + x35u0 + x14u3 + x14u4 + x25u5)
verified by multiplying out in Python in the original coordinates (r172.py; data in r172_prism_decomp.json). It was found by the level-4 probe in the split class: K_U = <u1 + u2, u0 + u3, u1 + u5>, K_X = <x01 + x02 + x35, x34, x45 + x14>, each pair one vertex form with one edge form (three 'triangle-type' pairs); the condition (S) holds only for the SUM of the three products (cross-cancellation), which is exactly the mechanism flagged as the risk in Lemma Q. 32 of the first 22258 instances for the prism were SAT.
Consequences:
- Conjecture STC (s = stc) fails at level 4; Theorem E (agreement up to 3) stands. 'Lemma Q' is false.
- The prism is not a level-4 obstruction for strength; the list of minimal graphs with s >= 4 is not {C5 + K2, C7, prism, W5}. C5 + K2 has s = 4 (Theorem B). W5 and C7 are open (no decomposition found in the same class for W5).
- Stars and triangles are not the only efficient blocks: there is a cost-3 block on the prism (9 edges) that beats 4.
To do: simplify the identity by the symmetries of T_P to a hand-checkable normal form; find what graph parameter it suggests.

## THEOREM F' (round 179): prism + one edge also has s = 3
Graph H10 on vertices 0..5 with edges 01, 03, 04, 05, 12, 14, 15, 23, 25, 34 (10 edges; contains the prism, no W5; stc = 4, nu = 3). Then s(R_H10) = 3:
 a T = (a (u0 + u3) + u3u4) (a (x04 + x23 + x25 + x34) + u1x23 + u3x03 + u4x04 + u4x25)
     + (a (u1 + u2 + u4) + u1u4) (a (x12 + x14 + x25) + u1x12 + u3x23 + u5x25)
     + (a (u0 + u1 + u5) + u1u5) (a (x01 + x05 + x15 + x23 + x25) + u1x01 + u1x23 + u4x25 + u5x05),
verified by multiplying out with a second multiplication routine on variable names (r178.py; r178_prism1_decomp.json). Lower bound nu = 3. The vertex forms here are not vertex identifications (u1 + u2 + u4, u0 + u1 + u5): the mechanism is linear, not a graph fold.
By monotonicity every subgraph of H10 has s <= 3 (the prism is one).

## THEOREM F'' (round 180): an 11-edge graph with s = 3 < stc = 4
Graph h11a on vertices 0..5 with edges 02, 03, 04, 05, 12, 13, 14, 15, 23, 25, 34 (octahedron minus the edge 35; contains H10 and the prism; no W5). s(R_h11a) = 3:
 a T = (a (u0 + u4) + u3u4) (a (x03 + x14 + x15 + x34) + u2x14 + u3x03 + u3x15 + u4x04)
     + (a (u1 + u2 + u3) + u2u3) (a (x12 + x13 + x15 + x23) + u2x12 + u3x13 + u4x14 + u5x15)
     + (a (u0 + u2 + u5) + u2u5) (a (x02 + x05 + x14 + x15 + x25) + u2x02 + u2x14 + u3x15 + u5x05),
verified by the independent multiplication in r178.py (two different killers gave hits). Lower bound nu = 3.
Containment (brute force over vertex permutations): prism < H10 < h11a < octahedron; H10 < h11b; h11b is not inside the octahedron; W5 is inside none of them.
Shape seen in all three identities (prism, H10, h11a): each pair is (a l + u_p u_q)(a y + B) with l a sum of 2 or 3 vertex variables and y a sum of edge variables, i.e. three 'generalised triangle blocks' whose products A_i B_i cancel only in the sum. Note a (u_p + u_q) + u_p u_q = (a + u_p)(a + u_q).
Status on 6 vertices (stc = 4, no W5): prism 3, H10 3, h11a 3, h11b open (351 of 670 candidates, no hit), octahedron open (523 of 670, no hit).

## Condition N and the (3,3) shape at level 4 (rounds 182, 183)
Shape G33: a T_G = sum_{i=1..3} (a l_i + A_i)(a y_i + B_i) with l_1, l_2, l_3 in U independent (spanning K_U), y_i in X, A_i of x-degree 0, B_i of x-degree 1. All known 3-pair identities for graphs with stc = 4 (Theorems F, F', F'') have this shape.
Structure (from Theorem S): modulo K_U the tensor is sum_k yhat_k beta_k on the 3-dim quotient W, beta_k the coordinate bivectors, yhat_k the column forms; A_i lifts the bivector matched with l_i.
Condition N (necessary for shape G33 on 6 vertices; hand derivation): in a basis (l1,l2,l3,w1,w2,w3) of U write u_v = alpha_v . l + gamma_v . w. Reducing sum A_i B_i = 0 modulo K_U gives an element of L3(W) = F2 for each edge, and one needs an invertible 3x3 matrix g and m in F2^3 with
   alpha_v^T g gamma_w + alpha_w^T g gamma_v = m . (gamma_v x gamma_w) for all edges vw,   and the vectors gamma_v x gamma_w span F2^3.
Exhaustive over the 1395 three-dim subspaces of F2^6 (r182.py): number satisfying N: prism 768, H10 377, h11a 228, octahedron 135, C6 915; W5 0; h11b 0; K33 0.
PROPOSITION N1 (proved: hand derivation + linear algebra): W5, h11b and K_{3,3} have no 3-pair decomposition of shape G33.
Constructive use (r183.py): for each N-subspace and each invertible solution g, fix the forms L = (recombination of l by g, g^T, g^-1, g^-T) and yhat and let SAT choose the quadrics (not required to be graded): prism: 174 of the first 321 N-subspaces decompose; h11a: 48 of 228; octahedron: 0 of 135 (177 instances, all solutions g, all UNSAT).
PROPOSITION N2 (computer-assisted, 177 UNSAT instances): the octahedron has no 3-pair decomposition of shape G33.
What is NOT excluded for W5, h11b, octahedron, C7: 3-pair decompositions with a pair of two U-forms or two X-forms, K_U of dimension other than 3, non-graded quadrics with other matchings, or non-split forms. So s = 4 is not proved for them; by Conjecture P / PP the remaining shapes are few, and the variable-form probes cover part of them.

## Lemma UU (round 185, hand proof): what one graded pair of two vertex-type forms can do
Setting: a graded pair with l, m in U: (a l + A)(a m + B), A = sum_e x_e a_e, B = sum_e x_e b_e with a_e, b_e in U. Its contribution to (L) is sum_e x_e (l ^ b_e + m ^ a_e) and its product is A B = sum_{e<f} x_e x_f (a_e ^ b_f + a_f ^ b_e).
Lemma UU. A B = 0 iff a_e ^ b_f = a_f ^ b_e for all e != f. In that case one of:
 (plane type) all a_e and b_e lie in one 2-dim subspace P of U, and the 2x2 determinants det(a_e, b_f) are symmetric in (e, f); the pair then contributes only bivectors in <l, m> ^ P;
 (slice type) a_e ^ b_e = 0 for every e, and then, apart from edges whose vectors are all parallel to one vector, (a_e, b_e) = (alpha c_e, beta c_e) with the SAME (alpha, beta) for all e: the contribution is (beta l + alpha m) ^ sum_e x_e c_e, a single slice by the form beta l + alpha m.
Proof. The product formula is immediate. If some e has a_e ^ b_e != 0, put P = <a_e, b_e>; for any f, a_e ^ b_f = b_e ^ a_f; if this bivector is nonzero both sides span the same plane, which contains a_e and b_e, so a_f, b_f in P; if it is zero then b_f is a multiple of a_e and a_f of b_e; either way a_f, b_f in P. Otherwise a_e = alpha_e c_e, b_e = beta_e c_e and the condition reads (alpha_e beta_f + alpha_f beta_e) c_e ^ c_f = 0, so for independent c_e, c_f the nonzero pairs (alpha, beta) agree over F2. QED.
Consequences for vertex variables l = u_v, m = u_w: a UU pair is never 'two stars for the price of one'. Edges v-p (b = u_p, a = 0) and w-q (a = u_q, b = 0) violate the condition unless p = q; the triangle v, w, p cannot be a UU pair either (consistent with the 7 barren killers of K3 inside U). A UU pair of vertex variables covers a star at one of them, or the two edges v-p, w-p (a star at p), nothing better. Gains can only come from non-variable forms or from pairs that mix a vertex form with an edge form (triangle blocks and their generalisations, shape G33).

## Level 4 status table (round 186)
Machine check of Lemma UU (r186.py, U of dim 4): 2 edges exhaustive (65536 configurations, 3376 solutions, all plane type); 3 edges with a_e ^ b_e = 0 and rank >= 3 exhaustive (7560 solutions, all slice type); 400000 random configurations with 3 or 4 edges (335 solutions: 245 plane, 90 slice). No exception.

 graph           n   nu  vc  stc   s          status
 C5 + K2        13   3   4   4     4          Theorem B (computer-assisted)
 prism          15   3   4   4     3          Theorem F (explicit identity, two independent checks)
 H10            16   3   4   4     3          Theorem F'
 h11a           17   3   4   4     3          Theorem F''
 h11b           17   3   4   4     4?         G33 excluded by Condition N (proof); adapted-basis probe 670 killers x 15 pairings UNSAT
 octahedron     18   3   4   4     4?         G33 excluded (177 instances); adapted-basis probe 670 x 15 UNSAT
 W5             16   3   4   4     4?         G33 excluded by Condition N (proof); variable forms 682 sets x 15 UNSAT (15 unknown); adapted bases 2098 killers x 15 UNSAT (16 unknown); random bases about 730 killers UNSAT
 C7             14   3   4   4     4?         variable forms 679 sets x 15 UNSAT; adapted bases 476 killers x 15 UNSAT (d in 2..4, no vertex variable)
 K_{3,3}        15   3   3   3     3          bipartite
'4?' means: no 3-pair decomposition found, shape G33 excluded, other graded pure patterns (P2 to P6 of NOTES 6ge) only sampled, non-pure and non-graded decompositions not excluded.
Corrected level-4 picture: Theorem E (s = stc up to 3) stands; at level 4 the graphs prism, H10, h11a have s = 3 < stc = 4 through three coupled generalised triangle blocks (shape G33), governed by Condition N.

## Completeness of the G33 exclusions (round 188)
Convention check (r188.py): on 120 prism subspaces K_U that carry a decomposition, all 168 matchings h in GL3(F2) (forms L = h . (l1,l2,l3), paired with the column forms yhat_1..3, quadrics free) were scanned: 20160 instances, 232 SAT. Every SAT matching is h = g^{-1} for a solution (g, m) of Condition N: 232 of 232; none outside the prescribed set. (Together with round 187: on 24 prism subspaces where N fails, none of the 168 matchings is SAT.)
So, empirically on the prism, a matching works only if it is the inverse of a solution of N, also when the quadrics are not required to be graded. With this, Proposition N2 reads:
 PROPOSITION N2. The octahedron has no decomposition a T = sum_{k=1..3} (a L_k + A_k)(a y_k + B_k) with L_1, L_2, L_3 a basis of a 3-dim K_U in U and y_k in X, for graded quadrics; all 135 subspaces satisfying N were tried with every solution g in the conventions g, g^T, g^{-1}, g^{-T} (177 instances UNSAT); the other 1260 subspaces fail N.
Why other bases of K_X add nothing: for a 3-dim K_U with forced x-part of dimension 3 the y_k must span the column space; a change of basis of that space together with the dual change of the coordinate bivectors is absorbed into the matching g.
Proposition N1 (W5, h11b, K33: no subspace satisfies N) needs no SAT.

## PROPOSITION N3 (computer-assisted, rounds 189 to 191)
C7 has no 3-pair decomposition a T = sum_k (a L_k + A_k)(a y_k + B_k) with L_1, L_2, L_3 in U independent and y_k in X
(quadrics A_k, B_k arbitrary, not required graded).
Proof by exhaustion: K_U = span(L_k), Y = span(y_k) must contain the forced x-part of K_U (rank r <= 3). By the gauge
(P, Q) -> (M P, M^{-T} Q) the basis of Y can be fixed and the 168 matchings on the U side cover everything.
 r = 3: 917 subspaces K_U (56 without, 861 with a vertex variable), Y forced: 154,056 instances UNSAT.
 r < 3: 112 subspaces, 7812 pairs (K_U, Y), 593 up to the dihedral group: 99,624 instances UNSAT.
Total 253,680 instances, no unknowns. Trust: own solver cdcl4, no proof logs; the r = 3 path has a prism positive control,
the r < 3 path has none yet.
Level-4 table, C7: "4?"; shape G33 fully excluded.
AUDIT (round 191): Condition N assumes forced rank r = 3. Propositions N1 and N2 therefore exclude G33 for W5, h11b, K33,
octahedron only when the forced x-part has rank 3. The r < 3 case is OPEN for them (prism: 85,344 pairs (K_U, Y); W5: 251,600).

## Lemma Y (round 192, hand proof, graded quadrics)
In a graded decomposition of shape G33 the linear form n = sum_e n_e x_e, n_e = sum_k Abar_k ^ (coefficient of L_k in the l-w part
of q_e) in Lambda^3 W = F2, lies in Y = span(y_k). For forced rank 3 this is Condition N (code reproduces 768 / 0 / 135 for prism /
W5 / octahedron). For forced rank 2 it determines Y = F + <n> whenever n is outside F.
Fact (verified by independent multiplication, r193.py): the prism has G33 decompositions with forced rank 2 (1006 of 19000 instances SAT;
one decoded and checked, K_U = <u0, u1, u3+u5>).
PROPOSITION N2' (computer-assisted): the octahedron has no graded decomposition of shape G33: rank 3 by N2 (177 instances), rank 2 by
Lemma Y plus 7560 UNSAT instances; rank 1 does not occur.
W5: rank 3 excluded (N1), rank 2 excluded (22,440 instances with Y = F + <n>, plus 61,200 instances for the 240 pairs with n in F, all UNSAT).
Rank 1 (5 subspaces <u_hub, u_i, u_j>, one orbit under rim rotations): 42,840 instances UNSAT (round 195).
PROPOSITION N1' : W5 has no graded decomposition of shape G33 (rank 3: proof via Condition N; ranks 2 and 1: Lemma Y plus 126,480 UNSAT instances, own solver, no proof logs).
h11b: rank 3 excluded (N1), rank 2 excluded (14112 UNSAT instances, round 198); rank 1 (2 K_U, one orbit; <u0,u1,u2>): 85,848 instances UNSAT (round 201).
PROPOSITION N1'' : h11b has no graded decomposition of shape G33. K33: rank < 3 not started (s = 3 known anyway).
h11a: 24 of 84 rank-2 K_U carry decompositions (96 SAT of 14064).

## THEOREM F-bis (round 196, explicit identity, verified in original variables by r196.py)
The prism has a 3-pair decomposition with K_U = <u0, u4, u2+u5> (forced rank 2), a second mechanism besides Condition N:
 (a(u2+u5) + u1u2)(a x12 + x03u1 + x14u1 + x25u2 + x03u3 + x02u4 + x02u5)
 + (a(u0+u2+u5) + u1u2+u1u4+u3u4+u1u5+u3u5)(a x35 + x03u1 + x34u3 + x35u3 + x03u3 + x02u4 + x45u4 + u3u4 + x02u5 + x45u5)
 + (a(u0+u2+u4+u5) + u1u2+u1u4+u1u5)(a(x01+x35+x03+x14) + x01u1 + x03u1 + x02u2 + x34u3 + x35u3 + x02u4 + x45u4 + u3u4 + x02u5 + x45u5) = a T_prism.
Complete scan (round 197): 138 of the 162 rank-2 subspaces K_U of the prism carry such decompositions (1314 SAT of 26928 instances; 15 of 18 orbits).
The 3 orbits without: <u0,u1,u3>, <u0,u1,u3+u4>, <u0,u1,u3+u4+u5>. W5: 0 of 135. Octahedron: 0 of 45.

## Lemma XX (round 201, hand proof, graded, single XX pair)
If a graded decomposition contains exactly one pair of two X-forms (a y + A)(a y' + B), then A, B lie in Lambda^2 U and A B = 0, and up
to swapping either A = l m and B = l c + m d, or A has rank 4 on a 4-dim space L4 and B lies in Lambda^2(L4) with A ^ B = 0.
(The x-degree grading of (S) separates XX, UX and UU pairs.)

## Grading Lemma (round 202, hand proof)
In a graded pure decomposition of a tensor of bidegree (1, 2), the equation (S) splits by x-degree into independent equations for the
XX pairs (degree 0), the UX pairs (degree 1) and the UU pairs (degree 2). Hence the decomposition is a sum of independent groups, and a
pair whose type occurs once is standalone (A B = 0): UX standalone has A = p q and B = sum_e x_e b_e with b_e in <p, q>;
UU standalone is slice or plane type (Lemma UU); XX standalone is of type (i) or (ii) (Lemma XX).
Pattern table for 3 pairs: see NOTES 6gw. Only UX UX UX (G33) is excluded so far for W5, octahedron, h11b, C7.

## Slice Lemma (corrected in round 204, hand proof)
If stc(G) = 4, no 3-pair decomposition of a T_G contains a TRUE slice (a u_v) B or (a x_e) A (one form, a vertex or edge variable, and
zero partner quadric): the substitution u_v = 0 or x_e = 0 kills the pair, leaving 2 pairs for G - v or G - e, so stc <= 2 there by
Theorem E and stc(G) <= 3. The round-203 version (any single-form pair) is WITHDRAWN: (a l + A)(B) keeps the product A B in (S).
## Degenerate Y (round 204)
The G33 exclusions N1', N1'', N2' now include dependent y_k (single-form pairs with free quadric): W5 1080, h11b 336 instances UNSAT;
octahedron none needed. N3 (C7): Y = F case 18,816 UNSAT; rank 1 with dim Y = 2: 10,584 UNSAT (round 205). N3 is complete for all cells (r, dim Y): 283,080 instances in total.
Audit table of all cells: NOTES 6gz. Open outside G33: dependent L_k (dim K_U <= 2).
## Lemma Y2 (round 203, statement; graded): necessary conditions for two coupled UX pairs, see NOTES 6gx. Not yet tested.

## U-degenerate cell (round 206)
Three UX-type pairs with dependent L_k (dim K_U <= 2): impossible for the octahedron and h11b by linear algebra (every K_U of dim <= 2
has forced rank >= 4 > dim Y); for W5 (5 subspaces <u_hub, u_i>) and C7 (14 subspaces <u_i, u_j>) excluded by 5040 and 14112 UNSAT
instances (free quadrics, all bases). With the audit table (NOTES 6gz, 6ha) the 'generalised G33' pattern is closed for all four graphs.

## Pattern UU + UX + UX on C7 (round 207, in progress)
Scanner r207.py with a positive control (K3 + K3 + P3: 1 of 3360 arrangements SAT). C7: 239 orbit representatives of rank-2 K_U of
dim 4; 24 scanned exhaustively (80,640 instances UNSAT).
Round 208: Lemma Y pruning (validated on the control: 16 of 3360 pass, including the SAT one): 49,568 of 803,040 arrangements pass, all UNSAT.
C7 has no graded UU + UX + UX decomposition with independent forms and forced rank 2. Round 209: rank 1: 73,696 arrangements with Y forced by Lemma Y, all UNSAT; 13,664 arrangements with free Y not scanned. Rank 0 (vertex covers) and degenerate versions open.

## LEMMA ADD (round 212, hand proof)
Let T = T1 + T2 on disjoint variable sets V1, V2. If a T = sum_{k<=t} (a f_k + A_k)(a g_k + B_k) and every quadric A_k, B_k is a
polynomial in the variables of one component (forms arbitrary), then t >= s(T1) + s(T2). Proof: NOTES 6hg ((S) splits by bidegree;
crossed pairs satisfy a tensor identity in E2 (x) E1; a gauge turns them into slices living on one component; project).
Consequence: any failure of additivity of strength over disjoint unions must use quadrics that mix the components.

## LEMMA ADD2 (round 213, hand proof)
Symplectic formulation: a decomposition with t pairs is (phi, Psi) in H (x) V, H (x) E^(2), H = F2^{2t} symplectic, with
(L) C = b~(phi, Psi), (S) the quadratic expression of Psi vanishes; only the symplectic form matters (squares vanish).
LEMMA ADD2. Let T = T1 + T2 on disjoint variables. If a T = sum of t pairs and no quadric contains a mixed monomial v1 v2,
then t >= s(T1) + s(T2). Proof (NOTES 6hh): the supports satisfy W1 perp W2, F2 perp W1, F1 perp W2; T1 is realised in the symplectic
envelope of W1 (dimension dim W1 + r1) and T2 in the symplectic quotient of W1^perp (dimension 2t - dim W1 - r1).
Consequence: non-additivity of strength over disjoint unions, if it exists, needs mixed monomials in the quadrics.
Round 214: Lemma ADD2 re-verified step by step, no gap. Probe for non-additivity with mixed monomials: C5 + K3, 3 pairs,
variable forms, free quadrics: 8400 instances UNSAT.

## Double-duty mechanism (round 215, hand analysis; candidate for non-additivity, no gain found)
r crossed pairs (a f_k + P_k)(a g_k + Q_k) with Q_k on component 1 and P_k on component 2 serve both components; their (S) defect
Omega = sum Q_k (x) P_k can be cancelled by r' formless pairs of MIXED quadrics when Omega has rank r' in a mixed flattening.
Gain over additivity iff s(T1) + s(T2) > r + r'. Proved: no gain for r' = 1. Open in general (NOTES 6hj).
Round 216: on 2 C5 with star decompositions the defect tensor has mixed flattening ranks >= 8 and >= 6 (need <= 2 for a gain):
the mechanism does not come close there. Additivity with mixed monomials remains open; 2 C5 in {5, 6} open.
Round 217: direct test on 2 C5, 5 pairs, cover-variable forms, free quadrics: 0 SAT, 15 UNSAT (one two-form pair), 60 unknown at 11 s.
Round 218: 2 C5 test: 24 of 75 placements UNSAT (all with at most one formless pair that were run), 0 SAT; 5 symmetry classes with two formless pairs undecided.
Round 219: 2 C5, 5 pairs, cover-variable forms, 4-graded quadrics (7 formless types): 4470 instances UNSAT (6-pair sanity: 4105 SAT). Free-quadric version: 24 UNSAT, 51 undecided, 0 SAT.
Round 220: graded 2 C5 test widened (edge-variable forms, 7 and 8 forms): 28,575 more instances UNSAT; see STATUS section 13.

## FLATTENING CONJECTURE (round 221) : the special case of additivity isolated by the double-duty mechanism
For Omega in X1 (x) U1 (x) X2 (x) U2 over F2 with Omega = sum_{k<=r} Q_k (x) P_k (rank r in (X1U1|X2U2)) and
Omega = sum_{j<=r'} M_j M_j' + sum_{i<=r''} N_i N_i' (M_j in X1 (x) U2, M_j' in U1 (x) X2, N_i in X1 (x) X2, N_i' in U1 (x) U2):
s(sum f_k Q_k) + s(sum g_k P_k) <= r + r' + r'' for all forms f_k in U1, g_k in U2.
Proved: r' + r'' = 1; r = 2. The 'tight family' of 6hp is not tight (round 222): there Q-space lies in a 2-generated ideal, so the strengths are <= 2.
Sharper sufficient form FC': min(r, sigma(Q)) + min(r, sigma(P)) <= r + r' + r'', sigma = cover number of a matrix space. Open in general.
Round 223: FC' tested on 595,000 random tensors over F2 (supports up to 4, two or three mixed products): no violation, minimum slack 0 (diagonal type).

## Hand proof programme for sigma_gr(C5) = 3 (round 224)
Case list for 2 pairs with pure forms and graded quadrics: (a) UX + XX; (b) UX + UX or UU + XX; (c) three forms; (d) three or four
U-forms. Case (a) proved impossible by hand (NOTES 6hs): the star at the U-form forces the block plane <p, q> to contain two
non-adjacent neighbours, but its bivector must be an edge bivector.
Round 225: Lemma K2 (the only 2-dim K_U of forced rank <= 1 are <u_a, u_b>, a, b non-adjacent) and case (c) (three forms) proved by hand
(NOTES 6ht). Open: (b) four forms of type (2,2); (d) three or four U-forms.
Round 226: classification of 2-dim K_U of C5 (forced rank 1: 5; rank 2: 55 in 8 types). Hand proof of sigma_gr(C5) = 3 stopped after cases (a), (c): cases (b), (d) need about 18+ second-order sub-cases.

## Round 227: FC' is FALSE; FC survives
Identity in E: (sum x_i w_i)(sum u_j y_j) + (sum x_i y_i)(sum u_j w_j) = sum_{i<j} (x_i u_j + x_j u_i)(y_i w_j + y_j w_i).
For 3 indices: component rank r = 3 with two mixed products, cover numbers 3 and 3: the cover-number form FC' fails (6 > 5).
The cubics involved are images of det_3 (3 x 3 determinant cubic, 9 variables), and s(det_3) <= 2 (found by solver: forms (v1, -), (v2, v3)),
so the strength form FC holds there: 2 + 2 <= 5. For 4 or more indices the family cannot gain. FC open in general.

## PROPOSITION det_3 (round 228, verified by multiplication)
a det_3 = (a v1 + x1u1)(x3u2 + x2u3) + (a v2 + x2u1 + x1u2)(a v3 + x3u1 + x1u3); s(det_3) = 2 < slice rank 3.
det_3 + det_3' (18 variables): a verified 5-pair double-duty decomposition exists next to the separated 4-pair one; no 3-pair
decomposition with variable forms (45 instances UNSAT). Two mixed products never gain in the full-overlap square case (sketch).
Round 229: det_3 has exactly 14 killers of dim 3 (types i to iv). det_3 + det_3': no 3-pair decomposition on split killers of types (i), (ii), (iii), over ALL 13888 arrangements (6 orbits each, 36 instances UNSAT, positive control passed). Point-type and non-split killers open.

## THEOREM ADD-det (round 230, computer-assisted): s(det_3 + det_3') = 4
Lemma SPLIT (hand): a killer K of T1 + T2 on disjoint variables is, modulo its parts in V1 and V2, the graph of an isomorphism
between c-dim subspaces on which the reduced cubics agree; if they are nonzero then c >= 3 and lambda(T_i) <= dim(K cap V_i) + c - 2.
For det_3 + det_3': every killer of dim <= 6 is K1 + K2 with K_i among the 14 three-dim killers of det_3 (det_3 modulo any form has
8 essential variables). All 14 x 14 pairs x 13888 arrangements (642 instances after symmetry) are UNSAT for 3 pairs with free quadrics.
Round 231: Lemma SPLIT and the symmetry coverage re-checked (orbits 1, 3, 3, 7). C5 + K3 is not feasible by the exact method (more than 10^9 instances).

## THEOREM ADD-det-K2 (round 232, computer-assisted): s(det_3 + xuv) = 3
A 2-pair decomposition needs a 4-dim killer, which by Lemma SPLIT is K1 + <f> (14 x 7 choices); all 28 arrangements of each are
UNSAT with free quadrics (2744 instances). So the free form slot in the optimal decomposition of det_3 cannot absorb a disjoint monomial.
General statement s(T + xuv) = s(T) + 1: open (normal form in NOTES 6ia).
Round 233: det_3: on its 14 minimal killers a 2-pair decomposition needs a single-form pair with FREE quadric (392 UNSAT with a true slice, 392 SAT with a free quadric); with four independent forms strict decompositions exist (18,228 of 157,780 arrangements on the 5635 killers of dim 4).

## CORRECTION (round 234)
The remark 's(T1 + T2) >= ceil((lambda1 + lambda2)/2)' is WITHDRAWN: lambda is not additive for cubics over F2 in the square-free algebra,
because T(x) + T(y) lies in the ideal of the diagonal forms x_i + y_i. Correct: s(T1 + T2) >= ceil(lambda(T1 + T2)/2), with
lambda(T1 + T2) controlled by Lemma SPLIT. Theorems ADD-det and ADD-det-K2 are unaffected (they use Lemma SPLIT case by case).
New untested region for non-additivity: decompositions on diagonal (non-split) killers. First test on 2 C5: the 945 matchings of the
ten diagonal forms into 5 pairs are UNSAT (control with ten slices SAT); the other arrangements are open.

## PROPOSITION DIAG (round 235)
For T + T' (two copies on disjoint variables) a decomposition whose forms are a basis of the diagonal space <x_i + x'_i> with all
forms in two-form pairs forces sum_{i<j} B_ij dT_i dT_j = 0 for a nondegenerate alternating B. For T_C5 the solutions B have rank <= 4,
so 2 C5 has no 5-pair decomposition on a full diagonal killer. Identity: a (xuv + x'u'v') = (a(x+x') + x'v)(a(u+u') + uv) + (a(v+v'))(x'u').
Mixed killer shapes (part split, part diagonal) remain open: shape (2,2,3) tested: 105 UNSAT, 103 unknown, 0 SAT.
Round 236: mixed diagonal shape (2,2,3) for 2 C5, (X,U)-graded scan: 4992 instances UNSAT (half of the placements); zeroth-order linear method gives nothing for mixed shapes.
Round 237: shape (2,2,3) graded scan complete (9176 instances UNSAT). ADDITIVITY.md is the consolidated statement of this line.
Round 238 CORRECTION: proven range for s(2 C5) is [4, 6] (Theorem M gives 4); the value 5 is a conjectural alternative, not a bound.
Round 239: no route to a proof of s(2 C5) >= 5 with present tools (Theorem M is exactly additive; exhaustive proof needs more than 10^11 instances at killer dimension 7).
Round 241: s(det_3 + det_3') = 4, s(det_3 + xuv) = 3 and the true-slice result re-verified: independent encoder + RUP checker; all 3778 instances are refuted by unit propagation alone.
Round 242: Theorem A (s(C5) = 3) re-verified: 23,352 instances with checked RUP proofs (independent encoder and checker).
Round 243: Theorem B cannot be replayed from scratch (10^8+ instances); it remains solver-trusted. 19 hard instances of its 4-dim case verified with checked proofs.

Round 244: LEMMA FO (first-order test, hand). With it s(det_3 + det_3') = 4 and s(det_3 + xuv) = 3 are SOLVER-FREE: for all 196 resp. 98 killers the pairwise products of the forced quadrics are linearly independent mod (K), so no admissible pairing matrix exists (r244.py, F2 linear algebra only).

Round 245: LEMMA FO2 (one free quadric, hand). First-order tests exclude 25 of 30 dim-3 and 5500 of 7291 dim-4 killers of C5; survivors are the vertex covers and killers with two pure vertex forms. Theorem A remains computer-assisted (RUP-verified), not solver-free.

Round 246: second-order test (K-degree grading). The 5 vertex cover killers of C5 are excluded: 640 linear systems, none solvable; control det_3 passes. So C5 has no 2-pair decomposition on a 3-dim killer, solver-free. Dim-4 killers: 1791 still need the second-order test.

Round 247: second-order test on dim-4 killers of C5: 1706 of the 1791 first-order survivors excluded, 85 remain (all contain three independent pure vertex forms). Theorem A is solver-free on 7236 of 7321 killers; the 85 keep RUP-verified status.

Round 248: third-order test excludes none of the 85 remaining dim-4 killers of C5 (all of type vertex cover + one form; forced quadric of the extra form vanishes). Solver-free proof of Theorem A parked: 7236 of 7321 killers by linear algebra, 85 by SAT with checked RUP proofs.

Round 249: LEMMA FO-SPLIT (hand): on a split killer K1 + K2 of dim 2t with independent forced quadrics on both sides, every first-order solution pi is block diagonal; so m_1, m_2 are even and each T_i passes first order on K_i. Degenerate case: mixed entries free exactly against vanishing forced quadrics (d1 m2 + m1 d2 - d1 d2). Checked numerically on C5 killers (r249.py).

Round 250: LEMMA SO-SPLIT (hand): with block diagonal pi on a split killer, each part passes first AND second order on its own killer. PROPOSITION: 2 C5 has no 4-pair decomposition on a split (4,4) killer with independent forced quadrics on both sides (all 851 first-order-passing independent killers of C5 fail second order).

Round 251: C5 has 384,851 killers of dim 5. Rank condition for degenerate split killers: corank(pi_N1) + corank(pi_N2) <= d_1 + d_2 (hand). Split (3,5) killers of 2 C5 at 4 pairs: excluded at first order unless the 5-side is one of 1081 killers with >= 3 vanishing forced quadrics.

Round 252: split (4,4) killers of 2 C5 at 4 pairs: after the first-order rank condition and SO-SPLIT, 2,538,480 of 53,158,681 ordered pairs remain (one or both sides dependent). Hand: with h(K1) nondegenerate the other side contributes formless pairs with quadrics in span(C(1)) modulo (K1); second order survives in relaxed form only.

Round 253: remark (hand): any T with form pairs on a killer plus equally many formless pairs decomposes trivially, so one-sided restriction tests are vacuous for mixed split killers; the relaxed second-order test of round 252 excludes nothing. Line stopped.

Round 254: all dim-6 killers of 2 C5 are split (3,3) (C5 modulo one form has >= 7 essential variables). 4 pairs on a 6-dim killer with radical 2: excluded at first order except for the 25 (vertex cover, vertex cover) pairs (unique U). Radical 0 (one formless pair) open.

Round 255: PROPOSITION: 2 C5 has no 4-pair decomposition with a 6-dim killer and 2-dim radical. Proof: first order leaves only (cover, cover) with unique U = <c_r, e_r> and block diagonal pi (r254, r255); hand decoupling reduces the side-1 component of second order to the round-246 system, which is unsolvable. Hand step not yet machine-checked jointly.

Round 258: LEMMA ANN (hand): P = R_1 R_2 implies R_i P = 0. PROPOSITION: no 4-pair decomposition of 2 C5 has a 6-dim killer (radical 0: exhaustive annihilator test over 15 rep pairs x 13888 pi, no factorization; radical 2: round 255). Solver-free; the round-255 hand decoupling is not machine-checked.

Round 259: dim-7 killers of 2 C5: shapes split (3,4)/(4,3), NS1 (3,3,1), NS3 (2,2,3) (exists: 5 two-dim subspaces leave a cubic in 3 variables). Split (3,4) at 4 pairs, first order, by hand (bidegree analysis, checked on 36 sampled pairs): survivors are (vertex cover, one of the 1791 FO-passing dim-4 killers) and (any dim-3 killer, one of the 5 four-vertex killers): 9080 of 218,730 pairs.

Round 260: the hand decoupling of round 255 is machine-checked (200 exact random trials; 256 shear patterns for the (2,2) constraint): 'no 4-pair decomposition of 2 C5 on a 6-dim killer' stands without caveat. Dim-7 split: (cover, independent FO-passing dim-4 killer) excluded at second order (5 x 851); 4825 pairs left, all with a 4-side containing a killer hyperplane. Remark: vanishing forced quadric <=> killer hyperplane.

Round 261 (hand): for K = K' + <g> with K' a killer: specialization g -> 0 and gauge moves give nothing beyond the K-graded tests. LEMMA HYP: modulo (K'), Q_g = g l and Q_j = C'_j + g n_j (C' forced quadrics on K'), with the same n_j in Q_g^(1) = sum f_j n_j; (S) modulo (K') is linear in (n_j, l). A joint first-order test relative to the killer hyperplane.

Round 262 (hand): Lemma HYP is implied by the K-graded second-order test ((K)^2 inside (K')), so it excludes nothing that second order does not; the 85 residual killers of C5 pass it. Linear graded methods have reached their limit on killers containing a killer hyperplane.

Round 266: fast joint second-order test (symmetric linear-syzygy form, 1 ms per arrangement). PROPOSITION: no 4-pair decomposition of 2 C5 on a split 7-dim killer (non-cover 3-dim killer) + (four-vertex killer): all 86,016 first-order admissible arrangements fail at joint second order. Solver-free.

Round 268: PROPOSITION: no 4-pair decomposition of 2 C5 on a split 7-dim killer. Cover x 940 dependent dim-4 killers: 178,400 admissible arrangements, all fail the joint second-order test. First-order exclusion of the other pairs: hand proof of round 259 (re-read, no gap) + 36 sampled pairs.

Round 271: PROPOSITION: no 4-pair decomposition of 2 C5 on a non-split 7-dim killer of shape (3,3,1): exhaustive first-order test (sat/fo7.c, validated) over all 241,935 killers up to symmetry, zero admissible arrangements. Solver-free.

Round 272: THEOREM: 2 C5 has no 4-pair decomposition whose forms span a space of dim <= 7 (dim 6: rounds 254-260; dim 7 split: round 268; (3,3,1): round 271; (2,2,3): 168 killers up to symmetry, all excluded at first order; note all of GL(3,2) preserves xuv modulo squares). So s(2 C5) = 4 would need 8 independent forms.

Round 277: PROPOSITION: no 4-pair decomposition of 2 C5 on a split (4,4) killer. First order computed for all 344,035 rep pairs; joint second order on 45.2 million arrangement classes leaves 409 classes = 1,196 arrangements (9 killers: cover {0,2,3} + edge-type form, and the four-vertex killer); those are UNSAT by exact SAT (own solver, not proof-checked).

Round 278: PROPOSITION: no 4-pair decomposition of 2 C5 on a split (3,5)/(5,3) killer: 199,135 rep pairs computed directly, 635 with rank-8 first-order solutions, 7.2 million arrangement classes all fail joint second order. Solver-free. Hence no 4-pair decomposition of 2 C5 on any SPLIT killer (dim 8 (4,4) modulo 1,196 SAT instances).

Round 281: PROPOSITION: no 4-pair decomposition of 2 C5 on a non-split killer of shape (3,4,1)/(4,3,1): exhaustive first order (33.2 million killers), symmetry reduction of the 42,867 survivors to 4,210 (invariance verified on 20 samples), joint second order on 41.9 million arrangement classes, all fail. Solver-free.

Round 283: PROPOSITION: no 4-pair decomposition of 2 C5 on a non-split killer of shape (3,3,2): 105.8 million killers at first order (round 282), 750 survivors, 1.15 million arrangement classes all fail second order. Solver-free. Enumeration: exactly 4,285 three-dim subspaces leave a nonzero cubic with 3 essential variables (none with 4).

Round 284: shapes (2,3,3) (80,304 killers) and (2,2,4) (1,291,584 killers) excluded at first order (no rank-8 kernel element). With rounds 254-283 every killer shape of dim 6, 7, 8 is excluded: THEOREM (computer-assisted, PENDING AUDIT): s(2 C5) >= 5, so s(2 C5) in {5, 6}. Audit list in NOTES 6ka.

Round 290: AUDIT COMPLETE (rounds 285-290). THEOREM (computer-assisted): s(2 C5) >= 5, hence s(2 C5) in {5, 6}. Proof inventory in NOTES 6ke. Killer counts confirmed by an independent dual algorithm (sat/iso.c): 30, 7291, 384851 for dim 3, 4, 5. Not proved: s(2 C5) = 6.
