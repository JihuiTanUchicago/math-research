# Audit of proofs/DIRECT_SUM_2C5.md (R025)

## Pass 1, 2026-11-30 (second AI audit): sections 1 to 3 only

- Audited file revision: git blob 419400e8d1; repository HEAD 0e11176 (shallow
  clone; `git log` reports only the boundary commit 12dace6 for this file).
- Scope: sections 1, 2 and 3 read line by line (definition of s, (L) and (S), Lemmas 2.1 to 2.4,
  3.1 to 3.5). Sections 4 to 9 NOT audited in this pass (checklist item 16). No script of
  experiments/a-strength/ was read or run in this pass, so whether the programs implement the tests
  exactly as stated in section 3 is NOT checked.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Statement | Check | Finding |
|---|---|---|
| Section 1, (L) and (S) | Expansion with a^2 = 0. Lambda^2(V + a) = aV + Lambda^2 V, so s(T) is the strength sigma(aT) of MASTER.md. t < 4 is covered by t = 4 (pad with zero products). The last two points are not stated. | MINOR, clarified |
| Lemma 2.1 | Extension of the quadratic form sum x_i y_i to coefficients in the commutative ring of even elements; q^2 = 0. Tested with random bases of H. | OK |
| Corollary 2.2 | (L) is b(phi, Psi); (S) depends only on b by 2.1 (g need not preserve the quadratic form). Tested. | OK |
| Lemma 2.3 | Tensor rank of phi equals dim K, so the h_j are independent; (L) becomes T = sum f_j Q_j. | OK |
| Lemma 2.4 | dim rad <= min(r, 8 - r), r - rad even: r = 8: 0; r = 7: 1; r = 6: 0 or 2. Normal forms rederived by hand. For r = 6, rad = 2 the vectors dual to h_5, h_6 must be chosen in the orthogonal of h_1..h_4 with b(h'_5, h'_6) = 0 (possible: add a multiple of h_5 to h'_6); otherwise (S) has an extra term Q_5 Q_6. Not stated. "Up to gauge" is not needed: only a choice of bases. All four normal forms tested on random decompositions. | MINOR, clarified |
| Lemma 3.1 | f_j times a monomial of K-degree d is 0 or of K-degree d + 1. | OK |
| Lemma 3.2 | Reduction modulo (K) is a ring map. Basis-free form for r = 7: u is the element of K^* corresponding to the radical of W under K^* = W; changing the complement changes the dual vectors by multiples of u, so B lives on K^*/<u> and P(B) is defined modulo C(u) E_2. | OK |
| Lemma 3.3 | (F2) in E/(K). | OK |
| Lemma 3.4 | Rederived: q_kl + q_lk = tau_kl; degree-1 part of (S) is sum_k D_k Q_k^(1) because B is symmetric with zero diagonal; coefficient extraction of f_l is valid since the cofactor is free of K-variables. (SO) as printed (right side: sum over k < l for the fixed l). Tested with the s of actual decompositions; a wrong index convention is detected by the test. | OK |
| Lemma 3.5 | Rederived in the adapted basis: sum_k q_kl D'_k = C(u) rho_l + N q_ul; the stated condition is a relaxation, hence necessary. Lift independence identities checked by hand and numerically. | OK |

No GAP, no ERROR in sections 1 to 3. These sections give necessary conditions only, which is all that
is used.

### Tests

`python3 audits/scripts/audit_2c5_sec2_3.py` (under 1 s). Random decompositions with t = 4 that
satisfy (L) and (S) by construction (the lemmas hold for any cubic T), K spanned by variables:

```
Lemma 2.1 and Corollary 2.2: 60 random Psi, random bases and gauges ok
r = 8: normal form, Lemmas 3.1, 3.2, 3.4 (SO with the s of the decomposition): 25 random decompositions ok
r = 7: normal form, (S), 3.2, 3.5 (N = 0, R_p = R^(0)): 25 ok;  r = 6 rad 0: 25 ok;  r = 6 rad 2: 25 ok
lift independence identities of Lemma 3.5: 200 random cases ok
```

Negative controls (run once, not in the script): with Psi violating (S) the r = 8 assertions fail;
with the sum in (SO) taken over k > l they fail. Limit of the test: the random solutions of (S) are
of a special kind (two products sharing a factor, one product with a common linear factor, one zero
factor, then a random symplectic gauge).

### Verdict

Second AI audit, sections 1 to 3: no gap found; two clarifications appended to the proof file. A later
pass should check that the second-order programs in experiments/a-strength/ use the index convention
of (SO) and the module (C(u), Ann(C(u))) * (linear forms) exactly as in Lemma 3.5.
