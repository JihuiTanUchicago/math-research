# Audit of proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md (R119, order-4 subrank hardness)

## Pass 1, 2026-12-05 (run 33)

Audited blob fea9bd91d3 (last commit touching the file: da3af89; HEAD 2d72604).
Scope: the whole file (125 lines), read line by line. The proof is
self-contained; nothing else of the repository was needed. NOT in scope:
the cited inapproximability constants were not re-checked against the
papers in this pass (a web search confirmed only that the three papers
exist with the cited titles and numbers arXiv 2409.17831, ECCC TR03-020);
proofs/SLICE_STRENGTH_FQ_CLAUDE.md "Round 600" was not read.

Findings by statement

- Section 0 (conventions): OK. Restriction = linear maps on all k+1
  factors; m(T) has no condition on the free coordinate.
- Theorem A, (a) Det(<q>) = 1: OK (rederived).
- Theorem A, (b) expansion: OK. Rederived by hand; D_f is the determinant
  of the q x q matrix with (j, i) entry A_f[j, a^i_f]. Verified over the
  integers on 42 random instances (k = 2, 3; q = 2, 3), test D below.
- Theorem A, (c): OK. A determinant with two equal columns is zero in
  every characteristic (alternating, not only antisymmetric), so
  characteristic 2 needs no separate treatment. The q support elements of
  a nonzero term are pairwise distinct in each of the first k coordinates,
  hence q <= m(T).
- Remark A' (border subrank): OK. MINOR (remark added to the proof file):
  the argument is not limited to algebraically closed fields. With the
  degeneration definition (eps^d <q> + O(eps^{d+1}) is a restriction of T
  over F[eps]), Theorem A over the field F((eps)) gives Det = 0 for the
  restriction, while Det(eps^d <q> + ...) = eps^{dq} (1 + O(eps)) != 0.
- Theorem B: OK. supp T_H = {(e, e)}; m(T_H) = nu(H); the explicit
  restriction gives <q> because the edges of a matching are pairwise
  disjoint in every class. Valid for k >= 1.
- Theorem C (1): OK. Note: Karp's 3DM is the perfect case q = |V_1| =
  |V_2| = |V_3|, a special case of "nu(H) >= q"; the reduction is the
  same. The dense encoding has size |V_1||V_2||V_3||E|, polynomial.
  Membership in NP for finite F: OK (q <= min of the dimensions, else
  the answer is no).
- Theorem C (2): the transfer is exact (Q(T_H) = nu(H)), OK. The
  constants are quoted; see scope.
- Section 4, control example F[Z/2]: OK and reproduced (test A): with the
  third factor free m = 2; over F_3 the tensor restricts to <2>, over
  F_2 it does not (F_2[Z/2] is local). So the bound with all three
  coordinates constrained is indeed false in characteristic != 2.

Tests: audits/scripts/audit_order4_subrank.py (27 s)

    $ python3 audits/scripts/audit_order4_subrank.py
    D: Det(Y) = expansion (b) in 42 random integer cases (17 with Det != 0); Det = 0 whenever q > m(T); Det(<3>) = 1
    A: F_2: 40 tensors 2x2x2x4 with m(T) = 1 (first one is T_H with flattening ranks 2,2,2,4): no restriction to <2>; 163840 triples (A_1,A_2,A_3) examined
    A: F_3: 2 tensors 2x2x2x4 with m(T) = 1 (first one is T_H with flattening ranks 2,2,2,4): no restriction to <2>; 1062882 triples (A_1,A_2,A_3) examined
    A: control F[Z/2] (order 3, free factor = third): m(T) = 2; Q >= 2 over F_3: True; over F_2: False
    B: 300 random 3-partite hypergraphs on 3+3+3 vertices: m(T_H) = nu(H) and the explicit restriction equals <nu>; 3 with nu = 1, |E| >= 3: no <2> over F_2 (all 64^3 triples)
    all tests passed

Test A is exhaustive in (A_1, A_2, A_3); the map C is eliminated exactly
(<q> is a restriction iff the q diagonal unit tensors lie in the span of
the slices of (A_1 (x) A_2 (x) A_3) T along the free factor). The family
of test A (support in {000, 011, 101, 110} x [4]) has all flattening
ranks maximal, so the bound Q <= 1 there is not a flattening bound.

Verdict: second AI audit: no gap found. One remark added to the proof
file (Remark A' holds over every field).

A later pass should look at: the cited constants (Chlebik-Chlebikova
95/94 and 48/47; Hazan-Safra-Schwartz 30/29, 23/22, Omega(k/ln k);
Lee-Svensson-Thiery k/(12+eps), and whether each is stated for k-partite
instances); the uses of R119 in R120, R121(b), R210, R219.
