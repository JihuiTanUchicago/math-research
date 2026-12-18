# Audit of proofs/HARD02_CLIQUE_HARDNESS.md (HARD02)

## Pass 1, 2026-11-30 (run 10, second AI audit)

- File: proofs/HARD02_CLIQUE_HARDNESS.md, blob 1c09c23450 (last modifying
  commit 1c1715f) before the auditor note; after the note e64f4e93d2.
- Scope: whole file read line by line (sections 1 to 8, including the
  HARD02-C remark), without reading proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md
  first. The external input is NP-completeness of CLIQUE (Karp) only.
- Verdict: **second AI audit: no gap found.** No statement changed; four
  reading notes appended to the proof file.

### Findings by section

| Section | Claim | Check | Finding |
|---|---|---|---|
| 1 | QPD in NP | monomial bound C(n,4); certificate of t pairs | OK |
| 2 | CLIQUE <=> SBVC with b_L = q, b_R = M - C(q,2) | chain of inequalities; equality forces abs(L_0) = q because C(.,2) is strictly increasing on [q-1, q] for q >= 2. H2: brute force on 2493 (graph, q) pairs, N <= 5 | OK |
| 3 | SBVC <=> TSC_{0,b_L,b_R}(T_H) for arbitrary subspaces | independence of the a_e; pure tensor vanishes in a quotient iff a factor does; coordinate vectors in B_0 are independent so their number is <= dim B_0. H3: exhaustive over ALL subspaces (not just coordinate), 1142 instances, N <= 4, M <= 4 | OK |
| 4 | TSC_{a,b,c}(T) <=> TSC_{K,K,K}(That), L = 2K+1 | contraction by alpha in Ahat_0^perp lies in Bhat_0 (x) Chat + Bhat (x) Chat_0, rank <= 2K; projection to the private block is alpha(p_{A,i}) I_L (the T, T_B, T_C terms project to 0 since blocks are in direct sum); double annihilator; projection back loses the padding dimension (note 2). H4b: exhaustive equivalence for K = 1, L = 3, all tensors of format up to 2x2x1 / 1x2x2 / 2x1x2 and all budgets in {0,1}^3 with padded dimension <= 8: 436 tensors, 37 NO instances | OK |
| 5 | sigma_U(zT) <= k <=> TSC_{2k,2k,2k}(T) | degree-4 part of the quotient ring is z(A (x) B (x) C); FG formula rederived by hand (all products of two of AB, AC, BC share a block; z^2 = 0). H5: reverse construction gives exactly zT mod U in 300 random trials; forward: the read-off tensor vanishes on the annihilators of the spans of the linear components in 300 random trials | OK |
| 6 | elementary forcing with threshold 8t^2 + 2tp | double contraction (L = R in char 2), kernel bound 8a^2, S_Y + Lambda^2 M has rank <= 8t^2 + 2tp (Lambda^2 M has rank <= dim M <= 2tp), lambda_i exist, alpha(h_i) = D_i by the expansion h = sum omega(h,f_j)e_j + omega(h,e_j)f_j, omega(h_i,h_j) = K_Y(lambda_i,lambda_j) = 0, completion, pure X part. H6: completion with L + L^T = C on 200 random isotropic families | OK |
| 7 | probes and sizes | 2l = 8t^2 + 2tp + 2 > threshold; p = O(N^4), r = O(N^8), t = O(N^8), l = O(N^16), n = O(N^16); H6 checks rank of shifted rows | OK |
| 8 | HARD02-C: shared shifted-row matrices give O(K) padding, t = O(N^4), n = O(N^8) | the annihilator argument only needs every nonzero combination of the matrices on the shared block to have matrix rank > 2K; shifted rows with l = 2K+1 rows have rank l (H6). Sizes then p = O(N^2), r = O(N^4), l = O(t^2 + tp) = O(N^8) | OK (argument sketched in the file, but complete) |

### Tests run

```
$ python3 audits/scripts/audit_hard02.py
H2 ok: CLIQUE <=> SBVC on 2493 (graph, q) pairs, N <= 5
H3 ok: SBVC <=> TSC_(0,bL,bR) over arbitrary subspaces on 1142 instances, N <= 4, M <= 4 (3.5s)
H4a ok (trivial): projection of the contraction is alpha(p) I_L of rank L > 2K unless alpha(p) = 0
H4b ok: equal-budget forcing equivalence (K = 1, L = 3) on 436 tensors (399 YES), exhaustive over subspaces (8.6s)
H5 ok: section 5 multiplication identity, reverse construction and forward cover (300 + 300 random trials)
H6 ok: symplectic completion (200 random trials); shifted-row matrices have rank l on every nonzero combination
all tests passed in 13.3s
```

### Not tested

The forcing theorem of section 6 with actual probes (the threshold makes
instances large); it is the elementary twin of R006's reverse chain, which
was run on planted instances in item 22a. The composed reduction was not run
end to end.

