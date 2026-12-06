# Audit of proofs/TENSOR_RANK_ROUTE_CLAUDE.md

## Audit pass 2026-12-06 (run 66)

Audited blob: ace66ec840 (round 1144, commit af70096; HEAD 6e2b7db). Scope: the whole file (18 lines, Lemma ST, F151).
No computation (all three parts are one-line counting statements).

### Findings

- Lemma ST (a): OK. f = sum_i x_i f_i by assigning each monomial to its least variable, so strength <= n over every
  field. MINOR: the proof line says "Euler/Taylor"; Euler's identity fails when the characteristic divides d.
- Lemma ST (b): OK as a scoping remark (Tavenas: top fan-in and size n^(O(sqrt d)); a product of sqrt(d)/2 polynomials
  of degree sqrt(d) can have n^(Theta(d)) monomials for d <= n^(1 - c)). It is a statement of non-implication, not a
  theorem.
- Lemma ST (c): OK (slice rank <= n by expanding along one index; partition rank <= slice rank; a flattening is a
  matrix with at most n^(floor(d/2)) rows or columns).
- MINOR: Raz's theorem gives formula lower bounds from tensor rank n^(r(1 - o(1))), r <= log n / log log n; the
  title "cannot reach VP vs VNP" should be read for formulas. Literature marked "to be confirmed" is unconfirmed.

### Verdict

Second AI audit: no gap found (two wording remarks, appended to the proof file as 'Auditor revision (run 66)').

### For a later pass

Nothing mathematical; the literature check announced in the file.
