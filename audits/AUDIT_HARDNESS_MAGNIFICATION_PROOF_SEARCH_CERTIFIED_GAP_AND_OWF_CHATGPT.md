# Audit of proofs/HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF_CHATGPT.md

## Pass 1 (2026-12-15, run 246, second AI audit)

Audited file: blob f6d5426ba2, repository HEAD aa6c812 (last commit of the file: 15854ec). Scope: the whole file
(103 lines, ChatGPT round 59), read line by line. Audited step by step: Section 2 (disjoint-conjunction padding
lemma), Section 3 (Cutting Planes refutation of PHP, Theorem A, Corollaries A1, A2), Section 4 (Theorem B, both
directions and the all-length extension), Section 5 (Lemma C and the selector gadget). NOT audited: Section 1
(literature) and every imported theorem. No paper was opened. Used exactly as the file quotes them:
(i) Arteche-Atserias-de Rezende-Khaniki (PAP): polynomial-size Resolution refutations of Ref_{v^3}(F) for
satisfiable F, constructible from an assignment; the lower bound "Theorem 1.6" for unsatisfiable F; the
extraction "Theorem 4.6 / Corollary 4.8" of a satisfying assignment from ANY valid Resolution refutation of the
reflection formula, in time polynomial in its length; (ii) Haken's bound 2^Omega(h) for the clausal PHP with
h+1 pigeons and h holes; (iii) the equivalence weak automatability <=> separability of the canonical pair
(Pudlak; Atserias-Bonet), and the Homer-Selman oracle; (iv) Yao's weak-to-strong amplification; (v) a
witness-preserving Cook-Levin reduction. Section 6 is commentary.

Verdict: second AI audit: no gap found, conditional on the imported theorems (i) to (v). No GAP, no ERROR,
five MINOR.

Findings by section.

- Section 2, pure Resolution: OK. Both parents of a resolution step contain the pivot variable, hence lie in
  the component of the pivot, and so does the resolvent; the two unit parents of the empty clause lie in one
  component; by induction all its ancestors do. The ancestors are a refutation of that component, with no more
  lines. The argument does not need the derived clauses to be non-tautological. Test S2: closure under
  resolution of 60 random pairs (A, B) contains single-component clauses only.
- Section 2, weakening: OK. With maintained subclauses M1 of P1 (containing x in the original) and M2 of P2:
  if x is not in M1 then M1 is a subclause of the resolvent, likewise for M2, otherwise the resolvent of M1, M2
  is one. Tautological parent: if the resolvent is not tautological the tautology was on the pivot, and the
  other parent is a subclause of the resolvent (checked by hand). Test S2: 400 random refutations with
  weakening by literals of the other component and tautological lines; the simulation followed by the ancestor
  trace always returns a valid pure Resolution refutation of ONE component, never longer than the input.
- Section 3, Cutting Planes: OK. S + kx <= k from the k exclusions; adding (k-1)(S <= 1) gives
  kS + kx <= 2k-1; division by k gives S + x <= floor((2k-1)/k) = 1 for every k >= 1. Sum over holes <= h,
  sum of pigeon axioms >= h+1. Test S1 builds the derivation as explicit lines (axiom, nonnegative integer
  combination, division with rounding), checks every rule for h = 1..8 (466 lines at h = 8, integers at most
  2h-1) and checks the division steps semantically for h <= 3.
- Theorem A: OK given (i), (ii). J(F) contains PHP_m, hence is unsatisfiable and pi_CP is valid whatever F is.
  Satisfiable F: the reflection component has a refutation of polynomial bit length. Unsatisfiable F: by
  Section 2 a refutation of J(F) contains one of the reflection component (none, or exponentially long, by
  the imported bound) or of PHP_m (Haken). MINOR 1: the proof first sketches a variant with the
  Atserias-Muller reduction and then says that the PAP formula is the one used; "PHP_m (or PHP_{m+1})" is
  left undecided. Neither affects the statement. The dependence on "PAP Theorem 1.6" is the single point of
  item 3 that this audit could not check.