### What a later pass should look at

H4b with K = 2 (needs a faster TSC decider); a planted test of the section 6
chain with the 8t^2 + 2tp threshold on a tiny p.


## Pass 2, 2026-12-18 (run 273, second AI audit, re-audit rule (b), new angles)

- File: proofs/HARD02_CLIQUE_HARDNESS.md, blob e64f4e93d2 (unchanged since
  pass 1; last modifying commit is the auditor note of pass 1).
- Scope: whole file reread line by line (sections 1 to 8 and the note of
  pass 1); sections 5, 6, 7 rederived on paper from the statements before
  reading the proofs. proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md not read.
- New angles (the two items left by pass 1): section 4 decided exactly with
  K = 2; planted test of the reverse chain of section 6 with the probes of
  section 7 at the threshold of the file.
- Verdict: **second AI audit: no gap found.** No MINOR. Proof file not
  modified.

### Findings by section

| Section | Check of this pass | Finding |
|---|---|---|
| 1, 2, 3 | reread; trivial cases of section 2 (q <= 1, q > N, M < C(q,2)) map to fixed instances; b_R >= 0 | OK |
| 4 | exact decider of TSC for budgets <= 2 (two covering subspaces enumerated, the third is the image of a flattening, so the test is a rank); equivalence TSC_{a,b,c}(T) <=> TSC_{2,2,2}(That) with L = 5 on 1,320 tensors of formats 2x5x5 and 3x5x5 (and the two cyclic placements), 91 NO instances, every NO instance exhaustive over all pairs of 2-dimensional subspaces of the padded spaces. Control: the same construction with L = 2K = 4 fails on exactly the 12 NO instances of its sample (a 2-dimensional A_0 covers T and B_0, C_0 of dimension 2 each cover p (x) I_4), so the constant L = 2K + 1 is sharp for this argument | OK |
| 5 | degree-4 part of the quotient, product formula, both directions rederived; identification of sigma_U with the degree-4 part of the ideal (U) = U Lambda^2 X | OK |
| 6, double contraction and kernel bound | rederived (Leibniz twice; L = R in characteristic 2; R is a sum of 2a decomposables; decomposable functionals span the dual). Exhaustive at a = 1 up to GL(W) in dimensions 6, 7, 8: for F in normal form of every rank and every G with FG = 0, G not in {0, F}, the three forms F, G, F + G (= the values of L(x,y)) have rank <= 4 | OK |
| 6, forcing theorem | rederived: (0,4) component gives K_Y in ker mu_Y; (2,2) component of the mixed products lies in Lambda^2 X (x) Lambda^2 M with dim M <= 2tp; alpha(h_i) = D_i from the expansion of h_i in the symplectic basis; omega(h_i, h_j) = K_Y(lambda_i, lambda_j) = 0; completion; (4,0) component. The (3,1) and (1,3) components are not used. Machine: 690 planted instances (below) | OK |
| 7 | probes: rows z^j f(z) independent, alternating rank 2l, 2l = 8t^2 + 2tp + 2 > threshold; size count p = O(N^4), r = O(N^8), t = O(N^8), l = O(N^16), dense length O(N^64) recomputed | OK |
| 8 | HARD02-C: with the shared shifted rows (2K + 1 rows) every nonzero coefficient vector alpha(p_i) gives rank 2K + 1 > 2K on the shared block; sizes p = O(N^2), r = O(N^4), t = O(N^4), n = O(N^8) recomputed | OK |

### Tests run

