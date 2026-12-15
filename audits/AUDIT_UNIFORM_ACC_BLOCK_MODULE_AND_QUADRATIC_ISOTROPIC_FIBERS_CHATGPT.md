# Audit of proofs/UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS_CHATGPT.md

## Pass 1 (2026-12-15, run 259, second AI audit)

Audited file: blob 7815356d19, repository HEAD 5c389d9 (last commit of the file: 64bf00d). Scope: the whole file
(148 lines, ChatGPT round 72), read line by line. Audited as proofs and rederived by hand: Section 2 (Lemma A),
Section 3 (Theorem B, steps 1 to 4, the example), Section 4 (Theorem C, steps 1 to 3 and the parameter count),
Section 5 (Proposition D and the dimension remark). With tests: Theorem B steps 2 to 4, Theorem C (exhaustive),
Proposition D. By reasoning only: Lemma A, the PH bookkeeping of Theorem B step 1 and of the basis extraction, the
black-box parity remark of Section 5. NOT audited: Santhanam CCC 2023 (Theorem 21, Theorem 42, Definition 18):
not opened in this run, so the exact hypothesis of the hitting generator (acceptance threshold, size and depth
range) and of the transfer theorem are taken from the note; round 71 was not opened (Lemma A restates what it
needs from it: the log-wise independent mask); the literature paragraph of Section 1; the author's JavaScript
tests of Section 6 (program not in the repository; replaced by independent tests); Section 7 (record).

Verdict: second AI audit: no gap found, CONDITIONAL on Santhanam Theorems 21 and 42 as quoted. No GAP, no ERROR,
six MINOR (one wording slip, five remarks; no statement changed).

Findings by statement:

- Lemma A: OK. Fibers with K >= c n^kappa / (log n)^C carry mass 1 - o(1), so their mass-weighted density is
  >= 2/3 - o(1) and one has density >= 1/2. Mask rate rho = n^(eta/2) / K (K is known from the fiber); a gate of
  support s <= n^(kappa - eta) meets at most s orientation coordinates because distinct orientation bits own
  disjoint nonempty coordinate sets; with (ceil(log2 n))-wise independence Pr[intersection >= t] <= C(s, t) rho^t
  <= (s rho)^t = (O((log n)^C n^(-eta/2)))^t, superpolynomially small, so the union over n^b gates is o(1) for
  every fixed b. Chebyshev with pairwise independence gives |J| >= c' n^(eta/2). The product of the four factors
  is 2^(-n + floor(sqrt(u)) - O(log^2 n)) with u = |J|. MINOR 1 (remark): the generator is applied to a circuit of
  size n^b + n^(O(1)) = u^(O(b / eta)) and depth d + 2 on u variables with density >= 1/2; that Theorem 42 hits
  every such family for large u is the cited statement (unread).
- Theorem B step 1: OK by reasoning (3^|I| literal sets per component, polynomially many patterns, fixed-level PH
  queries). The multiplicity promise of (a) is used exactly here.
- Step 2: OK. MINOR 2 (wording): 'every strict module inclusion increases cardinality by at least two' must read
  'multiplies the cardinality by at least two' (a proper subgroup has index >= 2); the count floor(A log2 n) of
  successful steps uses the factor. Nonmembership can also be decided by enumerating the at most M^r <= n^(A log2 M)
  combinations. Test U1 (chain of spans at least doubles at every step; all rows in the final span).
- Step 3: OK. 2^B >= (n + 2)^(A log2 M + 3) and at most one singleton per signature, at most M^r <= n^(A log2 M)
  signatures, so the singleton fraction is <= n^(-3). Invariance: a gate row is a Z_M-combination of the generator
  rows, so its block sum is constant on a signature class; (M / m) is injective Z_m -> Z_M; the leftover is frozen
  and additive constants do not move. Test U1.
- Step 4: OK. The cells are products over blocks of pairs or singletons, hence a partition into cells of size 2^K
  with coordinatewise literal parameterization; K = J0 with probability >= 1 - n^(-2). Lemma A applies with
  kappa = 1, C = 1, eta = delta (0 < delta < 1). MINOR 3 (wording): in (c) 'Equivalently' holds up to the constant
  A only (|module| <= n^A gives <= A log2 n generators; r generators give |module| <= M^r).
