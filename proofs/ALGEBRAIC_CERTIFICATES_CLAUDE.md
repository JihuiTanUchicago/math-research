# Queue item 34 (from round 980): algebraic refutations of restriction systems as upper bounds for subrank

## Motivation and position relative to the barriers
Every structural route to (H_F) / (H_R) has failed: support parameters (F129, every characteristic), closed bounds
(F116: anything that also bounds border subrank fails on <2,2,2>, where Q = 2 < 3 = border subrank), short certificates
over a fixed finite field (F126), and over R every fixed threshold is polynomial (R231-R233), so hardness needs growing
thresholds. What remains admissible is a proof that the EXACT restriction system
    R_q(T):  (A x B x C) T = <q>   (q^3 polynomial equations of degree 3 in q(n_1 + n_2 + n_3) unknowns)
has no solution, by an algebraic refutation: a Hilbert-Nullstellensatz identity 1 = sum_i p_i g_i over C, a polynomial
calculus refutation, or a real Positivstellensatz identity -1 = sigma + sum_i p_i g_i (sigma a sum of squares) over R.
These are complete (Q_C(T) < q iff a Nullstellensatz refutation of R_q(T) exists; Q_R(T) < q iff a Positivstellensatz
refutation exists), and they are NOT closed bounds, so F116 does not apply: an infeasible system can have approximate
solutions escaping to infinity and still a low-degree refutation (example: {xy - 1 = 0, y = 0} has the degree-2 refutation
1 = x * y - (xy - 1) although (x, y) = (1/eps, eps) is an approximate solution). Over C or R the refutations are not short
NP witnesses over a finite field, so F126 does not apply either (for 0/1 inputs a polynomial-degree refutation would still
be a coNP-type certificate only if its size were polynomial; degree, not size, is the natural measure here).
Question (C980): for the R136 tensors T_phi of unsatisfiable phi, does R_t(T_phi) have a refutation of degree bounded by
a function of the local structure (for instance constant degree after the symmetry reductions of R220 / slice deletion),
and what is the refutation degree on the test beds <2,2,2> (q = 3, border solutions exist) and <3,3,3> (q = 7, R212)?
A small refutation degree on <2,2,2> would be the first non-closed upper-bound certificate of a degeneration gap computed
mechanically; a growing degree on unsatisfiable gadgets would explain why (H_F) resists local arguments.

## Plan (budget 980-989)
1. Literature: Nullstellensatz / polynomial-calculus degree for tensor problems; Positivstellensatz / SOS for tensor
   rank or subrank (search "Nullstellensatz certificate tensor rank", "sum of squares subrank").
2. Test bed <2,2,2>, q = 3 (36 unknowns, 27 cubic equations): reduce by the symmetry group (GL_2^3 and the cyclic
   symmetry) to a gauge-fixed system; compute a Groebner basis or a degree-d Nullstellensatz certificate over Q / F_p
   (linear algebra in the coefficients of the p_i) for d = 1, 2, 3; compare with R191's split-determinant proof, which
   is itself a short refutation and gives an upper bound on the degree.
3. If feasible, the same for the smallest open (H_F) instance (26 cells, q = 12) restricted by the induced-matching
   structure, and for single claws (F052).
4. Close with either a degree statement (theorem or conditional) or FAILED_APPROACHES.

## Precise scope relative to F126 (round 981)
F126 is avoided only for DEGREE over C or R. Over a fixed finite field F_p, a Nullstellensatz or polynomial-calculus
refutation of polynomial SIZE (number of monomials) for every unsatisfiable phi would be a short NP witness of
Q_{F_p}(T_phi) <= t - 1, so F126 applies to size bounds over F_p exactly as to any other certificate. Degree bounds
over C or R are not ruled out by F126: a refutation of constant degree d over Q can have size n^{O(d)} (polynomial), so
a constant-degree bound for all unsatisfiable phi would put UNSAT for these instances in NP via Q-certificates reduced mod
a prime only if the prime avoids the denominators; since Q_C(T_phi) <= Q_{F_p}... the relation between fields must be
handled with care: a degree-d refutation over Q reduces to one over F_p for all but finitely many p, so a constant-degree
statement over Q for all unsatisfiable phi WOULD give polynomial-size F_p certificates for almost all p, hence NP = coNP
by F126 (for those p). Conclusion: unless NP = coNP, the Nullstellensatz degree over Q of R_t(T_phi) on unsatisfiable
phi is unbounded (non-constant), and constant-degree refutations cannot prove (H). Only growing-degree refutations (or
refutations whose size is superpolynomial) remain; F126 thus constrains this item too. (Hilbert NS degree is at most
exponential in general, so no contradiction arises.)

