# Audit of proofs/FIXED_DEGREE_PLANTED_CLAUDE.md (R735)

## Audit pass, run 142 (2026-12-09)

Audited commit: 2dab8a7 (round 1695; last commit touching the file before this pass). Scope: the whole file (69
lines) read line by line as an assembly; L1, L2, L5 were NOT re-audited (runs 135, 141), only their statements as
used here; E1 to E4 not opened (no web access was attempted in this run).

Findings by step
- Setting: coset 2^(-D) Z and the form c + l/2 for D = 1: OK (normal form sum c abs(x^i)/2^(j+1), abs(i) + j <= D).
- Step 0: OK (Fourier on Z/2^D, coefficients are averages of Gamma, modulus <= 1; c (P - alpha) has degree <= D).
- Step 1: OK given L1, L2. MINOR: the subtensor of E3 has D index sets; restrict to their union (D F_D(r) edges),
  then use monotonicity of analytic rank under restriction to subspaces to add coordinates back. Written in the
  auditor revision.
- Step 2: MINOR, missing citation: arank <= prank (Lovett 2019 / Kazhdan-Ziegler), listed as E5 in the revision.
  L3 holds for non-classical P (top derivative is (-1)^T, constant in x).
- Step 3: OK as a quotation of E1 with s = D - 1 (conditional; a human must confirm (i) T-valued Q allowed,
  (ii) K independent of the dimension, (iii) pointwise 'function of').
- Step 4: OK (L4 = Fourier on (Z/2^(D-1))^K; proof written in the revision; was 'pending').
- Step 5 and the final count: OK (eps 2^(-D-2) + eps 2^(-D-2), or eps 2^(-D-2); times 2^D phases gives eps/2).
- Section 7: OK as a description.

Tests (audits/scripts/audit_r1691_r1697_single_step.py F; 45 s)
    F Step 0 max error 3.2e-15; L3 (U^D norm^(2^D) = bias of the top form, non-classical P, D = 2, 3, 4) max error 0.0e+00; L4 max error 1.0e-15
  (random non-classical P from the normal form, N = 4, 5; the (D+1)-fold derivatives are checked to vanish and
  the D-fold derivative to lie in {0, 1/2}; the L3 error is exactly 0 because every term is a root of unity of
  order 2^D whose sum is computed exactly in the tested sizes; no positive control with a wrong T was run.)

Verdict: second AI audit: no gap found (assembly); conditional on E1, E2, E3, E5 (unopened). Four minor additions
written in the 'Auditor revision' section of the proof file. Not an independent human review.
Later pass: open the cited papers with web access; re-derive L2 with the union of index sets explicitly;
positive control for the L3 test.
