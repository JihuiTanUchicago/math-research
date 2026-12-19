# Audit of proofs/R034_ONE_COORDINATE_COVER.md (LB44)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 46

- Audited blob: fa90601100 (last commit touching the file: 52273a3; HEAD 7e18db8). No change to the proof file.
- Scope: the whole file. Interface with LB40 as for LB43 (audits/AUDIT_R034_TWO_ROW_COORDINATE_COVERS.md): only
  T0 = sum a_i C_i, T1 = sum b_i C_i, (a_i) the selected coordinates, span(b_i) a direct sum of one line per second
  triple. The x0 x1 coefficient is not used.
- Script: audits/scripts/audit_lb40_lb43_lb44.py (modes grid, sample).

### Findings

1. C_i = d_i mod A; b_i = h_i + sum_j m_ji a_j. OK.
2. T1 = sum h_i d_i mod A, and both sides vanish. OK: a second triple without A-coordinate is a monomial containing
   no first pair, every monomial of the right side contains one. Hence each second triple meets A, exactly once by
   counting (p disjoint triples, p coordinates).
3. h_i in span(P_i). OK: the part of h_i outside P_i gives monomials (coordinate) d_i, which determine i because a
   cubic monomial cannot contain two disjoint pairs. Note that h_i = 0 is still allowed at this point; the proof
   handles it ("at most one").
4. H = span(h_i) is coordinate. OK: H is the projection of the second cover to U along A, hence a direct sum of at
   most one vector in each second pair; it is also a direct sum of the span(h_i) in the first pairs; the two
   families of coordinate projectors commute and their products are the projectors on single coordinates of U
   (each coordinate of U lies in one first pair and one second pair, which share at most one coordinate).
5. L_ij = L_ji for i != j, and the displayed equation f_j = sum_i m_ji d_i + sum_i h_i L_ij. OK (A-degree two of T0;
   A-degree one of T1 at a_j; the map j -> second triple containing a_j is a bijection by finding 2).
6. f_j vanishes mod H, so H has one coordinate in every second pair, dim H = p, every h_i is a coordinate of P_i.
   OK (f_j is a monomial different from every d_i).
7. Final contradiction. OK. The second triple containing c_k is {a_j, h_i, c_k} (its pair contains exactly one
   coordinate of H, and c_k is not in H); i, j, k pairwise distinct. Coefficient of h_i c_k in equation j: left 1,
   d-terms 0, so the c_k-coefficient of L_ij is 1. Coefficient of h_j c_k in equation i: left 0 (f_i does not
   contain c_k since i != j), d-terms 0 (j != k), so the c_k-coefficient of L_ji is 0. Contradiction with 5.
8. Archived script one_coordinate.js re-run with node: output identical to one_coordinate_results.json
   (p = 5: 243, 13, 36, 0; p = 7: 2187, 24, 48, 0). It tests necessary conditions only, as the file says.

### Independent test of the statement

Direct solution of the linear system (unknowns C_i), 3 x 3 grid, p = 3, first cover coordinate (three
representatives of the 27 covers under the symmetries of the grid: constant, two equal, bijection), second cover any
of the 343 sums of one line per column, any of the 168 bases:

    $ python3 audits/scripts/audit_lb40_lb43_lb44.py grid
    GL3(F2) size 168
    control (T1 := T0, b := a) solvable: True
    grid p=3, first cover coordinate of type 'constant': systems 57624, solvable 0
    grid p=3, first cover coordinate of type 'two equal': systems 57624, solvable 0
    grid p=3, first cover coordinate of type 'bijection': systems 57624, solvable 0
    $ python3 audits/scripts/audit_lb40_lb43_lb44.py sample
    control p=5 (T1 := T0, b := a): True
    p=5 lambda=2 LB44: L0 coordinate, L1 arbitrary lines: samples 150, solvable 0
    p=5 lambda=2 LB43: both coordinate: samples 150, solvable 0
    p=5 lambda=2 preview of LB45: both arbitrary lines: samples 150, solvable 0
    p=5 lambda=3 LB44: L0 coordinate, L1 arbitrary lines: samples 150, solvable 0
    p=5 lambda=3 LB43: both coordinate: samples 150, solvable 0
    p=5 lambda=3 preview of LB45: both arbitrary lines: samples 150, solvable 0
    p=7 lambda=3 LB44: L0 coordinate, L1 arbitrary lines: samples 30, solvable 0
    p=7 lambda=3 LB43: both coordinate: samples 30, solvable 0
    p=7 lambda=3 preview of LB45: both arbitrary lines: samples 30, solvable 0

A planted solution (random C_i, targets defined from them) is found by the solver and its one-bit perturbation is
rejected. The grid result is exhaustive for p = 3 with a coordinate first cover; the samples for p = 5, 7 are weak
evidence only. By the symmetry of the grid (transposition) the same holds with the rows interchanged.

### Verdict

Second AI audit: no gap found. For the audit of LB45: the same solver, run over all 343 x 343 x 168 systems of the
grid, would test the p = 3 case of LB45 without the block-quotient script (about 20 million systems; port to C or use
the symmetries of the grid).

## Pass 2: 2026-12-19, run 303

- Audited blob: fa90601100 (unchanged since pass 1; last commit touching the file in this shallow clone: f2c4c32;
  HEAD 021f835). No change to the proof file.
- Angle: the proof was rederived line by line without consulting pass 1, and the statement was tested exhaustively
  on configurations other than the 3 x 3 grid, with a new solver written in C.
- Script: audits/scripts/audit_lb43_lb44_pass2.c (gcc -O2; standard C only).

