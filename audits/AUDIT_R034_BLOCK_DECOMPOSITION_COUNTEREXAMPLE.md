# Audit of proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md (LB42)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 48

- Audited blob: 8334d74021 before the auditor revision (last commit touching the file: 3c64a7c; HEAD 7ed82b3).
- Scope: the whole file (81 lines) and the archived script
  experiments/exterior-lb/r034_generalization/block_decomposition/check.py (read completely, control flow
  included; function check_shears re-run, function run_solver read but not run: no Z3 here).
- Script: audits/scripts/audit_equality_obstruction_lb42.py (mode lb42).
- Verdict: second AI audit: no gap found. Three notes appended to the proof file ("Auditor revision").

### Findings

1. Setting. Strength p of xT by Theorem M: OK (as in LB40). P = span of the x-free parts of all factors is
   unchanged by any invertible change of the factor list: OK. If every product is supported on some
   span(x) + W_i then P is a sum of subspaces of the Lambda^2 W_i, hence stable under every pi_i: OK.
2. The two products for block 1 both equal x u_1 v_1 w_1. OK by hand: (x u_1)(u_1 ell) = 0;
   (u_1 v_1 + x v_1)(u_1 w_1 + v_1 ell) = x v_1 u_1 w_1, the other three terms contain a square.
3. Minimality (p products), rho = p + j. OK: the block-local generators are distinct monomials supported in
   different blocks or distinct inside a block; the corrected generator is the only one containing its block-1
   monomial (v_1 w_1, respectively u_1 w_1).
4. pi_1 of the corrected factor is not in P when ell != 0. OK: only the corrected factor contains that block-1
   monomial, and its cross-block monomials (u_1 or v_1 times a variable of another block) occur in no other
   generator. Hence both families give lifts that no symplectic change of factor basis makes blockwise.
5. Every rho = p..2p. OK: family 1 gives p..2p-1, family 2 gives p+1..2p. MINOR: the archived script fixes all
   other blocks to the first type, so it covers rho = p and p + 1 only; the auditor script covers every choice.
6. Paragraph on LB40. OK: with all blocks of the first type, l_i = u_i, C_1 = v_1 w_1 + u_1 ell, and
   sum l_i (C_i + d_i) = u_1 u_1 ell = 0, so the example lies inside the LB40 parametrization. The two-row remark
   (replacing B by B + D changes (A + x_1 b) B by A D + x_1 b D) is a one-line expansion: OK.
7. MINOR: the "fixed-lift conjecture" is not stated in the repository (grep: only this file, the registry row,
   README and OPEN_PROBLEMS mention it). The registry row states the invariance failure only, which is proved.
   Statement of the conjecture as understood added to the auditor revision.
8. Two-row decision model. Encoding read against the text: variables x_0, x_1, y, z, w = 2 + 3p = 23; target
   monomials x_a y_b z_(a+b) w_(a+lam b), a = 0, 1 (tuples increasing, so the membership test is right); for each of
   the C(23,4) = 8855 quadruples the XOR of 7 x 3 x 2 = 42 conjunctions is the coefficient of that monomial in
   sum A_i B_i; 2 x 7 x 253 = 3542 Booleans. So SAT iff the form is a sum of at most 7 products on these 23
   variables, and restriction to the variables of the form loses nothing (set the others to zero). OK. Recorded
   outcome: UNKNOWN (timeout); the file claims nothing from it. Not run by the auditor. The remarks on LB22,
   LB37, LB30 (why no extra constraints) were not checked; they are not used.

### Tests

    python3 audits/scripts/audit_equality_obstruction_lb42.py lb42

    lb42 p=3: family1 rho=3: 64 lifts, 63 not block-preserving, family1 rho=4: 128 lifts, 126 ..., family1 rho=5:
      64 lifts, 63 ..., family2 rho=4: 64, 63; family2 rho=5: 128, 126; family2 rho=6: 64, 63
      nonlocal lifts occur at every rho in 3..6
    lb42 p=4: 8192 lifts in all; nonlocal lifts occur at every rho in 4..8   (p=2: rho in 2..4)

In every case: the products sum to xT, rho = p + j, and (all pi_i preserve P) iff ell = 0. Archived
check_shears re-run for p = 3, 5: output identical to the first four lines of results.txt (64/63, 64/63,
4096/4095, 4096/4095).

### For a later pass

Run the Z3 model if a solver becomes available (or port it to a CNF with Tseitin XORs); a SAT answer would
settle the two-row value at p = 7, lambda = 3.

