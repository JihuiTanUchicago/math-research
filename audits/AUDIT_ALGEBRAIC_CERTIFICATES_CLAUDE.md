# Second AI audit of proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md (queue item 34, F131)

## Pass 1: 2026-12-05 (recurring audit session, run 51, checklist item 26c-17c)

Audited file: proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md, blob caa618e49b before the auditor revision (last commit
touching it: 321cdcf; HEAD dda46b2). Scope: the whole file (63 lines), read line by line; the record F131 of
FAILED_APPROACHES.md; the script experiments/s26/r981_ns.py (read and re-run). Taken from earlier audits: R191
(Q(<2,2,2>) = 2 over every field, item 26c-2), R136 (satisfiable phi have Q >= t over every field, item 26b).
F126 and F116 are quoted, not audited here.

### Findings

- Completeness statements. OK. Over an algebraically closed field the weak Nullstellensatz gives "infeasible iff
  1 = sum p_i g_i"; over R the real Nullstellensatz for a system of equations gives "infeasible iff
  -1 = sigma + sum p_i g_i with sigma a sum of squares". The example {xy - 1, y} is right: 1 = x * y - (xy - 1),
  multiplier degree 1, and (1/eps, eps) is an approximate solution.
- The system. OK: with rows X_i, Y_j, Z_k of the three restriction matrices read as 2 x 2 matrices, the (i, j, k)
  entry of (A x B x C)<2,2,2> is tr(X_i Y_j Z_k).
- Column counts of round 981. OK: 27 * C(36 + d, d) = 27, 999, 18981, 246753, 2467530 for d = 0, ..., 4.
- The elimination of r981_ns.py. OK. Rows are reduced by leading monomial against a basis with distinct leading
  monomials; the target 1 has the smallest monomial, so 1 is in the span iff the reduction ends at zero. Any total
  order on monomials is admissible for this. Re-run here: d = 3 certificate False (246753 columns, 2 s), d = 4
  certificate False (2467530 columns, 36 s); both controls as stated.
- "A certificate exists at some degree over F_32003": OK by R191 over the algebraic closure.
- Round 981, lines 38 to 45. The paragraph argues through reduction modulo primes and is replaced by round 982 in
  the file itself. MINOR (wording): "the Nullstellensatz degree over Q of R_t(T_phi) on unsatisfiable phi is
  unbounded" presupposes that a refutation exists, that is (H_C), which is open. What the argument gives is: unless
  NP = coNP, no constant d works for all unsatisfiable phi (either some system is feasible or the degree grows).
- Round 982 (the transfer). OK for Nullstellensatz certificates: for fixed d the coefficients of the p_i solve a
  linear system of size n^{O(d)} with entries 0, 1, -1; a solvable rational linear system has a solution of
  polynomial bit size; the identity is checked by expansion; it proves infeasibility over C, hence Q_C(T_phi) < t,
  hence phi unsatisfiable by R136. Over F_p the same with no bit-size question.
