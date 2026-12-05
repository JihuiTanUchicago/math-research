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

## Pass 2, 2026-12-05 (run 42): slice 2

Audited text: papers/subrank_complexity.tex at commit b844278 (Appendix B unchanged since pass 1 except the comment
line of run 41), lines 287 to 374: Section B.4 (Lemmas B-toggle, B-onepath, B-nocross, B-cross, B-killer, B-G4 and
the two connecting paragraphs), and the second half of the proof of the walk lemma (line 277). Read completely, every
step rederived by hand from (Z)(D)(O)(S). The statements of (W3), (P1) to (P5), B-killsib and B-many were looked up
only to understand the references; their proofs are NOT audited (slices 3 and 4). The author-family review files were
not read.

Standing limitation: the lemmas of this slice are local. B-onepath, B-nocross and B-cross assume that the "parts"
beside the edge of p are typed paths that can be oriented away from p without a conflict at their far end; this is
(P1) to (P5) of Lemma B-many(c), a forward reference (scheme (ii), (vi) of B.0). So "no gap found" below means: each
lemma follows from its stated or standing hypotheses. Whether the hypotheses are discharged without circularity is
slice 4.

### Findings by statement

- B-walk, second half: OK. Checked: the cell beyond v_k is absent, or the inadmissible cell of a forced type-b group
  (an admissible one would be a forced source, excluded by the first half), or a vanishing type-c cell; the walk
  cannot return to gamma (the index of g_1 would enter Sigma); each newly unpicked cell of g_t keeps its b-value
  uncovered (partner of type b: zero b-vector; of type c: bad or vanishing; of rank 2: the j-cell of p'' with
  g_t = o_p'', unpicked by (R1) because a group with a killer has no cross contact, which I verified directly from
  B-killer(c): b of w-bar has support {i, j}, b of w is on e_i). A vanishing cell is never surrounded (all cells at its
  zero value are vanishing). MINOR (wording): "type b (two different unit vectors: impossible)" and "a type-c cell at
  v_k would make g_k's cell bad" forget vanishing partners; they are harmless. MINOR (wording): "changes no other
  constraint of the construction" is not literally true: the picked cell of g_t can cover the cross-contact value of
  the j-cell of a group p'' with o_p'' = g_t; that cell is kept safe by B-cross and B-G4, so this is a statement about
  the assembly (slice 4), not of this lemma.
- B-toggle: OK. Free case, forced case (directions backward^a forward^b, a = 0 or b = 0), "no cell of C is bad", the
  growth argument, and "o of rank 2 excludes such a cycle" all rederived. Confirmed by test (toggle).
- B-onepath: OK under (P1) to (P3). The compressed step "the nearest edge forced toward p is o" needs that no group
  forced away lies between it and p; that is the two-ends-forced-inward exclusion quoted in the first sentence.
  Auditor addition (remark, verified by hand and by test): when p is one-sided, o is adjacent to p, its inadmissible
  cell is vanishing (not bad), and the value of p covered by o is exactly on e_{j_p}. Hence the forced choice is the
  non-j-cell and agrees with (R1). The lemma does not say this; slice 4 must check that the assembly uses it.
- B-nocross: OK under the same hypotheses. The hypothesis "no cross contact" is used implicitly: without it the
  b-values of p are covered only through H_c', the c-values only through H_b'.
- B-cross: OK. Algebraic part rederived and confirmed by test (cross). Path case (k = 0 contradicts linearity, k >= 1
  the index of the group next to o propagates into Pi_p) and cycle case rederived. The parenthesis on vanishing
  cross contact is correct.
