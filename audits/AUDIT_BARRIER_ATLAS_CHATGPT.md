# Audit of proofs/BARRIER_ATLAS_CHATGPT.md

## Pass 1 (2026-12-16, run 261, second AI audit)

Audited file: blob 5b7b75fb32, repository HEAD 333c5ac. Scope: the whole file (196 lines), read line by line.
The note is a consolidation: its only argument is the locality audit of Sections 1 and 2 (the Williams and
Murray, Williams lower bounds survive arbitrary gates of fan-in (log n)^c); Section 3 is a route table,
Section 4 a list of proposed targets. Audited as a proof and rederived by hand: Section 1 (compilation, common
exponent K, the list of five assertions that must not be identified), Section 2.5 (quantifiers of the final
statement). Audited by reasoning only, against the auditor's recollection of the published proofs, NOT against
the papers: Links A to D of Section 2 (this is a reconstruction of published arguments, and the note says so).
With tests: the compilation and the exponent bookkeeping. Checked against the repository: all 33 commit
anchors of Section 3 and the linked files. Spot-checked only: Section 3 rows R22, R31, R44, R58, R59 against
commit titles, checklist rows and source notes. NOT audited: the other rows of the Section 3 table (each
summarises notes with their own audit rows; no row was compared statement by statement); Williams (2011),
Murray and Williams (2018), Chen (2023), Carmosino et al. (2020), Santhanam (2023): none was opened (no web
access in unattended runs; a fetch was not retried, following the run-260 log). Theorem and lemma numbers
quoted by the note (Williams Lemma 3.1, Theorems 3.2, 4.1; Murray, Williams Theorems 1.2, 1.3, 5.1, Lemma 4.1;
Santhanam Definition 18, Theorem 21, Corollaries 22 to 25) are therefore unverified.

Verdict: second AI audit: no gap found. The statement of Section 2.5 (for each fixed c, NQP and NEXP are not
contained in Loc_c(ACC)) is conditional on the cited Murray, Williams lower bound; the auditor gives below a
derivation that uses that theorem only as a black box in its fixed (k, d, m) form, so the result does not rest
on the link-by-link reconstruction. No GAP, no ERROR, five MINOR (remarks; no statement changed).

Findings by section:

- Section 1, compilation: OK. A gate of fan-in w is an OR of at most 2^w ANDs of w literals: at most
  (w + 2) 2^w gates, three levels (NOT, AND, OR). Expanded size <= S (w + 2) 2^w, depth <= 3 depth. Test T1.
  MINOR 1 (wording): the displayed bound carries an extra factor poly(S, n), which is not needed; "a fixed
  factor" for the depth is 3 (2 if negated inputs are free).
- Section 1, common exponent: OK. log2 of the expanded size is a L + L^c + O(log L) with L = log2 n, which is
  at most L^K for large n exactly when K > max(c, 1) (the term a L is why K > 1 is needed when c < 1). Test T2
  gives the thresholds for six (a, c, K).
- Section 1, the five assertions: OK, and the caution is justified. The auditor checked the second one: if c
  may depend on the language, the compiled exponent K_L depends on the language and a fixed-exponent
  quasi-polynomial lower bound cannot be applied; this is the same quantifier obstacle as for NQP against
  the union of all quasi-polynomial sizes. Also by counting, for c > 1 Loc_c(ACC) contains functions on
  (log n)^c bits of general circuit size about 2^((log n)^c) / (log n)^c, so Loc_c(ACC) is not inside
  polynomial-size general circuits: the quasi-polynomial compilation cannot be improved to polynomial.
- Link A: OK as a statement of the cited SAT algorithm. MINOR 2 (scale): the "locality check" expands gates of
  fan-in (log n)^c where n is the number of inputs of the SAT instance. In the chain of Link D the SAT
  instances have ell = (log n)^p + O(log log n) inputs, n the hierarchy input length, and the local gates of
  the hypothesis have fan-in (log n)^c, about ell^(c/p), which is a power of the number of SAT inputs and not
  polylogarithmic in it. This is harmless: in Links B, C the compilation is done before any SAT call, and the
  circuits handed to the SAT algorithm are ordinary ACC circuits of size 2^((log n)^B) <= 2^(ell^a) once
  p a > B. The local check of Link A is not used by the chain.
- Link B: OK by reasoning. The feature used is that the witness-circuit exponent depends on K only and not on
  the running time of the verifier; this is what allows p to be chosen after B in Link D. The exponents K^3,
  K^4 are quoted, not checked. MINOR 3: "the original IKW version accommodates the quasi-polynomial overhead"
  is asserted, not derived (by the counting remark above the hypothesis NEXP in Loc_c(ACC) gives only
  quasi-polynomial general circuits for c > 1, so the polynomial-size form of the theorem does not apply
  literally). The alternative given in the same sentence (NQP is a subset of NEXP) is complete, so nothing
  depends on it.
- Link C: OK by reasoning. Soundness as described: local consistency of a guessed evaluator on every gate of
  an acyclic fan-in-two circuit forces the true values by induction on the gates; one language (the evaluator,
  in P) fixes depth and modulus.
- Link D: OK by reasoning; order of choices is consistent: c, then K (compilation), then B and the depth and
  modulus d', m' of the evaluator, then a = a(d', m'), then p with p a > B. Nothing chosen earlier depends on p.
  The address length log T + O(log log n) and the hierarchy statement are quoted, not checked.
