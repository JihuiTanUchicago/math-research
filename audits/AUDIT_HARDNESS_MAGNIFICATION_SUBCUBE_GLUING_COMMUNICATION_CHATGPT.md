# Audit of proofs/HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION_CHATGPT.md

## Pass 1 (2026-12-15, run 241, second AI audit)

Audited file: blob 9ae765a60f, repository HEAD 15248e9 (last commit of the file: 3145989). Scope: the whole file
(93 lines, ChatGPT round 34), read line by line. Audited as proofs and rederived by hand: Section 1 (encoding
length D(a) and its two asymptotics), Section 2 (gluing inequalities, AND of K subcube tests, coverage bound
J q >= N - D(S)), Section 3 (gap consumption, two-block splice and the 2-bit protocol), Section 4 (equality
submatrix on a random cut), Section 5 (5a separation of far easy functions, 5b sparse repair with leading
coefficient b, 5c fingerprint protocol and the deterministic O(S) upper bound), Section 6 first paragraph (cut
of a circuit gives a protocol). Interface read: round 33
(proofs/HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md, Section 4 and its
"Consequences" paragraph; row 31d) for the width lower bound quoted in Section 2. Cited and not read: OPS
(parameters only), the Shannon-Lupanov upper bound C 2^ell/ell for B2 circuits (standard), the literature list.
NOT audited: the last two paragraphs of Section 6 (research direction) and the literature paragraph.

Verdict: second AI audit: no gap found (Sections 1 to 5 and the first paragraph of Section 6), conditional on
the Shannon-Lupanov bound (Section 4) and, for the "matching order" lower bound on the probe width in
Section 2 only, on round 33, Section 4 (row 31d). No GAP, no ERROR, seven MINOR (remarks only; no statement
changed).

Findings by section.

- Section 1: OK. A circuit of size <= a is given by its size (a + 1 choices), its output node (m + a + 2:
  inputs, two constants, gates) and for each gate one of 16 operations and two nodes; so at most 2^D(a) tables.
  D(s) <= 2 + 2 log2(m + s + 2) + s (4 + 2 log2(m + s + 2)) and log2 s <= beta m - log2(10 m) + o(1), so
  D(s) <= (beta/5) S for large m (not only (beta/5 + o(1)) S: the term -2 log2(10 m) beats +4). D(S) =
  (2 beta + o(1)) S m. Test G1.
- Section 2: OK. Restriction does not add gates; mux(c, x, y) = (c AND x) OR ((NOT c) AND y) is three B2 gates
  and a binary tree on the d prefix bits has K - 1 of them (test G3); K s + 3(K - 1) <= S/2 + 15 m < S. On the
  promise the AND over the K subcubes is correct, and "the labels on subcube a have a size-s extension" is
  L(f_a) <= s. Coverage: if N - |T| > D(S) some table that is zero on T has complexity > S, and all-zero is
  YES with the same projections.
  MINOR 1: the lower bound c_beta N/m on the width is round 33, Section 4 (family of at most 2^h probes,
  oracles that accept every YES table, outer computation without raw inputs); it is used with exactly these
  hypotheses. The word "one-sided" means "accepts every projection of a YES table".
- Section 3: OK. If every restriction has L <= u then L(f) <= K u + 3(K - 1) < S; so a NO input has a
  restriction with L > u, which is a local NO under either convention (>= u or > u). K local solvers and
  K - 1 AND gates. u/s < 10 m/K < 4. Two blocks: mux(a, h_A, h_B) has at most L(a) + 2 s + 3 gates and equals
  f when both sides have size-s extensions (test G3); so on a NO input one side has no extension: two bits.
  MINOR 2: "NO threshold u (using NO complexity >= u)": the proof gives L > u; both readings are covered.
- Section 4: OK. M = c s log2(s + 2) with C c <= 1 gives C M/log2 M <= s for large m, and M = Theta(beta S).
  Greedy code: each chosen word deletes fewer than 2^(H_2(1/4) M) words (test G4). Two codewords repeated over
  the suffixes differ on >= (M/4)(N/M) addresses. On the disagreement set the splice takes a fair independent
  bit per address (test G4, exhaustive over T), so Pr[L(h_T) <= S] <= 2^(D(S) - N/4); union over < 2^(2M)
  pairs. Rectangle argument: two diagonal entries in one accepting leaf force an off-diagonal NO entry into
  it. The same for covers by 1-rectangles.
  MINOR 3: Section 4 does not use beta <= 1/100; it holds for every fixed beta in (0, 1). Since L(h_T) > S is
  shown, both conventions for NO are covered.
- Section 5a: OK. Two functions at distance D agree on all of T with probability 2^-D; 2 * 2^-d0 for the two
  sides; 2^(2 D(s)) ordered pairs; 2 D(s) + 1 < d0 = ceil(0.43 beta S) (test G1: from m = 1500 for beta = 1/100).
