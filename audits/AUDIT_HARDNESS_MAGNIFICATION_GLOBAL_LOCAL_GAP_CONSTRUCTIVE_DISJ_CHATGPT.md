# Audit of proofs/HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ_CHATGPT.md

## Pass 1 (2026-12-15, run 255, second AI audit)

Audited file: blob 83efcb138f, repository HEAD f60a0a5 (last commit of the file: 35e4fa7). Scope: the whole
file (123 lines, ChatGPT round 50), read line by line. Audited step by step: Section 1 (definition of LNK_A
and the counting of tables), Section 2 (Theorem A, Corollaries A1, A2, boundary cases), Section 3 (Theorem B
and its variants), Section 4 (trilemma, Theorem C), Section 6 (Theorems D, E), Section 7 (Proposition F,
free-transition prefix trie).
NOT audited: the statements quoted from HLO (Section 1) and from CJSW and TR25-045 (Section 6); they were not
opened, and no proof step of the file depends on them (Theorems A to F are proved directly). Sections 5 and 8
(decisions). Used but not rechecked at the level of the machine model: the time M poly(n,s) and space
poly(n,s) of the online merge on a one-pass machine under P = NP (MMW, rounds 45 to 47). What was checked of
it: the logic of the merge with arbitrary valid representatives (choice invariance, round 45 Section 6,
audited in this run, and test T7), and the arithmetic that fits poly(n,s) under b(n).

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR.

Findings.

- Section 1, counting: OK. Programs of length <= p: 2^(p+1) - 1; a valid program determines T[a] for every
  address (all non-failing branches agree and one exists), hence one table. max(description, time) and the sum
  differ by a factor at most 2.
- Theorem A: OK. Good_A(D, T) = (for all a, w: branch w halts within p steps and outputs T[a] or failure) and
  (for all a there is w succeeding): a Pi_2 predicate over a P^A simulation, all strings of length <= N; (1)
  is Sigma_k for a fixed k. The greedy keeps the invariant "the current prefix has a hard extension", so the
  output is hard and is the lexicographically first hard table; N queries. Test T1 (53 easy sets, including a
  toy circuit measure and random easy sets of the maximal size 2^(p+1) - 1 for every p <= N - 1; control with
  no hard table). MINOR 1: p <= N - 1 suffices.
- Corollary A1: OK. PH = P gives B in P; the generator has a description of O(log n) bits; LNK > floor(N/2)
  and LNK integer give LNK > N/2.
- Corollary A2: OK as stated (contrapositive of A1: under P = NP the family T_n has a global description of
  O(n) bits and LNK > N/2, which is not poly(n) for any exponent). The oracle version: B depends on A, said.
- Boundary cases: OK (local time poly(N): simulate the generator and select the bit).
- Theorem B, (3): OK. Injectivity gives 2^ell distinct tables, fewer than 2^(p+1) of them are easy. Prefix
  depending on r with injectivity, fibres of size 2^h, union bound over q adaptive trials with fresh
  suffixes (each conditional probability obeys the bound): OK. Test T2 (980 easy sets, exact probabilities;
  control: the bound without the factor 2^h is violated by non-injective encodings, 2120 cases). The
  comparison with HLO Lemma 46 (ell >= max(|x|,|y|)) rests on the quoted statement, not opened.
- Section 4 (i), (ii): OK (representation statements only, as said).
- Theorem C: OK. Common witness iff x = y; fooling-set argument with y = x. MINOR 2: the "individual
  constraints" are the 2M one-bit tests; with one witness per index the relation is still equality. Test T3
  (M <= 4 exhaustive for the three readings; 500 random machines with 2^M - 1 states all err).
- Theorem D: OK, conditional on the resource bounds of the online merge (see scope). The machine: clocks, a
  default answer on failure, cap s = 2^floor(sqrt(n)/K). If CC(x||y) <= s every node of the merge tree is
  feasible and the root representative computes x||y exactly, so the succinct-DISJ test (an NP predicate on
  the circuit) is exact; a refuter of size n^k <= s is answered correctly for all large n, contradiction with
  "infinitely often". MINOR 3 (definition of refuter, order of quantifiers), MINOR 4 (constants). Tests T6,
  T7.
- Theorem E: OK, same structure; position-dependent transitions, at most v2(i) <= n + 1 merges at position i
  (T7), stack of at most n + 2 representatives of O(s log s) bits each. PH in P/poly under NP in P/poly is
  the standard argument (also round 45, Theorem A).
