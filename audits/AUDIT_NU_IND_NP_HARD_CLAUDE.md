# Audit of proofs/NU_IND_NP_HARD_CLAUDE.md (R136, induced matching number of degree-2 tight supports)

## Pass 1, 2026-12-05 (run 33)

Audited blob eccd24ef2a (last commit touching the file: da3af89; HEAD 2d72604).
Scope: the whole file (146 lines), read line by line; self-contained.
NOT in scope: the link to subrank (R201, C642, (H_F)); the author's
scripts experiments/s22/r831_labels.py and r644_sat.py were not read or
run (the tests below are an independent implementation).

Findings by statement

- Header: MINOR (cosmetic, not changed): the "Audit status" block quote
  is inserted in the middle of the sentence "... proved instead of found
  by / computer."
- Lemma 0: OK. One implicit step: the three cells sharing the three
  values of y are pairwise different because the support is linear (two
  cells agree in at most one coordinate); conversely a neighbour shares
  exactly one value, so three neighbours cover the three values. Tested
  against the definition on 300 random sets per formula (239 formulas).
- Construction, distances: OK. Consecutive attachment positions differ by
  3, 4 or 5, also across the wrap-around (4 + eps_0 - eps_{k-1}).
  G(phi) is simple (cycles of length >= 4; one clause edge per
  attachment).
- Lemma 1: OK. d = 3: middle colour outside {a, b}; d >= 4: greedy; for
  k_x = 1 the closed path has d = 4 and the two prescribed colours at the
  attachment are different, so the colouring is proper there. My test
  finds the colouring by backtracking, not by the greedy rule.
