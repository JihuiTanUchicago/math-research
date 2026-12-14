# Audit of proofs/CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md

## Pass 1, 2026-12-14 (second AI audit, run 221, third unit; checklist row 26c-34h)

- Audited blob: a3fbf3aaa9 (before the auditor revision), HEAD f6566bd. Author: ChatGPT session, round 4.
  No registry row of its own; uses R257 (audited in row 26c-27).
- Scope: whole file, 81 lines, read line by line; Sections 2, 3, 4 rederived by hand. The theorem is CONDITIONAL
  on two external results that the auditor did NOT open in this run:
  (E1) Stevens and de Zeeuw, arXiv 1609.06284, Corollary 14 (a set of k points of F^2, with k << p^(7/6) in
  characteristic p, has Omega(k) collinear points or determines Omega(k^(8/7)) lines). The statement agrees with the
  auditor's recollection of that paper (Beck-type corollary with exponent 8/7); the corollary number and the exact
  form of the condition were not verified. Here the field is F_q with q prime, so p = q >= m/(3R) and
  k = polylog(m): the condition holds with room.
  (E2) Blasiok and Meierhoefer, CCC 2025, Corollary 5, in the form L_mon(CLIQUE(r, k0)) >= r^(Omega(delta^2 k0)) for
  k0 <= r^(1/2 - delta)/(log r)^2 (same open item as row 26c-34d).
- Findings by section:
  - Section 2, set-up: OK. Bertrand gives a prime in (m/(3R), 2m/(3R)]; q >= R for m >= 3R^2; |V| = Rq <= m; two
    distinct nonvertical lines meet in at most one point; a clique has distinct first coordinates.
  - 2a: OK. The R - 1 lines joining v to the points of Q_l in other columns are distinct and different from l (T1),
    so the number of neighbours of v in Q_l is binomial with R - 1 trials; with theta <= c0/(32e) and a0 >= c0 R/3
    the tail is at most (3 e theta/c0)^(a0) <= (3/32)^(a0); union over at most m^3 pairs gives o(1) because
    R >= (log m)^2. Deduction: a k-clique with at least a0 points on a line l lies in Q_l and l is retained. OK.
  - 2b: OK. Counting by free points: a non-free point lies on one of at most binom(k,2) nonvertical lines, each with
    exactly R points of V; free points have no collinear triple, so the clique determines at least binom(r,2)
    distinct lines, and at least c1 k^(8/7) by (E1); distinct lines are retained independently. The quadratic
    estimate holds with the explicit constant (log m + lambda/4)^2/lambda (T5). Final exponent
    -(lambda/2) c1 k^(8/7) + O((log m)^2 + k log(kR)) -> -infinity: OK asymptotically.
    MINOR (size of 'sufficiently large'): k^(8/7) must dominate k log(k^2 R). Even with every constant set to 1 this
    needs k of the order 2^51, that is log2 m of the order 2^25 (T5); with the true (unknown, small) c1 it is larger.
    The theorem is purely asymptotic, like those of rows 26c-34d, 26c-34e.
  - 2c: OK.
  - Section 3: exponent arithmetic OK ((2 + eta)(1/2 - delta) = 1 + 3 eta/8 > 1 + eta/8; the bound is
    2^(Omega((log m)^(1 + eta/8) log log m)), superpolynomial in n). Inner padding OK (R - r - (k - k0) =
    R - 2k + k0 >= 0; the universal vertices must also be joined to each other, as 'universal clique vertices'
    says). Outer padding OK. Both are monotone projections and do not add NOT gates. Both exhaustive on small
    sizes (T4). Budget: floor(log N) >= 2 log m - 2 log R - O(1) = log n - (4 + 2 eta) log log n - O(1). OK.
    Interface with R257: its hypotheses (N blocks of size R, pairwise intersections <= 1, every k-clique of the union
    graph inside one block, 3 <= k <= R) are exactly what Section 2 delivers. MINOR: R257 as registered gives
    size >= L_mon(CLIQUE(R,k)) - floor(log2 N) for circuits with at most floor(log2 N) NOT gates; the note writes
    '- T for T <= floor(log N)'. Immaterial here (the subtracted term is O(log m)).
  - Section 4: OK for k >= 3. MINOR: the first claim (a vertex outside Q has at most k - 2 neighbours in Q) is
    false for k = 2 (then every edge is a 2-clique inside its block and the condition is empty; T3 shows families);
    the proof uses that a (k-1)-set of Q determines Q, which needs k - 1 >= 2. R257 assumes k >= 3. The double
    count and Cauchy-Schwarz are correct; inequality confirmed on thinned families (T3).
  - Section 5: priority statements about Andrades and Kardes not checked.
