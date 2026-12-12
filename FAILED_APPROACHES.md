# Failed and superseded approaches

| Permanent record | Approach | Outcome and evidence |
|---|---|---|
| F001 | General ambient support bounded by strength | REFUTED by the strength-one family in R020. |
| F002 | Detect every nonzero degree-six ideal quotient using a six-dimensional linear quotient | REFUTED by the example in R021, subject to independent audit of the cited quotient-map equivalence. |
| F003 | Double-exponential rank-gap filtering | Reported SUPERSEDED by R008 in the consolidation. Coverage remains provisional while R008 awaits audit. The older route remains a historical record. |
| F004 | Lower \(t^4\) to \(t^3\) with the proposed projection | Blocked by an unproved projection lemma. |
| F005 | Explicit superlinear lower bounds through the attempted rank methods | Set aside. The consolidation cites rank-method and algebraic natural-proof obstacles. Exact limitations await the original notes. |
| F006 | Exact \(d(1)\) and a deficit-based classification | Set aside in the consolidation. Both items remain unresolved. |
| F007 | Solver-free proof of R023 by the graded second-order pipeline | Weak: killers of \(C_5+K_2\) contain a whole monomial and at least 567,504 arrangements pass second order (NOTES §6ki). Parked. |
| F008 | First-order annihilator test for 5 products, 6-dimensional killers, radical 2 | Only partly decisive: 30 to 90 percent of sampled cases undecided because the annihilator in the quotient ring is large (NOTES §6ko). |
| F009 | Exact SAT with the project's own CDCL solver on 5-product instances with a formless product | 4 of 5 sampled first-order survivors UNKNOWN at 60 s (NOTES §6kq); the same in round 292 for two formless products. Needs a standard solver or a second-order reduction. |
| F010 | Hardness via \(\sigma_{\rm mod}(\gamma_2(F_0))=\min_c\lfloor\operatorname{rank}(F_0+\sum c_iF_i)/4\rfloor\) for rank-2 \(F_i\) | REFUTED: \(F_0=xa+yb\), \(F_1=xy\) gives right side 1 and left side 0 (proofs/HARDNESS_ROUTE_NOTES.md). Only the inequality holds. |

## F011 (round 330): archive techniques as superlinear lower-bound methods

Divided powers, partition rank / bias of the 4-linear form, the contraction criterion from R001, and rigid high-rank decompositions (R004) are each capped at a linear bound (n/4, n/6, n/4, n/8). Proofs in [proofs/LOWER_BOUND_METHODS_NOTES.md](proofs/LOWER_BOUND_METHODS_NOTES.md). Not a failure of the objective, but these tools cannot reach it.

## F012 (round 333): direct SAT for the MDS candidate at p = 5

Unrestricted \(\sigma(Q_5)\le t\) for t = 7, 10, 12, three-pairing ranks (5,5,0) and (4,4,4), and the orbit ansatz with k = 2 all time out (150 to 240 s, own CDCL solver, up to \(5\cdot10^5\) variables). No information either way. Do not repeat without a new encoding or solver.

## F013 (round 337): filtering the kernel element A_1 in case (5,4) by slice reductions

Reducing modulo \(\ell(c)\) (all 511 lines, three slice types) or modulo \(\langle\ell_0,\ell_1,\ell_2\rangle\) gives conditions that are (almost) always satisfied. See proofs/Q3_CASE_54.md section 1.

## F014 (round 345): extending R037 to translation subgroups fixing no variable group

In the Fourier model the three block structures then have different row axes; the box/slice-rank count involves sumsets instead of projections and gives only a linear bound. See the last section of proofs/INVARIANT_LOWER_BOUND.md.

## F015 — SAT search for invariant balanced decompositions of Q_5 over F_2 (round 350)

r356.py with rank totals 11 to 20: all UNKNOWN after 130 s each; the encoding finds nothing below the known cost 23. Targets (11 at p = 5, 24 at p = 7) are also below the heuristic generic minimum 0.55 p^2. See proofs/INVARIANT_LOWER_BOUND.md, section "Round 350".

## F016 — joint-cancellation six-row gadget as a general family (round 364)

The two-product six-row gadget for \(\lambda=3\) found at p = 7, 11, 13 does not extend: closed form fails for all primes 19..199 (four rows), and the normal form has no six-row solution at p = 17. See proofs/R034_GENERALIZATION_CLAUDE_01.md section 17.

## F017 — exact 10-product invariant decompositions of Q_5 by SAT (round 365)

r381.py, lambda = 2, p = 5, k = 2 orbit products, no extra products: shift (1,1,2,3) (fixes no group) and (0,1,1,2) (fixes x) both UNKNOWN after 476 s (CryptoMiniSat, native XOR). Uncalibrated: the encoding has not yet reproduced a known satisfiable instance. proofs/R034_GENERALIZATION_CLAUDE_01.md section 18.

## F018 — calibration of the exact invariant SAT encoding (round 366)

r381.py cannot find the 13-product x-fixing decomposition of Q_5 (k = 2 orbit products + 3 free products, LB34 shape) in 242 s; only the trivial 25-product instance is solved. The encoding is unusable without heavy restriction. proofs/R034_GENERALIZATION_CLAUDE_01.md section 19.

## F019 — direct SAT for pure orbit decompositions at p = 7 (round 368)

r382.py, shift (1,1), k = 3 (21 products) for lambda = 2 and 3, and k = 4 (28, above the record) for lambda = 2: all UNKNOWN after 250 s. The restricted encoding does not scale beyond p = 5. proofs/R034_GENERALIZATION_CLAUDE_01.md section 21.

## F020 — two-monomial factors for the shift (1,1) (round 370)

Exhaustive at p = 5, 7 (r384.py): an orbit product with two cross-type monomials per factor covers at most two diagonals (with junk), so chains give at most 2 diagonals per orbit product (>= p^2/2 products). Section 23.

## F021 — designed three-monomial factors for the shift (1,1) (round 371)

r385.py, p = 7, 11, lambda = 2, 3: designed 3+3 orbit products cover at most one diagonal with at most two junk classes (three diagonals only with >= 3 junk classes). The translation class fixing no group is not better than the x-fixing class in any test. Section 24.

## F022 — exact SAT in richer classes at p = 5 (round 385)

r397.py: allowing x-x monomials in orbit factors and/or general free products makes the encoding unable to recover the known 12 at p = 5 (UNKNOWN after 174 to 203 s), so it cannot test 11. Section 39 of proofs/R034_GENERALIZATION_CLAUDE_01.md.

## F023: refined three-rows conjecture without a primality exception (round 431)

The statement "for non-harmonic lambda, k orbit products cover at most 3k - 1 rows" (section 84 of proofs/R034_GENERALIZATION_CLAUDE_01.md) is false as stated: at p = 13 two products cover 6 rows for lambda = 3, 5, 8 (verified independently, r438.py). These lambda satisfy lambda^2+lambda+1 = 0 or lambda^2 = -1 mod 13. The conjecture must exclude finitely many primes for each lambda. Round 435: also p = 7 for lambda = 3 (lambda^2 - lambda + 1 = 7; pair with 6 rows verified by r438.py).

## F024: six-row pairs at p = 13 for the record (round 432)

Two copies of the p = 13 six-row pair plus one two-row product cover all rows with 5 orbit products, but the grouped corrections (17) give 82 products, worse than the record 76; exact SAT for rank <= 10 was UNKNOWN (504 s), local search found no improvement. Section 86 of proofs/R034_GENERALIZATION_CLAUDE_01.md.

## F025: row-maximizing pure parts as record constructions (round 433)

The 4-product system covering all 11 rows at p = 11 (lambda = 3) yields 65 products with grouped corrections (record 56); exact SAT could not reduce the correction rank (UNKNOWN at ranks 11 and 15). Row coverage alone does not predict good decompositions; hub-and-spokes wins by shared invariant corrections.


## F026: hill-climbing maxima as evidence for 3k - 1 (round 437)

The hill-climbing searches of rounds 429 to 431 reported at most 5 rows for two products at p = 11, lambda = 3; an exhaustive scan of a five-parameter family (r442.py) finds six-row pairs at p = 11 (frequency about 2e-4), verified by r438.py. Hill-climbing maxima are not reliable upper-bound evidence for rare configurations; the 3k - 1 pattern of section 84 is withdrawn as evidence.

## F027 (round 472): kernel-bound / support rigidity as an explicit lower-bound method

The tools behind R078-R080 certify \(\sigma\) only when \(2a\,f(a)\) is below the minimum rank of a support (\(\le n\)), giving at most
\(\sigma=O(n^{2/3})\) (algebraically closed) or \(O(n^{1/2})\) (general fields); weaker than the existing linear caps. Not pursued as a lower-bound
route. See proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, round 472.

## F028 (round 476): thick gadgets for full-strength robustness

Replacing guards/outputs by high-rank blocks makes each block-local step of R081 robust, but a linear form can touch all \(s\) blocks, and
passing to per-block subspaces costs codimension up to \(s\) against a budget of 1. Needs a block-free formulation or additivity of
\(S_{2,2}\) on disjoint sums. See proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, round 476.

## F029 (round 480): direct transfer of the R008 gauge normalization to S_{2,2} over F_q

The gauge substitution produces \(y^2,y^3,y^4\) terms over \(\mathbb F_q\); minimality excludes only kernel vectors of \(J\) satisfying extra quadratic
conditions, so injectivity of \(J\) (needed for unique extension equations) does not follow. FPT for \(S_{2,2}\) over \(\mathbb F_q\) remains open.

## F030 (round 484): conditional explicit strength lower bounds via R007/R008

The Björklund–Kaski/Pratt mechanism needs an algorithm whose speed comes from a low-complexity representation of a fixed explicit
object; our hardness (R007/R083) and FPT (R008) results do not provide such an algorithm for strength. No conditional lower bound.

## F031 (round 510): implementation error, not a route. Linear combinations of F2 forms computed with integer sum() in r488.forms_for_rank, r508_graphs, r509_rank4 (rounds 488-509). Fixed (xorsum) and re-run; no conclusion changed. Lesson: positive controls that only check that a found decomposition expands correctly do not detect wrong slot vectors.

## F032 (round 514): FQI-based general additivity lemma. FO-SPLIT needs forced quadrics independent mod (K_i) on killers of dim 2s; impossible when binom(n-2s, 2) < 2s (e.g. all strength-2 cubics in 6 variables). The exclusions of R091 used mixed/second-order structure instead. Route limited to cubics with n large compared with s.
 Round 515: also fails in a planted sparse family (planted killer FQI, but only ~40 percent of other 4-dim killers in the span are FQI).

## F033 (round 518): exact SAT computation of S22/full exterior strength is limited to about 8 variables (4 min per value); direct tests of restriction robustness on R082/R007 instances (dozens of variables) are infeasible. Only one-block models can be tested.

## F034 (round 528): Chow rank hardness via tensor rank needs pr(T) >= tr(T) for 3-tensors (a Comon-type question; symmetric analogue false by Shitov). Only tr <= 6 pr obtained; evidence pr = tr on all 2x2x2 over F2. Route paused.

## F035 (round 535): partition rank hardness for d=4 via the antichain/slice-cover (Sawin-Tao) bound fails. The bound holds for slice rank only: T = sum_{a,b} x_a y_b z_{n-1-a} w_{n-1-b} has antichain support and slice cover n, but partition rank 1 via the (2,2) split {1,3}|{2,4} (SAT-verified n=2,3; r535_struct.txt). Any hardness proof for partition rank must control (2,2) terms, e.g. by supports with no product structure across a pair split. Random sparse antichain supports (n=2,3, 16 instances) showed no gap (r535_prk_n*.txt).

## F036 (round 536): two candidate lower bounds for partition rank of antichain-supported 4-tensors over F2 fail. (i) Rectangle-free pair-projections do not force prk = slice cover (support {(a,b,2-a,2-b): a != b}, flattening J+I of F2-rank 2, prk 2 < cover 3). (ii) The mixed bound U1 = min |C| + single-split flattening rank of the residual is not exact (two product blocks on different splits, prk 2 < U1 3), although it matched prk on 580 random instances. See proofs/SLICE_STRENGTH_FQ_CLAUDE.md, round 536.

## F037 (round 573): subrank hardness via 'unit tensor plus edge cells' (T_H = sum_v e_v^{(x)3} + cells for edges of H, aiming at Q = alpha(H)) fails: exact F_2 SAT gives Q = n for P3, C4, C5 (symmetric edge cells) and for all tested graphs with oriented (triangular) edge cells. Only cliques gave Q = alpha = 1. See proofs/SLICE_STRENGTH_FQ_CLAUDE.md round 573.

## F038 (round 576): C565 (geometric rank = slice cover on every antichain-supported 3-tensor) is false: the Levi-Civita tensor has antichain support, sr = sc = 3, but GR = 2 (x cross y = 0 iff x, y parallel). Coefficient-dependent; refined to C576 (generic coefficients). See proofs/SLICE_STRENGTH_FQ_CLAUDE.md round 576.

## F039: gap-preserving hardness for squares via padding (round 583)

T = T_G (+) <m> gives SR(T^2) = m^2 + 2m VC + SR(T_G^2) (R112), but SR(T_G^2) is only known to lie in [VC nu, VC |E|] and is not a function of VC (r582_sq.txt), so the 100/99 vertex-cover gap is not preserved for any m. C582 stays open.

## F040: hyperplane restriction for the disjoint-support case of R113 (round 586)

Restricting one factor to q0^perp (or p0^perp, s0^perp) and then deleting coordinates proves Q(<r> - S) >= r - 1 for singleton supports only when r = 3 or when p1, q1, s1 vanish outside the indices of p0, q0, s0; otherwise slices E_mm - c E_ik of rank two remain. SAT witnesses for r = 4 use mixed coordinates.

## F041: order-3 slice rank / GR from 3-partite hypergraph vertex cover without private indices (round 589)

Without a private index the support need not be an antichain and GR, sr can drop below VC (H = {0,1}^3: GR = sr = 1, VC = 2). The long-code hard instances are dense, so the R100-R114 routes do not apply. UG 3/2 for order 3 would need a cover-preserving antichain gadget.

## F042: closing the factor 2 in R116 (round 591)

Subvarieties of V(f) give no codim lower bound (V(f) is a hypersurface); psi can be close to VC (complete graphs); a pendant hyperedge per vertex makes psi = 2VC but forces VC = N. Closing the gap for D >= 4 is a case of Question 6.1 (arXiv:2607.21015).

## F043: Chow rank of cubics via tensor rank (round 593)

R(T)/6 <= Chow(f_T) <= R(T) (block-trilinear extraction); the factor 6 blocks transfer of Hastad / Swernofsky hardness. On graph and hypergraph gadgets Chow and S_{d-2,1,1} lie in [VC, |E|], uncontrolled. Chow rank hardness stays open.

## F044: Hastad's rank lower bound applied to Chow rank (round 595)

Hastad's proof uses forced rank-one slices (Hopcroft-Kerr) and exchange lemmas on rank-one matrices in the slice span; a product of three linear forms contributes three rank <= 2 matrices to the slice span, so the steps do not transfer directly.

## F045: term-rank inequality for subrank (C598) in characteristic != 2 (round 598)

S = x0y0z0 + x0y1z1 + x1y0z1 + x1y1z0 (group algebra of Z/2) has nu(supp) = 1 and Q = 2 when char != 2 (z3 over F3). So R118 cannot reduce C597 to C598 over such fields.

## F046 (partial): border rank = VC via rank-one vertex slices (round 604)

Rank-one vertex slices with 0/1 coefficients require rectangle links; antichain supports allow only line links; graph encodings break the line condition; hardness of vertex cover on line-link hypergraphs unclear.

## F047: GR lower bound plus slice upper bound for border rank (round 605)

GR = VC needs private (monomial-link) indices in the contracted factor; these force vertex slices of rank deg(u), so slice decompositions cost |E| and border rank = |E| on these gadgets. Border-rank hardness needs a different lower bound or degeneration-based upper bounds.

## F048: mixed free-factor determinant polynomials for C572 (round 606)

The split polynomials (degree q) give Q <= B(T) with B = min_f m_f on tested graph tensors (14/120 equal to nu); the fully permuted order-3 analogue vanishes. C572 needs other invariants.

## F049: order-3 encoding of 3DM via z_c + w_e (round 618)

Q equals the bipartite matching number of the (a,b)-projection on 14/14 instances, not the 3DM matching number; private-type gadgets at order 3 reduce to bipartite matching.

## F050: symmetric subrank equals matching number (C620) (round 621)

False over algebraically closed fields: one hyperedge already gives y1^4 + y2^4 as a product of four linear forms, so Q_s(S_H) >= 2 with nu = 1. Possible replacement guess Q_s = 2 nu (over C), not pursued.

## F051: gap preservation of 3DM under Kronecker squaring (round 622)

nu(H^2) can exceed nu*(H)^2 and H^2 can have a perfect matching when H has none (one instance with parts of size 3), so approximation hardness for Q(T_H^2) does not follow by squaring.

## F052: order-3 subrank equals the matching number on tight supports (round 627)

False over every field: T = e000 + e111 + e222 + e102 has tight support with nu = 3 but Q = 2 (Q = 3 would make T equivalent to <3>, but the rank-one elements of its slice space span only a plane). One extra cell meeting three matching cells in three different coordinates destroys the diagonal; the private index of R119 is exactly what rules this out. F2 data: Q < nu on 5 of 63 random tight supports (experiments/s22/r627_tight.py, r627_min.py).

## F053: certifying order-3 subrank by standard upper bounds (round 629)

On 231 random tight 0/1 supports Q (= nu_ind except once) < sr in 54 cases; in 25 of them nu_ind < nu = tau, and sr and the support and quantum functionals (all >= Q~ >= nu on tight supports with a matching) are >= nu, so none certifies Q (GR not computed). Absorption of extra cells is non-local: e000+e111+e001 has Q = 2 but e000+e111+e001+e110 = (e0e0+e1e1) x (e0+e1) has Q = 1. experiments/s22/r629_gap.py.
F053 update (round 630): geometric rank also fails: exact F_p point counts (p = 7, 11, 13) on the 25 cases give analytic-rank values above nu_ind and extrapolating to GR = tau = sr on every case (experiments/s22/r630_gr.py, r630_gr.txt).

## F054: gap transfer to tensor squares by naive squaring (round 631)

