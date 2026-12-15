# Audit of proofs/MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md

## Pass 1 (2026-12-15, run 250, second AI audit)

Audited file: blob 31ae7e3d32, repository HEAD 5e57c9d (last commit of the file: b6fb0ea). Scope: the whole
file (130 lines, ChatGPT round 27), read line by line. Audited step by step: Section 1 (law R, identity (1),
derivative identity, B <= 4, (2), success conditioning), Section 2 (posterior product law, (4), (5), (6),
the alternate derivation, the consequence B/(A+B)), Section 3 ((8), (9)), Section 4 ((10) and its K_hat
variant), Section 5 (decoding of u, Fano, (11), the AND circuit), Section 6 (set algebra only). NOT audited:
the existence and properties of the round-22/23 matrices (taken as hypotheses: every t columns independent,
weights of nonzero combinations in [3r/8, 5r/8], k <= r/1000, failure bound delta); the round-26 note (the
"proposed inequality" and the separator bound are not reread; only the statement (4)+(6) proved here is
checked); the phrases about the "full discrepancy conjecture" and the "B scale" (definitions outside the
file); the two literature references (not opened; the note uses only the Donsker-Varadhan inequality, which
is rederived in two lines in the note itself).

Verdict: second AI audit: no gap found. The results are unconditional given the stated matrix hypotheses.
No GAP, no ERROR, five MINOR.

Findings.

- Section 1, (1): OK. Pr_Q0[u] = sum_e (1/r) [U_e = 1] 2^-(k-1) = 2^-k * 2|O_u|/r (every column is nonzero
  because any t >= 1 columns are independent), e given u is uniform on O_u, and X_e = 0 for e in O_u, so
  E_Q0[g(Y) - g(X)] = E_R[(2/r) sum_(e in O_u) D_e]. The identity holds for each fixed p (test T1, exact).
