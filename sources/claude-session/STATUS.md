# STATUS (one page, as of round 53)

Tags: [proved] ours with proof, [tested] numerics only, [checked] ChatGPT result I verified by
hand, [given] ChatGPT result from rounds I have not seen, [external] outside claim.

## 1. The problem
Z(Omega, Q) = parity of the number of ways to partition N points into edges of a graph
Omega and 4-sets from a family Q. Algebraically: top coefficient of E(Omega) E(Q) over F2.

## 2. When Z is fast (four parameters)
| Parameter | Cost | Status |
|---|---|---|
| Cover number k | 2^k poly | [proved], recognition 2^O(k^2), NP-complete to compute |
| Strength s (Q = sum of s products of quadrics) | 4^s poly | [proved]; FPT recognition [given] |
| Rank-width rho of Omega + Q (Theorem H) | 2^O(rho) poly | [proved] |
| Dual rank-width (Lemma K, uses Omega^-1 on supp Q) | 2^O(rho') poly | [proved] |
Mixed cover + strength: 2^k 5^s [proved]. The four are pairwise incomparable.

## 3. The walls (each parameter is linear on hard instances)
- Theorem D [proved]: s(Q) >= d(Q) (matching depth). On exact-cover instances with a
  solution, s >= n/3.
- Cover: b2 >= 2n/3 on the same instances [tested additivity].
- Theorem E [proved]: s >= half the vertex cover of any point's link graph.
- Theorem I [proved]: on expanding triple systems every tree has a cut of linear rank.
- Theorem J [proved given a standard hardness fact]: Z is parity-P hard even when Q is a sum
  of disjoint monomials. All hardness sits in the interaction of Omega with Q.

## 4. Hardness
- Z is parity-P hard [sketch + tested]. A polynomial algorithm would give NP in RP.
- Mixed strength of graph tensors is NP-complete [checked].
- Ordinary strength is NOT mixed strength: triangle has 1 versus 2 [proved, exhaustive];
  vc/2 <= s <= vc [proved].
- Theorem M [proved]: nu(G) <= s(R_G) <= vc(G) for ordinary strength; equality on
  bipartite graphs. First open case: C_5; graded version settled:
  sigma_gr(C_5) = 3 [exhaustive, 195 million pairs]; non-graded: the case without
  cancellation (W = 0) is excluded [exhaustive]; cancellation case: independent
  forms excluded completely [computer-assisted, rounds 67 and 68]; only dependent forms
  remain (210 classes, 21 up to symmetry).
- THEOREM [computer-assisted, round 69]: s(R_{C5}) = 3 = vc > nu = 2. Strength is not the
  matching number.
- THEOREM K [proved, round 72]: on a triangle-free graph every killer of T_G of dimension
  vc meets every edge triple <u_v, u_w, x_e>; explicit structure.
- Conjecture C: ordinary strength of the graph tensor = least number of stars and triangles
  partitioning the edges. True on 7 small graphs. Would give NP-hardness of strength.

## 5. ChatGPT's condition (E) line
- Bogolyubov density bound, common elimination tau <= 2 Rmax [checked, I supplied the proof].
- Rank-2 elements form a Sidon set under (E) [checked]. Low-rank span is NP-hard in
  general [checked]; under (E): open.
- Product rank: h^2/(2R) for bounded-rank generated spaces [checked]; r^(3/2) via
  filtration [checked given two inputs]; (2/27) r^2 in the full-rank contraction case
  [checked, dependency on the density theorem removed]; universal r^2/62 [given].
- Deterministic compression to O(r^2) dimensions given the factor space [checked].
- Half-support elimination for cubics [checked].
- FPT strength recognition 2^O(r^5), injection theorem [given].

## 6. Outside
- anthropics/formal-math [external]: deterministic counting for k-SAT in 2^o(n), refuting
  ETH; purely asymptotic; says nothing direct about P vs NP. On sparse instances it beats
  all our algorithms asymptotically. Our Theorem G puts our problem in its framework.

## 6b. Caveat (round 73)
The C5 theorem does not yet separate "s = vc" from "s = ceil(fractional vertex cover)".
Theorem M on blow-ups gives exactly the fractional value. NP-hardness needs the integral
one. First decisive test: is s(R_{2 C5}) equal to 6 or 5 (additivity over disjoint unions).

## 7. Open questions, ranked
1. Prove s(a T_G) >= vc(G) for triangle-free G (half of Conjecture C). Gives NP-hardness
   of ordinary strength. Route: a decomposition forces a syzygy sum A'_i B'_i = 0 among the
   a-free parts; ChatGPT's product-rank theory limits such syzygies. Chance 30%, 3 to 6 hours.
2. Is low-rank span (or strength recognition in poly(r)) still hard under condition (E)?
   This is the exact structured-versus-hard boundary. Chance of a clean answer 25%, days.
3. Basis-free rank-width and a native version of the ETH crossing rewrite for Z in
   characteristic 2. Chance of a real theorem 20%, days.
P vs NP itself from this line: under 0.1%. What the line produces is a precise map of where
tractability ends for one algebraic counting problem.

## 8. Update 2026-11-28: C5 + K2
THEOREM (computer-assisted, NOTES 6cr): s(R_{C5+K2}) = 4 = vc. Strength is additive for C5 plus a disjoint edge.
Case tree over the span of the six forms (dims 4, 5, 6) with type lemma, normal forms, linear order tests and fixed-pairing SAT.
Still open: s = vc on all triangle-free graphs versus s = ceil(fractional vertex cover); first separating instance is 2 C5 (20 variables).
[given] ChatGPT line: NP-completeness of sigma (= ordinary strength) with unrestricted factors; additivity with high-rank blocks; 8 <= d(1) <= 10.
With that, the graph-tensor route is a structure question, not the hardness headline.

## 9. Rounds 114 to 138 (9-variable cubics)
- Theorem C (THEOREMS.md): explicit cubic on 9 variables with matching number d = 2 and a-strength >= 3 (90916 SAT instances, double killer enumeration, positive control). First lower bound not given by Theorem M.
- Lemma O (proved): stabiliser dim < n^2 - dim S_t implies strength > t. Conjecture O9: dim S_2(9) <= 80.
- Dead ends: dim Ann_3 as obstruction (special to n = 9; generic value 1 for n >= 10). Hypotheses H, H2 as originally stated were artifacts until Lemma O explained H2.
- Data: syzygy table for A1B1 = A2B2 by rank type (NOTES 6ef); 29% of 9-variable cubics have d <= 2 and slice rank 4.
- Next direction chosen: one cheap round applying Lemma O to graph tensors (stabiliser dims of T_C5, T_C5+K2, T_2C5 against n^2 and the slice-rank-2 bound); expected to be uninformative because structured tensors are symmetric, but it costs one round and decides whether Lemma O helps the main line (s versus vertex cover on triangle-free graphs). If uninformative, go back to the disjoint-edge lemma by hand, using the syzygy table.

## 10. Rounds 139 to 170 (graph tensors: main line)
Proved by hand
- Triangle formula: a T_K3 = (a u1 + u2 u3)(a x2 + x1 u2 + x3 u3); s(R_K3) = 1.
- Monotonicity: s(R_H) <= s(R_G) for subgraphs H (set x_e = 0).
- Bounds: nu(G) <= s(R_G) <= stc(G) (stc = least number of stars and triangles partitioning E).
- Lemma G3: nu <= 2 and stc >= 3 forces a 5-cycle (Tutte-Berge + 5-vertex check).
- THEOREM E: min(s, 3) = min(stc, 3) for every graph. Depends on Theorem A (computer-assisted) and Theorem M [given].
- Splitting Lemma: for any killer K of T_G, (K ∩ U) + pi_X(K) is a killer of the same dimension.
- Theorem S: lambda(T_G) = min over K in F2^V of dim K + rank{u_v ^ u_w mod K}.
- THEOREM L: lambda(T_G) = vc(G). Known-type result (Sawin-Tao antichain lemma; NP-hardness of slice rank, Blaser et al.): no novelty claim (NOVELTY.md part 4).
- Symmetries of T_G: x-shifts, domination/twin shears, path shears, automorphisms (for C5 they account for the whole 20-dim Lie stabiliser).
Computer-assisted
- Theorem D: s(R_house) = 3 (200,340 + 3192 instances). Redundant: follows from Theorem A by monotonicity. Kept as an end-to-end check at n = 11.
- Level-4 obstruction list (all graphs on 7 vertices): minimal graphs with stc >= 4 are C5 + K2 (s = 4, Theorem B), C7, triangular prism, 5-wheel W5.
- Killer orbit data: nine small graphs (dim vc); C5 dim 4: 7291 killers, 3551 primitive, 33 orbits.
Conjectures
- STC: s = stc for all graphs (proved up to level 3; level 4 needs C7, prism, W5). 62%.
- P: the split killer of a decomposable killer is decomposable. PP: a minimal decomposition with pure forms exists. Evidence: K3 (t = 1, exhaustive), K3 + K2 and K4 (t = 2, dim 3), no failures. No proof; grading argument gives 2t products. 45%.
- STC is equivalent to PP + Lemma Q (pure decompositions need t >= stc); cross-cancellation in (S) is the obstacle.
Level-4 counterexample probes (3 pairs; UNSAT proves nothing, SAT would refute STC)
- Variable forms, all 6-variable covering sets x 15 pairings: W5 682 sets: 10215 UNSAT, 15 unknown. C7 679 sets: 10185 UNSAT. Prism 642 sets: about 9285 UNSAT, 15 unknown, about 40 sets left. 0 SAT.
- Wider class (split killers from Theorem S with minimal x-part, adapted basis, 15 pairings): W5 2098 killers: 31424 UNSAT, 16 unknown, 0 SAT. Prism: 2113 candidates cached, not run. C7 not built (29212 subspaces).
- Random pure bases: controls correct (C5, 2 pairs: 1989 UNSAT; 3 pairs SAT); W5 seed 1, 393 killers: 5880 UNSAT.
- Not covered: larger x-parts; most of the 13888 symplectic classes per 6-dim killer; non-split decompositions.
Tools
- sat/kgen is wrong for n <= 5 (agrees with sat/kind at n = 6, 9, 11). Use sat/kind3 (n <= 12, partition option).
- cdcl4 spec: slots (2i, 2i+1) = pair i, slot = variable index or -1 (no form) or -2 (quadric zero); any n.
- Reduction 168 -> 28 structures per 3-dim killer by SL2 on a pair, validated.
Mistakes log
- Theorem D computed for 4 rounds before noticing it follows from monotonicity. Rule: ask 'does it follow?' first.
- Tests that could not fail (2K2, P4 for Conjecture P). Rule: ask 'can this test fail?' first.
- Hypotheses H, H2 (rounds 127 to 132) were artifacts of planted families until Lemma O explained part of H2.
- Miscounts: [11,4]_2 (said 3.2e9, true 8.66e8); '50% no 4-dim killer' (false).

## 11. Milestone, round 200 (2026-11-29)
Level-4 table (graphs with nu = 3, stc = 4):
 C5 + K2      s = 4   Theorem B (computer-assisted lower bound)
 prism        s = 3   Theorems F and F-bis (explicit identities, verified by multiplication): PROVED
 H10, h11a    s = 3   Theorems F', F'' (explicit identities): PROVED
 octahedron   4?      no graded G33 decomposition (rank 3: 177 instances; rank 2: 7560; rank 1 absent): computer-assisted
 W5           4?      no graded G33 decomposition (rank 3: hand proof; rank 2: 83,640; rank 1: 42,840): computer-assisted
 h11b         4?      rank 3 hand proof; rank 2: 14,112 UNSAT; rank 1: 85,848 UNSAT): computer-assisted, no graded G33 decomposition
 C7           4?      no G33 decomposition, free quadrics (253,680 instances): computer-assisted
