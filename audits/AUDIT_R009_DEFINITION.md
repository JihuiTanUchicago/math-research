# Audit of proofs/R009_DEFINITION.md

## Pass 1, 2026-12-04 (run 11)

Audited blob 4bfec9d165 (HEAD f0d636e). Scope: whole file. The file
contains a definition and four small checks; the bound of R009 is not
proved there and was not audited.

- Definition well posed: OK (d(t) may be infinite).
- Equivalent form: OK (Lambda pi is an algebra homomorphism, so strength
  does not increase; the converse direction is the definition).
- d(0) = 4: OK.
- d(t) >= n_min(t): OK (if d < n_min every image has strength <= t).
- n_min(t) <= 4t + 4 uses R011 (sigma(S_4) = floor(n/4)); the audit of
  item 1 covered only the first statement of R011, and the exact value
  has no proof in the repository. So this inequality is CONDITIONAL on
  R011; n_min(t) >= (1 - o(1)) sqrt(6t) is conditional on LB02 (item 24,
  not yet audited). Arithmetic 4t + 4 checked by the script.

Verdict: second AI audit: no gap found in what the file proves; the two
numerical bounds inherit the status of R011 and LB02.
