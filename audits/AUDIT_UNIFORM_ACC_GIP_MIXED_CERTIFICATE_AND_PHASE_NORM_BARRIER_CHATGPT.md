# Audit of proofs/UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER_CHATGPT.md

## Pass 1 (2026-12-15, run 243, second AI audit)

Audited file: blob eba2f31563, repository HEAD fd8affc (last commit of the file: 3cc5632). Scope: the whole file
(94 lines, ChatGPT round 78), read line by line. Audited as proofs and rederived by hand: Section 2 (the family
F, its density, the affine mod-3 representation), Section 3 (Lemma A, Corollary B, the size of eta), Section 4
(inequality (1), the bound beta <= 3 eta, the consequence for the certificate promise of round 75), Section 5
(norm bound, decoder bound). Interface read: proofs/UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md
(round 75), lines 31 to 35: definition of a residue certificate and of the promise. Rounds 76, 77 were not read
(the identity taken from round 77 is restated in the note and was verified directly). No citation is used in a
proof (Babai-Nisan-Szegedy and the others are named for context; not read). Section 6: the author's script is
not in the repository; the three computations were replaced by independent tests. Sections 1, 7: not audited
(state and direction).

Verdict: second AI audit: no gap found (Sections 2 to 5). No GAP, no ERROR, six MINOR (remarks only; no
statement changed).

Findings by section.

- Section 2: OK. F = 1 - [G(X) = 0][G(Y) = 0] = 1 - (1 + s_X)(1 + s_Y)/4; E s_X = (1 - 2^(1-r))^m because the
  columns are independent and a column is all ones with probability 2^-r; m/2^r >= n/(4 r log n) - 1 tends to
  infinity. Projective identity: the number of projective points orthogonal to v is (3^r - 1)/2 for v = 0 and
  (3^(r-1) - 1)/2 otherwise, difference 3^(r-1), odd (test T1, all v for r <= 5). An AND of r bits is
  [x - 1 = 0 in F_3^r]; the product of two ANDs is an AND of 2r bits; F = G(X) + G(Y) + G(X) G(Y) over F_2 is
  an XOR of 2m (3^r - 1)/2 + m^2 (9^r - 1)/2 affine mod-3 tests and a constant (test T1: built for r = 2,
  m = 2 and compared with F on all 256 inputs).
  MINOR 1: 3^r <= 3 (log n)^(log2 3) (r < log log n + 1); the count is O(n^2 (log n)^(2 log2 3 - 2)/(log log n)^2), polynomial as stated.
- Section 3, Lemma A: OK. Induction rederived: |E s prod u_i|^2 <= E over the rows other than row 1 of
  |E_(X_1) s prod_(i >= 2) u_i|^2 (u_1 does not depend on row 1, modulus <= 1), and the square is the
  expectation over two copies of row 1 of the product of the two copies; the new factors
  u_i(X_1^0, .) conj(u_i(X_1^1, .)) still omit row i and have modulus <= 1. After r steps the 2^r-th power of
  the correlation is at most the expectation of the box product, which for one column is the sign of
  prod_i (x_i^0 + x_i^1) (test T2, all inputs for r <= 6): 1 - 2^(1-r). The bound (1 - t)^(m/2^r) <=
  exp(-t m/2^r) with t = 2^(1-r) gives exp(-m/2^(2r-1)).
  Hostile test T2: alternating maximisation over the u_i (the optimal u_i given the others is a conjugate
  phase) on six small (r, m); the largest correlation found is below eta in every case (for r = 2 it is
  2^(-m/2), against eta = 2^(-m/4): the lemma is not tight, which is harmless).
- Section 3, Corollary B: OK. On Boolean inputs a monomial of degree < r meets at most r - 1 rows of X (after
  fixing Y and the unused inputs), so it omits a row; the phase is a product of r factors of modulus one, each
  omitting one row. For s_X s_Y fix Y. Real coefficients are covered by the same argument. Test T3 (moduli
  2, 3, 4, 6, 12, 35, 2^20 and real coefficients).
  Size of eta: 2^r < 2 log n, so 2^(2r-1) < 2 (log n)^2 and m >= n/(2r) - 1: -ln eta >=
  (1 - o(1)) n/(4 (log n)^2 log log n). Test T6: the ratio lies between 0.32 and 0.95 on the grid.
  MINOR 2: r >= 2 needs n >= 5.
- Section 4: OK. 1_A is the average over the dual group of prod Z_(M_i) of the characters evaluated at
  Q(x) - v; each is a unit times exp(i P) with P a real polynomial of degree < r; so the three correlations of
  1_A are at most eta in modulus, and Pr[A and F = 0] = E 1_A (1 + s_X)(1 + s_Y)/4 = beta/4 + (three terms)/4.
  A sound accepting fiber has Pr[A and F = 0] = 0, so beta <= 3 eta. Test T4 (exact counting, 330 random
  mixed-modulus fibers).
  Interface with round 75: there M is fixed, the tests have degree <= D, S <= 2^polylog(n), a certificate is a
  pair (I, v) with |I| <= n^alpha whose cylinder lies in F^-1(1), and the promise is that the cylinders cover
  all (or a constant fraction of the cube among) the satisfying inputs; F has density 3/4 - o(1) >= 2/3. The
  number of certificates is at most sum_(j <= t) C(S, j) M^j <= (t + 1)(M S)^t, and
  log(3 eta (t + 1)(M S)^t) <= n^alpha polylog(n) - Omega(n/((log n)^2 log log n)) -> -infinity. D < r for
  large n. So the promise fails for F with every such list: as stated.
  MINOR 3: the index set I must be finite (on a finite cube any fiber is a finite intersection; immaterial).
  MINOR 4: "cover by sound cylinders needs at least Pr[F = 1]/(3 eta) cylinders" is for cylinders of tests of
  degree < r, as in the rest of the section.
