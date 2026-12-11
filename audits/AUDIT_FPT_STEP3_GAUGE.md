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

## Pass 2, 2026-12-11 (second AI audit, run 159; new angle: G4 rederived without reading the proof, independent brute force up to n = 6)

- Audited file revision: blob 647dc7bf93, last modified in commit 8739bc6 (text unchanged since pass 1); HEAD eba7a1e.
- Scope: Setting, G1 to G4 and Remarks 1 to 3, lines 1 to 99. G4 was first rederived from the statement alone
  (request of pass 1), then compared with the written proof.
- Auditor: a Claude session of the same model family as the author.

### Rederivation

Tangent formulation. The group GL(V)^m acts on tuples (E_j), one factor per error, centers fixed. In the direction
(X_j), X_j in gl(V), the derivative of sum_{j<k} M_jk F_j F_k is sum_{i,j} M_ij F_i (X_j . E_j), with X . E the
derivation action. For X_j = y (x) l_j with ONE common y this is y . J(l), and the first-order formula is exact
because the only second-order term carries y^2 = 0 (two different vectors y_j, y_k would leave a term
y_j y_k a_j a_k). The finite map id + y (x) l_j has support image g_j(S_j), so no rank increases, and if
y lies in S_a with l_a(y) = 1 it kills y, so rank E_a drops. Minimality therefore forbids: y in S_a,
l_a(y) = 1, y . J(l) = 0. This is the written proof; the steps agree one by one (G1, G2, G3, G4).

**Z1 (auditor, sharpening G4').** The rederivation only uses y . J(l) = 0, not J(l) = 0. So for a legal
solution of minimal total error rank:

> for y in V and l = (l_j): if y . J(l) = 0 in Lambda^4 V, then l_j(y) = 0 for every j with y in S_j.

G4 is the case J(l) = 0 (take, for l_a not zero on S_a, any y in S_a with l_a(y) = 1). The proof is the proof
of G4 word for word, with "by G3 the tuple satisfies the equation" justified by y . J(l) = 0. G4' is strictly
stronger as a test: in the controls below, non-minimal solutions violate G4' far more often than G4 (at n = 6,
rho = 4: 0 of 240 violate G4, 182 of 240 violate G4'). Not used anywhere in the repository; recorded here only.
It is not added to the proof file because it is an addition, not a repair.

### Findings

| Statement | Finding |
|---|---|
| G1, G2, G3 | OK (rederived) |
| G4 | OK; holds on every minimizer of every instance below, as does G4' |
| Remark 3 | OK: l_j(y) = 0 gives g_j^2 = id |

No MINOR, GAP or ERROR. No change to the proof file.

### Tests

`python3 audits/scripts/audit_fpt_step3_pass2.py` (standard library, 30 s; independent of the pass 1 script:
forms are integers, E_2 or E_3 obtained by enumeration or by a linear solve). For each instance ALL legal
solutions are enumerated and every minimizer is tested.

```
n=5 m=2 rho=2: 12 instances, 8768 legal solutions, 112 minimizers (minimal totals seen [2]): G4 and G4' hold on all; control on 720 non-minimal solutions: G4 fails on 42, G4' fails on 462
n=5 m=2 rho=4: 6 instances, 193536 legal solutions, 68 minimizers (minimal totals seen [2]): G4 and G4' hold on all; control on 360 non-minimal solutions: G4 fails on 168, G4' fails on 358
n=5 m=2 rho=4, G_1 = G_2: 4 instances, 129024 legal solutions, 64 minimizers (minimal totals seen [2]): G4 and G4' hold on all; control on 240 non-minimal solutions: G4 fails on 142, G4' fails on 240
n=5 m=2 rho=4, G_1 = 0: 4 instances, 129024 legal solutions, 572 minimizers (minimal totals seen [2, 4]): G4 and G4' hold on all; control on 240 non-minimal solutions: G4 fails on 136, G4' fails on 239
n=5 m=3 triangle rho=2: 3 instances, 349952 legal solutions, 44 minimizers (minimal totals seen [2]): G4 and G4' hold on all; control on 180 non-minimal solutions: G4 fails on 47, G4' fails on 176
n=6 m=2 rho=2: 4 instances, 98 legal solutions, 98 minimizers (minimal totals seen [4]): G4 and G4' hold on all; control on 0 non-minimal solutions: G4 fails on 0, G4' fails on 0
n=6 m=2 rho=2, G_1 = G_2: 2 instances, 6960 legal solutions, 6960 minimizers (minimal totals seen [4]): G4 and G4' hold on all; control on 0 non-minimal solutions: G4 fails on 0, G4' fails on 0
n=6 m=2 rho=4 (linear solve for E_2): 3 instances, 35680 legal solutions, 650 minimizers (minimal totals seen [4, 6]): G4 and G4' hold on all; control on 180 non-minimal solutions: G4 fails on 0, G4' fails on 161
n=6 m=2 rho=4, G_1 = G_2: 1 instances, 10432 legal solutions, 22 minimizers (minimal totals seen [4]): G4 and G4' hold on all; control on 60 non-minimal solutions: G4 fails on 0, G4' fails on 21
ALL CHECKS PASSED
```

Limitations: the minimal total error rank is at most 6 in all instances (2 in most n = 5 instances); n <= 6,
m <= 3. For rho = 2 at n = 6 every legal solution found is a minimizer, so there is no control in those two rows.

### Verdict

second AI audit: no gap found (pass 2).

### For a later pass

Does step 4 or step 5 become simpler with G4' (injectivity of l -> y . J(l) on covectors with l_j(y) = 1)?
Not examined.
