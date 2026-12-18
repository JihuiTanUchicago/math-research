# Audit of proofs/HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md

## Pass 1 (2026-12-18, run 262, second AI audit)

Audited file: blob 976173cc04, repository HEAD 3c31a86 (last commit touching the file: 4445e7e). Scope: the
whole file (307 lines, ChatGPT round 62), read line by line, including the JavaScript appendix (read as code
and compared with the proofs statement by statement; executed with node v22.23.5). Rederived by hand: Lemma 1
(induction on prefix length, width and call count of the recursion), Lemma 2 (number of summands of the
residual, Schur complement step), Lemma 3 (equivalence path of good cuts = order, exponent count, transition
matrices), Theorem 4, Theorem 5 and the Corollary. With tests: every lemma and both theorems, through an
independent Python implementation written from the text of the proofs (not a port of the appendix). NOT
audited: the related-work paragraph of Section 1 (no paper was opened; no web access in unattended runs, a
fetch was not retried, following the run-260 log; none of the citations is used as a premise, Lemma 1 being
self-contained); the priority question; fields other than F_2 (proofs read for a general fixed finite field,
tests over F_2 only); bit-complexity beyond the counts made below.

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR (remarks and test coverage; no statement
changed). The result is an unconditional algorithm under a promise (not a lower bound and not a statement
about P versus NP, as the note says). It also discharges the condition recorded in checklist row 31bf (round
53 was audited "conditional on a whitebox identity test"): Lemma 1 here is that test, with a complete proof
and, this time, a real implementation tested against brute force.

Findings by section:

- Section 1 (model): OK. Restriction preserves width; a product on disjoint variable sets is one program of
  width max(w_p, w_q) (boundary outer product v_p u_q^T); same-order sums are block direct sums (width adds);
  the Boolean-grid evaluation map is a bijection on multilinear polynomials over any field. "Width at most
  w" includes the two boundary vectors, so every prefix flattening rank of a width-w program is at most w.
- Lemma 1: OK. Restated: for A one program with reachable-row bases indexed by prefix assignments X_i, every
  one-step extension (x, b) of a basis address that is dependent gives a true identity
  A|_(x,b) = sum_l c_l A|_(y_l) of residual functions (because it holds for the row vectors). If the same
  identities hold for B and A = B at the final basis addresses, induction on i gives, for every prefix x of
  length i, one coefficient vector with A|_x = sum c A|_y and B|_x = sum c B|_y (y in X_i); at i = n this is
  A = B on the grid. The converse is immediate. Each identity for B is a sum of c - 1 programs of width at
  most w(w + 1) on the remaining variables (direct sum of at most w + 1 restrictions of the same summand, in
  its induced order). Tests T1.
  MINOR 1 (wording): "Handle A = 0 by recursion" is not needed and is not a separate case. What is recorded
  are dependencies among reachable ROW VECTORS (sufficient for the residual identity, not necessary); the
  argument above is valid for every A, zero or not. The only extra case is a zero initial vector, where the
  single identity "A = 0" is recorded at the empty prefix and B = 0 is tested. The appendix removes zero
  summands and merges same-order summands first, which is sound (the count of summands does not increase).
  MINOR 2 (constants, quantified): the width recursion is W_0 = w, W_(i+1) = W_i (W_i + 1), so after c - 1
  levels the width is about w^(2^(c-1)), and the number of leaf calls is at most prod_i (2 n W_i), i.e.
  n^(c-1) times a constant that is doubly exponential in c. In Theorem 5 the identity tests are called with
  up to c + w^2 c^2 summands where c = 2 w^2, i.e. 2 w^2 + 4 w^6 independent orders in the worst case (264 for
  w = 2). Hence "poly(n)" in Theorems 4 and 5 is n^(O(w^6)) with a constant that is a tower in w; correct for
  fixed w as stated, and the note's "hidden constants can be severe" is an understatement. In the executed
  tests the number of distinct orders inside one identity test stays small (at most 7 in the note's run, at
  most 4 in the auditor's), because the algorithm chooses its own orders and they mostly coincide.
- Lemma 2: OK. The residual E = f - L P^(-1) R has at most c + r^2 c^2 summands of width w (restrictions to
  complementary variable sets, concatenated); it vanishes on pivot rows and columns; a nonzero grid point is
  found by n identity tests (a nonzero function on the grid is nonzero on one half); the new minor has
  determinant det(P) E(a, b). The loop stops with "w + 1" when r = w and E != 0. Tests T2.
- Lemma 3: OK. Good-path = order is Nisan's characterisation (necessity: cut the matrix product; sufficiency:
  bases of residual functions, which the last part of the proof makes explicit: pivot rows of a full-rank
  minor are a basis of the row space, transitions are solved on the pivot columns). The search is exhaustive
  with backtracking over the middle cut and calls both halves for each good W, so
  T(d) <= 2^d (poly + 2 T(ceil(d/2))), giving 2^(2k + 2 log k + O(1)) poly = 4^k poly(n). Tests T3.
  MINOR 3 (emphasis): backtracking is essential and is what the count pays for: a good middle cut need not
  lie on any valid order even when the function satisfies the promise (in the Section 7 example 2 of the 8
  good balanced cuts are on no width-3 order, test T4). The proof says "recursing ... whenever W is good.
  Return the concatenation of successful paths or failure", which is correct, but a reader could take it for
  a greedy choice of the first good W.