- **GAP in scope (repaired by restricting the statement).** The file (Motivation, and the sentence "F126 applies to
  every polynomial-size algebraic proof system") and F131 list Positivstellensatz refutations over R next to
  Nullstellensatz ones and conclude that constant-degree refutations are excluded unless NP = coNP. The Cramer
  argument of round 982 does not cover them: a degree-d Positivstellensatz certificate is a solution of a
  semidefinite feasibility problem, not of a linear system, and a bounded degree does not by itself give a
  certificate of polynomial bit size (this is a known phenomenon for sum-of-squares proofs: O'Donnell 2017,
  Raghavendra and Weitz 2017; quoted from the auditor's knowledge, the papers were not opened; here the variables
  are moreover unbounded, so approximate certificates certify nothing). So:
  (i) "polynomial SIZE, bit size included, implies an NP witness" is true for every proof system and is all that
  F126 needs; (ii) "constant degree implies polynomial size" is proved in the file for Nullstellensatz only;
  (iii) for Positivstellensatz (and, strictly, for polynomial calculus over Q, where the file gives no bit-size
  argument either) the exclusion of constant-degree refutations is NOT established. The conclusion "item closed"
  is a decision of the research session and is not affected as far as Nullstellensatz degree is concerned; the
  sentence of F131 "only superpolynomial-size (growing-degree) refutations remain" should be read with (i) to
  (iii). Annotated in the proof file; one line appended to AUDIT.md.

### Independent computation, and a strengthening that comes for free

Give the X-variables weight (1, 0), the Y-variables (-1, 1), the Z-variables (0, -1). Every equation
tr(X_i Y_j Z_k) - delta_ijk is homogeneous of weight 0. If 1 = sum p_ijk g_ijk, the weight-0 parts of the p_ijk
form a certificate of no larger degree, and a weight-0 monomial has the same degree in X, Y and Z. Hence a
certificate with multiplier degree <= 5 exists iff one exists whose multipliers have tridegrees (0,0,0) and
(1,1,1): 27 + 27 * 12^3 = 46683 columns instead of millions. (So the cases d = 1, 2 equal d = 0, and d = 4, 5 equal
d = 3.) My implementation (different variable numbering, pivot order and primes; standard library):

    $ python3 audits/scripts/audit_ns_graded.py ns
    p = 32003: <1,1,1> -> <2>, multiplier degree 0: certificate False (columns 8, rank 8)
    p = 32003: <1,1,1> -> <2>, multiplier degree <= 5 (positive control): certificate True (columns 72, rank 36)
    p = 32003: <2,2,2> -> <2> (feasible, negative control): certificate False (columns 4104, rank 4076)
    p = 32003: <2,2,2> -> <3>, multiplier degree <= 5: certificate False (columns 46683, rank 46332)  0s
    (the same four lines for p = 65521 and p = 2147483647, same ranks)

Positive control: for <1,1,1> onto <2> the identity 1 = (x_2 y_2 z_1)(x_1 y_1 z_2) - (x_2 y_2 z_2) g_111 - g_222
is a certificate with multipliers of tridegree (1,1,1); the program finds one. Result: the statement of round 981
is confirmed and holds for multiplier degree <= 5 (total degree <= 8) over F_32003, F_65521 and F_{2^31 - 1}.
The next case is multiplier degree 6 (tridegree (2,2,2): 27 * 78^3 columns before using the finer torus of
diagonal gauge matrices and of the scalings s_i t_i u_i = 1); not attempted, it is new data rather than audit.
Remark: non-existence modulo these primes does not by itself exclude a certificate over Q whose denominators are
divisible by all three; the file claims the result over F_32003 only, which is what is verified.

### Verdict

second AI audit: gap repaired (by restricting the scope of the transfer to Nullstellensatz certificates and to
size bounds that include bit size; computations confirmed and extended to multiplier degree 5).

### For a later pass

- F126 itself (FAILED_APPROACHES.md) has no audit file.
- Multiplier degree 6 to 8 for <2,2,2> onto <3> with the full torus grading (a C program).

## Pass 2: 2026-12-20 (recurring audit session, run 310, checklist item 26c-17c)

Audited file: proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md, blob 42c1e30b8c before this revision (95 lines; the 32 lines
after line 63 are the run 51 revision and the response of round 1054). Angle: the response of round 1054 (never
audited) and the F131 scope paragraph of FAILED_APPROACHES.md; the round 982 transfer reread; rounds 980, 981 only
reread, their computations were not re-run (pass 1 did, twice).

### Findings

- Lines 1 to 63 (reread): nothing new. The round 982 Cramer argument is for Nullstellensatz; OK.
- Round 1054, "Annotation 1 is accepted ... Positivstellensatz stays outside the claim": OK.
- Round 1054, polynomial calculus: **GAP for the field Q, repaired.** "Over a fixed field ... decidable in
  polynomial time for fixed d, and no bit-size bound on a witness is needed": true for a fixed finite field. Over Q
  the count n^{O(d)} is in field operations, and the reduced echelon basis computed by the algorithm can have
  entries of 2^(n-1) bits on a system with 2n - 1 monomials and coefficients 1, -1, -2 (the squaring family S_n;
  proof in the proof file, Auditor revision pass 2, item 1). So polynomial time over Q is not established, nor is
  "UNSAT in P" (F131). I do not claim that degree-d PC refutability over Q is not in P; only that the cited
  algorithm does not show it.
- Repair: Lemma P (a degree-d refutation over Q reduces to one over F_p for every prime not dividing one integer
  Delta of at most (N + 2)^(N + 3)(b + log2 N) bits), hence a witness prime of n^{O(d)} bits and verification over
  F_p; soundness from R136 over every field. Full proof in the proof file. The conclusion of F131 and C980 for
  polynomial calculus (NP = coNP) stands. This is the reduction modulo primes that round 981 started and round 982
  dropped as unnecessary; it is unnecessary for Nullstellensatz and needed for PC over Q.
- Points checked in the proof of Lemma P: stationarity within N steps; the set of derivable polynomials equals the
  stable V_K (closure under linear combinations and under x_j on degree <= d - 1); the integer kernel basis by
  minors; derivability of the rows of M_k mod p needs no condition on p (only the last Cramer step does); the
  count of prime divisors (at most log2 |Delta|) and the size of the (L + 1)-th prime.
- Literature: Hakoniemi, arXiv 2105.07525: only the abstract and introduction were read (through a fetch agent);
  the statement quoted in the proof file is the abstract's. Clegg, Edmonds, Impagliazzo 1996 Theorem 3 not opened.

### Tests

    $ python3 audits/scripts/audit_pc_bitsize_pass2.py squaring 8
    n = 2 .. 8: 1 not in V: True; echelon row with leading x_n is x_n - 2^(2^(n-1)): True;
      largest entry of the reduced basis: 5, 9, 17, 33, 65, 129, 257 bits
      (the largest entry sits in a row with a product x_i x_n as leading monomial: 2^n + 1 bits)
      with the extra axiom x_n: refutable over Q in degree 2: True; primes < 40 with no degree-2 refutation: [2]
    $ python3 audits/scripts/audit_pc_bitsize_pass2.py primes 400
    {x^2 - x, 3x - 6}, degree 2: over Q True; primes < 60 without refutation [2, 3]; recorded integers [1, 2, 3]
    {2x - 1, x - y}: over Q False; primes < 60 WITH a refutation: [2]
    random systems: 400, refutable over Q: 143; pairs (refutable over Q, prime < 60 without refutation): 212,
      of which the prime divides no recorded integer (violations of Lemma P): 0;
      pairs (not refutable over Q, refutable mod p): 103

The test checks the finite-exceptional-set form of Lemma P (bad primes divide a pivot numerator or a denominator
of the rational run), not the explicit bound L, which rests on the proof.

### Verdict

second AI audit: gap repaired (round 1054 response: PC over Q; conclusion NP = coNP kept, "UNSAT in P" restricted
to a fixed finite field).

### For a later pass

- Whether degree-d PC refutability over Q is in P at all (a modular or fraction-free algorithm); not needed here.
- FAILED_APPROACHES F131 still carries the words "even gives UNSAT in P" (the auditor does not edit that file).
- As before: multiplier degree 6 to 8 for <2,2,2> onto <3>; F126 has no audit file.
