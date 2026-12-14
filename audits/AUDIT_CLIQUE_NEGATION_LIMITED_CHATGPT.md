# Audit of proofs/CLIQUE_NEGATION_LIMITED_CHATGPT.md

## Pass 1, 2026-12-14 (second AI audit, run 220; checklist row 26c-34d)

- Audited blob: 9f0493b96b (before the auditor revision), HEAD 93c4119. Author: ChatGPT session. No registry number
  (registry note after R258 attributes the weighted-cover lemma and the 8 + eps corollary to ChatGPT).
- Scope: whole file, 57 lines, read line by line. Section 2 (re-check of R256, R257, R259, R260), Section 3
  (weighted clique-cover lemma) and the arithmetic of Section 4 REDERIVED by hand. NOT checked: every external
  statement. The fetch agent could not open drops.dagstuhl.de or arxiv.org in this run (permission prompt not
  answered), so Blasiok-Meierhofer Corollary 5, Andrades Theorem 1.1, the Kardes theorems 4.2, 5.1, 5.2, 6.1 to 6.3,
  Goos-Pitassi and Pitassi-Robere are quoted as the note states them. The width-D observation of Section 5 (line 50)
  rests on Kardes Lemma 5.1 and is NOT checked.
- Findings:
  - Section 2, heredity and the NOT-elimination step: OK. Rederived: blocks of a linear family are edge-disjoint, so
    the restriction is an OR of copies on disjoint variables; the first NOT has a monotone input B; case 1 uses only
    the values of C0 where B = 1, case 2 only the values of C1 where B = 0. Splitting needs at least 2 copies at each
    of the T steps, which holds for T <= floor(log N). Test T1 (all 168 monotone B on 4 bits).
  - Section 2, R256 deletion: OK. Pair term N0 R/(2 sqrt m) is generous by a factor 4; triangle term N0/4 with
    ordered blocks; 5 floor(x)/8 >= x/2 needs only x >= 5.
  - Section 2, R257 (E'): OK. Type-1 count N0 m (N0 R^3/m^2)^a <= m^3 (2R)^(-a); rainbow count m^j (N0 R^2/m^2)^C(j,2);
    greedy selection excludes fewer than C(t,2) a vertices after t choices, and two pairs through the new vertex
    cannot share a block (the block would be the block of an earlier pair). Condition j + C(j,2) a <= k suffices.
  - Section 2, R259, R260: OK for the reduction; the three cited monotone bounds not checked.
  - Section 3, lemma: OK. Steps checked: (i) traces K cap Q with at least 2 points partition the edges of K, distinct
    blocks (test T4); (ii) P[S in Q] <= (R/m)^s (T2); (iii) the union bound is over injective index assignments in the
    ORIGINAL sample, at most N0^b of them, and distinct indices are independent; (iv) Z(E) = sum over the part
    containing the first edge, so Z(E) <= q^|E| under the stated sum condition (T3: recursion equals direct
    enumeration, bound holds with equality of the condition, sharp); (v) C(s,2) = 1 + (s-2)(s+1)/2 and the summand
    bound (T5a); (vi) bracket <= k R^(9/8)/sqrt m uses s + 1 <= a <= 4 log_R m + 1; (vii) m^k R^(-k(k-1)/8) <= m^(-k)
    is exactly k >= 1 + 16 log_R m; (viii) failure probabilities 1/2 + 1/m + m^(-k) < 1; 3 floor(x)/4 >= x/2 for
    x >= 3.
    MINOR M1: 'for all sufficiently large m' is needed only for bracket <= 1/2, that is k R^(9/8) <= sqrt(m)/2; the
    lemma holds for every m with this inequality (and R <= m). Stated in the revision.
    MINOR M2: the type-1 event is used for a block meeting K in at least a points with K not inside the block; the
    note does not say that K not inside Q supplies the external vertex v (it is the argument of Section 2).
  - Section 4, corollary: OK given the cited bound. Exponent (2 + eta)(1/2 - delta) = 1 + 3 eta/8; floor(log N) >=
    2 log m - 4 log R - 3; 4 log R = (8 + 4 eta) log log n - O(1); padding to HALF-CLIQUE correct (the condition
    needed is h >= 2, not k >= 2).
    MINOR M3 (size of 'sufficiently large'): the range condition k <= R^(1/2 - delta)/(log R)^2 as quoted holds only
    when (log m)^(eta/4) >= ((2 + eta) log log m)^2, that is log2 log2 m >= about 68 for eta = 0.9, 134 for eta = 0.5,
    866 for eta = 0.1 (T5b: it fails on the whole grid up to log2 m = 5.6 * 10^14). The corollary is asymptotic and
    correct as stated; no finite instance is covered. If the cited corollary has the wider range that the auditor
    remembers from the abstract (alpha beta < n^(1 - delta)/log n, not verified), the threshold drops, but this
    was not checked.
  - Section 5: halving barrier arithmetic OK (minterm DNF r 2^r; T <= log n - log log n - omega(1)); (3/4)^(2^(n-1))
    OK; Markov formula OK. Statements about Kardes 6.1 to 6.3 and the n^(2^d + O(1)) simulation: NOT checked.
- Tests: python3 audits/scripts/audit_negation_limited_chatgpt_pass1.py (about 4 minutes, almost all in T3). Output:

```
T1: 168 monotone B on 4 bits: case 1 34, case 2 134, step correct for every completion of C0, C1
T2: P[S in Q] <= (R/m)^s for 1118 triples (m <= 14)
T3: 504 (k, a, weights, E) cases: recursion = direct enumeration, Z(E) <= q^|E|; max ratio 1.0000
T3 control: condition violated by 5 percent gives Z > q on a single edge
T4: 300 linear families, 4515 cliques of the union graph: traces partition the edges
T5a: summand bound checked in 5299 cases, violations 0
T5b: eta = 0.9: last grid value of log2 m where a condition fails: bracket 51, k >= 1+16 log_R m 16, k <= R 1, k in the range of the cited bound 562341325190349
T5b: eta = 0.5: last grid value of log2 m where a condition fails: bracket 44, k >= 1+16 log_R m 35, k <= R 1, k in the range of the cited bound 562341325190349
T5b: eta = 0.1: last grid value of log2 m where a condition fails: bracket 37, k >= 1+16 log_R m 144, k <= R 1, k in the range of the cited bound 562341325190349
```

  (562341325190349 is the largest grid value: the condition fails on the whole grid.)
- Verdict: second AI audit: no gap found in Sections 2, 3 and in the arithmetic of Section 4; three MINOR; the
  corollary is conditional on Blasiok-Meierhofer Corollary 5 as quoted (not opened). No status changed.
- A later pass should look at: the exact statement and range of Blasiok-Meierhofer Corollary 5; Kardes Lemma 5.1
  and the width-D simulation of line 50; whether the forthcoming Andrades proof gives a smaller deficit.