Hand proofs: Theorem E (min(s,3) = min(stc,3)), Theorem S, Theorem L, Lemma UU, Condition N (rank 3), Lemma Y (all ranks, graded),
 gauge remark (P, Q) -> (M P, M^{-T} Q), Proposition N1, monotonicity, nu <= s <= stc.
Trust gaps: (1) every UNSAT comes from my own solver cdcl4 with no proof logs; (2) Lemma Y assumes graded quadrics, the 6-vertex scans
 leave quadrics free but only try the Y the graded lemma allows; (3) '4?' means only that shape G33 fails: pairs of two U-forms or two
 X-forms, K_U of dimension other than 3, and non-split forms are not excluded (Conjectures P, PP would close this).
Empirical law (5 graphs): s = 3 exactly when some rank-2 killer decomposes (prism 138 of 162, h11a 24 of 84; W5, octahedron, h11b: 0).
Open questions, ranked by value:
 1. Is G33 the only way to reach 3 pairs when stc = 4? (Conjecture P/PP). Would turn every '4?' into a theorem. P(true) about 65 percent;
    P(I prove it in 20 rounds) about 15 percent.
 2. What graph invariant separates {prism, H10, h11a} from {W5, octahedron, h11b, C7}? P(clean answer in 10 rounds) about 30 percent.
 3. How does any of this connect to the user's target (d(1), the 3-SAT reduction, Paper II dichotomy)? Blocked on user input.