```
$ gcc -O2 -o tsc audits/scripts/audit_hard02_pass2_tsc.c && ./tsc        (7.5 min)
S4 K=2 pad A: base 2x5x5 budgets (1,2,2) K=2 L=5 padded 3x10x10: 400 tensors, 388 YES, 12 NO, mismatches 0  ok
S4 K=2 pad B: base 5x2x5 budgets (2,1,2) K=2 L=5 padded 10x3x10: 400 tensors, 391 YES, 9 NO, mismatches 0  ok
S4 K=2 pad C: base 5x5x2 budgets (2,2,1) K=2 L=5 padded 10x10x3: 400 tensors, 391 YES, 9 NO, mismatches 0  ok
S4 K=2 pad A: base 3x5x5 budgets (1,2,2) K=2 L=5 padded 4x10x10: 40 tensors, 20 YES, 20 NO, mismatches 0  ok
S4 K=2 pad B: base 5x3x5 budgets (2,1,2) K=2 L=5 padded 10x4x10: 40 tensors, 19 YES, 21 NO, mismatches 0  ok
S4 K=2 pad C: base 5x5x3 budgets (2,2,1) K=2 L=5 padded 10x10x4: 40 tensors, 20 YES, 20 NO, mismatches 0  ok
control L=2K=4: base 2x5x5 budgets (1,2,2) K=2 L=4 padded 3x9x9: 400 tensors, 388 YES, 12 NO, mismatches 12  (control: fails as expected)

$ python3 audits/scripts/audit_hard02_pass2.py                              (37 s)
p=4 r=1 true=0 ann=1 koszul=0: t=2 l=25 n=54, 200 instances ok (gamma != 0 in 200, max dim S_Y 2, max dim M 3, max rank L(x,y) 2)  [0s]
p=4 r=1 true=1 ann=0 koszul=0: t=2 l=25 n=54, 50 instances ok (gamma != 0 in 0, max dim S_Y 0, max dim M 0, max rank L(x,y) 0)  [0s]
p=4 r=2 true=0 ann=0 koszul=1: t=4 l=81 n=167, 100 instances ok (gamma != 0 in 100, max dim S_Y 4, max dim M 4, max rank L(x,y) 2)  [6s]
p=5 r=1 true=0 ann=0 koszul=1: t=3 l=52 n=109, 100 instances ok (gamma != 0 in 100, max dim S_Y 4, max dim M 4, max rank L(x,y) 2)  [7s]
p=4 r=1 true=1 ann=1 koszul=0: t=3 l=49 n=102, 100 instances ok (gamma != 0 in 99, max dim S_Y 2, max dim M 3, max rank L(x,y) 2)  [8s]
p=5 r=2 true=1 ann=1 koszul=0: t=4 l=85 n=176, 60 instances ok (gamma != 0 in 59, max dim S_Y 2, max dim M 3, max rank L(x,y) 2)  [10s]
p=4 r=1 true=0 ann=1 koszul=1: t=4 l=81 n=166, 60 instances ok (gamma != 0 in 60, max dim S_Y 6, max dim M 7, max rank L(x,y) 2)  [13s]
p=6 r=3 true=1 ann=0 koszul=1: t=6 l=181 n=370, 20 instances ok (gamma != 0 in 20, max dim S_Y 4, max dim M 4, max rank L(x,y) 2)  [37s]
kernel bound a = 1 in dimension 6: 540 pairs (F, G) with F G = 0, F in normal form: all of F, G, F + G have rank <= 4
kernel bound a = 1 in dimension 7: 2076 pairs (F, G) with F G = 0, F in normal form: all of F, G, F + G have rank <= 4
kernel bound a = 1 in dimension 8: 8220 pairs (F, G) with F G = 0, F in normal form: all of F, G, F + G have rank <= 4
control (probe of rank 2, Koszul pair (x1 x2)(u0 v0) + (x1 u0)(x2 v0)): lambda_1 does not exist in 20 / 20
all tests passed in 37s
```

What the planted test does. Q = sum of true products + sum D_i H_i on X,
Q* = Q + sum D_i P_i with the probes of section 7 and l = 4t^2 + tp + 1.
The decomposition of Q* handed to the chain has t = (true products) + r +
(kernel pairs) products and is not of the planted shape: besides the pairs
(D_i, H_i + P_i) it contains pairs (ab, ac) and Koszul pairs (ab, cd),
(ac, bd) with random vectors a, b, c, d of X + Y (so gamma != 0 and
K_Y != 0), and the 2t factors are scrambled by 4t random symplectic
transvections. The script then computes S_Y = beta((ker beta)^perp), M,
checks that the (2,2) part of the mixed products lies in
Lambda^2 X (x) Lambda^2 M, solves for the lambda_i, forms the h_i, checks
alpha(h_i) = D_i and isotropy, completes to a symplectic basis by the
recipe of the file, and verifies Q = sum D_i alpha(h'_i) + sum_{j <= t-r}
alpha(u_j) alpha(v_j) by multiplication. Control: with a probe of rank 2 and
a Koszul pair built on its two vectors, lambda_1 does not exist (20 / 20).

### Limits of this pass (not tested)

- The kernel elements planted in the (0,4) component come from decomposable
  pairs, so dim S_Y <= 6 and rank L(x,y) <= 2 in the planted runs: the bound
  8a^2 is far from being exercised there; it is tested exhaustively only at
  a = 1 (dimension <= 8). For a >= 2 it rests on the hand proof.
- Section 4 with two padded directions at K = 2 (budgets such as (1,1,2) or
  (0,2,2)) is too large for the exact decider; only one padded direction
  was run at K = 2 (two and three padded directions were run at K = 1 in
  pass 1).
- The composed reduction was not run end to end (smallest instance has
  thousands of variables).

### What a later pass should look at

A kernel element of mu_Y of rank 4 that is not a sum of two rank-2 kernel
elements, to exercise the 8a^2 bound at a = 2; the exact decider with two
padded directions at K = 2 using the block structure only for speed
(enumerate the covering subspaces modulo the stabiliser of the padding).
