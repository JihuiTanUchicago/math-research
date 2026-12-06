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

## Pass 2: 2026-12-06 (run 63)

Audited: blob 4e5a0b1b82 (commit 30e1c2a), Sections 3 to 5 (rounds 1128 to 1130: Lemmas CS, BP1, BP2, LW1, LW2,
conclusions F147, F148), read completely. Not audited: Alon-Boppana, robust sunflowers, Raz-McKenzie and
Goos-Pitassi-Watson as quoted; Lemma BP2 is declared a parameter count by the author and was checked only for its
arithmetic.

### Findings

- Lemma CS (a): OK. 2e/(k-1) = k + 2d/(k-1) < k + c bounds the vertices of degree >= k-1; the clique lies among them.
  MINOR: "sorting network on the indicator vector" does not produce addresses; rank selection by prefix counts does
  (written into the proof file). Size estimate rederived: C(k+c, c) <= (2k)^c for c <= k and <= 2^(2c) for c > k, both
  m^O(1) for c = O(log m / log k).
- Lemma CS (b), (c): OK (Turan with uniqueness). The test "non-adjacency is transitive with the right class sizes" is
  polynomial.
- Consequence of CS: OK as a necessary condition. MINOR: nothing is proved about slices close to t from below.
- Lemma BP1: OK. P(none of uv, wz, uw inside K) >= 1 - 3 k(k-1)/(m(m-1)); conditioned on K and this event the three
  pairs are distinct non-K pairs and P(uv, wz present, uw absent) = e'(e'-1)(N'-e')/(N'(N'-1)(N'-2)) with
  e' = e - C(k,2), N' = C(m,2) - C(k,2), which is q^2(1-q)(1 - o(1)) when e' and N' - e' tend to infinity. "q ~ p" needs
  k = o(m). The statement concerns the Alon-Boppana replacement rule and the planted distribution only, as written.
- Lemma BP2: arithmetic OK (L^2 q^(ell+1) with L = (C ell log(1/eps)/p)^ell gives p^(1-ell) times a factor > 1).
  MINOR: the parenthetical "at most about p^|A| ... by edge counting" is false in direction for A = path with two
  edges (density of copies >= p^2); noted in the proof file. Heuristic status unchanged.
- Lemma LW1: OK. (i) log2 n rounds of log2 n + 1 bits; invariant |x_I| > |y_I| checked. (ii) OK. (iii) OK; the players
  exchange weights first. depth = mdepth +- O(log^2 n) rederived from the KW theorem and restriction to weight w.
- Lemma LW2: OK for circuit size and depth. MINOR: L means circuit size here and formula size in the KW file; + n NOT
  gates in the lower bound if they are counted; no additive formula-size version follows.
- F147, F148: summaries of the above; "both families reduce to the general problem" is a statement about the two
  specific techniques examined.

### Tests

    python3 audits/scripts/audit_r1128_r1134_slices_emb.py cs      (0.1 s)
      m=6 k=3: e = t = 9: 10 graphs without k-clique, 10 of them complete multipartite
      m=6 k=3: number of vertices of degree >= k-1 is < k + c on every slice C(k,2) <= e <= t: OK
      m=6 k=4: e = t = 12: 15 graphs without k-clique, 15 of them complete multipartite
      m=6 k=4: number of vertices of degree >= k-1 is < k + c on every slice C(k,2) <= e <= t: OK

LW1, LW2, BP1 were checked by hand only (no script).

### Verdict

Second AI audit: no gap found (Lemmas CS, BP1, LW1, LW2); four MINOR notes written into the proof file
("Auditor revision (run 63)"). BP2 remains a heuristic.

### For a later pass

Simulate the protocol of LW1 on random pairs; an exact computation of the BP1 error for small m; the quoted sources.
