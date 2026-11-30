# Audit of papers/paper_I.tex

## Pass 1, 2026-11-30 (second AI audit)

- Audited blob: cd87b3eaa1 (before the auditor comment); HEAD 0199f40.
  Included fragments (read completely): proofs/high_rank_uniqueness.tex
  fec7a049cc, coordinate_inversion.tex f5801db10e, general_fpt.tex
  b0be7c99e9, gauge_normalization.tex f2e552060d, universal_projection.tex
  339bd42216.
- Nature of the file: a 4-page record of claims. The fragments are
  outlines that state they are not proofs. The only argument given in full
  is the last section (R018, R019). Scope of this audit: that section as a
  proof; everything else for consistency with the registry and with the
  audited proof notes.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Part | Check | Finding |
|---|---|---|
| Setting | sigma(Q) = (1/2) min rank T: normal form of a bivector on E, as in step 1. | OK |
| R004 fragment | 2r <= 4t, element of rank <= 4r <= 8t in the intersection, against "> 8t": agrees with HALF_DIMENSION.md (item 9). "Awaits source recovery" is stale. | MINOR (stale) |
| R005 fragment | Threshold 16 t^2 + 8t as in RANK_GAP_DECODING.md (item 10). Stale "awaits". | MINOR (stale) |
| R007 paragraph | t <= 86 m as in R007_LINEAR_HARDNESS.md line 7 (that proof is NOT audited yet, item 22). | OK as a quotation |
| R008 fragments | Five steps as proved in the FPT notes; "family of size 2^{O(t^2 log t)} poly(n) into dimension O(t^2)" is weaker than what FPT_STEP4_ALTERNATIVE.md proves. Stale "awaits". | MINOR (stale) |
| R018 | U = span of triple contractions. (i) U inside every W with Q in Lambda^4 W: contractions of Lambda^4 W land in W. (ii) Q in Lambda^4 U: in a basis extending one of U, the coefficient of e_a e_b e_c e_d equals the e_a-coordinate of the contraction by the duals of e_b, e_c, e_d (no sign over F_2), which is 0 for e_a outside U. (iii) polynomial time: n^3 vectors. Tested, 460 cases. | OK |
| R018, retraction | r: V -> U linear with r = id on U; Lambda r is an algebra map fixing Q. | OK |
| R019 | By the retraction a shortest decomposition with factors in Lambda^2 U exists, so enumerating 2t elements of Lambda^2 U (2^{2t C(d,2)} lists) decides sigma <= t and reconstructs. 2^{O(t d^2)} poly(n). With d = O(t^{3/2}): 2^{O(t^4)}. | OK |
| Build | pdflatex in papers/ with an output directory outside the repository: 4 pages, no error. | OK |

No GAP, no ERROR.

### Repair made

papers/paper_I.tex: a comment block appended after \end{document}
(pointers to the proofs that now exist; no text changed; MASTER.md says
the draft is frozen).

### Tests

`python3 audits/scripts/audit_fpt_summary_paper_I.py`, part (b):

```
(b) n=8, Q random in Lambda^4 of a random 5-space W: 200 cases, span of triple contractions inside W and Q in Lambda^4 of that span
(b) n=9, Q random in Lambda^4 of a random 6-space W: 200 cases, span of triple contractions inside W and Q in Lambda^4 of that span
(b) n=8, Q random in Lambda^4 of a random 7-space W: 60 cases, span of triple contractions inside W and Q in Lambda^4 of that span
```

### Verdict

second AI audit: no gap found (R018, R019). The rest of the file is a
record of claims, not a proof.

### For a later pass

papers/np_completeness.tex and papers/invariant_lower_bound.tex are not
on the checklist yet (added as items 27 and 28).