- Tests: python3 audits/scripts/audit_affine_block_hosts_pass1.py (1 s). Output:

```
T1 q = 5, R = 4: 25 blocks, pairwise intersections <= 1; joining lines of 2a distinct, different from l (R - 1 of them)
T1 q = 7, R = 5: 49 blocks, pairwise intersections <= 1; joining lines of 2a distinct, different from l (R - 1 of them)
T1 q = 11, R = 6: 121 blocks, pairwise intersections <= 1; joining lines of 2a distinct, different from l (R - 1 of them)
T1 q = 13, R = 13: 169 blocks, pairwise intersections <= 1; joining lines of 2a distinct, different from l (R - 1 of them)
T2 q = 5, R = 5, k = 4: k-sets by number of free points [(2, 125), (3, 2000), (4, 1000)] (all below binom(k,r) m^r (k^2 R)^(k-r)); min number of lines [(2, 1), (3, 4), (4, 6)] >= binom(r,2)
T2 q = 7, R = 4, k = 4: k-sets by number of free points [(2, 49), (3, 1176), (4, 1176)] (all below binom(k,r) m^r (k^2 R)^(k-r)); min number of lines [(2, 1), (3, 4), (4, 6)] >= binom(r,2)
T2 q = 5, R = 5, k = 5: k-sets by number of free points [(2, 25), (3, 1700), (4, 1300), (5, 100)] (all below binom(k,r) m^r (k^2 R)^(k-r)); min number of lines [(2, 1), (3, 5), (4, 6), (5, 10)] >= binom(r,2)
T3 thinned affine families: threshold k (largest crossing clique + 1) histogram [(2, 4), (4, 12), (5, 23), (6, 20)]; with 3 <= k <= R: 14 families, neighbour bound k - 2 violated 0 times, inequality of Section 4 violated 0 times; k = 2: neighbour bound fails on 4 families
T4 inner and outer padding: 3456 graphs, padded graph has the large clique iff the original has the small one
T5 quadratic estimate with explicit constant (log m + lambda/4)^2/lambda; exponent identity (2+eta)(1/2-delta) = 1 + 3 eta/8; with all constants set to 1, k^(8/7) > k log2(k^2 R) + k only from k = 2^51 (R = 2k), that is log2 m of the order 2^25
ALL TESTS PASSED
```

  (In T3 the families listed under k = 2 have no crossing triangle; they are k-block families for k = 3 as well, and
  satisfy the bound there.) Not tested: anything asymptotic; the probabilistic events at realistic sizes (out of
  reach: the statement only starts at astronomically large m).
- Verdict: second AI audit: no gap found, conditional on (E1) and (E2), not opened; three MINOR. No status
  changed; not PROVEN (AI audit only). This is the note that most needs a human reader among the three of this
  run: the 4 + eps deficit rests entirely on the exact hypotheses of (E1) (range of k against the characteristic)
  and (E2) (range of k0 against r).
- A later pass should look at: (E1) and (E2) on the published texts; the later notes of row 26c-34 that build on
  this host (CLIQUE_AFFINE_DIMENSION_COUNT and following).
