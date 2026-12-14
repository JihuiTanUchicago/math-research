# Audit of papers/clique_negation_limited_draft.md

## Pass 1 (2026-12-14, run 222, second AI audit)
Audited file: blob 1999b9235c, repository HEAD 3363728. Scope: whole draft, 156 lines, read from disk line by line.

Findings by statement:
- Lemma 2 (OR-composition transfer): OK. Case 1 (some zero assignment h on I with B(h,0)=1): B(h,y)=1 for all y, so C_0(h,y) is forced to equal F(h,y)=OR over J. Case 2: C_1(x,0) OR B(x,0) equals the I-composition. Halving keeps at least floor(N/2^T) >= 1 copies. MINOR: gate count does not grow (one NOT removed, one OR added), so '-T' is slack. General form and early stop OK.
- Lemma 3: OK (linearity gives disjoint variable blocks; g(0)=0 since k >= 2).
- Proposition 4: OK. Bad pairs: at most N0^2 R^4/(4 m^2); triangles: at most N0^3 R^6/m^3; sum <= N0/8 + N0/4; 5 floor(x)/8 >= x/2 since x >= 32. Crossing triangle uses three distinct blocks under linearity.
- Proposition 5: OK. Type-1 count, rainbow count, greedy selection (new vertex avoids at most j-1 + C(j-1,2) a < k vertices; the new pairs lie in pairwise distinct new blocks by linearity). Parameter example (deficit 18) OK.
- Lemma 6: OK. w_s bound, recursion for Z(E), the term identity C(s,2) = 1 + (s-2)(s+1)/2, bracket <= k R^(9/8)/sqrt(m), union bound needs exactly k-1 >= 16 log m/log R.
- 8 + eps paragraph: OK given Blasiok-Meierhoefer Corollary 5 (not opened); (2+eta)(1/2-delta) = 1 + 3 eta/8.
- Theorem 7 (5a, 5b, 5c): OK given Stevens-de Zeeuw Corollary 14 (not opened). 5a: (e R theta/a0) <= 3/32. 5b: count C(k,r) m^r (k^2 R)^(k-r); free points have no collinear triple; exponent bound by completing the square.
- Proof of Theorem 1: OK. Inner padding count R - 2k + k0 >= 0; budget 2 log m - 2 log R - O(1); outer padding. MINOR: 'r=k' undefined.
- Density obstruction: OK (needs k >= 3).
- Section 6: transfer for depth and formulas OK; parameter arithmetic OK; external lower bounds as cited, not opened.
- Section 7: OK (r 2^r gates for the minterm DNF).

Tests: python3 audits/scripts/audit_affine_dimension_count_pass1.py (1.3 s). Output lines for this file:
T4 draft Lemma 2: 168 monotone B on 4 variables; case 1: 34, case 2: 134; all OK
T5 draft: Lemma 6 series <= R^(-7/4) at m = 2^40, 2^80, 2^200; Proposition 4 arithmetic OK

Not done: no cited paper opened (the fetch agent failed, PROVENANCE_REQUIRED); pdflatex not relevant (markdown).
Verdict: second AI audit: no gap found, conditional on the cited theorems (Stevens-de Zeeuw Corollary 14; Blasiok-Meierhoefer Corollary 5). Four MINOR, recorded in the auditor revision of the draft.
