# Audit of proofs/FPT_STEP4_ALTERNATIVE.md (R008, step 4, three-point evaluation)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 8af9449; repository HEAD 4929c71.
- Scope: whole file, lines 1 to 111, read line by line, and compared with
  the supplied note sources/chatgpt-r008-step4-alternative.md, part one
  (projection) and the first lines of part three (application). The part of
  the note about step 5 is not audited here. Interface checked: what
  FPT_STEP5_EXTENSION.md section 1 calls a "good projection" (injective on
  every S_j, Lambda^3 pi injective on im J).
- Auditor: a Claude session of the same model family as the author. Note
  that the file calls itself "audited"; that audit was by the session that
  wrote the file.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Statement | Universality: the family does not depend on W_1, W_3. Target m <= 256(D+1); size 2^{2 n_1} <= 2^{6D+28} n^6. | OK |
| A1 | A nonzero polynomial of degree <= n-1 has at most n-1 roots; only a_1 is used. | OK |
| A2 | The six monomials of one determinant are distinct, different triples give different exponent sets, so P_T is a nonzero polynomial over F_2, hence over K; total degree <= 3(n-1); Schwartz-Zippel with independent uniform a_1, a_2, a_3. | OK |
| A3 | theta exists because the K-wedge is F_2-trilinear and alternating. The identity was re-tested independently (below). Only "P_T(a) != 0 implies Lambda^3 pi_a (T) != 0" is used. | OK |
| A4 | (2^{d_1} + 3 * 2^{d_3}) n / K <= 4 n 2^D / K <= 1/3 since K >= 12 n 2^D; 2^h < 24 n 2^D. | OK |
| A5 | 3 ceil(x) <= 3x + 3 and 3 log2(12) + 3 < 14; the inequality 3 log2(x) + 14 <= x/4 holds from x = 256 on (checked numerically up to 2 * 10^5, and the difference is increasing). | OK |
| A6 | Dimensions are preserved by an injective map; functoriality. | OK |
| A6, A7 | Later rounds need a fixed F_2-basis of K_j^3 to define the polynomial p_v of a vector; not said. Any fixed basis works because A1 to A3 hold for every basis of the source. | MINOR, remark added |
| A7 | Round j has exactly K_j^3 = 2^{n_{j+1}} maps; halving holds in every performed round after the first, so the sum is <= 2 n_1. | OK |
| Use in R008 | dim of the sum of the S_j <= 2t * 12t; dim im J <= dim of the direct sum of the S_j^* <= 24 t^2 (this bound does not need G4; G4 is needed in step 5). Injectivity on the sum gives injectivity on each S_j, which is what Lemma X1 uses. | OK |
| Running time | m <= 2t forms of rank <= 12t on a space of dimension <= 256(48 t^2 + 1): 2^{O(t^4)}. | OK, to be rechecked with step 5 (item 6) |

No GAP, no ERROR.

### Repair made

proofs/FPT_STEP4_ALTERNATIVE.md: section "Auditor revision (2026-11-30)"
appended (two remarks; no statement changed).

### Tests

`python3 audits/scripts/audit_fpt_step3_4alt.py`, step 4 part of the output:

```
A3: theta(Lambda^3 pi_a (T)) = P_T(a) in 300 of 300 random cases (F_8 n=6, F_16 n=7)
exhaustive F_8, n=5: all 512 a; max #bad a over nonzero T in Lambda^3: 170 (bound 3(n-1)|K|^2 = 768, |K|^3 = 512); max #a with pi_a(v)=0: 64 (bound 256); a injective on everything: 306
exhaustive F_16, n=5: all 4096 a; max #bad a over nonzero T in Lambda^3: 208 (bound 3(n-1)|K|^2 = 3072, |K|^3 = 4096); max #a with pi_a(v)=0: 64 (bound 1024); a injective on everything: 3840
A4/A5/A7 arithmetic: recursion halves, sum n_{j+1} <= 2 n_1, final <= 256(D+1); max rounds seen 2
```

"Exhaustive": for every a in K^3 the kernel of Lambda^3 pi_a on
Lambda^3 F_2^5 is computed by linear algebra in Lambda^3 F_2^{3h} (no use
of P_T), then (i) kernel elements are checked to satisfy P_T(a) = 0 and
(ii) for every one of the 1023 nonzero T the number of bad a is counted and
compared with the Schwartz-Zippel bound. The bound is far from tight, as
expected. Limitation: the fields are much smaller than the 12 n 2^D of the
construction, so the union bound itself is not exercised, only the
per-element bounds and the identity.

### Verdict

second AI audit: no gap found (one remark added).

### For a later pass

1. Total running time with this family belongs to step 5 (item 6): the text
   of step 5 still names the two-stage family of FPT_STEP4_PROJECTION.md
   and uses the letter D for the target dimension, while here D is the
   dimension budget. Check that papers/fpt_theorem.tex (item 7) uses one
   convention.
2. A stronger test would take a field of the prescribed size for n = 4,
   D = 2 (K = 256, 2^24 values of a): feasible in C, not done.
