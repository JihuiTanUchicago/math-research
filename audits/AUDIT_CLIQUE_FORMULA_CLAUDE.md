# Audit of proofs/CLIQUE_FORMULA_CLAUDE.md

## Pass 1: 2026-12-06 (run 61)

Audited: blob cb31410cb0 (last research commit a8d1ca5, HEAD 4ff087a), before the auditor revision. Scope: whole file
(Sections 1 to 3, rounds 1114 to 1116: R253, R254, Nechiporuk remark, F142), read line by line; the formula section of
papers/clique_threshold_depth2.tex compared. Not re-audited: R244 Lemma 5 and the R247 padding (run 58), the cited
shrinkage theorem (Hastad 1998, Tal 2014; statement E[L(f|rho)] = O(p^2 L(f) + p sqrt(L(f))) agrees with the auditor's
memory of Tal's theorem; the text was not read).

### Findings

- R253 (Section 1): OK. Steps checked: counting bound (at most (c k)^s formulas with s leaves, so some h has
  L(h) >= 2^k/log2(c k) >= T/(c' log T)); block survival ((1-p)^L <= k^(-2) per block, union bound 1/k); fixing x and
  the extra live variables does not increase size; h(z xor c) has the size of h (literals); Markov with the union bound
  (needs k >= 3); both branches of p^2 s + p sqrt(s) (the first is the smaller bound when T >= log T). Sanity: the
  multiplexer formula with parities has O(T L^2) leaves, so the bound is tight up to polylog. Parameters of Lemma 5:
  N = 2 * 2^(k/2) + k (2L + 1), T/N^2 -> 1/16, 4 k L/N -> 1 (script, mode params).
- R254 (Section 2, theorem): OK. A leaf whose variable is fixed disappears in a B2 formula; at most (c k)^s B2 formulas;
  2 p s >= T/(c log T). Tight up to polylog (O(T L) leaves).
- Section 2, "Why Nechiporuk does not help here": ERROR. Only two kinds of blocks are considered. For the transversal
  partition Y_j = {a_{1,j}, ..., a_{k,j}} every Y_j has 2^T subfunctions (y -> h(y xor c) for all h), so Nechiporuk's sum
  is at least T L and L_B2(A) = Omega(T L): this is R254 without logarithmic factors, hence Omega(N^3/log N) for Clique
  over B2. Enumeration: (k, L) = (2,2), (3,2), (2,3) give 16, 256, 16 subfunctions per transversal; parity block: 4.
- Section 3 (i), "minimum DNF size is the product": ERROR in general. Counterexample found by search and stored as a
  solver-free certificate: f with ones {2,3,5,6,7,9,10,11,12,14} on 4 variables has dnf(f) = 5 (exhaustive) and
  dnf(f(u) AND f(w)) <= 24. Repaired through the fractional cover number (supermultiplicative) and Lovasz's bound;
  cost: additive k log2(N^2) in the constraint. The auditor recalls a paper of Voigt and Wegener (1989) with this
  phenomenon; a web search did not confirm the reference, so the certificate is the evidence.
- Section 3 (ii), "Pr[g|rho non-constant] <= p I(g)": ERROR. OR_3, p = 1/2: 13/32 > 12/32; violated for every OR_n,
  n >= 3, at p = 1/2, 1/4, 1/10 (exact rational computation). Repaired with the switching lemma:
  Pr <= 10 p log2 S + exp(2 p log2 S)/S for DNF size S (tested exactly on 80 random DNFs on 7 variables: no violation;
  the bound is a consequence of a cited theorem, the test only guards against a misquotation).
- Section 3 (iii) and the conclusion of F142: OK after the two repairs (ceiling O(M^2) De Morgan, O(M^(3/2)) B2, for
  this proof scheme). MINOR: "max_i I(g_i)" should be "for most i".
- Paper: the formula section repeats "block survival needs p >~ 1/I(g)"; tex comment added; compiles (6 pages).

### Tests

    python3 audits/scripts/audit_r1114_r1120_formula_negation.py surv     # OR_n table, VIOLATED from n = 3; repaired bound 0 violations / 80
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py nech     # transversals: 2^T subfunctions, sum log2 = T L
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py params   # T/N^2 -> 1/16, 4kL/N -> 1
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py dnfprod 4 40   # scipy; 12 of 12 gap functions non-multiplicative (24 < 25, 35 < 36)
    python3 audits/scripts/audit_r1116_dnf_product_cert.py                # dnf(f) = 5; stored cover: 24 terms, implicants True, covers True

### Verdict

R253, R254: second AI audit: no gap found (conditional on the cited shrinkage theorem). Nechiporuk remark: ERROR
(and a sharper form of R254 follows). F142: two ERRORs in the argument, second AI audit: gap repaired; conclusion stands.

### For a later pass

The constant and exact statement of Nechiporuk's theorem for B2 (quoted from memory); whether Nechiporuk applied to
Clique directly (Schurfeld) already gives N^3/log N or more; the regular half-density promise for R253, R254 (rests on
R247, not re-read in this pass).