- B-killer: OK, one MINOR. (a): partners of a value of x_r classified correctly (children of r excluded by (S2),
  siblings of r never have a killer because their owner p has rank 2, 2-cycles excluded because r is off the cycles).
  MINOR (statement too strong as written): the last sentence of (a) reads as if the configuration "the edge of o joins
  a value of w-bar to a value of x_r while w shares the other" never occurred. As a zero pattern it does occur, for
  example on the tight support with cells (group, b, c) = (0,0,0) (0,1,1) (1,1,2) (1,3,3) (2,4,2) (2,5,0), vectors
  b_0 = e_0, b_1 = e_1, b_3 = e_2, b_4 = 0, b_5 = e_0, c_0 = e_0, c_1 = c_2 = e_1, c_3 = e_2, indices (1, 2, 0):
  p = group 0, r = group 1, o = group 2 of type b. It occurs only when the cell of o at the value of x_r is vanishing
  or bad (test: 792 occurrences in the d = 3 run, never with that cell admissible), and then that value is uncovered,
  so there is no consequence. With o free the paper's argument applies; with the cell of o at the value of w-bar
  vanishing or bad, B-prop puts j_p into the vector of x_r, impossible. (b), (c): rederived, including "o is free",
  c of w has support {i, j}, the supports of w-bar, and that o is an isolated edge of its graph (both its values lie
  in a rank-2 cell), which makes the H_b part of (c) immediate. (d) and "several children": OK.
- B-G4: OK. Both shapes rederived; the three-option argument for two groups is complete (the three options fail
  together only if two cells of one group share a value). MINOR (wording): "sibling j-cells are unpicked" forgets
  killer siblings, whose picked cell is the j-cell; it meets other cells only in the coordinate of o's type, where the
  value of u already lies in two cells, so the conclusion stands. "Affects nothing outside the walk": same remark as
  for the walk lemma. Also checked: a free walk from p to a group p'' with rank-2 owner forces p = o_p'' (this is
  (W3)), so the hypothesis "both owners typed" loses nothing.

Verdict of pass 2: second AI audit: no gap found (slice 2 only; local statements under the standing hypotheses
(P1) to (P5); four wording-level MINOR remarks recorded as one tex comment line before Section B.5; no text changed).

### Tests (audits/scripts/audit_lemmaF_slice2.py, written for this pass; imports the enumerator of slice 1)

Assertions on every pattern, SDR and type choice: toggle, onepath (structural part and the auditor addition), cross
(algebra), killer (a restricted as above, b, c), g4 (shape), and an end-to-end assertion R1: on tight supports a
perfect induced matching exists in which typed groups take admissible cells and rank-2 groups off the owner cycles
follow (R1) with the killer exception (cycle groups unconstrained).

    $ timeout 170 python3 audit_lemmaF_slice2.py 3 600          (600 of the 1824 connected supports, seed 11; about one minute)
    d 3 supports 600 tight 576 patterns 725058
    checks [('R1_tight', 936546), ('cross', 290394), ('g4_1', 1920), ('killer', 168), ('killer_a_harmless', 792), ('onepath', 1528908), ('onepath_onesided', 129552), ('toggle_forced', 9444), ('toggle_forced_extra', 480), ('toggle_free', 5280)]
    SLICE2 OK
    exit 0
    $ timeout 150 python3 audit_lemmaF_slice2.py 4 12 1500 any  (12 random supports, at most 1500 patterns each; 105 s)
    d 4 supports 12 tight 12 patterns 4308
    checks [('R1_tight', 4936), ('cross', 3726), ('onepath', 13824), ('onepath_onesided', 528), ('toggle_forced', 604),
    ('toggle_forced_extra', 0), ('toggle_free', 584)]
    SLICE2 OK
    $ timeout 170 python3 audit_lemmaF_slice2.py 4 40 400       (near-perfect matchings: only 24 patterns, all rank one)

The first version of the killer (a) assertion (configuration never occurs) FAILED on the example above; the
assertion was then restricted to "not with an admissible cell of o at the value of x_r", which is what the paper needs.

Limits, stated plainly: d = 3 is one third of the supports; d = 4 is a small sample in which no killer and no G4
configuration occurred (G4 with two groups needs d >= 4 and was never exercised; G4 with one group 1920 times,
killers 168 times, all at d = 3); the R1 assertion never saw a non-tight support with patterns, so it has no negative
control; owner cycles are left unconstrained in R1, so (R2) is untested.

### For the next pass (slice 3)

