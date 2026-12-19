# Audit of proofs/CLAUSE_GADGET_CLAUDE.md (R200)

## Pass 1: 2026-12-05, run 38

Audited: blob 9f97f1501c (HEAD ce07566; shallow clone, last author commit not visible), before the auditor revision.
Scope: the whole file (87 lines) read line by line; R199 and R198, on which Step 1 rests, were audited in the same
run (audits/AUDIT_COVER_RIGIDITY_CLAUDE.md). NOT reproduced: the author's checks r572_subrank.py (needs pysat) and
r818_x5.py; an independent exact test of Step 3 was written instead. NOT tested: Q(T) <= 6 for the 13-cell tensor
directly (the search space is too large); the result rests on the hand proof.

### Findings

- Gadget. The 13 cells listed agree with build(3, [(1, 2, 3)]) and support() of experiments/s22/r644_sat.py (the
  pure-python functions executed without numpy and scipy). nu_ind = 6 by brute force from the definition. OK.
- Step 1. The seven parts are in the slices named (c2, c3 share e2 in leg 1; c0, c1 share e0 in leg 2; and so on;
  z is alone in its part, in the leg-1 slice e12 that also contains c1). Seven is the minimum slice cover
  (brute force). R199 applies to any decomposition into q slice-supported parts, also when two parts of
  different legs meet the same cell set of a slice only partly, as here. Leg-1 part: six parts, 11 cells. OK.
- Step 2. Slice deletion: the map on leg 1 is L(w) = w - (w_j / u_j) u for an index j with u_j != 0, followed by
  deleting index j in ALL THREE legs (the file says "deleting one index"; L e_j is in general not zero, so legs 2
  and 3 must drop j as well). With this reading the inequality is correct (proof recorded in the auditor revision
  of ORDER3_CONDITIONAL_CLAUDE.md, run 35). Removing e2, e8, e10 leaves z, c4, c5, c6, c7. MINOR (wording),
  annotated. OK.
- Step 3. Renaming checked cell by cell. A, B invertible (flattening ranks of <3>; C is 3 x 4 of rank 3).
  E_ii = B Y_i C^T with Y_i in S: correct (sum_i A_{ji} B X_i C^T = E_jj). The row description of Y C^T is correct.
  First item: l_u != 0 forces gamma != 0, t' != 0 and rho proportional to t'; the rho_i = e_i are independent, so
  exactly one such i. Second item: for l_2 (l_u = 0, l_w != 0) gamma = 0 because t' != 0; beta r' = l_w rho_2 != 0;
  the y-row gives alpha s' + beta t' in F r' with beta != 0, a nontrivial relation. Third item: l_1 != 0 has a
  nonzero row among alpha s' + beta t', beta r'. So e_1, e_2, e_3 lie in span(s', t', r') of dimension <= 2. OK,
  valid over every field; the relation uses beta != 0 only.
- Conclusion and the closing section: consistent with the proof. OK.

### Tests

    $ python3 audits/scripts/audit_acyclic_cover.py gadget
    listing agrees; nu_ind (brute force over 2^13 subsets, definition) = 6
    minimum slice cover = 7
    X = [('e4', 'e7', 'p4'), ('e4', 'e13', 'e5'), ('e6', 'p6', 'e5'), ('e6', 'e7', 'p7'), ('e12', 'e13', 'e14')]

audits/scripts/audit_clause_gadget_x.c (gcc -O2; exact test of "X restricts to <3>" over F_p by a method different
from the hand proof and from r818_x5.py: all 3 x 4 matrices C up to scaling and order of rows, all elements of the
slice space up to scaling; modes 1, 2, 3 are positive controls):

    p=2 mode=0 ... row triples=455 triples admitting a restriction to <3>=0
    p=3 mode=0 ... row triples=9880 triples admitting a restriction to <3>=0
    p=5 mode=0 ... row triples=620620 triples admitting a restriction to <3>=0
    p=7 mode=0 ... row triples=10586800 triples admitting a restriction to <3>=0
    p=11 mode=0 ... row triples=521893064 triples admitting a restriction to <3>=0
    controls: mode 1 (three disjoint cells): 8, 27, 125 triples for p = 2, 3, 5; mode 2 (X plus the cell
    c (x) u (x) v): 1 triple for p = 2, 3, 5, 11; mode 3 (X without c5): 4, 9, 25 triples.

