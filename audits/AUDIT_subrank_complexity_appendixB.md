# Audit of Appendix B of papers/subrank_complexity.tex (proof of Lemma F, Theorem thm:lemmaF)

Appendix B is the current proof of Lemma F (LEMMA_F_COMPLETE_CLAUDE.md says the appendix supersedes it;
LEMMA_F_PROOF_CLAUDE.md is the older assembly with the gap A1; LEMMA_F_V2_CLAUDE.md and
APPENDIX_B_RESTRUCTURE_CLAUDE.md are plans and logs). It is audited in slices. Lemma F is the black box behind
Theorem condK, R218 (ii) and most route B files.

Slices: 1 = B.1 to the rank-one case (this pass). 2 = Section B.4 (free cycles, one path, no cross contact, cross
contact, killers, G4) together with the second half of the walk lemma. 3 = Section B.5 (j-cell protection, owner
cycles, 2-cycles with children). 4 = assembly (consistency, killer picks, many rank-2 groups, final verification),
including the forward-reference scheme (i) to (vi) of Section B.0, which must be checked for circularity as a whole.

## Pass 1, 2026-12-05 (run 41): slice 1

Audited text: papers/subrank_complexity.tex at commit 76e0943 (blob aa65837), lines 101 to 120 (statement, outline,
remark on d <= 6: read, the census itself NOT re-run) and lines 185 to 286 (setting, Lemma B-diag, rules (Z)(D)(O)(S),
Lemma B-red, Theorem B-main statement, notation, Section B.0 definitions, typed vectors, B-struct, B-share, B-prop,
B-seg, B-walk, B-rankone). Read completely, every step rederived by hand. NOT audited in this pass: the rule
(R1) to (R3) as a construction and the forward-reference scheme of B.0 (only read); the second half of the proof of
the walk lemma (validity of the orientation, "changes no other constraint", which cites Lemma B-cross); everything
from line 287 on. The author-family review files were not read.

### Findings by statement

- Lemma B-diag: OK. (A is d x d, the first flattening of <d> has rank d; M_p = sum_i (A^{-1})_{p i} E_ii; conversely
  A = D^{-1}.)
- Rules (Z)(D)(O)(S): OK. Rederived: column space of M_p inside span(b_x, b_y); for S_p = {i} and b_x, b_y independent
  a left inverse of [b_x b_y] puts c_x, c_y in the row space <e_i> (Sylvester is not even needed); (S) from one
  nonzero term of det D. MINOR (wording, not changed): (Z) silently uses |S_p| <= 2, which holds because rank M_p <= 2.