sr(T_H^{(x)2}) = tau(H^2) (Kronecker square, private indices stay private), but tau(H^2) is not determined by tau(H): on 65 random 3-partite H it ranged from below tau^2 (nu < tau) to 1.5 tau^2 (even with tau = tau* = nu = 3). Only tau(H x H') >= max(tau nu', nu tau') is proved; the trivial upper bound loses a part-size factor. experiments/s22/r631_sq.py.

## F055: subrank of tight 3-tensors equals the induced matching number (round 641)

False at r = 3 over every field: H = {(0,2,3), (0,4,1), (1,3,1), (2,4,0), (3,0,1)} is tight with nu_ind = 2 and Q = 3 (explicit restriction with functionals a0 - a1, b3 + b4, where the extra cells (0,4,1) and (1,3,1) cancel). True at r = 2 (R135). experiments/s22/r641_min.py, r641_cancel.py.

## F056: star lemma / Q(W (+) A) <= Q(A) + 1 (round 648)

False over F2: A = <5> - S with u = e0, v = (1,0,1,1,1), u' = (0,0,1,0,1), v' = (0,1,1,0,1), w = (0,0,1,1,1), w' = (0,1,0,1,0) has Q(A) = 3 and Q(W (+) A) = 5 (R138). The inductive route to C584 via one W summand at a time is closed. experiments/s22/r648_cons.py, r648_cex.py, r648_wa.py.

## F057: Det-type and support-functional bounds for odd cycles and W sums (round 652)

The order-3 Det bounds m_{fg} are >= k+1 on C_{2k+1} and = 2 on W; support functionals give Q~ >= k + 1 for odd cycles unless the colour counts are (1,k,k) (R139), and Q~(W + W) = 3.78. So neither certifies C642 for balanced odd cycles or C584, although F2 SAT gives Q = k (C7, C9 balanced) and Q(W + W) = 2.

## F058: isotropic-subspace bound for symmetric slice spaces (round 657)

'Symmetric slices vanishing on Z x Z (dim Z = d) imply Q <= n - d' is false (28 of 398 random F2 cases violate it, e.g. n = 4, d = 2, Q = 3). experiments/s22/r657_iso.py.

## F059: substitution method for claws (round 662)

The deletion-based substitution of R143 only certifies mu(T) = max over sub-supports of nu_ind, which on the R136 gadgets equals sum 2k_x for every formula (delete the clause cells); already on a single claw it gives 3 instead of Q = 2. C642 with degree-3 cells needs an argument using that the claw centre's term is the product of its neighbours' shared factors.

## F060: uniform subdivisions do not give hard instances with non-adjacent centres (round 664)

Goal: an NP-hard family for nu_ind inside Z_cl (value degree <= 2, centres pairwise non-adjacent), needed with C663 for order-3 subrank hardness (R144).
Structure: in Z_cl the cell graph is a cubic multigraph K (the centres) whose edges are subdivided by m_e >= 1 non-centre vertices, plus pendant paths. A path between centres u, w with m internal vertices "points" at an end if its vertex next to that end is in I; a centre outside I is surrounded iff all three of its paths point at it.
- m = 2 on every edge: nu_ind(Gamma) = |E(K)| + P(K), P(K) = max over independent S of |S| - #(acyclic components of K - S). Counting gives P(K) <= n/4, and P(K) = n/4 on all 120 random cubic K with n = 8, 12, 16, with or without a perfect code (experiments/s22/r664_pc.py, r664_a.txt, r664_b.txt). So no hardness at the natural threshold; the perfect-code idea fails.
- m = 1 or m = 3 on every edge: nu_ind is |E| + n (m = 3) or n (m = 1) iff some independent S leaves K - S with a 2-factor (S empty works for bridgeless K): polynomial.
- Even pendant paths remove the surround constraint at their centre (then nu_ind = alpha and the 2-subdivision would carry MIS hardness), but a centre with a pendant has only two K-edges, so K has maximum degree 2: easy.
The R136 gadgets put the hardness in centre-centre edges (attachment cell next to clause cell); the cost-free protection of a true-literal attachment comes from the adjacent clause centre, and every subdivision of that edge (m = 1, 2, 3 checked by hand) forces the protecting vertex out of I in both literal states, so the clause constraint is lost.
Consequence: either mixed subdivision patterns are needed, or the reduction must keep adjacent centres and C663 must be extended to them (deleting a centre neighbour can raise nu_ind).

## F061: linearity does not replace tightness in C642 (round 666)

All non-tight counterexamples to Q = nu_ind found in rounds 663-665 contain two cells sharing two coordinate values, which tightness forbids (equal labels in two coordinates force the third). So the natural guess was that C642 / L* need only linearity (two cells share at most one value). This is false in general: the linear, non-tight support
  {(3,1,3), (0,0,0), (1,3,1), (0,2,3), (1,2,2), (2,1,2), (3,0,1), (2,3,0)}
(format 4x4x4, every value in exactly two cells, all eight cells are centres, cell graph = Wagner graph M8 with a proper 3-edge-colouring, alpha = 3) has nu_ind = 2 but Q >= 3 over F2 (SAT, Q = 3) and over F3 (one-hot SAT). Six random hits, all isomorphic as edge-coloured graphs (experiments/s22/r666_lin.py, r666_c.txt, r666_d.txt, r666_cube.py, r666_cube.txt).
In the class of R145 (every component of the cell graph contains a non-centre) no linear counterexample was found: 186 linear non-tight supports and 49 centres with a non-centre neighbour all satisfy Q = nu_ind and L*, and 63 linear tight supports with 102 such centres as well.

## F062: the certified substitution invariant exceeds nu_ind on the R136 gadgets (round 668)

The substitution bound is rigorous over every field: Q(Z) <= mu(Z), mu(empty) = 0, mu(Z) = 1 + max_x min_{pairs {f,g}} muhat(Z - x - N_f(x) - N_g(x)), muhat(W) = max of mu over value deletions of W (zero vectors in the image delete values). Exact computation with memoisation (experiments/s22/r668_mu.py, r668_mu.txt): mu = nu_ind for W (1) and C5 (2), but mu = 3 > 2 = nu_ind for a single claw, and mu = 7 > 6 = nu_ind for the smallest R136 gadget (one clause, 13 cells).
Why this is structural: every support with a centre has value deletions that isolate a claw (delete the other shared values of the three neighbours), and muhat sees every value deletion, so each isolatable claw can add 1. Centres are unavoidable for hardness (claw-free instances are polynomial). So route C667 (pure substitution with a free choice of the covering cell, possibly after redesigning the gadget) cannot certify Q = nu_ind on any NP-hard family of this type. Claws need a non-substitution ingredient (for r = 3 the format/slice-space argument of round 662), which is exactly what L* (C665) asks for.

## F063: the claw additivity rule alone does not close the gap on the R136 gadget (round 673)

Assuming C669 (Q(claw (+) X) <= Q(X) + 2) and adding it to the rigorous hybrid bound of round 669 (experiments/s22/r673_hyb.py, r673_hyb.txt): claw (+) claw drops to 4 = nu_ind, but the one-clause R136 gadget stays at 7 > nu_ind = 6. The smallest connected sub-supports with bound > nu_ind are a variable 4-cycle with the clause cell attached at its attachment vertex ('C4 + pendant', 5 cells, nu_ind = 2, bound 3), and Q = 2 there over F2 and F3 (SAT, r673_c4p.py). So every small connected piece with a centre needs its own one-shot argument and its own additivity rule Q(P (+) X) <= Q(P) + Q(X); the claw is not special. This is essentially L* again.
Two-leaf lemma data (r673_twoleaf.py, r673_m3.txt, r673_m4.txt; F2): for rank-one R1, R2, Q(<m> - R1 - R2) >= m - 1 holds whenever a vector of R1 and a vector of R2 in different factors have intersecting supports, or they share a vector, or one of them is absorbable (two factor vectors equal one unit e_j and the third has zero j-entry); among the remaining pairs at m = 3, 55 have Q = m - 2 and 18 still have Q = m - 1 (rank-one perturbations of <2> with nonzero hyperdeterminant), so the exact characterisation needs the hyperdeterminant-type condition.

## F064: the full-factor route (Lemma F + perfect induced matching) cannot give hardness (round 683)

Rounds 675-682 aimed at NP-hardness via gadgets whose smallest dimension equals the target, so that Q >= target means fullness and Lemma F (C676) turns it into a perfect induced matching (PIM). R146 shows PIM is 2-SAT, hence polynomial. So unless P = NP no such gadget family exists, and Lemma F, if true, makes fullness (Q = smallest dimension) polynomial-time decidable on tight value-degree-2 supports. This also explains why the full case looked tractable. Hardness of order-3 subrank must use instances with target strictly below every dimension (as in R136, d >= T + 1), i.e. L* (C665) remains the route.

## F065: torus degeneration by constant-sum labellings does not prove Lemma F in general (round 691)

Round 689-690 strategy: degenerate a full restriction along the torus given by a constant-sum labelling until it becomes monomial. On supports where some start got stuck (experiments/s22/r691_exh.py, r691_exh.txt; F2), enumerating full restrictions shows that only the monomial ones themselves 'degenerate' to monomials: e.g. Z = {(0,3,3),(3,0,3),(1,1,5),(1,3,2),(2,0,4),(2,2,1),(3,4,0),(0,2,4)} has exactly 624 full F2 restrictions, 24 monomial, and none of the 600 others admits a strict shrink step (LP with capped enumeration of sigma and coverers). The labelling space of a tight support is too small to separate the entries of the rows, so this degeneration cannot be the proof of Lemma F (C676); a proof must use other symmetries or a direct combinatorial argument.

## F066: summary of the Lemma F attempts (rounds 676-697)

Lemma F (C676: a tight value-degree-2 support that is full in its a-factor has a perfect induced matching) is supported by all data (over 600000 F2 and F3 full supports) and would make fullness polynomial-time decidable (R146). Proved parts: R148 (clean full restrictions suffice), R149 (singleton groups and vanishing cells can be eliminated by an induction; verified as an algorithm on 367960 runs), the cancellation deletion lemma (a genuine cancellation group has parallel pure vectors e_i; deleting the group, or all e_i-values, leaves a full support with d - 1 a-values). Approaches that failed: covered-index pattern (cancellation in every characteristic), Cauchy-Binet selection, zero-column moves (0/10288), torus degeneration by constant-sum labellings (F065), naive extension after the cancellation step (25 failures: deleted pure-e_i cells of other groups are needed; r696_why.py), the rule 'exactly one picked cell has a pure-e_i vector' (false: 2 in about 2.5% of matchings, r697_rule.py), and extension after deleting only the cancellation group (always possible but only because it is equivalent to Lemma F itself, r697_rule2.py). Open core: connected all-pairs supports in which every full restriction has a genuine cancellation group (d >= 3; 19 tight d = 3 obstructions, r694_d3.txt). Since Lemma F cannot give NP-hardness (F064), further work on it is deprioritised in favour of L*.

## F067: pure-cell substitution in non-full restrictions (round 698)

In F2 restrictions of random tight supports to <nu_ind> (experiments/s22/r698_pure.py, r698_a.txt, r698_b.txt), a pure cell (b- and c-vector both equal to e_i) exists in 99.2% of non-full and 99.1% of full cases, and deleting the e_i-values gives a restriction of the rest to <r - 1>; but for no pure cell does nu_ind drop by one in 7755 of 34948 non-full cases (22%) and 2498 of 49501 full ones. So R149-style pure-cell steps do not by themselves certify C642 in the non-full case (consistent with F062).

## F068: one-sided modification for Lemma K (round 701)

When the first F2 optimal restriction (A, B, C) of a random tight value-degree-2 support (r = nu_ind < d) has no zero A-column and linearly independent group matrices M_p (so by R150 no zero column is reachable with B, C fixed), a zero-column restriction keeping B fixed, or keeping C fixed, exists only in part of the cases (experiments/s22/r701_fix.py, r701_c.txt, r701_d.txt): of 6864 such cases, 2461 (36%) admit neither (B fixed fails and C fixed fails), 2050 only C-fixed, 2025 only B-fixed, 328 both. Keeping both fixed failed in all 6864, as R150 predicts. So a proof of Lemma K must move B and C together; one-factor exchange arguments do not suffice.

## F069: bounded row moves for Lemma K, single-entry case (round 703)

Single-entry codimension-one hard cases of R151 (L = E_jk, r <= 4, F2; experiments/s22/r703_row.py, r703_a.txt, r703_b.txt, 4834 cases): a restriction with a zero A-column exists after freeing (row j of B) or (row k of C) alone in 3214 (66%); after freeing both row j of B and row k of C, with p in supp kappa, in 4764 (98.6%), with any p in 4776; in 58 cases (1.2%) not at all. In 59 further failures of this two-row move (r703_fail.py, r703_c.txt, r703_d.txt, other seeds), freeing rows j and k of both B and C works in 58; one case (r = 3) fails also with all of B plus row k of C and with row j of B plus all of C. So no fixed-size local row exchange around the entry (j, k) proves Lemma K; the moves that work are mostly but not always local.

## F070: reading a perfect induced matching off one consistent case (round 708)

Rule: in a propagation-consistent case assignment (R155, C707) choose an SDR i_p of the supports S_p and in each group a cell whose b[i_p], c[i_p] are not forced zero. Over all surviving assignments of random connected tight all-pairs supports with a perfect induced matching (experiments/s22/r708_rule.py, r708_rule2.py; r708_a.txt to r708_d.txt): some choice gives a perfect induced matching for every assignment with at most one rank-2 group (d = 3: 74624 assignments with 0 and 193378 with 1; d = 4: 7637 and 31223), but fails for some assignments with two or more rank-2 groups (d = 3: 2928 with 2 and 2024 with 3; d = 4: 349, 685, 420 with 2, 3, 4). The same with actual F2 full restrictions (r708_full.py, r708_e.txt, r708_g.txt; read-off from nonzero diagonal entries): always works with 0 or 1 rank-2 group (d = 3: 7023 + 764; d = 4: 57 + 5) and fails in 11 of 372 d = 3 restrictions with two rank-2 groups. So a proof of C707 / Lemma F cannot read the matching off an arbitrary consistent case; it must first remove rank-2 groups (or pairs of them).

## F071: carrier read-off from an actual full restriction (round 709)

Candidate (C708(a) for actual restrictions): in a full restriction with all a-group matrices of rank one, M_p = delta_p E_{i_p i_p}, pick in each group a carrier (a cell with b[i_p] c[i_p] != 0); the carriers form a perfect induced matching. False over every field: Z = {(0,0,0), (0,1,1), (1,0,2), (1,2,3)} (tight, linear, value degree <= 2), A = I, c-vectors of the c-values 0, 1 equal to e_0 and of 2, 3 equal to e_1, b-vectors b_0 = (1, 1), b_1 = (0, -1), b_2 = (-1, 0). Then M_0 = (b_0 + b_1) e_0^T = E_00 and M_1 = (b_0 + b_2) e_1^T = E_11 over Z, so this is a full restriction over every field (experiments/s22/r709_ex.py, r709_ex.txt). The only carriers are (0,0,0) and (1,0,2), which share the b-value 0; the perfect induced matching is {(0,1,1), (1,2,3)}, the two NON-carriers, whose vectors cancel the off-diagonal parts. In F2 samples with d >= 3 (r709_carrier.py, r709_a.txt, r709_b.txt) all-rank-1 restrictions always had exactly one carrier per group and the carriers always formed a perfect induced matching (9493 d = 3, 57 d = 4), so the data had missed this two-group cancellation pattern (d = 2 was not sampled). Consequence: C708(a) must be stated at the propagation level (choices among cells not forced to vanish), where both cells of each group above are allowed and the choice {(0,1,1), (1,2,3)} works.

## F072: Laplace-deletion induction for Lemma F with an arbitrary matching of the rest (round 713)

R159 gives, for every output index i, a group q with Z - G_q full; by induction Z - G_q would have a perfect induced matching I'. The step needs I' + x (x in G_q) to be a perfect induced matching of Z. 'Some I' extends' is equivalent to Z having a perfect induced matching (remove the G_q cell from a PIM of Z), so it is no progress. 'Every I' extends' is false: over all valid pairs (i, q) of F2 full restrictions with a rank-2 group (experiments/s22/r713_del.py, r713_del2.py, r713_a.txt to r713_d.txt), every PIM of Z - G_q extends in only 628 of 3924 pairs at d = 3 and 5 of 40 at d = 4 (rank-1 q: 374 of 2180; rank-2 q: 254 of 1744 at d = 3). So the induction needs a stronger hypothesis that ties the matching to the restriction (as in R157/R158, where the matching is read from the vectors).

## F073: simple admissibility rules for rank-2 groups (round 714)

F2 full restrictions of random connected tight all-pairs supports with at least one rank-2 group (experiments/s22/r714_adm.py, r714_sdr.py, r714_r3.py; r714_a.txt to r714_f.txt). Rank-1 groups use the R158 rule (non-vanishing, not bad). Tested rules for rank-2 groups and the statement 'a value-distinct admissible choice exists and every such choice is a perfect induced matching':
- R0 (both cells of a rank-2 group admissible): choice exists always, but some choices surround a cell in 311 of 1376 d = 3 restrictions (0 of 9 at d = 4).
- R1 (rank-2 cells also bad when sharing a b-value with a non-vanishing type-b rank-1 cell or a c-value with a type-c one): 112 of 1376 (0 of 9).
- R2 (R1, and a rank-2 group picks a cell carrying its index in the, here always unique, SDR of the diagonal supports): 63 of 1428 at d = 3, 2 of 11 at d = 4. Typical failure: the unpicked pure cell (b = c = e_1) of a rank-2 group is surrounded by type-c cells of two rank-1 groups whose b- resp. c-value is e_1.
- R3 (R2, and rank-1 cells also bad when sharing their free value with a non-vanishing rank-2 cell): never produces a non-matching (all choices are PIMs) but no choice exists in 650 of 1372 d = 3 and 4 of 11 d = 4 restrictions.
So the admissible set for rank-1 cells next to rank-2 groups lies strictly between R2 and R3; the badness caused by a rank-2 neighbour must depend on the vectors (e.g. whether the shared vector is pure e_i with i outside the rank-1 group's index), not only on the group types.

## F074: vector-pinned badness (R4) for rank-2 restrictions (round 715)

Rule R4 (experiments/s22/r715_r4.py, r715_a.txt, r715_b.txt): a rank-1 cell (type c, index i_p) is bad iff its b-vector is a nonzero multiple of e_k with k != i_p and its b-value is shared with a non-vanishing cell of another group (dually type b); rank-2 groups pick a cell carrying their (here always unique) SDR index. Variants V1-V3 (with or without extra badness for rank-2 cells) behave identically: 'a value-distinct admissible choice exists and all are PIMs' fails in 12 of 1463 d = 3 restrictions (7 no choice, 5 surround) and 0 of 11 at d = 4, a large improvement over R2/R3 (F073) but not a theorem. Typical 'no choice' failure: support {(0,2,1),(0,1,0),(1,1,2),(1,0,3),(2,3,4),(2,0,0)}, groups 0 and 2 rank 2 (supports {1,2}, {0,2}), group 1 rank 1 (index 1, type c). The only PIM {(0,2,1),(1,0,3),(2,3,4)} has the rank-2 group 0 pick the cell carrying index 1 (the rank-1 group's index) and the rank-1 group pick its R4-bad cell (b = e_2, the rank-2 group's other index): rank-2 and rank-1 groups swap indices. Allowing rank-2 groups any cell carrying an index of S_p (R5, r715_r5.py, r715_c.txt, r715_d.txt) is much worse (215 of 1264 d = 3, 1 of 11 d = 4 surround failures). So no fixed-SDR read-off works; the rule must let a rank-2 group and a rank-1 group exchange indices.

## F075: joint index/cell read-off rules R6-R8 (round 716)

Joint choice: each non-vanishing cell x gets a set K(x) of indices it may carry; a choice is one cell per group, pairwise distinct b- and c-values, and an SDR k_p in K(x_p). Tested 'a choice exists and every choice is a PIM' on F2 full restrictions of random connected tight all-pairs supports (experiments/s22/r716_r6.py, r716_r7.py, r716_r8.py; r716_a.txt to r716_f.txt):
- R6 (rank-2: K = {k in S_p : b[k] c[k] != 0}; rank-1: {i_p} unless R4-bad, then the pinned index k): choice always exists; surround failures in 109 of 1384 d = 3 restrictions with a rank-2 group (0 of 15 at d = 4; all 8867 + 50 all-rank-1 restrictions fine).
- R7 (R6 + picked cells' pure b-vectors pairwise distinct and pure c-vectors pairwise distinct): 5 of 1359 (d = 3), 0 of 10 (d = 4).
- R8 (R7 with badness generalised: a rank-1 cell is bad iff its free value is shared with a non-vanishing cell and its free vector has zero coordinate at the group's index; a bad cell carries the support of that vector): 0 of 1378 d = 3 restrictions with a rank-2 group and 0 of 9015 all-rank-1 ones; at d = 4, 1 failure in 5 rank-2 restrictions (0 of 32 all-rank-1). The d = 4 failure: the surrounded cell is a pure e_0 cell of a rank-2 group, surrounded by a rank-2 cell carrying index 0 and an R8-bad type-c cell whose type-pinned c-vector is e_0 (its own index) while it carries index 3. So a bad cell still occupies its own index through its pinned vector; the rule needs an occupation constraint for both indices of a bad cell, or a different count.

## F076: R8 on rank-2-biased d = 4 data (round 717)

Generator biased to rank-2 groups (experiments/s22/r717_bias.py: SAT model of a full F2 restriction with the extra clauses M_0[0,0] = M_0[1,1] = 1). R8 (F075) passes 404 of 405 d = 4 restrictions with rank-2 groups (r717_a.txt 72, r717_c.txt 182, r717_d.txt 150 + 1 failure); the d = 5 run produced no samples within the time budget (r717_b.txt empty). The failure: support {(0,2,3),(0,1,2),(1,3,4),(1,0,0),(2,4,1),(2,0,2),(3,5,0),(3,1,1)}, groups 0, 1 rank 2, groups 2 (index 3) and 3 (index 0) rank 1; the bad choice picks R8-bad cells in both rank-1 groups, (2,0,2) carrying 0 and (3,5,0) carrying 3, i.e. two bad cells swap the indices of their groups, and the cell (1,0,0) is surrounded by them. So R8 needs a rule against two bad cells exchanging their groups' indices (bad cells may only carry indices of rank-2 groups, or an index swap must be realised by one bad cell and one rank-2 cell, as in F074).

## F077: refinement R9 does not remove the double swap (round 718)

R9 = R8 with bad rank-1 cells allowed to carry only indices lying in the support of some rank-2 group (experiments/s22/r718_r9a_r9.py on random d = 3 data, r718_r9b_r9.py on rank-2-biased d = 4 data; r718_a.txt to r718_d.txt). Passes 12725 all-rank-1 and 1912 rank-2 d = 3 restrictions and 156 + 163 biased d = 4 ones, but the double-swap failure of F076 (seed 24) persists (r718_c.txt: 152 passes, 1 failure): the swapped indices 0 and 3 both lie in rank-2 supports ({0,1} and {2,3}). Rule hunting has now produced R0-R9 with failure rates falling to about 1 in 400 at d = 4 but no rule that is obviously provable; F073-F077 together suggest switching to a structural argument.

## F078: Laplace reduction with vector-tied extension (round 719)

Plan (notes round 718): for a rank-2 group p with S_p = {i, j}, delete index j and a valid group q != p (R159), so p becomes rank one; if the reduced restriction of Z - G_q is all-rank-1, R158 gives its admissible PIMs; re-insert G_q. Data (experiments/s22/r719_lap.py, rank-2-biased F2 restrictions; r719_a.txt to r719_d.txt). For each (p, j, valid q != p) with an all-rank-1 reduction (often the reduction still has rank-2 groups: 1777 and 1831 of the d = 3 cases, 52 and 36 at d = 4):
- EVERY R158 choice extends via the row-j cell of G_q (b[j] c[j] != 0): 8533 of 9002 and 8638 of 9104 (d = 3), 88 of 94 and 85 of 89 (d = 4); fails about 5% of the time.
- EVERY R158 choice extends via some cell of G_q: fails in 104 + 118 (d = 3) and 6 + 3 (d = 4) cases.
- SOME R158 choice extends via the row-j cell: fails in 245 of 9104 d = 3 cases (r719_c.txt); via some cell: never fails (9104 and 89), but this weak form is close to the vacuous statement PIM(Z).
Observation: for each rank-2 group, at one of its two indices the only valid Laplace group is p itself (equal counts in the 'only q = p' rows), so the reduction must use the other index.
So the row-j cell does not determine the extension, and not every vector-tied matching of the reduced support extends; the Laplace route needs a different invariant.

## F079: one-group-at-a-time rank reduction at the pattern level (round 725)

For random tight connected supports with a PIM, take a solution of the reduced C712 system containing a rank-2 group (experiments/s22/r725_red.py, r725_local.py, r725_greedy.py; r725_a.txt to r725_d.txt). Re-solving with all other groups' cases fixed and one rank-2 group forced to a rank-1 case succeeds for 114244 of 124886 rank-2 groups at d = 4 and 62068 of 67926 at d = 5; per solution, some rank-2 group is reducible this way in 56822 of 57108 (d = 4) and 27752 of 27946 (d = 5) cases, and greedy iteration reaches an all-rank-1 solution in 56776 of 57108 and 27667 of 27946. So a single-group exchange with the other cases frozen is not always possible (about 0.5% of solutions); a rank-reduction proof must change neighbouring groups' cases too.

## F080: the pure coordinate-deletion move for C713 (round 727)

Move: in a reduced-system solution (case, zero pattern, SDR), turn a rank-2 group p on {i, j} into rank 1 at i (or j) of type b (c) by zeroing the other coordinate of both b-vectors (c-vectors) of p, leaving every other status and every other case unchanged. Data (experiments/s22/r727_move.py, r727_a.txt, r727_b.txt; SAT check of the four rules and the SDR): the move works for some rank-2 group in 19280 of 20154 solutions at d = 5 and 7478 of 7733 at d = 6; re-solving p's case with the other cases fixed (other coordinate statuses free) rescues 749 and 225 more; 125 and 30 solutions need radius 1. Diagnosis without the SDR rule (r727_diag.py, d = 5, best variant per rank-2 group): violations occur only in OTHER groups, never in p: 3179 times a neighbour's off-diagonal pairing breaks, 2156 times a neighbour's diagonal carrier loses its nonzero product (159807 group moves have no violation). So the deletion must be accompanied by compensating changes at the neighbours that use the deleted coordinate of a shared vector.

## F081: carrier read-off from reduced-system solutions (round 728)

Choosing in each group a cell with b[i_p] c[i_p] nonzero at the SDR index (experiments/s22/r728_read.py, r728_a.txt, r728_b.txt): some choice is a PIM in all but 7 + 134 + 1133 of 14023 + 66787 + 53298 d = 5 solutions with 0, 1, >= 2 rank-2 groups (d = 6: 0 + 36 + 445 failures of 4108 + 17203 + 21700). It fails even without rank-2 groups, as F071 predicts: R161's proof needs non-carriers of type-c groups and the orientation argument, not carriers.

## F082: the index-k move (round 728)

Move: pick an index k; every rank-2 group q with k in S_q whose SDR index is not k drops k (rank 1 at its SDR index, zeroing coordinate k of both b- or both c-vectors of q, type chosen freely); everything else unchanged. Suggested by the radius-1 exchanges (r728_r1.py, r728_r1.txt: two pure-pair rank-2 groups whose pure e_0 cells share a value; zeroing that shared coordinate kills both cells and both groups drop to rank one, index 0 staying with its rank-1 owner). Data (r728_kmove.py, r728_c.txt, r728_d.txt): some k and type choice works in 55814 of 57415 d = 5 and 19491 of 20024 d = 6 solutions (about 97%); the remaining cases need other coordinate statuses to change as well.

## F083: zero-pattern relaxation of general restrictions (round 730)

For a restriction of T_Z to <r> (not necessarily full), the pattern conditions 'every diagonal output entry has a nonzero term; no off-diagonal output entry has exactly one nonzero term' (experiments/s22/r730_pat.py), even with an r-matching in the nonzero pattern of each factor matrix (rank condition, r730_pat2.py), never certify Q <= nu_ind: 0 of 228807 + 232212 (and 0 of 149020 + 148339 with the rank condition) random tight degree-2 supports are UNSAT at r = nu_ind + 1; even W at r = 2 is pattern-feasible. The success of the Lemma F certificate (R155, R160) relies on the full case forcing diagonal group matrices (R154); without that structure the zero-pattern view is far too weak, so it cannot replace Lemma K.

## F084: pattern-level Laplace induction with read-off re-insertion (round 732)

Using R162 (delete index j and its SDR owner q from a reduced solution), when the rest is all-rank-1 its R161/R158 read-off choices are PIMs of Z - G_q; test whether EVERY such choice extends by a cell of G_q (experiments/s22/r732_lap.py; r732_a.txt to r732_d.txt). Per index j: 210435 of 213371 (d = 5) and 100743 of 102017 (d = 6) deletions have every read-off choice extending. Per solution, among solutions where some deletion leaves an all-rank-1 rest, some j has every read-off extending in 79408 of 80229 (d = 5) and 34703 of 34988 (d = 6), so about 1% of solutions have no good j. The deleted index alone does not control the re-insertion (as in F072 and F078 at the level of actual restrictions).

## F085: human-readable cores of the reduced system (round 734)

Deletion-minimal unsatisfiable cores of the reduced C712 system, at the level of rule instances (case zeroing per case, diagonal carrier per case and index, pairing per entry, SDR link per group and index; experiments/s22/r734_core.py, r734_a.txt, r734_b.txt): d = 3 obstructions need 42 to 70 rule instances (mean 59.8), of which 0 to 13 pairings (mean 7.0); the first 40 d = 4 obstructions need 66 to 146 (mean 117.9), with 0 to 36 pairings (mean 19.8). The cores are dominated by the case split (carrier and zeroing instances for nearly every case of every group), so they do not yield a short human proof; a proof must avoid enumerating cases, e.g. by first deriving combinatorial consequences of SDR + zeroing + carrier that hold in every case (an 'index flow' structure) and only then using pairing.

## F086: class-wise moves for split rank-2 groups (round 739)

Split rank-2 groups (x carries only the SDR index i, y only the other index j) in reduced solutions of random tight d = 5 supports with PIM fall into three sign classes of (b_x[j], c_x[j], b_y[i], c_y[i]) (experiments/s22/r739_class.py, r739_a.txt): 0000 (pure pairs) 30034 groups, 0110 1366, 1001 1630; 669 rank-2 groups were not split. Per class, neither the single-group deletion (F080) nor the index-k move at k = j (F082) works in 447 (0000), 303 (0110) and 243 (1001) groups; F080 alone works in 26188, 1061, 1387; F082 alone in 29490, 1045, 1371. So no class is covered by one of these two moves; the class-wise proof plan of round 738 fails as stated.

## F087: local absorption for Lemma K in codimension one (round 741)

Codimension-one hard cases of Lemma K (d = r + 1, group matrices independent; R150, R151) from random tight degree-2 supports, r <= 4, F2 (experiments/s22/r741_abs.py, r741_abs3.py; r741_a.txt, r741_b.txt). Keep the first SAT restriction's B, C fixed except on a free set of values, A free, and require a zero A-column at some group: V1 (free: the values of the cells of the groups in supp kappa) succeeds in 6204 of 6403 and 5524 of 5711 cases; V2 (also the values of the partners of those cells) rescues 14 and 24 more; V3 (all values of the supp-kappa groups and of their neighbour groups) succeeds in all but 1 of 5711 cases. So the absorption of the extra slice e_0 (x) L is nearly but not exactly local at radius 1 around supp kappa; together with F069 (row moves) this shows that Lemma K needs a non-local argument in rare cases.

## F088: private values do not guarantee radius-0 absorption for Lemma K (round 744)

Sufficient condition tested for C716 at radius 0: some cell of a supp-kappa group has a private value (or both values private). Data (experiments/s22/r744_priv.py, r744_a.txt; codimension one, r <= 4, F2; 5626 cases): radius 0 occurs with a private value in 5317 cases and without one in 139; radius 1 is needed in 104 cases with a private value, 6 of them even with a cell whose b- and c-values are both private, and 58 without; radius 2 in 2 cases (with a private value). So private values neither are necessary nor sufficient for radius-0 absorption.

## F089: local configuration types do not determine the C714 replacement (round 746)

For reduced solutions with exactly one rank-2 group p (on {i, j}, SDR i, q owning j), the local configuration (statuses of p's four value vectors at i, j and the role/type of the cell sharing each value: none, q, or another group) takes 171 types on 116184 d = 5 solutions (experiments/s22/r746_conf.py, r746_a.txt). A radius-0 replacement changing only the statuses of p's own four vectors exists in 115406 (99.3%); in 778 others statuses of neighbouring vectors must change too. All 40 configuration types with a non-local outcome also occur with a local outcome, so the outcome is not a function of this local configuration; a finite local case analysis at this granularity cannot prove C714.

## F090: "every rank-2 group takes its non-degenerate cell" (round 749)

Call a cell of a rank-2 group p degenerate if its b- or c-vector is supported exactly on {j_p} (Lemma S: at most one
cell of p is degenerate). In R165 (one rank-2 group) p can always take its non-degenerate cell. With several rank-2
groups the rule (every rank-2 group takes its non-degenerate cell when it has one; typed groups as in R158) fails:
d = 5, 4 of 37 solutions with three rank-2 groups (458 of 458 with two succeed); d = 6, 1 of 155 with two (8 of 8 with
three succeed) (experiments/s22/r749_rule.py, r749_e.txt, r749_f.txt). 1012 of 1027 (d = 5) and 318 of 334 (d = 6)
rank-2 groups have a degenerate cell. So with interacting rank-2 groups the degenerate cell must sometimes be taken;
the 2-SAT of round 749 cannot be replaced by this greedy rule.

## F091: rule V3 (non-degenerate cell for every rank-2 group off owner cycles) is false (round 751)

Explicit tight support, d = 3 (experiments/s22/r751_obs.py): cells (group, b, c) = (0,0,0), (0,1,1), (1,0,2), (1,2,3),
(2,3,0), (2,4,2); indices i = 0 (p = group 0), j = 1 (p' = group 1 = owner of j), k = 2 (q' = group 2, typed b). The
four rules admit a reduced solution with p on {i, j}, p' on {j, k}, x = (0,0,0) with both vectors on <e_j>, y = (0,1,1)
on <e_i>, b_y' = b_x and c_y' on {j, k} for y' = (1,0,2), and x' = (1,2,3) with c-vector on <e_k> (degenerate for p').
The support's only PIMs are {(0,1,1), (1,2,3), (2,3,0)} and {(0,1,1), (1,2,3), (2,4,2)}: p' must take its degenerate
cell x'. So in an owner chain the owner p' cannot always take its non-degenerate cell (this is the obstruction predicted
in the round 751 note: with p' on y', q' would have to take c_x or c_y').

## F092: plain zero-pattern relaxation of (A,B,C).T = <r> is vacuous (round 759)

The relaxation "for each (k,l,m) the cell terms A[k,a]B[l,b]C[m,c] have at least one nonzero term if k = l = m and never
exactly one nonzero term otherwise" (sound over every field) is satisfiable at r = nu_ind + 1 on every sampled tight
connected two-cell-group support: d = 3: 732 of 732 (all with nu_ind = 2, i.e. r = d, the full case); d = 4: 96186 of
96186 (r = 3 or 4) (experiments/s22/r759_patK.py, r759_a.txt, r759_b.txt). Normalizing A on r columns to the identity
pattern (r759_patK2.py, r759_c.txt, r759_d.txt) changes nothing: 732 of 732 and 77768 of 77768. So even in the full case
the rules used for Lemma F (R154 case structure from diagonal, independent group matrices) carry the information; a
pattern-level Lemma K needs an analogue of R154 derived from the rank structure, not a generic pattern relaxation.

## F093: merging the two groups of the codimension-one |K| = 1 case does not reduce Lemma K to Lemma F (round 760)

With A = [I | e_k] the groups p_k and q act as one group G producing slice k, so the support Z' obtained by merging the
a-values p_k and q has a full restriction. But Z' has a 4-cell group, outside the degree-2 hypothesis of Lemma F, and
indeed Lemma F fails there: over F2 (experiments/s22/r760_merge.py, r760_c.txt, r760_d.txt; 1024 and 1104 |K| = 1
cases) the merged support is tight without PIM in 18 and 35 cases, e.g. Z' = {(0,1,2), (0,2,3), (0,3,1), (1,0,2),
(2,1,0)} (r = 3, group 0 with three cells; no PIM by inspection), from Z = {(0,2,3), (0,3,1), (1,1,2), (2,0,2),
(3,1,0)}. Also Z' is not tight in most cases (888 and 951). Side result: Lemma F needs value-degree 2 in the
a-coordinate as well.

## F094: image-level deletion in codimension one covers only about 40% (round 761)

Codimension one, |K| = 1, normal form A = [I | e_k] over F2: the restricted slices are E_ll (l != k), X = M_{p_k} and
Y = M_q with X + Y = E_kk. Any deletion that only post-composes the current restriction (new A, and B, C replaced by
P B, Q C) needs Q(<r-1> + e_k (x) X) = r (delete q) or Q(<r-1> + e_k (x) Y) = r (delete p_k). Exact F2 tests
(experiments/s22/r761_sub.py, r761_e.txt, r761_f.txt): this holds in 495 of 1245 and 463 of 1181 hard |K| = 1 cases
(about 40%). Special cases: the pivot trick (shears from coordinate k, X vanishing outside row and column k, X[k,k] != 0)
covers 163 of 959 and 158 of 931 (r761_pivot.py), the extended pivot (only off-diagonal entries outside row/column k must
vanish, diagonal ones are absorbed by mixing A) 361 of 1014 and 342 of 952 (r761_pivot2.py). In the other cases Lemma K
holds only with B, C changed beyond the restricted image: the group tensors T_{p_l} carry information that the slices
E_ll forget, consistent with the radius-1 and radius-2 absorptions of C716. A structure lemma for the merged pair must
therefore be stated for the group tensors (cells and value vectors), not for the restricted slices.

## F095: pattern rules for |K| >= 2 in codimension one (round 766)

With the Sylvester rule (R174) for each merged pair, the virtual-pair rule (N_m M_{p_l} - N_l M_{p_m} diagonal on
{l, m}) and a shared-plane rule (if two pairs use the same low-rank side and q's two vectors on that side have different
nonempty supports, all vectors of p_l, p_m, q on that side are supported in {l, m}), the |K| >= 2 normal forms remain
pattern-satisfiable on every sampled tight connected d = 4 support with nu_ind = 2 (experiments/s22/r766_rule3.py,
r766_e.txt: 3438 of 3438); at d = 5 they are unsatisfiable for |K| = 2 on 49 of 481 (r766_f.txt). |K| = size of the
unique circuit of the A-columns minus one, so it is intrinsic to the restriction; the |K| >= 2 case needs a genuinely
different argument (or exact algebra on the circuit groups jointly).

## F096: ERROR in rounds 759-766: the codimension-one normal form A = [I | N] is not without loss of generality (round 767)

From (A, B, C).T = <r> with A_R invertible (R = the r groups other than q) and a_q = A_R N one gets
sum over p in R of a_p (x) (M_p + N_p M_q) = <r>, hence M_p + N_p M_q = D_p := sum_k (A_R^{-1})[p, k] E_kk: a DIAGONAL
matrix, the D_p forming a basis of the diagonal matrices (as in Lemma F), NOT the single unit E_pp. Replacing A by
A_R^{-1} A does not keep the target equal to <r> (only monomial changes of the a-coordinate do). Rounds 759-766
imposed M_{p_l} = E_ll (l not in K) and M_{p_l} + N_l M_q = s_l E_ll (l in K); this is a special case (A_R monomial),
so:
- invalid as proofs: the |K| = 1 certification of round 763 (CEGAR) and the R174 consequence of round 766 (|K| = 1
  pattern-unsatisfiable on sampled supports); they only exclude restrictions with A_R monomial for the chosen basis;
- invalid: the image-level deletion analysis of F094 (it modelled the other slices as E_ll) and the merging argument of
  F093 (the merged support's restriction is not full in general); the F2 statistics computed from actual restrictions
  (|K| distribution, deletable group inside the circuit, M_q structure) remain valid data;
- still valid: the Sylvester rule itself (R174 as a lemma about M_p + N M_q = s E_kk), and the reformulation of
  codimension-one Lemma K as "Q(Z) = d - 1 implies nu_ind(Z) >= d - 1" (round 760), which did not use the normal form.
The F2 data of round 767 (r767_k2data.py) exposed the error: pairs (p_l, q) with neither side parallel outside l occur,
which R174 forbids for s E_ll targets; with the correct targets D_l (diagonal, possibly of rank >= 2) nothing forbids it.
Correct setting for the next rounds: M_p (p in R, p not in the circuit) diagonal with the R154 cases (rank 1 typed or
rank 2 on two indices), M_p + N_p M_q diagonal for p in the circuit, all D_p independent; this is Lemma F's structure
with one extra group q mixed into the circuit groups.

## F097: "Lemma F with merged groups and relaxed inducedness" is false (round 769)

Test (experiments/s22/r769_merge.py, r769_merge2.py): random tight connected two-cell-group supports Z with d = 4; for
every pair {p, q} merge the a-values; if the merged support Z' has a full restriction over F2 (so Q(Z) >= d - 1), ask
whether Z - G_p or Z - G_q has a PIM (an induced matching of Z of size d - 1 missing p or q). Results: 27440 yes, 76 no
(r769_a.txt); further runs 18609 / 68 and 18548 / 60 (r769_c.txt, r769_d.txt). In all 128 failures of the latter runs
both remaining groups are deletable (Z - G_g has a PIM) and both share a value with p or q; nu_ind(Z) = 3 in every checked
failure (so no counterexample to C642). One failure was also found at d = 5 (r769_b.txt, run cut by the time limit).
Example (d = 4, pair (0, 2)): {(0,1,2), (0,3,0), (1,0,2), (1,2,0), (2,0,3), (2,4,1), (3,1,1), (3,2,3)}.
So in the |K| = 1 case the deletable group need not lie in the circuit {p, q}; Lemma K's deletion is not local to the
circuit, in line with the radius-1 absorptions of C716.

## F098: exact codimension-one checks without independence of the diagonals (rounds 775-776)

The full exact check (r775_cegar.py, r776_cegar.py) imposed M_p + N_p M_q = D_p diagonal and M_g diagonal with nonzero
SDR entries, but not that the diagonals D_p, M_g are linearly independent. This relaxation can be feasible on patterns
that are infeasible for Lemma K: r777_dump_4_171_1 has an exact relaxed point with D_1 = D_2 (r777_explicit.py), while
with the independence determinant added the check is infeasible (306 s). Fix: r778_cegar.py multiplies the determinant
of the matrix of diagonals into the Rabinowitsch product. No false counterexample had been reported (all relaxed full
verdicts were timeouts or infeasible), but timeouts on relaxed systems are expected and do not indicate hardness.

## F099 (round 798): numerical search for dense full-circuit solutions of R186

Real least-squares (scipy, random starts) on the X-eliminated R186 system of the seed-191 support, all coordinates free.
Without a determinant constraint every converged solution (residual below 1e-13) was degenerate (R186 determinant at
most 3.4e-23, some coordinate or X entry near 0), which is consistent with infeasibility of the dense pattern but proves
nothing. With a Rabinowitsch term det * s = 1 and unit-norm value vectors the residual stalled near 1e-3 both on this
support and on a control support, so the experiment does not separate feasible from infeasible supports: inconclusive.

## F100 (round 810): a support bound for diagonal perturbations in R194

Hoped: if A has rank <= 2 and rank(A + diag(tau)) <= 2 then tau has at most two nonzero entries unless A is special, which
would reduce the d >= 5 case of R194 to the diagonal case K0 = 0. False in characteristic != 2: A = [[I,I],[I,I]]
(2 x 2 blocks, rank 2) and tau = (a, b, -a/(1+a), -b/(1+b)) give rank(A + diag(tau)) = 2 by the Schur complement
(checked for tau = (1,1,-1/2,-1/2)). What survives is the structure of R195. The F_2 exhaustive checks remain the route at d = 5.

## F101 (round 811): geometric rank for the d = 5 types

Hoped: GR(T) <= 3 for some d = 5 type, which would give Q < 4 over every field (Q <= GR). Point counts of
V = {(x, y): T(x, y, .) = 0} over F_2, F_3, F_5 (experiments/s22/r811_gr.py) give log_p |V| = 7.15, 6.58, 6.16 on a
10-dimensional ambient space (types 1-5, 7, 9, 10; 7.27, 6.73, 6.33 for types 6, 8), decreasing towards dim V = 6, so GR = 4
for every pairing of legs. Heuristic (point counts, not a proof), but it shows the geometric-rank bound does not decide d = 5,
as R189 already showed for the Segre type at d = 4.

## F102 (round 814): essential deletions for C642

Idea: removing the cells of one value v of one leg removes one slice, so Q(T) <= Q(T - v) + 1 over every field (from a
restriction of T to <q>, the same maps send T - v to <q> - u (x) M; a map on the first leg killing u and deleting one
index gives <q - 1>). Hence C642 for T follows from C642 for T - v whenever nu_ind(T - v) = nu_ind(T) - 1 ("essential"
value). If every R136 instance reduced by essential deletions to nu_ind <= 1 (R135) or to nu_ind = number of values of
a leg, C642 and order-3 hardness would follow. Test (experiments/s22/r814_ess.py, exhaustive search with memo): the
smallest R136 gadget (one clause, 13 cells, nu_ind = 6) admits no such chain (91 subproblems explored). The route is
closed for the R136 family; the deletion inequality itself stands.

## F103 (round 815): slice-level deletions and geometric rank on the R136 gadget

(a) Extending F102: removing a single cell or all cells of one value changes T by a tensor of slice rank 1, so
Q(T) <= Q(T - S) + 1; the search over such moves with nu_ind dropping by one each step, down to nu_ind <= 1, the
flattening bound, finds no certificate on the one-clause gadgets (x1 v x2 v x3), (x1 v x2 v -x3) (13 cells, nu_ind 6)
or on the two-clause instance (26 cells, nu_ind 12) (experiments/s22/r815_ess2.py). The nu_ind ILP used here agrees
with the brute-force definition on 300 random degree-2 supports (r815_val.py).
(b) Geometric rank: an exact algorithm for GR in characteristic 2 on supports with every value in <= 2 cells
(r815_grexact.py: for x supported on S the slice matrix is a weighted y-z graph of paths and even cycles; paths have
full matching rank, a cycle is singular on a binomial hypersurface; dim V = max over S and cycle sets K of
|S| - rank(W_K) + n_y - rank_S + |K|), validated by exact F_2 point counts (gadget 2312 = 2312; Segre 58 = 58) and by
GR = 3 for the Segre type (R189) and <2,2,2> (KMZ). For the one-clause gadget GR_char2 = 7 = nu_ind + 1, the slice cover
number, while Q_F2 = 6 (r644_q.py). So Q < GR on the gadget, and no GR-based argument gives C642 on the R136 family
(in characteristic 2). As at d = 4 (R190, R191), the proof has to see below geometric rank.

## F104 (round 819): leg-split subadditivity

Idea: generalise R199 to deficiency: if T = T^(1) + T^(2) + T^(3) with T^(l) supported on slices of leg l, then
Q(T) <= Q(T^(1)) + Q(T^(2)) + Q(T^(3)). With a decomposition placing each clause cell in a non-full leg part (the R200
obstruction) this would bound multi-clause R136 instances. False in general: for a direct sum T (+) S, put T in leg 1
and S in leg 2; then the statement says Q(T (+) S) <= Q(T) + Q(S), contradicted by the non-additivity of subrank
(Derksen-Makam-Zuiddam, JLMS 2024: generic T, S with Q(T), Q(S) <= sqrt(3n - 2) and Q(T (+) S) >= n). So any such bound
must use the 0/1 tight structure. Combinatorial side (experiments/s22/r819_split.py, local search): with B = sum of
nu_ind of the three leg parts, min B = nu_ind = 6 on the one-clause gadget, but the best found on the two-clause
instance is 14 > nu_ind = 12 and on an unsatisfiable 8-clause instance 55 > 47 (search not exhaustive; annealing timed
out). So even granting subadditivity on the class, a leg-split bound with Q(part) = nu_ind(part) is not evidently tight.

## F105 (round 822): queue item 3 closed after its 10-round budget (rounds 813-822)

Goal: a general lemma giving C642, or at least (H_F), on the R136 family. Proved: slice-deletion inequality; R198
(rigidity), R199 (cover-tight splitting), R200 (one-clause gadget over every field), R201 (conditional theorem from
(H_F)). Failed: essential/slice-level deletions (F102, F103a), geometric rank (F103b), leg-split subadditivity (F104).
Open: (H_F) and the wasted-parts conjecture W_k (OPEN_PROBLEMS). Last test (experiments/s22/r822_cond.py): over the
structured decompositions (cycle parities x clause legs) the combinatorial condition C_k ('every removal of k parts
leaves a leg part without a perfect induced matching') holds for the one-clause gadget with k = 0 (14 of 24
decompositions; consistent with R200) but no k = 1 (correct: Q = q - 1 there), and for the satisfiable two-clause
instance with k = 1 (6 of 72) but not k = 2 (correct: Q = 12 = q - 2). So W_1 plus Lemma F plus R199 would give Q = 12
for the two-clause instance over every field. Not a failure of the route; the budget ended. Decision: item 3 stands as
'conditional theorem R201, base case R200, waits for audit'; W_k becomes a new subgoal (queue item 5).

## F106 (round 823): the image version of the wasted-parts lemma is false

W_1 would follow from: if <r> = Y_1 + ... + Y_{r+1} with each Y_s of slice rank <= 1, then Q(<r> - Y_s) = r for some s.
False already for r = 2: exhaustive enumeration over F_2 (1062 decompositions, 63 with no such s) and F_3 (27100, 1368)
(experiments/s22/r823_img.py; e.g. over F_2 the decomposition printed first there). [auditor note, run 187: reproduced
independently; 1062 and 27100 count unordered pairs {Y_1, Y_2} with Y_3 determined, so a multiset {Y_1, Y_2, Y_3} is
counted up to three times; as multisets: 354 decompositions, 21 without a redundant term over F_2, and 9060, 456 over
F_3. The conclusion is unchanged. audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, pass 5.] So a proof of W_k must use the
freedom of T before restriction (the parts are coordinate slices of T), not only the image decomposition of <r>.

## F107 (round 823): per-leg perfect matchings are too weak for unsatisfiable instances

The combinatorial condition C_k of OPEN_PROBLEMS 'W_k' only asks each leg part of the remainder to have a perfect
induced matching (what R199 + Lemma F give). For the unsatisfiable 8-clause instance (q = 56, t = 48) (H_F) needs
C_8, i.e. every structured decomposition... at least one with minimum removal >= 9. ILP over 1500 of the 52488
structured decompositions (experiments/s22/r823_ck.py, validated on the 1- and 2-clause instances against
r822_cond.py): the maximum of the minimum removal is 6. So W_k + R199 + Lemma F alone cannot give (H_F) on this
instance (for these decompositions); a gluing statement across legs ('mixed Lemma F', COVER_RIGIDITY note) is needed
in addition.

F107 update (round 825): full run over all 52488 structured decompositions of the unsatisfiable 8-clause instance
(experiments/s22/r825_ck_full.txt, 713 s): the maximum of the minimum removal is exactly 8, one short of the 9 needed.
So no structured decomposition gives (H_F) there from per-leg conditions alone; confirmed exhaustively for this family
of decompositions.

## F108 (round 829): the R200 obstruction is a 4-cycle phenomenon; item 5 closed early

The 5-cell core X of R200 (z, the attachment c5 and the cells c4, c6, c7 of its 4-cycle) is not full because the
4-cycle closes (c4 and c7 share a leg-2 value). For a longer cycle the corresponding piece is an open path; the open
version X' = [(0,0,0),(1,1,1),(1,0,2),(2,2,2),(2,3,3)] has a perfect induced matching {z, c4, c7} and Q_F2(X') = 3
(full), while Q_F2(X) = 2 (checked with experiments/s22/r572_subrank.py). So for R136 instances with variables
occurring more than once (cycles of length >= 8) no local 5-cell obstruction exists; any proof must use the whole cycle,
as the gap-counting argument of R136 does. For degree-<=2 cell graphs mixed Lemma F contains the open odd-cycle
question (Q(C_{2k+1}) <= k for all colourings, F057/C584), and R199 alone does not settle even the triangle W.
Decision (round 829): close queue item 5 after 7 of its 10 rounds with the partial result (R198, R199, R202, R203,
mixed Lemma F and read-off conjectures with 226 F_2 cases), and start item 6 (audit-support packages) in round 830.

## F109 (round 835): gap A1 in the written proof of Lemma F

The shielding lemma 3.3 (iii) of proofs/LEMMA_F_PROOF_CLAUDE.md fails to cover the case where the typed group
g = q_{q_p} shares values with the j-cell of p and with q_p (finding A1, round 834). The configuration occurs (27876
models at d = 5, 25610 at d = 6 counting any g; 1120 models at d = 5 with g free, the case of the segment lemma,
experiments/s22/r836_a1b.py), RC5 still works in all of them, and in 103 of the 1120 the j-cell's other partner is a
typed group of the opposite type (the uncontrolled case), but Lemma 5.1 and the
assembly step 'rank-2 and typed groups interact only through owners' are not proved in this case. Lemma F's status:
statement supported by all-model checks (d <= 6) and the d <= 6 computer proofs (R160, R173); the general written proof
needs a repair of this case (planned: show that the R158 orientation of the typed groups can be chosen so that the
j-cell of p is not surrounded, or extend RC5 with a rule for g).

F109 update (round 839): A1 is located in the first sentence of Lemma 4.2 (R168). The extended killer rule repairs the
child's j-cell but moves the same kind of gap to the owner's unpicked cell w (its third value may be shared with a
typed group of the opposite type). Needed: a compatibility lemma between the R158 orientations of H_b and H_c across
opposite-type sharings. Lemma F remains computer-verified for d <= 6 only.

## F110 (round 840): Rule A1-R and the extended killer rule are false as stated

Exact test on all A1 models with free g at d = 5 (experiments/s22/r840_ext.py, 15110 supports): (i) Rule A1-R (g picks
its cell away from p's j-cell value) fails in 1 of 65 dangerous models: a PIM consistent with the RC5 rank-2 choices
exists there, but only with g picking toward p's j-cell (the round-837 sample of 64 had no such case). (ii) The
extended killer rule (r = q_p takes w-bar, g takes its away cell, other rank-2 groups by RC5, typed groups free) admits
no PIM in 491 of 2175 A1 models. So the repair of A1 cannot fix g's or r's choice. In all 65 dangerous models a PIM
exists in which the opposite-type typed group h does NOT pick the cell z sharing the j-cell's other value (Rule A1-R').
F110 update (round 841): Rule A1-R' is proved (R204); the gap F109 is closed in the written proof (PENDING AUDIT).

## F111 (round 853): the merged-group zero-pattern system does not decide K1

R207/R208 turn a codimension-one restriction into a full restriction of a merged tensor with one four-cell group W.
The zero-pattern system (unmerged groups: Lemma F rules; W: (D4), 'never exactly one nonzero product' (O4); SDR) is
satisfiable for some merged pair on all 6912 tight connected d = 4 supports with nu_ind = 2 found in a 240 s random
sample (experiments/s22/r853_merged.py), although these supports have Q < 3 wherever checked (R188, C642 data). So the
Lemma F method (zero patterns plus local rules) does not extend to K1 through merged groups; a proof of K1 needs the
rank/linear-algebra information (as F098 found for the uniform form).

## F112 (round 854): a codimension-one restriction need not point to a deletable group

Sub-claim E2 of the K1 exchange route: if some codimension-one restriction (uniform form, X != 0) has supp u = {g, h},
then Z - G_g or Z - G_h has a perfect induced matching (is full). Test (experiments/s22/r854_e2.py, F_2, d = 4, random
tight connected two-cell-group supports without a perfect induced matching, seed 8540, 480 s): 226 supports, 1315
realised pairs {g, h}; E2 holds for 1306 and fails for 9 (e.g. support [(0,2,0),(0,1,3),(1,0,2),(1,3,4),(2,2,2),(2,1,1),
(3,3,1),(3,0,0)] with supp u = {0, 1}). So an exchange lemma must be allowed to move the support of u to groups outside
it; the deletable group is not determined by a given restriction. Together with F111 this ends the attempt at K1 inside
queue item 9 (5 of 10 rounds used).

## F113 (round 859): the copy construction does not transfer W[1]-hardness of induced matching to subrank

Induced matching in bipartite graphs is W[1]-hard in the solution size. Its natural order-3 encoding is the support
{(u, v, u) : uv in E} (third coordinate a copy of the first), whose induced matchings are exactly the induced matchings
of the bipartite graph. But for T = sum_{uv in E} e_u (x) e_v (x) e_u = sum_u e_u (x) a_u (x) e_u (a_u the row of u in the
biadjacency matrix A), Q(T) = rank(A) over every field: Q is at most the rank of the second flattening, which is
rank(A), and for rank(A) independent rows a_u (u in U) the restriction selecting U in legs 1 and 3 and mapping a_u to
e_u in leg 2 gives <rank(A)>. So the algebra makes the problem easy; a fixed-order W[1]-hardness proof needs supports
where Q equals a combinatorial induced-matching number, i.e. tight-type supports (C642), and those known families have
bounded value degree (FPT). Together with the round-857 observation this closes queue item 10 early.

## F114: structure of det R on V for Q(<4,4,4>) <= 11 (route A, rounds 884-885)
Idea: at r = n^2 - n, after R215 (singular V impossible), find an obstruction in the non-singular case from the
structure of det R(Phi) = t_1...t_r (Cauchy-Binet in block minors; vanishing on rank <= n-2; rank-(n-1) locus
described by kernel/cokernel loci Y_Z, Y_X of degree n). Why it stalls: the n = 3, r = 6 restriction (Q = 6 attained)
already has non-singular V with irreducible det|_V = ade + bcf, and every property derived so far holds there; no
count separating n = 3 from n = 4 was found. Not refuted; parked.

## F115: rank-one ansatz search for <4,4,4> -> <10> over F_2 (route C, rounds 885-888)
Local search and annealing (r885_search.py, r886_anneal.py) reach q = 9 (the induced matching) but not 10; the
9-matching cannot be extended (its off-diagonal span is already the 7 unused entries); the exact SAT encoding with beta
as unknowns (r887_sat.py, symmetry breaking) cannot settle even n = 3, q = 7 (known UNSAT) in 240 s or n = 4, q = 10 in
490 s. Not a negative result; the encoding is too weak. A better formulation would eliminate beta and enumerate
inner-product patterns up to symmetry.

## F116 (round 911): closed relaxations cannot prove C642 or Lemma K
The support of <2,2,2> is a linear tight connected support with two cells per group and value degree two, with
Q = nu_ind = 2 but border subrank 3 (Strassen). Any upper bound on Q that also bounds border subrank (degenerations,
geometric rank, support/quantum functionals, torus-limit arguments with the tightness torus) is at least 3 there, so it
cannot give Q <= nu_ind on this class. This explains F053, F101. Proofs must use non-closed information (exact
restriction equations or zero patterns). Details: proofs/LEMMA_K_IDEAS_CLAUDE.md.

## F117 (round 914): torus-homogeneous optimal restrictions (idea K-I1) are C642 restated
For a tight support with injective weights, a homogeneous optimal restriction is monomial, hence an induced matching;
conversely an induced matching gives one. So 'some optimal restriction is homogeneous' is equivalent to Q = nu_ind, and
gives no leverage. Details: proofs/LEMMA_K_IDEAS_CLAUDE.md (round 914).

## F118 (round 919): the deletable group in acyclic hard cases is not determined by leaf position
Leaf conjecture (some group in supp kappa with a cell at a leaf value of the (b,c) forest is deletable) fails in 558 of 1220
acyclic hard codimension-one F2 cases; the 'inner group' variant fails in 7 of 358 (r919_leaf.txt, r919_inner.txt). The
deletable group must be found from the restriction (U, kappa), not from the forest alone.

## F119 (rounds 918-925): direct attempts at Lemma K on acyclic supports (queue item 18)
Setting: (b,c)-graph a forest, so every minor of the slice pencil S(Phi) is a monomial and rank S(Phi) = nu(F[supp Phi]).
Tried: leaf rule (false, F118); per-group features of the R151 normal form (no separation, 36 two-cell cases); single
leaf-column changes of (B, C) (6/36 hard cases become non-hard); multi-column moves (columns of one group 23/36; supp-kappa
columns 35/36; radius 1 around a group 34/36 at d = 5 and 24/28 at d = 6 with budget-limited SAT; radius 2 36/36 and 25/28),
where at d = 6 the neighbourhoods are about half of all columns, so locality cannot be tested at accessible sizes. No lemma.
What remains true and useful: the forest rank bound, and R218 (round 925), which shows that Lemma K is only needed on this
class. Details: proofs/LEMMA_K_ACYCLIC_CLAUDE.md.

## F120 (round 928): F111 persists on acyclic supports
The merged-group zero-pattern system for codimension-one Lemma K (F111) is satisfiable on 932 of 1154 tight connected
two-cell acyclic supports with d = 5, nu = 3 (r928_mergedacyc.py, r928_d5.txt). Acyclicity of the (b,c)-graph does not make
the pattern method work for Lemma K.

## F121 (round 929): rank-only certificates cannot refute near-full subrank on acyclic supports
The forest rank fact gives only the necessary condition nu_match(F minus cells of S) >= r - |S| for all sets S of groups; for
r = d - 1 it holds on all 795 (d = 5) and 9803 (d = 6) acyclic tight two-cell supports with nu_ind = d - 2 tested
(r929_rankcert.py). Since patterns alone also fail (F111, F120), a proof of Lemma K / C642 needs both kinds of information at
once. Closes queue item 19 (Lemma K on the R218 gadget class).

## F122 (round 930): pattern system plus forest rank constraints is no stronger (queue item 20)
In the merged-group full restriction of codimension-one Lemma K all group matrices are diagonal, so the forest rank bound
becomes |union of the diagonal supports of a set S of groups| <= nu_match(cells of S). Added to the r928 system
(r930_combined.py): acyclic d = 5 supports with nu = 3 remain satisfiable for some merged pair in 3057 of 3778 (r930_d5.txt),
the same proportion as without the constraint (932/1154, r928). The constraint is essentially never active (any two groups
already have matching number >= r). Item 20 closed in its first round.

## F123 (round 933): C932 false: border subrank of graph tensors is not the vertex cover number
For the triangle the R100 graph tensor is the W tensor (after relabelling), with border subrank 1, while VC = GR = 2.
Geometric rank is not tight for border subrank on graph tensors; the graph-tensor route cannot give hardness of border
subrank at order 3 (border subrank there may equal the polynomial matching number). proofs/BORDER_SUBRANK_ORDER3_CLAUDE.md.

## F124 (round 934): no route to order-3 hardness of border subrank found (queue item 22)
Graph tensors fail (F123); private-index constructions and flattenings of R219's order-4 tensors have polynomial (border)
subrank by Theorem TH with k = 2; combinatorial degenerations lack a matching upper bound on known hard classes.
proofs/BORDER_SUBRANK_ORDER3_CLAUDE.md.

## F125 (rounds 935-938): numerical search for Q(<4,4,4>) >= 10 over R (queue item 23)
Levenberg-Marquardt with a two-phase norm penalty (r936_numsub.py, r937_near9.py, r938_near9.py), calibrated on n = 3
(q = 6 found, q = 7 border-type only) and n = 4, q = 9 (exact solution of norm sqrt(27) found): for q = 10, 16 starts gave
no bounded exact solution (13 stuck one diagonal entry short, 3 border-type with norms 37-209). Evidence consistent with
Q(<4,4,4>) = 9 over R; not a proof, and say nothing about other fields. proofs/Q444_NUMERICAL_CLAUDE.md.

## F126 (round 946): certificate barrier for (H_F) and for every sandwich proof of order-3 subrank hardness
Let f be any polynomial-time map phi -> (T_phi, t) with phi satisfiable => nu_ind(supp T_phi) >= t (true for the R136
family). If for every unsatisfiable phi there were a polynomial-size, polynomial-time checkable witness of Q(T_phi) <= t-1
(a slice cover or slice decomposition of size t-1 over a fixed finite field, a rank certificate of an explicit matrix, a
bounded-size combinatorial obstruction, ...), then UNSAT would be in NP, so NP = coNP. (Standard: a promise problem with NP
witnesses on both sides is not NP-hard under Karp reductions unless NP = coNP; Even-Selman-Yacobi 1984.) Consequences:
(1) for every finite field F and unless NP = coNP, some unsatisfiable phi has sr_F(T_phi) >= t, so slice-rank or slice-cover
upper bounds cannot prove (H_F) in general (explains F102-F104 structurally; F116 excludes closed bounds such as GR,
border subrank and support functionals); (2) the "Konig route" (a support class with nu_ind = slice cover number on which
the cover number is NP-hard) cannot exist unless NP = coNP, since nu_ind >= t and cover <= t-1 both have NP witnesses.
A proof of (H_F) must therefore be uniform in phi and must not produce short refutation certificates; deletion arguments
(Lemma K) and proof-system driven arguments (item 25) are of this kind.

## F127 (round 948): the DPLL decomposition (item 25) does not localise (H_F)
The conflict inequality (C) of C947 for phi = (x x x)(-x -x -x) and rho (rho without x) is an additivity statement
Q(T_conf (+) T_rho) <= Q(T_conf) + t(rho) against all formulas rho; subrank is not subadditive in general (R138) and the
only general tool, R220, gives the slice cover 13 instead of 11 (tight supports are antichains, so sr = slice cover by
Sawin-Tao). (U) and (B) likewise contain Q of arbitrary formulas. So R222 splits (H_F) into three statements each of the
same difficulty; no local lemma results. Exact evidence is also out of reach: symmetry-broken SAT does not decide even the
13-cell gadget (r948_symsat.py). Positive residue: R221 (multiset family, independently reviewed) and the 26-cell smallest
open instance of (H_F). Details: proofs/BRANCHING_HF_CLAUDE.md Section 4.

## F128 (rounds 949-952): the subrank gain g (queue item 26) gives no new handle
R223 (g(A) = max_{n,S} [n - Q(<n> - S)], Q <= g <= sr, subadditive) is the only outcome. G1 (g(W) = 1 outside
characteristic 2) is the old C650/C647; G2 (g = sr over F2) and G3 (g <= GR) could not be tested: gain witnesses appear
only at n >= 5 with structured S, SAT times out there, and slice-rank certificates cannot filter candidates (the R138
tensor has sr_F2 = 5 > Q = 3). No theoretical handle on G3 found (R220's information-set argument uses a slice
decomposition of C; a geometric-rank version would need a restriction built from the variety {C(x, y, .) = 0}, which has
no linear structure in general). Details: proofs/SUBRANK_GAIN_CLAUDE.md.

## F129 (round 958): the characteristic-2 parity bound pq does not give (H_F) (queue item 28)
On the unsatisfiable 26-cell conflict gadget (x x x)(-x -x -x) (R221; t = 12, nu_ind = 11), pq >= 12 = t: an
alternating class of the variable cycle is a set of 12 coordinate-disjoint cells whose box contains one extra support
cell and exactly one transversal (r958_pq.py, r958_detail.py). So Q <= pq (R227) cannot certify Q <= t - 1 on
unsatisfiable gadgets; the boxes of independent sets of the cell graph are too sparse for parity cancellations. Item 28
closed in its second round. General version (round 961, from the paper referee): for every formula and all nonzero
coefficients the even-position cells of all variable cycles form a box with a unique transversal, so pq >= t always
(papers/term_rank_char2.tex, Proposition on limitations). Round 973: the unique-transversal box gives a single nonzero term over every field, so the characteristic-p
parameters of R229 (hq^{(p)}_f and min_f nu^{(p)}_f) are also >= t on every Z(phi); the barrier persists in every
characteristic. Small data (experiments/s25/r973_hqp.py, F_3, 3x3x3, 25 samples, 9 undecided): among 10 decided samples
with Q < min_f nu^{(p)}_f, min_f hq^{(p)}_f = Q in only 1, so the finer parameter rarely closes the gap.

## F130 (rounds 962-966): graph tensors beyond characteristic 2 (queue item 30)
C572 (Q(T_G) = nu(G) over every field) reduces by R228 to disjoint unions of factor-critical graphs, which needs the
factor-critical case and additivity over direct sums. The available tools leave an additive slack of one: slice deletion
(R220) and R220 with sr(ear) = k/2 + 1 give Q(T_G) <= Q(T_{G'}) + k/2 + 1 for an odd ear with k interior vertices, and
the one-free-factor determinantal bound m_f is not tight already for the triangle (m = 2 > nu = 1). Exact SAT over F3
(r963_gfp.py, r966_fc.py) decides only graphs with at most 6 vertices (all Q = nu: triangle, C5, three 5-vertex
factor-critical graphs, the prism via one deletion); 7-vertex factor-critical graphs and unions with 8-10 vertices time
out at q = nu + 1 (60 s each). Numerically over R the prism has Q = 3 (r964_lm.py). Item 30 closed in its fifth round.

## F131 (rounds 980-982): algebraic refutations of the restriction system do not escape F126 (queue item 34)
Nullstellensatz / polynomial-calculus / Positivstellensatz refutations of (A x B x C)T_phi = <t> are complete and not
closed (so F116 does not apply), but any family of polynomial-size refutations is an NP witness: a degree-d refutation
over Q of a system with 0/1 data is a solution of a polynomial-size linear system with small integer entries, so by
Cramer's rule it has polynomial bit size and can be verified in polynomial time; a refutation over any F_p certifies
infeasibility over the algebraic closure, hence Q < t, hence (since satisfiable phi have Q >= t over every field) that phi
is unsatisfiable. So constant-degree refutations for all unsatisfiable phi would put UNSAT in NP (NP = coNP); only
superpolynomial-size (growing-degree) refutations remain, i.e. uniform non-certificate arguments, as in F126.
Scope (round 1054, after the second AI audit run 51): the transfer is proved for Nullstellensatz and for polynomial
calculus (degree-d PC refutability over a fixed field is decided in time n^{O(d)} by the degree-bounded Groebner
algorithm of Clegg-Edmonds-Impagliazzo 1996, so constant degree even gives UNSAT in P), and for any proof system whose
size counts bit size; it is NOT proved for constant-degree Positivstellensatz / sum-of-squares refutations over R,
where bounded degree need not give polynomial bit size. This affects only real subrank: Q_C < t and Q_{F_p-bar} < t
are certified by Nullstellensatz (Hilbert), so the C and F_p statements are unaffected. Data: the
smallest degeneration gap <2,2,2> -> <3> (Q = 2 < border subrank 3) has no Nullstellensatz certificate with multiplier
degree <= 4 over F_32003 (experiments/s26/r981_ns.py, 2467530 Macaulay columns; controls correct), although R191 proves
infeasibility in a page. Item 34 closed in its third round. Details: proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md.

## F132 (round 1075): slice-code amplification cannot reach the Raz regime (queue item 40)
The code argument (slice space of minimal slice rank D gives an [r, k, >= D]_q code) yields rank >= N_q(k, D), and by
Gilbert-Varshamov N_q(k, D) <= (g_q + o(1)) max(k, D) with g_2 = 4.4035, g_3 = 3.5530 (monotonicity of
delta / (1 - H_q(delta))). Iterated over the order this gives at most g_q^{d-2} n = n^{1+o(1)} for d <= log n / log log n,
far from the n^{d(1-o(1))} that Raz needs. Useful only for linear constants at order 3 (mu_2(n) >= 3.52n - o(n)).
Details: proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md, Section 4; experiments/s27/r1075_gv.py.

## F133 (round 1077): slice substitution with a dimension-bounded final step cannot pass 3n (queue item 40)
A substitution certificate gives rank(T) >= (3n - a - b - c) + min over restrictions of f(residual), the minimum over all
restrictions to an a x b x c residual (the substitutions are chosen by the decomposition). If f is bounded by the largest
residual side (flattenings, single-slice arguments), the bound is at most 3n; this is why AFT stops at 3n - Theta(log n).
Field multiplication passes 3n only over F_2 through the code argument (F132); over a field containing F_{2^n} it has rank
exactly n (the algebra splits), and over F_{2^m} with gcd(m, n) = 1 the cited mu_q bounds give about 2n to 3n (audit run 55). Passing 3n field-independently inside this scheme needs Q2': an explicit tensor whose restrictions
(id x beta x gamma)T to n x t x t, t = O(sqrt n), all have rank >= (1 + eps) n + 2t (true for random tensors by counting;
a rigidity-type problem). Details: proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md, Section 7.

## F134 (rounds 1078-1080): joint-support arguments do not give a linear gain over the code bound for mu_2(n) (queue item 40)
The tight-support lemma (R236: weight-n supports of the A-code are information sets of the B- and C-codes) constrains only
words of weight exactly n. Once r >= N_q(n, n+1) the three codes can have distance n+1 and only the weak condition
"every support contains an information set" remains, which near-random codes satisfy. Data: N_2(n, n) = 3, 6, 8, 13
(n = 2..5), N_2(5,6) = 14, N_2(6,7) = 17. So the method gives additive O(1) gains (as at n = 4, mu_2(4) = 9 > 8), not
(3.5276 + eps) n. With F132 and F133 this closes item 40. Details: proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md, Sections 8, 9.

## F135 (round 1085): weight-profile counting does not force tight supports for <3,3,3> over F_2 (queue item 42)
With the slice-rank-weighted code constraints wt(X) >= 3 rank(X) and total length r, the LP relaxation of "minimise the
number of rank-one X with A-weight exactly 3" has optimum 0 for r = 19, 20, 22 (the integer program found no feasible point
in 150 s). So the tight-support lemma cannot be triggered by counting alone; joint B/C constraints or substitution are
required. Details: proofs/MATMUL_333_F2_CLAUDE.md, Section 4; experiments/s29/r1085_profile.py.

## F136 (round 1086): plain span search and joint supports cannot reach R(<3,3,3>) >= 21 over F_2 (queue item 42)
An exact engine (add rank-one matrices to a canonical subspace until its dimension is r, check it is spanned by rank-one
elements) reproduces R(<2,2,2>) = 7 over F_2 but needs 11 additions among 261121 rank-one matrices for <3,3,3>; with F135
(counting forces no tight supports) our joint constraints add nothing to a restriction-class backtracking engine such as
Wang's, which already gives 20. Item 42 closed. Details: proofs/MATMUL_333_F2_CLAUDE.md, Section 5.

## F137 (round 1093): no threshold-3 subrank criterion for general 3 x 3 x 3 cores over Q from the threshold-2 technique (queue item 44)
The R237/R238 witness technique (rank-one roots of a 2-dimensional slice pencil, discriminant a square) has no working
analogue at threshold 3: a <3>-restriction of a 3 x 3 x 3 core needs a 3-dimensional slice space whose determinant cubic
splits into three independent rational linear forms with rank-one slices on the three lines, and the cubic-form and
pencil data do not reduce to one squareness-type test (cubic fields already give Q_Q = 2 < 3 = Q_C, round 1089; the
Q-versus-C gap is unbounded, R239). What was obtained instead is the exact answer for multiplication tensors of etale
algebras with at most two factors (R239, R240) and exhaustive F_2 evidence for the additivity conjecture C1090 (F_4^3:
Q = 3, size 4 refuted exhaustively with orbit pruning, experiments/s30/r1093_f4cube.py; larger m >= 3 cases time out).
Item 44 closed at round 1093 (6 of 10 rounds used). Details: proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md, Sections 4-8.

## F138 (round 1103): block restriction plus counting is capped at N^(5/2) gates and N^(7/2) wires for Clique (queue item 45)
For an address function that is a projection of K-Clique on N vertices, the Kane-Williams-type argument (random block
restriction, then counting LTF o LTF circuits on the k live bits against a random truth table) gives at most
T sqrt(L) polylog gates and T L^(3/2) polylog wires: the one-block shrinkage 1/sqrt(L) is tight (majority on one block),
T <= C(N,2) + N (every truth-table bit is an input), and kL <= N + k (DNF ceiling, R241 Lemma 2). R245 (gates) and R248
(wires) reach these caps up to polylog factors, so further progress for Clique needs depth >= 3 or a different restricted
object. Item 45 closed. Details: proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, Section 13.

## F139 (round 1107): the block restriction cannot shrink the middle layer of depth-three threshold circuits (queue item 46)
For one block of length L, a middle LTF over m bottom LTFs (staircase [sum >= c_r] at m consecutive levels with alternating
weights; parity for m = L + 1) is non-constant after the restriction with probability ~min(1, m sqrt(2/(pi L))), exactly
computed for L up to 4096 (experiments/s31/r1107_staircase.py), while each bottom gate survives with probability
<= sqrt(2/(pi L)). So the middle-survival bound of R251 (fan-in times bottom survival) is tight up to constants and no
fan-in-free middle lemma holds; depth-three bounds from block restriction plus counting stay at the R250/R251 trade-offs
(total size N^(5/4)/polylog for Clique). Details: proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, Section 17.

## F140 (round 1110): projections of known high-threshold-degree families give thrdeg(Clique) <= ~N (queue item 47)
A projection of g into K-Clique on N vertices forces log DNF(g), log CNF(g) <= N and at most C(N,2) + N variables. Parity
attains thrdeg N (R252). Minsky-Papert, XOR compositions, Sherstov's depth-k formulas and Sherstov-Wu's AC0 functions
(read from abstracts) all have threshold degree at most about the logarithm of their DNF or CNF size, so the constraint
caps them at about N (Minsky-Papert even at N^(2/3)). An N^(1+delta) lower bound for Clique needs a function with
threshold degree exceeding the logarithm of its DNF and CNF sizes; none is known to us. Item 47 closed. Details:
proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, Section 3.

## F141 (round 1113): explicit linear circuit lower bounds for SAT under encodeCNF are tied to the 5n frontier (queue item 48)
Exact minima at small lengths (5 gates at n = 6, 7 at n = 8, round 1112) equal the trivial n - 1 bound; a literal of
variable 0 costs 4 encoding bits for one polarity data bit, so the gate-elimination charge of 5 gates per essential
input (the best explicit bound known in U2) gives exactly pequalnp's ratio 5/4; marker substitutions that kill
membership end the induction and add about one gate each. Beating 5/4 requires beating the 5n frontier per data bit,
a constant-level problem with no leverage on superpolynomial bounds. Item 48 closed. Details:
proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md, Section 3.
Note on F140 (round 1115, after audit run 60): the CNF half of R241 Lemma 2 is false (K-Clique has exponentially large minimum CNF), so the projection constraint is "log DNF(g) <= N" only; F140's conclusion is weaker than stated (it relied on the CNF bound for Minsky-Papert type functions) and is to be read as heuristic.

## F142 (round 1116): edge-stored address compositions cannot give formula bounds for Clique beyond M^2 by shrinkage (queue item 49)
For x[b(g_1(a_1), ..., g_k(a_k))] projected into K-Clique on N vertices: the DNF half of R241 Lemma 2 gives
sum_i log DNF(g_i), sum_i log DNF(not g_i) <= N; a block survives a p-random restriction with probability <= p I(g_i), and
Boppana's bound I(g) = O(log DNF(g)) forces p >= Omega(k/N); with T <= C(N,2) + N, shrinkage yields at most
T/p^2 = O(N^4/k^2) = O(M^2) (De Morgan) and O(M^(3/2)) (B2), which R253/R254 attain up to polylog. Item 49 closed.
Details: proofs/CLIQUE_FORMULA_CLAUDE.md, Section 3.

## F143 (round 1119): edge-based dichotomies for CLIQUE do not obviously keep half of the inputs per NOT gate (queue item 50)
In the general first-NOT dichotomy (outcome A: F(h, .) on P2 for an adversarial k-free h on P1; outcome B: F(., 0) on the
P1-domain D), keeping half of the inputs in outcome B forces D to contain all k-free graphs on about n/2 pairs; an adversarial
h with (k-1)-cliques then turns outcome A into an OR of small terms (polynomial monotone size). Restricting H to forbid large
cliques shrinks D back to the vertex-split regime (a quarter of the inputs, R255). No proof that a factor 4 is forced; the
factor-2 gap of R255 to Fischer's bound remains open (C1118). Details: proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md, Section 4.

## F144 (round 1120): the constant 1/2 in R255 is optimal within the restriction method (queue item 50)
Lemma S: for edge-disjoint sub-hosts G1, G2, outcome A restricts to CLIQUE on G2 for every k-free h <= G1 iff every k-clique
of G1 u G2 is one-sided (brute-force check: 180/180 agreements). Lemma T: two edge-disjoint complete sub-hosts of K_m share
at most one vertex (complete k-partite hosts: at most one part index), so each NOT gate at best halves the vertex count.
Hence with outcomes of the form "CLIQUE on a complete (multipartite) sub-host" at most (1/2) log2 n - O(log log n) NOT gates
can be handled; graded families H only lower k. Going beyond needs sparse hosts with monotone lower bounds or a different
treatment of outcome A. Details: proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md, Section 5. F143 wording: see Section 5 correction.
Note on F144 (round 1121): the optimality claim holds only for splits whose hard parts are complete (multipartite) sub-hosts; unions of edge-disjoint complete sub-hosts without cross cliques (block hosts) escape Lemma T and give (3/4) log2 n (R256).

## F145 (round 1123): halving-type arguments stop at log2 n - log2 log2 n NOT gates (queue item 50, C1122)
Every argument that eliminates NOT gates by restrictions each halving the free part (R255-R258, Jukna-type arguments)
ends with a monotone instance on r <= n/2^T variables; since monotone functions on r variables have monotone size
<= r 2^r, superpolynomial bounds need r = omega(log n), so T <= log2 n - log2 log2 n - omega(1) (Lemma F). Within OR
compositions the residual is (1/alpha) log2 log2 n with alpha the best explicit monotone circuit exponent (CKR: 1/2).
Also: using the CKR clique bound inside blocks does not improve R257, because Lemma E' needs k >= C (log m / log R)^3.
The last log log n NOT gates up to Fischer need a non-halving argument. Details: proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 8.

## F146 (round 1126): restriction-and-halving is a self-reduction for negation-limited lower bounds (queue item 51)
Lemma G: L_{t + log2 N}(OR_N o g) >= L_t(g) - log2 N, and L(g) <= L(OR_N o g) <= N L(g) + N. With Fischer's
log2(n+1)-negation simulation, "OR_N o g needs superpolynomial size with log2(n+1) - c NOT gates" is exactly "g needs
size n^(omega(1)) with about log2(r+1) - c NOT gates" (n = N r): the same problem at input size r. For r = polylog n
this is an exponential-type general lower bound for g (stronger than NP not in P/poly); for r = n^eps it is NP not in
P/poly for g. So the negation route via halving (R255-R260) cannot by itself separate NP from P/poly; the last
(1 + o(1)) log2 log2 n NOT gates are as hard as general lower bounds. Details: proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 11.
Note on F146 (round 1129 wording, after audit run 62): the proved form is Lemma H' (auditor): at Fischer's exact count T = ceil(log2(n+1)), "OR_N o g needs superpolynomial size with T NOT gates" is equivalent to "L(g) = n^(omega(1))"; for T = log2(n+1) - c with c >= 1 the reverse transfer (from OR_N o g back to g with about log2 r - c NOT gates) is not proved, so "identical target" holds only at Fischer's count. The conclusion that halving alone cannot give NP not in P/poly stands in this restricted form.

## F147 (round 1129): approximation method with balanced test pairs on a dense slice (queue item 52)
On a slice of density p, positive test inputs must carry the slice's e edges. Clique-indicator approximators (Razborov,
Alon-Boppana) rely on [X] AND [Y] = [X u Y] on positives, exact only for sparse (bare-clique) positives; in the planted
model on the e-slice a single AND of two disjoint input edges already errs with probability >= q^2(1-q)(1-o(1)), q ~ p
(Lemma BP1). Edge-monomial approximators keep AND exact but the discard error L^2 q^(ell+1) exceeds 1 once L is large
enough for robust-sunflower plucking against p-dense k-free negatives (Lemma BP2, parameter count). Details:
proofs/SLICE_FUNCTIONS_CLAUDE.md Section 4.

## F148 (round 1130): lifting / KW games give no monotone leverage on slices (queue item 52)
Lemma LW1: for a monotone F and weight w, mdepth(F^[w]) = KW^{=w}(F) +- O(log^2 n), where KW^{=w} is the GENERAL KW game on
equal-weight pairs (pairs with |x| > |y| are solved by binary search on weight counts in O(log^2 n) bits). Lemma LW2:
dual-rail (constant-weight) encodings give slice functions whose monotone complexity equals the general complexity of the
underlying function up to O(n log^2 n). Hence lifted monotone lower bounds do not transfer to slices; a slice bound via
lifting is a general depth/size bound. With F147, approximation and lifting both reduce to the general problem on slices.
Details: proofs/SLICE_FUNCTIONS_CLAUDE.md Section 5.

## F149 (round 1132): fooling sets and Khrapchenko-type measures on the CLIQUE slice KW game (queue item 53)
Fooling sets found for KWS(m, k, e), m <= 6, give only about log2 n (round 1131); the swap-Khrapchenko bound
L >= |S|^2/(|A||B| w(n-w)) (Lemma SK) is capped at w(n-w) <= n^2/4, i.e. depth 2 log2 n, below Hastad's 3 log2 n, and the
computed values for m <= 6 stay below n. Both measures are too weak for item 53. Details: proofs/CLIQUE_SLICE_KW_CLAUDE.md Sections 2-3.

## F150 (round 1143): moving-clique chains in the distributional criterion do not beat Theta(log log n) (queue item 55, C1142)
Random G(m, p) backgrounds: uniqueness forces p <= m^(-2/(k-1)) and the triangle statistic gives eps >= c k/(n p^(5/2)),
so the deficit is Theta(log log n) (Lemma MC1). Dense structured backgrounds (random subgraphs of a hidden complete
(k-1)-partite graph; by Kolaitis-Promel-Rothschild essentially all dense K_k-free graphs): the clique-completing edge is
intra-part with codegree gap m q^2/(k-1), and the codegree-tail statistic gives eps ~ n^(-1) exp(Theta(q sqrt(m log n)/k)),
forcing k ~ sqrt(m) (Lemma MC2; simulation r1143). C1142 is refuted for partite backgrounds; the halving deficit order
stands for this chain family. Details: proofs/STATE_REGIONS_CLAUDE.md Sections 6-7.

## F151 (round 1144): strength / partition-rank measures cannot reach algebraic lower bounds (queue item 56)
Strength of any degree-d form in n variables is <= n, slice and partition rank of order-d tensors are <= n, flattening
ranks <= n^(floor(d/2)); grouping Tavenas' depth-4 form into two factors destroys sparsity (n^(Theta(d)) monomials), so
"sparse strength" bounds are not a necessary target either. The repository's quartic-form toolkit cannot certify Raz's
tensor-rank regime n^(d(1 - o(1))). Details: proofs/TENSOR_RANK_ROUTE_CLAUDE.md Section 1.

## F152 (round 1149, from audit run 65): single-slice witness pairs for milestone B (queue item 57, C1147)
Random relabellings of two fixed graphs with equal edge numbers (Tseitin-Karp / CFI-type pairs, WL-equivalent pairs)
lie on one slice; by Lemma SL (auditor, Berkowitz slice argument) poly-size monotone circuits there simulate general
circuits, and the Tseitin parity is in P (Gaussian elimination), so d_s(P, N) = 1; C1147 has a negative answer. More
generally (SL (g2)) a witness must spread its edge counts over Omega(n/(log log n)^C) weights unless its proof already
gives NP not in P/poly. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 6-8 and the Auditor revision there.
Note on F150 (round 1149, after audit run 65): Lemma MC1 has an OPEN GAP: the triangle shift is (k-2)(1-p)^2 and the
"random backgrounds stay at Theta(log log n)" conclusion holds only for k = O(log m); for dense random backgrounds with
k >= (ln m)^3 the triangle statistic gives no constraint. F150 is restricted accordingly (partite backgrounds, MC2,
unaffected).

## F153 (round 1150): random-background moving-clique chains are capped at Theta(log log n) in every density regime (queue item 57)
Dense regime (completing the MC1 gap of audit run 65): the triangle shift is (k-2)(1-p)^2 and sd(triangles in G(m,p)) =
(1+o(1)) m^2 sqrt(p^5 (1-p)/2) (r1150 computation), so eps_i >= c k (1-p)^(3/2)/n; with the no-background-k-clique
condition 1 - p > (2+o(1)) ln m/k the criterion gives K <~ n k^(-2/5) with k >= (2 ln m)^(5/3), i.e. a deficit
>= (2/3 + o(1)) log2 log2 n (Lemma DC). Sparse (MC1, k = O(log m)) and partite (MC2) regimes as before. Milestone B needs
chains whose per-step triangle-type shifts vanish faster than k (1-p)^(3/2)/n, or non-clique-moving designs.
Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 9.

## F154 (round 1151): chain steps at fixed density are useless in the dual frame (queue item 57)
Lemma SLS (Lemma SL applied to each chain step): eps_i >= max slice mass of the step's edge-count law (equal laws,
deterministic flip). Fixed-density steps (G(m, p_i) backgrounds) have slice mass >= c/m, so eps_i >= c/m and K = O(sqrt n).
This disposes of every chain of items 55 and 57 (MC1, MC2, Lemma DC, count-neutral gadget chains), unless the proof
proves NP not in P/poly; the conditional remark after Lemma DC (round 1150) is vacuous and withdrawn. Useful steps must
each be density mixtures of width >= (log log n)^(-C). Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 10.

## F155 (round 1156): complement colour recursion for middle strips inside threshold-count steps (queue item 58)
Raising whole colour classes (multi-coordinate substitutions x_B := 1) in a downward-extension step Z = Th(G(x OR B) :
B in F) cannot reduce the branching: Lemma CNT forces min c on slice w+1 > max c on slice w for c(x) = #{B in F inside
x}, hence |F| >= 1/max_s s (w)_{s-1}/(n)_s = (1 - o(1)) n at middle density (exhaustive check for small n, averaging
bound up to n = 1000). Only near the top (complement-sparse inputs) does |F| drop to about e (n - w). Details:
proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 15.

## F156 (round 1157): copy-counting lower bounds for strip simulators (queue item 58)
In the model "monotone combination of restricted slice simulators", n generators already realise the literals x_i
(Lemma DEG: restrict all other coordinates to a boundary point y with f(y) = 0, f(y + e_i) = 1), so no lower bound on
the number of copies (n^(Omega(b)) or otherwise) is possible; any meaningful lower bound must charge the combining
circuit, which turns the question into plain monotone strip complexity (current best: R263 with exponent 1/3).
Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 16.

## F157 (round 1159): band hardness as a route to milestone B for general circuits (queue item 58 (ii))
The converse of Lemma ASM is false (R265): padding a hard monotone function in P with dummy variables makes every band
of width (log n)^(3+eps) monotone-hard while O(log log n) NOT gates (reading the original block) suffice for polynomial
size. Band hardness only lower-bounds symmetric-NOT circuits (R264); a milestone-B proof must use structure of CLIQUE
excluding padding (e.g. graph invariance, C1159) or work with non-symmetric NOT inputs directly (ChatGPT dual,
subgraph restrictions). Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 18.

## F158 (round 1164): transferring the hyperplane-witness proofs to CLIQUE via t-wise independence (queue item 58)
Every maxterm of CLIQUE_k is complete (k-1)-partite, so the outside set of a maxterm witness is transitive
(xi_ab xi_bc <= xi_ac) and the mask is never 3-wise independent (Lemma TR). Step T4 of the ChatGPT theorems (whole-probe
conditioning with t-wise independent remainder) therefore cannot be transferred by choosing the partition law; a CLIQUE
proof needs conditioning on vertex labels. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 23.

## F159 (round 1169): the balanced CLIQUE-native hyperplane witness (queue item 59)
With k - 1 equal parts, the extra intra-part edge has codegree (1 - 1/(k-1)) m p^2 versus (1 - 2/(k-1)) m p^2 for host
edges, so the monotone test [some edge has codegree >= theta] distinguishes X from X + e with advantage 1 - o(1) at fixed
p and Omega(1/k) under the density mixture (computation: 0.567 and 0.207 at m = 400, k = 5). The giant-part witness is
immune (0.000). Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 28.

## F160 (round 1176): gate-by-gate charging of narrow critical gates (queue item 60)
Cutting a size-S monotone circuit at the narrow frontier and charging each narrow gate h_i by Pr[e subset W_i] times its
local discrepancy gives O(S max C_i / n): each local term is bounded through its own density derivative, and these add
up to S/Delta. The loss is an accounting artefact (an OR of narrow gates on disjoint supports satisfies (*) at the output
with constant max C_i), so host domination must be charged through output-level pivotality. Same lesson as ChatGPT
rounds 25-26. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 35.

## F161 (round 1177): direct transfer of the ChatGPT round-23 cofactor theorem to the CLIQUE witness (queue item 60)
Its two inputs fail for CW: conditional on the present pairs of a dense block, the vertex labels (hence the mask) are
revealed; and the exponential-moment bound for a fixed pivotal set fails for sets of all pairs inside a vertex set U
(Pr[U inside the giant part] = alpha^u with sum of weights C(u,2)), so the maximum over a family of K clique sets is of
order u^2 while ln K = u ln m. What survives (Lemma CF-sparse): a loss factor equal to the maximal vertex degree of the
pivotal sets, for sparse blocks only. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 36.

## F162 (round 1178): hidden-structure conditioning proofs for the CLIQUE witness (queue item 60)
Each vertex label of the giant-part witness is revealed by its own star (degree gap of order m p; computation: label error
0.0000 at m = 400), so conditioning on any input set containing whole stars (O(sqrt n) coordinates) leaves no hidden
structure, unlike the matroid witness (hidden up to Theta(n) coordinates). Proofs in the style of ChatGPT rounds 23,
25-29 and the proposed vertex-piece cofactor theorem cannot work for CW; only e's position and the thinning can be used
(Lemma ID route). Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 37.

## F163 (round 1179): Razborov clique-indicator approximators on the CLIQUE witness (queue item 60)
X and Y contain K_l for every l <= k - 1 in large numbers (computation: e.g. 2467 copies of K_4 and 586 of K_5 at m = 60,
k = 6), so ORs of clique indicators over all vertex sets of a size are identically 1 on both laws, and indicators on fixed
sets are negligible (Lemma RC); the classical approximation method (per-input errors on sparse/complete test laws) has
no handle here. Needed instead: count-based approximators with per-critical-pair error (C1179). Details:
proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 38.

## F164 (round 1181): uniform host-domination constant for (k-1)-colourable patterns (uniform Conjecture PC)
Bridge patterns P_N (two complete (k-1)-partite blocks with a big part of size N joined by an edge between the big parts) have C_{P_N} of order (alpha/x)^N / N (R270), so no constant bounds C_P over all (k-1)-colourable patterns, and (*) cannot hold with C = polyloglog(n) for all circuits of size n^(omega(log log log n)). The target must be (*) with C(s) of size (alpha/x)^(O(log s / log n)). Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 40.

## F165 (round 1186): giant-part CLIQUE witness at the B-scale (route (a) of C1162 with CW)
A degree-gated local codegree test at one vertex (R275) has discrepancy Theta(1/(q m)) = n^(-1/2 + o(1)) and host influence O(1/m^2): host domination (*), C1179 and the B-target are false for this witness, so Theorem CT60 is vacuous. Generic cause: a planted pair inside a part of a (k-1)-partite host has codegree larger than every host edge at its endpoints by p^2 times a part size, and p-mixing only costs a window factor 1/q. Missed earlier because all tested classes were global or fixed-set indicators. A B-scale CLIQUE witness must equalise the codegree of the planted pair. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 45.

## F166 (round 1200): label transfer under the conditioning D(X) = 0 on SPW (item 62)
The vertex-label transfer behind R277-R286 moves a real vertex from the sparse planted part to a dense part, which densifies all its pairs (eps -> p on about (1 - w_a) m pairs) and can destroy the event D(X) = 0 (label-gated DNFs: factor 0). So planted and host creations cannot be compared configuration by configuration under the conditioning needed for the B-scale (Russo for Pr[D]); without the conditioning one is back to expected counts (LAM/GRP). Remaining routes: absolute bounds for label-gated configurations, or pair-level couplings (add one host pair instead of relabelling a vertex), the CLIQUE analogue of the ChatGPT round-28 U_i comparison. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 59.

## F167 (round 1201): pair-level couplings with fixed labels on SPW (item 62)
With the labelling fixed, the planted pair uv and a host pair uw concern different pairs and admit no inequality for a fixed DNF; averaging over labels (exchangeability) turns the comparison into a change of an endpoint label, i.e. the vertex-label transfer of F166. On SPW the planted pair differs from host pairs only through endpoint labels, which degrees reveal, so every coupling meets the label-sensitivity of D(X) = 0. Exact reformulation as a posterior-odds bound: C1201. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 60.

## F168 (round 1209): square-order (semi-primitive) cyclotomic hosts for VTW (item 63)
Over F_q, q = r^2, with d | r + 1, the host Cay(F_q, F_q^* minus one class) has clique number exactly r (subfield lines) and is saturated for d = r + 1, but at q = 25, 49, 121 and every tested d the omitted (planted) class has codegree and rooted-edge counts ABOVE every host edge class (margins -3 to -9 and -18 to -648), so the R275 / R276(a) mechanism detects the planted pair. Semi-primitive Gauss sums make the omitted class extremal. VTW hosts must come from non-semi-primitive (e.g. prime) orders. Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 68.

## F169 (round 1221): Janson for up-sets with group-level dependency (R292 used directly, item 64)
R292(a) bounds Lambda by 2 ell + sqrt(2 ell Delta_grp), with g ~ h when two groups share a pair. Sunflower or nested
groups cover all pairs of their petals, so for realistic groupings the dependency graph is dense and Delta_grp is of
order Lambda^2 (nearly independent but dependent pairs still count), making the bound vacuous. Replaced by term-level
Janson on the core-collapsed DNF (Lemma SPG, R293), which only needs link masses, not group dependencies.

## F170 (round 1222): VTW blow-ups with large blobs as a witness for the B-target (items 63-64)
Auditor Proposition TT (audit run 75, addendum): a polynomial-size monotone function certifying twins by codegree
thresholds has discrepancy of order B / (Delta n_H) on a VTW blow-up with blob size B, against the average host influence
1 / (Delta n_H). Hence the B-target with a polyloglog constant fails unless B = O(polyloglog n); with the selected
cyclotomic hosts (|H| = polylog m) B = m / polylog m and Theorem CT63 is vacuous. The DNF lemmas R288-R293 stay valid but
cannot rescue the witness: the obstruction is a depth-3 threshold function, not a small-pattern DNF. Remaining regime:
B = O(1) on random Cayley hosts (C1222).

## F171 (round 1223): small-blob witness on random Cayley hosts (C1222, item 64)
On random Cayley graphs Cay(Z_N, A) (density 1/2), a uniformly random non-edge difference completes an (omega + 1)-clique
for only about 1% of differences at N = 307-401 (r1223), so uniform planting is not a witness; restricting the planted
pair to the saturated class (0-37 differences per host, empty for 4 of 24 hosts, r1223b) gives K4 - e ratios up to 1.732
against the edge-difference average, a constant-factor elevation; whether the elevation grows with r for K_r counts in
the common neighbourhood was not measured, so the saturated-class variant is NOT refuted. C1222 is withdrawn in the
uniform-planting form only.

## F172 (round 1228): planted-clique witnesses for milestone B via the slice lemma (item 65)
Audit run 76: Sections 84-85 used n = number of vertices where the project's n is the number N = C(n, 2) of variables;
auditor Lemma EW: the edge-count thresholds give max advantage >= (E e(Y) - E e(X)) / N for any two laws. A planted K_k
with k = Theta(log n) adds Theta(log^2 n) pairs in mean, so the per-slice target (log N)^(o(1)) / N of milestone B fails
by a factor Theta(log^2 n / Delta). C1225 is withdrawn as a route to milestone B; the planted-clique mixture can serve at
most t = log2 N - 2 log2 k + O(1) negations (milestone B', Conjecture C1228), a deficit Theta(log log N).

## F173 (round 1236): union bound over multi-pair minimal completion sets in Lemma SMON (item 66)
Bounding Pr[E(K) contains a minimal completion set F with |F| >= 2] by sum_F (kappa/n)^(v(F)) loses a factor about
e^(kappa(1 - p)) = n^Theta(1) for functions whose completions are stars (degree thresholds): each planted vertex brings
about kappa(1 - p) pairs at once, and the union bound replaces the Poisson tail P(Poi(lambda) >= j) by lambda^j / j!.
Computed ratio (union bound / true defect) 1.56e4 to 1.41e8 at n = 200 to 100000 (r1236). The exact (first-line) form of
SMON remains valid; a vertex-block comparison is needed instead of the set-level union bound.

## F174 (round 1240): budget-free and absolute cherry conditions for (SPR) (item 66)
For m = [max degree >= theta] (polynomial-size monotone), the averaged absolute cherry second difference is
Theta(sqrt(log n)/n^(3/2)), exceeding the required 6 tau/((1-p')^2 kappa^3 N) by Theta(kappa^3 sqrt(n log n)/tau); even the signed
cherry term gives N * CH = Theta(kappa^3 log n) > tau (consistent with r1234). So (SPR) cannot be proved through J_abs, nor at
delta = 0. Replaced by the budgeted relative condition of Lemma RCH (R305): N * int (CH + MC') <= tau (1 + Delta min I(m)).

## F175 (round 1244): Conjecture C1243 as stated (item 66)
|phi''| <= C phi' sqrt(M log(e/phi'))/(q(1-q)) is ill-posed: log(e/phi') < 0 when phi' > e (AND near q = 1, OR near q = 0), and on
the defined range the ratio grows with M (0.41, 0.92, 1.57, 1.98, 2.12 for M = 2..6, maximised at AND / OR; r1244). Replaced by
C1243' with 1 + log^+(1/phi'), for which the exhaustive maximum over all monotone functions with M <= 6 is 0.6292 and AND is
bounded uniformly in M.

## F176 (round 1245): Conjecture C1243' with log^+(1/phi') (item 67)
For thresholds [Bin(M, q) >= theta] near the centre (|z| <= sqrt(log M)) phi' >= 1, so L = 1 and the ratio |phi''| q(1-q)/(phi' sqrt(M L))
is about |z| sqrt(q(1-q)), growing like sqrt(log M) (computed 1.1698 at M = 400, theta = 200; r1245). Replaced by C1243'' with
log^+(M/phi'^2), whose maximum over all tests is about 0.49 (exhaustive M <= 6: 0.4263).

## F177 (round 1246): Talagrand's level-2 lemma plus Cauchy-Schwarz for C1243'' (item 67)
By Lemma FD2, C1243'' is a bound on the SIGNED level-2 sum sum_{|S|=2} ghat(S). Bounding it by sqrt(C(M,2)) times the level-2 weight
and using Talagrand's level-2 versus level-1 inequality for monotone functions gives |phi''| q(1-q) <= C M phi' sqrt(log), the
trivial order M of Lemma STAR (b), not sqrt(M). A signed level-2 inequality (exploiting cancellation or the structure of monotone
level-2 coefficients) is required.

Note on F177 (audit run 79, second AI audit): the loss of sqrt(M) in this chain is at the step sum_i ghat(i)^2 <= W_1^2, not in Cauchy-Schwarz over pairs (which is tight for thresholds). With the true level-1 weight the route gives |phi''| q(1-q) <= 2 sqrt(K_T) M sqrt(W^1 log(e/W^1)), which is the C1243'' form for functions with equal level-1 coefficients (degree thresholds); the general loss factor is sqrt(M sum Inf_i^2)/sum Inf_i. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 79.

## F178 (round 1251): the tail of C1249 for arbitrary monotone g (item 67)
Revised C1249 asked for N |sum_{v > v_0} L_v| <= tau (1 + Delta I) for every monotone g. False at milestone-B scale: with the planted
set a t-clique with constant probability (kappa >= t(n, p) = Theta(log n)), g = CLIQUE_t has defect Omega(1) while its total influence
is at most C sqrt(N); computation r1251 shows N Pr[Bin(n, kappa/n) >= t] <= 1 only for kappa <= 0.23 t (p = 1/2) or 0.11 t (p = 1/4).
The trivial Mobius bound covers v >= 2 e^2 kappa, Lemma RV covers v <= c log n / log log n; the defect of CLIQUE_t lives in between.
Any proof of the high layers must use the circuit-size restriction of (SPR) (an average-case monotone clique lower bound).

## F179 (round 1252): width-l approximators have no high U-layers (item 67)
Idea: approximate a monotone circuit by an OR of clique indicators of support <= l (Razborov / Alon-Boppana / Rossman) and use that a
single monomial has no layers above its support (R313 (a)). Fails: for an OR of terms the union monomials T_J contribute to all
layers up to |X_J| (R313 (b)); CLIQUE_t is an OR of C(n, t) small-width terms with large high layers. Moreover approximation errors at
scale 1/N need l >= C log n, the regime of t-clique indicators themselves. Any high-layer bound must use the number of terms.

## F180 (round 1254): the approximation method at constant density and error scale 1/N (item 67)
(a) Clique-indicator approximators: the AND step K_A and K_B -> K_{A cup B} errs with constant probability on the dense planted law
G(n, p') + E(K) (missing A-B cross pairs). (b) Monomial approximators: closed under AND and plucking costs eps in both laws (R315),
but truncation at l edges costs L^2 p^(l+1) per gate while robust sunflowers force L >= l! (2 log(1/eps)/p)^l; computation r1254:
min_l ln(L^2 p^(l+1)) >= 10.2 for p in {1/2, 1/4}, n from 1e6 to 1e48 (also with the (log l)^l improvement). No width works at
constant p; the average-case method needs sparse thresholds.

## F181 (round 1258): uniform per-step weights for AND-of-DNF repairs (C1257) (item 68)
C1257 bounded the cheap-term weight of a failing DNF uniformly in the current repair set U. False: D = 'some vertex adjacent to all of
U0', |U0| = c log_{1/p'} n (c > 1), fails with probability -> 1 and has weight a (n - |U0|) ~ kappa given U = U0 (r1258), although its
true repair cost n a^(|U0| + 1) is negligible. Per-step weights must be amortised against the cost of U; replaced by C1258 (expected
weight of minimal repairs).

## F182 (round 1265): the Harris product bound of R323 for the union-of-repairs event (item 69)
R323 bounds Pr[B'] by E_{K,omega}[Pr(D_omega = 0) Pr(union of active >= v_0)]. Too lossy: D = x_{e0} AND (triangle exists) (polynomial size,
support 5) gives Theta(1) on the right (failure through e0 absent, activity through e0 present), while Pr[B'] <= Pr[G(n,p') triangle-free]
= exp(-Omega(n^2)). The failure factor must be computed after forcing the outside parts of the active terms (R326, C1265).

## F183 (round 1269): heavy/light split of pairs with a polynomial threshold for (H2) of bounded-support DNFs (item 69)
R329 needs pair-degree d = O(1) (its exponent is v_0 / (s(1 + C(s,2) d))), but polynomial-size DNFs can have N^(c+o(1)) pairs of degree
> d; heavy pairs inside K cost a^2 each and cannot be union-bounded (a^2 L C(s,2)/d not small for d = O(1)). The controlling quantity is
the number of distinct in-K patterns per kernel, not the pair-degree; see C1269.

## F184 (round 1271): bounding the Section 123 union (all sets V(F_t(W)) inside E(K)) for DNFs with heavy pairs (item 69)
For DNFs with a heavy pair inside K the Section 123 event (union over all candidate repair sets, not only minimal ones) can have probability (1 - p') a^2 (F182's DNF, audit run 82); arguments for heavy pairs must use the minimal-repair event of Section 121. R331 restricted accordingly.

## F185 (round 1277): union bound over heavy configurations inside K for type-(B) repairs (item 70)
With at most M = L C(s,2)/d heavy pairs (d = n^(1/2-eps)), the expected number of 2-edge heavy configurations inside K is about M^2 a^4 or
M Delta_H a^3, which is >= 1 for polynomial-size DNFs with N^2 or more terms. Heavy structure inside K is not rare; type-(B) repairs must be
controlled through the failure of D (C1277), not through rarity.

## F186 (round 1278): exponential-moment bound over the heavy pattern without minimality (C1277) (item 70)
C1277 counted all type-(B) active families. For D = x_h AND D'_h with a rich residual, on {h absent} the active families through h have
weight about a^2 kappa^r, giving E_P[exp(-cX) Y] >= n^(-2+o(1)), while (H2) holds for D by R330 (the endpoints of h are the unique minimal
repair when D'_h is satisfied). Minimality (R332 kind (ii): failing residuals) must enter; see C1278.

## F187 (round 1281): condition (*') of CT68 for all polynomial-size monotone circuits (item 70)
The edge-count threshold g = [|W| >= theta] (sorting-network size) has Pr[B'_{v_0}(g)] >= c Pr[|W| = theta - 1] Pr[|K| >= v_0 + 2],
of order 1/(Delta N) under the density mixture (1/n at fixed p'), while the (*') allowance is O(kappa^(-2 v_0) tau^2 Delta^2 / n^2)
(I(g) <= C sqrt(N)). Computation r1281_threshold_Bprime.py: ratio 1.2e28 to 1.9e32 at n = 1e3 to 1e5 (kappa = log n, v_0 = 8). So
(H2) of CT68 is false as stated, and so is C1279 (large-repair event). Cause: the Cauchy-Schwarz step of auditor Lemma ULR'. Repair:
the first-moment condition (**) (R339), which holds for this g asymptotically. Also: no q-independent bound on E|Val_k| exists
(E|Val_1| is the total influence up to (1-p')/p', up to sqrt(N)), so R338 cannot be made independent of the minterm size.

## F188 (round 1283): absolute-value tail conditions ((H2'), minimal-repair RMI, C1281) at kappa = Theta(log n) (item 70)
For g = [max degree >= d] (polynomial-size monotone circuit) minimal 3-repairs have mass Theta(n)(1-p') I(g) (computation
r1283_maxdeg_minimal.py: ratio/n = 0.14, 0.112, 0.125, 0.0698 at n = 100 to 800), so minimality does not cut the factor n^(u-2) of
Lemma RMI and C1281 is false. A top vertex in K with its absent K-neighbours gives Pr[B'_{v_0}] >= c kappa I(g)/n^2, so
E[2^(v_0) C(|K|, v_0) 1_{B'}] exceeds the (H2') allowance tau(1 + Delta I)/(2N) by kappa^(v_0+1)/(tau Delta) -> infinity at
kappa = Theta(log n), while (SPR) holds for this g (Section 100). The layers L_v cancel; any bound through the repair event drops the
signs. Replacement: the signed tail target C1282.

## F189 (round 1291): planting with kappa = O(1) to make the repair-event condition (H2') usable (item 71)
F188 (b) leaves (H2') open at kappa = O(1). But K ~ Bin(n, kappa/n) with kappa = O(1) plants a clique of size O(1), present everywhere in
G(n, p'); superposing independent small plantings gives many disjoint small cliques, not one clique of size Theta(log n), and no
amplification between the two planted problems is known. So kappa = O(1) does not serve milestone B. Set aside; item 71 continues on
the signed tail (C1286). Section 151.

## F190 (round 1300): local/global decomposition by an influence cut with top-down expansion (C1292) (item 72)
Global gates built from local inputs (the edge-count threshold computed by a sorting network from the N pair variables) expand down to
the input variables, which are local (influence 1); at a random (W, K) about (1 - p') C(|K|, 2) = Theta(kappa^2) of them are active, so the
LOCPAT remainder is the whole tail and Lemma REM's bound is N. Lemma DISJ (R353) shows the reverse union bound needs the local parts to
be simultaneously 0 with probability bounded below, which fails here ((1 - p')^N). The cut must stop at count-threshold gates (sorting-
network gates are thresholds of counts of subsets of pairs), not at an influence level. Replacement: C1293. Section 160.

## F191 (round 1305): making subgraph counts locally binomial by conditioning on all pairs except a matching (item 73)
Conditionally on all other pairs, the triangle count is T_0 + sum_{e in M_0} x_e Y_e with weights Y_e of order n; its law is a sparse comb at
unit scale (subset sums of numbers of order n), so its finite differences are not small and Lemma DIFF-Phi gains nothing. Unit-scale
smoothness of subgraph counts comes from the arithmetic variety of the Y_e (Fourier methods of Gilmer-Kopparty, Sah-Sawhney).
Replacement: condition on pairs touching K and use characteristic-function decay (Lemma CHF, R358; C1295). Section 165.

## F192 (round 1319): widening QENC by a vertex-based encoding count (item 74)
Encoding W -> W + E(U) and summing the absent set with weights rho^|A| gives (sketch) N_V <= exp(O(v_0 j_0 s + v_0^2 j_0^2)), better than
R367's exp(O(v_0^2 j_0^4 log s)) only for supports s << j_0^3 log s; at s = Theta(log n) it needs L = n^(o(1)), worse than R367. Both fail for
the CLIQUE_k DNF. QENC's range log L = o(log n (log n/log s)^(1/4)) stands. Section 179.

## F193 (round 1320): classical approximation method (clique-indicator approximators) at constant density for C1304 (item 74)
For per-gate error N^(-c-1) the classical parameters give l = O(c), sunflower size O(log n / log log n), log L = O(c log log n): term count
fine. But at p' = 1/2 small cliques are everywhere: discarding a term of size l + 1 or plucking a sunflower changes a gate on the null law
with probability bounded below, so the per-gate error is constant; with l = Theta(log n) the term count leaves QENC's range. The classical
method needs sparse negatives (colourings, G(n, p) below the l-clique threshold). Replacement: count-threshold approximators (C1305).
Section 180.

## F194 (round 1321): bounded activity (A) of Theorem CTC for general polynomial-size circuits (item 74)
For a threshold of m inner gates [|E(S_i) cap X| >= theta_i] (S_i random halves), the mean number of simultaneously active inner gates at a
random (W, K) is proportional to m (2.0 and 23.8 at n = 60 for m = 60, 600; 30.6 at n = 120, m = 1200), unbounded for m = n^(1+delta). The
bounded-combination form of C1305 fails. Replacement: mean-field form C1306 (many gates on few statistics through concentrating empirical
distribution functions). Section 181.

## F195 (round 1329): the flip bound as a route to milestone B' (Lemma FLIP, R371) is circular
Lemma FLIP bounds the signed tail of every monotone circuit by (2|K|)^(v_0) Pr[flip]. But Pr[flip] differs from the density-matched planted advantage by C(kappa, 2)(1 - p) I / N (Russo), so (FLIP) is equivalent to (SPR) up to polylog factors, given regularity of I_q. The chain milestone B' <= (H1) + C1308 + ... therefore assumes its own target. R371 remains valid as an absolute bound. C1306 is again the non-circular route. Section 189.

## F196 (round 1332): monotonicity of the clique-size profile as a route to C1309
For monotone m the Newton error is sum_(l >= v_0) d_l + sum_(l < v_0) gamma_l d_l (Lemma INC, R375), with increments d_l >= 0 and |gamma_l| = O(k^(v_0 - 1)). Monotonicity alone gives |err| <= [a(k) - a(v_0 - 1)] + polylog [a(v_0 - 1) - a(0)]. The first term is the unmatched planted advantage (FLIP), equivalent to (SPR) up to polylog (R372), so the reduction is circular. Step profiles attain the bound. Cancellation must come from the scale of the profile in i (C1310), not from monotonicity. Section 192.

## F197 (round 1335): threshold-width (sharp-threshold) theorems as a route to the profile scale C1310
Friedgut-Kalai, Bourgain/Friedgut and Hatami give lower bounds on total influence (sharpness) or structure at low influence. C1310 needs upper bounds on the high-order differences of the clique-size profile, equivalently smoothness of the star-effectiveness ratio rho_m(l) of Lemma STAR (R378). Upper bounds on influence (I = O(sqrt N) for monotone m) control only first differences, and bounding rho step-wise is equivalent to FLIP, which is circular (R372). The direction is wrong; the low-influence structure theorems remain a possible tool for the case I <= polylog. Section 195.

## F198 (round 1336): junta approximation (Friedgut, Hatami) for the low-influence case of C1310
Junta theorems approximate m with I(m) <= C to error epsilon by juntas of size exp(O(C/epsilon)). C1309 needs the profile error at polylog/N under the planted laws X_i. That forces epsilon of about 1/N, hence junta size exp(N), and transferring closeness from W to X_i is circular (F195). Exact vertex-juntas are fine (R379) and rare events are harmless by absolute size, but constant-probability low-influence non-local functions are not reached. Section 196.

## F199 (round 1340): the vertex-span spectrum with Cauchy-Schwarz as a proof of C1282 for the milestone route
Lemma VSPEC (R383) with Cauchy-Schwarz gives |E Tail| <= sum_v sqrt(W_v) p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v) = O(k^(v_0) n^(-v_0/2)) for every Boolean function when |K| <= omega(n, p) - C, the clique number. In that range the planted clique is statistically undetectable, so no f separates the laws and the route is vacuous. Above omega the terms T_v explode (10^17 to 10^55 at n = 1e6..1e9) and signed cancellation in the high-span spectrum is needed (C1312). Section 200.

## F200 (round 1345): the top-window form of C1313 as a relaxation of the approximation requirement
By Lemma WERR (R387) the window mass of m - A is controlled by Pr[m != A] under the planted law at size k and under the null (times O(k^4)), at the same precision polylog/N as Section 112's requirement (i). Naive interpolation over the window amplifies errors by N to 10^4 N. The approximation method therefore still needs l >= C log n, where approximator terms are clique-sized (F179). Section 206.

## F201 (round 1346): CID on the top window plus robust-sunflower approximators as a proof of C1313
Window CID (R388) tolerates up to about n^(0.9 t) clique-indicator terms, more than sunflower approximators need at l = 2 log_(1/p) n, so term count is not the obstruction (CLIQUE_t, with C(n,t) terms, fails there). The obstructions are (a) constant per-gate error of plucking at p' = 1/2 (F193) and (b) count-type gates (edge majority), which have no clique-indicator or small-support DNF approximation at precision 1/N. Hybrid approximators (C1314) are needed. Section 207.

## F202 (round 1350): CIDW (R388) in its single-missing-set form; the Section 113 regrouping
The vertex-Moebius coefficient of a clique-indicator DNF is a signed count of families of missing vertex sets with union U (Lemma MU, R393). Exhaustive n = 7 computations give window mass up to 4.4 when no single missing set spans more than v_c vertices (CID's quantity H1 = 0). So CID's single-set bound does not control the window, and R388, R392 and the DNF part of C1315 become conditional on the union version C1316 (CIDU). Section 211.

## F203 (round 1358): one-sided distributional monotone bounds (Alon-Boppana accounting) as input to the slice lemma
The classical accounting gives P[C(Y)=1] - P[C(N)=1] <= C(l,2)/(k-1) + size eps for a lone k-clique Y and a complete (k-1)-partite N. Naively combined with R295/R337 it would give superpolynomial lower bounds for CLIQUE with up to (1-eps) log2 n negations, contradicting the literature status. The flaw: the bound is one-sided, and N is denser than Y, so even slices can have advantage near -1 (an edge-count threshold). The slice lemma needs two-sided bounds unless Y dominates X (Lemma PREC1, R400). Section 219.

## F204 (round 1359): classical approximation accounting in the dominated threshold-density setting with growing k
For N ~ G(n, n^(-2/(k-1))) and Y = N + K_k, single clique-indicator terms have advantage 1e-10 to 1e-16 and the edge count about k^2/n. But superpolynomially small per-gate (dropped-term) error needs term size l >> sqrt(k), and at such l the union bound over the (r l)^l l! sunflower-sized terms is 1e6 to 1e110. Small l keeps delta small but leaves polynomial per-gate errors. Neither regime meets R399's requirement; a trimming-type (non-union) analysis is needed. Section 220.

## F205 (round 1361): classical sunflower plucking at the k-clique threshold density with growing k
Plucking errs on N ~ G(n, n^(-2/(k-1))) with probability p^(C(c,2))(1 - p^e)^r, e = C(l,2) - C(c,2). Error n^(-2) needs about p^(-e) 2 ln n petals (1e10 to 1e55 for n = 1e6..1e9, k = 16..32, l = 8..16), far more than the n/(l-c) disjoint petals available. Per-gate errors are therefore not superpolynomially small. This is the threshold-density twin of R396; consistent with the edge-count floor k^2/n (Section 222 (a)). Quasi-sunflowers are needed. Section 222.

## F206 (round 1362): hybrid (nearly dominated) planted laws Y_d = G(n, p-d) + K_k
For 0 < d < d* (d* = exact density matching) the edge-count ceiling rises only by log2(1/(1 - d/d*)), but domination is lost: statistics spread over many vertices acquire negative advantages, so two-sided bounds at the new precision are needed. No regime combines one-sided bounds with a ceiling above about log2 n - 2 log2 k. Section 223.


- F206 note (round 1363, R405): F206 stands as stated (hybrid laws need a bound on negative advantages), but R405 shows the negative side is second order, about k^2 sqrt(log n)/n^(3/2) for degree statistics, so the 'paid for exactly' clause of F206 is too pessimistic for the tested statistics; see C1318.


## F207 (round 1364): matched planted-clique law has no precision floor (COMP, R404, matched clause)
Claim refuted: the density-matched law G(n, p - d*) + K_k has no monotone precision floor, giving ceiling log2 N - O(log log N). The min-degree statistic P[min degree >= theta] drops under the planted law (every non-clique degree falls by (n - 1)d*), with advantage -7.0e-2, -3.2e-2, -1.35e-2 at n = 200, 400, 800 (order k^2 sqrt(log n)/n^(3/2)), far above 1/N. The matched ceiling is about 1.5 log2 n. Lesson: precision floors must be scanned over AND-type (extreme-value) statistics, not only linear counts. Section 225; R406; experiments/s41/r1364_two_direction.py.

- F207 note (round 1365, R407): F207 refutes COMP's matched-law ceiling for PREC (absolute precision) only; the min-degree statistic does not violate C1313's top window (Section 226), so the milestone-B' chain is unaffected.

- Round 1366: no new failed approach (R408: degree-corrected planting lowers the floor but not yet by a power of n; C1319 stays open).


## F208 (round 1367): triangle-mean correction by codegree-tilted edge additions (C1319)
Idea: in the degree-corrected planted law Yc, remove the triangle excess by adding the outside edges preferentially to low-codegree pairs (plus per-vertex randomised deletion rates). Result: the triangle shift falls from 0.0096 to 0.0021 null sd, but min degree, max degree, max codegree, min codegree and max local triangles advantages nearly double at n = 200 (0.0063 to 0.0112 for min degree; noise 1.5e-3 to 4e-3). Mechanism: low-codegree pairs join low-degree vertices, compressing the degree profile. Lesson: match per-vertex star laws (tails), not global moments. Section 228; experiments/s41/r1367_yc2.py.


## F209 (round 1368): robust-sunflower approximation in edge coordinates with per-gate union bounds at threshold density (C1317)
Idea: Razborov-style approximators (ORs of clique indicators of size <= l), plucking (p, beta)-robust sunflowers of the edge sets (ALWZ bound), per-gate union bounds. Failure: the bound's factor (1/p)^(c C(l,2)), squared over the L^2 unions at an AND gate, exceeds the 1/q_Y gain (1/p)^(C(l+1,2)) from discarding larger cliques whenever c >= 1 and l >= 3, so no superconstant circuit size is covered (computed ln S_max <= 2.2 for k = ln n/ln ln n, ln n, (ln n)^2 at n = 2^64..2^1024). Lesson: use vertex-level (clique-)sunflowers or avoid squaring L at AND gates. Section 229; R410.


## F210 (round 1369): vertex-level clique-sunflower plucking with Erdos-Rado bounds and per-gate union bounds at threshold density (C1317)
Idea: pluck classical r-sunflowers of vertex sets (r = ln(1/beta)/p^C(l,2) petals, robust under G(n,p) given the kernel). Failure: ln S_max <= -35 for k = ln n, (ln n)^2, n^(1/4) at n = 2^64..2^1024 (needed (ln n)^2); for l <= about sqrt(k) every sunflower bound fails (OBST-V, disjoint families), above it the Erdos-Rado exponent is cubic in l against a quadratic allowance. Lesson: only a vertex-spread bound with exponent constant below 1/2 (C1320) or gate-level Harris charging can work. Section 230; R411.


## F211 (round 1370): vertex-spread robust clique-sunflower bound with exponent constant c < 1/2 (C1320), k below (ln n)^3
Refuted by the clique family (CLQF, R412): all l-subsets of a set of size just below the l-clique threshold of G(u,p) have no robust kernel (Markov certificate, checked by Monte Carlo at small sizes) and plucking exponent constant c = 1 - o(1); valid for l ~ sqrt(k ln n) when k < (ln n)^3/(ln l)^2 (computed for k = ln n, (ln n)^1.5, (ln n)^2 at n = 2^64..2^1024). Lesson: in this range no sunflower lemma rescues per-gate union bounds; only correlation (Harris) charging or the near-complete regime remain. Section 231.


## F212 (round 1371): near-complete regime C1320' and one-sided per-gate accounting at threshold density
Random spread families (RANDF, R413) of (1/2) ln(1/beta) p^(-C(l,2)) l-sets have no robust clique-sunflower in every tested regime, including k = (ln n)^3 and n^(1/4), so the plucking exponent constant is >= 1 everywhere and the AND charge S L^2 q_Y is >= S. Harris charging inherits the same factor. The AND of two spread ORs has a constant one-sided error (its approximator is 0), so the failure is in the approximation itself. Lesson: charge errors by advantage (C1321). Section 232.

- Round 1372: no new failed approach; R414 quantifies F212 (one-sided error constant 0.27-0.50 at n = 24-120) and shows per-gate differential sums fail at superpolynomial size, recorded as a refinement (C1321') rather than an F-entry.

- Round 1373: no new failed approach (item 79 synthesis lists F207-F212).

- Round 1374: no new failed approach.


## F213 (round 1375): Shapley charges are nonnegative, so their absolute sum equals the total (R416 observation)
False in general: in an OR remainder a gate with small advantage and high probability gets a negative charge (closed form phi_i = (E_Y - E_X)[g_i/(1 + N_(-i))], first-order criterion R417). Instance n = 60, two signal gates plus eight null-ish edge-OR gates: sum |phi| = 0.0325 while the total is about 0. Lesson: bound context-weighted input advantages (2 sum a_i I_i), not the total. Section 236.


## F214 (round 1376): first-order Shapley bound sum |phi| <= 2 sum a_i I_i with path influence only
Fails for complementary (AND-like) remainders: three blocks of AND-of-spread-OR gates under an AND remainder at n = 60 give sum |phi| = 0.0784 against 0.0604. The correct first-order weight adds the interaction term sum_i q_i Int t |d2R~_ij(tq)| dt (Lemma OWEN, R418), with which the bound holds (0.0902). Section 237.

- Round 1377: no new failed approach (R419: the R418 weight bound is loose by a depth factor but not wrong).


## F215 (round 1378): C1322, absolute Shapley sums bounded by influence at the null point for read-once remainders
False: a flat OR of J leaves with one signal leaf gives sum |phi|/sum a Inf(q) = 6.5, 62.7, 681.5, 8190.9 at J = 4, 8, 12, 16 (exact), since the influence at q decays like (1-q)^(J-1) while the path-integrated influence is about 1/(J q). The correct bound uses path-integrated influence: sum |phi| <= 2 max a/q for substitute remainders (R420). Section 239.

- Round 1379: no new failed approach.


## F216 (round 1380): independent-gate first-order framework (R418-R421) and C1323 for circuits with fan-out
Feeding J copies of one gate into a majority makes the independent-gate q-weighted influence grow like sqrt(J) (1.23 at J = 9) and the independent-gate total like 0.0246 against the true 0.01, while the circuit computes g. With J = n^(ln n) the gate-input influence is superpolynomial. Lesson: use the quotient game over distinct gate functions under their true joint law (R422). Section 241.

- Round 1381: no new failed approach (independent-gate predictions shown quantitatively unreliable under correlation, R423, already covered by F216's lesson).

- Round 1382: no new failed approach.

- Round 1383: no new failed approach.


## F217 (round 1384): transferring the coupling bounds of items 79-80 to the matched-law obstacle C1313/C1314
Under the matched law (thinning coupling Y = thin(X) u K), a single clique gate's advantage cancels to second order while its flip probability stays first order: P[flip]/|adv| = 3.9 at n = 60, 3.7e3 at n = 1e6 (k = 12), 3.9e16 at n = 2^64 (k = 44). Any bound through flip probabilities (COUP, WCOUP, GCOUP) misses exactly the cancellation that defines the matched-law problem. Section 245; R427.

- Round 1385: no new failed approach.

- Round 1386: no new failed approach (JH is loose under heavy overlap, recorded in R429, not a failure of the target).

- Round 1387: no new failed approach (summing HARRIS-S over sunflowers is linear in their number, recorded in R430 as superseded).


## F218 (round 1388): bounding the local overlap of non-robust families by recursing Janson over kernel sizes
Each kernel level contributes a factor 2 ln(1/beta) and the binomial multiplicities compound, so the bound on Delta/mu is exponential in l (4.3e16 at l = 6, 7.5e67 at l = 17, overflow beyond l = 60), while the extremal non-robust families have polylog local overlap (at most 1.2e5). Lesson: a direct (non-recursive) argument is needed for C1325. Section 249; R431.

- Round 1389: no new failed approach (greedy plucking at n = 60 uninformative, recorded in R432).

- Round 1390: no new failed approach.


## F219 (round 1391): linear bound C1325' on the local overlap of non-robust families
False for l = 4: a petal graph made of r = L1/p^2 disjoint stars with d = L1/p^3 leaves each gives a non-robust edge kernel (exact product formula) with mass (1 - o(1)) L1^2, L1 = ln(1/beta), and every term passes through it. The quadratic exponent of L4 (R433) is tight; dense petal graphs (searched in round 1390) are not extremal. Section 252; R434.


## F220 (round 1392): bounding the approximator advantage through the local overlap degree (SM route to C1324)
The STARS family (R434) has local overlap about ln(1/beta)^2 but advantage only about p(1-p)/6 x g(4); the SM bound g(1 + Delta/mu) overestimates by 1.3e3 to 6.0e5 at threshold density. Overlap enters the advantage only through P[A(N) = 0], not through the number of partners. Lesson: charge the advantage along kernel chains (GATE, R435; C1327). Section 253.

- Round 1393: no new failed approach.

- Round 1394: no new failed approach.

- Round 1395: no new failed approach.

- Round 1396: no new failed approach.


## F221 (round 1397): proving C1329 from the kernel recursion cap and the extension-counting cap separately
For small kernels at l about sqrt(k ln n) the recursion cap ln(1/beta)^(l-1-b) is (ln n)^(2 sqrt(k ln n)) and the extension count C(n,l-b) p^(C(l,2)-C(b,2)) is n^(Theta(l)); both exceed n, so their minimum gives nothing. Lesson: couple non-robustness with vertex consumption (nested stars use V >> overlap). Section 258.

- Round 1398: no new failed approach.

- Round 1399: no new failed approach (TV reorganises the accounting; its limits are recorded as self-criticism and in C1331).

- Round 1400: no new failed approach.


## F222 (round 1401): superpolynomial lower bounds from per-gate covering capacities (COVER, R443)
An approximated AND gate of two l-clique ORs with constant input probabilities has an error whose switching pairs carry weight at least about [k]_2/[n]_2 (1-p)/p = n^(-2+o(1)) at threshold density (overlapping discarded unions missing one edge), so S >= 1/kappa gives at most S of order n^2. This is OBST (R410/R411) in covering language. Lesson: only a global statement (cross-gate overlap of switching sets, C1331) can give more. Section 262; R444.


## F223 (round 1402): naive cross-gate covering (C1331, union of distinct switching sets of gate errors)
For any circuit the distinct mass of size-a switching sets is C(k,a) frac_a, and the C(n,3) triangle gates alone give frac_2 -> 1-p, so a cubic-size circuit has distinct pair mass about C(k,2)(1-p) >> 1. Overlap between gates is real but bounded (multiplicity 2.5 to 5.3 for pairs at n <= 24). Switching an internal gate is not switching the output. Lesson: weight switching sets by propagation to the output (C1332). Section 263; R445.


## F224 (round 1403): output-pivotal weighting as the source of decay in small switching sets
In the exact shared-subclique circuit, the two-sided output-pivotal fraction of switched subclique gates is 0.24 to 0.41 at n = 16..24, k = 5, 6, flat in the set size a and in n; non-pivotality comes only from the extra k-cliques of Y that share most of K. Lesson: decay in a must come from the size of the circuit through the approximation step (C1333), not from propagation. Section 264; R446.


## Note on F222 (round 1404)
F222 rests on R444 (CAP), which audit run 101 marks as OPEN GAP; F222 is therefore a heuristic obstruction, not a proved one (R447, Section 265).


## Note (round 1405): random-subfamily circuits as test objects for C1333
With K uniform, an OR over a random family F of k-sets has advantage about |F|/C(n,k), and its per-gate error switches (0.01 to 0.49 per sample) are mostly not output relevant; such circuits must be tested with K drawn from F (Section 266, R448).


## F225 (round 1406): C1334 (decay of small switching sets) for all approximated gates
In the CAP setting (inputs ORs of many l-cliques, on with probability about 1/2), the error AND gate is switched by completing one input only; P[a <= l | switch] stays at 0.48 to 0.71 and P[a = 2] at 0.15 to 0.35 for n = 16..40, with no decay. The DROP3 decay (R448) needs rarely-on inputs. Lesson: split by input probability (C1335). Section 267; R449.


## Note (round 1407): splitting gates by input probability (C1335 (b))
By TWO-OFF (R450) a large switch needs two inputs off, which has constant probability for constant-probability gates; measured large-size shares are 0.29 to 0.52 for CAP gates. The split that matters is by switching size, not by gate type; C1335 (b) is superseded by C1336. Section 268.


## Note (round 1408): extending the Harris step of Lemma D2 beyond depth 2
The bound sum_j P(AND_j(X)) <= ln(1/beta) uses that the counted gates are inputs of the output OR. For internal gates of deeper circuits, P(inputs on in X) is not controlled by beta; a direct extension fails and needs output pivotality (C1337). Section 269; R451.


## Note (round 1409): independence step of Lemmas D2/D3 under sharing
The per-level bound uses that a gate's input and its sibling depend on disjoint edges; with shared gates the same small switch is counted along every root-to-leaf path through it, so the bound grows with path multiplicity, which can be exponential in depth for circuits. Section 270; R452.


## Note (round 1410): independence step under leaf sharing
Lemma SHARE (R453) needs each switching leaf to be used by one inner gate only; if the leaf also feeds the sibling input, its switch and the sibling's X-value are dependent and step (ii) fails. Gate sharing above the leaves is harmless (outer fan-out does not enter). Section 271.


## Note (round 1411): labeling 'both inputs off' as large (Sections 270, 271)
A switch with both inputs off in X can be caused by one leaf feeding both inputs; its minimal switching set is that leaf's (size <= l), so it is small in the TWO-OFF sense. The labeling of R452/R453 data is corrected in Section 272 (R454); the bounds of R452/R453 are unaffected because the double switch is bounded separately by rho* nu_sh.


## Note (round 1412): expecting overlapping supports to inflate the correlation factor
Measured gamma = P[f, g sw]/(P[f] P[g sw]) decreases with overlap (0.70 to 0.88 at o = 3 versus about 1 at o = 0): an overlapping leaf on in X tends to turn g on in X, which forbids the switch. The Janson-type bound of R455 is an over-estimate here. Section 273.


## F226 (round 1413): multiplicative per-level ceiling for the small-switch part (R451-R455 chained over depth)
By Lemma NU each level with gates on with constant probability costs a factor 1 + Omega(mu); over the depth of a general circuit the product is not n^(o(log n)). Data (depth 3 to 9): the product ceiling grows geometrically (small/B falls to 0.03-0.07) while the small part stays flat. Lesson: charge at the leaf (Lemma INF, depth-free). Section 274; R456.


## Note (round 1414): Harris at the output (R451-R455)
The step sum_j P[AND_j(X)] <= ln(1/beta) used Harris in the wrong direction (audit run 102; counterexample: S copies of one gate). Correct form: Janson on the witness expansion, sum_j P[AND_j(X)] <= ln(1/beta) + Delta_W/2, or the exact product for edge-disjoint gates. Section 275; R457.


## Note (round 1415): none new; Lemma EXP (R458) needs vertex-disjoint supports for the negative-association step.


## F227 (round 1416): vertex-disjoint leaf supports as a working hypothesis (R458, R459)
With pairwise vertex-disjoint supports of size m there are at most n/m leaves, so the union bound already gives adv <= n^(-1+o(1)) p^(-1) -> 0; every detecting circuit has leaves sharing vertices. Results proved under this hypothesis concern circuits with vanishing advantage. Lesson: do the expansion with overlapping supports (C1343). Also refuted: E[N_t] <= (S d)^t (threshold circuits have N_t = C(NL, t) at size O(t NL)). Section 277; R459.


## Note (round 1417): the factor (n/k) per shared vertex in Lemma OVL
The worst-case bound R <= (n/(k - t l))^(o) is loose by a factor of about 4 against the data at one shared vertex (gamma 1.1-1.5 versus n/k 4.8-6.4), because only a fraction of the switches use the shared vertex. Section 278.


## Note (round 1418): expecting detection to need large certificate size W
The trivial detector has W = C(k,l), far below 1/rho, and detects anyway, because every switch needs at least C(k-2,l-2) > k/2 leaves (R461): detection lives entirely in the forced-overlap regime, so a lower bound on W is not the route. Section 279.


## Note (round 1419): CERT (ii) (t >= C(k-2,l-2)) for all exact circuits
False: the cover detector (AND over a triangle cover of each k-set) is exact and switches with t = 1. What is true for all exact circuits is that small-t switches need a near-clique of X inside K (R462). Section 280.


## Note (round 1420): none new; the reduction of the small-t channel to the approximator advantage (R463) is lossless.


## F228 (round 1421): C1345 by per-gate charging of negative errors
P[D_g(Y)] splits into an X-side part (errors already present in the background), a small-switch part (CAP type, up to n^(-2+o(1)) per gate) and the Razborov part (L^2 [k]_(l+1)/[n]_(l+1)); the first two summed over S gates allow polynomial S only. Lesson: charge on a canonical certificate path of each missed output switch (C1348). Section 282; R464.


## F229 (round 1422): testing C1348 on generic layered circuits; charging small negative errors to adv(C~)
Small negative errors make the approximation off, so they are not false positives of C~ (R465 (i)). Generic layered circuits switch with few leaves (their own local false positives), outside the premise t > k/2 of C1348; all their missed switches are paid by small or X-side errors. Lesson: test C1348 on near-exact detectors, and bound small-t switches of the true circuit separately. Section 283.


## F230 (round 1423): C1348 (a Razborov-size error on the canonical tree except with probability adv(C~) + n^(-Omega(1)))
Near-exact detectors (chain, balanced, cover, drop3) with adv(C~) = 0: 23 to 72 percent of missed forced-overlap switches carry only small and X-side errors on the canonical tree (first discarded union nearly present in X). Lesson: only a constant share can be hoped for (C1349). Section 284; R466.


## Note (round 1424): minimal-kill-set re-weighting in KILL (R459 (i))
Audit run 103: the re-weighted terms count t-sets of on singly-pivotal leaves, not minimal kill sets (counterexample AND(a, b)); repaired bound adv <= (1 - beta)((1 + rho*)^W - 1). Propagated to R460 (iii), R461 (iii) in Section 285 (R467).


## Note (round 1425): F230 reconsidered
The low shares of Section 284 came from the canonical k-clique of Y being different from K at small n (Y has 3-5 k-cliques there); with K the only k-clique the chain detector's share matches 1 - p^2 + O(p^3) and tends to 0.98 at k = ln n (R468). F230 stands as a statement about the stated form of C1348 at small n only.


## Note (round 1426): C1343, C1344 withdrawn after audit run 104
C1344 (a) (absolute constant per leaf in the small-t regime) is false: stars through one vertex give gamma about (n/k)^(t-1) (2/m)^t. R462 (iii) is polynomial, not superpolynomial. The small-t channel is handled only by R463 (approximation) and R466 (true circuit). Section 287.


## F231 (round 1427): C1349 as a statement about certificate trees alone
The adversarial OR-chain (each step an OR over all triangles through the new vertex and an earlier pair) has a Razborov share tending to 0 (about exp(-C(L2,2) p^3) small-error escape), but it fires on almost every null graph (n^k p^(2k-3) triangle trees), so its advantage tends to 0. Lesson: the share statement must use the null side (C1350). Section 288; R470.


## Note (round 1428): looking for an adversarial per-k-set detector with intermediate null firing
Every r-window OR-chain (r = 2..k-1) fired on all sampled null graphs at n = 24, 32 (DENSE: certificates omit (k-2)(k-3)/2 edges). No family with intermediate firing probability and small Razborov share was found. Section 289.


## Note (round 1429): certificate union bound without an overlap condition
adv <= (ln(1/beta) + Delta_F/2) max_F R_F is vacuous for heavily overlapping certificate families: 'K_k plus a pendant vertex' has mu about 10^20 with Delta_F/mu of the same order and still computes essentially CLIQUE. Section 290; R472.


## Note (round 1430): none new; the pendant-type overlap of Section 290 disappears after grouping certificates by core (R473).


## F232 (round 1431): exponential product bound (L2 p^2)^(floor((k-L2)/2)) on P[all first discarded unions small] for all trees covering E(K)
False: the chain detector's tree has a single first discarded union, so P[all small] = p^2 + O(L2 p^3). Only trees with many edge-disjoint first discarded unions (balanced, drop3) obey product bounds. Lesson: use the single-union bound (R474), which already gives a constant share. Section 292.


## Note (round 1432): none new; candidate-rich leaves handled by Lemma CAND (R475) up to the pair-moment condition C1355.


## Note (round 1433): none new; the X-side term is isolated as C1356 (R476).


## Note (round 1434): the n^(0.44 k) figure of Sections 282-292
Audit run 105: it ignored the positive errors of plucking; with Erdős-Rado plucking priced, the chain gives only S >= n^(c sqrt k). The figure is withdrawn as a consequence; n^(Omega(k)) would need a robust-sunflower term bound. Section 295; R477.


## Note (round 1435): testing C1356 on vertex-local detectors
For vertex-local detectors C1356 holds trivially (R478) and the circuits are large by counting, so these tests carry no information about small circuits; the content of C1356 is in gates mixing vertex sets (C1357). Section 296.


## Note (round 1436): searching for a mixing counterexample to C1357
In the hub detector and the OR-chains, mixing gates are either above the discard level (empty approximators) or leaf-like ORs on in X; no mixing circuit with constant advantage and mixing contribution above 1/4 was found. Section 297; R479.


## Note (round 1437): the second-moment step of Lemma CUT for sunflower-like gates
A gate accepting all cliques containing a fixed small core has large mu but P[on in X] <= p^(C(c,2)); the bound (1 + D)/mu then fails, and handling the core gives only N*_c, polynomial for c = 2. Section 298; R480.


## Note (round 1438): constant-size cores at the cut
Cut gates whose accepted families are sunflowers with cores of constant size c give only S >= n^(c(1-o(1))) (R481), polynomial; this is the classical sunflower obstruction and cannot be removed by the cut argument alone. Section 299.


## Note (round 1439): none new; the spread-to-Delta translation (R482) is proved, and the remaining quantity is the number of pieces of the core decomposition (C1361).


## F233 (round 1440): single-level cut arguments (R480-R483) for superpolynomial bounds
A cut gate anchored at a constant-size core (all accepted sets contain a fixed pair, spread petals) is on in X with probability about p and covers a k-set with probability about (k/n)^2; C(n,2) such gates cover all k-sets at any level, so a single-level cut gives at most S >= n^(c_min (1-o(1))). Lesson: follow anchors across levels (C1362). Section 301; R483.


## F234 (round 1441): strict core doubling across levels (c_(2s) >= 2 c_s - overlap)
False when the two merged gates share their anchor: a circuit can keep one anchor pair {a, b} through all levels (sub-circuits detecting (k-2)-cliques in common neighbourhoods). The cost then appears only through the number of anchors and the sharing between anchored sub-circuits (C1363). Section 302; R484.


## F235 (round 1442): treating C1356-C1363 as open targets toward new lower bounds
For constant k they follow from B. Rossman, The monotone complexity of k-clique on random graphs (FOCS 2010; SIAM J. Comput. 43 (2014) 256-279), whose n^(k/4 + O(1)) is tight; the route stays monotone and cannot bear on P vs NP by itself. Lesson: check uniformity in k or move to a non-monotone model. Section 303; R485.


## F236 (round 1443): expecting items 82-86 to give new bounds or to reach non-monotone circuits
All circuit steps use monotonicity (X + E(A) inside Y, certificates as edge sets, approximation of monotone gates, cut step of R480); the monotone conclusions are covered by Rossman (average case, n^(k/4+O(1))) and Cavalar-Kumar-Rossman (n^(Omega(k)), k <= n^(1/3-o(1))). Only the random-graph estimates are reusable. Section 304; R486.


## Note (round 1444): no new F-entry; R487 records that the cut argument R480-R484 cannot be applied verbatim to slice circuits (threshold literals have dense certificates of constant null probability). Section 305.


## Note (round 1445): the cost factor (1-p)^(-|N|) proposed for mixed certificates in item 87 is wrong; the correct planted/null factor is at most exp(|N| C(k,2)/(M - |F| - C(k,2))) (R488). Not a failed route, a corrected definition. Section 306.


## Note (round 1446): no F-entry; the feared blow-up of the overlap D for gates sharing non-edges does not occur on the planted side (R489); the cost moves to the null Janson term (C1366). Section 307.


## Note (round 1447): no F-entry; the null Janson blow-up from a common non-edge core (C_X up to 7.8e64 at n = 200, s = 1000) is an artefact removed exactly by conditioning on the core (R490). Section 308.


## Note (round 1448): no F-entry; the suspected null-side obstruction C1367 does not exist beyond polynomial factors (R491). The Harris step in Janson's proof is invalid for mixed conjunctions but is replaced by conditioning at cost 1/(1-mu). Section 309.


## F237 (round 1449): additive per-gate counting (cut argument) on the slice
The cut inequality, repaired for mixed certificates (R488-R491), divides the circuit's advantage by the largest per-gate excess. The triangle-count threshold gate, of size O(n^3) polylog, has excess n^(-3/2+o(1)) under planted versus null G(n,m) at p = e^(-2), k = ln n, so every such bound is at most n^(3/2+o(1)) up to polynomial factors. In the monotone case the restriction to clique-shaped certificates with bounded overlap excluded threshold gates; on the slice it cannot be imposed. Lesson: super-polynomial slice bounds need a non-additive argument. Section 310; R492.


## F238 (round 1450): approximation method (clique-term unions, plucking) on slice circuits
Every increasing approximator of NOT x_e errs with probability at least min(p,1-p) (R493), so each threshold literal L_e of the slice construction costs a constant error p = e^(-2), far above the per-gate budget adv/S. The composite triangle-threshold gate also has constant best error (0.344 at n = 40). Matches Razborov, On the method of approximations (STOC 1989). Lesson: on the slice the approximator class must contain non-increasing functions. Section 311; R493.


## F239 (round 1451): natural non-monotone approximator classes on the slice
Polynomial threshold functions and low-degree polynomials contain the triangle threshold exactly from degree 3 (R492 cap) and compose only at constant depth (Razborov-Smolensky); width-bounded mixed-literal DNFs exclude the threshold (test error 0.460 vs 0.467 at n = 40) but fail at NOT gates (Razborov 1989). Any class whose distance is efficiently computable yields a natural property, blocked by Razborov-Rudich under exponentially hard pseudorandom functions. Section 312; R494.


## Note (round 1452): no new F-entry; R495 gives the common reason behind F237-F239: at k = Theta(log n) the planted slice sampler is a candidate PRG (stretch -log2 E_X[cl_k] > 0), so any natural method for the target is self-defeating. Section 313.


## F240 (round 1453): self-referential natural-proofs barrier SELF-NATURAL (R495 (iii))
The planted slice generator's seed has Theta(n^2) bits (about 0.572 M), not Theta((log n)^2), and exhaustive search breaks it in time 2^(0.2 (log2 s)^2); Razborov-Rudich needs 2^(s^eps) security, so the barrier does not apply at P/poly scale. The stretch identity of R495 (i)-(ii) stands. Lesson: track seed length before invoking cryptographic barriers. Section 314; R496.


## F241 (round 1454): hardness magnification through self-reductions of the planted slice problem (C1371)
Shrinking to random induced subgraphs needs subinstances of size n >= (cN/K) ln n, so at K = N^delta a lower bound N^(2+eps) transfers only to n^((2+eps-delta)/(1-delta)-o(1)) and at K = Theta(log N) no shrinking exists; embedding goes the other way and leaves the threshold. Magnification would need a different (meta-problem) reduction. Section 315; R497.


## F242 (round 1455): GF(2) low-degree correlation for planted clique at k = Theta(log n) (C1372)
The parity of the number of k-cliques is a GF(2) polynomial of degree C(k,2) = Theta((log n)^2) with advantage about 1 on the planted slice, so a Razborov-Smolensky argument can give at most exp((log n)^(2/O(h))) for depth h. Lesson: at logarithmic clique size the exact algorithm has low degree; degree methods need k = n^(Omega(1)). Section 316; R498.


## Note (round 1456): no F-entry; degree-bit parities (GF(2) degree 2^j) were tested as low-degree distinguishers at k = n^delta and showed no advantage (R499). Section 317.


## F243 (round 1457): Fourier-norm route to GF(2) low-degree hardness (C1373)
Degree-2 GF(2) polynomials (inner product) have Fourier l1-norm 2^(N/2) on N edge variables, while planted/null character biases are only polynomially small, so bounding sum |hat f| max |Delta| gives nothing. Lesson: use algebraic structure (derivatives, quadratic-form rank, Razborov-Smolensky hardness). Section 318; R500.


## Note (round 1458): no F-entry; R501 settles the low-rank part of C1374 and leaves the high-rank part C1375. Section 319.


## Note (round 1459): no F-entry; direct induction for C1376 on a pair (u,v) fails because the p-biased measure is not invariant under Dickson's change of variables and the character expansion of the pair factor g has l1-norm above 1 (recorded as a proof obstacle, not a failed route). Section 320.


## Note (round 1460): no F-entry; the induction for C1377 with an arbitrary pivot pair fails (path w-u-v-x; 3 of 411 random pivots), so a pivot rule is needed. Section 321.


## Note (round 1461): no F-entry; the exhaustive search over all graphs with at most 6 vertices found no counterexample to C1377 and no graph without a good pivot. Section 322.


## Note (round 1462): no F-entry; the weaker-constant route (c) was not needed for the tested families, since every non-NF family computed lies far below the target (ratios 0.76-0.92). Section 323.


## Note (round 1463): no F-entry; the middle-rank gap closes only asymptotically (n_0 about 2^126 for delta = 0.3, eps = 0.1) with the current crude character bound of R501. Section 324.


## Note (round 1464): no F-entry; item 88 closed with the quadratic case of C1373 conditional on C1377 and degree >= 3 open. Section 325.


## Note (round 1465): no F-entry; the interpolation route gives a cleaner target (C1381) and no counterexample was found. Section 326.


## Note (round 1466): no F-entry; the pointwise good-matching coupling does not exist for every matrix (3x4 grid), although stochastic domination still holds there. Section 327.


## Note (round 1467): no F-entry; the distributional recursion (REC) avoids the pointwise failure of R503 (ii) and holds for all pivots of the 3x4 grid. Section 328.


## Note (round 1468): no F-entry; the naive van der Corput step with h independent of x fails for biased measures, and is replaced by the exact identity of R511 (ii) with the conditional measure mu_h. Section 329.


## Note (round 1469): no F-entry; the cubic bound of R512 is valid but weak at N <= 12 because supp h has density 2p(1-p) = 0.234. Section 330.


## Note (round 1470): no F-entry; bias bounds alone (R512) cannot detect the advantage of sparse polynomials that are nearly constant under the null; this is why the activation bound R513 is needed. Section 331.


## F244 (round 1471): sharpening the activation bound through Delta_K P alone
Any bound on adv(P) that uses only the change Delta_K P = P(X OR E(K)) - P(X), and not its correlation with (-1)^P, is at least P[flip]; at small n adv/P[flip] = 0.76-0.93 (triangle parity, K_6, K_7) and at large n P[flip] can be near 1/2 while adv is tiny. Lesson: the cancellation lives in E_X[(-1)^P G_P]. Section 332; R514.


## Note (round 1472): no F-entry; local canonical injections (smallest u- or v-neighbour) for C1384 fail on 7-vertex graphs, so the injection must be global (matching). Section 333.


## Note (round 1473): no F-entry; no Hall violation was found for the min-degree pivot. Arbitrary pivots fail the Hall condition in 11-20% of sampled cases, so the pivot rule cannot be dropped. Section 334.


## Note (round 1474): no F-entry; audit run 110 corrected the slice sentence of R493 (i) (F238 stands for clique-term approximators on o(n) vertices) and left R497 (ii) open, which does not affect F241. Section 335.


## Note (round 1475): no F-entry; the uniform degree-ratio (double counting) proof of C1387 fails for 22 min-degree pivots on 7 vertices, although Hall holds there. Section 336.


## Note (round 1476): no F-entry. Section 337.


## Note (round 1477): no F-entry. Section 338.


## Note (round 1478): no F-entry. Section 339.


## F245 (round 1479): min-degree pivot rule for the Hall/injection step (C1387) and in-degree <= 2 (C1388 (a))
Slot in-degrees reach 3 on 8 vertices and 4 on 9 vertices; the min-degree pivot violates Hall on 2 of 200 random 9-vertex graphs (masks [396, 368, 409, 245, 46, 410, 394, 109, 103] and [108, 196, 499, 385, 100, 213, 183, 366, 140]). Other pivots satisfy Hall and (REC) there and C1382 holds. Lesson: choose the pivot from the bad/slot structure or prove (REC) directly. Section 340; R522.


## Note (round 1480): no F-entry; the rule minimizing the unweighted number of bad sets failed once (9 vertices), while minimum fill and minimum weighted bad mass never failed. Section 341.


## F246 (round 1481): exact-weight one-vertex injection as the route to (REC) (C1387, C1389)
Hall fails for the minimum-degree rule (F245) and the minimum-fill rule (deficiencies up to 7 at 9-10 vertices), while (REC) holds for nearly all pivots on the same graphs and C1382 holds. The injection is q-uniform and ignores that for q < 1/2 deeper deletions carry more weight. Lesson: prove (REC) at fixed q <= 1/2 with a fractional transport over multi-vertex deletions. Section 342; R524.


## Note (round 1482): no F-entry; audit run 111 corrected R506 (rank-loss probability bound) and R510 (ii) (one clause); both repaired, no route abandoned. Section 343.


## Note (round 1483): no F-entry. Section 344.


## Note (round 1484): no F-entry; item 90 closed with the single-pivot routes replaced by the averaged recursion C1392. Section 345.


## F247 (round 1485): local (per-subset or per-size) proof of the averaged recursion C1392
In the exact subset form of R528, D_j(U) >= 0 fails in 6275 of 6554 tested 6-vertex graphs and the per-size aggregate fails 28162 times, while the full weighted sum is never negative. Lesson: pair subsets of different sizes or use a generating function in q. Section 346; R528.


## Note (round 1486): no F-entry; the generating-function certificate succeeded on all tested graphs. Section 347.


## Note (round 1487): no F-entry. Section 348.


## Note (round 1488): no F-entry; compensation by P2 alone (rank-stable edge deletions) does not suffice (fails in 53766 cases at N = 6), so C1394 uses P1. Section 349.


## F248 (round 1489): injection for C1394 keeping the extension edge uv
Mapping a 4-drop configuration (U, uv) to (W - x + u, u, v) or (W - x + v, v, u) leaves 60 (N = 5) and 12690 (N = 6) configurations without image and fails Hall in 60 and 10380 cases. Lesson: let the extension edge change (images Z = U - x - y with an edge from x or y), which satisfies Hall on all tested graphs. Section 350; R532.

## F249 (round 1491): per-U bound b(U) <= 2 (C1396 (a))
For k disjoint copies of P4 with U the whole vertex set, every middle edge is a 4-drop edge (omega(b, c) = 0 by DROP-OMEGA), so b(U) = k; exhaustive N = 7 gives max b(U) = 8. Bounded b(U) is not available; only the ratio I(U) >= 3 b(U) survives.

## F250 (round 1492): local Hall C1395 (images with Z inside U)
On 20000 random G(8, 1/2) graphs the local bipartite graph has 9 Hall failures (j = 1, m = 3, e.g. code 264723080), while the global count N_bad <= P1 holds. The injection for C1394 must use images with Z leaving U.

## F251 (round 1492): uniform fractional spreading (R533) beyond N = 7
Star with centre 0, leaves t_1..t_k, path 0 - 1 - 2: the image ({1, 2}, 1, 0) is shared by k sets U = {t_i, 0, 1, 2} with b = 1, I = 4, load k/4. Random N = 8 sample gives 4/3; degree-balanced weights give 4/3 as well.

## F252 (round 1493): local-only injection at moderate densities
Local Hall (images inside U) fails at N = 8 for p = 0.3 (3 cases), 0.5 (16) and 0.7 (7) in 60000 samples each, never at p = 0.2. Confirms F250 across densities; one outside vertex t is necessary in general.

## F253 (round 1494): star bound N_bad <= S at j = 1
Star images (W - x + u, u, x) alone do not pay for the 4-drop configurations: first failure N = 6, m = 2, edges 01 02 03 05 12 13 14 23 (N_bad = 13, S = 12, P1 = 36); 180607 failures among all 7-vertex graphs. The failing mass lies in the classes with |N_W(u)| = 1.

## F254 (round 1495): leaf bound at j = 1
Leaf images (G[Z] a star centred at z, N_Z(w) = {z}), a superset of the star images, still fail to dominate N_bad: 390 cases at N = 6, 180607 at N = 7, 46035 among the 8-vertex atlas extensions, exactly the cases where the star bound fails. Example: K4 plus two pendant vertices, m = 2; triangle images are needed.

## F255 (round 1496): explicit rule families R1 to R4 at j = 1
Star, triangle and leaf images (R1 to R3) fail Hall on 6720 labelled 7-vertex cases (double star with centres 0, 1: six configurations, five images); adding outside leaves (R4) leaves 420 failures at N = 7 and 390 among 8-vertex classes. Only the full one-swap family (R5) succeeds.

## F256 (round 1497): degree criterion for the one-swap graph
Minimum left degree >= maximum right degree fails in 3540 of 72018 cases at N = 6 and in 219744 of 654058 cases at N = 8 (at j = 1: left degree can be 2 while an image is hit 30 times). Hall for C1400 is not a consequence of degree regularity.

## F257 (round 1498): C1400 and C1394 at N = 10
Random graph with edges 01 03 05 07 14 15 16 19 25 26 27 28 34 37 38 46 48 58 67 69: at (j, m) = (1, 2), N_bad = 132 > P1 = 126 (P2 = 40, c = 34). The one-swap Hall condition fails (deficiency 6). Found by sampling 100000 G(10, 0.35) graphs.

## F258 (round 1498): C1393 and the uniformly averaged recursion C1392
Girth-5 graphs of maximum degree 4: c(1, 2) = -1 (n = 12), -9 (n = 14), -19 (n = 16), by the exact formula of R541; the t-polynomial of F_1 is negative near t = 0 (min -0.111 at n = 16). The coefficient certificate and the uniform average over edges cannot prove C1377 in general; d-regular girth-5 graphs with d >= 4 give c(1, 2) = n d (d - 1)(3 - d)/2 < 0.

## F259 (round 1499): one-step pivot recursion with any pivot distribution
On two girth-5 graphs (19 vertices, 34 edges; 20 vertices, 38 edges; experiments/s41/r1499_girth5_big.txt lines 4 and 9) the best convex combination of single-pivot recursion margins is negative (about -9e-4 at q about 0.06), computed by LP over the edge simplex. The domination induction of R510/R527 cannot prove C1382 there, although C1382 and C1377 hold.

## F259 addendum (round 1500)
By Lemma EXPAND (R543) the failure is structural: for girth >= 5 every pivot has q^2 margin 1 - (d_u - 2)(d_v - 2) at j = 1, negative whenever (d_u - 2)(d_v - 2) >= 2, so no pivot distribution works as q -> 0 on such graphs.

## F260 (round 1501): fixed-k pure Schur recursions
By Lemma EXPAND the best k-step q^2 coefficient |E| - k - |E(C)| over pivot sequences is negative for k = 1, 2, 3 on greedy girth-5 graphs with 40 vertices and maximum degree 5 or 6 (values down to -7), and gets worse with k. Pure Schur recursions with any fixed number of steps cannot prove C1382; the mixed recursion of R544 does.

## F261 (round 1502): direct transfer of the mixed pivot to cubic forms
Deleting the three variables of a pivot monomial does not give a principal submatrix of M_T, because M_T still contains the slices of the deleted variables that lie in T; the monotonicity step of R544 fails as stated. A modified comparison object is needed (Section 364.5).

## F262 (round 1503): C1402 for all s in [0, 1]
Triangle parity on K_6: nu = 4 edge-disjoint triangles but rank(M_V)/2 = 2 on the full set, so X_T >=_st Bin(4, s^3) fails at s = 1 (and Bin(3, s^3) as well). The statement is kept only for s <= 1/2, where the ratio is at least 1.99.

## F263 (round 1504): pointwise on-D bound for cubic pivots
rank(M_T) >= 2 + rank(M_T restricted to T - {i, j, k}) for T containing the pivot monomial fails in 122 of 7584 (T, pivot) pairs (n = 8). The 3 x 3 pivot block is alternating, hence singular, and a 2 x 2 Schur elimination produces entries quadratic in the indicator of T, leaving the class of C1403. The on-D branch must be distributional (C1404).

## F264 (round 1505): arbitrary and minimum-degree pivots for C1405
The shifted domination fails for 32 of 416 pivots (n = 8), e.g. monomials 356, 234, 014, 125, 467, 256 with pivot 125 at s = 0.05, j = 3; choosing a pivot that meets the fewest other monomials fails in 9 of 120 cubics.

## F265 (round 1506): shifted domination C1405 as a universal reduction
Cubic 034, 127, 145, 256, 067, 027, 046, 134 (n = 8, Q = 0, nu = 2): every pivot of every maximum disjoint family violates C1405, although C1404 holds for all of them. Pivot rules based on intersections or on the increment-0 mass succeed only in 293 to 318 of 320 random cases.

## F266 (round 1507): C1404 (on-D domination by 1 + Bin(nu - 1, s^3))
e3 on four variables (x0x1x2 + x0x1x3 + x0x2x3 + x1x2x3): for any pivot, T = {0, 1, 2, 3} gives M_T = 0, so P(X >= 1 | D) = 1 - s < 1. C1403 still holds (ratio 4(1 - s)). The pivot induction of R547 discards the off-D surplus and cannot prove C1403 as stated.

## F267 (round 1508): slow exact search for maximum disjoint families
Enumerating all subsets of up to 40 monomials to find maximum disjoint families made the dense tests time out (two 9-minute runs lost); limiting the search to families of size at most 3 (nu <= 2 for n = 8) fixed it. Recorded as a tooling note.

## F268 (round 1509): canonical multi-deletion for the j = 1 product bound
Deleting the smallest vertex of every contained family monomial is injective and removes all family monomials in 3330 structured tests, but in 3 cases the image is again a zero configuration (the flips of several deletions cancel). The map needs a correction rule before it can prove C1406.

## F269 (round 1510): Deletion-Lemma-only fibre relaxation
Maximizing the fibre weight subject only to the Deletion Lemma constraints exceeds (1 - s^3)^nu for nu = 2, 3 at every s in [0.1, 0.5] (0.78125 versus 0.765625 at nu = 2, s = 1/2). The proof of the product bound must use the affine dependence of the entries on S.

## F270 (round 1511): naive induction on nu for C1407
Charging a zero pattern S' + m to the slack of pattern m - x at the same S' needs the slice of x to vanish on the pairs of S'; with H containing {a,0,1}, {b,0,1}, {c,0,1} and S' = {0,1} no x works. The induction must move S' or average over x.

## F271 (round 1512): domination by Bin(nu, s^3) for cubic forms (C1402, C1403, C1408)
C = 012 + 015 + 024 + 045 + 123 + 125 + 135 + 234 + 245 + 345 on 6 variables has nu = 2 but max_T rank(M_T on T) = 2, so P(X >= 2) = 0 < s^6. The domination statements fail at j = 2; only the expectation form C1409 can hold. Earlier random tests (R546, 150 cases) missed this structured example.

## F272 (round 1513): on-D expectation step for C1409
Requiring E[2^(-X) | D] <= (1/2)(1 - s^3/2)^(nu - 1) on the event that the pivot triple is sampled fails for e3 on four variables: E[2^(-X) | D] = (1 + s)/2. The induction for C1409 must use the off-D surplus.

## Note (round 1514)
No new failed approach this round; the item 93 failures are F264 to F272 (summary in Section 378).

## Note (round 1515)
Plain Cauchy-Schwarz after SELF-VDC (bounding |E[(-1)^(D_h P) G G_h]| by E|G G_h|) only returns adv <= P[flip] (R514); the gain must come from the bias of D_h P, which R558 extracts by the junta decomposition.

## Note (round 1516)
The estimate J_* ~ k^2 n in Section 379.4 was too pessimistic for triangle parity; the correct count is C(k,2) + k(n - k). No failed approach this round.

## Note (round 1517)
Witness-pair (induced matching) constructions for rank(D_h t) give only rank >= c n (vertex-disjoint triples, or the edges at one vertex), far below the needed Omega(n^2); the Kronecker-sum principal submatrix (R560) was used instead.

## F273 (round 1518): elementary rank bounds for the triangle-parity derivative
Independent sets and induced matchings in G_h (density s constant) have size Theta(log n), so block constructions (R561) give rank(D_h t) of order n log n, below the 2 k n = 2 n^(1 + delta) needed in TRI-PLANT. A random-matrix input (C1411) is required.

## Note (round 1519)
The rank-of-full-derivative route (C1411, R560) is superseded: a second van der Corput step only needs the rank of the rows of M_h in supp h, for which an explicit star gives a linear bound.

## Note (round 1520)
No failed approach this round. The null-bias route (C1409) is not needed for the planted side, because the c = 1 form of R558 avoids the null-bias term; C1409 remains of independent interest.

## Note (round 1521)
The J_* cost of R558/R563 was an artefact of bounding the planted response by a junta; writing the planted sample as x OR E(K) and bounding the bias of P_K directly (R564) replaces J_* by C(k,2).

## F274 (round 1522): coordinate-peeling numerics at N = 60
Estimating the structural parameter R by peeling high-degree coordinates until E_h (1 - pi_0)^(sigma_h/2) < 0.1 is uninformative at N = 60: sigma_h is bounded by |supp h| ~ 14, so the threshold is reached only when the cubic is empty. Greedy induced families are also empty for dense random cubics at this size.

## Note (round 1523)
A single centre gives only a factor 1 - s (the centre itself may be outside supp h); many centres are needed, which is why MULTI-STAR uses the first sampled centre.

## Note (round 1524)
No new failed approach; item 94 failures are F273 and F274.

## F275 (round 1525): iterated van der Corput for degree n^(c delta)
Each van der Corput step squares the bias, so |bias Q| <= eps needs rank >= 2^(d-1) log2(1/eps); with rank <= N this limits the method to d <= log2 N + O(1). C1373 at degree n^(c delta) cannot be reached this way.

## F276 (round 1526): principal-block DEG-D-BIAS at high degree
For the 4-clique parity (degree 6) rank M[U, U] is 0-4 for n <= 18: a monomial contributes to the principal block only if all its d coordinates lie in U, a loss of about 0.3^d. The rows-in-U, all-columns variant is needed for high degree.

- Round 1527: no new failed approach (documentation round).

## F277 (round 1528): multi-star witnesses are incomplete for C1415
The projective Steiner triple system cubic P_m (all lines {a, b, a+b} of F2^m - 0) has clean matching number <= 1 in every link graph: the link of v is the perfect matching {a, a + v}, and any two points a_1, a_2 + v lie on a common line, violating cleanness (b). So MULTI-STAR (R566) gives nothing, although CUBIC-BIAS gives |bias|^2 <= exp(-0.0055 N) numerically (R571). Peeling coordinates W (subtracting x_w times the link of w) keeps only lines avoiding W, and a clean star of size t at v then needs v + (A ∔ A) inside W, where A ∔ A is the restricted sumset of the star points, of size >= t - 1; so each clean star costs at least t - 1 peeled coordinates, and the factor 2^R of DECOMP is paid for a gain that MULTI-STAR converts only into (1 - s)^m + c_3^t. The witness in C1415 must be the support rank itself (or a translate-rank structure), not stars.

## F278 (round 1529): first-moment count for the even case of STS-SIGMA (C1416)
Dependencies among the rows of supp h of M_h for the STS cubic are t supported in S with t h in {0, 1}. Counting pairs (T, S) with T inside S: given T, the constraint on the rest of S has rank at most dim(tA) - |T| <= 2^(m-1) - |T| for even t (t^2 = 0 forces tA inside Ann(t)), so the expected number of dependencies is at least exp(N [max_x (x ln s + H(x)) + (1/2 - x) ln(1 - s)]) = exp(N (0.2103 - 0.0826)) = exp(0.128 N) at x = s/(1 + s). The expectation is dominated by rare structured S (unions of cosets), so the first moment cannot show that the kernel is O(1). Replaced by the coset-block argument of R572, which gives only sigma_h >= |S|/2^r - 1.

- Round 1530: no new failed approach. Note: the deletion bound r3(P_K) >= r3(P) - 2 C(k,2) is useless in the middle regime r3(P) <= 2 C(k,2), so the planted half of C1417 cannot follow from the null half by deletion alone.

## F279 (round 1531): proving the null half of C1417 through r3 directly
r3 is not computable and has no monotonicity under restriction that we can use: the only elementary link is the easy direction r3(F) <= c => ||(-1)^F||_(U^3) >= 2^(-c/2) (a Fourier coefficient of Phi), i.e. E_h 2^(-rank M_h(F)) >= 2^(-4c). Turning a lower bound on r3(P) into a lower bound on r3(P_S) would need the inverse theorem in the sparse setting, which is C1418 itself. The round therefore bypassed r3 and bounded the bias by the sparse rank functional (R574).

## F280 (round 1532): edge-disjoint but vertex-overlapping block packings for SPARSE-VDC
For edge-disjoint copies of K_5 sharing vertices, the principal block of M_h[S, S] is not block diagonal: an edge xa of one copy and xb of another lie in the triangle xab, and the entry is h_ab, which is nonzero with probability p. So the rank is not additive over an edge-disjoint K_5 packing, and the n^2/20 copies do not give exp(-c n^2) directly. Also, a first-moment count of the kernel of the A x B row block fails: for a single vertex b the star-shaped kernel vectors already have dimension about p n/2. The working argument (R575) uses a three-part split with rows at A-B1 edges and columns at B1-B2 edges, which is block diagonal over a in B1, and conditions on the A x B2 part.

## F281 (round 1533): TRI-QUAD and TRI-GROUP do not extend to s-clique parity for s >= 4
Both rigorous triangle arguments use that two vertex-disjoint edges never lie in a common monomial: for triangles the entry M(e, f) vanishes unless e and f share a vertex, which makes the A-B1 x B1-B2 submatrix block diagonal over a in B1 (R575) and makes vertex-disjoint groups block diagonal (R574). For s >= 4 an s-clique contains vertex-disjoint edges, so M(va, a1 c) for a != a1 receives the terms det [h_j(g)] of the cliques {v, a, a1, c, ...}, and vertex-disjoint groups interact through cliques with two vertices in each group. Block-triangular orderings fail for the same reason (M is symmetric and the cross entries appear in both directions). Restricting B1 to an independent set of the graph S restores block diagonality but only with |B1| = O(log n). Growing s: SPARSE-VDC bounds |bias|^(2^(d - 2)), d = C(s, 2), and E 2^(-rank/2) >= 2^(-N/2), so the method gives nothing once 2^(C(s,2) - 2) >= N (consistent with F275).

- Round 1534: no new failed approach (summary round).

## F282 (round 1535): star conditioning gives only a linear rate for the 4-clique parity
K4-STAR (R578) frees only the n - 1 star variables at one vertex, so rank <= n and the bound is at best exp(-O(n)). Several stars with disjoint leaf sets multiply but the total number of free variables stays O(n). Stars with overlapping leaf sets create 4-cycles x a x1 b in the free graph, and the 4-clique {x, x1, a, b} then contributes a degree-4 monomial in free variables, so the conditioned polynomial is no longer cubic and the partial van der Corput step no longer yields a quadratic. The free graph must have every 4 vertices spanning at most 3 of its edges (equivalently: no triangle sharing a vertex with another edge, and no 4-cycle), e.g. girth >= 5, which allows about n^(3/2) edges (C1421).

## F283 (round 1536): C4-free free graphs cap the 4-clique exponent at 3/2
In K4-PLANE (R579) the conditioned polynomial is cubic only because the free graph spans at most 3 edges on any 4 vertices; for a bipartite free graph this means C4-free, so it has O(n^(3/2)) edges (Kovari-Sos-Turan), and the number of free variables bounds the rank. Hence the conditioning route gives at most exp(-c n^(3/2)) for the 4-clique parity; exponent 2 (C1420) requires a free set with quartic terms in the conditioned polynomial.

## F284 (round 1537): cubic conditioning for s-clique parity with s >= 5
Making the conditioned polynomial cubic requires a free graph in which every s vertices span at most 3 free edges. For s >= 8 this forbids a free matching of size 4, so the free graph has O(1) edges outside a bounded vertex cover, and the rank (hence the rate) is O(n). Cubic conditioning therefore does not generalize; R580 instead accepts degree s - 1 in the free variables (a star) and pays 2^(s-3) in the exponent.

## F285 (round 1538): limits of depth-reducing conditioning for general polynomials
After conditioning on all variables outside a free set Y, the van der Corput depth is D - 2 with D = max over surviving monomials m of |m cap Y|, and the rank of the final matrix is at most |Y| <= N, so the method needs 2^(D - 2) <= N, i.e. D <= log2 N + 2. For the clique family the star gives D = s - 1 against d = C(s, 2) because every monomial meets a star in at most s - 1 variables while the links of monomials are again monomials of the family (hereditary structure). A general polynomial of degree d has no such structure: if every free set Y with |Y| >= N^(Omega(1)) meets some surviving monomial in about d |Y|/N or more variables, as happens for random families of degree-d monomials, then D cannot be reduced below about d N^(-o(1)), and degree n^(c delta) stays out of reach. Conditioning therefore helps exactly for families whose monomials meet large free sets in few variables, which C1373 does not assume.

## F286 (round 1539): symmetrization over vertex permutations does not reduce C1373 to subgraph-count parities
Both the null and the planted measures are invariant under vertex permutations pi, so adv(P) = adv(P o pi) and, for f = (-1)^P, adv(P) = |E_planted Sym f - E_null Sym f|/2 with Sym f = E_pi f o pi. But Sym f is a real-valued graph invariant of unbounded real degree: (-1)^P has real degree up to N even when P has F2-degree d (for example (-1)^(x_1 + ... + x_N)), so Sym f is an arbitrary bounded symmetric function and carries no low-degree structure; its advantage is bounded only by the total variation distance. Over F2 the orbit sum of P is a subgraph-count parity combination, but adv is not F2-linear, so adv(sum of P o pi) has no relation to adv(P). The useful reduction would need a low-degree real structure (as in the low-degree method over the reals), which the F2 setting of C1373 does not provide.

## F287 (round 1540): clean matrix-multiplication witnesses do not characterize small bias
A clean MM witness of size w uses 3w^2 coordinates and needs all w^3 triples {(x,y),(y,z),(x,z)} to be monomials while no other (row, column, direction) triple is. In a random cubic with M monomials on N coordinates (each triple present independently with probability rho = M/C(N,3)), the expected number of witnesses of size w is at most N^(3 w^2) rho^(w^3) (1 - rho)^(w^6 - w^3). For sparse cubics (M = O(N), rho = O(N^(-2))) this is N^(3w^2 - 2w^3 + O(1)) -> 0 for w >= 2; for dense cubics (rho constant, say 1/2) it is at most N^(3w^2) 2^(-w^6) -> 0 once w^6 > 3 w^2 log2 N, i.e. w > (3 log2 N)^(1/4). Yet random cubics have exponentially small bias (R567: support rank linear; CUBIC-BIAS). So small bias cannot be certified by MM witnesses alone; sparse cubics are certified by identity blocks (matchings, MULTI-STAR) and dense random ones by invertible blocks of M_h chosen depending on h (support rank), not by a fixed local configuration.

## F288 (round 1541): worst-case rank deletion in the planted half
Deleting the coordinates of E(K) from (S, h) changes M_h by removing C(k,2) rows and columns and subtracting the slices C_g of the deleted directions g in h cap E(K); each slice has rank up to 2 d_g. The resulting factor E_K 2^(L_K/2), L_K = sum over E(K) of (2 + 2 d_g), is 2^38 to 2^138 in the tested cases (n <= 24, k <= 4) although the true planted/null ratio is at most 1.9. Any proof of the planted half through a worst-case rank-loss bound therefore needs the null functional below 2^(-Theta(k^2 d_max)), which fails in the middle regime (cubics whose null rank is of order k^2 d_max); the loss must be averaged over K and h (C1427).

- Round 1542: no new failed approach.

- Round 1543: no new failed approach. Note: SPLIT-PIVOT loses a large constant at small n (Psi = 0.29-0.82 against sparse functional 2e-5 to 0.31 for n <= 24) because MIXED-PIVOT keeps only a q1^2 = 0.025 fraction of the rank; its advantage is structural (dense rows and columns), not numerical.

- Round 1544: no new failed approach (summary round).

## F289 (round 1545): the full-coordinate U^3 inverse does not directly apply to the SPLIT-PIVOT functional
SPLIT-PIVOT needs the directions (in S1) and the rows and columns (in T = complement of S1) to be disjoint, because MIXED-PIVOT is applied to a matrix that must be independent of the random row set. After BIAS-COMPARE the relevant uniform quantity is E_(u in F2^(S1), x, y in F2^T) (-1)^(T_P(u, x, y)), a partial U^3 norm along three different subgroups, not ||(-1)^P||_(U^3). The F2 U^3 inverse theorem is stated for the full group; Kaufman-Lovett applied to the polarized cubic Q_(S1,T) gives bounded r3 for Q_(S1,T) only, and Q_(S1,T) sees only the monomials with one coordinate in S1 and two in T (and only through the trilinear form, which in characteristic 2 does not determine P). The missing step is a transfer from the polarized random restriction back to P (C1430).

## F290 (round 1546): union arguments for the null half of C1417
r3 is monotone under restriction (setting coordinates to 0 restricts each G_i), so r3(P_S) <= r3(P); the converse direction would follow if r3(P_(S1 cup ... cup Sm)) were bounded by a function of the r3(P_(Si)), since unions of m independent q-random sets have density 1 - (1 - q)^m. It is not: the monomials of P meeting three different S_i appear in no P_(Si), and inclusion-exclusion over pairs and triples of parts needs bounds for restrictions to sets of density 2q and 3q, about which the hypothesis (stated at density q) says nothing. Decoupling the vdC step to avoid the partition of SPLIT-PIVOT (round plan item 1) also leads back to r3 of a random restriction, so the null half of C1417 is the irreducible statement. No counterexample was found: for sums of R products x_i Q_i the restricted bias decays like 0.88^R (R589).

## F291 (round 1547): regularity-type witnesses for the null half of C1417
The natural general witness for r3(P) > R is that P is non-constant in its cubic part on every common zero set of R quadratics; its survival under restriction is not controlled, because the zero sets of the restricted quadratics are not restrictions of zero sets of quadratics of P (restriction does not commute with taking varieties), and regularity lemmas for polynomial factors over F2 (Green-Tao, Bhowmick-Lovett type) produce factors whose complexity depends on the regularity parameter in a tower-type way, which is incompatible with tracking a q-random restriction. PIVOT-SUM (R590) avoids this by a bias computation that uses only Dickson and Fourier; for general cubics the monomials with two or three coordinates in the pivot set prevent the same computation (C1431).

## F292 (round 1548): the rank-independence hypothesis of PIVOT-SUM fails for sparse cubics
For P = sum_(i <= m) x_i y_i z_i (disjoint monomials, r3 of order m) every slice C_(x_i) has rank 2 and a combination of w slices has rank 2w, so the minimum rank over nonzero combinations is 2 and PIVOT-SUM gives only r3 >= 0. The loss comes from bounding P_y(lambda(y) in W) by the worst combination; the correct quantity is the average E_(c in V) 2^(-rank M_c/2) over the subspace V of combinations dual to W, which for disjoint monomials and a coordinate subspace V of dimension t equals (3/4)^t. C1431 (worst-case rank independence) is therefore replaced by the averaged condition C1432.

- Round 1549: no new failed approach. Note: for random cubics of degree d per coordinate, almost every pivot of a random A of density alpha is discarded into B unless alpha is of order 1/d (|A2| was 1.3-2.0 at alpha = 0.15-0.25, N = 40-80); the pivot density must be tuned to the degree.

- Round 1550: no new failed approach. Note: a direct Kaufman-Lovett step on the pivot functional does not apply, because E_c 2^(-rank M_c/2) is not the bias of a single cubic (the optimal linear correction depends on c non-linearly); the polarized form sum c_a B_a(y, y1) gives only the stronger U^3-type average E_c 2^(-rank M_c).

## F293 (round 1551): maximal-rank iteration for bounded-rank alternating spaces over F2
The suggested proof of C1434 (take M0 of maximal rank, show every member vanishes on ker(M0) x ker(M0) up to bounded rank, iterate) uses, over large fields, M0 + t M for many scalars t and a Schur-complement expansion in t; over F2 only t in {0, 1} is available and the Schur condition rank(M0 + M) <= rank(M0) gives D = C^T (A + B)^(-1) C (when A + B is invertible), which does not force D = 0. Extending scalars to F_(2^e) does not help because bounded rank is not preserved under F_(2^e)-combinations. The tripartite form of R594 avoids the question entirely.
A second attempt in the same round also failed: the claim |bias Q_c| = 2^(-rank/2) for every diagonal-free quadratic form is false, e.g. Q = y1 y2 + y1 y3 + y2 y3 has alternating rank 2 with radical spanned by (1,1,1) and Q(1,1,1) = 1, so Q restricted to the radical is a nonzero linear form and bias(Q) = 0; hence bias(G(x,y) + G(x,y1)) = E_c (bias Q_c)^2 can be much smaller than E_c 2^(-rank M_c), and the doubling trick does not work.

## F294 (round 1552): exact gluing of rainbow parts
R594/R595 give bounded r3 for rainbow sub-cubics P_(chi, S) only for (chi, S) in an unknown set of probability about eps/2. To recover P by F2 inclusion-exclusion one needs a family of (chi_l, S_l) covering every monomial an odd number of times; each monomial is rainbow with probability 2/9 and its pivot survives with probability q, so for L choices from the good set the coverage of a given monomial is a sum of L dependent indicators whose parity is not controlled, and no fixed family can be guaranteed inside the good set. Summing the bounded-r3 pieces therefore yields only P0 = (a random-looking sub-cubic of P) with r3(P0) <= L c, i.e. P agrees with a bounded-r3 cubic on a random part of its monomials, which is not the needed structure. The missing input is C1436 (high r3 is inherited by random sub-cubics), the same kind of statement as the null half of C1417.

- Round 1553: no new failed approach. Note: the hoped-for standard averaging identity relating E_S ||f_S||_(U^3) to ||f||_(U^3) does not exist in the needed direction: restriction removes monomials, so restricted norms can be much larger than the full norm for individual S (e.g. all monomials avoiding S); only an averaged statement (C1437) can hold.

- Round 1554: no new failed approach (summary round).

## F295 (round 1555): the pair-overlap parameter D is not needed, and dense cubics are out of reach of 3-separated pivots
The planned proof used both a coordinate degree bound d and a pair overlap bound D; the final argument (R598) needs only the primal maximum degree Delta, because pivots at distance >= 3 have slices with disjoint vertex supports, which makes the combination matrices block diagonal. For dense cubics Delta is of order n (triangle parity) or N (random dense cubics), the 3-separated family has size O(N/Delta^2), which is O(1) both for triangle parity (Delta = 2(n - 2), N/Delta^2 about 1/8) and for random dense cubics, so the method gives nothing there; also the planted loss C(k,2)(1 + Delta^2) exceeds t once Delta >= n^(1/2 - delta). Dense cubics need block structure inside a single neighbourhood (as in TRI-QUAD) rather than separation.

## F296 (round 1556): private pivots for very dense cubics
PRIVATE-PIVOT needs t of order w/Delta to exceed C(k,2); for cubics in which a coordinate lies in a constant fraction of all monomials (Delta of order N, e.g. random dense cubics or the 3-star and 3-matching subgraph counts) t is O(1), and no choice of pivot density helps: a random pivot set of density alpha has a good pivot only if the 3 Delta neighbours of its witness avoid the other pivots, probability (1 - alpha)^(3 Delta), and alpha w (1 - alpha)^(3 Delta) <= w/(3 e Delta) = O(1). Very dense cubics need the global support-rank or sparse-coupling arguments (CUBIC-BIAS, SPARSE-VDC, TRI-QUAD style block structure), not local privacy.

## F297 (round 1557): induced matchings for random dense cubics, and direct induced structures for 3K_2
For the 3-matching count every set F of free edges with many edges contains many triples of pairwise disjoint edges, so no large induced sparse structure exists inside F; the pattern had to be handled through the identity #3K2 = E1 E2 + E1 #P3 + #P4 (mod 2). For a random dense cubic (each triple of coordinates a monomial with probability 1/2), an induced matching of size t requires about 9 t^2/2 further triples inside the union to be absent, probability 2^(-9t^2/2) per candidate against at most N^(3t) candidates, so t = O(log N): INDUCED-MATCHING gives only a polynomially small bias there, and random dense cubics still rely on CUBIC-BIAS / SPARSE-VDC type support-rank bounds.

## F298 (round 1558): RANDOM-DENSE does not extend to fixed dense cubics
The proof of R601 uses the randomness of the coefficients to make the entries of M_h independent; for a fixed dense cubic the entries are deterministic functions of h and no averaging over P is available. Replacing it by an average over h alone gives back the support-rank functional (C1418/C1437), i.e. the inheritance core. So RANDOM-DENSE settles almost every dense cubic but no specific one; the exceptional set is exponentially small but not described.

## F299 (round 1559): candidate exceptional cubics that are not exceptional
(i) Join constructions P = L(x) Q(y) (+ lower degree): r3 <= 2, handled by LOW-R3. Perturbations P = L Q + R with R sparse: DECOMP removes L Q at a factor 2 and R falls under PRIVATE-PIVOT or INDUCED-MATCHING. (ii) The convolution cubic sum x_i y_j z_(i+j) over F2^r: dense (primal degree of order N) and of high slice rank, but with induced matchings of size (2^r)^0.646 from tensor powers of a size-6 tricoloured sum-free set in F2^4 (R602). (iii) The projective STS: induced matchings found by greedy search grow like the convolution case (1, 2, 2, 6, 7, 12 for m = 3..8), and its bias is bounded by R572 in any case. None of these is exceptional in the sense of C1438.

## F300 (round 1560): C1439 (high r3 forces polynomially large induced matchings) is false
Let P be uniformly random (each of the C(N,3) monomials present with probability 1/2). (i) nu_ind: an induced matching of size t is a 3t-set S and t disjoint triples in S such that the other C(3t,3) - t triples of S are absent; P(nu_ind >= t) <= N^(3t) 2^(-C(3t,3)) -> 0 once (3t-1)(3t-2) > 6 log2 N, so nu_ind <= sqrt((2/3) log2 N) + 1 whp. (ii) Rank: for h != 0 pick a in supp(h); the principal submatrix of the slice B_h on [N] minus {a} has entries P_abc + (terms independent of P_abc), so it is a uniform random alternating matrix of order N - 1, and E 2^(-rank B_h) = O(2^(-(N-1))); hence E_P bias(trilinear) = O(2^(-N)) and by Markov arank(P) >= N/2 with probability 1 - O(2^(-N/2)). Exact data (experiments/s41/r1560_adversarial.py): random cubics at N = 9 and 11 have arank 6.06-6.33 and 8.16-8.27 with nu_ind = 1; hill climbing under the constraint nu_ind <= 1 reaches arank 5.59, 6.57, 7.42, 8.34 at N = 8..11; e3 and K_(n,n,n) have nu_ind = 1 and arank < 3 (e3 = e1 e2, rank 1 product). Lesson: induced matchings measure sparse, combinatorial randomness; dense random cubics are high rank for a different reason and must go through rank arguments (SPARSE-VDC + RANDOM-RANK, R601). Duplication constructions (L(x) Q(y) stars, blow-ups C(L1, ..., Lt)) have low r3 and are not counterexamples.

## F301 (round 1561): private pairs alone do not cover random cubics
In a uniformly random cubic, a witness g is private for a set U of 2s vertices only if the C(2s,2) - 1 triples g x y (x, y in U, other than its own pair) are all absent, probability 2^(-(C(2s,2) - 1)); a first-moment count as in F300 gives s = O(sqrt(log N)) private pairs whp. So PRIVATE-PAIR-RANK has the same blind spot as INDUCED-MATCHING, and random-like cubics need the rank-metric branch (RANK-SPAN), where the witness links are allowed to overlap fully but must span a space of high minimum rank. The small-case joint distribution (N = 9, q = 1/2, 12 random cubics) shows the expected complementarity only weakly: E_S V decreases from 0.70-0.90 at density 0.05 to 0.53-0.55 at density 0.5 while nu_ind is 1 or 2 throughout; N = 9 is far too small for either branch to be quantitatively decisive.

## F302 (round 1562): private pairs give only O(n) for the 4-clique parity
With free cross edges L x R and degree-4 SPARSE-VDC, an entry M[ac, bd] has the witness bits h(ad), h(bc). The witness ad of a selected pair (ac, bd) also feeds every entry (ay, xd) with ay, xd in the selected set U (rectangle {a, x} x {y, d}). Privacy for all selected pairs therefore forces a or d (and, for the second witness, b or c) to lie in a single selected pair, so the number of private pairs is O(n), and PRIVATE-PAIR-RANK only reproduces the exp(-Omega(n)) bound of R578. Random deletion of conflicts (as in R603) does not help: with vertex degrees Delta in U there are about Delta^2 p^2 q/2 live conflicts per witness, so only Delta = O(1) survives. This is the same obstacle as F283 seen from the SPARSE-VDC side, and it is why exponent 2 needs a genuine rank statement (C1442) rather than a pivot count.

## F303 (round 1563): diagonal blocks cannot be stacked beyond O(m log m) in CYCLE-FLAT
R606 finds, for each pair (c, d), a submatrix G_L[A_(c,d), B_(c,d)] of F of rank of order m. Summing these ranks over a set J of pairs needs the off-diagonal blocks (rows of one pair, columns of another) to vanish or to be triangular. The entry between (a, c_j) and (b, d_k) is G_L[a,b] G_R[c_j, d_k] (U[a,d_k] V[b,c_j] + V[a,d_k] U[b,c_j]); making it vanish through G_R requires {(c_j, d_j)} to be an induced matching of the random bipartite graph G_R (size O(log m) whp for constant p), and making it vanish through U, V shrinks A and B by a constant factor per extra pair (again O(log m) pairs). So block stacking gives rank O(m log m) at best, far from m^2, and C1442 needs a global argument.

## F304 (round 1564): one random bit per block limits the matching pivot to exp(-c m)
In R607 each diagonal block of the iterated Schur complement has the form Y_j + u_j W_j with a single fresh bit u_j. The inequality rank Y + rank(Y + W) >= rank W only guarantees success with conditional probability 1/2, so E 2^(-rank F/2) <= (1/2 + o(1))^m = exp(-c m), no better than R578/R606. To reach exp(-c m^2) one must show that both choices of u_j give high rank except with probability exp(-c m) (C1443), using the randomness of Y_j itself (the B x C bits of U and the off-diagonal blocks entering the Schur complement), which the present argument conditions away.

## F305 (round 1565): C1443 as stated is false, and the B x C bits are not a renewable source
(i) For j = 1 there are no Schur corrections, and the block (a_1, d_1) equals D1 (U[a_1,d_1] V_BC^T + V[a_1,d_1] U_BC^T) D2. If a_1 d_1 is not in S (probability 1 - q) both U and V vanish there, Y_1 = 0 and W_1 = 0; if a_1 d_1 is in S and V[a_1,d_1] = 0, then Y_1 = 0. So min(rank Y_1, rank(Y_1 + W_1)) = 0 with probability >= 1 - q/2, a constant, contradicting C1443 (which asks exp(-c m)). Data: P(r_1 = 0) = 0.80-0.82 along the identity matching at m = 6, 8. (ii) Every block is a masked copy of one of three shared C x B matrices (V^T, U^T, (U + V)^T on the B x C edges); after j pivots the entries not yet inside any previous mask rectangle form a fraction about (1 - (pq)^2)^j, so fresh B x C randomness supports only O((pq)^(-2)) pivots. Repair: choose a live matching (R608) and draw the per-block randomness from the masks (C1444).

## F306 (round 1566): the window argument for TRACE-CUBIC loses a square root
R609 needs every nonzero functional gamma to be nonzero on at least about r/q of the coordinate images alpha^j, j < L, so that a q-random set of coordinates spans F_(2^r) except with probability 2^r (1 - q)^(L/r). The only general guarantee for powers of alpha is one nonzero value per window of length r, which forces L of order r^2/q and gives rank r = Theta(N^(1/2)) instead of Theta(N). Balance of m-sequences over full periods (2^(r-1) ones per period) needs windows of length 2^r - 1, which is worse. A linear-size version (L = O(r)) needs coordinate images forming a good linear code in the dual sense (every nonzero functional nonzero on a constant fraction of them), e.g. columns of a generator matrix of an asymptotically good binary code; this is C1445.

## F307 (round 1567): high analytic rank alone does not give robust rank-metric links
The CODE-CUBIC argument needs the link span to keep minimum rank >= c|U| after a q-random restriction. High analytic rank of P does not imply this. Example: P = T(x, y, z) + sum over i < m of x_i y_i z_i on disjoint fresh coordinates, with T a code cubic on r-dimensional images: arank grows with both parts, but the diagonal part contributes links of rank 2 (a single y_i z_i), so spans mixing diagonal coordinates contain elements of rank 2 on U. Such P are still handled (the diagonal part is an induced matching, branch I), which is exactly the three-way split; it shows that branch II must be stated for a sub-cubic (after removing a combinatorial part), not for P itself.

## F308 (round 1568): a union bound over row spaces cannot give C1442
Given everything except the A x D bits, F is affine in only m^2 random bits, so any single low-rank configuration has probability at least 2^(-m^2), and a union bound over candidate row spaces of dimension t costs about 2^(t m^2) (the number of t-dimensional subspaces of F2^(m^2)), far more than the 2^(-m^2) gained. Counting must therefore exploit structure (the row-block independence of R611, column-block disjointness) rather than enumerate row spaces; this is why the reduction goes through the dispersion statement C1447 instead.

## F309 (round 1569): sparse Lambda in the dual count have only 2^(-c m) individual bounds
In the dual count of R612, Lambda = e_a mu^T (one nonzero row) makes every condition p_bc^T Lambda q_bc = x_(a,c) G_L[a,b] [ac in S] (mu . q_bc) depend on the single bit x_(a,c) per column c, so P(all conditions hold) >= 2^(-m) (take x_(a,.) = 0). Hence no uniform per-Lambda bound 2^(-c m^2) exists, and the proof of C1448 must count: Lambda with s nonzero rows (or columns) number at most 2^(s m) times binomials, and should satisfy P <= 2^(-c s m), which balances only if the constant beats the entropy of the support; for s of order m the generic bound (1/2 + o(1))^(q m^2) is enough. The difficulty is the intermediate range and the dependence of conditions sharing x_(., c) or y_(., b).

## F310 (round 1570): the crude per-column bound phi <= (1 + pi)/2 only gives 2^(-c m) per Lambda
Bounding r_c below by 1[some v_bc != 0] gives phi_Lambda(y) <= (1 + pi)/2 with pi = P(all v_bc = 0), hence P(Lambda) <= 2^(-c m): the F309 rate, enough for sparse Lambda (which are few) but not for the 2^(|S_AD|) dense ones. The data of R613 show that for dense Lambda r_c is typically linear in m, so the proof of C1449 must use the growth of r_c (many b with independent y_(., b) and different masks G_L[., b]), not only its positivity.

## F311 (round 1571): the one-column span is not a rank-metric code
The natural strengthening of C1450, that every nonzero w gives rank((sum w_d E_d)[R, C1]) >= 2 gamma m, is false: a single d whose row kappa_d of K vanishes on C1 (probability (1 - q/2)^(|C1|), not exponentially small in m^2), or whose column lambda_d vanishes on R, gives rank 0. Monte Carlo (m = 6..10) finds min-rank 0 or 1 in almost every instance. Only the density version (few low-rank w) can hold, and HYPERCUBE is exactly the tool that uses density instead of minimum distance.

## F312 (round 1572): deleting only the fixed entries in the planted CYCLE-FLAT matrix is not enough
A tempting planted reduction keeps all rows and columns and deletes only the entries that involve a fixed edge. This does not give a submatrix: entries in rows (a,c) with a in K but c, b, d outside K involve G_L[a,b] and U[a,d], which are unaffected, while other entries of the same row involve G_L[a,b] with b in K (forced to 1), so the row is a mixture of planted and null entries and its distribution is not the null one. Deleting whole rows and columns meeting K (R615 (ii)) loses only O(k m) of the m^2 rows and columns and keeps an exactly null submatrix, which is the right move.

## F313 (round 1573): HYPERCUBE is lossy at small p
HYPERCUBE bounds P_u(B) by |L| max(p, 1-p)^m; for p = e^-2 this requires the uniform density of low-rank combinations to be at most 2^(-0.791 m) 2^(-gamma m), essentially that almost no combination is low-rank. Monte Carlo at m <= 40 (R616) gives densities 0-0.08 at m = 40 against the requirement 3e-10, while the directly relevant probability for p-biased u is 0.04-0.31 and decreasing. The loss comes from replacing a p-biased probability by a counting bound over the uniform cube. For the planted parameters one should bound P_u(rank N_u < t) directly: u has about p m ones, so N_u is a sum of about p m masked rank-one matrices G_L o (lambda_d kappa_d^T), each a random submatrix of G_L of size about (m/2) x (q m/2), and the rank should be of order min(p m, q^2 p m)... at least linear in m, with failure exp(-c p m) from the binomial number of selected terms.

## F314 (round 1574): p-biased sequential pivoting does not prove C1451
In N_u = sum_d u_d E_d the bit u_d multiplies a whole block E_d = G_L o (lambda_d kappa_d^T), which is nonzero on a large set of rows and columns. In a pivoting argument along selected d, the current pivot entry of step i receives Schur corrections from earlier pivot rows and columns, which already contain u_(d_i) through the support of E_(d_i); so the pivot entry is not a fresh bit and the DIAG-PIVOT mechanism (R614) does not apply. The alternative inequality rank(X) + rank(X + E_d) >= rank(E_d) gives success probability only min(p, 1-p) per index and no exponential concentration. A proof of C1451 needs either the randomness of G_L inside E_d (fresh rows and columns of G_L for each selected d, as the additive growth in R617 suggests) or a second-moment bound on the kernel of N_u.

## F315 (round 1575): Markov over the outer variables gives only exp(-c m) concentration for the pattern statement
For a fixed u, the rows of Lambda are independent and each gives a heavy row of Q_u[R, C1] with constant probability, so P_(Lambda, y)(u bad) <= exp(-c m). But C1452 needs the bad set of u to have measure <= 2^(-gamma m) for all Lambda outside 2^((1-c)|S_AD|) exceptions and all y outside probability 2^(-gamma m^2); Markov from E_(Lambda, y) P_u(bad) <= exp(-c m) only gives exceptional sets of relative size exp(-c m), not exp(-c m^2). The fix must use that badness of u is a coarse event (few heavy rows) determined by O(m) linear-algebraic data of (Lambda, K), e.g. by bounding the number of u that are bad simultaneously through a rank or code-distance property of K restricted to C1, which holds with probability 1 - exp(-c m^2) because K has m^2 independent entries.

## F316 (round 1576): the light-subspace count of R619 fails for p < 1 - 2^(-1/2)
In R619 a code {v K_(u1)[., C1]} with light fraction > 2^(-c1 m) yields D >= |u1| - c1 m independent light coefficient vectors; the union over ordered echelon tuples costs up to 2^(|u1| D), and each light vector has conditional probability <= 2^(-delta |C1|) with delta < log2(1/(1-p)). Since |u1| is about p m and |C1| about 2 p m, the count closes only if 2 log2(1/(1-p)) > 1, i.e. p > 0.2929. At the planted value p = e^-2, 2 log2(1/(1-p)) = 0.42 < 1, so the argument says nothing; the Monte Carlo light-row fractions at p = e^-2 (0.33-0.67 at m = 60, 0-0.16 at m = 120) suggest that the statement is still true for larger m, so the loss is in the union bound, not in the truth of C1452.

## F317 (round 1577): why the echelon count of R619 lost and the bilinear count does not
R619 bounded the light fraction of the code {v K} for a fixed K by a union over echelon tuples of coefficient vectors v, paying |u| bits per vector and gaining only one fresh row of K per vector, which balances only for p > 0.293 (F316). The light-row event in C1452 involves two independent random matrices (the rows of Lambda o S and the columns of K); conditioning on the first and using the independence of the columns of the second gains (1 - p)^(rank) per column, i.e. a factor exponential in m for each of the Theta(m) columns, while the union over row subsets costs only 2^m. The lesson: when an event is bilinear in two independent random matrices, reveal one of them completely and use the rank of it against the independent columns of the other, rather than counting coefficient vectors.

## F318 (round 1578): the CYCLE-FLAT chain does not transfer verbatim to s = 5
In FIVE-FLAT the block coefficients are no longer single bits U[a,d] but symmetric sums Perm(ad, ag, bc, bg) of products of four direction bits summed over an apex g. The EXP-MOMENT step of R612 used that F is affine in independent block bits u_ad with fixed blocks; here F5 is multilinear of degree 4 in the direction bits, and a bit h_i(ad) multiplies different apex terms in different entries. A direct transfer would need either conditioning on h2, h3, h4 (then F5 is affine in h1 with blocks that are sums over apices) or a different flattening that isolates one free index per block; the conditioning route looks promising (with h2, h3, h4 fixed, the coefficient of h1(ad) in entry (ac, bd) is a sum over g of h-products on ag, bc, bg plus the x-terms, playing the role of W_ad).

## F319 (round 1579): row-block independence fails for the 5-clique flattening
In CYCLE-FLAT the bit U[a,d] lived in block (a,d) only, so row blocks were independent given the other variables (R611) and the dual count factorized over columns (R613). In F5 the h1-bit of ad also enters, through the apex g = d, every entry of row block a with column blocks d2 != d, and, through the apex x = a, every entry of column block d with row blocks a2 != a (R622 (ii)); at m = 4 more than half of the support of W_ad lies outside block (a,d). Hence row blocks of F5 share bits and neither R611 nor the column factorization of R613 transfers; an adapted factorization must handle the cross support (C1456).

## F320 (round 1580): the apex leakage of the 5-clique flattening cannot be designed away
Computation (experiments/s41/r1580_design.py): for free cross-edge classes between left parts A, B and right parts C, D, E, the 5-set types (|T cap A|, ..., |T cap E|) attaining the maximal number of free edges were listed for four designs: all cross edges free (54 types attain degree 6), ad and bc fixed (17 types, degree 6, dominated by sets meeting only A, B, E or A, C, E), ad, bc, ae fixed (33 types), and no E edges free (24 types). In every design the top degree is 6 = floor(25/4) and is attained by all K_(2,3) / K_(3,2) configurations of the free bipartite graph, so the top-degree part is always a sum over apex vertices on the larger side, and fixing edge classes only moves the top-degree part to other part-types (it never isolates a single 4-cycle-plus-apex type with a private apex part). The cross support of R622 is therefore intrinsic, and the s = 5 case needs a dual count that tolerates it (C1457) rather than a cleverer free set.

## F321 (round 1581): analytic rank is not inherited at rate q in general
A tempting form of C1458 is arank_S(T) >= c q arank(T) for every cubic. It fails for diagonal-type cubics sum_i x_i y_i z_i: arank is linear in the number of terms m, but a term survives the restriction only if all three coordinates lie in S, so arank_S is about q^3 m and, more importantly, the restricted analytic rank of a sum of m disjoint terms equals the number of surviving terms, which has lower tail exp(-c q^3 m) only, not exp(-c m^2). For sparse (induced-matching-like) parts the right rate is q^3 and the tail is single-exponential; this is the same phenomenon as INDUCED-MATCHING (R600), and it is why C1458 must be stated after removing the combinatorial part (branch I), in line with the three-way split.

## F322 (round 1582): the tail form of analytic-rank inheritance is false, the expectation form is what is needed
For the diagonal cubic sum_(i<m) x_i y_i z_i the restricted analytic rank equals a1 times the number of surviving monomials, Bin(m, q^3), so P(arank_S < (1/2) q^3 a1 m) = exp(-c q^3 m) only: a statement of the form "arank_S >= c arank except with probability exp(-c arank^2)" is false. For the cubic case of C1373 only E_S 2^(-arank_S) matters (R623 (i)), and in expectation the diagonal cubic has the linear rate arank^(q) >= 0.61 q^3 arank (R624 (i)). Hence C1458 is stated in expectation form.

## F323 (round 1583): monotonicity of analytic rank under restriction does not give C1458
Analytic rank can only decrease under restriction (arank_S(T) <= arank(T)), and f(S) = 2^(-arank_S(T)) is therefore at least 2^(-arank(T)); this is the wrong direction for C1458, which needs E_S f(S) <= f(full)^c. Coordinate-by-coordinate revealing faces the same issue: adding a coordinate v to S multiplies f by a factor in [2^(-3), 1] (the new coordinate adds one slice and two directions), but the factor can be 1 for many v (coordinates on which T restricted to S has no new rank), and controlling how often this happens is the whole content of C1458. A tensorization argument (C1459 with disjoint monomials extremal) would need a convexity property of S -> log f(S) that is not established.

## F324 (round 1584): the matching lower bound of R626 is too weak for q close to 1
R626 bounds 1 - E 4^(-rank A[X_S, Y_S]) below by (3/4) P(some entry of a rho-matching survives). For q close to 1 the true value tends to 1 - 4^(-rho) while the bound tends to 3/4, so for large rho the inequality g(rho)/arank >= kappa(q) fails (ratio 0.97 at q = 0.75, rho = 2; 0.51 at q = 1 as rho -> infinity), although C1459 is trivially true at q = 1. A sharper bound needs the distribution of rank A[X_S, Y_S], e.g. rank >= (number of surviving matching rows and columns) - rho type estimates, which are weak for small q but correct as q -> 1; combining the two regimes is routine but was not done.

## F325 (round 1585): points in the s = 4 chain that the registry stated too loosely
Writing proofs/S4_CHAIN_CLAUDE.md showed three places where earlier entries were loose, though not wrong: (i) R619 stated the triple union over |u| <= (1+eps) p m without saying that |u| >= eps1 m with eps1 < p is also required (for t1 = Theta(m) in BILINEAR-LIGHT) and that the light threshold c0 m must be converted to c s with s = |C1|; (ii) R618 used Markov over G_L, and the resulting bound must be combined with the outer probability P(Y > 2^(-t)) before raising to the power m, not after; (iii) R620 needs c < tau/2 so that at least half the columns are light-preimage columns. The document fixes the order of constants (tau, then c0, then eps1, eps, then gamma). No step had to be changed in substance.

## F326 (round 1586): the pivot argument does not extend from bilinear to trilinear forms
For a matrix A of rank r and x with iid Bernoulli(alpha) coordinates, P(x^T A = 0) <= (1 - alpha)^r by fixing the coordinates outside r pivot positions. For a trilinear form, the analogous event in C1460 (biased x1, y1 with T(x1, y1, .) vanishing on their supports) splits as E_x1 P_y1(y1 in ker of the slice T(x1, ., .) restricted ...), and the pivot argument for y1 gives (1 - alpha)^(rank T(x1, ., .)); but then one needs E over biased x1 of (1 - alpha)^(rank T(x1, ., .)), where the set {x1 : rank T(x1, ., .) < t} is a determinantal variety, not a subspace, so the biased measure of it cannot be bounded by the pivot argument. Uniform analytic rank controls the uniform measure of these sets; transferring to the biased measure is the core of C1458.

## F327 (round 1587): the in-block bits of the 5-clique flattening are the wrong bits
F319/F320 tried to make the bits h1(ad) with block (a,d) inside the flattening block-local and showed that this is impossible because of apex leakage. The fix of R629 is to use instead the bits whose block lies outside the chosen submatrix (rows from A1, columns from D1, bits from A1 x D2): their only appearance is the leakage itself, which is row-local. The lesson: when coefficients leak, choose the random bits so that the leakage is the whole contribution and is confined to one side; the in-block bits are then simply conditioned and harmless.

## F328 (round 1588): independent rows of Q_w give only exp(-c m) unless each row is light with probability exp(-c m)
For a fixed w, the rows of Q_w are independent given the shared variables, so P(fewer than c m heavy rows) <= 2^m pi^(m - c m) with pi the largest probability that a row is light. A constant pi gives only exp(-c m), which is not enough for the union over w hidden in HYPERCUBE (which needs the density of bad w to be 2^(-gamma m) with exceptional outer probability exp(-c m^2)). One needs pi <= 2^(-c m): each row is uniform on the span of 2|B| masked random vectors, so pi is the light fraction of that random code, and the code must be shown to be good (few light words) except with probability exp(-c m^2) over the shared vectors h_j(b, D2); this is the step where BILINEAR-LIGHT (R620) has to be adapted.

## F329 (round 1589): what is not yet written in the s = 5 proof
R629-R631 were developed for the flattening F5 without the S-masks of SPARSE-VDC (h1, ..., h4 are uniform subsets of a q-random set S of free edges, and the rows and columns of the submatrix must lie in S). Every step of R631 is a statement about masked random matrices (Chernoff bounds for sizes, RANDOM-RANK and MASKED-RANDOM-RANK for ranks), and the S-masks are additional independent Bernoulli(q) thinnings of the relevant edge sets, so the argument should go through with smaller constants; but this bookkeeping has not been written, nor the planted version (deletion of rows and columns meeting the planted clique, as in R615). Until then C1420 for s = 5 is claimed in the null model modulo F329.

## F330 (round 1590): where the S-masks change the s = 5 argument
Writing the masked proof showed one place where the masks change an argument rather than only the constants: in Step (2) of R631 the coefficients y[b, d2] multiply the column mask [b d2 in S], so the combination sum_(d2 in U) y1[b,d2] delta_(d2) has biased (Bernoulli(q/2)) instead of uniform coefficients, and "uniform on a span" is replaced by the pivot bound P(z = v) <= (1 - q/2)^(rank delta[U]). The light threshold c_h must then satisfy H(c_h) < c eps log2(1/(1 - q/2))/2, a much smaller constant at the planted q = 2 e^-2. No step fails.

## F331 (round 1591): the s = 5 off-block trick does not make s = 6 row-local
For s = 6 the entry (a2 c, b d2) sums over apex pairs (x, g) with x in L and g in R, and the remaining edges are (a2 d2, a2 g, b c, b g, x c, x d2, x g). The bit h1(ad) with a in A1, d in D2 appears as a2 g (row block a, apex g = d) as in R629, but also as x g with x = a and g = d in every row a2 != a with G_L[a2, a] G_L[b, a] = 1. So its coefficient matrix is supported in row block a plus the rows adjacent to a in G_L, and row factorization fails. Any edge class meets the second apex position in the same way, so a different factorization (over apices, or block-triangular in an order of the rows) is needed for s >= 6.

## F332 (round 1592): apex-pair bits give global dual conditions for s = 6
In R612 (s = 4) the condition for the bit U[a,d] involved only x_a and y_d, which allowed the column factorization; in R629 (s = 5) the off-block bit h1(ad) involved only x_a. For s = 6 the clean bits are on the apex part A2 x E (R634), and the condition for h1(x0 g0) is sum over all (a,c), (b,d) of x_(ac) y_(bd) times masks depending on x0 and g0 times a cofactor depending on the h-bits of six edges; it couples all rows and columns. The masks G_L[a,x0] G_R[c,g0] and G_L[b,x0] G_R[d,g0] are independent random sets for different apex pairs, which heuristically makes the m^2 conditions behave like independent linear constraints, but a proof needs a new factorization (C1464).

- Round 1593: no new failed approach (the round produced a computation and the write-up).

- Round 1594: no new failed approach (the factorization over x-apices is exact; the remaining difficulty is moved to C1465).

- Round 1595: F333. Small-m simulation of the apex tensor with the true cofactor and S-masks (q = 1/2) gives arank about 0 to 0.1 m at m <= 10: a nonzero cofactor needs all six rows h(e) in S and independent (probability about 0.29 q^6), so the tensor is too sparse at these sizes. Not a refutation: with q = 1 the same code gives arank/m = 0.75 at m = 10; tests of C1465/C1466 with S-masks need m of order 2^6/q^6 or a direct analysis.

- Round 1596: the first idea, Chernoff over good columns g with constant failure probability, gives only exp(-c m); the column process needs each column to have small-ball probability exp(-c m), which is why C1467 asks for an exponential tail per g.

- Round 1597: applying RANK-CODE SELECTION a second time in delta for each fixed Delta gives a per-Delta tail exp(-c m) that cannot pay for the union over 2^m sets Delta; the code property in C1468 must therefore be obtained mostly from the shared family F (recorded in OPEN_PROBLEMS).

- Round 1598: a row-block process with a constant per-block small-ball bound gives a tail 2^(-(1+c) m) per Delta, which pays the union over Delta but leaves the shared family bad with probability only exp(-c m), too weak for R639; R641 therefore asks for an exp(-c m) per-block bound (C1469), which yields exp(-c m^2).

- Round 1599: the naive code property for all Delta in C fails when Delta consists of indices c with h(x0c)|S5 = 0 (the cofactor vanishes) or of a single type shared with Delta1 (two equal rows in the determinant); both are removed by restricting to C1, D1 and by the TYPE lemma, at the cost of beta > 2/31.

- Round 1600: F334. In R642 beta = 0.07 was chosen relative to |D1|, but in step (d) the sets Delta1 lie in D1 and delta (about |D1|/2 elements) and are measured relative to that set; the type argument then needs beta >= 0.15. With beta = 0.15 both selection steps remain exponentially small (H(0.15) = 0.61 < 0.85), so the theorem is unaffected; the constant is corrected in proofs/S6_CHAIN_CLAUDE.md Section 9.

- Round 1601: DELETION alone (arank_S >= arank - 3 |S^c|) gives C1458 only for arank(T) > 3 (1 - q) N (1 + eps); it fails for low-rank forms where the rank sits on few coordinates (diagonal cubics), which is why C1471 is still open.

- Round 1602: no new failed approach; the earlier constraint beta_y >= 0.15 (F334) is superseded by the two-types choice of R645 (3).

- Round 1603: no new failed approach; the S1 = S - E(K) restriction used for s = 4, 5 is unnecessary for the top-degree argument (R646).

- Round 1604: F335. Direct extension of APEX-FACTOR (R636) to s = 7 fails: in 3 of 12 random instances (L = {a, b, x0, x1}, R = {c, d, g0, g1}) the h1(x0 g0) coefficient of the z_ac z_bd entry of D_h1..D_h10 P changes when the graph bit G_L[a,x1] of the second L-apex is toggled (experiments/s41/r1604_seven.py), so the apex conditions are not independent across x-apices.

- Round 1605: F336. Decoupling the s = 7 x-apices by restricting the apex bits to an independent set I of G_L[A2] (which kills every (4,3)-completion through two apices of I) is valid, but |I| = O(log m) in G(m,p), so the product gives only exp(-c m log m); the same coupling occurs on the g-side through (3,4)-completions {c, d, g0, g1} with G_R[g0,g1], where restricting columns to an independent set of G_R[E] leaves O(log m) columns and destroys the column process of R639.

- Round 1606: no new failed approach.

- Round 1607: the C1459 constant kappa(q) (disjoint monomials of a symmetric cubic) is not the right reference for general trilinear forms: in this normalization a single trilinear monomial gives 0.699 at q = 0.9 and a sparse 6-term form gives 0.620, so the trilinear version of C1459 needs its own extremal family.

- Round 1608: no new failed approach.

- Round 1609: no new failed approach.

- Round 1610: F337. R650 step (v) and R651 step 5 claimed that, conditionally on the p2-apex rows beta, the rows p1 of the pattern {mu_l != 0} are dense except exp(-c m) independently across p1; the density of a row depends on beta, which all rows share, so the rows are not independent and a union over 2^(O(m)) choices cannot be paid. Repaired by a column process over p2 (R652 (i)). F338. The shared apex-apex rows eta were assumed typical, but their atypicality costs only exp(-c m) if measured by diagonal tuples; repaired by Janson on the random graph of good eta-edges (R652 (ii)).

- Round 1611: submodular concentration (self-bounding functions) cannot give C1458: S -> a(S) is neither submodular nor supermodular for random forms (20 of 20), and a single monomial is supermodular with E a(S_q) = q^3 a, below the linear bound a submodular function would satisfy.

- Round 1612: no new failed approach; the small-m Monte Carlo of the column small ball for s = 6 is not monotone at m <= 5 (one instance per m, (i,l,k) not chosen by NONDEGENERACY) and is recorded only as data.

- Round 1613: no new failed approach.

- Round 1614: no new failed approach.

- Round 1615: no new failed approach; at q = 0.3 the masked s = 4 Monte Carlo is too sparse (entry density about q^4) to show the m^2 scaling at m <= 14, recorded as data only (as F333).

- Round 1616: F339. SGEN Section 6 (b) claimed |A1| >= beta m / d0; the pigeonhole over d0^2 pairs (l, k) gives beta m / d0^2 (constants only). F340. SGEN Section 11 applied Janson to edge goodness defined through probabilities over other rows of every tuple, which is not an intersection of independent edge events; replaced by marked edges (eta equal to a designated unit vector), see SGEN Section 13.3.

- Round 1617: the naive count (at most r coordinates with double drop and r more with single drop) is too weak at r = 2 (it gives 1.88 > 2 f(2) = 1.36); the repair is that a double drop forces the coordinate to be a common row and column coloop, which reduces the number of single drops.

- Round 1618: no new failed approach (13.6 was a misreading of the marking step as a conditioning).

- Round 1619: the coloop proof of R659 does not transfer to two slices as it stands: the deletion of a z-coordinate c leaves the other slice, so its loss is not a(S), and the losses at x/y-coordinates are averages over pencil members with different coloop sets; a combination argument over the pencil is needed.

- Round 1620: F341. Proving the z part (I2) of C1478 by FKG/Harris correlation fails: p(z) proportional to 2^(-rank M_z) does not satisfy the lattice condition p(z and w) p(z or w) >= p(z) p(w) (fails in 1711 of 3000 random three-slice instances; already rank(A+B+C) + rank A <= rank(A+B) + rank(A+C) fails for A = B = C = [1]), although (I2) itself held in every instance.

- Round 1621: F342. (I2) does not follow from the positive definiteness of the law of W: random mixtures of uniform laws on subspaces of F2^3 violate prod_g P(W_(-g) = 0) <= P(W = 0)^2 in 243 of 4000 cases, and random nonnegative-Fourier laws in 28 of 787 (worst ratio 1.14); any proof must use that the subspaces U_x depend linearly on x.

- Round 1622: F343. The sufficient condition of R663 (positive correlation, under the 1/|U_x|-tilted law of x, of the events that e_g lies in U_x) fails for bilinear families in 370 of 8500 random instances (worst ratio 1.068), while (I2) itself holds in all of them; the proof of (I2) must use the excess of |U_x| over 2^(number of unit vectors in U_x).

- Round 1623: F344. Proving (I2) via log-supermodularity of pi(A) = P(W_A = 0) and Han-type chaining fails: pi(A u B) pi(A n B) >= pi(A) pi(B) is violated for overlapping A, B in a few percent of random bilinear families at k = 3, 4 (worst ratio 1.071), although it holds whenever A and B are disjoint (R665) and (I2) holds in all of them.

- Round 1624: F345. SGEN Section 10 (i) and Section 14 claimed for s >= 7 that the blocks J_(v5 v6) depend on the apex-apex rows only through eta(v5 v6) and are independent across pairs; for s = 7 they also depend on eta(v5 v7), eta(v6 v7) and alpha7(p1, .) (exact check: 21, 19 and 21 changes in 60 random instances, m = 2, experiments/s41/r1624_s7blocks.py), so blocks of pairs sharing v5 share variables. Found by audit run 131; the general-s claim is withdrawn for s >= 7 and replaced by C1479.

- Round 1625: no new failed approach.

- Round 1626: F346 (from audit run 129). The single-apex conjectures C1465, C1466 and C1467 were stated for every apex x0, but on the event that h(x0 c) = 0 for all c (probability at least 2^(-6m)) the tensor T^x0 vanishes; only typical-apex versions are true and needed. Accepted; S6_CHAIN already uses typical apices.

- Round 1627: no new failed approach (no gap found in SPARSE-VDC in general degree).

- Round 1628: no new failed approach; the symmetric cubic class gives no counterexample to C1478 up to N = 7.
- Round 1629: F347. Naive witness route to C1480: the claim that a trilinear form of slice rank r contains about r coordinate-disjoint induced witnesses (disjoint coordinate sets W_i, each carrying a monomial, no monomial meeting two of them) is false: exhaustive computation for N = 4 gives 13 of 14 random forms with srk >= 3 and induced witness number 1 (R670). A dense form has no induced disjoint structure, so any proof of C1480 must use overlapping witnesses, e.g. a second-moment or Janson count over many overlapping rank-certifying configurations, rather than a disjoint family.
- Round 1630: no new failed approach.
- Round 1631: F348. The pure overlapping-witness count (at least 2^(c r) rank-certifying configurations for slice rank r) is false: a sparse form on F2^4 with srk 3 has exactly one nonsingular maximal minor of its x-flattening (R672). Sparse forms must be treated by disjoint witnesses instead (C1481).
- Round 1632: F349. Witness certification: a family of k monomials with pairwise disjoint coordinate sets does not force srk(T_U) >= c k on their union U. The all-ones tensor on F2^5 has k = 5 such monomials (the diagonal) and srk 1; among 22 random forms at N = 5, 5 have a family with srk(T_U) = k - 1. Together with F347 (induced witnesses do not exist for dense forms) this closes the witness route to C1480.
- Round 1633: no new failed approach.
- Round 1634: no new failed approach.
- Round 1635: no new failed approach.
- Round 1636: no new failed approach (process error recorded: audit status of R622, R640, R646 misreported in rounds 1630 to 1635).
- Round 1637: F350. Coordinate induced diagonals do not certify slice rank linearly: for T uniformly random on F2^N, the expected number of induced k-diagonals is at most N^(3k) 2^(-k^3) (all k^3 entries of the box are prescribed), so im(T) <= sqrt(3 log2 N) + 1 with probability 1 - o(1), while srk(T) >= ark(T) is of order N (the bias P(T(x, y, .) = 0) is about 3 2^(-N) for random T). Data: dense forms have im/srk about 0.5, 0.43, 0.42 at N = 4, 5, 6 (R678).
- Round 1638: no new failed approach. Lesson: rounds 1607 to 1637 attacked C1458 through C1478 and slice-rank witnesses, while a direct one-mode argument (a matrix row-restriction bound plus Jensen) proves it; the pencil formula of R661 contained the needed identity.
- Round 1639: no new failed approach.
- Round 1640: no new failed approach.
- Round 1641: no failed approach registered; the direct per-coordinate bound (each removed coordinate at most doubles the bias) is too weak for C1484, and the sequential one-mode argument breaks because the second row basis depends on K.
- Round 1642: no failed approach registered; the inequality-based decoupling of the three modes (idea 1 of the round) was not needed and not pursued.
- Round 1643: no new failed approach (process note: Cohen-Moshkovitz was cited for F2 although their linear bound excludes F2; caught by audit run 134).
- Round 1644: no new failed approach.
- Round 1645: F351. The degree-4 analogue of C1482 (bounded analytic rank of the 4-linear form of a quartic implies bounded r4, P a function of boundedly many cubics) is false over F2: the symmetric polynomial S_4 has U4 norm bounded below (so the analytic rank of its 4-linear form, equal to -16 log2 of the U4 norm, is bounded) but correlation o(1) with every classical cubic phase (Lovett-Meshulam-Samorodnitsky; Green-Tao), so r4(S_4) is unbounded. Exact values of the analytic rank of its 4-linear form: 1.378, 1.378, 2.377 at N = 4, 5, 6 (the bound holds only asymptotically). S_4 itself has advantage o(1) (it depends on the weight mod 8), so it is not a counterexample to C1373.
- Round 1646: no new failed approach.
- Round 1647: no new failed approach; the direct test of route (2) found no large-advantage quartic among symmetric polynomials (they are all controlled by R688).
- Round 1648: no new failed approach.
- Round 1649: no new failed approach (process note: a first version of the script enumerated matchings by brute force over edge subsets and ran out of time on the 9-clique; replaced by a recursive matching).
- Round 1650: F352. C1488 (arank(T_Q) >= c nu(G)) is false: for the complete bipartite odd graph K_(a,a) (Q = W_L W_R mod 4) rank_F2(A) = 2, so arank(T_Q) <= 6 by R691 (ii), while nu = a. Exact values arank = 1.193, 1.541, 3.591, 3.696 for a = 1..4. Indeed i^(W_L W_R) is a function of two linear forms mod 4, hence a combination of degree-2 non-classical phases with large U3 norm.
- Round 1651: no new failed approach (a floating-point comparison of powers of i in the first run of check (3b) gave a false negative; replaced by the integer identity W^2 = W mod 2 mod 4 ... checked as (W W) mod 4 = W mod 2).
- Round 1652: no new failed approach. Note: the plan to use the U4 norm for a degree-3 non-classical phase was void (its fourth derivative is trivial); the third derivative is the right object.
- Round 1653: no new failed approach.
- Round 1654: no new failed approach.
- Round 1655: F-note (not an F-entry): integrating a symmetric slice-rank decomposition of T_F piece by piece fails in general, since rank-one symmetric pieces are usually unbalanced (R696 (ii)).
- Round 1656: the integration lemma with degree-2 building blocks only (C1491 as first stated) fails already for slice rank 1 (the forms l (x) l (x) l come from weights mod 8); not an F-entry because C1491b repairs it.
- Round 1657: correction: the round 1656 conclusion that weights mod 8 are needed as integration blocks was an artifact of the restricted test families; functions of weights mod 4 suffice (R698).
- Round 1658: no new failed approach.
- Round 1659: no new failed approach; small-N block searches are uninformative in degree 4 (everything is low rank at N = 4, and N = 5 has 2^31 realizable forms).
- Round 1660: F353. Bypass of the degree-4 bias-rank step: writing (-1)^P as a bounded combination of degree-3 phases plus g with small U4 norm does not help, since small U4 norm under the uniform measure does not bound the planted-versus-null advantage: the clique indicator has U4 norm <= rho^(5/16) (rho its null probability) and advantage (1 - rho)/2 (R701).
- Round 1661 (no new F-entry): the naive normalization e((2 qt + W)(2 qt2 + W2) / 16) for the product of two mixed degree-2 phases gives a degree-5 phase and fails the pair rule in 1765 of 10240 entries; the correct degree-4 normalization is /8.
- Round 1662 (no new F-entry): using squares e(P^2) of single degree-2 non-classical phases as generators fails trivially, S(B,B) = 0 in characteristic 2 (R703 (iii)).
- Round 1663: F354. The coordinate version of C1493b (the L-part of a bounded partition rank realizable form is supported on O_r(1) coordinates) fails: l^4 with l = all-ones has partition rank 1 and L-part of support N; it is T of e(lt/16), a function of one linear form (R704). Lesson: the decomposition must be basis-free (linear forms l_j, not coordinates).
- Round 1664: F355. The naive slice realization T(e(lt P3)) = SL(l, T3) holds only for classical P3; for non-classical P3 it fails at all index types, and the guess correction = REAL(S(l l^T, B)) (+ l^4) with B from second derivatives of P3 at 0 (scales 2, 4, 8) fits in 0 of 18 trials. The integer product rule produces cross terms D_A lt D_(A^c) P3 that depend on the base point.
- Round 1665 (no new F-entry): F355 explained by R706; the guess used l l^T on all of supp l (including S) and diagonal entries, while the correct pair piece uses the alternating all-ones form on supp l minus S.
- Round 1666 (no new F-entry): counting pieces coordinate-wise (R706) overcounts: the pair pieces REAL(S(E_S, A_L1)) grow with supp l but cancel basis-free (R707).
- Round 1667 (no new F-entry): bounding prank Phi(T) termwise from a partition-rank decomposition of T fails for pair-type terms in the pairings 13|24 and 14|23 (contraction gives B[a][b] B2[a][c], a pointwise product of unbounded rank); recorded as the obstacle in C1494.
- Round 1668 (no new F-entry): the Fourier bound for C1496 (averaging 2^(-rank lambda B) over lambda) cannot give exponential decay, since every lambda B with nonzero diagonal may have rank 1 individually; small-N arank tests (N <= 6) cannot separate low- from high-rank forms (all aranks below 4.6).
- Round 1669: F356. Induction for C1496 on a FIXED coordinate fails: the half lambda_d = 1 of the Fourier average can exceed p1/2 (81 of 512 normal forms at d = 3, ratio up to 0.9286), and Pr <= (3/4) p1 fails for some coordinate in 24 of 512 cases at d = 3; the coordinate must be chosen depending on B.
- Round 1670: F354 is WITHDRAWN as a refutation (audit run 138): the example l^4 with l = all-ones vanishes on (ker l)^4 and is absorbed by the remainder clause of C1493b. F357: explicit coordinate rules for C1497 fail: SPARSE (fewest alternating entries touching t) fails in 15 of 512 normal forms at d = 3 and 17 of 3000 at d = 4; averaging over t (AVG) fails at the non-diagonal equality cases.
- Round 1671: F358. Compression for |Z| <= 3^d by deleting single alternating entries fails: at d = 3, 23 nonzero normal forms admit no deletion that keeps |Z| from decreasing, including local maxima with |Z| = 23 (9 forms) and 21 (2 forms) besides the 12 extremal ones; at d = 4, 33 of 2000 random forms are stuck. Naive entropy subadditivity fails since Pr[(X_k,Z_k) = (1,1)] reaches 0.23.
- Round 1672 (no new F-entry): the geometric-rank codimension test was replaced by F4 point counts, which are consistent with codimension d but do not by themselves give the F2 bound.
- Round 1673 (no new F-entry): random hill climbing at d = 5 is useless for locating near-extremal normal forms (best 183 versus 207 from perturbing orbit elements).
- Round 1674: F359. Field-independent proofs of the diagonal lemma are ruled out: over F3 at d = 3 four normal forms (for example a_0 = (1,1,2), a_1 = (1,2,1), a_2 = (2,1,1)) have 153 > 5^3 zeros.
- Round 1675: F360. The pointwise bound rank M_x >= |x| fails for most normal forms (341 of 512 at d = 3, 15295 of 20000 at d = 4), and the principal block M_x[S][S] (S = supp x) is singular for some x in almost every form; only the distributional (dominance) version survives.
- Round 1676 (no new F-entry).
- Round 1677: F361. Sauer-Shelah in the coordinate basis fails for C1500: R_1 can be {0, e2, e3, e1 + e2 + e3} (shatters {2, 3}) at d = 3, and VC(R_2) = 3 occurs at d = 4; the basis must be chosen depending on the form.
- Round 1678 (no new F-entry). Correction after audit run 139: in R710 (iv) the claim that the lambda_d = 1 half is bounded by pivoting on the diagonal 1 and the affine lemma is withdrawn as worded (the Schur complement is quadratic in lambda); the weak step Pr <= p1 holds by the principal block.
- Round 1679: F362. Classical C1495 fails: J4 (alternating form of sigma_4/2) has partition rank at most 10, but by F351 sigma_4 is not a function of boundedly many classical polynomials of degree <= 3; non-classical polynomials (here |x|/8) are necessary even for the alternating part.
- Round 1680 (no new F-entry). Note: the round 1653 reading of the BFHHL abstract (p > 2 only) was incomplete; the abstract also describes the Tao-Ziegler low-characteristic decomposition theorem used by the paper.
- Round 1681 (no new F-entry): exact planted values at n = 6 are not informative for the asymptotic advantage (0.47 at n = 6 versus below 1e-6 at n = 20 for the same phase).
- Round 1682 (no new F-entry): the energy-increment route from the Tao-Ziegler correlation form to H-TZ was not completed; its final step (approximate to exact measurability of a polynomial phase over F2) is the unconfirmed part.
- Round 1683: F363. Small-N statistics for C1503 fail: at N = 5, 6, 7 (12, 12, 6 forms per class) structured realizable forms (two pair pieces plus l^4) and random realizable forms have nearly equal bias(T) (0.2416 / 0.2186, 0.1184 / 0.1170, 0.0635 / 0.0601) and every h is good in both classes; script r1683_sep.py.
- Round 1684 (no new F-entry).
- Round 1685: F364 (from audit run 140). The greedy low-rank basis conjecture C1502 is false at d = 5, t = 3: R_3 shatters 4 greedy coordinates for the auditor forms F1 to F5 (both tie rules fail for F5); random sampling missed it (rate 1.5e-6). Lesson: hill-climb on the number of low-rank fibres before building on a sampled conjecture. F365. The polynomial-method matrix N_t = ([B(x,y) = 0])_{x,y in R_t} is singular for t >= 2 in many forms (140 of 512 at d = 3, t = 2), so this route proves only t <= 1.
- Round 1686 (no new F-entry).
- Round 1687 (no new F-entry).
- Round 1688 (no new F-entry).
- Round 1689: F366. The dichotomy-plus-structure induction (R726-R728) cannot give growing degree: the per-level tolerance loss 2^((D-1) K_D) compounds over D levels and the large-rank threshold carries the factor a^(-D) of R686; with q = 1, delta = 1/4 the admissible degree is at most 4 for log2 n <= 10^6 under the linear structure bound, and 113 even with K_D = 1.
- Round 1690 (no new F-entry): removing the a^D loss of R686 (p = 1/2, Gowers-Cauchy-Schwarz) does not rescue the induction: D_max = 8 at log2 n = 10^6 with the linear structure bound.
- Round 1691 (no new F-entry).
- Round 1692: F367. The degree-free single-step bound Adv(F) <= 2^(C(k,2)/2) (C(k,2)/C(n,2))^(1/2) (R732) is o(1) only for k below about 2 (log2 n)^(1/2), where a planted clique is not even statistically detectable (the clique number of G(n,1/2) is about 2 log2 n); any useful single-step bound must use the degree of f.
- Round 1693 (no new F-entry). Data correction after audit run 141: the table entry 113 in Section 556.2 (K_D = 1, log2 n = 10^6) is an underflow-guard artefact; the value is 999.
- Round 1694 (no new F-entry). Note: hill climbing over monomial sets (R733) missed the degree-2 optimum MAJ3 found by exhaustive search (R734); adversarial searches should include symmetric threshold-type candidates.
- Round 1695 (no new F-entry).
- Round 1696 (no new F-entry).
- Round 1697 (no new F-entry).
- Round 1698: F368. Bounding the planted difference by the triangle inequality over Fourier levels with the known growth bound L_(1,l) <= l^l 2^(3 d l) fails: the sum over l diverges once l is of order (log n)^2, since (k/n)^(v_l) with v_l about (2 l)^(1/2) cannot beat l^l; level-by-level absolute values lose the cancellation present in the exact identity.
- Round 1699: F369 (minor). Bounding Adv by max over K of abs(Delta_K) fails already at degree 2: MAJ3 on a triangle has max_K abs(Delta_K) = 1 (R739 (ii)); any route must average over K before taking absolute values.
- Round 1700: F370 (minor). Plain hill climbing over monomial sets underestimates sup E_K abs(Delta_K)/rho (1.375 and 1.1 against the true 1.5 attained by MAJ3); symmetric e_j candidates on edge sets are required (Lesson 48 confirmed).
- Round 1701: F371. The D^(1/2) growth of C1508b and the readings of R736 (matching the D^(1/2) growth) and R737 (no structure exceeds about 1.1 D^(1/2)) are withdrawn: they were based on thresholds only, and square waves of the edge count (audit run 142) have degree <= D and advantage about 0.6 D rho. Lesson: symmetric functions of a count must be searched over all ANF-degree <= D tables, not thresholds.
- Round 1702: no new F-entry; the CHHL bound 2^(3D) at level 1 is exponentially weaker than the linear behaviour seen in every computed case (R742 (iii)).
- Round 1703: no new F-entry.
- Round 1704: no new F-entry.
- Round 1705: F372 (minor). Restricting the level-1 search to symmetric functions of one count is not enough: at D = 3 the read-once chain MAJ3(x3, x4, MAJ3(x0, x1, x2)) reaches 1.75 against the symmetric maximum 1.5 (R745). Lesson 48 extended: include read-once compositions.
- Round 1706: F373. Recording L_(1,1) = O(d) as open (R742 (iii), C1511) was a literature error: it is the CHLT 2019 theorem L_(1,1) <= 4d, quoted in the introduction of the very paper cited in R742 (auditor Lesson 51: read the introduction of the nearest cited paper before writing open).
- Round 1707: F374. The triangle inequality over Fourier levels fails for the planted difference even under the strongest Fourier-growth conjecture L_(1,l) <= (c D)^l: the full-clique level l = C(k, 2) contributes up to 10^142 (n = 10^6, k = 32, D = 1) against a true difference of at most 2. The loss is the absolute value taken inside each clique block, where sum over S subset E(K) of hat F(S) (-1)^abs(S) = Delta_K has modulus at most 2.
- Round 1708: no new F-entry; the growth of abs(Psi(U)) at n = 7 is explained by u approaching n (R748 (iv)), not a failure of the vertex decomposition.
- Round 1709: no new F-entry.
- Round 1710: no new F-entry.
- Round 1711: no new F-entry. Note: uniformly random starts are useless for extremal normal forms at d >= 5 (best |Z| = 149 of 243 at d = 5); sparse and near-diagonal starts are required.
- Round 1712: no new F-entry.
- Round 1713: no new F-entry.
- Round 1714: no new F-entry (R754 records the negative congruence data as a result).
- Round 1715: F375. Uniform polynomial-method choices for rank dominance fail at t >= 2: [M_x z = x] is dependent in 10080 and [M_x z = 0] in 111328 of the 2^24 forms at d = 4, t = 2, although dominance holds in all of them (R755 (iii)).
- Round 1716: no new F-entry. Note: sweeping all 2^50 forms at d = 5 with a fixed stride is infeasible; d = 5 tests must use sparse or hill-climbed forms.
- Round 1717: no new F-entry.
- Round 1718: no new F-entry.
- Round 1719: no new F-entry.
- Round 1720: no new F-entry.
- Round 1721: no new F-entry. Note: hill climbing over monomials did not converge at N = 6, D = 6 (2.91 below the D = 5 value 3.19).
- Round 1722: F376. Bounding the second-order planted term vertex by vertex through the star coin problems gives (n M_adj + (n + 1) M_dis) D^2/2, about k D/2 times rho D: too weak by a factor k. Signed bounds per vertex are fine (V. Markov); the loss is summing n of them without cancellation.
- Round 1723: no new F-entry.
- Round 1724: no new F-entry (R764 records the missing factor rho of the pointwise bound as a result).
- Round 1725: F377. The mixture-cancellation mechanism for the second-order term (averaging W_2(E(K)) over K) is not robust: adversarial polynomials at n = 6 keep abs(E_K W_2)/max_K abs(W_2) up to 0.81 (R765); the observed smallness must come from each clique term itself.
- Round 1726: no new F-entry. Note: exact-rational series with m = 3277 and 128 shifts take about 5 minutes per (n, k, D); n = 10^8 needs a log-space or mpmath implementation.
- Round 1727: F378 (minor). The assumption M_x^T = M_x is false (510 of 512 forms at d = 3 have non-symmetric M_x); symmetry of B means M_x z = M_z x. Also the wedges of rank-2 row spaces alone are often dependent, so C1519 cannot be proved from the quadratic part alone.
- Round 1728: no new F-entry. Note: the pointwise inequality proposed in the task (L >= #rank-1 + (#rank-2 - Q)) is C1519 itself, not a refinement.
- Round 1729: F379. The dichotomy C1519b (wedges independent or row spaces span F2^d) fails at d = 5, 6: hill climbing finds forms with wedge deficiency > 0 while all low-rank row spaces lie in a 2-dimensional subspace (L = 2). Exhaustive truth at d <= 4 was misleading (Lesson 48 again: d <= 4 is too small for structural conjectures on fibres).
- Round 1730: no new F-entry.
- Round 1731: F380. The capacity lemma (at most 2^(dim V) - 1 low-rank fibres with row space in V) cannot by itself give rank dominance: all 2^d - 1 lines, each once, satisfy every capacity bound. Any proof must use the image-intersection constraint B(x,y) in im M_x cap im M_y.
- Round 1732: F381. The arc graph x -> y iff B(x,y) = x on rank-<=2 fibres is not always acyclic (directed cycles in 56 of 512 forms at d = 3 and 55440 of 2^24 at d = 4), so triangularity of the evaluation matrix alone cannot prove C1500 at t = 2.
- Round 1733: no new F-entry.
- Round 1734: no new F-entry. Note: hill climbing on the corank found no cyclic form at d = 6 in 200 x 800 steps; lifting known cyclic forms is the next design.
- Round 1735: F382. The repair rule "modify a rank-2 fibre on a shortest cycle with a shift c such that x + c lies in the image of the successor" never repairs a cyclic form (0 of 56, 0 of 55440, 0 of 200 at d = 3, 4, 5), although a repair at a rank-2 fibre on a shortest cycle exists whenever any single repair exists.
- Round 1736: no new F-entry. Note: retargeting to x + p is not a universal repair (0 of 56 at d = 3).
- Round 1737: F383. Global rules that give the kernel indicator [M_x z = 0] to all rank-2 fibres on cycles (rule G: 11760 of 55440 cyclic forms invertible at d = 4) or sequentially to every fibre still on a cycle (9360 of 55440) do not repair cyclic forms; the kernel indicator vanishes on its own diagonal entry and too many of them create new dependencies.
- Round 1738: no new F-entry.
- Round 1739: no new F-entry. Note: hill climbing on the corank at d = 6, t = 2 found no singular form in 50100 evaluations.
- Round 1740: F384. The pointwise inequality abs(W_2(E(K))) <= C D sum over e in E(K) of abs(hat F(e)) + small fails: on a triangle the degree-2 function e_1 + e_2 has zero level-1 mass and W_2 = 3/2; on K_4 the ratio W_2/A_1 reaches 6. The control of the second order cannot be clique by clique through the first order.
- Round 1741: F385 (error in R762). The coin polynomial p_A(eps) = sum over S subset A of hat F(S) eps^abs(S) of F = (-1)^f has eps-degree equal to the real degree of F, not the F2-degree of f; the V. Markov bounds abs(W_1) <= D, abs(W_2) <= 2 floor(D/2)^2 were derived from a false degree claim (counterexample for W_2: chi_(e,f), D = 1, W_2 = 1). Lesson: F2-degree and real degree must never be identified.
- Round 1742: no new F-entry.
- Round 1743: no new F-entry. Note: two kernel indicators never repair the two-repair forms at d = 4 (R783).
- Round 1744: no new F-entry. Note: no repairing pair at d = 4 has both fibres on one shortest cycle, so repairs that concentrate on a single cycle cannot handle the two-repair forms (R784).
- Round 1745: F386 (strong C1523 false). Choosing one fibre on each node-disjoint shortest cycle with any non-ZZ targets in Z or P does not always repair: at d = 4 the 120960 Pc/Pn choices (one on-cycle predecessor target and one off-cycle predecessor target) never repair, so the target types must be matched (R785, mod-3 rule).
- Round 1746: no new F-entry. Note: the mod-3 rule is not a separate phenomenon; it is the F2^2 pairing condition of R786 in disguise (labels Z, Pc, Pn are a bijection to F4^*).
- Round 1747: F387 (C1524 false). The rows of a directed 3-cycle of the arc graph do not always sum to zero: at d = 4, 20160 of 53760 directed 3-cycles (all in corank-1 forms with a single 3-cycle) fail, and the left-kernel vector there is the cycle plus one extra node; at d = 5, 466 such forms (one or two extra nodes). The identity holds on all two-repair forms (R786), so it cannot be used as a general lemma.
- Round 1748: no new F-entry. Note: the naive kernel vector 1_C + 1_P(C) with all pendants is wrong on every bad cycle at d = 4 (R788 (iii)); only a unique subset of the pendants works.
- Round 1749: no new F-entry. Note: the features u + pred in R_2, u + succ in R_2 and B(u, pred) = 0 do not decide membership in S; only u + c in R_2 does (R789).
- Round 1750: F388 (C1525e false at d = 6). The vector 1_C + 1_S(C) with first-level pendants only is not always in the left kernel: 5 of 3191 3-cycles in 3172 lifted singular d = 6 forms fail; there the kernel vector also contains one or two second-level pendants (nodes with an arc from a first-level pendant and none from or to C). Lesson: depth-1 descriptions found at d <= 5 need checking at d = 6.
- Round 1751: no new F-entry. Note: F388 is resolved by allowing depth-2 pendants with the same parent rule (R791).
- Round 1752: no new F-entry. Note: an F2-degree-1 polynomial (a character of two adjacent edges) already gives Q2 = M_adj, so any bound of the second order by a power of the F2-degree needs constant at least 1 (R792 (iii)).
- Round 1753: no new F-entry. Note: hill climbing over ANF coefficients at fixed degree finds no dense polynomial above ratio 0.24 for C1518d (R793 (iii)).
- Round 1754: no new F-entry.
- Round 1755: no new F-entry.
- Round 1756: no new F-entry. Correction of a data label in R795: the statement that the partner u + c of an unselected pendant is itself unselected used the test (u + c) + c in R_2, which is trivially true; R796 (iii) gives the correct statement (u + c is a pendant at pred(c), selected or not by its own rule).
- Round 1757: no new F-entry.
- Round 1758: no new F-entry.
- Round 1759: no new F-entry.
- Round 1760: no new F-entry. Note: the rank-3 witness for w + s at depth 2 cannot be taken among C, S or the pendants (R800 (ii)); a proof of C1527 (i) using only the tree vectors is impossible.
- Round 1761: F389 (C1528 false). Singularity of the t = 2 witness matrix is not inherited from a coordinate core: at d = 4, 20988 of 55440 singular forms have every one of the four deleted cores nonsingular (example: coefficients 0:02, 0:03, 0:12, 0:23, 1:01, 1:12, 2:01). The d = 6 evidence of R800 (iii) was an artefact of starting from lifted forms.
- Round 1762: no new F-entry.
- Round 1763: no new F-entry.
- Round 1764: no new F-entry.
- Round 1765: no new F-entry.
- Round 1766: no new F-entry. Note: the principle R_2 meets span(C) only in C (C1530 as first stated) is false for 3-cycles (points such as x + y + z may lie in R_2); it holds for independent cycles of length >= 4 (R806). The 3-cycle row-sum lemma needs the separate argument of R795.
- Round 1767: no new F-entry. Note: a direct minimal-relation argument for independence did not close (applying B(v_j, .) to the relation stays inside im M_(v_j) and gives no contradiction by itself); the reduction to lower-dimensional forms (R807) is what works.
- Round 1768: no new F-entry.
- Round 1769: no new F-entry. Note: the in-neighbour lemma must exclude the zero vector, which is an in-neighbour of every node; without that exclusion only 100800 of 423360 in-neighbour pairs at d = 4 satisfy u2 = u + v.
- Round 1770: F390 (C1531c false). Uniformity of cycle lengths within a form fails at d = 7 for the direct sum of a 3-dimensional form with a 3-cycle and a 4-dimensional form with a 4-cycle; the d <= 6 data could not show this because the smallest such sum has dimension 7. Lesson: test structural conjectures against direct sums of small forms.
- Round 1771: no new F-entry.
- Round 1772: no new F-entry.
- Round 1773: no new F-entry.
- Round 1774: no new F-entry.
- Round 1775: no new F-entry. Note: the search for a level-2 candidate that is not selected found none in the d = 6 linear family; the reason is structural (R815).
- Round 1776: no new F-entry.
- Round 1777: no new F-entry. Note: closure at depth 2 (C1527 (ii) as Z3 empty) is false in general: at d = 7 genuine level-3 nodes occur; only the inductive form C1533 can hold.
- Round 1778: F391 (global span closure of the pendant tree is false). The statement that R_2 meets span(C + T1 + ... + T(k)) only in tree nodes and pendants fails in all 8192 members of the d = 7 family: extra points occur at k = 2 (4096 not hit by the tree and not annihilated by C, 4480 hit twice and annihilated by C) and at k = 3 (2048 and 128). So the span closure of R807 for cycles does not extend to the tree; R818 uses only the weaker (N_k).
- Round 1779: no new F-entry. Note: random lifts of d = 5 forms to d = 6, 7, 8 almost never keep a 3-cycle (4, 0, 0 cycles in 1500, 1500, 900 lifts) and hill climbing and direct sums give depth 1 only, so deep trees must be planted; the planted twin w0 = w + p + p0 is not a counterexample to (I_2) since it forces w + p into R_2.
- Round 1780: no new F-entry. Note: planting a dependent triple of level-2 nodes, or any relation among four pendants, never even gives a consistent linear system (48 and 4293 systems), in line with R820, where the contradiction for three or more nodes is linear and does not use selection.
- Round 1781: F392 (gap in R819 (i) at k = 2 and in R820 (a), repaired by R821). Both proofs treated the pendant lemma R796 as B(s, c2) = 0 for every cycle node c2 other than the attachment c; R796 (ii) only gives B(s, pred(c)) = 0 and B(s, succ(c)) in {0, c}, and the value c is common. The planted families of R818 to R820 had imposed B(s, succ(c)) = 0, so the data did not see the gap. Lesson: when a planted family imposes a condition that a cited lemma leaves free, the tests cannot detect a proof that silently uses that condition.
- Round 1782: no new F-entry. Note: the F392 audit of R797, R798, R815 and R816 found no further silent use of beta = 0; unplanted d = 5 data contain 233 4-cycles (68 pendant cosets) and two 5-cycles without pendants, so the L = 5 evidence is planted only.
- Round 1783: no new F-entry.
- Round 1784: no new F-entry.
- Round 1785: no new F-entry.
- Round 1786: no new F-entry.
- Round 1787: no new F-entry.
- Round 1788: no new F-entry. Note: the hope that a dependency is refuted by the conditions at the dependent node and its neighbours alone fails: 3 dependencies at each L = 6 to 9 need L - 1 of the L node groups (R828).
- Round 1789: no new F-entry.
- Round 1790: no new F-entry.
- Round 1791: no new F-entry.
- Round 1792: no new F-entry.
- Round 1793: no new F-entry.
- Round 1794: F393 (C1541 (i) false). The spans of distinct directed cycles do not meet only in 0: two disjoint 3-cycles in dimension 4 always have intersecting spans (all 3360 pairs at d = 4, all 224 pairs at d = 5, R834). Disjointness of node sets (R826) does not extend to the spans, so the right-kernel vectors of different cycles can interact through shared span vectors.
- Round 1795: no new F-entry. Note: although cycle spans overlap (F393), no cycle node lies in another cycle span, which is all the repair argument needs.
- Round 1796: F394 (the t = 2 cycle structure fails at t = 3). On R_3 at d = 4: corank N_3 = nu = tau fails in 630000 of 2^24 forms (cycles without kernel vectors), directed cycles overlap in 871920 forms, and retargeting one node per cycle to its predecessor leaves N_3 singular in every combination for 379392 forms; at d = 5 even corank > nu occurs (3 of 1500 forms). Lesson: the in-neighbour and window lemmas rely on rank 2 (images of dimension 2), so t = 3 needs new ideas.
- Round 1797: no new F-entry.
- Round 1798: no new F-entry.
- Round 1799: no new F-entry. Note: the full sum over shifts is uninformative (it pairs to |S| = 0 mod 2), so the proof of C1545 must use individual preimage counts, not the total.
- Round 1800: F395 (C1545 prime needs the normal-form axiom). For symmetric bilinear maps with arbitrary diagonal (B(v, v) a general linear map), corank-1 evaluation matrices at t = 3, d = 4 violate C1545 prime in 81 of 123 sampled cases; any proof must use B(v, v) = v (e.g. through x in im M_x and the all-ones row 0).
- Round 1801: no new F-entry.
- Round 1802: no new F-entry.
- Round 1803: F396 (C1544, C1545, C1546 false at t = 3). At d = 5 (hill climbing seed 1805, 1700 singular forms) one form has corank N_3 = 1 but no single modified witness makes N_3 invertible (no left-kernel support fibre admits an odd shift); two modifications suffice. The exhaustive d = 4 truth of C1545 did not extend to d = 5 (lesson F389 applies again: test beyond the exhaustive range).
- Round 1804: no new F-entry.
- Round 1805: no new F-entry.