So Q(X) <= 2 over F_2, F_3, F_5, F_7, F_11, and c5 (the attachment cell meeting z in leg 2) is necessary for the
obstruction, as the closing section says.

### Verdict

Second AI audit: no gap found (given R199, audited in the same run with no gap). One wording remark on Step 2.
Status stays PENDING AUDIT.

## Pass 2: 2026-12-19, run 299

Audited: blob c582dd6496 at HEAD 690f1f2 (the file as left by run 38; shallow clone, the last commit on the file
is not visible). Scope: the whole file (98 lines) read again line by line; statement and proof of R199 in
proofs/COVER_RIGIDITY_CLAUDE.md read for the interface of Step 1. Angle of this pass: Step 3 rederived by a
different argument, tested over non-prime fields (item left by pass 1), and the closing section checked as
mathematics (pass 1 only checked that it was consistent with the proof). NOT reproduced: r572_subrank.py,
r818_x5.py. NOT tested: Q(T) <= 6 for the 13-cell tensor itself (7 x 8 x 9; a complete search is out of reach).

### Findings

- Step 1, interface with R199. R199 takes any decomposition T = T_1 + ... + T_q into parts supported in one slice
  each and Q(T) >= q, and concludes Q(T^(l)) = |I_l| for the sum of the parts of leg l. Here q = 7, |I_1| = 6
  (parts in the leg-1 slices e2, e4, e6, e8, e10, e12) and |I_2| = 1 (c0, c1 in the slice e0 of leg 2). The cell
  c1 lies in the leg-1 slice e12 but belongs to the leg-2 part, which R199 allows (parts, not full slices). So
  Q(T^(1)) = 6 with T^(1) the 11 cells listed. OK.
- Step 2. T^(1) has six leg-1 values; removing the slices e2, e8, e10 (cells c2, c3, c8, c9, c10, c11) costs at
  most three: Q(X) >= 3, and X has three leg-1 values. OK (remark 1 of pass 1 on "deleting one index" stands).
- Step 3, second proof (auditor). With A, B invertible and B (Y C^T) diagonal for all Y in S, the map Y -> Y C^T
  is a bijection of S onto B^{-1} D, so the diagonal entries d_1, d_2, d_3 are independent linear forms in
  (alpha, beta, gamma) and rank(Y C^T) = number of nonzero d_i. As polynomials
  det(B^{-1}) d_1 d_2 d_3 = det M = alpha gamma (beta p + gamma q), p = det[s'; r'; t'], q = det[s'; v'; t'].
  Unique factorisation: the d_i are alpha, gamma, beta p + gamma q up to scalars, and p != 0. At (0, 1, 0) the rank
  must be one, but M(0, 1, 0) has rows t', r', 0 with r', t' independent (p != 0). Contradiction. This proof uses
  the polynomial identity (both sides are determinants of matrices of linear forms, so it holds as polynomials,
  also over finite fields). It agrees with the file's proof: there too the contradiction is that the element
  beta-direction cannot be of rank one unless s', t', r' are dependent. OK over every field.
- Conclusion. OK.
- Closing section "Why it works, and what generalises". ERROR (in a remark, not used by R200): "For an instance
  with m clauses the slice cover number is (sum of cycle halves) + m" is false in general. Minimum slice cover of
  a degree-two support = n - mu(cell graph). If a variable x occurs positively in clause c and negatively in
  clause c', the attachments are at positions 4j + 1 and 4j', at odd distance; matching c and c' to them leaves two
  paths with an even number of vertices on C_x, so mu >= t + 1 and the cover is <= t + m - 1.
  Counterexample: phi = (x1 or x2 or x3) and (not x1 or x4 or x5): n = 26, t = 12, m = 2, cover 13.
  Correct statement: t + ceil(m/2) <= cover <= t + m (mu <= n/2, n = 2t + m; upper bound from the alternating
  matching of the cycles). Consequence for the plan sketched there: the deficiency cover - t is between
  ceil(m/2) and m, not always m. Annotated in place (bracket) and in the auditor note; original text kept.

