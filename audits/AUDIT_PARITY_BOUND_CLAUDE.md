# Second AI audit of proofs/PARITY_BOUND_CLAUDE.md (queue item 28, F129)

## Pass 1: 2026-12-05 (recurring audit session, run 51, checklist item 26c-17a)

Audited file: proofs/PARITY_BOUND_CLAUDE.md, blob b7e6de5e44 (last commit touching it: 321cdcf; HEAD dda46b2).
Scope: the whole file (15 lines), read line by line. It is the record of a failed approach, with one criterion
and one computed example. R227 (the chain Q <= border subrank <= pq <= nu(supp)) was audited in item 26c-8b and is
taken from there.

### Findings

- Criterion of round 958 (pq >= q iff some set S of q pairwise coordinate-disjoint support cells has a box with an
  odd number of transversals). OK. A q x q x q box with an odd number of transversals has at least one transversal,
  and a transversal is such a set S whose box is the given box; conversely the box of S is a q x q x q sub-box. So the
  enumeration over independent sets of the cell graph is exhaustive.
- "pq >= nu_ind": OK (the box of an induced matching contains only S, one transversal).
- The 26-cell example. OK, and checked by hand: positive occurrences of (x x x) sit at the odd positions 1, 5, 9 and
  negative ones at 12, 16, 20. For S = the even class, a cell outside S lies in the box iff all its three values
  are shared with cells of S (Lemma 0 of R136): odd non-attachment cells have a private value, the cells 1, 5, 9
  have the neighbour c+ outside S, c+ has its three neighbours outside S, and c- has its three neighbours 12, 16, 20
  in S. So the box is S plus the cell c-: 13 cells. A transversal through c- cannot use 12, 16, 20 and then has at
  most 1 + 9 = 10 cells; so S is the only transversal. The count is odd, hence pq >= 12 = t although nu_ind = 11.
- Conclusion "the parity bound does not separate": OK.

No GAP, no ERROR, no MINOR. The proof file was not modified.

### Tests (standard library, independent builder of run 33 extended to multiset clauses)

    $ python3 audits/scripts/audit_branching_parity.py conflict
    conflict gadget: cells 26 t 12 nu_ind 11
      maximum matching of the cell graph 13 ; n - mu = 13 ; minimum slice cover (direct search) 13
      independent 12-sets of the cell graph: {'indep12': 169, 'odd': 169, 'induced': 0}
      histogram (box cells, transversals) -> number of sets: [((13, 1), 4), ((14, 1), 34), ((15, 1), 94), ((16, 1), 35), ((17, 1), 2)]
       alternating class S = 0 10 12 14 16 18 2 20 22 4 6 8 | box cells 13 | transversals 1
       alternating class S = 1 11 13 15 17 19 21 23 3 5 7 9 | box cells 13 | transversals 1

Auditor datum (not in the proof file): on this gadget every one of the 169 independent 12-sets of the cell graph
has a box with exactly one transversal (itself), and none is an induced matching. So the exact value of the
parity count is 1 on every candidate box of size 12, not only on the first one found.

Not run: experiments/s23/r958_pq.py and r958_detail.py (they import pysat through r947_branch.py; no pysat here).
Their recorded outputs (26 cells, t = 12, nu_ind = 11, 13 box cells, one transversal) agree with the above.

### Verdict

second AI audit: no gap found.

### For a later pass

- The general statement of F129 (round 961: for every formula the even classes of all cycles form a box with a
  unique transversal, so pq >= t always) lives in papers/term_rank_char2.tex (Proposition on limitations); it was
  not read in this pass.