## Pass 2: 2026-12-19, run 305

- Audited blob: 555266fda6 (the file with the auditor revision of pass 1; no research commit since); ce9ff852a3 after the
  note of this pass.
- Scope: the whole file, read again line by line. The archived check.py was not re-read. The Z3 model was not
  run (no solver in this environment: no z3 module, no SAT binary).
- Angle of this pass: is the block structure canonical? The file says that permuting blocks or changing bases
  inside blocks preserves the obstruction, but does not say that T has no other automorphisms. If it had, a
  lift could be "blockwise" for another block system and the refuted conjecture would be ambiguous.
- Script: audits/scripts/audit_lb42_pass2.py (modes contraction, height, stabilizer; 110 s).

### Findings

1. Both block-1 products equal x u_1 v_1 w_1; rho = p + j; pi_1 of the corrected factor is outside P when
   ell != 0. Rederived, OK (as findings 2 to 4 of pass 1).
2. MINOR (clarification, added to the proof file as an auditor note): automorphisms. Claim: for p >= 2 the
   linear automorphisms of xT on span(x) + W are exactly the products of a shear w -> w + c(w) x and a map
   of W that permutes the blocks and acts by any invertible map inside each block. Proof. (a) A linear form
   l with l (xT) = 0 is a multiple of x: write l = c x + w; then x w T = 0, so w T = 0 in Lambda^4 W, and for
   p >= 2 this forces w = 0 (if w has a nonzero component in W_1, the part of w T in W_1 (x) Lambda^3 W_2 is
   nonzero). So an automorphism g fixes x and induces g' on W = V / x with g'(T) = T, since
   x (g'(T) - T) = 0 implies g'(T) = T in Lambda^3 W. (b) For a functional phi on W, phi contracted into T is
   the sum over blocks of phi|W_i contracted into u_i v_i w_i, a sum of decomposable bivectors on independent
   planes, of rank 2 #{i : phi|W_i != 0}. So the functionals with contraction of rank 2 are those supported
   on one block; they span the subspaces W_i^* of W^*, whose annihilators give back the W_i. Hence g' permutes
   the blocks. (c) Inside a block every invertible map has determinant 1 over F2. (d) Shears fix xT because
   x x = 0, and they do not change P. Consequence: the notion "supported on the spaces span(x) + W_i" and the
   necessary condition "all pi_i preserve P" are invariant under the whole automorphism group, so the
   counterexample refutes the conjecture also when automorphisms of the form are allowed on top of symplectic
   changes of the factor basis.
   Machine: the rank formula for every functional at p = 2, 3, 4; the stabilizer of T in GL_6(F2) at p = 2
   counted by backtracking: 56448 = 168^2 x 2 elements, all block-preserving or block-swapping.
3. Sentence "the divided-power height is two" (two-row form, p = 7, lambda = 3): confirmed, gamma_2 has 28
   monomials (x_0 x_1 times the 7 x 4 disjoint pairs of triples) and gamma_3 = 0 (three monomials repeat an x).
   The sentences on LB22, LB37 and on "LB30 begins at ten factors" remain unchecked; nothing uses them.
4. Two-row decision model: still not run. The value of the two-row form at p = 7, lambda = 3 stays in [7, 8]
   (upper bound traced in audits/AUDIT_R034_TWO_ROW_EQUALITY_OBSTRUCTION.md, pass 2).

### Tests

    $ python3 audits/scripts/audit_lb42_pass2.py contraction height stabilizer
    contraction p=2: rank = 2 * (blocks hit) for all 63 functionals: True ; functionals by blocks hit: {1: 14, 2: 49}
    contraction p=3: rank = 2 * (blocks hit) for all 511 functionals: True ; functionals by blocks hit: {1: 21, 2: 147, 3: 343}
    contraction p=4: rank = 2 * (blocks hit) for all 4095 functionals: True ; functionals by blocks hit: {1: 28, 2: 294, 3: 1372, 4: 2401}
    height p=7 lam=3 two-row form on 23 variables: gamma_2 has 28 monomials, gamma_3 has 0
    stabilizer p=2: |Stab_GL6(T)| = 56448 (predicted 168^2 * 2 = 56448); block-preserving or block-swapping: 56448; search nodes 1888257

### Verdict

Second AI audit: no gap found; one clarification (the automorphism group of xT), no statement changed.
A later pass: the Z3 model, if a solver ever becomes available.
