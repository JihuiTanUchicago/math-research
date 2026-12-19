# The subrank gain g(A) (queue item 26, from round 949)

Definition. For a 3-tensor A over a field F let g(A) = sup_R [Q(A (+) R) - Q(R)], the supremum over all 3-tensors R
over F. It measures how much A can add to the subrank of anything; non-additivity of subrank (Derksen-Makam-Zuiddam,
Chen-Ye, R138) is the statement that g(A) > Q(A) for some A.

## Lemma (R223, round 949)
(i) g(A) = max over n >= 0 and restrictions S of A into (F^n)^{(x)3} of n - Q(<n> - S); in particular the supremum is
attained.
(ii) Q(A) <= g(A) <= sr(A); g is monotone under restriction; g(A (+) B) <= g(A) + g(B); g(<1>) = 1.
(iii) Q(A^{(+)k} (+) R) <= Q(R) + k g(A) for all R; in particular Q(A^{(+)k}) <= k g(A).
(iv) g(A) = Q(A) iff Q(A (+) R) <= Q(A) + Q(R) for every R ("A is additive against everything"); this holds when
Q(A) = sr(A).

Proof. (i) Given n and S = (a_1 (x) a_2 (x) a_3)A, put R = <n> - S. The block maps [a_i | id] restrict A (+) R to
S + R = <n>, so Q(A (+) R) >= n, i.e. Q(A (+) R) - Q(R) >= n - Q(<n> - S). Conversely, if q = Q(A (+) R) is witnessed by
block maps [alpha_i | beta_i], then <q> = S + beta(R) with S = alpha(A) a restriction of A, so beta(R) = <q> - S is a
restriction of R and Q(R) >= Q(<q> - S); hence Q(A (+) R) - Q(R) <= q - Q(<q> - S). By R220, n - Q(<n> - S) <= sr(S)
<= sr(A), so the values are bounded integers and the maximum is attained.
(ii) R = 0 gives Q(A) <= g(A); the bound g(A) <= sr(A) is R220. If A' <= A then A' (+) R <= A (+) R. Subadditivity:
Q(A (+) B (+) R) - Q(R) = [Q(A (+) (B (+) R)) - Q(B (+) R)] + [Q(B (+) R) - Q(R)] <= g(A) + g(B). Finally
1 = Q(<1>) <= g(<1>) <= sr(<1>) = 1. (iii) follows from (ii) by induction, (iv) from the definitions and (ii).

Relation to earlier work. For A = W, (i) is R113 (round 585), which reduced the W-additivity question C584 to
Q(<r> - S) >= r - 1 for restrictions S of W; R223 is the general form, with the bounds and subadditivity.

## First values and consequences
- g(W) = 2 over F_2: R138 gives Q(W (+) A) = Q(A) + 2, and g(W) <= sr(W) = 2.
- Hence over F_2, g is not bounded by the asymptotic subrank or by any spectral point: the asymptotic subrank of W is
  2^{h(1/3)} ~ 1.89 < 2. (g is not multiplicative or asymptotic; it is a one-shot quantity.)
- The conflict inequality (C) of C947 needs Q(T_conf (+) R) <= 11 + Q(R) for R in the R136 family; if g(T_conf) = 11 it
  holds against every R; R220 gives only g(T_conf) <= 13.
- If g_F(W) = 1 for a field F, then Q(W^{(+)k}) = k over F (C584) by (iii).

## Questions (item 26)
G1. Is g_F(W) = 1 when char F != 2? (Equivalent to the R113 condition; true would settle C584 over F.)
G2. Over F_2, is g(A) = sr(A) for all A? (Then over F_2 every A with Q(A) < sr(A) is superadditive against some R.)
G3. Is g(A) <= GR(A) over algebraically closed fields? (GR is additive under direct sums.)
G4. g(T_conf) for the 26-cell conflict gadget (R221): is it 11, 12 or 13?

## Computation (round 949)
r949_gain.py (experiments/s23): random restrictions S of W into n = 2, 3, 4 (30 per n, 20 s SAT limit) did not reach
gain 2; the R138 witness uses n = 5 and a specific S, so random search at small n is not effective. Random 3x3x3 tensors
were too slow with this method in the time limit.

