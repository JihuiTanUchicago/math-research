# Lemma F, version 2: linear proof plan (item 16, from round 899)

Goal: Theorem B-main (every reduced solution on a tight connected support with two cells per group yields a perfect
induced matching) with every case named and proved, no forward references, each lemma tested by a pattern-level
regression checker (experiments/s22/lemmaF_v2_check.py, to be written).

Order of sections (dependencies only point backwards):
1. Setting and rules (Z)(D)(O)(S); reduction (Lemma B-red).
2. Definitions and the rule (R1)-(R3) (current B.0).
3. Local lemmas: typed vectors; structure (S1)-(S3); sharing; propagation; segment.
4. Graph lemmas on H_c, H_b: free-cycle lemma (R216); one-path lemma (with a written proof of the interval claim);
   walk lemma (with a written proof that only cells at the walk's values change status).
5. Typed-owner groups: no cross contact (including G898: both edges on cycles), cross contact (cycle case via R216
   and the forced-arc argument), killers (structural), G4, killer picks (B-killsib).
6. Rank-2 owners and owner cycles: j-cell protection, owner cycles, 2-cycles with children.
7. Many rank-2 groups (lemma, replacing the assembly paragraph): every maximal typed walk between rank-2 values is a
   killer route or a G4 walk; exceptional walks unique per typed group (B-cons(c)); values of other rank-2 groups act as
   path ends because their cells are fixed by (R1)-(R2).
8. Consistency (B-cons) and the final verification: distinct values; no surrounded cell; vanishing cells.
Each lemma gets: statement, proof, and a checker predicate (what is computed on a pattern to test the statement).
Open items: G898; Section 7 as a proved lemma.

## Fallback text (round 901): Lemma F for d <= 6 by computer
Scope (from R155, R160, R173, with the reduction R149): for every field F and every tight support Z with every value
in at most two cells and d <= 6 first-coordinate values, Q(T_Z) = d implies that Z has a perfect induced matching.
Method: by R149 a minimal counterexample is connected and all-pairs (two cells per group) and its full restrictions
have no singleton group and no vanishing cell; every full restriction yields a zero pattern satisfying the four rules
(Z)(D)(O)(S); a SAT search shows that on connected linear two-cell-group supports without a perfect induced matching
the four rules are satisfiable only on non-tight supports: d = 3, 4 (all obstructions; R155/R160), d = 5 (64341
connected linear supports, 43095 without PIM, SAT on 6, none tight; R160), d = 6 (1711989 supports, 1337124 without
PIM, SAT on 60, none tight; R173). The rules use only zero/nonzero information, so the certificate is field-free.
Draft paper sentence: 'For $d\le6$, Lemma~F is verified by computer over every field (Appendix~B.x): ...'.
Caveat: the d = 5, 6 censuses enumerate b-matchings up to the group symmetry; the symmetry reduction needs a written
justification in the paper.