## 12. Main line after round 210 (level-4 lower bounds parked)
Correction of perspective: the prism, H10, h11a all contain triangles. On TRIANGLE-FREE graphs stc = vc, and every known value still
satisfies s = vc (C5: 3, C5 + K2: 4, bipartite: nu = vc; C7: no 3-pair decomposition found in any scanned class). So the level-4 work
refuted 's = stc' but NOT the older 's = vc on triangle-free graphs' (old Conjecture C, half). Fractional vertex cover is still not
separated from vc: C7 has 3.5 -> 4, C5 + K2 has 3.5 -> 4. The first separating instance is still 2 C5 (5 versus 6).
Open questions of the whole programme, ranked:
 1. ADDITIVITY: is s(R_{G1 + G2}) = s(R_G1) + s(R_G2)? Decides 2 C5 (6 or 5), hence 's = vc' versus 's = ceil(fractional vc)' on
    triangle-free graphs; with it, k prisms give a linear gap s = 3k < stc = 4k. Relevance: whether strength is an integral
    (NP-hard, cover-like) or fractional (LP, polynomial) parameter on this family. P(progress in 10 rounds) 45 percent. Unblocked.
 2. s >= vc on triangle-free graphs (needs 1 or a new lower-bound technique beyond killers). P 15 percent. Unblocked.
 3. Structured-versus-hard boundary under condition (E): is low-rank span / strength recognition still hard? P 15 percent.
    Partly blocked: depends on ChatGPT's current statements.
 4. Connection of d(1), the 3-SAT reduction for sigma, and Paper II to graph tensors. BLOCKED on user input.
 5. Basis-free rank-width and the characteristic-2 version of the ETH crossing rewrite for Z. P 10 percent. Unblocked, long.
 (Low: finishing the level-4 table; classifying which graphs with triangles have s < stc.)
