# Referee report: Lemma `lem:Qsr` (and its use in Proposition `R138`)

File: `papers/partition_rank_hardness.tex`, lines 406-419.

**Verdict: CORRECT.** The mathematics is right over every field. A few exposition fixes are recommended; none is a gap.

Claim: if `<r> = B + C` with `sr(C) <= s`, then `<r-s> <= B`. Hence `Q(X (+) Y) <= Q(X) + sr(Y)`.

## Step-by-step check

### (a) Information-set projections
- Let `L_i` be the span of the leg-i vectors of the leg-i slice terms of C. Then `l_i = dim L_i` is at most the number of leg-i terms, so `sum l_i <= s`.
- An information set `J_i` (the pivot columns of a basis matrix of `L_i`) exists over any field. Restricting to `J_i` gives an isomorphism on `L_i`, so `G_i` is well defined and linear.
- Define `P_i : F^r -> F^{[r]\J_i}` by `P_i(x) = x|_{[r]\J_i} - G_i(x|_{J_i})`.
  - For x in `L_i`: `P_i(x) = 0` by the definition of `G_i`.
  - For k not in `J_i`: `e_k|_{J_i} = 0`, so `P_i(e_k) = e_k`.
- For k in `J_i`, `P_i(e_k) = -G_i(e_k)`. This is irrelevant afterwards, because those terms are killed or absorbed into C'.

**OK.**

### (b) The image after projecting to K
- Set `phi_i = pi_K P_i : F^r -> F^K`. This is well defined because `K ⊆ [r]\J_i`.
- Every leg-i term `a ⊗ M` of C has a in `L_i`, so `phi_i(a) = 0` and the whole term maps to 0. Hence `(phi_1⊗phi_2⊗phi_3) C = 0`.
- Images of the terms `e_k^{⊗3}`:
  - **k in K:** the term maps to `e_k^{⊗3}`.
  - **k not in K and k not in some `J_i`:** then `phi_i(e_k) = pi_K e_k = 0`, so the term vanishes.
  - **k in `J_1 ∩ J_2 ∩ J_3`:** the term maps to the rank-one tensor `⊗_i phi_i(e_k)`.
- So the image of `<r>` is `<K> + C'`, where C' is a sum of m rank-one terms. Hence `sr(C') <= m`.

**OK.**

### (c) Counting and the induction measure
- `|K| = r - |J1∪J2∪J3| = r - sum l_i + sum_{i<j}|J_i∩J_j| - m`, so `|K| - m = r - sum l_i + sum_{i<j}|J_i∩J_j| - 2m`.
- Each pairwise intersection contains `J_123`, so the pairwise sum is at least 3m. Hence `|K| - m >= r - sum l_i + m >= r - s + m >= r - s`. The bound is in fact slightly stronger than needed.
- **Case m = 0:** `<K> = B'` and `|K| >= r - sum l_i >= r - s`.
- **Case m >= 1:** every `l_i >= 1`, so `s >= 3` and `m <= min l_i <= s/3 < s`.
- Since m can be any value below s, the induction must be strong (course-of-values) induction on s, for all r and all B at once. The text says only "Induction on s" (see fix 1).
- If `r - s <= 0` the claim is trivially true.

**OK.**

### (d) Form of the induction step
- Let `B' := (phi_1⊗phi_2⊗phi_3) B`. This is a restriction of B by definition.
- Applying the maps to `<r> = B + C` gives `<K> + C' = B'`, i.e. `<K> = B' + (-C')`.
- `sr(-C') = sr(C') <= m`, so the hypothesis has exactly the required form for `s' = m`.
- `<K>` is isomorphic to `<|K|>` in the format `F^K ⊗ F^K ⊗ F^K`.
- The conclusion `<|K|-m> <= B' <= B` together with `|K| - m >= r - s` gives `<r-s> <= B`, because unit tensors restrict to smaller ones.
- The sign is harmless.

**OK.**

### (e) The direct-sum consequence
- Suppose `Q(X (+) Y) = r`, realised by maps `A_i` with `A(X(+)Y) = <r>`. Put `B = A(X(+)0)` and `C = A(0(+)Y)`. There are no cross terms because the restriction is linear.
- `sr(C) <= sr(0(+)Y) = sr(Y)`, since slice rank does not increase under restriction.
- So `<r - sr(Y)> <= B <= X(+)0 ≅ X`. (X(+)0 and X are restriction-equivalent through the inclusion and the projection.)
- Hence `Q(X) >= r - sr(Y)`.

**OK.**

### (f) Fields
Only basic linear algebra over F is used: spans, pivots, linear maps and coordinate projections. There is no division by integers and no genericity argument. The proof holds over every field, including finite fields and fields of characteristic 2 or 3.

**OK.**

### Use in Proposition R138
- **Lower bound:** W = e001 + e010 + e100. The maps `[M_i | Id]` send `W (+) A` to `S + A = <5>`.
- **Upper bound:** `sr(W) <= 2`, e.g. `e0⊗(e0e1+e1e0) + e1⊗e0e0`. Applying the lemma with `X = A` and `Y = W` (the order of summands in the direct sum does not matter) gives `Q(W(+)A) <= Q(A) + 2 = 5` over F_2.
- **Arithmetic:** `5 = Q(W) + Q(A) + 1 = 1 + 3 + 1`. Consistent.
- **Not re-verified:** I did not re-run the exhaustive computation `Q(A) = 3` over F_2. The proposition relies on it.

## Computation (sanity check)
Script: `/home/claude/scratch/qsr_check2.py`.

- **Setup:** random C of slice rank at most s, with a random leg chosen for each term. Set `B = <r> - C`.
- **Test:** an exact search for a restriction `B -> <r-s>`. It searches over linearly independent x- and y-tuples and solves for the z's by enumeration.
- **Results:** 485 cases over F_2 and F_3, with r = 3, 4 and s = 1, 2, 3, gave **0 violations**.
- **Tightness:** for F_2 with r = 3, 120 of 300 cases have `Q(B) = r - s` exactly. So the bound is often attained and is not vacuous.

## Required fixes
None are mathematically required. The following exposition fixes are recommended:

1. Say "strong induction on s (for all r and B simultaneously)", since the step goes from s to `m = |J_123|`, which can be any value below s.
2. State the codomain `P_i : F^r -> F^{[r]\J_i}`, define `B' := (pi_K P_1 ⊗ pi_K P_2 ⊗ pi_K P_3) B` explicitly, and note `sr(-C') = sr(C')`, so the induction is applied to `<K> = B' + (-C')`.
3. Rephrase "the coordinates in J_i are an isomorphism on L_i" as "restriction to the coordinates J_i is injective on L_i".
4. In the consequence, add one clause: `sr(A(0(+)Y)) <= sr(Y)` (slice rank does not increase under restriction), and `X(+)0 <= X`.
5. Typos and flow:
   - Line 396 has "Proposition~Proposition~\ref{R138}"; remove the duplicate word.
   - Line 404 ends "A natural approach, adding one W at a time, fails:", but the next lines are the Chen-Ye sentence and the lemma, not R138. Reorder the text or drop the colon.
6. Optional: the count actually gives `|K| - m >= r - s + m`. This could be noted, but it is not needed.
