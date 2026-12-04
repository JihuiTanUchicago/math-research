# Phase C tenth batch: joint contraction and graph-lift exclusion in case (5,4)

Initial main 32101b7; synchronized 3a5a7863e6bf742f52a8660694317a3218319600 before archive. Read concurrent Q3_CASE_54.md (round 337): slice-only filters are weak, the divided-cube identity and gauge normalization for b≠0 are useful and complementary. This batch treats b=0 only. No general rank-six exclusion or asymptotic lower bound. All results pending independent audit.

## LB32. Completion of the contraction space

Use LB29 and LB31: hypothetical Q3=AC+FG+DE, pure projection of A zero, U4=span(F0,G0,D0,E0) of dimension four supporting a rank-four kernel bivector H4. Choose nonzero λ∈W* annihilating its common linear support; L=ker λ. Write a_i for mixed x_i coefficient of A, c=ι_λ C0, b_i=λ(a_i), B_i=ι_λ T_i. In this batch assume b_i=0 for all i. Thus a_i∈L and B_i=a_i c+V_i, V_i∈U4. Put K=L/<c> (K=L if c=0), D=span of the projected B_i. LB31 gives B0 B1 B2=0 modulo (c), leaving exactly 7914 pairs (λ,c) among 130816.

If dim D=3, the projection of U4 to Λ²K has dimension three or four. In dimension three the image of the nondegenerate alternating H4 has rank two, so D must contain an independent pair with zero product. In dimension four the projected kernel remains nondegenerate. Restriction of its inverse symplectic form to D has a radical line r. Choose A',B' completing r to a basis of D; the pairing of A',B' is one, since the field is binary. Symplectic completion gives H4'=A'∧B'+r∧R, where R lies outside D and rR=A'B'. Conversely this constructs a projected nondegenerate kernel. Thus enumerate seven r and solve linear equations for R, reducing their affine solutions modulo D. Include D itself as a rank-three projection if any independent pair product is zero. This describes ALL possible projected spaces, not all original U4. Exact elimination for the 7914 pairs gives: 3465 excluded, 3636 admit a rank-four completion and have no zero-pair early return, 603 have a zero pair, 210 have dim D=2 (no case of smaller dimension). [Auditor, 2026-12-04: the counts 3465, 3636, 603 come from a zero-pair test that examined only 3 of the 7 planes of D; the correct counts are 3411, 3456, 837. See Auditor revision, item 1.] The nine c=0 pairs are all dimension three.

## LB33. Joint residual cover and graph recovery

The 108 coordinate permutation symmetries used here are obtained by enumerating the 6 permutations of the three W groups and all 6^3 within-group permutations, retaining exactly those preserving the SET of three cubic slices. They preserve the tests and act on (λ,c) by coordinate permutation. For every surviving dim D=3 pair up to these symmetries (104 orbits of 4239 pairs), enumerate all possible projected spaces Ubar as above. This gives 30188 distinct (orbit representative, projected space) records. [Auditor, 2026-12-04: correct values 106 orbits of 4293 pairs and 30198 records; the ten missing records have dim Ubar=3 and are excluded in the Auditor revision, item 2.] The projection to K is implemented by first choosing pivot p of λ and using W=F2 e_p⊕L, then choosing a pivot q of c in the resulting L coordinates and splitting off c. This gives K a fixed coordinate complement.

Since T_i belongs to a_i C0+W U4, its image T_i' on K must belong to a_i' C0'+K Ubar, with ONE common C0'. For each Ubar, quotient the cubics by K Ubar. For each residual target, enumerate all nonzero a_i' and solve the corresponding affine linear equations on C0'; a zero residual may be covered by a_i'=0. Test simultaneous solvability by intersecting the affine systems, with no enumeration cutoff. Of 30188 records, 26649 pass each individual test, 8708 pass the joint test. In the unique c=0 orbit (λ=3, weight nine) none of the 91 projected spaces passes even the individual tests. Thus all c=0 possibilities excluded. In the remaining records c≠0; 8707 have dim Ubar=4, one has dim Ubar=3.

