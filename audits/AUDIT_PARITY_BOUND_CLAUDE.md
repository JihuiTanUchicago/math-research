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

## Pass 2: 2026-12-20 (recurring audit session, run 309, checklist item 26c-17a)

Audited file: proofs/PARITY_BOUND_CLAUDE.md, blob b7e6de5e44 before this pass's auditor note (last commit touching
it: ae2709a). Also read, the item left by pass 1: Section "Limitations" and Proposition prop:limit of
papers/term_rank_char2.tex (blob 46b39531e4), with the definition of Det and of hq. Angle: rederive the general
statement, and compute pq exactly on the three gadgets with a new builder (written from Appendix A of
papers/subrank_complexity.tex, not from the pass 1 script).

### Findings

- Criterion of round 958, "pq >= nu_ind", the 26-cell example: reread, OK as in pass 1; the new builder gives the
  same numbers (26 cells, t = 12, nu_ind = 11, even class: box of 13 cells, 1 transversal).
- prop:limit (general F129), rederived. S = even positions of all cycles: independent in the cell graph, so pairwise
  distinct in every coordinate; t cells. An odd cycle cell has a value outside S (private, or the clause value of a
  positive attachment, shared only with a clause cell). So box(S) = S plus the clause cells with three negative
  occurrences. A transversal R containing such a clause cell c omits the attachment a sharing a value with c, and the
  two cycle-edge values of a (values of S, in coordinates other than that of the clause edge) lie only in a and in
  its two odd neighbours, which are outside the box: not covered. So R is inside S, R = S. One term in Det, nonzero
  over every field. OK. The formula Det is used only as a polynomial; invariance is not needed for this statement. OK.
- Auditor datum, sharper than the file: pq = nu(supp) = t + 1 on all three gadgets of the file ((x x x), (x y y),
  (x x x)(-x -x -x)). Hand argument for the matching S' = even class + the clause cell c+ of a clause whose
  attachments are all at odd positions: every even cell that is not an attachment has a private value and is in
  every transversal; an even attachment is the only box cell at its two cycle-edge values other than its odd
  neighbours, and an odd neighbour that is in the box (a positive attachment) cannot be used because it shares a
  value with a chosen even cell or leaves the other cycle-edge value of that even cell uncovered; c+ is then forced.
  Unique transversal, odd. This hand argument is a sketch; the evidence is the enumeration of all maximum
  matchings below.
  Not an error of the file ("pq >= t" is what it claims); it strengthens F129: pq does not even improve on nu(supp).

No GAP, no ERROR, no MINOR. One auditor note appended to the proof file (no statement changed).

### Tests

    $ python3 audits/scripts/audit_branching_parity_pass2.py pq                  (0.2 s)
    phi = [(1, 1, 1)] : cells 13 t 6 nu_ind 6 nu(supp) 7 ; number of maximum matchings 1
       even class: size 6 box cells 6 transversals 1
       maximum matchings: (box cells, transversals) -> count [((10, 1), 1)]
       => pq = nu(supp) = 7 = t + 1
    phi = [(1, 2, 2)] : cells 13 t 6 nu_ind 6 nu(supp) 7 ; number of maximum matchings 1
       even class: size 6 box cells 6 transversals 1
       maximum matchings: (box cells, transversals) -> count [((10, 1), 1)]
       => pq = nu(supp) = 7 = t + 1
    phi = [(1, 1, 1), (-1, -1, -1)] : cells 26 t 12 nu_ind 11 nu(supp) 13 ; number of maximum matchings 8
       even class: size 12 box cells 13 transversals 1
       maximum matchings: (box cells, transversals) -> count [((17, 1), 6), ((18, 1), 2)]
       => pq = nu(supp) = 13 = t + 1

pq <= nu(supp) is R227 (audited in item 26c-8b, not reread). Not run: r958_pq.py (needs pysat).

### Verdict

second AI audit: no gap found.

### For a later pass

- Is pq = nu(supp) on every Z(phi)? (Plausible from the private values; not proved, not needed.)