- Lemma B-red, components: OK. Vanishing cells: OK (two cells of one group cannot both carry the b-value of x' by
  linearity, and a singleton group cannot lose its cell; the value of the deleted cells does not occur in Z').
- Lemma B-red, singletons: OK, with one MINOR omission. Checked: D'' = D minus row of x's group and column i is
  invertible; a group losing all its cells is impossible; y and w lie in different two-cell groups; row analysis of
  M = b_y c_y^T + b_{y_2} c_{y_2}^T (rows k != i give c_{y_2} on one e_j and supp b_{y_2} in {i, j}; row i gives
  c_y in span(e_i, e_j), and c_y[j] != 0 iff b_{y_2}[i] != 0); t != y_2 by linearity; t = w_2 cannot hurt (covered
  by the invariant or by distinct indices). MINOR: the induction proves "I is a perfect induced matching containing X"
  but does not verify the second half of S(Z, X) for I (no cell of I \ X has a vector proportional to e_k, k an
  index of X), which the next level of the induction uses. It holds: cells of Z'' have no vector on <e_i>; for
  k an index of X \ {x} a vector proportional to e_k restricts to one proportional to e_k, so the invariant of I''
  transfers; the added cells y_2, w_2 have one vector on e_j and the other with support exactly {i, j}, and j
  differs from the indices of X \ {x} (distinct singletons of Z'' have distinct indices). The missing sentence is
  recorded as a comment line after the proof in the tex (no text changed, to avoid conflicts with the research
  session, which edits this one-line paragraph).
  Also noted: S(Z, X) depends on the chosen full restriction (B, C); S(Z'', empty) is Lemma F for the smaller
  support, which is the hypothesis of the lemma. Both readings of "proportional" (zero included or not) work.
- "By Lemma B-red it suffices to prove Theorem B-main": OK. A minimal counterexample is connected, has no singleton
  group, and none of its full restrictions has a vanishing cell; B-main is stronger (it allows vanishing cells).
- Typed vectors: OK (immediate from (Z)). B-struct: OK, all sub-cases of (S1) to (S3) checked, and by exhaustive
  pattern search (below). B-share (a), (b): OK ((a) uses that rank-2 cells are non-vanishing; B-struct).
- "forced ... then exactly one cell is admissible, Lemma B-rankone(1)": OK. (1) covers bad + bad and bad + vanishing
  (the mate of a bad cell is non-vanishing); vanishing + vanishing is excluded by (D); none of this uses that all
  groups have rank one, so the citation of a lemma stated for the rank-one case is legitimate.
- B-prop: OK, including the vanishing and bad cases (the support in the bad case is exactly {i_g, l}).
- B-seg: OK. The argument needs the groups of the walk to be pairwise distinct (true for a path or a simple cycle in
  a graph of maximum degree 2); then an index I_t present at one end of g_t persists to that end of the walk.
- B-walk, first half (no forced group points toward gamma; a rank-2 value is reached only in the exceptional case
  Sigma = {i_p'}, k = 1, g_1 = o_p'): OK. Sigma is nonempty when k >= 1 because g_1 is free. Second half: NOT audited
  (slice 2).
- B-rankone: OK. (2): a cell with both partners picked is non-vanishing and contradicts either "picked cells are not
  bad" or the distinctness of the i_p. (3): an orientation of a path or cycle with forced edges fails only on a
  sub-path with both end groups forced inward (including the case of two forced groups at one value), and the
  propagation of i_p contradicts supp in {i_s, l'}: i_p differs from i_s by (S) and from l' because l' is the index of
  a group of the other type. Tightness is not used in this lemma (confirmed by the test: it holds on all supports).

Verdict of pass 1: second AI audit: no gap found (slice 1 only; two wording-level MINOR remarks). Lemma F as a whole
remains unaudited from line 287 on.

### Tests (audits/scripts/audit_lemmaF_slice1.py, written for this pass, independent of experiments/s22)

Pattern mode: all zero patterns with (Z)(D)(O)(S) on connected linear degree-two supports with two cells per group
(tight or not), every SDR and every type choice; asserts B-struct, B-share(a), B-prop (free, vanishing, bad, forced
source), "exactly one admissible cell", B-seg, first half of B-walk, B-rankone (2) and (3).
Field mode: tight supports with at least one singleton group, every full restriction over F_2; asserts Lemma F and
S(Z, X) for every nonempty X (strong reading: zero counts as proportional).

    $ timeout 110 python3 audit_lemmaF_slice1.py pattern 3 150     (random 150 of the 1824 connected supports, seed 7)
    d 3 connected supports 150 patterns 167394 checks [('forced_source', 75312), ('prop', 476802), ('rankone', 88296),
    ('seg', 4284), ('share_a', 68640), ('struct', 154644), ('walk', 1733760), ('walk_exc', 1848)]
    PATTERN OK                                                      (17 s)
    $ python3 audit_lemmaF_slice1.py pattern 3 40   (before the shuffle was added: the first 40 supports in order)
    patterns 306822 ... PATTERN OK                                  (25 s)
    $ timeout 110 python3 audit_lemmaF_slice1.py pattern 4 3
    d 4 connected supports 3 patterns 468 checks [... ('seg', 96) ... ('walk_exc', 48)]
    PATTERN OK                                                      (40 s, mostly the table of group patterns)
    $ timeout 110 python3 audit_lemmaF_slice1.py field 3
    d 3 {'supports': 331, 'full': 123, 'sols': 51018, 'S_tests': 52086, 'noPIM': 0}
    FIELD OK                                                        (9 s)

Limits, stated plainly: 'pattern 3' without a cap does not finish in 2 minutes; 'pattern 4 40' and 'field 4 400' timed
out (the d = 4 support enumeration and the group-pattern table are too slow in Python); so d = 4 is covered by three
random supports only, and S(Z, X) is tested for d = 3 over F_2 only. The patterns are not reduced modulo the
permutations of the d coordinates, so the pattern counts contain up to d! copies.

### For the next pass (slice 2)

Lines 287 to 374 plus the second half of B-walk. Reuse solutions() and pattern_tests() of the script (they give, for a
support, every labelled reduced solution with types, owners, bad and forced cells); a C port of pair_tuples and of
the join is needed for d = 4, 5, where the owner and killer configurations of Section B.4 first occur. Read the
forward-reference scheme (i) to (vi) again when slice 4 is audited.
