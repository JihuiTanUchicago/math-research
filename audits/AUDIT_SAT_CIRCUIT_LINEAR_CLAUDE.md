# Audit of proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md

## Pass 1: 2026-12-06 (run 60), whole file (rounds 1111 to 1113; F141)

Audited version: blob 2cf6f92cb9 (commit 0a269e2), before the auditor revision. 69 lines, read completely;
FAILED_APPROACHES F141 compared. The file has one lemma (Section 1), data (Section 2), and a heuristic discussion
(Section 3); no registry row. Verdict: second AI audit: lemma and data: no gap found; one ERROR in a quoted statement
(L041 as quoted contradicts the file's exact value at n = 6); one MINOR; Section 3 (b) is not a proof.

### Findings

- Section 1, lemma. Restriction of a circuit to a template: s + #neg gates for f: OK (a negated data position costs
  one NOT gate; constants cost nothing). Densities: m <= n/2 (each digit pair has a marker bit); polarity only:
  m <= n/4 (a literal has >= 4 bits: polarity pair, end pair); index with b digits: b - 1 data bits in 2b + 4
  positions: OK. Thresholds 5 and 5/2: (L/m)(m/n) > 5/4 with m/n = 1/4, 1/2: OK. The 'consequently' sentence is a
  statement about what a template argument needs, not a theorem; fine as such.
- Section 2, data. Independent decoder written from the description (digits least significant first, last index digit
  1, variable 0 has no index digit, every literal and clause terminated): |SAT_n| = 0, 0, 2, 2, 8 for n = 2..10: OK.
  Essential bits 5 (n = 6), 7 (n = 8): OK. Minima 5 and 7: OK by hand (formulas x0 x3 not(x2 or x4 or x5) and
  x0 x2 x3 x5 not(x4 or x6 or x7); lower bound essential - 1 binary gates plus one NOT since the function is not
  monotone). The pysat search of the research session was not re-run.
- Section 2, n = 10 (auditor datum). SAT_10 = x0 x4 x7 ((x2 x5) or ((not x2) x3)) not(x6 or x8 or x9), verified on
  all 1024 strings; 9 essential bits; decrease 2 (Markov), so >= 8 + 2 = 10 gates; the formula has 11. Minimum is 10
  or 11; size 9 is impossible.
- ERROR (quotation or range). Header and Section 3 (b): "5k + 1 gates at length 4k + 2 (L041)". k = 1: 6 gates at
  n = 6, but the exact minimum is 5. Not resolvable from this repository: the pequalnp statement was not read. k = 2:
  11, consistent with the datum above; k = 3: 16 against the trivial bound 14, consistent.
- MINOR, Section 3 (a): "the exact minima meet this [n - 1]": they are (essential - 1) + 1 NOT = 4 + 1, 6 + 1.
  "L039 is the same n - 1 bound": at n = 12 all 12 bits are essential, so 11 = 6q - 1 binary gates: OK for q = 2.
- Section 3 (b), F141: heuristic. Nothing here proves that gate elimination cannot exceed 5/4; the text says "natural
  limit", and F141 says "tied to": acceptable as a record of a closed item, not as a result.

### Tests

    python3 audits/scripts/audit_r1109_r1113_thrdeg_sat.py sat     (0.2 s)
    n=2: |SAT_n| = 0, essential bits = 0, decrease = 0, lower bound ... = 0
    n=4: |SAT_n| = 0, essential bits = 0, decrease = 0, lower bound ... = 0
    n=6: |SAT_n| = 2, essential bits = 5, decrease = 1, lower bound (essential-1) + ceil(log2(decrease+1)) = 5
       n=6: formula x0 x3 not(x2 or x4 or x5) verified: 5 gates
    n=8: |SAT_n| = 2, essential bits = 7, decrease = 1, lower bound ... = 7
       n=8: formula x0 x2 x3 x5 not(x4 or x6 or x7) verified: 7 gates
    n=10: |SAT_n| = 8, essential bits = 9, decrease = 2, lower bound ... = 10
       n=10: formula x0 x4 x7 ((x2 x5) or (not x2) x3) not(x6 or x8 or x9) verified: 11 gates (9 binary, 2 NOT)
    n=12: |SAT_n| = 18, essential bits = 12, decrease = 3, lower bound ... = 13
    n=14: |SAT_n| = 52, essential bits = 13, decrease = 3, lower bound ... = 14

### NOT checked

pequalnp (L039, L040, L041, encodeCNF): quoted, external, not read; the decoder here follows the description in the
proof file and agrees with experiments/s32/r1112_satmin.py on the counts. Literature values. The SAT-solver search.

### For a later pass

The exact statement and range of L041; whether the minimum at n = 10 is 10 or 11 (11 if L041 holds at k = 2).

## Note of run 349 (2026-12-21): the open item 'minimum at n = 10 is 10 or 11' is closed

Exactly 11: a circuit with 8 binary gates on 9 essential variables is a read-once formula, hence unate, and SAT_10 is
not unate in x2. Proof and check: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, 'Pass 2 of rounds 1074 to 1122';
audits/scripts/audit_routeB_r1112_sat10_min_pass2.py; 'Auditor revision (run 349)' in the proof file. This was not a
pass over the file: Sections 1 and 3 were not reread. Still open: the exact statement and range of L041.
