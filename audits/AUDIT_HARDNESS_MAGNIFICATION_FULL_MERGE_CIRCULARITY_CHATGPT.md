# Audit of proofs/HARDNESS_MAGNIFICATION_FULL_MERGE_CIRCULARITY_CHATGPT.md

## Pass 1 (2026-12-15, run 255, second AI audit)

Audited file: blob 24fe9cc76c, repository HEAD f60a0a5 (last commit of the file: 35e4fa7). Scope: the whole
file (130 lines, ChatGPT round 45), read line by line. Audited step by step: Section 4 (definitions,
Theorems A and B, self-tests), Section 5 (Rules C and D, the example), Section 6 (choice invariance lemma,
conditional size bound N poly(s), union-of-reachable-states trap and its corollary).
NOT audited: Section 2 (table of statements of OPS, MMW, CHMY and the two Li preprints; none opened) and
Section 3 (scope of CHOPRS, not opened); they are literature reports and the proofs of Sections 4 to 6 do
not use them, except the MMW parameters (ell = s^3, d about ell/(100 s log s)) in the remark after Theorem B,
taken as quoted. The claim of Section 1 that MCSP[s] outside N polylog N size gives NP not in P/poly (MMW)
was not rechecked. Section 7 and the references not audited. Round 46 (row 31az) uses this file's family
F = H AND phi and was audited in run 254 with its own rederivation.

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR.

Findings.

- Theorem A, reverse direction: OK. Validity of D is a coNP test; "no smaller or earlier valid candidate" is
  Pi_2; each output bit is in PH. NP in P/poly gives PH in P/poly (NP/poly in P/poly, induction on levels).
- Theorem A, forward direction: OK. phi of m bits is a circuit of size <= m <= n <= s on n = K(m+1)
  variables; both instances (C = phi and C = 0 on [0, 2^n)) are feasible; the canonical output is a function
  of (n, s, the function), so the outputs agree iff phi is identically zero (MINOR 1). The boundary remark
  (an arbitrary witness could be phi itself) is correct.
- Theorem B, membership: OK (Sigma_2).
- Theorem B, reduction: OK. k = ceil(log2(B s log2(s+2))), q = 2^k in [B s log2(s+2), 2 B s log2(s+2));
  number of circuits of size <= s on k inputs <= (s+1) (16 (s+k+2)^2)^s (s+k+2) <= 2^(8 s log2(s+k+2)); so
  B = 16 gives a function H_m on k variables with CC > s (MINOR 2, test U2). n = K(m+1) >= m + k for large m.
  F(h,x,z) = H_m(h) AND phi(x) on the blocks h = a (h the leading bits, MINOR 2). phi unsatisfiable: F = 0,
  accept. phi satisfiable at x0: a size-s circuit for F restricted to x = x0 computes H_m with size <= s
  (constants are free, MINOR 3), contradiction. Each C_a is phi or 0, of size <= s. Test U1: toy instance
  k = 3, two formula variables, s = 3, all 172 hard H and all 14 formulas of size <= 3: FEAS accepts iff
  phi = 0 (2408 pairs); control: with an easy H the reduction fails (114 accepted pairs with phi != 0);
  restrictions never increase the size (8720 restrictions of the 872 easy functions on 5 variables).
- Theorem B, witness selection and the remark on the MMW regime: OK (a selector has a success bit; under the
  collapse CAN is a selector). q <= d is asymptotic (MINOR 4). The limits stated (not for s = 2^sqrt(n), not
  uniform, not for reachable canonical inputs) are correct.
- Self-tests of Section 4: OK (phi = 0, phi = 1, easy H, one interval).
- Section 5: OK. The example (all children equal to one circuit C: feasibility trivially true,
  canonicalisation coNP-hard by Theorem A) is correct.
- Choice invariance lemma: OK. Induction: a successful node's representative agrees with the table on the
  union of its leaves; given successful children, feasibility of the node is equivalent to "the table on the
  node's interval has a circuit of size <= s"; a failed child certifies that already its sub-interval has
  none. MINOR 5. Test U4 (all 256 tables on 3 address bits, s = 1, 2, 3, tree shapes 2-2-2, 4-2, 2-4, 8,
  random valid choices: 9216 runs; control: a solver matching only its first child gives 2520 wrong root
  bits).
- Size bound N poly(s) for a strategy correct on its reached states: OK (O(N) nodes).
- Union-of-reachable-states trap: OK. The table equal to D_i on I_i; inside the subtree of child i every
  non-leaf node answers D_i, which is legal because D_i has size <= s and agrees with the table on every
  sub-interval of I_i; the node then receives exactly (D_1, ..., D_d). MINOR 6 (consistency of the overrides
  as part of one strategy). Test U5 (binary tree on 3 address bits: all 1796 pairs (D_1, D_2), s = 1, 2).
  The corollary and the boundary (children must be non-leaves) are correct.

Tests. Command: python3 audits/scripts/audit_full_merge_circularity_pass1.py (1.3 s; uses
audits/scripts/audit_toy_circuits.py). Output:

    U1 Theorem B, toy (k = 3, 2 formula variables, s = 3, 257202 circuits enumerated, 872 easy functions on 5 variables): FEAS accepts iff phi = 0 for all 2408 pairs (H hard: 172 functions, phi: 14): True; control, easy H with phi != 0 accepted: 114 cases; restrictions never increase the size: True (8720)
    U2 counting: log2 #circuits <= 8 s log2(s+k+2), q = 2^k > 8 s log2(s+k+2) and q <= 32 s log2(s+2) with B = 16: True (2008 values of s up to 10^12, max ratio 0.830); the version with slack, q > 8 (s+3) log2(s+k+5), fails only for s in [1, 2, 3, 5]; exact toy: 84 of 256 functions on 3 variables have size <= 3
        q <= d = s^2/(100 log2 s) holds exactly from s = 1323337 on (bound q <= 32 s log2(s+2), B = 16)
    U4 choice invariance: root success iff CC(table) <= s, root representative = table: True (9216 runs: all 256 tables, s = 1, 2, 3, tree shapes 2-2-2, 4-2, 2-4, 8, random valid choices); control, solver matching one child only: 2520 wrong root bits
    U5 union of reachable states: for every pair (D1, D2) of size <= s the root of the 2-2-2 tree receives exactly (D1, D2) under a legal strategy: True (1796 pairs, s = 1, 2; 900 feasible)
    ALL OK [True, True, True, True]

Limits of the tests: representatives are Boolean functions, not circuit encodings (two circuits of the same
function are identified), so nothing about canonical encodings (Theorem A) is tested numerically; U1 is at
one toy size on the basis {AND, OR, NOT}; the PH memberships are checked by reading only.

A later pass should look at: the statements of Section 2 against the papers (MMW Theorems 1.1 to 1.4 first,
since the main objective of Section 1 rests on them); Section 3 against CHOPRS; a toy test of Theorem A with
real circuit encodings.