Chosen: question 1, first for decompositions with pure, graded, COMPONENT-PURE forms (each form lives in one component).

## 13. ADDITIVITY STATUS (round 220)
Question: s(T1 + T2) = s(T1) + s(T2) on disjoint variables? Decisive instance: 2 C5 (6 if additive, 5 if strength follows the
fractional vertex cover).
PROVED (hand): Lemma ADD2: additive whenever no quadric of the decomposition contains a mixed monomial v1 v2 (forms arbitrary).
 Tool: symplectic formulation (only the symplectic form matters); orthogonality of supports; envelope and quotient.
MECHANISM for a possible failure (hand): 'double duty': r crossed pairs serve both components and r' formless pairs of mixed quadrics
 cancel their defect; gain iff s(T1) + s(T2) > r + r'. No gain for r' = 1 (proof). On 2 C5 with star decompositions the defect has
 mixed ranks >= 6 (need <= 2).
TESTED on 2 C5 with 5 pairs, 0 SAT everywhere: graded quadrics, variable forms (covers, mixed killers, 7 and 8 forms): 33,045
 instances UNSAT (with SAT sanity checks at 6 pairs); free quadrics, cover forms: 24 of 75 placements UNSAT, 51 undecided.
 C5 + K3 with 3 pairs, variable forms, free quadrics: 8400 UNSAT.
OPEN: mixed monomials with non-variable forms or non-graded quadrics. No proof of additivity in general. P(additive on 2 C5) about 90 percent.

CORRECTION to sections 12, 13 (round 238): the range for 2 C5 is 4 <= s <= 6, not 5 <= s <= 6. Theorem M gives s >= nu = 4; the value 5
(ceil of the fractional vertex cover) is a competing conjecture, not a proven lower bound. Section 6b's sentence about blow-ups concerns
the strength of the blow-up graphs, not of 2 C5.

## 14. Programme review 2 (round 240)
(a) Rounds 211 to 239 (additivity): hand results: Lemma ADD2, Lemma SPLIT, Proposition DIAG, the symplectic formulation, three types of
 decompositions of a direct sum with explicit identities, s(det_3) = 2 < lambda = 3. Exact results: s(det_3 + det_3') = 4,
 s(det_3 + xuv) = 3 (with C5 + K2 = 4 from before). Corrections: 'lambda additive', 'cover-number form of the conjecture',
 '2 C5 in {5, 6}' (true proven range [4, 6]). Everything is in ADDITIVITY.md.
(b) Marginal value per further round: additivity: low until a lemma moves decompositions onto minimal killers; hand proof of
 s(C5) = 3: low (18+ sub-cases, graded only); level-4 table: low (parked); Flattening Conjecture / ADD-K2: low to medium, no new idea.
(c) Only the user can unblock: ChatGPT's answers to Q1..Q6 of ADDITIVITY.md (could settle additivity, d(1), and whether the 3-SAT
 reduction needs additivity); package installs for a standard SAT solver (would replace home-made verification).
(d) DECISION: pay VERIFICATION DEBT now. Route: independent Python encoder (r219/r240, different from the C generator) -> solver with
 proof logging (sat/cdclp: every learned clause written out) -> independent forward RUP checker (sat/rup.c, 70 lines, unit propagation
 only). Trust then rests on the encoder and the checker, not on the solver. First targets: det_3 + xuv (2744 instances),
 det_3 + det_3' (642), the 392 true-slice instances, then the C5 two-pair exclusion and Theorem B if sizes allow.
 Kill criterion: stop after the instances above, or earlier if proofs exceed about 1 GB or checking exceeds 3 rounds per theorem.
