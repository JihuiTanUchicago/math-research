# Audit of proofs/SUBRANK_GAIN_CLAUDE.md (R223) and of R220 (lem:Qsr of papers/partition_rank_hardness.tex)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 48

- Audited blob: d7d1ca5847 before the auditor revision (last commit touching the file: 3c64a7c; HEAD 0a5c923).
  For R220: the statement and proof of Lemma lem:Qsr and the proof of Proposition R138 in
  papers/partition_rank_hardness.tex at the same HEAD (only these two environments of the paper were read).
- Scope: the Lemma (i) to (iv) with its proof and the section "First values and consequences": read line by
  line. Sections "Questions", "Computation", "Round 950", "Round 951": read as records; no experiment re-run.
- Scripts: audits/scripts/audit_r220_r223.py, audit_r220_brute.c, audit_r138_subrank.c.
- Verdict: second AI audit: no gap found (R223, R220). One MINOR wording correction (spectral points).

### R220 (lem:Qsr)

1. P_i kills L_i and fixes e_k for k outside J_i. OK (for x in L_i, x off J_i equals G_i(x on J_i) by definition).
2. With phi_i = pi_K P_i: image of C is zero (every slice-rank-one term has its leg-i vector in L_i). OK.
3. Image of e_k (x) e_k (x) e_k: itself for k in K; zero if k lies in one or two of the J_i (for a leg j with k
   not in J_j, phi_j(e_k) = pi_K(e_k) = 0 because k is not in K); a rank-one tensor (possibly zero) if k lies in
   all three. OK. Hence <K> = B' - C' with B' a restriction of B and sr(C') <= m = |J_1 J_2 J_3|.
4. m = 0: |K| >= r - (l_1 + l_2 + l_3) >= r - s. OK. m > 0: m <= min l_i <= s/3 < s, induction applies;
   |K| - m = r - sum l_i + sum |J_i J_j| - 2m by inclusion and exclusion, and each pairwise intersection contains
   J_123, so the sum of the three is >= 3m. OK.
5. Consequence Q(X + Y) <= Q(X) + sr(Y) (direct sum): the image of 0 + Y under a linear map has slice rank at
   most sr(Y); the image of X + 0 is a restriction of X. OK.
6. Machine: the proof was executed step by step over F2 (information sets, P_i, K, the fate of every diagonal
   term, the identity <K> = B' - C', the count, the recursion) on 4000 instances with r <= 7, s <= 5, half of
   them with leg vectors and matrices drawn from a small pool so that J_1, J_2, J_3 overlap: all assertions
   hold; the recursion (m > 0) was entered 235 times; the bound r - s was attained. Independently of the proof,
   the statement was brute-forced for r = 3, s = 1 over F2: all 10752 tensors <3> - C have Q >= 2.
   Limits: F2 only; s <= 5; the lemma is claimed over every field (the hand check does not use the field).

### R223

1. (i), first inequality. OK: the maps [a_i | id] send A + R (direct sum) to S + R = <n>.
2. (i), converse. OK: a restriction of a direct sum by block maps [alpha_i | beta_i] is alpha(A) + beta(R), no
   cross terms; so beta(R) = <q> - S and Q(R) >= Q(<q> - S). Boundedness by R220 with C = S: Q(<n> - S) >=
   n - sr(S) and sr(S) <= sr(A). OK; the supremum is a maximum of bounded integers.
3. (ii). OK (R = 0; R220; monotonicity of restriction under direct sum with R; telescoping for subadditivity;
   sr(<1>) = 1).
4. (iii), (iv). OK (induction with R replaced by A^{(k-1)} + R; definitions).
5. g(W) = 2 over F2. OK given R138: the maps of R138 send W to S (checked by hand: e1 e1 e2 -> u u' w,
   e1 e2 e1 -> u v' w', e2 e1 e1 -> v u' w'), so Q(W + A) >= 5; Q(A) >= 3 by R220 (sr(S) <= 2); Q(A) <= 3 is
   computational. Re-decided here by an independent exhaustive method (no SAT): for each of the 26040
   independent 4-sets of third-leg combinations, backtracking over the rows of the first map with incremental
   consistency of the linear systems for the rows of the second map: no restriction to <4>; controls: <5>
   restricts to <5>, <5> minus one diagonal term restricts to <4> and not to <5> (83328 = |GL_5(F2)|/5! sets).
6. MINOR (wording): "not bounded by the asymptotic subrank or by any spectral point". The first half is right
   (2 > 1.8899). The second half is false if read as "by no spectral point": g <= sr <= flattening ranks, which
   are spectral points (gauge points), equal to 2 on W. Annotated in the auditor revision; the registry row of
   R223 has the same wording ("not bounded by spectral points"); a short pointer was appended to AUDIT.md.
7. "If g_F(W) = 1 then Q(W^k) = k": OK ((iii) and superadditivity of Q with Q(W) = 1).
8. Not checked: g(T_conf) <= 13 (needs sr of the conflict gadget), the data of rounds 949 to 951, the
   characteristic-0 remarks, the literature values.

