# Proof audit checklist (memory of the recurring audit session)

Rules: see the scheduled prompt. Wording of verdicts: "second AI audit: no
gap found", "second AI audit: gap repaired", "second AI audit: OPEN GAP".
Never PROVEN. "Audited commit" is the last commit that modified the proof
file at audit time; re-audit if `git log -1 -- <file>` shows a newer one
that is not an auditor commit.

| # | File (under proofs/ unless noted) | Done | Date | Audited commit | Verdict | A later pass should look at |
|---|---|---|---|---|---|---|
| 1 | BASIC_IDENTITIES.md (R001, R011 first statement) | done | 2026-11-30 | aca1a31 | no gap found; misprint in Lemma A1 corrected | rest of R011 has no proof in the repository |
| 2 | DIVIDED_POWER_BOUND.md (R010) | done | 2026-11-30 | aca1a31 | no gap found | agreement with classical divided powers, if ever quoted |
| 3 | FPT_STEP1_CLUSTERING.md | done | 2026-11-30 | 43cf121 | no gap found; two clarifications | interface with step 3: bound 12t and the same centers |
| 4 | FPT_STEP3_GAUGE.md | done | 2026-11-30 | f68ffae | no gap found; G4 also confirmed by exhaustive search for n <= 5 | rederive G4 from scratch; use in step 5 |
| 5 | FPT_STEP4_ALTERNATIVE.md | done | 2026-11-30 | 8af9449 | no gap found; one remark added | running time with this family in step 5; letter D used in two senses across files |
| 6 | FPT_STEP5_EXTENSION.md | done | 2026-11-30 | fdeed41 | no gap found; one remark added; time bound with the two-stage family conditional on item 8 | end-to-end toy implementation of steps 1 to 5 does not exist |
| 7 | papers/fpt_theorem.tex against the notes (and pdflatex) | done | 2026-11-30 | 291a50f | no gap found; compiles (6 pages); one paragraph of notes appended; one-round lemma confirmed exhaustively at the prescribed field size for n <= 5, D <= 2 | independent planted test of Lemma 17 with a non-injective projection; no end-to-end run exists |
| 8 | FPT_STEP4_PROJECTION.md | done | 2026-11-30 | 0fa3486 | no gap found; three remarks (set R, formal roots, stage count and family size of the full iteration in P4) | formal test with N >= n + 1; step 5 bound (log n)^{O(t^4)} needs the estimate <= f(t) + n to be stated (item 20) |
| 9 | HALF_DIMENSION.md (R004) | no | | | | |
| 10 | RANK_GAP_DECODING.md (R005) | no | | | | |
| 11 | LOW_RANK_REPRESENTATIVE.md (R002, conditional) | no | | | | |
| 12 | KERNEL_SUPPORT_RANK.md (R003) | no | | | | |
| 13 | ADDITIVITY_HIGH_RANK.md (R028) | no | | | | |
| 14 | PROBE_GADGET.md (R029) | no | | | | |
| 15 | DIRECT_SUM_2C5.md sections 2 to 3 | no | | | | |
| 16 | DIRECT_SUM_2C5.md sections 4 to 9 (hand lemmas, case table logic; cheap scripts only) | no | | | | |
| 17 | COUNTING_CUT_LIFT.md | no | | | | |
| 18 | CNF_CUT_OVERLAP.md | no | | | | |
| 19 | CONDITIONED_CONTRACTION.md | no | | | | |
| 20 | FPT_SUMMARY.md and FPT_REFEREE_NOTES.md (consistency with steps) | no | | | | |
| 21 | papers/paper_I.tex | no | | | | |
| 22 | any proof file added later | no | | | | |

## Run log

- 2026-11-30, run 1: items 1 to 3. No GAP or ERROR. Proof files touched by
  the auditor: BASIC_IDENTITIES.md, FPT_STEP1_CLUSTERING.md (appended
  "Auditor revision" sections). Scripts: audits/scripts/audit_basic_dp.py,
  audits/scripts/audit_fpt_step1.py. Setup note: the add_repo tool was not
  available in the session; the repository was already cloned with push
  access.
- 2026-11-30, run 2: items 4, 5 and 6. No GAP or ERROR. Proof files touched by
  the auditor: FPT_STEP4_ALTERNATIVE.md, FPT_STEP5_EXTENSION.md (appended
  "Auditor revision"). Scripts: audits/scripts/audit_fpt_step3_4alt.py,
  audits/scripts/audit_fpt_step5.py. Setup note: the clone
  starts on a detached HEAD at origin/main and local main is behind; run
  'git checkout main && git merge --ff-only origin/main' first.
- 2026-11-30, run 3: items 8 and 7 (8 first, because 7 and the time bound
  of item 6 depend on it). No GAP or ERROR. Files touched by the auditor:
  proofs/FPT_STEP4_PROJECTION.md and papers/fpt_theorem.tex (appended
  "Auditor revision"). Scripts: audits/scripts/audit_fpt_step4_projection.py,
  audits/scripts/audit_fpt_paper.py. The time bound of item 6 with the
  two-stage family is no longer conditional: it follows from P3 applied
  twice. Setup note: this run started on main, up to date; compile LaTeX
  with -output-directory outside the repository.
