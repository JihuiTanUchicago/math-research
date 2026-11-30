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
