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

## Pass 2, 2026-12-18 (run 271, second AI audit)

- Audited blob: papers/paper_I.tex 1dfeed891d (pass 1 text plus the auditor
  comment after \end{document}); HEAD 0ceccc7. File reread completely (63
  lines). The five included fragments were NOT reread in this run.
- New angle: the algorithm of R019 executed exactly on the smallest case
  where it is not trivial, d = n = 6, t = 1, together with R018 on all
  2^15 quartics.

### Test (audits/scripts/audit_paper_I_pass2.c, 0.9 s)

All 2^30 ordered pairs (A, B) of elements of Lambda^2 F_2^6 were multiplied.
Each Q in Lambda^4 F_2^6 is classified by the rank of its dual 2-form
(complement of monomials) and by the dimension of the span of its triple
contractions.

```
dual rank 0, dim of span of triple contractions 0: 1 forms, sigma <= 1 for 1, sigma >= 2 for 0
dual rank 2, dim of span of triple contractions 4: 651 forms, sigma <= 1 for 651, sigma >= 2 for 0
dual rank 4, dim of span of triple contractions 6: 18228 forms, sigma <= 1 for 18228, sigma >= 2 for 0
dual rank 6, dim of span of triple contractions 6: 13888 forms, sigma <= 1 for 13888, sigma >= 2 for 0
```

Check by hand (independent of the enumeration): GL_6 acts on Lambda^4 as on
dual 2-forms, so there are four orbits, with representatives 0, e1234,
(e12 + e34) e56 and e1234 + e1256 + e3456 = (e12 + e34)(e34 + e56) (the
square of e34 vanishes). Hence sigma <= 1 on all of Lambda^4 F_2^6, as the
enumeration finds. R018: the intrinsic support has dimension 0, 4, 6, 6; the
value 5 does not occur, as it must (every element of Lambda^4 of a 5-space is
a single monomial in a suitable basis, so its support has dimension 4).

### Findings

R018, R019: OK. No GAP, no ERROR, no MINOR. File not modified.
Not tested: R019 with n > d (the retraction step) beyond pass 1; t >= 2.

### Verdict

second AI audit: no gap found (R018, R019). The rest of the file is a record
of claims, not a proof.