Section B.5 (B-jcell, B-cycles, B-G1). Then slice 4: B-cons, B-killsib, B-many, and the scheme (i) to (vi). Points
carried forward: (1) where does the assembly use that one-sidedness forces the non-j-cell; (2) "changes no other
constraint" and "affects nothing outside the walk" must be justified by B-cross for the j-cells in cross contact with
a group of the walk; (3) a negative control for R1 on the two non-tight obstructions (4-cell parity support, 6-cell
support); (4) a targeted generator for the G4 two-group shape and for killers at d = 4, 5 (sampling does not reach
them).

## Pass 3, 2026-12-05 (run 43): slice 3

Audited text: papers/subrank_complexity.tex, blob ed6c55df02 (HEAD 317b781; Appendix B unchanged since pass 2 except
the comment line of run 42), lines 377 to 397: Section B.5 (Lemmas B-jcell, B-cycles, B-G1). Read completely; every
step rederived by hand from (Z)(D)(O)(S), Lemmas B-struct, B-share, B-prop, B-seg, B-walk and the definition of a
killer. The statements of (R1) to (R3) were used as definitions. The author-family review files were not read.

Standing limitation (same as pass 2): the three lemmas say which cells are picked and which values must stay
uncovered; they REQUEST orientations of typed walks through (R3). That all requests are compatible (Lemma B-cons(c),
Lemma B-many(b4)) is slice 4 and is not audited here. "No gap found" means: each lemma follows from its hypotheses,
given that non-exceptional typed walks can be oriented away from the values named.

### Findings by statement

- B-jcell: OK, one MINOR (presentation). Checked: Pi_p = {i_p, i_r} has no typed index, so the walk lemma applies at
  both values of x; an exceptional walk needs Sigma = {i_r} and o_r typed of the type of the walk's graph, hence at
  most one value (the two values of x lie in different graphs); rank-2 partners by B-share(b): r (its i-cell),
  siblings (their j-cells), no child (S2), no 2-cycle (p is off the cycles); no cross contact (it would be o_p = r).
  Case r off the cycles: alpha covered forces alpha shared with w_r and r on w_r; then beta is not at w_r
  (linearity); an exceptional walk at beta lands on a value v_1 of r whose vector contains i_r. On w-bar_r: since beta
  and v_1 are in one coordinate, alpha is in the other, the vector of w_r there is exactly e_{i_r}, and (S1) puts the
  vector of w-bar_r at v_1 on {j_r}: contradiction, as claimed. On w_r: this is literally the definition of a killer
  (o_r free because the walk consists of free groups; r has a typed owner, so it is off the cycles), so (R1) makes r
  take w-bar_r. Case r on a cycle of length >= 3: r takes its non-i-cell, so w_r is unpicked; o_r has rank 2, so no
  walk is exceptional; the only picked rank-2 cell that can meet x is the j-cell of the cycle predecessor of r, and it
  shares at most one value with x. MINOR: this last conclusion is not written (the text passes to 2-cycles), and the
  following sentence "Otherwise alpha is shared with w_r and r picks w_r" is true only for r off the cycles.
  Case "no j-cell": OK and in fact vacuous, see the remark.
- AUDITOR REMARK (verified by hand and by test s13): by (S1) a rank-2 group has an i-cell iff it has a j-cell, and
  they are the two cells of the group. So "non-j-cell" is "i-cell" and "non-i-cell" is "j-cell" whenever these exist,
  and a group without j-cell shares no value with any rank-2 group.
- B-cycles (a): OK. Index sets of different cycles are disjoint; forced toward, cross contact, segments and
  exceptional walks all reduce to "an index of a typed group would lie in the index set of the cycle" or "the owner
  of a cycle group has rank 2".
- B-cycles (b): OK. For m >= 3 two planes of the cycle meet only for consecutive groups, in one line. Rederived the
  full list of rank-2 partners of a value of p_t: p_{t+1} (j-cell of p_t with i-cell of p_{t+1}); p_{t-1} and
  off-cycle children of p_t (i-cell of p_t with their j-cells); off-cycle children of p_{t+1}, which are siblings of
  p_t (two j-cells). The text's "j-cells of children" must be read as including the last family (MINOR wording).
  Picks (j-cells) pairwise share nothing; the unpicked i-cell meets picked cells only in the j-cell of p_{t-1}, at
  most one value ((S3): one j-cell; linearity); off-cycle children are unpicked at their j-cells by (R1) (rank-2
  owner, so no killer exception) and their picked i-cells have no vector on e_{j}.