- Support Z(phi): OK. Linear, degree 2, cell graph = G(phi).
- Lemma 2: OK. Three facts are used without being stated; all follow from
  "attachments at cycle distance >= 3" (remark added to the proof file):
  (1) no dependent edge g_1(c) occurs in the defining formula of another
  dependent edge (edges at different attachments are different);
  (2) in type (vi) the edge h is free (its ends are at distance 1 and 2
  from a_1, so neither is an attachment);
  (3) no non-attachment cell has two dependent edges (it would be adjacent
  to two attachments, at distance 2), so types (v) and (vi) exhaust the
  private labels.
  Distinctness of the six types of linear forms: rechecked (numbers of
  terms 1, 5, 2, 4, 2, 6; signs; (iii) against (v) by "the pair of cycle
  edges determines the vertex").
- Theorem, satisfiable => nu_ind >= t: OK (attachment in S iff its literal
  is false; both kinds of degree-3 cells checked).
- Theorem, upper bound: OK. Runs: sum (g_i - 1) = 2 d_x; at most
  ceil(g/3) attachments in a run of g vertices; ceil(g/3) <= g - 1 for
  g >= 2; the case s_x = 0 separately; 3 m_S <= sum 2 d_x. The case
  s_x = 1 (one run of 4 k_x - 1 vertices, an arc) is covered by the same
  count.
- Theorem, equality => satisfiable: OK.
- NP-completeness statement: OK (membership by the definition; 3-SAT with
  three distinct variables per clause is the standard form).

Tests: audits/scripts/audit_nu_ind.py (4 min)

    $ python3 audits/scripts/audit_nu_ind.py
    unsat 8 clauses: (104, 48, False, False) 60.1s
     minus clause 0: (91, 42, True, True) 68.7s
     ... (the same line for clauses 1 to 7)
     minus clause 7: (91, 42, True, True) 174.0s
    random formulas (satisfiable, nu_ind = t): {(True, True): 30} 235.3s
    200 larger formulas: support linear of degree 2, Lemma 0 = definition, Lemma 2 labels, generic tightness, satisfying S: all pass 240.4s

Tuples are (cells, t, satisfiable, nu_ind = t). For each of the 39
formulas with exact search: no induced matching of size t + 1 exists, and
one of size t exists iff the formula is satisfiable. The only
unsatisfiable instance tested is the smallest one (all 8 sign patterns on
3 variables, 104 cells): nu_ind < 48 there. Honest limits of the search:
it branches on cells and prunes with independence, with a trivial
path bound, and with the "surrounded cell" condition of Lemma 0 (every
solution found is re-checked with the definition; the negative answers
rely on the necessity direction of Lemma 0, which is tested separately
against the definition). Tightness is tested twice: the labels of Lemma 2
with random integers, and an independent generic solution of the zero-sum
system modulo 2^61 - 1 (injective in each coordinate; the cell equations
are linearly independent in all instances).

Verdict: second AI audit: no gap found. One remark added to the proof
file (the three unstated facts in Lemma 2).

A later pass should look at: more unsatisfiable instances (needs a
faster exact search, in C); the interface with R201 / C642 (which
definition of induced matching and of tight is used there); the wording
"NP-hard order-3 subrank" in the registry row R136 is conditional on C642.

## Pass 2, 2026-12-19 (run 294; checklist row 26b)

Audited blob c0126472d8 (the file with the run 33 auditor revision; 163
lines). Scope: the whole file reread line by line; the upper bound and the
equality case rederived; the two points left by pass 1 (more
unsatisfiable instances; interface with R201). Angle different from
pass 1: nu_ind is computed EXACTLY by an algorithm that does not use the
counting argument of Section 3 (enumeration of the clause cells in S and,
for each other clause, of one attachment outside S; then an exact dynamic
programme on each cycle; 4^m leaves), validated against a search by the
definition on explicit supports.
NOT in scope / not done: the author scripts r831_labels.py, r644_sat.py
(not read or run); C642 and (H_F) (conjectural, not part of this file).
The algorithm relies on Lemma 0 (tested against the definition, A2) and
on the description of the cell graph; it was compared with a search by
the definition only for formulas with 1 or 2 clauses (A1).

Findings by statement

- Lemma 0: OK (with the run 33 remark). 9000 random sets, both outcomes.
- Construction, Lemma 1: OK. Rechecked: d >= 3 between consecutive
  attachments also when both ends of the path are attachments of the same
  kind; k_x = 1 gives a closed path of 4 edges with two different
  prescribed colours at the attachment. The backtracking colouring of the
  script never fails (74 formulas).
- Lemma 2: OK. Labels implemented exactly as written (g = e_{p-1},
  h = e_p; the proof allows either choice): zero sums and injectivity in
  each coordinate on 74 formulas; no dependent edge enters another
  dependent formula.
- Theorem, satisfiable direction: OK.
- Theorem, upper bound: OK. Rederived. Points checked as a referee:
  (i) for s_x = 1 the single run is an arc of 4 k_x - 1 vertices and
  "pairwise cycle distance >= 3" implies arc distance >= 3; (ii) a clause
  cell in S makes each of its three attachments need an outside cycle
  neighbour, and these attachments belong to different clauses' sets, so
  3 m_S <= sum 2 d_x counts each attachment once; (iii) the final line
  uses m_S <= (2/3) sum d_x.
- Equality case: OK.
- NP-completeness sentence: OK.
- Interface with R201 (proofs/ORDER3_CONDITIONAL_CLAUDE.md lines 8 to 13
  and registry row R201): same t(phi) = sum 2 k_x, same statement; the
  value "nu_ind = 47" quoted there for the 8-clause formula (t = 48) is
  reproduced exactly (test B).

Tests: audits/scripts/audit_nu_ind_pass2.py (110 s)

    $ python3 audits/scripts/audit_nu_ind_pass2.py
    A1: 14 formulas with 1 or 2 clauses: support linear of degree 2, Lemma 2 labels, nu_ind by the definition = value of the algorithm = t  [0s]
    A2: 60 formulas (2 to 9 clauses): linear, degree 2, Lemma 2 labels as written; Lemma 0 = definition on 9000 random sets (1898 induced, 7102 not)  [1s]
    B: 8-clause formula: nu_ind = 47, t = 48  [2s]
    B: 15 unsatisfiable formulas, all with nu_ind < t; (family, t - nu_ind): {('10 clauses (two splits)', 1): 4, ('8 clauses, 3 variables', 1): 1, ('9 clauses (one split)', 1): 10}; controls with one clause deleted: 11 satisfiable, value t  [104s]
    C: 60 random formulas (3 to 8 clauses): nu_ind <= t, equality iff satisfiable; satisfiable/unsatisfiable counts {True: 60}  [110s]
    all tests passed

Observation (data, not a claim of the file): on all 15 unsatisfiable
formulas nu_ind = t - 1 exactly. Limits: the unsatisfiable formulas are
all descendants of the 8-clause formula by clause splitting (4 or 5
variables, at most 10 clauses); the 60 random formulas of test C were all
satisfiable, so C tests only "nu_ind = t for satisfiable" and "never
above t".

Verdict: second AI audit: no gap found (pass 2). Proof file not changed.

A later pass should look at: unsatisfiable formulas of another origin
(random with many clauses needs a faster implementation: 4^m leaves);
nothing else specific.
