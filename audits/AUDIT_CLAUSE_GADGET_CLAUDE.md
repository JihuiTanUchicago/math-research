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
