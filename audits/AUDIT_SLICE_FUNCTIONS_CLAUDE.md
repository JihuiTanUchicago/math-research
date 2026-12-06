# Audit of proofs/SLICE_FUNCTIONS_CLAUDE.md

## Pass 1: 2026-12-06 (run 62)

Audited: blob 0dae44745f (commit bc84313, round 1127), whole file (30 lines: setting and quoted facts, one computation,
a plan). Not audited: the quoted literature (Valiant / Berkowitz, Wegener, Savage's notes), read by the author as
abstracts only and not readable by the auditor; experiments/s34/r1127_slicemin.py was read but not run (pysat is not
needed for the reproduction below).

### Findings

- Section 1: OK given the quoted facts. Slice formula f^[k] = (T_k AND f) OR T_{k+1}: correct. The sentence "for every f
  there is k with C(f)/n - O(1) <= C(f^[k]) <= C(f) + O(n)" was rederived: f = OR_k (f^[k] AND NOT T_{k+1}) gives
  C(f) <= sum_k C(f^[k]) + O(n), and T_k, T_{k+1} cost O(n). The equivalence with NP not in P/poly follows
  (infinitely often; k(n) non-uniform). Wegener's statement on canonical slices is plausible for CLIQUE (a graph with
  exactly C(k,2) edges has a k-clique iff it is a k-clique plus isolated vertices) but was not checked for the others.
- Section 2: OK, reproduced independently (below). The 5-variable run that did not finish is reported as such.
- Section 3: a plan, no claims of results. MINOR: the KW sentence (monotone and general KW games on a slice are not
  literally equal; equal up to O(log n) in depth through pseudo-complements). "Restrictions keep slices": OK (fixing a
  variable of a k-slice function gives a k- or (k-1)-slice function).

### Tests

    gcc -O2 -o slice_min audits/scripts/audit_r1127_slice_min.c && ./slice_min 6 7        (18 s)
      exhaustive enumeration of all circuits on 4 inputs with <= 6 gates over {AND2, OR2, NOT} (6110 functions reached)
      and <= 7 gates over {AND2, OR2} (all 166 non-constant monotone functions reached); only pruning: all wires of a
      minimum circuit compute different functions.
      class (number of weight-2 minterms, table): L / L_mon
        0 e880: >6 / 7     1 e888: 5 / 5     2 e8a8: 5 / 5     3 e8e8: 4 / 4     3 eaa8: 6 / 6     2 eac0: 3 / 3
        3 eac8: 4 / 4      4 eae8: 5 / 5     4 eee0: 3 / 3     5 eee8: 5 / 5     6 fee8: >6 / 7
      Since L <= L_mon, the two classes with L > 6 have L = 7. Sum 54, mean 4.91, largest 7, gap 0 in all 11 classes:
      agrees with experiments/s34/r1127_out.txt.

### Verdict

Second AI audit: no gap found; one MINOR (wording in the plan). The file contains no theorem of its own.

### For a later pass

Later rounds of item 52 will add content: audit them as new slices of this file. The quoted facts carry the whole
"bearing" claim; their exact statements (Valiant's additive term, Wegener's set circuits) remain unread.