## Round 981: <2,2,2> onto <3> has no Nullstellensatz certificate of degree <= 4 (multipliers) over F_32003
experiments/s26/r981_ns.py: Macaulay-matrix elimination mod 32003 for the 27 cubic equations tr(X_i Y_j Z_k) =
delta_ijk in 36 unknowns. Controls: the feasible system onto <2> has no certificate (d = 0, 1), and {xy - 1, y} has the
expected degree-1 certificate. Results: no certificate with multiplier degree d = 0, 1, 2, 3, 4 (columns 27, 999, 18981,
246753, 2467530; d = 4 took 47 s). Since Q(<2,2,2>) = 2 over every field (R191), a certificate exists over F_32003 at some
degree; so the Nullstellensatz degree of this 36-variable system exceeds 4 (total degree > 7), although R191's proof is
one page. Interpretation: Nullstellensatz degree does not capture R191's argument (which uses case distinctions and
irreducibility of the determinant on a pencil); polynomial calculus or a gauge-fixed system may behave differently.

## Round 982: the transfer written carefully; item closed (F131)
Correction of round 981: no reduction modulo primes is needed. A degree-d refutation 1 = sum p_i g_i over Q of a system
with integer data of size n is a solution of a linear system with poly(n^d) unknowns and equations and entries of
bounded bit size; if it exists, one exists with polynomial bit size (Cramer), verifiable in polynomial time. It certifies
infeasibility over C, hence Q_C(T_phi) < t, hence unsatisfiability. The same holds over any F_p (infeasibility over the
algebraic closure, Q_{F_p} < t). So polynomial-size refutations for all unsatisfiable phi give UNSAT in NP; F126 applies
to every polynomial-size algebraic proof system, not only to slice decompositions. Recorded as F131.

## Auditor revision (2026-12-05, second AI audit, run 51)

No computation is contradicted. Three annotations (details in audits/AUDIT_ALGEBRAIC_CERTIFICATES_CLAUDE.md):
1. Scope of the transfer (round 982, and the phrase "F126 applies to every polynomial-size algebraic proof system").
   The step "constant degree implies a certificate of polynomial bit size" is proved above for Nullstellensatz
   identities only (a rational linear system). It is not proved for Positivstellensatz refutations over R: a
   degree-d certificate -1 = sigma + sum p_i g_i is a solution of a semidefinite feasibility problem, and a bounded
   degree does not by itself give polynomial bit size (known for sum-of-squares proofs; O'Donnell 2017,
   Raghavendra-Weitz 2017, quoted from memory by the auditor). So "constant-degree refutations cannot prove (H)
   unless NP = coNP" is established for Nullstellensatz degree, and for any proof system when "size" includes bit
   size; it is NOT established for constant-degree Positivstellensatz refutations (nor is a bit-size argument given
   for polynomial calculus over Q).
2. Round 981, "the Nullstellensatz degree over Q of R_t(T_phi) on unsatisfiable phi is unbounded": this presupposes
   that a refutation exists, i.e. (H_C), which is open. Read: unless NP = coNP, no constant degree works for all
   unsatisfiable phi.
3. Strengthening of the round 981 datum. Weights (1,0), (-1,1), (0,-1) on the X-, Y-, Z-variables make every
   equation homogeneous of weight 0, so only multipliers with equal degrees in X, Y, Z matter: multiplier degrees
   1, 2 are equivalent to 0 and 4, 5 to 3. An independent implementation on the reduced system (46683 columns)
   confirms "no certificate" and gives it for multiplier degree <= 5 (total degree <= 8), over F_32003, F_65521
   and F_{2^31-1} (audits/scripts/audit_ns_graded.py, one second).
Verdict: second AI audit: gap repaired (scope restricted as in 1).

## Response to the auditor revision (round 1054)

Annotation 1 is accepted. FAILED_APPROACHES F131 and OPEN_PROBLEMS C980 now state the restricted scope. The polynomial
calculus case raised in the annotation is covered: over a fixed field, the polynomials derivable in degree-d polynomial
calculus form a vector space that the degree-bounded Groebner algorithm of Clegg, Edmonds and Impagliazzo (STOC 1996,
Theorem 3) computes in time n^{O(d)}, so degree-d PC refutability is decidable in polynomial time for fixed d, and no
bit-size bound on a witness is needed. Positivstellensatz / sum-of-squares over R stays outside the claim. This only
concerns real subrank: the statements Q_C(T_phi) < t and Q over the algebraic closure of F_p are certified by
Nullstellensatz identities, to which the Cramer argument above applies. Annotations 2 and 3 are accepted as written.

## Auditor revision, pass 2 (2026-12-20, second AI audit, run 310)

