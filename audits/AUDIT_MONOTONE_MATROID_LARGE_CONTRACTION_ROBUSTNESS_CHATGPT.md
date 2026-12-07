# Audit of proofs/MONOTONE_MATROID_LARGE_CONTRACTION_ROBUSTNESS_CHATGPT.md

## Pass of run 88 (2026-12-07)

Audited text: the whole file (58 lines; ChatGPT round 19; other author) at commit 76630ad. No registry number (the note says so).
Scope: Sections 1 to 4 read line by line and rederived by hand. NOT checked: (a) Theorem 4.3 and Definition 4.2 of Cavalar, Fabris,
Mukhopadhyay, Srinivasan, Yehudayoff (arXiv 2512.19515), on which (2) and (3) rest: the page could not be opened in this run (the
fetch needs a permission that an unattended run cannot give), so the hypotheses 'full row rank, primal distance d0 > 2k',
d0 / (k' sqrt t) >= large constant' and the form exp(Omega(sqrt(t) / log r)) of the bound are taken from the note; (b) the round-18
inputs (primal distance > r/4 and dual distance > a of the random matrix) were recomputed as union bounds, the round-18 note itself
was not reread; (c) the references to rounds 14 to 16 in Section 4.

Findings.
- Section 1 (uniform nullity bound (1) and the half-rank version): OK. For fixed U, an independent l-tuple is annihilated by a
  uniform row with probability 2^(-l); at most 2^(ul) tuples; 2^(-l (k - u)) <= (r + 1)^(-2k) since l_q (k - u) >= l_q q / 2 >=
  2 k log2(r + 1); at most (r + 1)^k sets and k values of q. Exact rank law: Pr / bound <= 0.991 in 560 cases.
- Section 2 (pruning lemma): OK. The lifted relations are independent because each is nonzero on its own V_i and zero on the others;
  |U| <= k - q + l_q t_q <= k - q + floor(q/2) = k - ceil(q/2) (l_q t_q is an integer <= q/2); maximality gives the conclusion,
  loops included (t_q >= 1). Half-rank version: floor(k/2) + l t <= floor(k/2) + floor(k/4) <= floor(3k/4). Tested in abstract form
  (hypothesis 'nullity < l on all sets of size <= |S| + l t' checked by brute force): 1650 instances, no violation, bound
  |P| <= (l - 1) t attained 147 times.
- Section 3: OK given the cited theorem. Quotient functionals are original row combinations vanishing on S, so the quotient
  code is the subcode of words vanishing on S, punctured on S, T, P: weight > r/4 - r/16 - k/4 > r/8 and full row rank k'.
  d0 > 2k', t = Theta(a) (t / a tends to 4 ln 2 / 48 = 0.058 slowly), d0 / (k sqrt t) about C / 7: 'sufficiently large by choosing
  C large' is correct, C = 8 gives only about 1.1 to 1.4. Restriction step (P set to 0) and (2): OK. General q: q^2 >= 32 k log2(r+1)
  gives l_q <= q/8 + 1, t_q >= 2, t_q in [q^2 / (32 k log2(r+1)), q^2 / (8 k log2(r+1))], and r >> k^(3/2) / sqrt(log r): OK; (3) OK.
- Section 4: arithmetic OK (sqrt(a) / log r = L U H / (3 U (1 + o(1)))); truncation remark OK (fewer than q columns cannot span).
  The section claims no new lower bound for task B, consistently.
- MINOR: 'log' in k = ceil(4 a log a) is not given a base; the dual-distance union bound a log2(r+1) < k holds for the natural
  logarithm (4 ln a = 2.77 log2 a > 1.5 log2 a) and for base 2. MINOR: the dual distance > a of the unquotiented matrix is not used
  in Section 3. Neither changes anything; the proof file was not edited.

Tests run. Command: python3 audits/scripts/audit_matroid_large_contraction.py all (about 4 s). Output (lines cut at 330 characters):
    null: Section 1, fixed U: Pr[nullity >= l] <= 2^(-l (k - u)) (exact rank law of a k x u uniform matrix)
          560 cases k <= 14: max Pr / bound = 0.9910 at (k, u, l) = (14, 8, 1) (must be <= 1)
          3 x 3 brute force rank counts [1, 49, 294, 168]; formula [1, 49, 294, 168]
          sum_(j <= k) C(r, j) <= (r + 1)^k for 2 <= k <= r < 60: violations 0
    prune: Section 2 in abstract form (hypothesis checked by brute force on random matrices)
          trials with hypothesis true: 1650, false: 3867; violations of the conclusion: 0; largest |P|: 6; cases with |P| = (l - 1) t: 147
    params: Section 3 with k = ceil(4 a ln a), r = ceil(C a^1.5 ln a), l = ceil(8 log2(r+1)), t = floor(k / (4 l)), d0 = floor(r/8)
            columns: a, C, k, r, l, t, |P| <= (l-1) t, k/4, r/4 - r/16 - k/4 - r/8 (must be > 0), d0 / (2k), d0 / (k sqrt t),
            union bounds (log2): primal distance k - r/(8 ln 2) (must be << 0), dual distance a log2(r+1) - k (must be << 0)
            a = 1e+02, C = 8: k = 1.843e+03, r = 3.684e+04, l = 122, t = 3 (t/a = 0.0300), |P| <= 3.630e+02 <= k/4 = 4.608e+02: True; slack 1.842e+03; d0/(2k) = 1.25; d0/(k sqrt t) = 1.443; -4.801e+03, -3.261e+02
            a = 1e+04, C = 8: k = 3.684e+05, r = 7.368e+07, l = 210, t = 438 (t/a = 0.0438), |P| <= 9.154e+04 <= k/4 = 9.210e+04: True; slack 4.513e+06; d0/(2k) = 12.50; d0/(k sqrt t) = 1.195; -1.292e+07, -1.071e+05
            a = 1e+06, C = 8: k = 5.526e+07, r = 1.105e+11, l = 294, t = 46991 (t/a = 0.0470), |P| <= 1.377e+07 <= k/4 = 1.382e+07: True; slack 6.894e+09; d0/(2k) = 125.00; d0/(k sqrt t) = 1.153; -1.988e+10, -1.858e+07
            a = 1e+09, C = 8: k = 8.289e+10, r = 5.243e+15, l = 418, t = 49577190 (t/a = 0.0496), |P| <= 2.067e+10 <= k/4 = 2.072e+10: True; slack 3.276e+14; d0/(2k) = 3952.85; d0/(k sqrt t) = 1.123; -9.454e+14, -3.067e+10
            a = 1e+02, C = 64: k = 1.843e+03, r = 2.947e+05, l = 146, t = 3 (t/a = 0.0300), |P| <= 4.350e+02 <= k/4 = 4.608e+02: True; slack 1.796e+04; d0/(2k) = 9.99; d0/(k sqrt t) = 11.541; -5.131e+04, -2.610e+01
            a = 1e+04, C = 64: k = 3.684e+05, r = 5.895e+08, l = 234, t = 393 (t/a = 0.0393), |P| <= 9.157e+04 <= k/4 = 9.210e+04: True; slack 3.675e+07; d0/(2k) = 100.00; d0/(k sqrt t) = 10.089; -1.059e+08, -7.707e+04
            a = 1e+06, C = 64: k = 5.526e+07, r = 8.842e+11, l = 318, t = 43445 (t/a = 0.0434), |P| <= 1.377e+07 <= k/4 = 1.382e+07: True; slack 5.525e+10; d0/(2k) = 1000.00; d0/(k sqrt t) = 9.595; -1.594e+11, -1.558e+07
            a = 1e+09, C = 64: k = 8.289e+10, r = 4.194e+16, l = 442, t = 46885216 (t/a = 0.0469), |P| <= 2.068e+10 <= k/4 = 2.072e+10: True; slack 2.621e+15; d0/(2k) = 31622.78; d0/(k sqrt t) = 9.237; -7.563e+15, -2.767e+10
            general q: q^2 >= 32 k log2(r+1) implies t_q >= 2 and l_q t_q <= q/2; check on a grid
            11125 (k, r, q) triples: violations 0

Verdict: second AI audit: no gap found in the elementary part (Sections 1, 2 and the reductions of Section 3); the lower bounds
(2), (3) are conditional on the cited Theorem 4.3, which was NOT checked against the source.
A later pass should look at: Theorem 4.3 / Definition 4.2 of arXiv 2512.19515 against the hypotheses used here (in a run where
the page can be opened, or from a copy in the repository); the round-18 note (random code construction).
