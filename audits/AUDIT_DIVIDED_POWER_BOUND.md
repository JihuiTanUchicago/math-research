# Audit of proofs/DIVIDED_POWER_BOUND.md (R010)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit aca1a31; repository HEAD dc2540e.
- Scope: whole file, lines 1 to 108, read line by line. Every lemma was
  rederived by hand and tested numerically.
- Auditor: a Claude session of the same model family as the author. This is
  not the independent human review required for PROVEN.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Setting, (M1), (M2) | Exterior algebra over F2 is F2[z]/(z_i^2); monomial rules. | OK |
| Definition of gamma_j, Gamma | gamma_0 = 1, gamma_1(Q) = Q; M(0) empty so Gamma(0) = 1. | OK |
| Lemma 1 | Expansion of the product; (M1) kills non-disjoint subsets. | OK |
| Lemma 2 | M(P+Q) is the symmetric difference; squares (1+tau m)^2 = 1 need m in E^+ (true since P, Q in E^+). Family version with repetitions and zeros follows by induction. | OK |
| Lemma 3 | The sum over M(A) x M(B) is a family with repetitions and zeros, so the family form of Lemma 2 is exactly what is needed, with Gamma(0) = 1 = 1 + tau 0. A shared first component S gives m_S^2 = 0, needs S nonempty: true since A in E^+. Surviving J are partial matchings; j! is even for j >= 2. | OK |
| Theorem (R010) | Gamma(Q) is a product of t factors of tau-degree <= 1. sigma uses factors in Lambda^2 V, a subset of E^+. | OK |
| Remark 2 | Top coefficient is the product of all A_i B_i. Tested. | OK |
| Remark 3 | Q = aT: no two monomials are disjoint, gamma_2 = 0. | OK |
| Remark 5 | Depends on Lemma B1 of BASIC_IDENTITIES.md, audited separately today. | OK |

No MINOR, GAP or ERROR.

### Tests

`python3 audits/scripts/audit_basic_dp.py` (seeded, standard library, 0.4 s).
Relevant output:

```
T0 gamma DP == brute-force definition: 200 cases OK
T1 P^2=0 and Lemma 2: 400 cases OK
T2 Lemma 3: 400 cases OK
T3 R010 vanishing and top coefficient: 300 cases OK (146 with gamma_t != 0)
```

T1 and T2 use arbitrary elements of E^+ including linear parts, n <= 8.
T3 uses t <= 3, n <= 10, quadratic and mixed-degree factors.

### Verdict

second AI audit: no gap found.

### For a later pass

Not examined: whether these gamma_j agree with the classical divided powers
on Lambda^even (irrelevant for R010 as proved, relevant if a later file
quotes classical identities). The registry synopsis identity
gamma_j(AB) = j! gamma_j(A) gamma_j(B) is not proved in the file and not
needed; only its reduction mod 2 for j >= 2 (Lemma 3) is used.
