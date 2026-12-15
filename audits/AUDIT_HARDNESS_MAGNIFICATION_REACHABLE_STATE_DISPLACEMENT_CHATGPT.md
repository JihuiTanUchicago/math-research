# Audit of proofs/HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT_CHATGPT.md

## Pass 1 (2026-12-15, run 254, second AI audit)

Audited file: blob 852d2cad84, repository HEAD ee38b44 (last commit of the file: bab1344). Scope: the whole
file (120 lines, ChatGPT round 46), read line by line. Audited step by step: Section 2 (complete invariant
(1), succinct lift, equivalence (2), randomised and list variants), Section 3 (claim (3) rederived directly,
reached-state test (4), the K-YES-table generalisation), Section 4 (deterministic and randomised query
bounds, the F_phi variant), Section 6 (the whole proof of (5): k-wise independence, counting (6), hybrid
bound (7), coupling, boundary checks).
NOT audited: Section 5 (the statements quoted from Atserias-Muller and the uniformity of the MMW
construction were not checked against the papers; the paragraph is a literature assessment and no later
proof step of this file uses it); Section 7 and the references. Imported and not read: Boppana's
average-sensitivity bound and Braverman's limited-independence theorem (used in Section 6 in their
standard forms); MMW for the model of Section 1; round 45 (claim (3) was rederived here and does not need
it).

Verdict: second AI audit: no gap found. Section 6 conditional on the two imported theorems (Boppana,
Braverman). No GAP, no ERROR, six MINOR.

Findings.

- Section 2, (1): OK, with MINOR 1: "extendible" must mean that the restriction to I_v has a circuit of
  size <= s (successful state at v). With the failure state the equivalence is false: all restrictions
  without a small circuit share it (test T1, control). Proof checked: the state is a function of the bits
  of I_v; a successful state contains a circuit D with D = f = g on I_v.
- Section 2, lift: OK. n = K(m+1), |C_phi| = O(m) <= n^c for K large (c >= 1), n - O(log n) >= m free
  bits; phi unsatisfiable iff C_phi restricted to I_v is zero iff the states are equal, by (1); both tables
  are extendible.
- Section 2, (2), reverse direction: OK, with MINOR 2: the strategy has to be named precisely: the state
  at v is the lexicographically first circuit of size <= s agreeing with the table on I_v (failure if
  none). It is a function of the bits of I_v, hence of the child states (each successful child circuit
  gives the table on its interval; a failed child forces failure), so it is a valid bottom-up strategy.
  Given a succinct C, each bit of the state is in P^(Sigma_2) (prefix search with the predicate "there is
  a circuit with this prefix agreeing with C on I_v"), and NP in P/poly gives PH in P/poly (NP/poly in
  P/poly, then induction on the levels).
- Section 2, randomised lift: OK. Accept iff the output equals the hardwired z: probability >= 2/3 if phi
  is unsatisfiable, <= 1/3 otherwise (the correct state differs from z); majority over O(m) runs, then a
  union bound over at most 2^(m+1) encodings. List variant: OK (z is semantically wrong on I_v when phi is
  satisfiable); test T1.
- Section 3, (3): OK, rederived: if phi(x0) = 1, fixing x = x0 (constants are in the basis, so the size
  does not increase) turns a circuit for F_phi into one for H, so CC(F_phi) >= CC(H) > s; if phi is
  unsatisfiable F_phi = 0. Needs CC(0) <= s only.
- Section 3, (4): OK. The child table on an H = 1 block is phi (after the fixed padding), extendible since
  |phi| <= s; feasibility at the root iff phi is unsatisfiable iff that table is zero iff state_i = z_i.
  Equality of two b-bit strings: O(b) gates. Test T1 with a toy measure closed under restrictions (ANF
  degree <= 2, H = h1 h2 h3) and five arbitrary hash-keyed choices of representatives.
- Section 3, generalisation: OK. A NO table differs from each YES table on the union of the child
  intervals, hence in at least one child, hence in the tuple of states. The K tuples are advice that
  depends on the strategy (stated).