- Example (j literal MOD_3 gates on n = 2^j variables): OK.
- Theorem C step 1: OK. L B = r L (L - 1) + L <= n for r >= 1; r (j - 1) < B equations in B unknowns; W totally
  isotropic; q_h(x0 + sum z_j v_j) = q_h(x0) + sum z_j [q_h(v_j) + B_h(x0, v_j)].
- Step 2: OK. q_h is affine in z on the whole coset x0 + W and the w'_l annihilate its linear part, so q_h is
  constant on every coset of W'(x0) inside x0 + W, not only on x0 + W'(x0).
- Step 3 and the count: OK. K = floor(L / (r + 1)) >= 1 needs n >= 2 (r + 1)^3. MINOR 4 (remark): this explicit
  threshold is what 'floor losses are absorbed for large n' means. Test U2: exhaustive for n = 16 and 18 (four
  parameter sets): 2^(n - K) fibers, all of size 2^K, every q_h constant on every fiber, directions with disjoint
  supports. Control: using the second-stage space of one coset for all cosets breaks constancy at 24576 of 65536
  points, which confirms that the dependence on the canonical representative in Step 3 is necessary.
- Proposition D: OK. q is invariant under complement, f is an involution, the linear parts of the f_i are the unit
  vectors (rank n), (f_1, f_2) is uniform so OR(f_1, f_2) has density 3/4. Test U3 (n = 4, 8, 12).
- Section 5, last paragraphs: the uniform lower bound for the two subclasses rests on Santhanam Theorem 21 (unread).
  MINOR 5 (remark): the status table row 'Uniform lower bounds for stated subclasses: follows from Santhanam
  Theorem 21' is 'conditional on the cited theorem' in this audit.
- Section 6: MINOR 6 (record): the author's program is not in the repository; the identities were retested
  independently, not rerun.

Tests: python3 audits/scripts/audit_uniform_acc_block_module_quadratic_fibers_pass1.py (6 s), output:

    U1 Theorem B: instances 6  n [50, 51, 50, 52, 50, 50]  |module| [36, 36, 36, 36, 36, 36]  generators r [3, 3, 3, 2, 4, 3]  max bins per block [36, 36, 36, 36, 36, 36]  residue equalities 14400 all hold; controls (other signature changes a residue) 360 all detected
    U2 Theorem C exhaustive: n 16 r 1 L 4 B 4 K 2  fibers 16384 all of size 4  every q_h constant on every fiber;  distinct second-stage bases used: 4096
    U2 Theorem C exhaustive: n 16 r 2 L 3 B 5 K 1  fibers 32768 all of size 2  every q_h constant on every fiber;  distinct second-stage bases used: 8192
    U2 Theorem C exhaustive: n 16 r 1 L 2 B 2 K 1  fibers 32768 all of size 2  every q_h constant on every fiber;  distinct second-stage bases used: 16384
    U2 Theorem C exhaustive: n 18 r 2 L 3 B 5 K 1  fibers 131072 all of size 2  every q_h constant on every fiber;  distinct second-stage bases used: 32768
    U2 control (W' of one coset used for all cosets): points whose q-value differs from the representative: 24576
    U3 Proposition D: n = 4, 8, 12: f is a bijective involution, q invariant under complement, OR(f_1, f_2) has density 3/4

Limits of the tests: U1 uses explicit gate lists (moduli 2, 3, 6, components of size <= 3, blocks of >= 10
variables) and tests the generating list, the pairing and the invariance, not the PH access; U2 takes L and B as
free parameters with B = r (L - 1) + 1 (the formula for L in terms of n only matters asymptotically); no test of
the mask, of the generator or of any probability over fibers beyond the exact cell sizes.

A later pass should look at: Santhanam Theorems 21 and 42 (exact hypotheses); round 71 Section 5 (the mask) when
round 71 is audited (proofs/UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md, no audit file).
