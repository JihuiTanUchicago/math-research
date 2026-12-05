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