### Tests

    python3 audits/scripts/audit_r220_r223.py 4000
    R220 proof executed on 4000 instances over F2 (r <= 7, s <= 5): every assertion of the proof holds;
      recursion depth histogram {0: 4000, 1: 235}; min of (size found) - (r - s) = 0

    gcc -O2 -o r220 audits/scripts/audit_r220_brute.c && ./r220
    r=3 s=1 over F2: 10752 tensors <3> - C tested, 0 with Q < 2

    gcc -O2 -o r138 audits/scripts/audit_r138_subrank.c && ./r138
    control <5>: q=5: restriction FOUND
    control <5> minus e0^3 (subrank 4): q=4: restriction FOUND; q=5: NO restriction (83328 independent sets)
    A = <5> - S of R138: q=3: restriction FOUND; q=4: NO restriction (26040 independent sets)
    Q(A) over F2 = 3

### For a later pass

Run the R220 proof test over F3 (signs matter there: P_i(e_j) = -G_i(e_j)); verify sr_F2(<5> - S) = 5 and
the slice rank of the conflict gadget; the rest of papers/partition_rank_hardness.tex is not audited.

## Pass 2: 2026-12-19, run 306

- Audited blob: 1ea624d726 (proofs/SUBRANK_GAIN_CLAUDE.md, 86 lines; last commit touching it 623a9e1, an auditor
  commit; no research change since pass 1). R220: Lemma lem:Qsr and Proposition R138 of
  papers/partition_rank_hardness.tex as on disk at HEAD fa38282.
- Angle: the Lemma (i) to (iv) and R220 rederived by hand before re-reading the proofs; the two items left by
  pass 1 (R220 outside characteristic 2; sr_F2(<5> - S) = 5) tested with a new script written from the statement
  of the proof, not from the pass 1 script.
- Scope: Lemma and proof, "First values and consequences": line by line. Questions, Computation, rounds 950, 951:
  read; only the slice-rank claim of round 951 was reproduced. Not checked: g(T_conf) <= 13, the SAT experiments
  of rounds 949 to 951 (r949_gain.py, r950_g222.py, r951_mm.py), the literature value of the asymptotic subrank
  of W, the characteristic-0 remarks (GR >= 4, AR_p).
- Verdict: second AI audit: no gap found. No new finding.

### Findings

1. R223 (i). OK. Both directions rederived: a block map [a | id] sends the direct sum A + R to a(A) + R with no
   cross terms (A and R live in complementary summands on every leg); conversely a restriction of A + R onto
   <q> splits as alpha(A) + beta(R). The maximum exists because n - Q(<n> - S) <= sr(S) <= sr(A) (R220).
2. R223 (ii), (iii), (iv). OK. (iv): "g(A) = Q(A)" is by definition "Q(A + R) - Q(R) <= Q(A) for all R".
3. R220. OK over every field. Points looked at with hostility: P_i(e_k) = e_k for k outside J_i and
   P_i(e_j) = -G_i(e_j) for j in J_i (the sign matters outside characteristic 2); a diagonal term with k in
   exactly one or two of the J_i dies because on a leg with k outside J_i the map is pi_K(e_k) = 0; the count
   |K| - m = r - sum l_i + sum |J_i J_j| - 2m >= r - s; the induction is on s with m <= s/3 < s.
   Machine: the proof executed over F_3, F_5 and again F_2, with the END statement checked directly (the
   composed maps of all recursion levels applied to the original B give a unit tensor of size >= r - s), 3000
   instances per field, recursion entered 76 / 69 / 65 times, bound attained.
4. Round 951, "sr_F2(<5> - S) = 5": confirmed exhaustively (all triples of subspaces of F_2^5 with codimensions
   summing to at most 4; none on which the tensor vanishes). Controls: sr(S) = 2, sr(<5> - e_0^3) = 4.
   So the certificate n - sr(<n> - S) indeed gives 0 on the R138 witness, as the file says.
5. "If g_F(W) = 1 then Q(W^k) = k": OK ((iii), and Q is superadditive with Q(W) = 1).

### Tests

    python3 audits/scripts/audit_r220_pass2_fp.py 3000      (2.3 s)
    A: p = 3: proof of R220 executed on 3000 instances (r <= 6, s <= 5); composed maps send B to a unit tensor of
       size >= r - s in every case; depth histogram {0: 2963, 1: 76}; min slack 0
    A: p = 5: ... depth histogram {0: 2955, 1: 69}; min slack 0
    A: p = 2: ... depth histogram {0: 2960, 1: 65}; min slack 0
    B: subspace counts of F_2^5 by dimension: [1, 31, 155, 155, 31, 1]
    B: control sr(S) = 2  control sr(<5> - e0^3) = 4
    B: sr(<5> - S) <= 0, 1, 2, 3, 4: None (no vanishing triple)
    B: hence sr_F2(<5> - S) = 5

### For a later pass

sr of the conflict gadget (bound g(T_conf) <= 13); nothing else specific. Questions G1 to G4 are research.