- Theorem 4: OK. A balanced good cut exists (middle prefix of the promised order); the 2r <= 2w skeleton
  factors are restrictions of f, so each satisfies the promise on at most ceil(k/2) variables whether or not
  S is a prefix of a valid order; 4^(ceil(k/2)) <= 2^(k+1); the output has at most r^2 <= w^2 products of
  width w. Test T4 (forced cut) and T5.
- Theorem 5 and Corollary: OK. A node of height k is the restriction of f to fixed values of the n - k most
  significant variables, hence satisfies the promise; a merge has at most 2 w^2 summands of width w; sum over
  heights of (N / 2^k) 2^k poly(n) = N poly(n); the stack holds at most n + 1 lists of at most w^2 programs.
  The Corollary needs both tables in the same known lexicographic order and reads them one after the other;
  the final enumeration costs N evaluations. Tests T5.
  MINOR 4 (remark, a slightly stronger statement holds): the algorithm is sound off the promise. Every
  output is certified by exact identities (the skeleton identity is accepted only when an identity test
  returns zero; a factor is rebuilt only along an order whose prefix ranks were certified), so on ANY input
  stream it either fails or returns an exact evaluator of the stream. Failure therefore proves that the
  promise is violated; success does not prove the promise (test T6b: 45 of 80 structured 6-variable functions
  with no width-2 order are nevertheless compressed exactly, since the algorithm only needs good balanced
  cuts recursively). This agrees with the note's "need not recognize that promise".
- Section 7 and appendix: the JSON block is reproduced byte for byte by the appendix (node v22.23.5, 4.4 s).
  Code against proofs: `pit` = Lemma 1 (with removal of zero summands and merging of same-order summands),
  `rank` = Lemma 2 (`coeff[j]` is row j of P^(-1), matching f = sum_(j,i) L_j (P^(-1))_(ji) R_i), `order` =
  Lemma 3 search, `rebuild` = transition matrices of Lemma 3, `compress` = Theorem 4, `stream` = Theorem 5
  (variable 0 is the most significant address bit). `basis`/`solve` use the leading bit of each reduced row
  as pivot; correct because each stored row is free of the pivots of the earlier ones. The stream and the
  compression never materialise a truth table, as stated.
  MINOR 5 (test coverage): 37 of the 70 stream cases of the JSON are constant functions (21 identically
  zero, 16 identically one; counted by instrumenting a copy of the appendix), because `randomProgram` draws
  the final vector uniformly (possibly 0 or all-accepting). "verifiedBits: 2016" therefore overstates the
  nontrivial coverage; 33 cases are nonconstant. The pipeline is still exercised by those and by the
  8-variable example.
  MINOR 6 (test coverage): of the 41 identity tests, the 10 planted zero sums [P0, P1, P0, P1] are removed by
  the same-order merging before the cross-order recursion is reached; the only true identity between
  different orders in the note's tests is the parity pair. The auditor's T1 adds 60 planted identities with
  four summands in up to four orders (each accepted, each control rejected), also with the literal recursion
  of Lemma 1 without any merging.
