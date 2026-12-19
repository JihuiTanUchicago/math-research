# Audit of proofs/R034_TWO_ROW_EQUALITY_OBSTRUCTION.md

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 48

- Audited blob: 5396a96412 before the auditor revision (last commit touching the file: 3c64a7c; HEAD 7ed82b3).
- Scope: the whole file (25 lines), read line by line. Interfaces: LB05 (Theorem M) and the divided powers of
  DIVIDED_POWER_BOUND.md, LB39 (R034_GENERALIZATION_04.md), LB40 (R034_TWO_ROW_COMPATIBILITY_02.md, where the
  projected rank 2 rho - 2p is proved).
- Script: audits/scripts/audit_equality_obstruction_lb42.py (modes pairs, identity, random, lb39; under two seconds).
- Verdict: second AI audit: no gap found. Two clarifications appended to the proof file ("Auditor revision").

### Findings

1. Opening paragraph (lambda = 3 harmonic at p = 7, first nonharmonic prime 11). ERROR already retracted by the
   author in the last section of the same file and at the top of the follow-up file: the harmonic class
   {2, 1/2, -1} is {2, 3, 4} at p = 5 and {2, 4, 6} at p = 7. No further action. The remark on the LB39 formula
   (2h = 1 and lambda h = 1 force lambda = 2) is correct: the w index 2b of row 0 must equal lambda b.
2. Equality identity. OK. Rederived without the file: T = sum t_i, t_i = a_i G_i + b_i F_i; gamma_2(t_i) =
   a_i b_i P_i, gamma_3(t_i) = 0; prod_D P_i = e_d(P_i : i not in D) by gamma_d of sum_D P_i = sum_{not D} P_i;
   P_i t_i = 0 kills every subset meeting S. MINOR: the file leaves gamma_2(t_i) and the roles of F, G, a, b
   implicit; written out in the auditor revision. Tested with the monomial definition of gamma_k (sum of
   products of k distinct monomials): the identity and the unrewritten expansion both equal gamma_p(T) on
   (i) the standard and the pair decompositions, p = 2..5, each with 6 random symplectic changes of the factor
   list; (ii) all 2^p choices of the two LB40 local types, p = 2, 3, 4, with 112 random symplectic changes;
   (iii) 60 decompositions with 2 or 4 products of forms xT with T not a sum of disjoint monomials (pure parts
   duplicated, then scrambled; gamma_p(T) nonzero in 16 of them); (iv) the LB39 slice for p = 3, 5.
3. Pair construction (fg + xh)(ij + xe) + (fi)(gj) = x(efg + hij). OK by hand (fgij = figj in the commutative
   squarefree algebra) and by machine. Pure dimension p + 2k and projected lift rank 4k: OK, computed for
   p = 2..5 and all k, and unchanged under the random symplectic changes (as it must be: the span of the factors
   and the bivector are invariant).
4. "No unique normal form; number of types unbounded with p". OK: the pair (rho, projected rank) is an invariant
   of the allowed operations and takes floor(p/2) + 1 values. The follow-up LB40 gives every rho in p..2p.
5. Lower bound dim U >= p. OK, and it holds for every decomposition with p products, not only minimal ones
   (minimal means p products here): T = sum_{j <= d} l_j H_j, gamma_2(l_j H_j) = 0, so gamma_p(T) = 0 if d < p,
   while gamma_p(T) is the product of the p disjoint monomials. Maximum 2p is trivial (2p factors).
6. LB39 slice x_1 = 0 for odd p. OK: A_b = y_b w_2b + x_0 z_(b+h), B_b = w_2b z_(b+h) + x_0 z_b; sum of products
   = x_0 sum_b y_b z_b w_2b; the p monomials y_b w_2b and the p monomials w_2b z_(b+h) are distinct; each pure
   product vanishes (common w); the projected lift is a sum of p wedges of 2p independent vectors, rank 2p.
   Machine check for p = 3, 5, 7 (rank of the projected lift) and p = 9 (decomposition and rho only). MINOR:
   LB39 is stated for odd primes, the slice holds for every odd p; noted in the auditor revision.
