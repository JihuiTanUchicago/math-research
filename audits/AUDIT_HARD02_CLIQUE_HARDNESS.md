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
