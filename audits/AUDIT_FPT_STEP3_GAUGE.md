# Audit of proofs/FPT_STEP3_GAUGE.md (R008, step 3)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit f68ffae; repository HEAD 4929c71.
- Scope: whole file, lines 1 to 99, read line by line. Compared with the
  archived fragment proofs/gauge_normalization.tex, with the residual
  problem of FPT_STEP1_CLUSTERING.md (input interface) and with the places
  where G4 is used: "Use in R008" of FPT_STEP4_ALTERNATIVE.md and Lemma X3
  and the completeness paragraph of FPT_STEP5_EXTENSION.md (output
  interface; step 5 itself is not audited here).
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Setting, legal solution | Same object as the residual problem of step 1: centers G_j (repetitions allowed, nothing in the proofs uses distinctness), alternating matrix (called G_jk in step 1, M here, H_ij in the tex fragment), rank E_j <= rho = 12t, same equation. | OK |
| Support S(C), dim = rank | Image of the contraction V* -> V; C lies in Lambda^2 of it (normal form). The kernel of the contraction is the annihilator of S(C) (dimension count), so "iota_l E_j = 0" and "l vanishes on S_j" are the same condition. Used silently in G4. | OK |
| J is defined on the sum of the S_j^* | Follows from the previous line. | OK |
| G1 | Direct expansion on C = vw; only y^2 = 0 and commutativity mod 2 are used. | OK |
| G2 | Support of Lambda^2 g (C) lies in g(S(C)). Rank = dimension of support. | OK |
| G3 | F'_j = F_j + y a_j with a_j of degree 1; the cross term y a_j y a_k vanishes; reindexing of the sum over j<k into the sum over ordered pairs uses M symmetric with zero diagonal. The gauge acts on E_j only, the centers are not moved, with a different g_j for each j; this is what the formula needs. | OK |
| G4 | y in S_a with l_a(y) = 1 exists because l_a is not zero on S_a. All E'_j have rank <= rank E_j <= rho (legal), E'_a drops strictly, the equation is preserved because J(l) = 0. Minimality is over all legal solutions for the fixed data (G, M, Q, rho); this is exactly how step 5 invokes it. | OK |
| Remark 2 | dim im J = sum of ranks, from injectivity. | OK |
| Remark 3 | If l_j(y) = 0 then g_j is an involution. | OK |

No GAP, no ERROR, no change to the proof file.

### Tests

`python3 audits/scripts/audit_fpt_step3_4alt.py` (seeded, about 5 s, both
audited files). Step 3 part of the output:

```
G1, G2: 400 random cases OK (n = 7), strict drop in all 400
G3/G4 mechanism: 60 instances (n = 7, m = 3), 124 descent moves, all claims hold; J injective at start in 6
G4 brute force n=4 m=2 rho=4: 40 solvable instances (0 unsolvable skipped), 645 minimizers all with J injective; sampled non-minimal solutions: 1592, J non-injective in 1462
G4 brute force n=4 m=2 rho=2: 40 solvable instances (0 unsolvable skipped), 778 minimizers all with J injective; sampled non-minimal solutions: 1554, J non-injective in 1205
G4 brute force n=4 m=3 rho=2: 12 solvable instances (0 unsolvable skipped), 336 minimizers all with J injective; sampled non-minimal solutions: 480, J non-injective in 470
G4 brute force n=5 m=2 rho=2: 6 solvable instances (0 unsolvable skipped), 84 minimizers all with J injective; sampled non-minimal solutions: 240, J non-injective in 58
G4 brute force n=5 m=2 rho=4: 4 solvable instances (0 unsolvable skipped), 644 minimizers all with J injective; sampled non-minimal solutions: 159, J non-injective in 65
```

What the tests do. "Mechanism": for a random solution, while the kernel of
J contains an element not vanishing on the supports, perform the move of
the proof of G4 and assert: the equation is preserved, no rank increases,
the rank of E_a drops. "Brute force": Theorem G4 itself, with no use of
its proof: enumerate ALL legal solutions of a small residual problem
(all tuples of elements of Lambda^2 F_2^n of rank <= rho), take every
solution of minimal total error rank and check rank J = total error rank.
Injectivity fails for many non-minimal solutions, so the test is not
vacuous. Limitation: n <= 5 and m <= 3.

### Verdict

second AI audit: no gap found.

### For a later pass

1. Rederive G4 without reading the proof, in the formulation "the tangent
   map of the orbit of the group acting on each error separately".
2. G4 is about global minimizers. The algorithm of step 5 only needs it for
   one solution, so nothing weaker is used; check this again when step 5 is
   audited (item 6).
