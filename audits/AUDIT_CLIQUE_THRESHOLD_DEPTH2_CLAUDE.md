# Audit of proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md

## Pass 1: 2026-12-06 (run 58), whole file, Sections 1 to 11 (rounds 1094 to 1101; R241 to R247)

Audited version: blob b4d89e2d73 (commit 47570f7, round 1100), before the auditor revision. Sections 1 to 9 were read
at blob e2f6426791 (commit 217ac99); Section 10 was pushed during the run and read afterwards. 250 lines, read
completely. Registry rows R241 to R246 compared with the file.

### Findings by section

- Section 1, Lemma 1 (Andreev -> K-Clique, K = 1 + k(L+1), N = 2^k + k(2L+1)). Restated and re-proved: classes are
  independent sets, K classes, so a K-clique is a transversal; consecutive layers force prefix parities; the address
  vertex is forced; the x-edge decides. Converse: all remaining cross pairs are constant 1. OK. MINOR: blocks are
  indexed 1..k but the x-edge is attached to "v(0,0,0)".
- Section 2 (R241). Closure of LTF o LTF under projections (gates and wires do not increase): OK. The bound is a
  transfer of the Kane-Williams theorem, NOT checked (the author quotes the abstract; the auditor has no access to
  the paper). N and K as functions of n: OK. Holds for the N of the construction; other N by isolated vertices.
