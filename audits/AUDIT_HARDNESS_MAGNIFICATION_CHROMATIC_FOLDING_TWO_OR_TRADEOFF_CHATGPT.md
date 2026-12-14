# Audit of proofs/HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF_CHATGPT.md

## Pass 1 (2026-12-14, run 236, second AI audit)

Audited file: blob 0b84a7daa0, repository HEAD a6266b2 (last commit of the file: b16affa). Scope: the whole file
(79 lines, ChatGPT round 40), read line by line. Audited as proofs and rederived by hand: Section 2 (theorem, gate
count, corollary, uniform consequence), Section 3 (Proposition, the E2 corollary, the remark on colour grids),
Section 4 (lower bound 1/(32 b^2), upper bound O(B^-2), the matching statement), Section 5 (XOR / NOR restrictions,
disjointness of initial critical paths, the count g >= 2n - 2, the union bound, the family with four universal
vertices). Not audited: the statements quoted from Chen, Li, Yang (CCC 2022) in Sections 1, 2 and 5 (paper not
opened; the 'CLY additive scale' n / log log n and Lemma 4.8 are taken from the note; the critical-path argument of
Section 5 was rederived independently, see below), round 39 (its one-hot decoder is not needed: the decoder
described here was checked), Section 6 (decision and programme).

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR (remarks and wording; no statement changed).
Everything in Sections 2 to 5 is elementary and self-contained, except the comparison with the scale of CLY.

Findings by statement:

- Section 2, theorem: OK. Bins: b <= 2 sum (sqrt(n_a) + 1) <= 2 sqrt(nq) + 2q (Cauchy-Schwarz). Positive pairs
  have different colours, hence two rows and two columns in two different grids, and H_G = 1. Conversely, with
  exactly two occupied rows r1 < r2 and columns c1 < c2 and H_G = 1, r1, c1 lie in one grid and r2, c2 in another,
  so (r1, c2) and (r2, c1) are not cells; the support is inside {(r1, c1), (r2, c2)} and both are selected because
  both rows are occupied. Inputs whose two rows lie in ONE grid (two vertices of one colour, or three or four
  vertices on a 2 x 2 subgrid) are rejected by the clause 'a different common colour class' of H_G. MINOR 1
  (remark): this last case is where that clause is used; the OR cost is in fact at most 2n minus the number of
  nonempty bins. Decoder: at a node of size 2^j one OR for the presence and j - 1 ORs for the low bits; sum
  O(b). Test T1 (whole cube, 60 graphs), T1b (gates / b tends to 2).
- Corollary and uniform consequence: OK (sqrt(nq) = o(n / log log n) iff q = o(n / (log log n)^2); input length
  of H is d = O(log n), time 2^{O(d)}; H_G is a restriction of H; the implication for C(H_G) is a subtraction).
- Section 3, Proposition: OK. A decoder exists iff f_G is constant on the fibres of Psi. Necessity and sufficiency
  as written. MINOR 2 (remark): (ii) does not imply (i) (two parallel edges alone satisfy (ii)). Test T2a.
- E2 corollary: OK. For complete G and a simple B, a third edge inside the endpoints of two disjoint edges is the
  middle edge of a three-edge path; if the two edges share a vertex a third edge inside their endpoints would be
  parallel to one of them. Star components and b = n + #components: checked. Test T2b (all pairs of partitions,
  n <= 5: the decodable ones are exactly star forests, minimum n + 1 bins).
- Section 4, lower bound: OK. Deleting vertices of degree < d removes fewer than b d = n / 2 edges; for a
  remaining edge e = (u, v) there are at least (deg u - 1)(deg v - 2) choices (a may be parallel to e, then it is
  excluded at v); {a, e, c} has the synopsis of {a, c}; multiplicity at most 6; (d - 1)(d - 2) >= d^2 / 4 for
  d >= 3.16. MINOR 3 (remark): d = n / (2b) need not be an integer, the degrees are >= ceil(d), which only helps;
  n >= 3 is implicit. Averaging over the seeds that accept all positives (probability one) is correct. Test T3.
- Section 4, upper bound: OK. MINOR 4 (remark): the union bound is an equality for w = 3 and w = 4 (an accepted
  placement lies in exactly one 2 x 2 subgrid); exact values in test T4, for example 9/35 at B = 4, w = 3; B >= 2
  is needed. Weight 2 always accepted, weights 0, 1 and >= 5 always rejected: confirmed.