- B-cycles (c): OK. The four-choices-all-share configuration is forced to be p = {(0,0),(1,1)}, p' = {(0,1),(1,0)};
  not tight (sum of the equations of p equals that of p' up to gamma: alpha_0 = alpha_1 after the b- and c-terms
  cancel; the paper's "gamma_0 = gamma_1" depends on the labelling, either way injectivity fails). Negative control
  in the test: 4 patterns at d = 2, all on non-tight supports.
- B-G1: OK. Rederived: both values of a child's j-cell that meet the pair carry vectors exactly on e_i, and the only
  cells of the pair with such a vector are x and y ((S2) for x-bar and y-bar); mixed case impossible (both free values
  in one coordinate); double case gives exactly the six cells listed, and the combination 1+3+6-2-4-5 of the
  equations gives alpha_3 = alpha_2. MINOR: the lemma names an i-cell and a j-cell in both groups; if a group has
  none, no child loses both values, and only the 4-cell pattern can fail.

Verdict of pass 3: second AI audit: no gap found (slice 3 only; local statements, compatibility of the requested
orientations is slice 4; four wording-level remarks recorded as one tex comment line before Section B.6; no text
changed).

### Tests (audits/scripts/audit_lemmaF_slice3.py, written for this pass; imports the enumerator of slice 1)

Assertions are listed in the docstring of the script (s13, jpart, cyc_a, cyc_b, g1, jsafe, rule_all, rule_ex). The
strongest one is rule_all: on a pattern without typed groups, EVERY choice allowed by (R1), B-cycles(b) and the
admissible choices of 2-cycles is a perfect induced matching (asserted on tight and non-tight supports).

    $ timeout 60 python3 audit_lemmaF_slice3.py 2 100000              (all 34 connected supports, 0.2 s)
    d 2 supports 34 tight 32 patterns 3426 rk2only False
    checks [('g1_admissible', 528), ('g1_no_admissible_nontight', 4), ('rule_all', 1312), ('rule_ex_tight', 4232), ('s13', 2728)]
    SLICE3 OK
    $ timeout 280 python3 audit_lemmaF_slice3.py 3 100000             (ALL 1824 connected supports, all patterns; 171 s)
    checks [('cyc_a_typed', 94464), ('cyc_b', 42624), ('g1_admissible', 151488), ('g1_child', 57024), ('jpart', 209088),
    ('jsafe', 198720), ('jsafe_exceptional', 5184), ('rule_all', 157440), ('rule_ex_tight', 2776320), ('s13', 2049696)]
    SLICE3 OK
    $ timeout 250 python3 audit_lemmaF_slice3.py 4 6000 0 rk2         (6000 random supports, ALL patterns with four rank-2 groups; 58 s)
    checks [('cyc_b', 722304), ('g1_admissible', 399312), ('g1_child', 638304), ('g1_no_admissible_nontight', 480),
    ('jpart', 1070496), ('jsafe', 264672), ('rule_all', 1169424), ('s13', 2118528)]
    SLICE3 OK
    $ timeout 200 python3 audit_lemmaF_slice3.py 4 40 3000            (40 random supports, at most 3000 patterns each; 168 s)
    checks [('cyc_a_typed', 636), ('cyc_b', 1536), ('g1_admissible', 642), ('g1_child', 152), ('jpart', 4844), ('jsafe', 5144),
    ('jsafe_exceptional', 112), ('rule_all', 288), ('rule_ex_tight', 32432), ('s13', 30390)]
    SLICE3 OK

(The first output line of the second and fourth run was cut by my `tail`; the check counts are complete.)
Negative control for B-G1 (ad hoc, not archived as a script): the six cells
(0,2,2),(0,3,3),(1,3,4),(1,4,2),(2,2,4),(3,4,3) completed by (2,5,5),(3,6,6): not tight, 24 patterns with four rank-2
groups, every one with a 2-cycle without admissible choice, and the support has no perfect induced matching. So the
obstruction of the lemma is real and the test sees it.

Limits, stated plainly: d = 3 is complete; d = 4 is complete per support only for all-rank-2 patterns, on 6000
random supports of an unknown number; patterns with typed groups at d = 4 are a small sample; owner cycles of length
>= 4 with children, and children of cycle groups with typed grandparents, need d >= 5 and were not exercised;
'jsafe' treats every allowed pick as possible (conservative) and skips owners on 2-cycles (covered by rule_all,
rule_ex and g1); rule_ex is an existence statement and does not test that the orientation requests are compatible.

### For the next pass (slice 4)

Section B.6 (B-cons, B-killsib, B-many) and the scheme (i) to (vi). Carried forward: points (1) to (4) of pass 2,
and (5) Section B.5 issues requests of two kinds: walks from both values of every picked cycle cell and from the
free value of every unpicked cycle cell or child's j-cell; B-cons(c) must cover requests coming from UNPICKED cells
(a non-exceptional walk from a rank-2 value reaches no other rank-2 value, so each walk has one requester: check that
this argument is stated for values of unpicked cells too); (6) in B-jcell the exceptional walk at beta is (W3'):
check that the assembly lets o_r take its cell at v_1 when alpha is covered and r is on w_r without killer... this
cannot happen by the lemma (it would be a killer), but the assembly should say which cell o_r takes when alpha is
uncovered and the walk lands on the picked w_r (then beta is covered, alpha must stay uncovered: is that request
recorded in (R3)?).

## Pass 4a, 2026-12-05 (run 43, same run as pass 3): first half of slice 4

Audited text: same blob (ed6c55df02), lines 404 to 421 (Lemma B-cons, Lemma B-killsib with proofs), lines 426 to 439
(statement of Lemma B-many(a)) and lines 475 to 501 (its proof). Read completely and rederived by hand. NOT audited:
Lemma B-many(b), (c) and their proofs (lines 440 to 472 and 503 onward), the final verification, the scheme (i) to
(vi) as a whole. Where B-cons or B-killsib quote B-many(b4) or (P1) to (P5), the quotation is taken on trust.

### Findings by statement

- B-many(a): OK. Rederived all four cases from "the vectors at the two values of a free typed group agree outside
  its index and one contains it": k = 1 with g_1 = o gives (W3) when i_p lies in S_p'' and (W1) otherwise; g_1 = o_p''
  different from o gives (W3') by symmetry; k = 2 in the straight order forces a zero vector at v_1 (vanishing
  cells, against freeness), in the crossed order the supports of (W2). The four cases are mutually exclusive. "At
  most one maximal free walk from a value of p reaches another rank-2 group" (o typed): all such walks contain o,
  which is on one maximal free walk; if both its ends are at p it is the free cycle {p, o} and reaches nobody else.
- B-cons(a): OK (a killer is defined only for a typed owner; cross contact is o_p by B-share(a)).
- B-cons(b): OK. One-sided: the support argument gives b_x on e_j, so the covered cell is the j-cell. Cross contact:
  the contact cell is the j-cell (B-cross algebra). Cycle with forced groups: o covers the value of the j-cell
  (B-toggle). Killer against one-sidedness: o free against o forced. Killer against cross contact: the i-cell is the
  cell y of B-cross with c_y on e_i, while a killer has c_w[j] != 0 (o free, c of x_r has no j). Killer against G4:
  also immediate from "exactly one of (W1) to (W3')" in B-many(a), since the killer route is a (W3) through o.
- B-cons(c): OK as far as it goes, MINOR wording: "an exceptional walk (a killer route or a walk of Lemma B-G4)"
  omits (W3) walks that are not killer routes; they are maximal free walks with two rank-2 ends as well. The second
  claim (a non-exceptional walk reaches no other rank-2 value) is true by the definition of "exceptional" in B.0
  together with B-many(a). The closing sentence "all requirements hold simultaneously" depends on B-many(b2), (b4)
  for parts with forced groups: slice 30d-2.
- B-killsib(a): OK; the proof can be shortened (comment (2) in the tex file).
- B-killsib(b): OK (alpha lies in w and x_r only).
- B-killsib(c): OK. The shared value is the one whose vector is e_j, i.e. the c-value when o is of type b. Cross
  contact case: o free, either cell allowed by (b), so o avoids the cell at b of x_q. Second sibling q_2: verified
  by hand that its j-cell keeps its c-value uncovered (no forced source: it would be o; not exceptional: the maximal
  free walk through o is the killer route; rank-2 partners there are sibling j-cells, unpicked by (a), and not
  w-bar, whose value is taken by x_q). MINOR: "as in Lemma B-cross" does not say which alternative. Other case: the
  component in the other graph is a path, q is not one-sided there, the walk is not exceptional: OK.
- B-killsib(d): OK (c-value of w-bar: not on the edge of o; rank-2 partners are sibling j-cells; b-value with
  support {i, j}: no rank-2 partner, no cross contact).
- MINOR (terminology): "coordinate of o's type" is the coordinate of the graph of o's type, opposite to the "across
  type" convention of B-share(a).

Verdict of pass 4a: second AI audit: no gap found (B-many(a), B-cons, B-killsib; statements of B-many(b), (c) taken
on trust where quoted; four wording-level remarks as one tex comment line before Lemma B-many; no text changed).

### Tests

Assertions many_a and killer_group added to audit_lemmaF_slice3.py (docstring), new audit_lemmaF_w2_target.py.

    $ timeout 285 python3 audit_lemmaF_slice3.py 3 100000             (all supports, all patterns)
    d 3 supports 1824 tight 1752 patterns 2204592 rk2only False
    checks [... ('killer_group', 576), ('many_a_W1', 5760), ('many_a_W3', 5184), ('many_a_W3p', 5184), ...]   (the others as in pass 3)
    SLICE3 OK
    $ timeout 200 python3 audit_lemmaF_slice3.py 4 400 0 mix3          (biased sample)
    d 4 supports 400 tight 390 patterns 17692 rk2only True
    checks [... ('jsafe_exceptional', 14), ('killer_group', 12), ('many_a_W3', 14), ('many_a_W3p', 14), ('rule_ex_tight', 1960), ...]
    SLICE3 OK
    $ timeout 200 python3 audit_lemmaF_w2_target.py 100000 100000      (363 supports with a fixed b-pattern, 36 s)
    supports 363 patterns 384
    checks [('many_a_W2', 768), ('rule_ex_tight', 384), ('s13', 768)]
    W2 TARGET OK

Limits: (W2) is tested only on that one family (two rank-2 and two free type-c groups, d = 4); killsib(c) (a
sibling's j-cell at the killer pick) has no assertion of its own, only the existence test rule_ex; cons(b) "killer
against one-sidedness" is true by construction of the test (a killer is recorded only with o free).

### For the next pass (slice 30d-2)

Lemma B-many(b0) to (b4), (c), the final verification and the scheme (i) to (vi). Carry-forward points (1) to (6).

## Pass 4b, 2026-12-05 (run 44): second half of slice 4 (item 30d-2)

Audited text: papers/subrank_complexity.tex, blob f1cabdcb81 (HEAD 3c64a7c; Appendix B unchanged since blob
ed6c55df02 apart from the auditor comment lines; the diff 8d4c6b4..3c64a7c touches lines 56 to 70 and 639 only).
Scope, read completely and rederived by hand: statement of Lemma B-many(b), (c) (lines 453 to 484), proofs (b0) to
(b4) and (c) (lines 516 to 586), the final verification (lines 590 to 598: distinct values, no surrounded cell,
vanishing cells) and the forward-reference scheme (i) to (vi) of Section B.0 (line 246) as a whole. The sections
B.1 to B.5 and B-many(a), B-cons, B-killsib were audited in passes 1 to 4a and are used here as audited there.

### Findings by statement

- (b0): OK. The four cases of B-share(b) are exhaustive (the common indices of S_p and S_p'' with i_p != i_p'').
  Child: its owner p is off the cycles, hence so is the child, which follows (R1) without killer. Killer sibling:
  the shared value is the one of w-bar'' whose vector is e_j, i.e. the value in the graph of o's type (checked
  against B-killer(c)); consistent with the last sentence of (c).
- (b1): OK. For "no killer of p''" one endpoint is enough: no endpoint of the edge of o'' is a value of the i-cell
  w'' (a lies in u in p and in o''; a'' lies in u'' != w''; v_1 in two typed cells). MINOR: "the same argument for
  p" holds in (W1), (W2) only; in (W3) the walk may be the killer route of p.
- (b2): OK. Each claim rederived from B-prop: the admissible cell of a forced group carries its index (by (D); the
  other cell is vanishing, or bad with a vector on e_l); both cells inadmissible is impossible (two bad: B-rankone
  (1); one bad and one vanishing: (O) at (l, i) makes the mate non-vanishing; two vanishing: M = 0). f_m pointing
  toward a'': a'' exactly on e_{j_p''} because l is the index of a typed group and i_{g_t} are indices of typed
  groups, none equal to i_p''. No killer of p'': also immediate, since a killer needs o_p'' free. Orientation
  beyond f_1: every run between consecutive forced groups has at most one of them pointing into it; a run entered
  by f_s ends at the unpicked cell of f_{s+1}. OK.
- (b3): OK as a summary of (b0) to (b2). The far end "cell of the other type that vanishes" may have a nonzero
  vector at the shared value (it vanishes through its other vector); it is never picked, which is all that is used.
- (b4): OK. Both-ends-rank-2 walks: an end at a cycle group is impossible (B-seg for two cycle ends; "p'' off the
  cycles" of (a) for a mixed pair). (W1), (W2): the case analysis of B-G4 redone, including cross contact of o (and
  of o'') with the j-cells: with cells Y_1, Y_2 of o'' and X_1, X_2 of o, the choice (Y_1, X_1) works when the
  cross-contact cell of o is X_2, and one of (Y_2, X_2), (Y_1, X_2) works when it is X_1 (the cross-contact cell of
  o'' is at most one of Y_1, Y_2). (W3): redone in all sub-cases (u picked or not, u the i-cell or the j-cell or
  neither); the child's j-cell x_r keeps alpha uncovered unless w is a killer, and then p takes w-bar. The walk
  from alpha itself is a different, non-exceptional walk with the single requester x_r.
- (c), (P1) to (P5): OK as bookkeeping. MINOR: (P1) says "far end is free" where (b3) has two alternatives (free,
  or the forced o pointing toward p).
- Final verification, distinct values: OK. Checked pair by pair: child/owner (the child's shared cell is its
  j-cell: unpicked, a child of a rank-2 group has no killer), siblings (two j-cells: unpicked unless one is a
  killer pick, and then the other is unpicked by B-killsib(a)), cycles (B-cycles(b), (c)), rank-2 against typed
  (the walk from the value of a picked rank-2 cell is oriented away: feasible by B-onepath and B-cons(b) for a typed
  owner, by B-killer(c) for a killer pick, by B-walk otherwise; I checked that a picked non-j-cell of a group with
  rank-2 owner has no exceptional walk: its vectors are not exactly on e_{i_r}).
- Final verification, no surrounded cell: OK. Unpicked typed cells are safe through their own-type value; a
  vanishing cell has a value that is never covered.
- Scheme (i) to (vi): no circularity found. Dependency graph written out by hand: B-many(a) depends on B.1 to B.3
  only; B-walk needs the algebraic first part of B-cross and the killer-versus-cross-contact clause of B-cons(b),
  both pure pattern algebra; the only loop on paper is B-onepath -> (P1) -> (b0, picked case) -> B-killsib(c) ->
  B-onepath, and B-killsib(c) calls B-onepath in the graph not of o's type, where a picked rank-2 cell at a value
  of p does not occur (a killer pick meets siblings only at its e_j-value, which is in the graph of o's type). The
  underlying reason: the picks of rank-2 groups are functions of the pattern, (b0) to (b2) are statements about
  pattern and picks, and orientations are chosen afterwards, walk by walk.
- Carry-forward points: (1) one-sidedness forces the non-j-cell: B-cons(b). (2) "changes no other constraint":
  B-cross (algebra) with B-cons(b), confirmed by the assertion typed_safe. (5) requests from unpicked cells are
  covered by (b4) (only the ends of a maximal free walk request). (6) in B-jcell with r on w_r and no killer, (R3)
  orients o_r away from the picked value, covering beta; alpha is then uncovered (otherwise w_r is a killer).
  (3), (4): see limits below.

Verdict of pass 4b: second AI audit: no gap found (B-many(b), (c), final verification, scheme). Two wording MINOR
and two remarks recorded as one tex comment line before the paragraph "By Lemmas B-cons and B-killsib ..."; no
text changed; the file still compiles (pdflatex, exit 0, no error line).

With this pass every part of Appendix B has been read by the auditor once (passes 1, 2, 3, 4a, 4b): no gap found in
any slice. This is a second AI audit by a session of the same family as the author; it is not the independent
human review that the status PROVEN requires.

### Tests (audits/scripts/audit_lemmaF_slice4b.py, written for this pass; imports the enumerator of slice 1)

Assertions b0, b1, b2_first, b2_pair, b2_last, forced1, typed_safe, rule_ex_all (docstring of the script).
rule_ex_all is stronger than rule_ex of pass 3: EVERY combination of rank-2 picks allowed by the rule extends to a
perfect induced matching with admissible typed cells (tight supports).

    $ timeout 280 python3 audit_lemmaF_slice4b.py 3 100000            (ALL 1824 connected supports, all patterns)
    d 3 supports 1824 tight 1752 patterns 2204592 mode
    checks [('b0_unpicked', 300672), ('b1_W12', 5760), ('b1_W3', 5184), ('b2_first_away', 483840), ('b2_first_is_o', 426240),
    ('b2_last_away', 28800), ('b2_last_toward', 14976), ('b2_pair', 63360), ('forced1', 4752576), ('rule_ex_all', 1903104),
    ('typed_safe', 893952)]
    SLICE4B OK
    $ timeout 170 python3 audit_lemmaF_slice4b.py 4 40 1500 mix60     (40 random supports, biased pattern sample)
    d 4 supports 40 tight 40 patterns 2489 mode mix60
    checks [('b0_unpicked', 1737), ('b1_W3', 6), ('b2_first_away', 159), ('b2_first_is_o', 454), ('b2_last_away', 192),
    ('b2_last_toward', 47), ('b2_pair', 13), ('forced1', 1270), ('rule_ex_all', 1771), ('typed_safe', 1036)]
    SLICE4B OK
    $ timeout 150 python3 audit_lemmaF_slice4b.py w2 100000 100000    (the (W2) family of pass 4a, 363 supports)
    w2 family: supports 363 patterns 384
    checks [('b1_W12', 768), ('rule_ex_all', 384), ('typed_safe', 384)]
    SLICE4B OK

Runs that did not help: 'audit_lemmaF_slice4b.py 4 500 0 mix3' produced 29040 patterns and no check at all (with
this seed the sample had no pattern with a rank-2 group off the cycles and a typed owner); the w2 family with an
unrestricted list of rank-one tuples did not finish in 200 s and was restricted again to free type-c tuples.

Limits, stated plainly. (i) The picked case of (b0) (a killer sibling's j-cell at a value of p) NEVER occurred: it
needs four groups (o, the killer group, its child, the sibling) and was not reached by the d = 4 sample; B-killsib(c)
therefore has only the hand check. (ii) d = 3 is complete; d = 4 is a sample of 40 supports plus one family; nothing
at d >= 5. (iii) rule_ex_all is an existence test for the typed cells; it does not test that the specific
orientations requested by (R3) are the ones that work. (iv) The independent computer verification of Lemma F for
d <= 6 quoted in the remark after Theorem thm:lemmaF (SAT search) was not reproduced (no SAT solver here).

### For a later pass

A targeted family for the killer-sibling configuration at d = 4 (fix the b- and c-pattern of o, q with killer, child
r, sibling p sharing the e_j-value of the killer pick; method of audit_lemmaF_w2_target.py). Then, as a different
angle on the whole appendix: implement (R1) to (R3) literally as an algorithm (static picks, then walk orientations
with the requests) and compare its output with is_pim on all d = 3 patterns and on d = 4 samples.