## Round 950: G1 is C650, and a G2 test on 2x2x2 tensors
- G1 (g_F(W) = 1 in characteristic != 2) is exactly the open question C650 ("is there a characteristic-0 tensor A with
  Q(W (+) A) = Q(A) + 2?") combined with the star lemma C647 outside characteristic 2 (R113 reduction; F056 refutes C647
  only over F2). Rounds 585-588 and 648-650 already attacked it: coordinate restrictions give only r - 2 in the disjoint
  case, one-hyperplane constructions fail in about a quarter of the r = 4 cases although Q >= r - 1 holds, over F3 no
  counterexample was found (40 instances), and the F2 witness R138 has GR >= 4 in characteristic 0 (AR_p grows to 4.13).
  So G1 is not a new question; the gain framework adds only the consequence Q(W^{(+)k}) <= k g(W).
- The asymptotic subrank of W is 2^{h(1/3)} over every field (W has a tight support; Strassen's lower bound for tight
  tensors and the support functional upper bound hold over any field, see R111 and CVZ Thm. 4.4/Cor. 4.5), so g_F2(W) = 2
  exceeds it, as stated in round 949.
- G2 test (r950_g222.py, r950_g222.txt): for W and for the F4-multiplication tensor M (2x2x2 over F2, Q = 1, sr = 2),
  random restrictions S into n = 5 and SAT checks of Q(<5> - S) >= 4 with a 10 s limit: W 50 tried, 0 failures, 15
  unknown; M 35 tried, 0 failures, 18 unknown. The R138 witness was found in round 648 at a rate of about 1 in 40 among
  disjoint-support stars, so random maps at n = 5 are too sparse, and the unknowns (all potential witnesses, since a
  failure needs an UNSAT answer) make the test inconclusive.

## Round 951: slice-rank certificates do not see the gain; <2,2,2> probe
- Exact F2 slice rank (subspace enumeration, r951_srcert.py, checked on S (sr 2), <5> (sr 5) and two-slice tensors):
  the R138 tensor A = <5> - S has sr_F2(A) = 5 (sr <= 4 is false) although Q(A) = 3. So the gain certificate
  "n - sr(<n> - S)" gives nothing for W, and any search filter for gain witnesses must use a bound strictly between Q and
  sr (in characteristic 2: GR over the algebraic closure of F2, or exhaustive restriction search). Consistent with F126:
  the cheap certificate (slice rank) is far from Q on the very instances that matter.
- G3 probe over F2 (r951_mm.py): A = <2,2,2> (Q 2, GR 3, sr 4); random images S into <n>, test of Q(<n> - S) <= n - G
  with a 5 s SAT limit: gain 4 (would exceed GR): n = 5: 300 and n = 6: 300 tried, all have Q >= n - 3; gain 3: n = 5:
  2000 tried, all have Q >= n - 2; at n >= 6 almost all tests time out. No evidence either way beyond n = 5.

## Auditor revision (2026-12-05, second AI audit, run 48)

No statement of the Lemma changed. Second AI audit: no gap found in R223 and in R220 (lem:Qsr of
papers/partition_rank_hardness.tex), on which it rests. Details and tests in audits/AUDIT_SUBRANK_GAIN_CLAUDE.md.

1. Wording (first values, second item, and the registry row of R223): "g is not bounded by ... any spectral point"
   must be read as "g is not bounded by every spectral point", equivalently not by the asymptotic subrank, which is
   their minimum. Some spectral points do bound g: by (ii), g(A) <= sr(A) <= each flattening rank, and the three
   gauge points are the flattening ranks. For W they equal 2 = g(W).
2. g(W) = 2 over F_2 needs Q(A) <= 3 for the tensor A of R138, recorded there as an exhaustive SAT computation.
   Confirmed here by an independent exhaustive search without a solver (audits/scripts/audit_r138_subrank.c:
   no restriction of A to <4> over F_2, a restriction to <3> exists; under two seconds).
3. Not reproduced: the experiments of rounds 949 to 951 (SAT with time limits; the file itself calls them
   inconclusive), sr_F2(<5> - S) = 5, the bound g(T_conf) <= 13, and the literature statement on the asymptotic
   subrank of W (2^{h(1/3)} = 1.8899; only the arithmetic was checked).

Auditor note (2026-12-19, second AI audit, run 306, pass 2): no gap found; no statement changed. Two items of
the list above are now reproduced: sr_F2(<5> - S) = 5 (exhaustive over subspace triples) and R220 outside
characteristic 2 (proof executed over F_3, F_5). See audits/AUDIT_SUBRANK_GAIN_CLAUDE.md, Pass 2.