- Section 8: no mathematical content; its items A to G agree with what was audited (C: the stream is read
  once; D: no unproved identity test).

Tests: audits/scripts/audit_streaming_roabp_manuscript_pass1.py (Python 3 standard library, about 20 s).
Independent implementation: restrictions absorbed to the right, products absorbed into the first layer of
the right factor, separate linear algebra, stream with a dictionary stack.

    $ python3 audits/scripts/audit_streaming_roabp_manuscript_pass1.py
    T1 Lemma 1: 120 random sums of 3 programs agree with brute force (118 nonzero); 60 planted identities with 4 programs in up to 4 orders accepted; 60 controls rejected; literal recursion (no grouping) on 49 of them
    T2 Lemma 2: 320 truncated ranks agree with brute-force flattening ranks; skeleton identity exact on all points in the 251 cases with rank <= w
    T3 Lemma 3 search = existence of a width-w order over all permutations: (found, none) per k: {3: (149, 31), 4: (120, 60), 5: (94, 86), 6: (34, 41)} ; rank tests / bound of the proof at most 0.043
    T4 example: minimal width over all orders = 3; rank(S) = 3, predecessors [4, 4, 4, 4]; S reachable by good cuts: False; good balanced cuts 8 of 70, of which on some valid order 6
       forced cut S: exact on 256 points, 7 terms of width <= 3; all 70 balanced truncated ranks agree with brute force
    T5 Theorem 5, hidden random orders, exact on every point: (n, w, cases, weighted, max output terms, max terms entering a merge, constant functions, max number of distinct orders in one identity test)
        (3, 2, 10, False, 3, 6, 3, 1)
        (4, 2, 10, True, 3, 5, 2, 1)
        (5, 2, 6, True, 3, 6, 0, 1)
        (6, 2, 3, False, 1, 2, 2, 1)
        (4, 3, 6, True, 5, 6, 0, 1)
        (5, 3, 4, False, 3, 6, 2, 1)
        (6, 3, 2, True, 5, 12, 0, 4)
       example through the stream: exact on 256 points, 5 output terms, max 10 terms entering a merge (cap 18); identity tests 8790, rank computations 1715, at most 1 distinct-order programs of width <= 930 in one identity test
    T6 random 4-variable functions, w = 2: {'fail': 47, 'exact_on_promise': 13, 'exact_off_promise': 0} (never a wrong evaluator)
       first off-promise success: truth table (x0 least significant index bit) 1100000100000000110000001100000011000000000000010000000000000001 terms 3
    T6b 6-variable functions with a good 3|3 cut, w = 2: {'fail': 19, 'exact_on_promise': 16, 'exact_off_promise': 45} (never a wrong evaluator)
    ALL CHECKS PASSED

Reading of the output. T3 enumerates all permutations, so it tests the equivalence "search succeeds iff a
width-w order exists" on and off the promise. T4 confirms the Section 7 claims about the example (rank 3 at
S = {4,5,6,8}, rank 4 at its four predecessors) and adds: the minimal width over all orders is exactly 3, S
is on no path of good cuts, and the forced compression at S is exact with 7 terms (the note's "forcedTerms:
7"). The stream run of the example makes 1715 rank computations, the same number as the note's JSON
("rank": 1715), from an independently written implementation. Reusable from the script: `LB` (incremental
F_2 basis with combination masks), `nisan` (minimal program of a function in a given order), `pit` with
`literal=True`, `halving`.

Also run: the appendix itself, extracted from the note (`node note.js`, output identical to the JSON block),
and two instrumented copies (count of constant test functions: 37 of 70; histogram of the number of distinct
orders entering the cross-order part of `pit` over the whole test run: {2: 693, 3: 81, 4: 46, 5: 8, 6: 2,
7: 2}). The instrumented copies are not committed (two one-line insertions, described here).

A later pass should look at: a field other than F_2 (the proofs do not use characteristic 2, the code does:
minus is plus, coefficients are masks); a worst-case instance for Lemma 1 where the number of distinct orders
in one identity test is large (to observe the n^(O(w^6)) behaviour rather than infer it); the cited papers
(GKST CCC 2015 for the dependency method, Bhargava et al. for order finding) for the novelty paragraph, by a
human or a session with web access; whether rounds 53 and 61 state the same constants as this consolidation.