Now lift back through the c direction instead of treating the three a_i' as independent. If dim Ubar=4 choose its basis D0,D1,D2,R where D_i is the image of B_i. If dim Ubar=3 choose D0,D1,D2 and put R=0. In both cases a basis of actual U4 must have the form
$$U_i=D_i+c v_i\ (i=0,1,2),\quad U_3=R+c v_3$$
in the chosen splitting (choose U_i=V_i; in dimension three choose U3 spanning the kernel and v3≠0). Write B_i=D_i+c w_i in that splitting. Necessarily a_i'=v_i+w_i. For each alternating 4×4 coefficient matrix h of rank four with zero projected product, the remaining kernel equation is
$$\sum_{i<j} h_{ij}(v_i D_j+D_i v_j)=0,$$
where D3=R. This is linear in four seven-dimensional vectors v_i. Project its full kernel to the first three vectors, take the translate by (w0,w1,w2), and enumerate ALL a_i' triples. The projected kernel dimensions are 5 to 11. Test joint residual cover again, this time with the actual a_i' triple fixed, including the constraints for zero targets. The executed combined run gives 12790 (projected space,h) records, 1371136 triples, 47096 individually compatible, only 280 jointly compatible in 52 records, across six orbits representing 270 pairs. The sole projected dimension-three record has four possible h, each with 11-dimensional projected graph kernel. All 8192 triples fail the individual tests. Hence no dimension-three record survives.

Finally, for each of the 280 successful triples, solve the linear graph equation for ALL v3. There are 952 graph lifts in total. Embed them into the original W coordinates, and multiply their h relation back to zero (asserted for every graph lift). Since b_i=0, enumerate the 2³ choices of c-components of a_i. The only unknown part of C0 is C_L in Λ²L, because C0=e_p c+C_L. For each graph lift and each choice of the three scalar coefficients, solve the joint linear system
$$T_i+a_i e_p c\equiv a_i C_L\pmod{W U_4}\qquad (i=0,1,2).$$
Exactly 7616 systems, ALL inconsistent. This is a complete exclusion of this subcase at degree one, before higher x-degree conditions; no call to the general nonlinear solver is needed.

**Conclusion.** For any hypothetical (5,4) decomposition and any nonzero λ annihilating U4, if b=0 then c≠0 and dim span of the three B_i modulo c is exactly TWO. Of the initial 130816 (λ,c) pairs for b=0, 210 pairs remain (12 orbits under the 108 symmetries). These have not been decided. All 7704 dimension-three pairs surviving LB31 are excluded. [Auditor, 2026-12-04: as archived, the run did not cover ten projected spaces of dimension three (two whole orbits, 54 pairs, were discarded without test); the statement holds after the supplementary run of the Auditor revision, item 2.] The b≠0 branch and (6,6) case remain open. This count is not a probability or a global completion percentage.

## Interface and next step

Remaining 12 representatives (λ,c,orbit size), with 9-bit masks on y,z,w:
(1,8,54), (1,72,27), (7,56,6), (7,504,3), (9,9,27), (9,64,27), (9,73,27), (63,63,3), (63,448,3), (63,511,3), (73,9,27), (511,63,3).
Need classify projected extensions of a two-dimensional D (up to two new directions), not reuse the three-dimensional completion test incorrectly. For b≠0, round 337's gauge gives C0=B(c*)+a(c*)w for b(c*)=1 with w=ι_λ C0. In W/<w>, this determines C0' and two contraction combinations in U4'. The graph recovery principle may extend to that branch. The other agent's pure-data pipeline remains relevant when a full degree-one compatible tuple survives; none was generated here in the excluded subcase. No proof σ(Q3)=4 yet.

## Reproduction

Actual local runs used Python bitmask elimination and C++ exact GF(2) elimination; rerun combined rank-three/four graph stage produced the same 280 triples and 952 graph lifts. Files in experiments/exterior-lb/phase_c10/ are consolidated from these executed programs; see README and results. They use pilot.py in the parent directory. No randomized test or solver timeout is interpreted as exclusion.

## Owner annotation: frozen research and attribution correction

