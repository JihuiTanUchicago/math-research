# Audit of papers/additivity_small_cases.tex (against proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md rounds 486 to 512, R088 to R091)

## Pass 1, 2026-12-11 (audit run 161)

Audited file: papers/additivity_small_cases.tex, 91 lines, blob d9f36695e4, last modified by commit 884a6be;
repository HEAD at audit time 19887d3. Read completely, line by line.

Scope. The paper is a report: its four registry statements (R088, R089, R090, R091) are computer-assisted and their
sources were audited in runs 53 and 54 (rows 26c-18d-1, 26c-18d-2 of audits/STATUS.md; the SAT-dependent parts were
NOT reproduced there and are NOT reproduced here). This pass checks (a) every sentence of the paper against the
registry rows and the source rounds, (b) the hand statements the paper itself makes (Setting, Lemma SPLIT, "no killer
of dimension <= 3"), (c) by new independent programs: the 6-variable orbit table with strengths, the two stabilizer
orders, Lemma SPLIT on small direct sums, and the completeness of the 7-variable orbit list, which until now rested
on a preprint that nobody in the project has read. Not in scope: FO, SO, FO3, SO3, FO5, SO5, the product test, the
fixed-form SAT runs, the killer enumerations of R090 and R091 (see the earlier rows), compilation aside.

### Findings

**Setting (lines 25 to 31).** OK.
- (x + y)^2 = 0 in F_2[x]/(squares), so linear substitutions of v_1..v_n are automorphisms fixing a; s is
  GL_n(F_2)-invariant. OK.
- Equivalence with (L), (S): (a l + A)(a m + B) = a (l B + m A) + A B because a^2 = 0; an a-part of A or B can be
  moved into l or m and an a-part of l, m is killed by a. Comparing the a-part and the a-free part gives (L) and (S). OK.
- "The forms of a decomposition span a killer": from (L). OK. Two consequences used below and nowhere stated:
  lambda(T) <= 2 s(T), and s(T) <= lambda(T) (take m_k = 0, A_k = 0: then (S) is empty).

**Lemma SPLIT.** OK; the paper gives no proof, the archive proof was audited in run 53. Rederived independently:
put W_i = V_i^* / (K cap V_i). Modulo K cap V_1 + K cap V_2 the two projections of K are injective, so K is the graph
of an isomorphism C_1 -> C_2 of c-dimensional subspaces C_i of W_i, and V^*/K is the amalgamated sum of W_1 and W_2
along C. In Lambda^3 of an amalgamated sum, Lambda^3 W_1 cap Lambda^3 W_2 = Lambda^3 C (choose a basis of C, extend
to W_1 and to W_2; the monomials are a basis). T_1 + T_2 in (K) says that the reductions agree (characteristic 2), so
both lie in Lambda^3 C: both are zero, or both are the same nonzero cubic in the c variables of C, which needs
c >= 3. Test: audit_additivity_small_cases_split.py, all 2825 subspaces of F_2^6 for xuv + x'u'v' and all 29212
subspaces of F_2^7 for each of the 15 nonzero cubics in 4 variables plus xuv: no failure. For xuv + x'u'v' the
killers are: 49 of dimension 2 (all split), 168 = |GL_3(F_2)| graph killers of dimension 3 with nonzero reductions,
441 non-split killers of dimension 3 with zero reductions (shape a = b = c = 1), which is the case of the Remark
after the lemma, and so on (full table in the script output).

**Theorem [R088, R089], data paragraph.**
- Orbit table at n = 6: reproduced by a new C program (flood fill of all 2^20 cubics under the 30 transvections):
  6 orbits, sizes 1, 1395, 54684, 166656, 357120, 468720. OK.
- Strengths 0, 1, 1, 2, 2, 1 in this order: reproduced without SAT. s <= 1 is decided exhaustively (all pairs of
  independent forms l, m; the whole affine solution space of l B + m A = T; test A B = 0; dependent forms reduce to
  lambda = 1), and s <= lambda = 2 for the two remaining orbits. So the orbit of size 468720 has s = 1 and
  lambda = 2, the orbits of sizes 166656 and 357120 have s = 2. OK.
- "11 orbits at n = 7, count from arXiv:2606.28473": GAP in the sense of the audit (an input that nobody could
  check: the preprint is unread, runs 53 and this one; the author's search by random sampling shows 11 classes of an
  invariant, which proves ">= 11", not "= 11"). REPAIRED by computation, no citation needed any more:
  audit_additivity_small_cases_orbits7.c computes, for the 11 representatives of experiments/s22/r491_orbits7.txt,
  the contraction-rank histograms (pairwise distinct, equal to the author's) and the orbit sizes, and checks the mass
  formula: the sizes add up to 2^35 - 1. Hence these 11 are all nonzero orbits. Orbit sizes:
  - degenerate classes (a nonzero vector with zero contraction), from the exhaustive 6-variable table and Gaussian
    binomials: essential dimension 3: [7,3]_2 = 11811; essential dimension 5: [7,5]_2 * 868 = 2667 * 868 = 2314956
    (868 = 54684 / 63); essential dimension 6: three classes, together 127 * (166656 + 357120 + 468720) = 126046992
    (the three rank-6 representatives have distinct histograms and n = 6 has exactly three rank-6 orbits);
  - the six nondegenerate classes, stabilizer orders by exhaustive backtracking over the images of the basis:
    class 3: 73728, class 5: 92897280 (= 64 * |Sp_6(2)|), class 6: 9216, class 7: 688128, class 9: 12096
    (= |G_2(2)|), class 10: 368640; every order divides |GL_7(F_2)| = 163849992929280; orbit sizes 2222357760,
    1763776, 17778862080, 238109760, 13545799680, 444471552;
  - total 34359738367 = 2^35 - 1.
  (Class numbers as in r491_strength.txt.) Remaining dependence of R089: the strengths of the 11 classes and the
  ADD-K2 runs, as in row 26c-18d-1.
- MINOR: "the orbit count 11" means the 11 NONZERO orbits (12 with zero); the registry says so, the paper does not.

**Theorem [R090].** Statement and method agree with the registry row and round 498; reproduced in run 53 (solver-free
counts). Not re-run here.

**Theorem [R091] and proof outline.**
- |Stab(A)| = 120960, |Stab(B)| = 56448: confirmed by orbit-stabilizer from the new orbit computation (A lies in the
  orbit of size 166656, B in the orbit of size 357120). OK.
- "No killer of T_1 + T_2 has dimension <= 3": hand proof (the paper gives none). By SPLIT, if the reductions vanish
  then dim K >= lambda(T_1) + lambda(T_2) = 4 (lambda(A) = lambda(B) = 2: A is in (x_2, x_3), B in (x_0, x_1), and
  lambda = 1 would give s = 1); otherwise c >= 3, so dim K <= 3 forces a = b = 0, c = 3 and T_1 itself would be a
  cubic in 3 variables, a monomial up to GL, of strength 1. OK.
- Numbers 37, 259, 260, 429, "about 2 * 10^4 SAT calls": agree with rounds 504 to 512 and with the registry row. The
  abstract's "all pairs of strength-2 cubics in 6 variables" follows from the theorem by GL_6 x GL_6 invariance and
  the orbit table (exactly two orbits of strength 2). OK.
- No correction of runs 53, 54 is missing from the paper (those runs found no GAP or ERROR beyond the two the author
  repaired, rounds 496 and 510, and Section 4 of the paper reports both).

**MINOR (abstract).** "four instances" is followed by three items (i) to (iii); (i) covers two registry rows (R088,
R089). Wording only.

### Tests run

    gcc -O2 -o orb audits/scripts/audit_additivity_small_cases_orbits.c && ./orb          (1.6 s)
    orbits: 6
    orbit 0 size 1 rep 0x00000 lambda 0  s<=1:1  => s=0
    orbit 1 size 1395 rep 0x00001 lambda 1  s<=1:1  => s=1
    orbit 2 size 54684 rep 0x00014 lambda 1  s<=1:1  => s=1
    orbit 3 size 468720 rep 0x00428 lambda 2  s<=1:1  => s=1
    orbit 4 size 357120 rep 0x00600 lambda 2  s<=1:0  => s=2 (s>1, s<=lambda=2)
    orbit 5 size 166656 rep 0x03160 lambda 2  s<=1:0  => s=2 (s>1, s<=lambda=2)
    total 1048576 (2^20 = 1048576)
    A: orbit 5 size 166656 stabilizer 120960 lambda 2 s<=1:0
    B: orbit 4 size 357120 stabilizer 56448 lambda 2 s<=1:0

    gcc -O2 -o orb7 audits/scripts/audit_additivity_small_cases_orbits7.c && ./orb7      (a few minutes; not timed)
    class  0  hist(rank0,2,4,6)=(15,112,0,0)  degenerate, orbit=11811
    class  1  hist(rank0,2,4,6)=(3,60,64,0)  degenerate, orbit=2314956
    class  2  hist(rank0,2,4,6)=(1,28,98,0)  degenerate, orbit=0 (rank 6: counted in the block 127 * 992496 below)
    class  3  hist(rank0,2,4,6)=(0,13,82,32)  |Stab|=73728  divides:1  orbit=2222357760
    class  4  hist(rank0,2,4,6)=(1,14,112,0)  degenerate, orbit=0 (rank 6: counted in the block 127 * 992496 below)
    class  5  hist(rank0,2,4,6)=(0,63,0,64)  |Stab|=92897280  divides:1  orbit=1763776
    class  6  hist(rank0,2,4,6)=(0,3,76,48)  |Stab|=9216  divides:1  orbit=17778862080
    class  7  hist(rank0,2,4,6)=(0,7,56,64)  |Stab|=688128  divides:1  orbit=238109760
    class  8  hist(rank0,2,4,6)=(1,0,126,0)  degenerate, orbit=0 (rank 6: counted in the block 127 * 992496 below)
    class  9  hist(rank0,2,4,6)=(0,0,63,64)  |Stab|=12096  divides:1  orbit=13545799680
    class 10  hist(rank0,2,4,6)=(0,1,30,96)  |Stab|=368640  divides:1  orbit=444471552
    rank-6 classes among the representatives: 3 (must be 3); their orbits together: 127 * (166656 + 357120 + 468720) = 126046992
    |GL_7(F_2)| = 163849992929280
    histograms pairwise distinct: 1
    sum of orbit sizes = 34359738367
    2^35 - 1           = 34359738367
    equal: 1

    python3 audits/scripts/audit_additivity_small_cases_split.py                         (9 s)
    subspaces of F_2^6: 2825
    xuv + x'u'v': [((2,1,1,0,False),49), ((3,0,0,3,True),168), ((3,1,1,1,False),441), ((3,1,2,0,False),49), ...]
    subspaces of F_2^7: 29212
    all 15 nonzero cubics in 4 variables + xuv, all subspaces of F_2^7: failures 0

    pdflatex papers/additivity_small_cases.tex: compiles, no error.

A first version of the 7-variable program counted the stabilizer of the monomial class element by element (about
1.4 * 10^10 elements) and was stopped after 10 minutes; the degenerate classes are now taken from the 6-variable table.

### Verdict

Second AI audit: no gap found in the hand statements of the paper; second AI audit: gap repaired for the orbit count
behind R089 (completeness of the 11 classes proved by the mass formula; auditor computation, not independently
reviewed). The theorems themselves keep the status of rows 26c-18d-1 and 26c-18d-2: computer-assisted, with SAT runs
that no auditor has reproduced. No status changed. A comment block was appended to the .tex file.

For a later pass: the strengths of the seven s = 2 classes at n = 7 without SAT (s <= 1 is a finite linear-algebra
search like the one in audit_additivity_small_cases_orbits.c, with 21 + 21 unknowns); the SAT-dependent rows.