- Proposition F: OK. 2^r prefixes, 2^q states, r = q + 1 <= M; y = e_j with x_j != x'_j gives different DISJ
  values and equal outputs. MINOR 5: explicit circuit of at most 6r + 4n + 10 gates, verified on all 2M
  addresses (test T4, 224 random machines, n = 3..6, q = 1..7; max gates/(r+n) = 3.33).
- Section 7, converse (prefix trie): OK. log2 of the number of tables of size <= s is O((s+1) log(s+n+2));
  distinct extendible prefixes at a position are at most the number of tables; a live final prefix is a full
  table of the promise. MINOR 6 (position supplied by the non-uniform transitions). With s = floor(b/(C n))
  the state bound holds and s exceeds every n^k eventually. Test T5 (8-bit tables, s = 0..3: no error on
  the promise, live states <= number of easy tables; outside the promise the machine errs for either default,
  as expected).

Tests. Command: python3 audits/scripts/audit_global_local_gap_pass1.py (0.5 s; uses
audits/scripts/audit_toy_circuits.py, exhaustive enumeration of circuits over {AND, OR, NOT} with free
constants). Output:

    T1 prefix search = lexicographically first hard table: True (53 easy sets, p up to N-1 = 7); control with all tables easy returns an easy table: True
    T2 bound (3): exact probabilities <= min(1, 2^(p+1-ell)): True (980 easy sets, worst prefix, worst injection, fibres 2^h); control, plain bound violated by non-injective encodings: 2120 cases
    T3 Theorem C: common witness iff x = y, independent witnesses per one-bit test accept all, independent witness per index is again equality: True (M <= 4); random machines with 2^M - 1 states erring: 500/500
    T4 Proposition F: collision, singleton, wrong answer and explicit circuit for x || e_j verified on all 2M addresses: True (224 random machines, n = 3..6, q = 1..7); gates <= 6r + 4n + 10, max gates/(r+n) = 3.33; control r = q: injective states possible: True
    T5 prefix trie on 8-bit tables (n = 2): True
        s=0: 5 easy tables, max live states 5, errors on easy tables 0, errors outside the promise (default 0 / 1) 79 / 172
        s=1: 14 easy tables, max live states 14, errors on easy tables 0, errors outside the promise (default 0 / 1) 76 / 166
        s=2: 40 easy tables, max live states 40, errors on easy tables 0, errors outside the promise (default 0 / 1) 68 / 148
        s=3: 84 easy tables, max live states 84, errors on easy tables 0, errors outside the promise (default 0 / 1) 56 / 116
        Section 7 numbers, C = 4: (n, (s+1)log2(s+n+2)/b, log_n s): (100, 0.020, 0.15), (400, 0.006, 1.08), (1600, 0.004, 2.57), (6400, 0.003, 5.17)
    T6 thresholds: least n0 such that for all n0 <= n <= 10^7 (checked on a grid):
       c = 1, K = 2: (n s)^c <= b(n) from n > 196; s >= n^1 from n > 323; s >= n^2 from n > 2115; s >= n^3 from n > 5731
       c = 2, K = 3: (n s)^c <= b(n) from n > 4891; s >= n^1 from n > 1088; s >= n^2 from n > 6082; s >= n^3 from n > 15735
       c = 3, K = 4: (n s)^c <= b(n) from n > 29654; s >= n^1 from n > 2303; s >= n^2 from n > 12407; s >= n^3 from n > 33395
       control K = c = 2: inequality false at 3309 of 3309 grid points n > 100
    T7 online merge stack with arbitrary valid representatives: success iff CC <= s, representative = the table, merges at position i = v2(i) <= n+1, max stack depth 3 <= n+2: True (2304 runs, all 256 tables, s = 1, 2, 3)
    ALL OK [True, True, True, True, True, True, True]

Limits of the tests: T1 and T2 use toy "easy" sets in place of LNK_A (the proofs use only the cardinality and
the decidability of the set); the PH membership of predicate (1) is checked by reading only. T7 works with
Boolean functions as representatives, not with circuit encodings, and does not measure time or space.

A later pass should look at: the HLO statements quoted in Section 1 and in Section 3 (Definition 15, Lemma
46); the one-pass machine implementation of the merge within O(M b(n)) time (MMW Theorem 1.2); CJSW Theorem
1.4 against Theorem D.
