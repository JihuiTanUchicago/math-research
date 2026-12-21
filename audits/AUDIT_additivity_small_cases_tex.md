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

## Pass 2, 2026-12-21 (audit run 336)

Audited file: papers/additivity_small_cases.tex, blob 55895dd542 before the pass-2 comment lines (the text up to
\end{document} hashes to d9f36695e4, the blob of pass 1: unchanged; only the auditor comment block of run 161 had
been added). Read again completely. Angle of this pass, as asked by pass 1: the strengths of the 11 nonzero classes
at n = 7 WITHOUT SAT, by a program written from the definitions (no code shared with pass 1 or with the author),
and a hand treatment of the rows s(T) <= 1 of R088 / R089. Not in scope, as before: FO, SO, FO3, SO3, FO5, SO5,
the product test, the fixed-form SAT runs, the killer enumerations (rows 26c-18d-1, 26c-18d-2); so the rows
s(T) = 2 of R088 / R089 and all of R090, R091 are NOT re-verified here.

### Findings

**Normal form for one product (new, used by the program).** s(T) <= 1 with independent forms l, m: only
span(l, m) matters, because (al + A)(am + B) = (al + A)(a(l + m) + A + B) (squares vanish). In coordinates
Y0 = l, Y1 = m, y = a complement, write T = Y0 Y1 L + Y0 Q0 + Y1 Q1 (T must lie in (l, m)),
A = alpha Y0 Y1 + Y0 A0 + Y1 A1 + A', B = beta Y0 Y1 + Y0 B0 + Y1 B1 + B'. Then (L), (S) are equivalent to

    B' = Q0,  A' = Q1,  A0 + B1 = L,  Q0 Q1 = 0,  A0 Q0 + B0 Q1 = 0,  A1 Q0 + B1 Q1 = 0,
    A0 B1 + A1 B0 in span(Q0, Q1).

(Compare the coefficients of 1, Y0, Y1, Y0 Y1 in l B + m A and in A B.) This is the paper's FO test at t = 1:
C_0 = Q0, C_1 = Q1 and "(S) modulo (K)" is Q0 Q1 = 0. Consistent with Lemma FO. OK.

**Strengths at n = 7: reproduced without SAT.** For each of the 11 representatives of r491_orbits7.txt:
s <= 1 is decided exactly (all forms l for lambda = 1; all 2667 planes with the normal form above); every positive
answer is checked by expanding (al + A)(am + B) = aT. Upper bound 2: lambda <= 2 for nine classes; for class 9
(024 + 035 + 123 + 156 + 346, the class with stabilizer of order 12096) there is NO killer of dimension <= 2, and
the witness is T = x_0 C + T' with s(T') = 1 (two products: (a x_0) C and the product of T'; checked by expansion).
Result: strengths 1, 1, 2, 2, 1, 1, 2, 2, 2, 2, 2 for classes 0 to 10, equal to r491_strength.txt in all 11 rows.
With the mass-formula count of pass 1, "every cubic in at most 7 variables has strength <= 2" and the list of
strengths no longer depend on SAT or on the preprint. Controls: A and B (n = 6) have no one-product
decomposition; 012 + 034 + 135 has lambda = 2 and s = 1.

**Rows s(T) = 1 of R088 / R089: hand proof, valid for every n (auditor remark, not in the paper).**
Claim: if T_1, T_2 are nonzero cubics in disjoint variables then s(T_1 + T_2) >= 2; in particular
s(T + xuv) = 2 = s(T) + 1 whenever s(T) = 1, in any number of variables.
Proof. Suppose s <= 1; the forms span a killer K of dimension <= 2. By SPLIT the reductions vanish (otherwise
c >= 3), so K cap V_i kills T_i != 0 and has dimension >= 1: K = <l_1> + <l_2> with l_i in V_i^*, the two forms of
the product are independent, T_1 = l_1 Q0, T_2 = l_2 Q1 with Q0 != 0 in the variables of a complement of l_1 in
V_1^* and Q1 != 0 in those of a complement of l_2 in V_2^*. The normal form requires Q0 Q1 = 0; but a product of
two nonzero elements in disjoint sets of variables is nonzero (the algebra is the tensor product of the two).
Contradiction. (If lambda(T_1) = 2 there is not even a killer of dimension 2.) QED.
So the only rows of R088 / R089 that need the machinery are those with s(T) = 2 (seven classes at n = 7, two at
n = 6); the paper says the same ("all but one class (and the s <= 1 rows) are excluded by FO/SO/FO3/SO3 alone").
Numerical agreement: class 2 (016 + 235, monomial plus monomial) and B have s = 2.

**Remaining sentences.** Re-read; no new finding. The two MINOR points of pass 1 stand. The statement
"s(T) = 2 implies s(T + xuv) = 3" (the real content of R088 / R089), R090 and R091 remain computer-assisted with
SAT runs that no auditor has reproduced.

### Tests run

    python3 audits/scripts/audit_additivity_small_cases_pass2.py        (0.8 s)
    controls: s<=1(A) = False  s<=1(B) = False  lambda<=2: 2 2
    control: 012+034+135: lambda1 = None  s<=1 = True
    class  0  lambda<=2: 1  s = 1  [verified one-product decomposition]  author 1  agree True
    class  1  lambda<=2: 1  s = 1  [verified one-product decomposition]  author 1  agree True
    class  2  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    class  3  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    class  4  lambda<=2: 2  s = 1  [verified one-product decomposition]  author 1  agree True
    class  5  lambda<=2: 1  s = 1  [verified one-product decomposition]  author 1  agree True
    class  6  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    class  7  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    class  8  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    class  9  lambda<=2: None  s = 2  [s > 1 (no killer of dimension <= 2), verified witness T = l C + T', l = 0b1]  author 2  agree True
    class 10  lambda<=2: 2  s = 2  [s > 1 (exhaustive), s <= lambda = 2]  author 2  agree True
    all agree: True

Limits of the test: negative answers ("s > 1") rest on the normal form above (derived by hand in this pass) and on
the enumeration of planes; positives are verified by expansion; the negatives for A and B agree with the
independent brute-force routine of pass 1. pdflatex was re-run after appending the comment lines (see run log).

### Verdict

Second AI audit: no gap found (pass 2). Strengths of all 11 classes at n = 7 confirmed without SAT; the s(T) = 1
rows of R088 / R089 have a short hand proof for every n. No status changed; nothing appended to the shared files.

For a later pass: the rows s(T) = 2 (s(T + xuv) = 3) without SAT would need an exact two-product search (killers of
dimension <= 4 of a cubic in 9 or 10 variables); R091 likewise. These are the statements of this paper that most
need an independent solver with proof logs.