- Section 5: OK. E[F s_X] = mu - (1 + mu)^2/4 = -(1 - mu)^2/4 (test T5, exact); for mu <= 1/4 its modulus is
  >= 9/64; |E H s_X| >= 9/64 - E|H - F| >= 5/64 and |E H s_X| <= eta sum |c_j|. Decoder: with the normalised
  Fourier transform on G = prod Z_(M_i), sum |h^(chi)| <= sqrt(|G|) (sum |h^(chi)|^2)^(1/2) = sqrt(|G|)
  (E |h|^2)^(1/2) <= sqrt(|G|) (test T5), and H = sum h^(chi) chi(Q(x)) is a combination of phases of degree
  < r; hence sqrt(prod M_i) >= 5/(64 eta).
  MINOR 5: mu <= 1/4 holds for all n >= 30 (test T6).
  MINOR 6: the PRG paragraph and the last paragraph of Section 4 are statements of non-claims; nothing to check
  beyond "n/((log n)^2 log log n) = o(n)".

Tests run.

Command: python3 audits/scripts/audit_gip_mixed_certificate_phase_norm_pass1.py (4 s, standard library). Output:

```
T1 projective identity [v = 0] = sum_[a] [a.v = 0] + (3^(r-1) - 1)/2 mod 2: all v in F_3^r, r = 1..5; AND form on all Boolean x
   F = G(X) OR G(Y) as XOR of 176 affine mod-3 tests (plus a constant), r = 2, m = 2: all 256 inputs
T2 r = 2, m = 2: largest correlation found by alternating maximisation 0.500000 <= eta = 0.707107 (exp(-m/2^(2r-1)) = 0.778801)
T2 r = 2, m = 3: largest correlation found by alternating maximisation 0.353552 <= eta = 0.594604 (exp(-m/2^(2r-1)) = 0.687289)
T2 r = 2, m = 4: largest correlation found by alternating maximisation 0.250000 <= eta = 0.500000 (exp(-m/2^(2r-1)) = 0.606531)
T2 r = 3, m = 2: largest correlation found by alternating maximisation 0.853553 <= eta = 0.930605 (exp(-m/2^(2r-1)) = 0.939413)
T2 r = 3, m = 3: largest correlation found by alternating maximisation 0.745331 <= eta = 0.897735 (exp(-m/2^(2r-1)) = 0.910510)
T2 r = 4, m = 2: largest correlation found by alternating maximisation 0.887225 <= eta = 0.983447 (exp(-m/2^(2r-1)) = 0.984496)
   box identity XOR_eps prod_i x_i^(eps_i) = prod_i (x_i^0 + x_i^1), probability 2^-r: r = 1..6, all inputs
T3 Corollary B: random polynomials of degree < r (moduli 2, 3, 4, 6, 12, 35, 2^20 and real coefficients): largest |corr|/eta = 0.4867
T4 inequality (1): 330 random mixed-modulus fibers (degree < r, 1 to 3 tests), largest deviation/eta = 0.1973 (bound 0.75); largest sound accepting fiber beta/eta = 0.0442 (bound 3)
T5 E[F s_X] = -(1 - mu)^2/4 and Pr[F = 1] = 1 - (1 + mu)^2/4, exact, five (r, m)
   Fourier L1 norm of a decoder with |h| <= 1 on prod Z_(M_i): at most sqrt(prod M_i); largest ratio 0.9999 (300 random decoders)
T6 r = ceil(log2 log2 n) >= 2 and mu <= 1/4 hold for all n in (29, 200000)
   n = 2^10: r = 4, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.324, 3^r/(log n)^(log2 3) = 2.106
   n = 2^20: r = 5, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.338, 3^r/(log n)^(log2 3) = 2.106
   n = 2^40: r = 6, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.346, 3^r/(log n)^(log2 3) = 2.106
   n = 2^100: r = 7, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.579, 3^r/(log n)^(log2 3) = 1.479
   n = 2^1000: r = 10, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.950, 3^r/(log n)^(log2 3) = 1.038
   n = 2^10000: r = 14, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.354, 3^r/(log n)^(log2 3) = 2.187
   n = 2^1000000: r = 20, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = 0.906, 3^r/(log n)^(log2 3) = 1.078
ALL PASSED
```

What a later pass should look at: the statement in the status line that the family "defeats the strategy of
R75" against the full text of round 75 (only its lines 31 to 35 were read); rounds 76 and 77 if they get an
audit.
