# Audit of proofs/GRAPH_STRENGTH_MOD_IDEAL.md (R031, Lemma C, conditional reduction)

## Pass 1, 2026-12-04 (run 11)

Audited blob 7c9eb255f9 (HEAD f0d636e). Scope: whole file, read line by
line; R030 (Lemma M in HARDNESS_ROUTE_NOTES.md) and the statement of R029
read for the interfaces; the author's r324.py, r324b.py were read, not run.

Findings.
- Setting (I monomial, sum A_e C_e = I in degree 4): OK.
- R030 as used: gamma_j(Q + sum A_e C_e) = gamma_j(Q) modulo I, then R010. OK.
- Lower bound: gamma_j(Q_G) = sum over 2j-sets (coefficient (2j-1)!!, odd);
  a monomial prod p_i lies in I iff the set contains an edge. OK.
- Upper bound: p_i p_i' = A_ii' y_i y_i' for an edge; the lift
  sum B_ii' p_i ^ p_i' has rank rank(B) because the p_i are independent. OK.
- Consistency remark and clique-cover corollary: OK (rank of J - I over F2
  is c for even c, c - 1 for odd c).
- Lemma C: OK (rank at most 2 alternating = det(w_i, w_i'); vertices with
  w_i = 0 have no non-neighbour).
- Conditional reduction: logic OK given Claim X; quotation of R029 item 3
  OK (s = 0, r = r_0 = |E|, t = |E| + 1, probes of rank > 8(2|E|+1)^2 from
  the Probes lemma). MINOR: "H with an edge" is not needed.
- Computations: C_7 reproduced independently. "All graphs on at most 5
  vertices: floor(alpha/2) = mr/2" reproduced (1099 graphs incl. N = 1..5).
  C_7 plus a chord: not reproduced.

Tests: `python3 audits/scripts/audit_item23.py` (from audits/scripts).
Output (graph part):

```
== GRAPH_STRENGTH_MOD_IDEAL.md
  gamma_j(Q_G) formula and the criterion 2j <= alpha: OK (3 graphs, j <= 3)
  all 1099 labelled graphs on <= 5 vertices: mr even, mr >= 2 floor(alpha/2), Lemma C: OK; mr = 2 floor(alpha/2) in 1099
  sigma_mod <= 1 iff mr <= 2 for 74 graphs on 2..4 vertices (exhaustive search for the product; 0 negative cases skipped, annihilator too large): OK
  C5 (control, must exist)     quadric monomials mod I  40, dim Ann 30, product exists: True
  C5 + isolated vertex         quadric monomials mod I  61, dim Ann 16, product exists: False
     (complement is the 5-wheel, not 3-colourable; mr = 4, alpha = 3; Claim X predicts False)
  C7                           quadric monomials mod I  84, dim Ann 14, product exists: False
     (alpha = 3, mr = 4; file claims dim Ann = 14 and no product) 0 s
C5 + isolated vertex admits a product modulo I: False
all assertions passed, 3 s
```

Additional exhaustive check: for all 74 labelled graphs on 2 to 4 vertices
the product search agrees with mr <= 2. New data point for Claim X:
C_5 plus an isolated vertex has sigma_mod = 2.

Verdict: second AI audit: no gap found. Claim X is open (as the file says).
A later pass: C_7 plus chord; a graph with non-3-colourable complement,
alpha <= 3 and 8 vertices (Mycielski-type complement) as a harder test of
Claim X; the Probes lemma size bound as quoted.