### Tests

    $ python3 audits/scripts/audit_clause_gadget_pass2.py 2 3 4 5 7 8 9 11 13 16
    q=2 (p=2, k=1): determinant identity 2000 random OK; classes of C admitting a restriction to <3>: mode 0: 0 of 15; mode 1: 4 of 15; mode 2: 1 of 15; mode 3: 8 of 15
    q=3 (p=3, k=1): ... mode 0: 0 of 40; mode 1: 9 of 40; mode 2: 1 of 40; mode 3: 27 of 40
    q=4 (p=2, k=2): ... mode 0: 0 of 85; mode 1: 16 of 85; mode 2: 1 of 85; mode 3: 64 of 85
    q=5 (p=5, k=1): ... mode 0: 0 of 156; mode 1: 25 of 156; mode 2: 1 of 156; mode 3: 125 of 156
    q=7 (p=7, k=1): ... mode 0: 0 of 400; mode 1: 49 of 400; mode 2: 1 of 400; mode 3: 343 of 400
    q=8 (p=2, k=3): ... mode 0: 0 of 585; mode 1: 64 of 585; mode 2: 1 of 585; mode 3: 512 of 585
    q=9 (p=3, k=2): ... mode 0: 0 of 820; mode 1: 81 of 820; mode 2: 1 of 820; mode 3: 729 of 820
    q=11 (p=11, k=1): ... mode 0: 0 of 1464; mode 1: 121 of 1464; mode 2: 1 of 1464; mode 3: 1331 of 1464
    q=13 (p=13, k=1): ... mode 0: 0 of 2380; mode 1: 169 of 2380; mode 2: 1 of 2380; mode 3: 2197 of 2380
    q=16 (p=2, k=4): ... mode 0: 0 of 4369; mode 1: 256 of 4369; mode 2: 1 of 4369; mode 3: 4096 of 4369

(about 2 minutes in total; q = 25, 27 were started and not finished, not claimed.) Method: X restricts to <3> iff
for some surjective C the space S C^T is spanned by three rank-one matrices with independent left factors and
independent right factors; invariant under C -> g C, so C runs over the rank-3 reduced row echelon matrices; all
points of P(S) listed. Mode 0 = X: no restriction over any of the ten fields. Controls: mode 1 (X without c5),
mode 2 (X plus the cell c (x) u (x) v), mode 3 (three disjoint cells) admit restrictions; over the primes the
counts of modes 1, 2, 3 for p = 2, 3, 5 (4, 9, 25; 1; 8, 27, 125) equal those of the pass 1 C program, which
counted by a different method. Field tables for q <= 16 checked for associativity and distributivity.

    $ python3 audits/scripts/audit_clause_gadget_pass2_cover.py
    one clause (the R200 gadget)   cells 13  halves t =  6  m = 1  t + m =  7  minimum slice cover =  7
    x positive and x negative      cells 26  halves t = 12  m = 2  t + m = 14  minimum slice cover = 13
    x positive twice               cells 26  halves t = 12  m = 2  t + m = 14  minimum slice cover = 14
    x, y in opposite signs         cells 26  halves t = 12  m = 2  t + m = 14  minimum slice cover = 13
    three clauses, signs mixed     cells 39  halves t = 18  m = 3  t + m = 21  minimum slice cover = 20
    random formulas (3..5 variables, 1..3 clauses): cover != t + m in 118 of 200; always t <= cover <= t + m

### Verdict

Second AI audit, pass 2: no gap found in R200 (Q(T) = 6 over every field, given R199); second proof of Step 3
recorded; GF(4), GF(8), GF(9), GF(16) now tested. One ERROR in a remark of the closing section (slice cover number
of general instances), with counterexample; annotated, R200 not affected. Status stays PENDING AUDIT. A later pass
should look at: any later file that quotes "cover = t + m" (none found by grep in proofs/ and papers/*.tex today).
