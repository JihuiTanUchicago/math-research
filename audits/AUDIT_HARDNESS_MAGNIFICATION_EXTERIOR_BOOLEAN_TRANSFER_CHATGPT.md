# Audit of proofs/HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER_CHATGPT.md

## Pass 1 (2026-12-15, run 240, second AI audit)

Audited file: blob 586211a794, repository HEAD 2253cc9 (last commit of the file: e200c08). Scope: the whole file
(90 lines, ChatGPT round 60), read line by line. Audited as proofs and rederived by hand: Section 2 (Theorem A
and the two transfer remarks), Section 3 (Theorem B, both directions, and the bound 3 sigma), Section 4
(Theorem C, the proof of sigma(S4) = n/4, tightness of 3 sigma on S4, degree of f), Section 5 (Theorem D and the
comparison with the dimension bound), Section 6 (evaluation of fixed quartics, the parity-P implication).
Interfaces read: MASTER.md (sigma = half the minimal rank of a lift; rank and support of a lift) and item 2 of
this checklist (DIVIDED_POWER_BOUND.md, R010), with which the self-contained divided-power paragraph agrees.
Not audited: Section 1 (literature: Hrubes ECCC TR15-067 and Boyar et al. were NOT read; the November 2026
preprints are only named there), the claim table as such, the decision paragraph. Nothing in Theorems A to D
depends on a cited result; the sentence "equivalent to VP = VNP" in Sections 1 and 6 is a quotation.

Verdict: second AI audit: no gap found. No GAP, no ERROR, seven MINOR (remarks only; no statement changed).

Findings by statement.

- Theorem A: OK. For a product uv the component of degree d >= 2 is the sum of u_i v_(d-i); a term with i >= 2 or
  d - i >= 2 is a multiple of a component already in the ideal I, and the only other term is u_1 v_1 = q_g
  (d = 2). I is generated in degree 2 by products of two linear forms, so its quartic part is the span of
  q_g * (quadratic monomials). The ordinary-polynomial version follows because F2[x] -> exterior algebra is a
  ring homomorphism. Transfer remark: a non-squarefree monomial of degree <= 4 has Boolean degree <= 3, so for a
  formal output of degree <= 4 the squarefree quartic part is Q_4(f). Test T1 (every wire, degrees 2 to 6).
