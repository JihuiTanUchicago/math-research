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