- Section 2.5: OK. MINOR 4 (shorter proof, removes the dependence on the reconstruction). Black box, in the
  form the note itself quotes: for all k, d, m there is a language in NQP without depth-d MOD_m circuits of
  size 2^((log n)^k) (infinitely many n). Suppose NQP is in Loc_c(ACC), fix K > max(c, 1).
  (i) Circuit evaluation (input: a fan-in-two circuit description of N bits and an assignment) is in P, so it
  has Loc_c(ACC) circuits of some depth d0 and modulus m0; compiled: depth 3 d0, modulus m0, size
  <= 2^((log N)^K) for large N.
  (ii) Any L in NQP has Loc_c(ACC) circuits (its own depth and modulus), hence general fan-in-two circuits of
  size s <= 2^((log n)^K) for large n, with a description of N <= s (2 log s + 3) bits.
  (iii) Hardwire that description into the compiled evaluator: L has depth 3 d0, modulus m0 circuits of size
  <= 2^((log N)^K) <= 2^((log n)^(K^2 + 1)) for large n (test T2b: the last inequality holds from log2 n = 3).
  This contradicts the black box with k = K^2 + 1, d = 3 d0, m = m0. The depth and modulus are those of the
  single evaluator language, exactly the point the note makes in Link C; the exponent k depends only on c.
- Table of 2.5 and the last paragraph: OK (no transfer to NP against general circuits is claimed).
- Section 3: commit anchors: the working copy is a shallow clone (50 commits), so the 33 hashes were resolved
  through the GitHub API: all 33 exist in the repository and their titles carry the round numbers of the
  group they are listed in (rounds 10 to 13, 15 to 17, 18 to 24, 25 to 29, 32 to 37, 38 to 44, 59). The two
  linked notes and MASTER.md, README.md, FAILED_APPROACHES.md exist. Spot checks: R22 (commit cf6e5838
  "refute sublinear-rank hyperplane conjecture by local slice probe"), R31 (checklist row 31a, compiler to
  ceil(log2 n) - c NOT gates), R44 (commit dd6e9e2b), R58 (O(r log |H|) in the round-58 note, own audit),
  R59 (strong automatability of Resolution iff P = NP: the forward direction is the cited theorem, the
  converse is immediate since finding a proof of size <= s given in unary is an NP search problem). The table
  is a summary and adds no claim; its dispositions were not otherwise compared with the notes.
  MINOR 5 (reading of the last row): "LOCAL" and "all links survive" mean fan-in (log n)^c with fixed c only,
  as Section 1 says. The compilation gives nothing for fan-in n^eps (size 2^(n^eps), beyond every
  quasi-polynomial bound), which, as far as the auditor recalls without opening the paper, is the regime of
  the locality barrier of Carmosino et al.; the note's own warning (line 25) covers this, the table row does
  not repeat it.
- Section 4: OK as far as it argues. P != NP implies each of the three uniform noncontainments (the three
  uniform classes are inside P; if NP were inside one of them then NP is in P). "NP not in uniform NC^1 iff
  NP != NC^1": correct since uniform NC^1 is inside NP. The sampling target is the definition used by the
  later rounds 70 to 76 (checklist rows 31bg to 31bl): point mass n^k / 2^n on one fixed solution, exponent d
  independent of b. The remark that uniform sampling and evaluation through the oracle do not solve it is
  correct (a fixed PH language decides F(x) only in time polynomial in a query that would have to be padded
  to length about n^b). Everything attributed to Santhanam's Theorem 21 and Corollaries 22 to 25 is
  unverified here, as in rows 31bi to 31bl.
- Section 5: no mathematical content.

Tests: audits/scripts/audit_barrier_atlas_pass1.py (Python 3 standard library, 0.3 s).

    $ python3 audits/scripts/audit_barrier_atlas_pass1.py
    T1 compilation: 300 random circuits equal on all inputs, depth <= 3d, size bound holds;
       control (one DNF term dropped): output changed in 112 of 214 circuits
    T2 exponents: first L = log2 n from which a*L + log2(w+2) + w <= L^K, w = ceil(L^c)
       a=1 c=0.5 K=1.5: holds for all L > 3 (checked to 1013)
       a=3 c=1 K=1.5: holds for all L > 17 (checked to 1069)
       a=3 c=2 K=2.5: holds for all L > 4 (checked to 1017)
       a=10 c=2 K=2.1: holds for all L > 26 (checked to 1105)
       a=5 c=3 K=3.5: holds for all L > 3 (checked to 1013)
       a=50 c=3 K=3.01: holds for all L > 37 (checked to 1149)
    T2b two-stage bound: language circuit of size s = 2^(L^K), evaluator input N <= s*(2*L^K+3) bits,
       evaluator size 2^((log2 N)^K) <= 2^(L^(K*K+1)) ?
       K=1.5: fails only for L in [2]
       K=2: fails only for L in [2]
       K=3: fails only for L in [2]
       K=4: fails only for L in [2]

(The control of T1 changes the output in only about half of the circuits because random circuits have gates
that do not reach the output; it shows that the equality test is not vacuous.) The tests cover only the
elementary compilation; nothing in Links A to D can be tested numerically.

A later pass should look at: the exact statements in the papers (a human or a session with web access):
Murray, Williams Theorem 1.3 in the fixed (k, d, m) form used by MINOR 4, with "infinitely often" on the
lower-bound side; the easy-witness exponents and their independence of the verifier time; the address length
of the PCP; Williams's treatment of quasi-polynomial size for NEXP; the fan-in regime of the locality barrier
in Carmosino et al. Appendix A.2. Then the Section 3 table row by row against the audit rows of the notes it
summarises (dispositions REFUTED and CIRCULAR first).