- Section 5b: OK. Gate list: m complements; per block the prefix tree costs sum_{j=2}^{len} 2^j < 2^(ell+1);
  per address b - 1 AND gates; d1 - 1 OR gates: total <= b d1 - 1 + b 2^(ell+1) + m. Built gate by gate and
  evaluated on every address in test G2 (this is the "explicit gate list" asked for in row 31d). b <=
  1/beta + 2 because m/ell = 1/beta + o(1); 2^ell <= d1/m^2; 0.93 (1 + 2 beta) <= 0.9486. One XOR gate.
  MINOR 4: "sufficiently large m" is large: for beta = 1/100 the inequality b <= 1/beta + 2 first holds on the
  test grid at m = 250000 and s + 1 + (repair size) < S at m = 100000 (test G1; S = 2^(m/100)). The statement
  is asymptotic and correct as such.
- Section 5c: OK. YES: dist(h_A, f) and dist(h_B, f) are <= d0 - 1 by 5a (f is easy and agrees with h_A on T,
  with h_B on the complement), so d <= 2 d0 - 2 <= 0.87 beta S. NO with both extensions: f differs from h_A
  only on addresses of the complement where h_A and h_B differ, at most d of them; d <= d1 would give
  L(f) < S by 5b; so d >= d1 + 1 >= 0.92 beta S. q(d) = (1 - (1 - 2p)^d)/2 (test G5, exact enumeration), limits
  0.41224 and 0.42059. Deterministic upper bound: D(s) + 2 bits.
  MINOR 5: the absolute number of repetitions is about 31500 (Hoeffding with half the gap 0.00835; test G5),
  slightly more to absorb the o(1). Absolute, as claimed.
  MINOR 6: the Theta_beta(S) of the final display has lower constant (1 - H_2(1/4)) c beta/10 (c from
  Shannon-Lupanov) and upper constant beta/5; both sides need the two good events, of probability
  1 - 2^(-Omega_beta(S)) together.
- Section 6, first paragraph: OK. For a vertex partition respecting the input cut, every vertex with a
  successor on the other side sends its value once; the number of such vertices is >= the deterministic
  communication minus one.
  MINOR 7: "crossing wires" should be read as "vertices (inputs or gates) whose value crosses the cut"; the
  number of crossing wires is at least that.

Tests: `python3 audits/scripts/audit_subcube_gluing_communication_pass1.py` (0.5 s), output:

```
G1  K in (5m/2, 5m]            holds on the grid from m = 500
G1  K s + 3(K-1) < S           holds on the grid from m = 1500
G1  5 D(s) <= beta S           holds on the grid from m = 1500
G1  2 D(s) + 1 < d0            holds on the grid from m = 1500
G1  ell >= 1                   holds on the grid from m = 4000
G1  b <= 1/beta + 2            holds on the grid from m = 250000
G1  2^ell <= d1/m^2            holds on the grid from m = 4000
G1  s + 1 + repair < S         holds on the grid from m = 100000
G1  repair < 0.95 S            holds on the grid from m = 250000
G1  2 d0 - 2 <= 0.87 beta S    holds on the grid from m = 500
G1  d1 + 1 >= 0.92 beta S      holds on the grid from m = 500
G1  p = 1/(beta S) <= 1/2      holds on the grid from m = 1000
G1 ok: all inequalities hold at m = 1000000 (beta = 1/100, S = 2^10000); the last to hold: b <= 1/beta + 2
G1 ok: D(S) = 48234538 < 2^26 << N/4 = 2^1998 at m = 2000
G2  m = 10, ell = 3, b = 4, support 20: 125 gates <= b*d - 1 + b*2^(ell+1) + m = 153
G2  m = 12, ell = 4, b = 3, support 50: 245 gates <= b*d - 1 + b*2^(ell+1) + m = 257
G2 ok: sparse indicator circuit correct on every address, leading coefficient b on the support size
G3 ok: mux tree with K - 1 multiplexers reproduces f; two-block splice mux(a, h_A, h_B) = f
G4  M = 8: greedy code of size 128 >= 2^M / V = 28.4; (1 - H_2(1/4)) M = 1.51 bits
G4  M = 12: greedy code of size 256 >= 2^M / V = 51.8; (1 - H_2(1/4)) M = 2.26 bits
G4 ok: splice h_T uniform over the 2^dist tables that agree with f = g off the disagreement set
G5 ok: q(d) exact; limits 0.41224 and 0.42059, gap 0.00835; Hoeffding: 31503 repetitions give error <= 1/3
ALL TESTS PASSED
```

(The grid is m = 500, 1000, ..., 10^6 in 21 steps; "from m" is the first grid point after which the
inequality holds at every later grid point. In G1 the script uses an integer upper bound for D(a), larger
than D(a) by at most 2a + 2. A first version of the script tried to form the power in D(s) literally and
did not terminate; corrected.)

Limits of the tests: no true circuit complexity L is computed anywhere (the statements about L are checked by
hand only); the parameter inequalities are checked for beta = 1/100 only.

A later pass should look at: a toy instance with exact L (3 or 4 address bits, by exhaustive circuit search)
for the AND-of-subcubes identity and the 2-bit protocol; the parameter inequalities for a second beta; the
Shannon-Lupanov constant C for B2 from a source.