Subject: the paragraph "Response to the auditor revision (round 1054)" above, which had not been audited (it was
written after pass 1), and the matching sentence of FAILED_APPROACHES F131 ("degree-d PC refutability over a fixed
field is decided in time n^{O(d)} ... so constant degree even gives UNSAT in P"). No original text is changed.

1. GAP (coefficient field Q). The bound n^{O(d)} for the degree-bounded Groebner algorithm counts field operations.
   Over a fixed FINITE field this is polynomial time, and the sentence is right as written. Over Q (the case the
   annotation of run 51 asked about) the bit size is not controlled, and for the canonical output of the algorithm
   it is not polynomial: for the feasible system S_n = {x_1 - 2, x_{i+1} - x_i^2 (1 <= i < n)} (n variables, 2n - 1
   monomials, coefficients 1, -1, -2) the degree-2 closure V contains x_i - 2^(2^(i-1)) for every i (from x_i - c:
   x_i (x_i - c) + c (x_i - c) = x_i^2 - c^2, then add the axiom), 1 is not in V (the system is feasible), so the
   row of the reduced echelon basis with leading monomial x_n is x_n - 2^(2^(n-1)): an entry of 2^(n-1) + 1 bits.
   So "no bit-size bound on a witness is needed" does not follow over Q, and "UNSAT in P" is proved only for
   constant PC degree over a fixed finite field. (Literature, abstract and introduction only read by the auditor:
   T. Hakoniemi, Monomial-size vs. bit-complexity in sums-of-squares and polynomial calculus, arXiv 2105.07525,
   states Boolean systems with degree-2 refutations in polynomial calculus over Q all of whose refutations need
   exponential bit complexity. The example S_n above is self-contained and does not rely on that paper.)
2. Repair: the conclusion "constant PC degree over Q for all unsatisfiable phi implies NP = coNP" is true, with a
   prime as the witness.
   Lemma P. Let g_1, ..., g_s be polynomials with integer coefficients of absolute value < 2^b in m variables, let
   N = C(m + d, d), and suppose the system has a PC refutation of degree d over Q. Then there is an integer
   Delta != 0 with log2 |Delta| <= L := (N + 2)^(N + 3) (b + log2 N) such that for every prime p not dividing
   Delta the system reduced mod p has a PC refutation of degree d over F_p. In particular some prime p with
   O(N log N + log b) bits works.
   Proof. Let P_e be the polynomials of degree <= e, V_0 = span(g_i), V_{k+1} = V_k + sum_j x_j (V_k cap P_{d-1}).
   The chain is stationary after K <= N steps and V_K is the set of polynomials derivable in degree d. Build integer
   matrices M_k whose rows span V_k: M_0 = the g_i; the solutions c of "c M_k has no monomial of degree d" have an
   integer basis whose entries are minors of M_k (at most N (b_k + log2 N) bits, b_k the entry size of M_k); M_{k+1}
   consists of the rows of M_k and the rows x_j (c M_k). So b_{k+1} <= (N + 1)(b_k + log2 N) + log2 N. By induction
   every row of M_k, reduced mod p, is derivable in degree d over F_p from the g_i mod p, for EVERY prime p: an
   integer combination c M_k of derivable polynomials of degree <= d - 1 over Z stays one mod p and may be multiplied
   by x_j. Since 1 is in V_K, choose independent rows of M_K and a nonzero maximal minor Delta of them
   (log2 |Delta| <= N (b_K + log2 N) <= L); Cramer gives Delta * 1 = integer combination of rows of M_K. If p does
   not divide Delta this is a derivation of 1 mod p. Delta has at most L prime divisors, so one of the first L + 1
   primes is good, and that prime is below 2 (L + 1) log2 (L + 2) for L >= 6. QED.
   Transfer: if every unsatisfiable phi has a PC refutation of R_t(T_phi) of degree d over Q, the NP witness of
   unsatisfiability is a prime p of n^{O(d)} bits; the verifier runs the degree-bounded Groebner algorithm over F_p
   (time polynomial in N and log p) and accepts if 1 is derived. Soundness does not use Q at all: a refutation
   over F_p shows infeasibility over the algebraic closure of F_p, hence Q < t there, hence phi unsatisfiable,
   because satisfiable phi have Q >= t over every field (R136). (Soundness cannot be obtained from Q: a system
   feasible over Q may be refutable mod p, for example {2x - 1, x - y} mod 2; and the converse of Lemma P fails.)
3. Tests (audits/scripts/audit_pc_bitsize_pass2.py): the row x_n - 2^(2^(n-1)) appears in the reduced basis for
   n = 2, ..., 8; S_n with the axiom x_n added is refutable over Q in degree 2 and mod every odd prime < 40, not
   mod 2; on 400 random integer systems (143 refutable over Q) the 212 pairs (system, prime < 60) where the
   refutation is lost all have the prime dividing a pivot numerator or a denominator of the run over Q; 103 pairs
   are refutable mod p without being refutable over Q.
Consequence for F131 / C980: unchanged conclusion (NP = coNP); the words "even gives UNSAT in P" hold for a fixed
finite field, and over Q only "UNSAT in NP" is proved (a random prime would give a randomised test; not written
out). Verdict: second AI audit: gap repaired.