- Corollary A1: OK. A polynomial clock bounds the output length by a polynomial in m, below 2^(m^c) for
  large m, so on unsatisfiable sources no valid output exists. Converse by prefix search: OK.
- Corollary A2: OK given (i). MINOR 2: the component refuted by the extracted proof can be read off from its
  variables; Haken is needed only to know that it is the reflection component when the proof is short, which
  is how the text uses it.
- Theorem B, OWF => sampler: OK. J_y and sigma depend on (y, lambda) only; the sampler is valid for every
  seed x; a finder with success p yields an inverter with success p for all large lambda (output length
  lambda^d against 2^Omega(m), m >= lambda).
- Theorem B, sampler => OWF: OK. Any r' with T(r') = (F_r, sigma_r) has a valid pi_(r') for F_(r') = F_r, by
  validity for every seed (test S4 on a toy sampler with 8 formulas and 202 distinct proofs). All-length
  extension: lambda = floor(t^(1/B)) gives lambda^B <= t < (lambda+1)^B, seed length <= lambda^B <= t, at
  most B (lambda+1)^(B-1) lengths t per lambda (test S4). The negation of "success o(1)" is "success >= eps
  for infinitely many t", which gives a finder with success >= eps for infinitely many lambda: the argument
  is complete. Success o(1) implies weak one-wayness; Yao applies. MINOR 3: validity of the sampler is
  required only "at all sufficiently large security parameters", so T is one-way only on those lengths,
  which is what the asymptotic definition needs; adversaries are uniform on both sides, consistently.
- Section 5, canonical pair, oracle: quoted, not checked. The observation that Theorem A does not contradict
  a separator (all J(F) are unsatisfiable) is correct.
- Lemma C: OK. Invariant: the prefix is extendible. A satisfiable 0-child is on the B_Q side; an
  unsatisfiable 0-child of an extendible prefix has a refutation of length <= p(|F|) and is on the A_Q side,
  and then the 1-child is satisfiable. Test S3: toy system (short = refuted by unit propagation), separator
  adversarial outside the promise: assignment found for all 463 formulas with the property under three
  adversaries; among 22 satisfiable formulas without it the search fails on 8 (control).
- Selector gadget: OK. F = AND (b OR C) is satisfied by b = 1 and F|b=0 is H literally (test S3). Converse:
  |F|ub| <= |F|, so a polynomial bound q on Q gives the property with p = q (MINOR 4: q nondecreasing).
- MINOR 5: Section 3 says "polynomial number of inequalities"; the count is Theta(h^3) lines with integers
  at most 2h-1 (test S1).

Tests. `python3 audits/scripts/audit_proof_search_certified_gap_pass1.py` (1 s), last line `ALL TESTS PASSED`.
Selected output:

    S1 PHP_8: CP refutation verified, 466 lines (h^3 = 512), largest integer 15
    S2 disjoint padding: 400 random refutations with weakening (cross-component literals, tautologies) of A AND B; subclause simulation + ancestor trace gives a pure Resolution refutation of one component, never longer: 219 of A, 181 of B (largest saving 57 lines); closure of 60 pairs single-component
    S3 Lemma C (toy Q = unit propagation, separator adversarial off the promise): 463 satisfiable CNFs with the property, assignment always found; 22 without it, of which the search fails on 8 (control)
    S3 selector gadget: F = AND (b OR C) is satisfiable and F|b=0 is H literally, 200 random unsatisfiable H
    S4 all-length padding: lambda = floor(t^(1/B)), seed fits in t bits, at most B (lambda+1)^(B-1) lengths per lambda, B = 1..4

What a later pass should look at: PAP Theorems 1.6 and 4.6 / Corollary 4.8 with the paper in hand (does
extraction accept every valid refutation, with weakening, of Ref_{v^3}; is the lower bound stated for the same
parameter v^3); the exact statement of Homer-Selman. A human who knows proof complexity should check these
quotations; nothing else in the note carries weight.
