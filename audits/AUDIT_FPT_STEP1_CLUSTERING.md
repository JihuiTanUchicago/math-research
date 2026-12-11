# Audit of proofs/FPT_STEP1_CLUSTERING.md (R008, steps 1 and 2)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 43cf121; repository HEAD dc2540e.
- Scope: whole file, lines 1 to 63. Compared with steps 1 and 2 of
  proofs/general_fpt.tex. The interface with step 3 (what a "legal
  solution" of the residual problem is) is NOT audited here; it belongs to
  checklist item 4.
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Setting | L_p is the contraction of the lift H against the functional F -> F(e_a,e_b); it equals the L of R001, lies in U. E_p depends on the decomposition, not only on H; only its rank bound is used. | OK |
| "The L_p span U" | The functionals are a basis of the dual of Lambda^2 V. Not justified in the text. | MINOR, fixed (remark added) |
| Prop 1 (1) | Equal L-values give distance <= 8t, so the later pair is rejected. The value L = 0 is allowed and counted in the bound 2^{2t} >= number of elements of U. | OK |
| Prop 1 (2) | By construction. | OK |
| Prop 1 (3) | 8t + 4t. | OK |
| Polynomial time | At most n^2 contractions; stop when more than 2^{2t} centers. | OK |
| Prop 2, count | m has 2t+1 possible values, the text says 2t. | MINOR, fixed in place |
| Prop 2, existence | H lies in Lambda^2 of its support, hence the pairing matrix exists; u_j = G_j + E'_j from Prop 1 (3). | OK (justification added) |
| Prop 2, soundness | A solution gives a lift of rank <= m <= 2t, also for dependent F_j; sigma <= floor(m/2). | OK (wording added) |

No GAP, no ERROR.

### Repair made

proofs/FPT_STEP1_CLUSTERING.md: count annotated in place; section "Auditor
revision (2026-11-30)" appended with the four one-line justifications.

### Tests

`python3 audits/scripts/audit_fpt_step1.py` (seeded, 1.2 s):

```
n=12 t=1 dens=0.50: 20 instances OK; (centers, dim U) seen: [(4, 2)]
n=16 t=1 dens=0.50: 10 instances OK; (centers, dim U) seen: [(4, 2)]
n=16 t=1 dens=0.15: 10 instances OK; (centers, dim U) seen: [(3, 2), (4, 2)]
n=20 t=2 dens=0.40: 3 instances OK; (centers, dim U) seen: [(13, 4), (15, 4)]
ALL CHECKS PASSED
```

Checked per instance: rank(c_p + L_p) <= 4t, L_p in U, items 1 to 3 of
Proposition 1, and that Q is a combination of products u_j u_k of the
factor basis. Honest limitation: the proposition is elementary and the
test is weak; with t = 2 the threshold 16 is close to n = 20, and larger t
is out of reach for a quick script.

### Verdict

second AI audit: no gap found (two clarifications added).

### For a later pass

1. The residual problem bounds every E'_j by 12t. Check in step 3 that the
   "legal solution" used there has exactly this bound and the same centers
   G_j (repetitions allowed, G_j possibly equal for different j).
2. Notation collision across files: E is Lambda^2 V in MASTER.md, the
   whole exterior algebra in BASIC_IDENTITIES.md, and E_p, E'_j are error
   terms. No error found from it so far.

## Pass 2, 2026-12-11 (second AI audit, run 159; new angle: adversarial instances, interface with step 3 and the manuscript)

- Audited file revision: blob 42e9b051f5, last modified in commit 8739bc6 (the text is the pass 1 text with the
  auditor revision); HEAD eba7a1e.
- Scope: whole file, lines 1 to 82, re-read line by line. Interface compared with the Setting of
  proofs/FPT_STEP3_GAUGE.md, with Proposition 3.1, Definition 3.2 and Corollary 3.3 of papers/fpt_theorem.tex
  (lines 104 to 152) and with the pseudo-code of proofs/FPT_STEP5_EXTENSION.md (lines 83 to 108).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Statement | Check in this pass | Finding |
|---|---|---|
| c_p = L_p + E_p, rank E_p <= 4t | Rederived: iota_b iota_a (AB) = A(e_a,e_b) B + B(e_a,e_b) A + (iota_a A)(iota_b B) + (iota_b A)(iota_a B); the last two terms are two products of vectors, rank <= 4. Verified against the expanded quartic on 963 pairs (F0). | OK |
| U = support of H, "the L_p span U" | Tested with U computed as the support of the bivector H (not as the span of the factors): equal to span{L_p} also when the factors are dependent (dim U = 2 with t = 2 and t = 3). | OK |
| Prop 1 (1), (2), (3) | Adversarial families (factors differing by low rank, low-rank factors, dependent and repeated factors), three processing orders each, n up to 44, t up to 3. The number of centers ranges from 1 to 16 for 16 distinct L-values and depends on the order; (1) to (3) hold in all cases; the bound 12t holds for every pair, not only for the basis. | OK |
| "Not claimed" paragraph | Confirmed by examples: one center serving 16 L-values. | OK |
| Prop 2, soundness | Explicit symplectic reduction carried out on dependent tuples, products multiplied out: at most floor(m/2) products (F3). | OK |
| Interface with step 3 | Legal solution of step 3 and Definition 3.2 of the manuscript: same centers with repetitions, same alternating matrix (G_jk here, M there), rho = 12t, same equation. Step 5 line 108 uses the total 2t * 12t. The manuscript adds "for m = 0 the equation reads Q = 0", consistent with the count (2t+1). | OK |

No MINOR, GAP or ERROR. No change to the proof file.

Reading note Z1 (no consequence). Item (1) proves the sharper bound "at most 2^{dim U} centers"; the algorithm
uses 2^{2t} because dim U is unknown. On the adversarial families the greedy procedure returns far fewer centers
than L-values; the enumeration of skeletons is over the centers actually found, so the count of Proposition 2 is
an upper bound only.

### Tests

`python3 audits/scripts/audit_fpt_step1_pass2.py` (standard library, 11 s). Output tuples are
(centers, distinct L-values, dim U, max over all pairs of rank(L_p + its center)):

```
F0 c_p = L_p + E_p against the expanded quartic: 963 pairs OK
F3 Proposition 2 soundness: explicit decomposition into <= floor(m/2) products, 400 tuples OK; (m, products) seen: [(2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (4, 1), (4, 2), (5, 1), (5, 2), (6, 2), (6, 3)]
F1/F2 dense     n=28 t=2 (8t=16): 2 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(16, 16, 4, 8)]
F1/F2 close     n=28 t=2 (8t=16): 4 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(4, 16, 4, 12), (8, 16, 4, 16), (12, 16, 4, 16), (14, 16, 4, 16)]
F1/F2 lowrankU  n=28 t=2 (8t=16): 4 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(4, 16, 4, 10), (4, 16, 4, 12), (8, 16, 4, 14), (12, 16, 4, 16), (13, 16, 4, 16), (14, 16, 4, 16)]
F1/F2 dependent n=28 t=2 (8t=16): 3 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(4, 4, 2, 4)]
F1/F2 alllow    n=28 t=2 (8t=16): 4 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(1, 16, 4, 10), (1, 16, 4, 14), (1, 16, 4, 16), (2, 16, 4, 16), (2, 16, 4, 18)]
F1/F2 close     n=20 t=1 (8t=8): 6 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(4, 4, 2, 4)]
F1/F2 alllow    n=20 t=1 (8t=8): 6 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(1, 4, 2, 4), (1, 4, 2, 6), (2, 4, 2, 8), (2, 4, 2, 10)]
F1/F2 dense     n=36 t=2 (8t=16): 1 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(16, 16, 4, 8)]
F1/F2 close     n=36 t=2 (8t=16): 2 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(6, 16, 4, 14), (7, 16, 4, 14), (8, 16, 4, 14), (8, 16, 4, 16)]
F1/F2 dependent n=44 t=3 (8t=24): 1 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(2, 4, 2, 4)]
F1/F2 close     n=44 t=3 (8t=24): 1 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(8, 64, 6, 20), (9, 64, 6, 20), (11, 64, 6, 22)]
F1/F2 lowrankU  n=44 t=3 (8t=24): 1 instances x 3 orders OK; (centers, distinct L-values, dim U, max rank(L_p + center) over all pairs) seen: [(4, 64, 6, 20)]
ALL CHECKS PASSED
```

Limitation: 8t <= 24 against n <= 44; t >= 4 not run.

### Verdict

second AI audit: no gap found (pass 2).

### For a later pass

An end-to-end toy run of steps 1 to 5 still does not exist (items 6 and 20).
