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