### Rederivation (all steps OK)

1. C_i = d_i mod A from the A-degree-one part of T0 = sum a_i (pair_i). OK.
2. T1 mod A = sum_i h_i d_i. Expanded in monomials, the right side consists of monomials u d_i with u a coordinate
   of U outside P_i; a surviving second triple contains no first pair (cross intersections at most one). So no
   second triple survives, every second triple meets A, exactly once by counting. A monomial u d_i determines i
   (a cubic monomial does not contain two disjoint pairs), so h_i d_i = 0 for each i, hence h_i in span(P_i). OK.
3. H = projection of the second cover to U = sum over the second pairs Q_j of a space of dimension at most one;
   also H = direct sum of the span(h_i) in the P_i. Each coordinate u of U lies in one P_i and one Q_j with
   P_i cap Q_j = {u}; the projector on u is the product of the two pair projectors, both of which preserve H.
   So H is coordinate. OK. (This is the only place besides step 2 where "at most one" is used.)
4. L_ij = L_ji for i != j (A-degree two of T0; L_ii plays no role since a_i a_i = 0). Coefficient of a_j in the
   A-degree-one part of T1: f_j = sum_i m_ji d_i + sum_i h_i L_ij. OK (no signs in characteristic 2).
5. Modulo H: f_j = sum of the surviving m_ji d_i; monomials on both sides, f_j is not a d_i, so f_j dies: H
   contains a coordinate of every Q_j; with step 3 exactly one; dim H = p; every h_i is a coordinate. OK.
6. Final step. The second triple through c_k is {a_j, h_i, c_k} with i, j, k pairwise distinct. In equation j the
   monomial h_i c_k can only come from h_i L_ij (c_k is not in H, and d_l = h_l c_l is h_i c_k only for
   l = i = k), so [c_k] L_ij = 1. In equation i the monomial h_j c_k is not f_i (c_k lies in the second triple of
   a_j, not of a_i) and not a d_l, so [c_k] L_ji = 0. Contradiction with step 4. OK.

Interface: as in pass 1, only T0 = sum a_i C_i, T1 = sum b_i C_i with common C_i is used; the x0 x1 coefficient and
the minimality of the lift are not used after LB40. The proof nowhere uses that the rows come from the code, only
that both are partitions with cross intersections at most one.

### New test: exhaustive solution of the linear system for p = 4

Method: the affine solution space of T0 = sum a_i C_i is computed once (kernel dimension K = 100 for p = 4, 44 for
p = 3); for each of the 7^p line choices and each basis in GL_p(F2), membership of T1 in the image is decided by
elimination. Controls inside the program: 200 planted solutions (all found), their one-bit perturbations, and a
naive solver of the full system (p C(n,2) unknowns, 2 C(n,3) equations) compared on sampled instances.

Row 0 is always {0,1,2},{3,4,5},... ; "cover 1202" means a = (x1, x5, x6, x11).

    $ gcc -O2 -o lb44 audits/scripts/audit_lb43_lb44_pass2.c
    $ ./lb44 3 0 3 6 1 4 7 2 5 8 all 0 1 50         # 3 x 3 grid, all 27 first covers (pass 1 did 3 representatives)
    27 lines of the form: cover ... systems 57624 solvable 0 | coordinate second cover (LB43): systems 4536 solvable 0
    $ ./lb44 4 5 7 9 0 8 10 1 3 11 2 4 6 0000 0 2 3000 ; same with part 1    # configuration A (cyclic)
    controls: planted solutions found 200/200; one-bit perturbations still solvable 15/200; fast = naive in 400/400
    cover 0000 part 0/2: K=100 systems 24212160 solvable 0 | ... | naive cross-checks 8222 (all agree)
    cover 0000 part 1/2: K=100 systems 24192000 solvable 0 | ... | naive cross-checks 8213 (all agree)
    cover 1202 (A): the same counts, solvable 0
    $ ./lb44 4 3 6 10 0 7 11 2 4 9 1 5 8 0000 0 2 3000 ; part 1 ; cover 2011   # configuration B (random)
    cover 0000: systems 24212160 + 24192000, solvable 0;  cover 2011: the same counts, solvable 0

So LB44 is confirmed exhaustively (all 2401 line covers, all 20160 bases: 48 404 160 systems each) for four pairs
(configuration, first cover) at p = 4, and on the grid for all 27 first covers. NOT done: the other 79 + 79 first
covers of A and B (about 2.5 minutes each on two cores), other p = 4 configurations, p >= 5 (only sampled, pass 1).

### Sharpness control (new)

The hypothesis "cross intersections at most one" cannot be dropped: with one shared pair the system is solvable.

    $ ./lb44 2 0 1 3 2 4 5 all 0 1 1                # p = 2, rows {012},{345} and {013},{245}
    9 first covers: 294 systems each, solvable 5 to 34; with coordinate second cover 54 systems, solvable 1 to 9
    $ ./lb44 3 0 1 3 2 4 6 5 7 8 all 0 1 20         # p = 3, one shared pair
    27 first covers: 57624 systems each; solvable 0 for 12 covers, 3 to 52 for the other 15

This shows that the solver can return "solvable" on combinatorially close inputs, and that the lemma is not a
dimension count. (p = 4 with one shared pair: a 1/40 slice for two covers found no solvable system; not conclusive.)

### Verdict

Second AI audit: no gap found (pass 2). No new finding.
For a later pass: finish the 81 first covers of one p = 4 configuration (3.5 hours on two cores, or reduce by the
automorphisms of the configuration); p = 5 on code rows remains out of reach exhaustively
(16807 x 9999360 systems per cover).