The user has frozen the entire sigma(Q3) decision. Remaining 12 two-dimensional orbits, b≠0 and rank-six pure kernel cases are retained as historical open cases, not active work. The graph-lift identity of LB33 is the same square-zero extension mechanism as R008 step 5, see [FPT_STEP5_EXTENSION.md](FPT_STEP5_EXTENSION.md), Lemmas X1–X2. It is an application in a different setting, not a newly invented graph-lift technique. Active work: [R034 generalization](R034_GENERALIZATION_01.md).

## Auditor revision (2026-12-04, second AI audit, run 18)

Details: audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md. The hand
arguments of LB32 and LB33 were checked and no gap was found in them. One
ERROR in the archived computation, with consequences for three counts and
for the completeness of LB33; repaired by a supplementary run. The final
statement (Conclusion) is unchanged.

1. (ERROR, counts of LB32.) The text requires "an independent pair with
   zero product" in D. The product PQ depends only on the plane spanned by
   P, Q (squares vanish), so there are 7 planes to test. The archived
   programs (contract.py, function classify; generate.py, function
   completions) test, for each of the 7 lines r, the single pair (a, b)
   chosen to complete r; these 7 pairs span only 3 distinct planes (the
   coordinate planes of the reduced basis of D). Counterexample to the
   archived classification: (lambda, c) = (27, 27) and (222, 30) (masks as
   in the text; orbits of 27 pairs each) are classified as excluded by
   classify, but D contains a plane with zero product (and has no
   rank-four completion), so D itself is a possible projected space. Correct counts for the 7914 pairs, from an
   independent implementation that tests all 7 planes: 3411 excluded (not
   3465), 3456 with a rank-four completion and no zero plane (not 3636,
   nine of them with c = 0), 837 with a zero plane (not 603), 210 with
   dim D = 2 (unchanged, same 12 orbits). Every one of the 837 pairs has
   exactly one zero plane. The four-dimensional completions are not
   affected (the equation rR = A'B' modulo D does not depend on the chosen
   completion): 30085 spaces with c != 0 and 91 with c = 0, as in the
   archive; on six sampled pairs the list of four-dimensional spaces was
   also confirmed by brute force over all R.
2. (GAP repaired, completeness of LB33.) Consequently the archived run
   treated 12 of the 22 projected spaces of dimension three (c != 0, one
   per orbit, 837 pairs); the 10 others were never tested, and two whole
   orbits ((27, 27) and (222, 30), 54 pairs) were discarded as "excluded"
   without any test; the other eight missed records are the spaces D of
   (3, 24), (3, 56), (3, 240), (3, 504), (7, 24), (7, 216), (27, 448),
   (63, 192), whose orbits were tested with four-dimensional spaces only
   (checked by running classify and completions of the archive on the 22
   representatives).
   Correct totals: 106 orbits of 4293 pairs, 30198 records. Supplementary
   run (audits/scripts/audit_lb_phase_c_10_dim3.py, written from the text
   of LB33): for all 22 dimension-three records, the joint residual cover
   and then the graph stage with R = 0, for the four rank-four h with zero
   projected product, both with the requirement v_3 != 0 and without it.
   Result: 2 records pass the joint cover ((27, 128), already in the
   archive, and (27, 448), new); with v_3 != 0 there are 483328 triples,
   168 individually compatible (all in the record (3, 8)), 0 jointly
   compatible; without the requirement 782336 triples, 168 individually
   compatible, 0 jointly compatible. Hence no projected space of dimension
   three survives, and the Conclusion holds as stated. For (27, 128) the
   8192 triples of the archive, all failing the individual tests, are
   reproduced.
3. (Scope.) Reproduced independently: 7914; 108 symmetries; the 12
   remaining orbits; the c = 0 orbit (91 spaces, none passes the
   individual tests); with the auditor's records and the repository
   program cover.cpp: 8707 four-dimensional records pass the joint test,
   in 60 orbits of 2574 pairs. NOT reproduced: the graph stage for the
   8707 four-dimensional records (12790, 1371136, 47096, 280, 952) and the
   7616 final systems; the exclusion of those records rests on the
   archived run only.
4. (Remark.) In the dimension-three case the text requires v_3 != 0 but
   the archived graph stage does not impose it; this only weakens the
   filter, and the exclusion holds either way (item 2).