- Theorem B: OK. Lower bound: the quadratic part of (l + c)(m + d) in the Boolean ring is the exterior product
  l m (the terms i = j give x_i); inputs of second-layer ANDs have degree <= 2 with quadratic part in W; the
  quartic part of a Boolean product of two polynomials of degree <= 2 is the exterior product of their quadratic
  parts; the output is an affine combination of variables and ANDs of both layers, so Q = mu(T) with
  T = sum over the selected second-layer gates of A_g wedge B_g, rank T <= 2b, U(T) inside W, rho_dec(U(T)) <= a
  (W is spanned by a decomposable elements, some possibly zero). Upper bound: T = sum_(j <= r) A_j wedge B_j
  with A_j, B_j a basis of U(T); rho_dec(U) first-layer ANDs and r second-layer ANDs. 3 sigma: rho_dec(U) >=
  dim U = rank T and min rank T / 2 = sigma (MASTER). Tests T2a (mechanism, 400 circuits), T2b (synthesis from a
  lift), T2c (the circuit with 3n/4 ANDs for S4 at n = 8 and 12).
  MINOR 1: the optimisation in Theorem B was not evaluated by brute force on any Q (Lambda^2 E has dimension 105
  already for n = 6); only the two inequalities and the S4 instance were tested. Consistent small fact: two ANDs
  never produce a nonzero quartic part (test T5: none among the random circuits; by hand (l + h)(l' + h) has
  degree <= 3), in agreement with M >= 3 sigma.
- Theorem C: OK. A dependence over F2 among j <= 4 columns is a nonempty subset with zero sum; its first rows
  form a Vandermonde system over the field. Moebius inversion: the coefficient on S is the number of R inside S
  with A 1_R = 0, i.e. 2^(|S| - rank A_S) mod 2. Tests T3: m = 2, 3, 4 with the full ANF (quartic part = S4,
  coefficient = [columns independent] on every support of size <= 7, degree = rank A), m = 5 for the
  four-column statement; the note's own sanity counts 70 and 1820 are reproduced.
  MINOR 2: the block of t^2 is redundant (Frobenius is F2-linear: the sum of t^2 over a subset is the square of
  the sum of t), and the block of the constant 1 contributes one check. So rank A <= 2m + 1, with equality for
  m = 3, 4, 5 (rank 7, 9, 11; rank 4 at m = 2), and f needs at most 2m ANDs. "At most 4m - 1" is true and weaker.
  MINOR 3: "five distinct columns are independent for sufficiently large m" holds for every m >= 3: a subset of
  odd size has first coordinate sum 1, and subsets of size 2 and 4 are excluded by the Vandermonde argument
  (test T3 at m = 3, 4). So deg f = rank A >= 5 for all m >= 3; at m = 2 (n = 4) f has degree 4, its quartic
  part is its top symbol and sigma = 1 = n/4, in agreement with Theorem D.
- sigma(S4) = n/4: OK. Lower bound: gamma_j(AB) = j! gamma_j(A) gamma_j(B) integrally, the sum rule, and the
  coefficient (4j)!/(24^j j!) with 2-adic valuation (4j - s(j)) - 3j - (j - s(j)) = 0 (s = binary digit sum,
  s(4j) = s(j)). Upper bound: J - I is nonsingular for even n; gamma_2(S2) = S4; gamma_2(p_1 + p_2 + R) =
  (p_1 + R)(p_2 + R) + gamma_2(R) because gamma_2(p_i) = 0 and R^2 = 0. Tests T4: odd for j <= 79; gamma_2(S2) =
  S4 for n = 4 to 10; gamma_2(AB) = 0 and the sum rule on random elements; explicit symplectic splitting of S2
  and the n/4 products for n = 4, 8, 12, 16.
  MINOR 4: in the integer exterior algebra the coefficient of a 4j-set in gamma_j(S4) is a signed count of the
  partitions into four-sets (for gamma_2(S2) the three pair partitions of a < b < c < d have signs +, -, +); the
  parity is that of the unsigned count, which is all that is used. n is a multiple of 4 because m >= 2.
- Theorem D: OK. Each AND input is (linear form) + constant + earlier ANDs; by induction every AND output is a
  function of the 2M linear forms; in coordinates adapted to their span U, f minus its affine part is a
  polynomial of degree <= 4 in dim U variables (degree is invariant under invertible affine substitutions), and
  the quartic part of a Boolean product of four linear forms is their exterior product. Test T5: 1190 random
  circuits with 3 or 4 ANDs, degree <= 4 and nonzero quartic part, all inside Lambda^4 U; among 326 circuits of
  degree > 4 the quartic part leaves Lambda^4 U in 68, so the degree hypothesis is used.
  MINOR 5: "the 2M linear forms" are the linear parts (in the original variables) of the 2M AND inputs; U is
  their span inside V (the note identifies linear forms with elements of V, as MASTER does).
- Section 5, comparison: from D, sigma <= M(2M - 1)/2 < M^2, and sigma <= d(d - 1)/4 < (d/2)^2 for support
  dimension d, so sqrt(sigma) < d/2: OK.
- Section 6: OK. e_1, ..., e_4 mod 2 by the usual recurrence; the top ANF coefficient is the parity of the
  number of satisfying assignments (test T6).
  MINOR 6: the coefficient of t^n must be extracted with truncation modulo t^(n+1) at every gate (intermediate
  formal degrees can be exponential in the circuit size); this is what "homogeneous-component computation"
  provides. The interpolation variant uses only that the output is the ANF, of degree <= n.
  MINOR 7: the Hrubes equivalence is quoted, not proved or checked here; no statement of the note depends on it.

Tests: `python3 audits/scripts/audit_exterior_boolean_transfer_pass1.py` (2 s). Output:

```
T1 Theorem A: 400 random exterior circuits, every wire, degrees 2..6 in the ideal (output quartic nonzero in 24)
T2a Theorem B lower-bound mechanism: 400 circuits of AND-depth 2 (quartic part nonzero in 160)
T2b synthesis from a lift: 100 lifts, quartic part of the circuit = mu(T)
T2c S4 at n = 8: 4 first-layer + 2 second-layer ANDs = 6 = 3n/4, quartic part = S4
T2c S4 at n = 12: 6 first-layer + 3 second-layer ANDs = 9 = 3n/4, quartic part = S4
T3 m = 2, n = 4: rank(A) = 4 (without the t^2 block: 4; 2m+1 = 5), 1 four-sets each with exactly one zero subset sum; ANF: quartic part = S4, degree = 4 = rank(A), coefficient = [columns independent] on all supports of size <= 7
T3 m = 3, n = 8: rank(A) = 7 (without the t^2 block: 7; 2m+1 = 7), 70 four-sets each with exactly one zero subset sum, every 5 columns independent: True; ANF: quartic part = S4, degree = 7 = rank(A), coefficient = [columns independent] on all supports of size <= 7
T3 m = 4, n = 16: rank(A) = 9 (without the t^2 block: 9; 2m+1 = 9), 1820 four-sets each with exactly one zero subset sum, every 5 columns independent: True; ANF: quartic part = S4, degree = 9 = rank(A), coefficient = [columns independent] on all supports of size <= 7
T3 m = 5, n = 32: rank(A) = 11 (without the t^2 block: 11; 2m+1 = 11), 35960 four-sets each with exactly one zero subset sum
T4 (4j)!/(24^j j!) is an odd integer for j = 1..79
T4 gamma_2(S2) = S4 (n = 4..10), gamma_2(S4) = x1...x8 at n = 8, gamma_2(AB) = 0 and the sum rule on 200 random pairs
T4 n = 4: S2 = sum of 2 disjoint-pair wedges, S4 = sum of 1 products
T4 n = 8: S2 = sum of 4 disjoint-pair wedges, S4 = sum of 2 products
T4 n = 12: S2 = sum of 6 disjoint-pair wedges, S4 = sum of 3 products
T4 n = 16: S2 = sum of 8 disjoint-pair wedges, S4 = sum of 4 products
T5 Theorem D: circuits with degree <= 4 and nonzero quartic part: {2: 0, 3: 465, 4: 725} (M: count), Q in Lambda^4 U in all; degree > 4: 326 circuits, quartic part outside Lambda^4 U in 68
T6 top ANF coefficient = parity of #f^-1(1) = coefficient of t^n in p(t,...,t): 200 random functions
ALL TESTS PASSED
```

A later pass should look at: the exact value of the minimum in Theorem B on all quartics for n = 6 (needs a
search over lifts); Hrubes Theorem 1 and Proposition 3 and the normal form of Boyar et al. on the sources;
priority of the depth-two characterization (the note itself says it is not established).
