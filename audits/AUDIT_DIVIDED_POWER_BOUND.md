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

## Pass 2, 2026-12-11 (second AI audit, run 159; new angle: exhaustive small cases, a second proof of Lemma 3, classical divided powers)

- Audited file revision: blob 268e080941, last modified in commit 8739bc6 (text unchanged since pass 1); HEAD eba7a1e.
- Scope: whole file, lines 1 to 108, re-read line by line. Lemma 3 was rederived without the bijection count.
  The item left open by pass 1 (agreement with the classical divided powers) is now examined.
- Auditor: a Claude session of the same model family as the author; not the independent human review.

### Findings

| Statement | Check in this pass | Finding |
|---|---|---|
| Lemma 1, Lemma 2 | E1: Gamma(P + m) = Gamma(P)(1 + tau m) for ALL P in E^+ (and P = 0) and all monomials m at n = 4, with gamma_j computed from the definition by enumeration of disjoint families. Lemma 2 follows by induction on the number of monomials. | OK |
| Lemma 3 | Second proof (auditor, Z1 below). Exhaustive from the definition for all 127^2 pairs at n = 3 (E3). | OK |
| Theorem | E4: 40000 decompositions at n = 4, t <= 3, factors with linear parts, against the brute-force table; top coefficient (Remark 2) included. | OK |
| Remark 5 | Z2 test: gamma_j commutes with GL_n(F_2) on elements without linear part (200 of 200, degrees 2 to 4 mixed), not with a linear part (162 of 200 differ). The theorem itself is basis free because E^+ is the augmentation ideal. | OK |

No MINOR, GAP or ERROR. No change to the proof file.

**Z1 (auditor, second proof of Lemma 3, shorter).** For a monomial m of E^+ and B in E^+ the family form of
Lemma 2 gives Gamma(mB) = prod over S' in M(B) of (1 + tau m m_{S'}); every product of two of the elements
m m_{S'} contains m^2 = 0, so Gamma(mB) = 1 + tau mB. Again by Lemma 2,
Gamma(AB) = prod over S in M(A) of (1 + tau m_S B), and a product of two of the elements m_S B contains
B^2, which is 0 for every B in E^+ (squares of monomials vanish and the cross terms come in pairs). Hence
Gamma(AB) = 1 + tau AB. Both facts used are confirmed exhaustively at n = 4 (E2). This avoids counting bijections.

**Z2 (auditor, classical divided powers; closes the note of pass 1).** Let Q have only monomials of even positive
degree and lift it to the signed exterior algebra over Z with coefficients 1. Even monomials commute and square
to zero there, so Q^j = j! times the sum over j-subsets of pairwise disjoint monomials of plus or minus their
product; reduced modulo 2 the quotient Q^j / j! is gamma_j(Q) of the file. So on Lambda^{even,+} the file's
gamma_j is the classical divided power reduced mod 2, and the synopsis identity
gamma_j(AB) = j! gamma_j(A) gamma_j(B) of the registry row is the classical one. On elements with odd-degree
monomials there is no classical structure and the two computations differ (control below); the file does not
claim otherwise (Remark 5). Any later file that quotes classical identities must stay inside Lambda^{even,+}.

### Tests

`python3 audits/scripts/audit_divided_power_pass2.py` (standard library, 6 s):

```
E1 Gamma(P+m) = Gamma(P)(1+tau m), n=4, exhaustive: 491520 cases OK
E2 Gamma(mB) = 1+tau mB and B^2 = 0, n=4, exhaustive: 491505 cases OK
E3 Lemma 3 from the definition, n=3, all pairs of E^+: 16129 cases OK
E4 Theorem and Remark 2 with the brute-force Gamma table, n=4, factors of degree <= 2 with linear parts: 40000 cases OK (13177 with nonzero top coefficient); pure quadratic products at n=4: 2 values (span of z1z2z3z4)
Z1 integer lift: Q^j = j! * lift(gamma_j(Q)) mod 2 for even Q: 200 cases OK; odd-degree monomials present (control): disagreement in 43 of 100
Z2 gamma_j(gQ) = g gamma_j(Q), j <= 3, g random in GL_n(F_2): no linear part: 200 equal, 0 different; with linear part: 38 equal, 162 different
ALL CHECKS PASSED
```

### Verdict

second AI audit: no gap found (pass 2).

### For a later pass

Nothing specific in this file. Where R010 is applied (R011, R014, the LB files), check that gamma_j is only
applied to elements without linear part when a basis change is involved.