- Section 3, Lemma 2. DNF/CNF of a projection of Clique has <= C(N,K) terms: OK. A restricted to x = e_b is
  [par(a_i) = b_i for all i], every implicant has full width, 2^(k(L-1)) ones: OK; N >= kL - k: OK. Parity_m, IP_m
  need N >= m - 1: OK. ERROR in the remark drawn from it: "the projection route is saturated at N^(3/2) gates"
  (also Section 7: "gate bounds beyond N^(3/2) need an argument on Clique itself"; R241 row: "the projection route
  cannot exceed N^(3/2) gates"). Lemma 2 bounds kL, not T, and bounds no circuit size; R245 is a projection bound of
  order N^(5/2). Counterexample to the remark: R245 itself. Annotated (note 1 of the revision); registry note appended.
- Section 4 (round 1095, negative computation): record; not re-run. The mechanism described (pairs C0, C1) is the one
  used in Section 5. OK.
- Section 5 (R242). Degrees: p_a: (N0 - 1) + 1 + t, w: 2 N0, z: N0 + 1 + (t - 1), all 2 N0 = (N - 1)/2: OK. Cliques
  meeting Z, cliques meeting Z', cliques avoiding both (C0, C1 with no G-edge between): OK. A walk vertex has
  non-neighbours in at most 3 classes (the file says 4, which is safe). Bound max(9, omega(G) + 2), threshold K + 2
  for K >= 8: OK. The promise "of the pequalnp fronts" was not checked against that source.
- Section 6 (R243). Lemma 3: 6m vertices, 2m + 1 classes, edge labels, walk s_(i+1) = s_i xor x_i y_i: OK. Lemma 4:
  rank count OK (an input-independent perturbation of the top threshold makes all entries non-zero). Forster's
  bound quoted, not re-proved. Arithmetic s >= (2^(N/12) - 1)/(8NW + 1): OK (slack). GAP: the regular version is
  claimed for all m but the clique analysis of Section 5 is written for the Lemma 1 graph only; for the Lemma 3
  graph only m = 2, 3 were computed. Repaired (note 3 of the revision): every vertex of the Lemma 3 graph has
  non-neighbours in at most 3 classes, so omega(H) <= max(7, omega(G) + 2) and the threshold K + 2 works for
  m >= 3; m = 2 by exhaustive check.
- Section 7: plan, no proof; its first sentence is the false remark above.
- Section 8 (R244). Lemma 5: OK (same proof as Lemma 1 with two address classes). MINOR: N = 2^k1 + 2^k2 + k(2L+1),
  not "... - k" (the list of N and the script are right). The conditional part is superseded by Section 9.
- Section 9 (R245). Lemma A: re-derived from scratch before reading the proof. g|R is non-constant iff theta - S
  lies in (min, max] of the live part, an interval of length D <= kM determined by the live set; on the piece where
  block i attains M, block i has >= rank - 1 fixed variables of weight >= M; all other fixed variables (other
  blocks, x) are conditioned on; Erdos-Littlewood-Offord for +-1 sums with |a_j| >= M/2 and an interval of length
  < M: <= C(m, m/2)/2^m <= 1/sqrt(m); k + 1 pieces; rank dominates the uniform law on {1..L} (ties only increase
  it) and the integrand is non-increasing; (1 + 2(k+1) sqrt L)/L <= 3(k+1)/sqrt L. OK.
  Lemma B: OK for k >= 2; MINOR: 2^(k^2) fails for k = 1 (4 functions), irrelevant since the Theorem is vacuous for
  k <= 3. Theorem: Markov; {s' <= S} is contained in {f_R in F_S} and f_R is uniform (marginally), so no
  independence between s' and x is needed; arithmetic OK. Corollary: parameters OK (N has an extra + k). The
  statement is worst-case and asymptotic; see remark (b) of note 5 for the size at which it says something.
- Section 10 (R246). Lemma A': on the piece of block i the live variable lies in the support (probability f/L),
  position among the support uniform; (1 + 2(k+1) sqrt f)/L <= 3(k+1) sqrt(f)/L for f >= 1: OK. Theorem: two
  Cauchy-Schwarz steps and S >= (T - 2(k+1)^2)/(k(k+1)): OK. "W >= s": take s_1 = number of gates with an a-wire
  (MINOR). Corollary arithmetic N^3/log^(9/2) N: OK.

- Section 11 (R247, round 1101, blob of commit 12a5fc4; pushed during the run, read after the first commit of this
  pass). Degrees (triangles in Z, Z', (t-2)-regular circulant): 2 N0, OK. Cliques meeting Z or Z': <= max(6,
  omega(G) + 3). Cliques avoiding both: a walk vertex of the Lemma 5 graph has non-neighbours in its own class and at
  most 2 other classes (the file says 3, safe), a side without walk vertices has <= 2 vertices (one in U1, one in U2,
  or a single dummy): <= max(9, omega(G) + 3). Threshold K + 3 for K >= 7: OK. Transfer of R245, R246 under the
  promise: projection closure, OK. No gap found.

### Tests

    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py proj        (0.4 s; own max-clique, no networkx)
      Lemma 1 (k,L) = (1,1), (1,2), (1,3), (2,1), (2,2): 8, 16, 32, 64, 256 inputs, mismatches 0
      Lemma 5 (k1,k2,L) = (1,1,1), (1,1,2), (2,1,1), (1,2,1): N = 10, 14, 15, 15; 64, 256, 2048, 2048 inputs, mismatches 0
      Lemma 3 m = 1, 2, 3, 4: N = 6, 12, 18, 24; 4, 16, 64, 256 inputs, mismatches 0
      ("mismatch" also counts omega > K)
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py regular     (0.2 s)
      R242 padding of Lemma 1, (k,L) = (1,3), (2,1): N = 41, degree violations 0, omega - K = 1 (value 0), 2 (value 1)
      R243 padding of Lemma 3, m = 2, 3: N = 49, 73, degree violations 0, omega - K = 1 (value 0), 2 (value 1)
      R247 padding (triangles) of Lemma 5, (k1,k2,L) = (1,1,1), (1,1,2): N = 49, 61, all 64 / 256 inputs, degree
      violations 0, omega - K = 2 (value 0), 3 (value 1)
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py lemmaA      (61 s)
      exact Pr_R[g|R non-constant] (rational arithmetic, maximum over all integer thresholds) for k = 1 (L = 4, 16, 64,
      144), k = 2 (L = 4, 16, 36), k = 3 (L = 4, 8) and 9 weight families (equal, random, two-level, staircase, one
      heavy block, capped geometric, two sparse ones): 81 cases, all "ok = True" (Pr <= intermediate bound of the proof
      <= 3k(k+1)/sqrt L); largest Pr / (3k(k+1)/sqrt L) = 0.1328; largest Pr / intermediate bound = 1.0000;
      largest Pr / (Lemma A' bound) = 0.1667
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py lemmaB      (under 1 s)
      LTFs on 1, 2, 3 bits: 4, 14, 104 (2^(k^2) = 2, 16, 512); cover count <= 2^(kd+1): 0 violations (k <= 8, d < 40);
      final arithmetic of the Theorem: 0 violations (k < 30); Corollary table: K/N -> 0.25, bound 0.59 gates at k = 16
      (N = 1040), 7.1 at k = 20, 1.1e7 at k = 40 (N = 4.2e6, M = 8.8e12)
  Not tested: the Theorem R245 / R246 themselves (no exhaustive circuit search is feasible where the bound is
  non-trivial); round 1095; r1099_lo.py was read, not re-run.

### Verdict

- R241 (transfer), R242: second AI audit: no gap found, conditional on the Kane-Williams theorem as quoted (not
  checked). The "ceiling at N^(3/2) for the projection route" remark of R241 is FALSE as stated (annotated).
- R243: second AI audit: gap repaired (regular part, all m >= 3); conditional on Forster's theorem as quoted.
- R244 (i), R245, R246, R247: second AI audit: no gap found. These are the results of the file that most deserve an
  independent human check (a complexity theorist who knows Kane-Williams): the proofs are short and self-contained,
  and the claim of novelty was not checked.
- A later pass should: compare R241 with the full text of Kane-Williams (definition of Andreev's function, exact
  exponents of the logarithms); re-derive R245 with the restriction of Kane-Williams to see whether the loss of
  log^(3/2) is an artifact of the union over blocks (the exact data suggest Pr = O(k/sqrt L), not k^2/sqrt L);
  audit any round after 1101.

## Pass 2: 2026-12-06 (run 59), Sections 12 to 17 (rounds 1102 to 1107; R248 to R251, F138, F139)

Audited version: blob 89489578ef (commit 959e07a, round 1107), before the auditor revision of run 59. Lines 332 to 481, read
completely; Sections 9 and 10 (Lemma A, A', B, R245) re-read as the interface. Registry rows R248 to R251 and the new
parts of papers/clique_threshold_depth2.tex (lem:Atwo, thm:wires2) compared with the file. Verdicts:
R248: second AI audit: no gap found. R249: second AI audit: no gap found. R250: second AI audit: gap repaired (model
made explicit; displayed constant valid only when middle gates read bottom gates only; missing regime of the product
statement proved by Lemma S). R251: second AI audit: statement corrected (third branch missing; false as stated for
s = 0 with input-to-middle wires).

### Findings by section

- Section 12 (constants). Recomputed independently for even k in [20, 4000]: min log2 c_g = -12.062, min log2 c_w =
  -13.062 on [20, 1000]; gate bound > N from k = 38, > M from k = 154; R246 wire bound > M from k = 66. OK. MINOR: the
  normalised constant does not converge to 2^(-12.06): limit 2^(-4.5)/192 = 2^(-12.085) (k = 2000: -12.073, k = 4000:
  -12.079); the bound 2^(-12.07) is for the stated range only. Datum: R248 wire bound > M from k = 50.
- Section 13, Observation. An LTF on k bits depending on one variable is a literal; <= 2k of them; a literal is affine
  in the live inputs, which the top gate reads anyway. OK.
- Section 13, Lemma A''. Claim: Pr_R[g|R depends on >= 2 live variables] <= sum_(i*) sum_(i' != i*) (f_i'/L)
  3(k+1) sqrt(f_i*)/L <= 3(k+1) sqrt(k) f_g^(3/2)/L^2. Re-derived: the event implies (M > 0, some block i* attains M,
  some other live position j_i' lies in the support, S in the non-constancy interval). Union over (i*, i'). Given the
  live set, Pr[S in interval] <= min(1, (k+1)/sqrt(p - 1)) with p the sorted position of j_i* in the support of block
  i* (Lemma A'), a function of j_i* alone; [j_i' in supp] is a function of j_i' alone; the live positions are
  independent. Expectation factorises. Last step: sum_(i*) sqrt(f_i*) <= sqrt(k f_g). OK.
  Exact test (mode two: k = 2, L = 16, 64, 256, 1024, seven families, max over all thresholds; mode brute: k = 3,
  L = 3, 4, 28 weight vectors, full enumeration with the literal definition of dependence): exact <= intermediate <= final
  in all 56 cases; max ratio exact/intermediate 0.375 (two), 0.286 (brute). Two majorities: Pr = 1.128/sqrt(L).
- Section 13, Theorem R248. With probability >= 1/2, S2 <= 2E[S2]; f_R is then computed over <= S2 + 2k bottom
  functions; Lemma B: (2E[S2] + 2k) k(k+1) >= T - 2(k+1)^2; E[S2] <= 3(k+1) sqrt(k) sum_g f_g^(3/2)/L^2 and
  f_g^(3/2) <= sqrt(kL) f_g, sum_g f_g <= W: E[S2] <= 3k(k+1) W/L^(3/2). Rearranged: the stated bound. OK.
  Corollary: T ~ N^2/16, L ~ N/(4k), k ~ 2 log2 N: N^(7/2)/log^(11/2). OK. Regular promise: projection (R247). OK.
  Plausibility: no conflict with trivial upper bounds (wires <= gates * inputs; the function has T + kL inputs and the
  known upper bounds on its depth-two size are far larger).
- Section 13, limits (F138). Heuristic about one proof scheme; (a) one majority per block survives with probability
  Theta(1/sqrt L) (confirmed in run 58), (b), (c) correct. Not a theorem and not registered as one. OK.
- Section 14, average case (R249). Uniformity of R + live bits: OK. Pr[corr_R >= eps/2] >= eps/2, Markov eps/4,
  intersection >= eps/4: OK. Hoeffding for a fixed g against a uniform truth table of T points: exp(-eps^2 T/8). OK.
  The union bound is over the fixed class of Lemma B, so the dependence of C|R on x is irrelevant. Derived:
  S(k^2+k) >= eps^2 T/(8 ln 2) - k^2 - 1 - log2(4/eps), S = 12 s k(k+1)/(eps sqrt L); the stated bounds (with the factor
  4 eps^(-2) and log2(8/eps)) are weaker: mode eps, 288 of 288 parameter cases. Wires: same with S2 + 2k. OK.
  Depth-three trade-off: discriminator with +-1 outputs: f * sum_j C_j >= 1 needs a non-vanishing sum (MINOR: odd t or
  one constant gate). eps = 1/t gives s t^3 >= T sqrt(L)/polylog for t <= sqrt(T)/(5k); beyond, trivial (s >= 1).
  Arithmetic of N^(1+3 delta) and N^(5/8): OK. NOT checked: the discriminator lemma as quoted from HMPST.
- Section 15 (R250). Counting: bottom 2^(S k^2); top: dimension t + S + k. Middle gates: the Observation and the proof
  use k(S+k)+1 each (inputs allowed), which gives the constant term t(k^2+k+1) + k^2 + 2; the displayed inequality has
  (k+1)(t+k+2) + 2, which is what one gets with kS + 1 per middle gate (bottom gates only). GAP: the display does not
  follow from the count written two lines above it. Numbers (k = 20, t = 100): 2564 displayed against 42502. Repair:
  both versions stated (revision item 2 (a), (b)). c = 24 in the layered version: verified for 3 <= k <= 60, all t with
  T >= 4(k+1)(t+k+2) (worst ratio 0.076). Product statement for Clique without a condition on t: false in the general
  model at s = 0; proved in the layered model via Lemma S (revision item 2 (c); numerical condition checked for
  10 <= k < 300). Total-size bound N^(5/4)/polylog: holds in both models. eps range: reproduced.
  Reading of Kane-Williams depth three: the author says it is from the abstract only; not checked.
- Section 16 (R251). Lemma M: OK (a middle gate all of whose inputs are constant is constant; union bound over wires;
  an x-wire is never live, an a-wire is live with probability 1/L). Theorem: Markov twice (1/4 + 1/4): OK. Inequality:
  OK. The conclusion omits the branch a W'(k^2+k+1) >= T/4. ERROR as stated (s = 0, W_in > 0). Corrected: trichotomy;
  dichotomy true for W_in = 0, k >= 10, by Lemma S (revision item 3). The Monte Carlo of r1106 was not re-run (it is an
  illustration, not used).
- Section 17 (F139). Identity Pr = I(f)/L: brute force, 60 random functions. Staircase: with r from 0 the middle gate
  is [#levels <= sum is odd]; non-constant iff S + 1 is a level: verified by evaluating the circuit, L = 6, 10, 14.
  Values at L = 64..4096 reproduced (single bottom 0.0993, 0.0498, 0.0249, 0.0125; m = sqrt(L): 0.671 to 0.683, ratio
  0.845 to 0.855; m = 4 sqrt(L): 0.9999). The second family (r1107_middle_family.py) was not re-run. "Best this method
  gives" is a heuristic statement.
- Paper. pdflatex: 0 errors. lem:Atwo, thm:wires2 agree with Section 13. "Registry entries: R241--R247" should include
  R248. The sentence "the normalised values decrease to 2^(-12.06)" has the same MINOR issue as Section 12.

### Tests (python3, standard library)

    cd audits/scripts
    python3 audit_r1102_r1107_clique_depth3.py const   (1 s)
    python3 audit_r1102_r1107_clique_depth3.py two     (34 s)
    python3 audit_r1102_r1107_clique_depth3.py brute   (35 s)
    python3 audit_r1102_r1107_clique_depth3.py eps     (1 s)
    python3 audit_r1102_r1107_clique_depth3.py count   (1 s)
    python3 audit_r1102_r1107_clique_depth3.py stair   (1 s)

Outputs (abridged):

    const: min log2 c_g = -12.062, c_w(R246) = -13.062, c_w(R248) = -15.056; k = 1000, 2000, 4000: -12.062, -12.073,
           -12.079; limit -12.085; gate > N at k = 38, gate > M at k = 154, R246 wire > M at k = 66, R248 wire > M at k = 50
    two:   L=1024 majority: exact 0.03526, intermediate 0.3583, final 1.1250; ... ; max ratio exact/intermediate 0.375
    brute: k = 3, L = 3, 4, 28 weight vectors, all thresholds: exact <= intermediate bound; max ratio 0.286
    eps:   stated <= derived in 288 of 288 cases; thresholds 99.6, 194.0, 382.5, 759.3 times 1/sqrt(T)
    count: k = 20, t = 100: 2502 (bottom only), 2564 (displayed), 42502 (inputs allowed); c = 24: worst 0.076;
           supplement holds for all k in [10, 300)
    stair: identity confirmed; level criterion confirmed; table values as above

### Not checked

Kane-Williams (depth two and depth three) and the discriminator lemma as quoted; novelty; Monte Carlo scripts r1103,
r1106, r1107_middle_family (illustrations). No independent implementation of a small end-to-end instance exists (the
bounds are vacuous below N about 1000).

### For a later pass

Whether the displayed R250 inequality is actually false in the general model (needs a depth-two circuit for the
multiplexer with fewer than T/(k+1) gates; not settled). New rounds of item 46 in this file. A human expert in
threshold circuits should read Lemma A (run 58) and Lemma A'' first: all Clique bounds rest on them.

## Correction to Pass 1 (run 58), made in run 60 (2026-12-06): Lemma 2, CNF half

Pass 1 recorded "Section 3, Lemma 2. DNF/CNF of a projection of Clique has <= C(N,K) terms: OK". The CNF half is false
and the auditor missed it: the minimum CNF of K-Clique_N has one clause per maximal K-clique-free graph (7 for N = 4,
K = 3; 211 > 2^6 for N = 6; >= 2^(N^2/8)). Found while auditing rounds 1109, 1110, which use the CNF half. Checked
again, line by line, every use of Lemma 2 in this file (Sections 3, 7, 8, the run 58 revision) and in
papers/clique_threshold_depth2.tex: all use the DNF half only, so R241 to R251 are not affected. Annotation and
'Auditor revision, run 60' added to the proof file; a comment added before Lemma 'DNF/CNF ceiling' in the paper
(compiles, 5 pages). Details: audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, Pass 2.

## Pass 3: 2026-12-21 (run 335), second pass over Sections 1 to 7 (rounds 1094 to 1097; R241, R242, R243)

Audited version: blob d163d67be0 (HEAD d50846e), lines 1 to 141 with the auditor notes of runs 58 and 60 that concern
them (lines 282 to 313, 558 to 571). Read completely, each statement re-proved before reading its proof. Angle
different from run 58: tests in parameter ranges not computed before (Lemma 1 up to N = 59; R242 with K >= 8, which is
the hypothesis of the written proof; R243 padding for m = 4, 5, 6), the necessity of the hypothesis K >= 8, an exact
rank test of Lemma 4, and the matching claim of round 1095. Program written from the statements only:
audits/scripts/audit_r1094_r1097_pass2.py (standard library).

### Findings

- Lemma 1: OK. One vertex per class; consecutive layers force prefix parities; non-consecutive layers and different
  blocks are constant 1; address forced; x-edge. N = 2^k + k(2L+1), K = 1 + k(L+1). Random inputs for (k,L) up to
  (4,4) and (3,8): 0 mismatches (omega = K iff A = 1, never above K).
- Section 2 (R241): projection closure (gates, wires, merged parallel wires, zero merged weight) OK; arithmetic
  N = 3n/2 + k, K ~ N/3, N^(5/2) = Theta(M^(5/4)) OK. Conditional on Kane-Williams as quoted. MINOR: 2^k = kL needs
  k | 2^k (use L = ceil(2^k/k) otherwise). NOT checked: the paper (web fetch of arXiv 1511.07860 refused, permission
  not answered; one attempt).
- Lemma 2, DNF half: OK (each K-set gives one term or 0; A restricted to x = e_b has 2^(k(L-1)) isolated ones;
  parity_m; IP_m restricted to y = 1...1 is parity_m). CNF half false (run 60) and the 'saturated' remarks false
  (run 58): both annotations are in place and correct. The pequalnp statements were not checked.
- Section 4 (round 1095): the claim 'no perfect matching of constant-0 pairs for (2,1), (2,2)' confirmed and
  explained: v(i,0,0) has no constant-0 pair. MINOR: the same is true for k = 1 and N0 is odd there, so the data lines
  for (1,1), (1,2) rest on an unstated convention; not reproduced; unused.
- Section 5 (R242): degrees, edge count N * N0 = half of C(N,2), literal/constant edges: OK. Clique analysis re-proved:
  z has no neighbour among w and the p1; a clique with z and z' lies in Z u Z' (size <= 4); otherwise <= omega(G) + 2;
  cliques avoiding Z u Z' are (w) u C0 u C1 on disjoint base vertices with no G-edge between C0 and C1. Case both
  sides contain a walk vertex: each side lies in the at most 3 classes of non-neighbours of a walk vertex of the other.
  Case one side has no walk vertex: it is one address vertex or the dummy (note: an address vertex u_b has
  non-neighbours in k + 2 classes, so the other side can be large, but it is a clique of G: total <= omega(G) + 1;
  this is what the file uses). So omega(H) <= max(9, omega(G) + 2), sharpened to max(7, ...) by run 58: OK.
  New: the hypothesis on K cannot be dropped (false at K = 3); see tests. Observed maximum of |C0| + |C1| with a walk
  vertex on both sides: 4 (three parameter pairs), so the true threshold is probably K >= 4; not proved, not needed.
- Lemma 3: OK; 0 mismatches for m <= 5 (run 58: m <= 4); x-labels only on v(i,.)-mid(i,.,.) edges, y-labels only on
  mid(i,.,.)-v(i+1,.) edges, at most 4 edges per variable (2 for m = 1).
- Lemma 4: OK; MINOR: at most mW + 1 values of a.x, so s(mW+1) + 1; top gate reading inputs directly adds at most 2.
  Exact rational ranks on 54 random circuits (m = 4 to 6): never above 1 + sum over gates of the number of values.
- R243: arithmetic OK with slack (8mW + 1 <= 8NW + 1); regular part rests on note 3 of run 58, reread: OK
  (non-neighbours of a vertex of the Lemma 3 graph lie in at most 3 classes), and now computed for m = 4, 5, 6.
  Forster's theorem as quoted is the standard statement (sign-rank >= sqrt(rows * columns) / spectral norm); not
  re-proved. Chattopadhyay-Mande not opened.
- Section 7: plan only; annotation of run 58 correct.

### Tests (python3 -u audits/scripts/audit_r1094_r1097_pass2.py <name>; times in seconds: lemma1 42, r1095 1, lemma4 2, small 2, r243 18, r242 5)

    Lemma 1: omega(G) = K iff A = 1, omega(G) <= K - 1 otherwise; random inputs, larger parameters
      (k,L)=(2,3) N=18 K=9 trials=400 (A=0: 195, A=1: 205) mismatches=0
      (k,L)=(3,2) N=23 K=10 trials=400 (A=0: 197, A=1: 203) mismatches=0
      (k,L)=(3,3) N=29 K=13 trials=300 (A=0: 166, A=1: 134) mismatches=0
      (k,L)=(4,4) N=52 K=21 trials=100 (A=0: 46, A=1: 54) mismatches=0
      (k,L)=(3,8) N=59 K=28 trials=60 (A=0: 27, A=1: 33) mismatches=0
    Round 1095 (Section 4), claim: constant-0 pairs of the Lemma 1 graph have no perfect matching for k >= 2
      (k,L)=(1,1) N=5: constant-0 pairs 4, constant-1 pairs 2, literal pairs 4; vertices with no constant-0 pair: [('v', 1, 0, 0)]
      (k,L)=(1,2) N=7: constant-0 pairs 5, constant-1 pairs 8, literal pairs 8; vertices with no constant-0 pair: [('v', 1, 0, 0)]
      (k,L)=(2,1) N=10: constant-0 pairs 16, constant-1 pairs 21, literal pairs 8; vertices with no constant-0 pair: [('v', 1, 0, 0), ('v', 2, 0, 0)]
      (k,L)=(2,2) N=14: constant-0 pairs 18, constant-1 pairs 57, literal pairs 16; vertices with no constant-0 pair: [('v', 1, 0, 0), ('v', 2, 0, 0)]
      (k,L)=(3,2) N=23: constant-0 pairs 58, constant-1 pairs 169, literal pairs 26; vertices with no constant-0 pair: [('v', 1, 0, 0), ('v', 2, 0, 0), ('v', 3, 0, 0)]
    Lemma 4: rank of the real matrix sum_j c_j g_j - t J  <=  s (2 m W + 1) + 1, and sign agreement
      cases=54 violations (rank > bound, or rank > 1 + sum of numbers of distinct values of a.x)=0, largest rank/min(bound, 2^m)=0.346
      arithmetic of R243: s (8 m W + 1) + 1 >= 2^(m/2) with m = N/6 gives s >= (2^(N/12) - 1)/((4/3) N W + 1) >= the stated bound
      denominators: 8 m W + 1 <= 8 N W + 1 always: ok
    R242 for small K (below the hypothesis K >= 8): exhaustive, is the hypothesis needed?
      (k,L)=(1,1) K=3 N=25  {(A, omega-K): count} = {(0, 2): 4, (1, 2): 2, (1, 3): 2}  claim holds: False
      (k,L)=(1,2) K=4 N=33  {(A, omega-K): count} = {(0, 1): 8, (1, 2): 8}  claim holds: True
      (k,L)=(1,3) K=5 N=41  {(A, omega-K): count} = {(0, 1): 16, (1, 2): 16}  claim holds: True
      (k,L)=(1,4) K=6 N=49  {(A, omega-K): count} = {(0, 1): 32, (1, 2): 32}  claim holds: True
      (k,L)=(2,1) K=5 N=41  {(A, omega-K): count} = {(0, 1): 32, (1, 2): 32}  claim holds: True
      (k,L)=(2,2) K=7 N=57  {(A, omega-K): count} = {(0, 1): 128, (1, 2): 128}  claim holds: True
      structural count behind the proof: max |C0|+|C1| over pairs of cliques of G with no G-edge between,
      both containing a walk vertex (bound 8 in the file, 6 by run 58)
      (k,L)=(2,2): max |C0|+|C1| found = 4
      (k,L)=(2,3): max |C0|+|C1| found = 4
      (k,L)=(3,2): max |C0|+|C1| found = 4
    Lemma 3: IP_m as a projection; edge partition; label multiplicities
      m=1 N=6 K=3 inputs=4 mismatches=0 max edges per variable=2 partition violations=0
      m=2 N=12 K=5 inputs=16 mismatches=0 max edges per variable=4 partition violations=0
      m=3 N=18 K=7 inputs=64 mismatches=0 max edges per variable=4 partition violations=0
      m=4 N=24 K=9 inputs=256 mismatches=0 max edges per variable=4 partition violations=0
      m=5 N=30 K=11 inputs=1024 mismatches=0 max edges per variable=4 partition violations=0
    R243 regular part (auditor repair of run 58, m >= 3): omega(H) - K on padded Lemma 3 graphs
      m=2 N=49 inputs=16 degree violations=0 {(IP, omega-K): count} = {(0, 1): 10, (1, 2): 6}
      m=3 N=73 inputs=64 degree violations=0 {(IP, omega-K): count} = {(0, 1): 36, (1, 2): 28}
      m=4 N=97 inputs=50 degree violations=0 {(IP, omega-K): count} = {(0, 1): 28, (1, 2): 22}
      m=5 N=121 inputs=18 degree violations=0 {(IP, omega-K): count} = {(0, 1): 4, (1, 2): 14}
      m=6 N=145 inputs=8 degree violations=0 {(IP, omega-K): count} = {(0, 1): 6, (1, 2): 2}
    R242 (Section 5), regime K >= 8 of the written proof (never computed before): omega(H) - K
      (k,L)=(2,3) K=9 N=73 degree violations=0  {(A, omega-K): count} = {(0, 1): 25, (1, 2): 35}
      (k,L)=(3,2) K=10 N=97 degree violations=0  {(A, omega-K): count} = {(0, 1): 22, (1, 2): 18}
      (k,L)=(2,4) K=11 N=89 degree violations=0  {(A, omega-K): count} = {(0, 1): 13, (1, 2): 17}
      (k,L)=(3,3) K=13 N=121 degree violations=0  {(A, omega-K): count} = {(0, 1): 5, (1, 2): 7}

### Verdict

R241, R242: second AI audit: no gap found (conditional on Kane-Williams as quoted). R243: second AI audit: no gap
found on top of the repair of run 58 (conditional on Forster as quoted). Four MINOR remarks, recorded in
'Auditor revision, run 335' of the proof file. No entry in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.

### Not checked / for a later pass

Kane-Williams full text (still the main unverified input of R241, R242: needs a human or an approved fetch);
experiments/s31/r1094 to r1097 scripts and outputs of the author (not opened); a proof that K >= 4 suffices in
Section 5; Sections 8 to 11 (R244 to R247) have no second pass yet: next run.

## Pass 4: 2026-12-21 (run 335), second pass over Sections 8 to 11 (rounds 1098 to 1101; R244 to R247)

Audited version: lines 142 to 281 of blob d163d67be0 (unchanged by the first revision of this run, which only
appends), with notes 2, 4, 5, 6 of run 58. Read completely; Lemma A, Lemma B, the Theorem R245, Lemma A', R246 and
the clique analysis of Section 11 re-derived on paper before reading the proofs. Angle different from run 58 (which
computed 81 fixed weight families): adversarial search for a gate violating Lemma A or Lemma A'.

### Findings

- Lemma 5 (R244 (i)): OK (K = 2 + k(L+1) classes, transversal, both address vertices forced, truth-table edge).
  N as corrected by run 58. R244 (ii) is conditional and superseded by R245; the description of Kane-Williams'
  proof (KW-1, KW-2) is from secondary sources and was not checked; nothing depends on it.
- Lemma A: OK. g|R = [S + sum_i v_(j_i) z_i >= theta] is non-constant iff theta - S lies in the half-open interval
  (sum of negative live weights, sum of positive live weights], of length D <= kM, fixed by the live set J. On the
  piece 'block i attains M' (an event of J alone) the other rank - 1 variables of block i of weight >= M are fixed,
  uniform and independent of everything conditioned on (J, x, other blocks, lighter variables); Erdos: at most
  C(m, floor(m/2)) of the 2^m sign patterns put a sum with |c_j| >= M/2 into an open interval of length M; k + 1
  intervals; the indicator of the piece is dropped, so the expectation over j_i alone remains; rank dominates the
  sorted position; (1 + 2(k+1) sqrt L)/L <= 3(k+1)/sqrt L. No hidden independence is used (in particular none
  between blocks: the other blocks are conditioned on).
- Lemma B: OK (Cover: at most 2 sum_(i <= d) C(P-1, i) <= 2 P^d dichotomies of P points by affine halfspaces of R^d;
  d = S + k, P = 2^k; constant gates and fixed inputs fold into the threshold; fewer than S gates are included).
- Theorem R245: OK. S := 2 E[s'] is a number, not a random variable; {s' <= S} is contained in {f_R in F_S};
  f_R is uniform marginally; so 1/2 <= |F_S| 2^(-T). Arithmetic to s >= sqrt(L)(T - 2(k+1)^2)/(6k^2(k+1)^2): OK.
  Corollary: K/N -> 1/4, N^(5/2)/log^(9/2) N: OK (asymptotic only, run 58 note 5 (b)).
- Lemma A', R246: OK (position among the f support variables, probability f/L of being in the support; two
  Cauchy-Schwarz steps; wires = wires into bottom gates; s_1 remark of run 58). Corollary N^3/log^(9/2) N: OK.
- Section 11 (R247): degrees OK (N0 = 12, 15, 21 computed); clique analysis OK; MINOR: two dummies possible.
  The author's data line 'omega = K + 2 for A = 0' is consistent with the bound; not re-run (run 58 reproduced two
  parameter triples).

### Tests

    python3 -u audits/scripts/audit_r1099_lemmaA_adversarial_pass2.py 12      (about 75 s)
    self-test of the exact evaluation against brute force: 40 cases, disagreements 0
    k=1 L=49 weights 0..6 evaluations=25577: largest p found 0.11457  (Lemma A bound 0.8571, ratio 0.1337; p*sqrt(L)/k = 0.8020) at counts [[0, 49, 0, 0, 0, 0, 0]]
        largest p / (Lemma A' bound) found: 0.1337 at counts [[0, 49, 0, 0, 0, 0, 0]] ; violations of either bound: NONE
    k=1 L=100 weights 0..6 evaluations=8735: largest p found 0.07959  (Lemma A bound 0.6000, ratio 0.1326; p*sqrt(L)/k = 0.7959) at counts [[0, 100, 0, 0, 0, 0, 0]]
        largest p / (Lemma A' bound) found: 0.1326 at counts [[0, 100, 0, 0, 0, 0, 0]] ; violations of either bound: NONE
    k=1 L=225 weights 0..4 evaluations=3497: largest p found 0.05325  (Lemma A bound 0.4000, ratio 0.1331; p*sqrt(L)/k = 0.7988) at counts [[0, 225, 0, 0, 0]]
        largest p / (Lemma A' bound) found: 0.1331 at counts [[0, 225, 0, 0, 0]] ; violations of either bound: NONE
    k=2 L=36 weights 0..3 evaluations=11688: largest p found 0.18741  (Lemma A bound 3.0000, ratio 0.0625; p*sqrt(L)/k = 0.5622) at counts [[0, 36, 0, 0], [0, 36, 0, 0]]
        largest p / (Lemma A' bound) found: 0.0625 at counts [[0, 36, 0, 0], [0, 36, 0, 0]] ; violations of either bound: NONE
    k=2 L=100 weights 0..2 evaluations=3992: largest p found 0.11270  (Lemma A bound 1.8000, ratio 0.0626; p*sqrt(L)/k = 0.5635) at counts [[0, 100, 0], [0, 100, 0]]
        largest p / (Lemma A' bound) found: 0.0628 at counts [[3, 97, 0], [2, 98, 0]] ; violations of either bound: NONE
    k=2 L=400 weights 0..1 evaluations=279: largest p found 0.05640  (Lemma A bound 0.9000, ratio 0.0627; p*sqrt(L)/k = 0.5640) at counts [[0, 400], [0, 400]]
        largest p / (Lemma A' bound) found: 0.0627 at counts [[91, 309], [126, 274]] ; violations of either bound: NONE
    inline arithmetic (python3, in the run): Cover count <= 2^(k(S+k)+1) and the final inequality of R245 for
    k < 40, S < 60: 0 violations; C(m, m/2)/2^m <= 1/sqrt(m) for m < 3000 and
    E[min(1, (k+1)/sqrt(p-1))] <= 3(k+1)/sqrt(L) for L < 3000, k = 1, 2, 5: 0 violations.
  Limits of the search: weights are non-negative integers <= 6 (k = 1) or <= 3, 2, 1 (k = 2), no x-weights (they
  only add independent noise), threshold maximised exactly; the search space is the multiset of weights per block.
  The bound 3k(k+1)/sqrt(L) is below 1 only for L > 36 (k = 1) and L > 324 (k = 2); L = 49 to 400 covers that.

### Verdict

R244 (i), R245, R246, R247: second AI audit: no gap found (second pass). Three MINOR remarks in 'Auditor revision,
run 335, second part' of the proof file. R245 / R246 remain the results of this file that most need a human expert
(novelty and the comparison with Kane-Williams and Chen-Tal-Wang were not checked by any run).

### Not checked / for a later pass

Kane-Williams and Chen-Tal-Wang texts; author programs r1098 to r1101; weights at very different scales across
blocks with k >= 3 (the natural candidate for a gate whose survival probability grows like k rather than sqrt k).
With Passes 3 and 4 the second pass over row 26c-22 is complete.
