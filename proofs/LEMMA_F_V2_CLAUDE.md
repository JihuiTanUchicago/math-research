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