- Matching statement Theta(1 / b^2): OK as an order statement (constants 1/32 below and about 4 / B^2 = 16 / b^2
  above).
- Section 5, restrictions: OK (XOR with the common neighbour set to 1, NOR with a disjoint edge set to 1). Test T5.
- Section 5, disjoint critical paths: OK, rederived without the source. If the initial paths of x_i and x_j
  (fan-out one up to the first branching vertex) share a gate, take the first shared gate G: under any restriction
  of the other variables its two inputs are unary functions u(x_i), v(x_j) and the output is h(G(u, v)) with h
  unary. XOR forces u, v, h bijective and G affine; NOR forces G non-affine; G is the same gate in both
  restrictions. MINOR 5 (wording): 'CLY Lemma 4.8' was not read by the auditor; the argument above does not need it.
- Count: OK. In a circuit without redundant gates the sum of (fan-out - 1) over the n + g - 1 vertices other than
  the output is at most g - n + 1; disjoint paths end at distinct branching vertices or at the output, so
  n <= g - n + 2. MINOR 6 (remark): the count assumes the usual normalisation (no constant or unary gates), which
  costs nothing in B2.
- Union bound: OK (8 binom(n, 2) inputs; essentiality of every variable also follows from the XOR restrictions).
- Family with four universal vertices: OK (two of the four are outside any pair; six colours for K_(h,h)).

Tests: audits/scripts/audit_chromatic_folding_two_or_pass1.py (Python 3 standard library, 4 s).
Command: python3 audits/scripts/audit_chromatic_folding_two_or_pass1.py
Output:

```
T1 folded circuit = f_G on the whole cube: 60 graphs (n <= 12), 54272 inputs: True
T1b one-hot decoder exact for b = 2..1024: True ; gates / b = [0.5, 1.0, 1.375, 1.625, 1.781, 1.875, 1.93, 1.961, 1.979, 1.988]
T2a Proposition of Section 3: 400 random instances (decodable 103, not 297), criterion agrees: True
T2b E2, n = 2: 3 of 4 pairs of partitions are decodable; all are star forests with b = n + #components: True; minimum number of bins 3 (= n + 1: True)
T2b E2, n = 3: 9 of 25 pairs of partitions are decodable; all are star forests with b = n + #components: True; minimum number of bins 4 (= n + 1: True)
T2b E2, n = 4: 35 of 225 pairs of partitions are decodable; all are star forests with b = n + #components: True; minimum number of bins 5 (= n + 1: True)
T2b E2, n = 5: 153 of 2704 pairs of partitions are decodable; all are star forests with b = n + #components: True; minimum number of bins 6 (= n + 1: True)
T3 lower bound of Section 4: 300 synopses (b <= 6, 8b <= n <= 12b): count >= (n/2)(d-1)(d-2)/6 and fraction >= 1/(32 b^2): True ; smallest fraction * b^2 seen = 4.000 (n=18, b=2, style 1); bound 1/32 = 0.031
T4 B = 2: w=0: 0; w=1: 0; w=2: 1; w=3: 1 (bound 1, B^2*p = 4.00); w=4: 1 (bound 1, B^2*p = 4.00)
T4 B = 3: w=0: 0; w=1: 0; w=2: 1; w=3: 3/7 (bound 3/7, B^2*p = 3.86); w=4: 1/14 (bound 1/14, B^2*p = 0.64); w=5: 0
T4 B = 4: w=0: 0; w=1: 0; w=2: 1; w=3: 9/35 (bound 9/35, B^2*p = 4.11); w=4: 9/455 (bound 9/455, B^2*p = 0.32); w=5: 0
T4 B = 5: w=0: 0; w=1: 0; w=2: 1; w=3: 4/23 (bound 4/23, B^2*p = 4.35); w=4: 2/253 (bound 2/253, B^2*p = 0.20); w=5: 0
T5 family K_(h,h) + four universal vertices, h = 1..4: XOR and NOR restrictions for all 154 pairs: True
```

Note on T3: the random synopses tested are far from extremal (fraction times b^2 at least 4); the test confirms the
inequality, not its sharpness; sharpness is the upper bound of T4.

What a later pass should look at: the quoted statements of Chen, Li, Yang (Theorems 1.2 to 1.4, 1.7, Lemma 4.8) in
the source; a gate-level implementation of the whole circuit of Section 2 with an exact gate count.