- Section 4, deterministic: OK. Randomised: OK, with MINOR 3: the constant is E[number of distinct queries
  on zero] >= 2^r / 3 (for each a the two output distributions put mass >= 2/3 and <= 1/3 on z, so the
  coupled outputs differ with probability >= 1/3; they can differ only if a is queried on zero). Test T2.
  For F_phi the exponent is the number of formula variables x (a query (h, x, z) separates F_0 from
  F_delta_a only if x = a and H(h) = 1), not the address length (MINOR 4).
- Section 6, X: OK. Values of a random polynomial of degree < k at k distinct points are independent and
  uniform; a nonzero F_2-linear functional of a uniform field element is a uniform bit. Test T3 (GF(16),
  k = 3, exhaustive). Circuit size poly(n, k) < 2^ceil(sqrt n) for large n.
- Section 6, (6): OK. V(N,r) <= (eN/r)^r, binom(N,2r) >= (N/2r)^(2r), so the logarithm of the ratio is at
  most -r log_2(N/r) + r(log_2 e + 2) + log_2(r+1); log_2 |E_s| = O(s log s) = N^o(1). Test T4 (exact
  integers, 247 pairs, and one explicit instance).
- Section 6, (7): OK, with MINOR 5: the left side of (7) is a probability over X and J; the limited
  independence step is applied for each fixed J and the influence step is an average over J. The exact
  inequality E_J Pr_U[f(U) != f(U + 1_J)] <= (t/N) I(f) holds for every Boolean f (test T5, equality for a
  dictator); t/N <= 2 delta + 2/N. The predicate f(x) xor f(x + 1_J) has depth d + 2 and size 2 N^K + O(1).
- Section 6, conclusion: OK. Pr[accept X] >= 2/3, Pr[accept Y] <= 1/3 + Pr[Y is not NO]; equal sketches
  give equal outputs under the coupling of the seed and of the decoder coins. MINOR 6: (5) is asymptotic
  (n large in terms of d, K, epsilon, so that the tables X are in E_s and N^-3 << delta).
- Section 6, boundary checks: OK. Sampling upper bound: m = O(delta^-1 log |E_s|) coordinates and the
  consistency decoder (test T6 on a toy class); it matches (5) up to the factor N^o(1) log factors, a
  consistency check of the theorem.

Tests. Command: python3 audits/scripts/audit_reachable_state_displacement_pass1.py (4 s). Output:

    T1 ok: toy measure (degree <= 2): (3) for 128 phi; (1) injective on 3 children; (4) and the list test equal feasibility in 640 (strategy, phi) pairs; control: 128 distinct non-extendible restrictions share the failure state
    T2 ok: 4000 random adaptive deterministic algorithms on r = 3: outputs on zero and delta_a differ only for queried a (1 of them separate all 8 and query all 8); hence E[#distinct queries on zero] >= 2^r / 3 for 2/3-correct randomised lifting; F_phi queries separate one assignment each
    T3 ok: tables of bit functionals of polynomials of degree < 3 over GF(16) are exactly 3-wise uniform (3 functionals, all 560 triples, 4096 polynomials); 13 coordinates are not uniform (only 2^12 tables)
    T4 ok: V(N,r) <= (eN/r)^r, binom(N,2r) >= (N/2r)^(2r) and log2(V/binom) <= -r log2(N/r) + r(log2 e + 2) + log2(r+1) on 247 pairs (N, r), exact (max slack -3.40); instance n = 400, eps = 1/2: log2 of the union bound < -2^200
    T5 ok: E_J Pr_U[f(U) != f(U + 1_J)] <= (t/N) I(f) exactly on 120 (f, t) pairs (N = 10, all J); equality for the dictator (30 pairs)
    T6 ok: coordinate sampling with m = ceil(ln(3|E|)/delta) samples rejects far tables with probability >= 2/3 (toy class of 512 affine tables, exact union bound, worst 0.0034)
    ALL TESTS PASSED

A later pass should look at: Section 5 against the texts of Atserias-Muller (Theorems 11, 27) and MMW
(Theorem 1.1, Lemma 3.1); the exact exponent in Braverman's theorem for the quasipolynomial extension;
T2 has only one random algorithm that separates all positions (the statement is structural, the test is
weak there).