7. Status paragraph. The interval [p, p+1] for the nonharmonic two-row value is quoted, not proved here; the
   upper bound was not traced in this pass.

### Tests

    python3 audits/scripts/audit_equality_obstruction_lb42.py pairs identity random lb39

Output (abridged): "pairs p=5 k=2: rho=9 lift rank=8 identity OK (gamma_p has 1 monomial), 6 scrambles OK";
"identity: all LB40 type choices p=2,3,4 and 112 scrambled lifts OK; rho=p+j, projected rank 2j = 2rho-2p";
"random: identity OK on 60 decompositions with 2 or 4 products; gamma_p(T) nonzero in 16";
"lb39 slice p=7: decomposition of x0*T0 OK, pure products all zero, rho=14, projected lift rank=14".

### For a later pass

Trace the upper bound p + 1 of the nonharmonic two-row form to its source and re-verify the witness.

## Pass 2: 2026-12-19, run 305

- Audited blob: 9243516f0d (the file with the auditor revision of pass 1; no research commit since).
- Scope: the whole file, read again line by line; the item left by pass 1 (source of the upper bound p + 1).
- Script: audits/scripts/audit_equality_obstruction_pass2.py (modes gadget, identity; 2 s).

### Findings

1. Source of the upper bound p + 1 (item of pass 1, now closed). It is Section 2 of
   proofs/R034_GENERALIZATION_03.md: A_b = y_b z_{r+b} + x_{r+1} w_{r+1+lam b}, B_b = y_b z_{r+1+b} +
   z_{r+b} w_{r+1+lam b} + x_r w_{r+lam b}. By hand: y_b z_{r+b} times the first two terms of B_b is zero
   (repeated variable), times the third gives the monomial of row r; x_{r+1} w_{r+1+lam b} times the first term
   of B_b gives the monomial of row r + 1, times the second is zero, times the third gives
   x_r x_{r+1} w_{r+lam b} w_{r+1+lam b}. So sum_b A_b B_b = x_r T_r + x_{r+1} T_{r+1} + x_r x_{r+1} J and the
   (p + 1)-st product is (x_r x_{r+1}) J. The same formulas with r + 1 replaced by r + s give p + 1 products
   for ANY two distinct rows r, r + s and any lam (machine: all lam in 2..p-1, all r, all s != 0, p = 3, 5,
   7, 9, 11, 13; 3486 cases). The lower bound p of the interval follows from the substitution x_{r+s} = 0 and
   Theorem M. So the Status sentence "[p, p + 1]" is supported for every pair of distinct rows.
2. Equality identity, new family. Pass 1 tested decompositions whose pure products vanish or are duplicated.
   Here the P_i are nonzero and cancel in groups of two ((ab)(cd) + (ac)(bd), general linear forms) or three
   ((F1 + F2) G + F1 G + F2 G), mixed with products having P = 0, with random linear parts; 2 to 5 products.
   The displayed form equals gamma_q(T) computed from the monomials in all 238 cases (nonzero in 191).
3. Pair construction, pure dimension p + 2k, rank 4k, bound dim U >= p, LB39 slice: read again, no change
   from pass 1 (findings 3 to 6 there).

### Tests

    $ python3 audits/scripts/audit_equality_obstruction_pass2.py gadget identity
    gadget p=3: identity with p + 1 products holds for all lam in 2..p-1, all r, all s != 0
    ... (same line for p = 5, 7, 9, 11, 13)
    gadget: 3486 cases, all equal
    identity: 238 random decompositions (2 to 5 products, 9 to 12 variables): displayed form equals gamma_q(T) in all; gamma_q(T) nonzero in 191; some P_i nonzero in 216

### Verdict

Second AI audit: no gap found, no new finding. Proof file not changed. A later pass: nothing specific.