- Section 1, derivative identity and B: OK. For i in H_u, D_i = 1 iff X_i = 0 and i is pivotal for the other
  coordinates; these are independent, so the conditional expectation is (1-p) F_u'(p) by Russo's formula
  (test T1, exact, with F_u' computed from the polynomial). The integral is 4 int (1-p) F_u' dp <=
  4 (3/4)(F_u(1/2) - F_u(1/4)) <= 3, so B <= 3 (MINOR 1); B <= 4 as stated is true.
- Section 1, (2) and success conditioning: OK (d0 = Pr[success] d + Pr[failure] E[g(Y)-g(X) | failure] and
  0 <= g(Y) - g(X) <= 1 by monotonicity).
- Section 2, posterior: OK. For |V| <= t the pairs (U_i, X_i), i in V, are independent given p, and
  Pr[U_i = 1 | X_i = 0] = (1/2)/(1/2 + (1-p)/2) = 1/(2-p), in [4/7, 2/3] (test T2, exact).
- Section 2, (4): OK. m(q0) = (5/4) q0 + (4/5)^4 (1-q0) is increasing, m(2/3) = 0.96987 < 1. Summing
  alpha_i lambda (5 q_i - 4) over i and averaging gives lambda (5A - 4(A+B)) = lambda (A - 4B) (the
  selected coordinates contribute nothing because D_i = 0 there). Then A <= 16 + K/lambda and (1) give (4).
  Inequality (7), with the negative term ln(m0)(A+B), holds for each fixed p (test T2).
- Section 2, (5): OK. KL(Ber(q) || Ber(q0)) <= max(ln(1/q0), ln(1/(1-q0))) <= ln 3.
- Section 2, (6): OK. H(U_V | z) = sum_i H(U_i | z) by the product law, H(U_V | S_V, z) <= sum_i
  H(U_i | S_V, z), data processing to D_i, and the D_i = 1 term of I(D_i; U_i | z) is alpha_i KL(q_i || q0)
  because the law of U_i given z alone is Ber(q0(p)). Test T2: K_V <= I(S_V; U_V | X_V, p) for every block.
- Section 2, alternate derivation and consequence: OK (S_V contains absent coordinates only, so under the
  product of the marginals the exponential moment is a product of factors m(q0) <= 1; B/(A+B) <= B/A <= 4/A).
- Section 3, (8): OK. Zero information of the first T answers: the probability of a transcript prefix given
  (U_V, X_V, p, seed) is the probability of a fixed list of at most T answers at fixed outside indices, a
  function of at most T columns outside V, independent of (U_V, X_V) because |V| + T <= t. Chain rule on the
  later slots, each worth at most ln 2 Pr[L_V >= j]. Seed: I(U_V; S_V | Z) <= I(U_V; S_V, R0 | Z) =
  I(U_V; S_V | Z, R0). Test T3: exact independence for 300 random adaptive trees with at most T queries; with
  T+1 queries independence fails (control: the budget t - |V| is the right one); (8) holds for 120 exact
  stopping algorithms.
- Section 3, (9): OK, with the explicit form d <= [32 + (2 ln 2/lambda) sum_V E(L_V - T)_+]/(r(1-delta)),
  2 ln 2/lambda = 6.21 (MINOR 2).
- Section 4, (10): OK. Each term of W is +1 or -4; A - 4B = E W(U, S) <= sum_V E W(U, Shat_V) + 4 E_edit;
  lambda E W(U, Shat_V) <= I(Shat_V; U_V | Z) by Donsker-Varadhan against the product of the marginals, where
  the hypothesis "Shat_V consists of absent coordinates of V" is what makes the exponential moment <= 1
  (a selected coordinate would contribute exp(-4 lambda) < 1 as well, so the hypothesis is not even needed).
  Test T4: the K_hat form for arbitrary Shat, including one that reads the hidden mask.
- Section 5: OK. |H_u cap O_v| >= r/16 follows from the weight hypothesis (MINOR 3). (3/4)^(r/32) =
  exp(-0.00899 r) <= exp(-r/128), and 2^k <= exp(0.000694 r). When every v outside {0, u} has a selected
  outside column M_i with v.M_i = 1, the selected outside columns span u^perp (u != 0) or everything (u = 0);
  a nonzero u never produces rank k, so the decoder errs only on the exceptional event (test T5: decoder
  logic). Fano and H(U_V | X_V, p) = m E_p[(1-p/2) h2(1/(2-p))] are correct (Pr[X_i = 0] = 1 - p/2). For the
  AND circuit: under Q, u != 0, |Y| <= 5r/8 + 1 < r for r >= 3; under R, S is nonempty only if |X| = r-1,
  which forces u = 0 and has probability at most r (1/2)^(r-1) (no assumption on k is needed, MINOR 4).
- Section 6, set algebra: OK (test T6, DAGs with fan-out). The rest of the section is commentary.

MINOR.

1. Section 1: the integral gives B <= 3, not only B <= 4 (factor (1-p) <= 3/4 on [1/4, 1/2]); so (4) holds
   with 24 in place of 32 and (10) likewise. Not changed in the text.
2. Section 3: the constant hidden in (9) is 2 ln 2/ln(5/4) = 6.21 in front of the excess sum, plus 32.
3. Section 1: the hypothesis "|H_u cap O_v| >= r/16 for distinct nonzero u, v" is a consequence of the
   weight hypothesis: |H_u cap O_v| = (|O_v| - |O_u| + |O_(u+v)|)/2 >= (3r/8 - 5r/8 + 3r/8)/2 = r/16. It is
   not an extra property to be verified for the matrices.
4. Section 5: "an exponentially small event" for the exception under R is true without any lower bound on
   k: the event |X| = r-1 has probability at most r 2^-(r-1) given u = 0.
5. Section 6: "I <= H(S_V | X_V, p) <= ln K_V" uses K_V for a cofactor count, while K_V in (3) is the block
   charge; two different objects with one name.

Tests. `python3 audits/scripts/audit_conditional_pivotal_information_pass1.py` (12 s). Output:

    T1 d0 = 2A/r exactly at fixed p (direct Q0 enumeration) and E[sum (1-U_i) D_i] = E_u (1-p) F_u'(p) exactly: 72 (matrix, g, p) cases OK; integrated B <= 3 in all (max 0.4014)
    T2 posterior product law with q0 = 1/(2-p) exactly; (7) lambda(A-4B) <= K + ln(m0)(A+B), K <= ln 3 (A+B), K_V <= I(S_V;U_V|X_V,p) at fixed p: 72 (matrix, g, partition, p) cases OK (K > 0 in 48; max lhs-rhs of (7) = -0.0027); m0 = 0.96987
    T3 (odd-weight columns in F_2^4, r = 8, t = 3, p = 1/3): transcript of <= T = t-|V| adaptive outside queries independent of U_V given X_V exactly in 300 trees; with T+1 queries independence fails in 187 of 300 (control); (8) for 120 exact stopping algorithms (I > 0 in 57, max I / (ln 2 E(L-T)_+) = 0.014)
    T4 A - 4B <= K_hat/lambda + 4 E_edit and K_hat <= I_hat for arbitrary Shat (noisy, mask-leaking, pivotal set of another function): 36 cases OK (max slack side -1.1678)
    T5 decoder: whenever every v outside {0,u} has a selected outside column with v.M_i = 1, the rank is k (u = 0) or k-1 with unique nonzero annihilator u: OK on [163, 88, 62] samples (toy failure probabilities ['0.781', '0.699', '0.822'] - tiny r, not exponentially small); H(U_i|X_i,p) = (1-p/2) h2(1/(2-p)); constants (3/4)^(r/32) <= exp(-r/128), 2^k exp(-r/128) -> 0 for k <= r/1000: OK
    T6 T_v recursion (intersection at AND, union at OR, [r] or {i} at inputs) and S = T_out if g(X) = 0 else empty: 19200 (DAG with fan-out, X) cases OK
    ALL TESTS PASSED

Limits of the tests: all matrices are tiny (k = 3 or 4, r = 7 or 8, t <= 3) and are not round-22 matrices;
every inequality is tested at fixed p in {1/4, 1/3, 1/2} (each holds pointwise in p, which is stronger),
except B <= 3, tested by Simpson integration; (11) is asymptotic and only its ingredients are tested (the toy
decoding failure probabilities are large, as expected for r = 7, 8); T4 does not test the I_hat form
separately (it is implied by K_hat <= I_hat, which is tested).

A later pass should look at: the round-26 note (statement of the proposed inequality and of the separator
bound; no audit of that interface here); the definition of the success event and of delta in rounds 22/23;
a test of (8) with a matrix where t is larger than 3.
