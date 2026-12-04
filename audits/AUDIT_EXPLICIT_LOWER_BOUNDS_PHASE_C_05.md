# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md (LB19, LB20, LB21)

## Pass 1, 2026-12-04 (run 15, checklist item 24c-5)

Audited blob: 8570093ad5 (last commit touching the file: 286e843; HEAD at
audit time 2c42f4e). Scope: the whole file, read line by line; all finite
data quoted in the sections "Setting", LB19, LB20, LB21 recomputed by an
independent C program. NOT in scope: the three Z3 runs (UNKNOWN, no
claim rests on them); the repository scripts phase_c5_*.py and pilot.py
were not read and not run; the author-family *_AUDIT.md files were not
read. Inputs taken from earlier audited items: LB09 (sigma(Q3) >= 3),
LB10 (gamma_2(Q3) = 0), R010.

### Findings

- Setting (witness, ranks of mu_j, kernel of mu_4): OK. mu(H*) = Q with
  bit k of a mask = k-th pair in lexicographic order; dim U = 8; ranks
  28, 56, 69, 28, 0 for j = 2..6 with kernels 0, 0, 1, 28, 28; the kernel
  generator of mu_4 equals gamma_2(H*) coordinate by coordinate. (This
  also re-proves gamma_2(Q) = 0 through R010.)
- Equation (1): OK. For all 255, 10795, 97155 subspaces L of U of
  dimension 1, 2, 3, dim(M cap LE) = 7, 13, 18 = 28 - binom(8-d, 2).
  The inclusion mu_2(L wedge U) in M cap LE and the injectivity of mu_2
  then give equality as stated. Annihilator dimensions of lines: 66 - 65
  = 1 in 254 cases, 66 - 61 = 5 in one case: OK.
- LB19: OK. With L = span(A_i), dim L <= 3, the element sum A_i E_i is in
  M cap LE; (1) and injectivity give H_0 + H* = sum A_i wedge B_i with
  B_i in U (L wedge U = sum A_i wedge U, dependent A_i are harmless);
  in the basis (U, E_i + B_i) the U-block of H' is H*. Checked.
- LB20, claim: OK. Steps checked: gamma_2(mu_2 K) = 0 for a single
  product (R010); gamma_2(K) nonzero with support Supp(K) when rank K >=
  4; one-dimensional kernel forces gamma_2(K) = gamma_2(H*), so rank 8;
  iota_x gamma_2(K) = (iota_x K) wedge K and its linear annihilator is
  the line of iota_x K (the quotient bivector has rank 6 in dimension 7,
  so it is not divisible by a vector); hence K = H*, contradicting
  sigma(Q) >= 3. Two-direction part: completing the square is exact in
  characteristic 2 (H' = H_0 + A wedge B + (E_1+B) wedge (E_2+A)); the
  case mu(H* + H_0') = 0 gives rank H' = 10; otherwise rank H* <= 6,
  contradiction. Checked.
- LB21: OK. Case split complete (an alternating form on the
  three-dimensional J has rank 0 or 2). Isotropic case: uses (1) at d = 3;
  additionally Q is not in LE for any of the 97155 (and any of the 255,
  10795) subspaces. Rank-two case: identity QAB = CDFG follows from
  gamma_2 of both sides of (2); P = Q + AB is well defined modulo CE
  (GL_2(F_2) = SL_2, and changes of A, B by C are absorbed in CD);
  F is defined modulo C and is not in span(C) because P is not in CE.
  Data reproduced: the map Lambda^3 U -> Lambda^10 V has rank 28; exactly
  13 J with QABC = 0 (rechecked by direct multiplication); 43 pairs (J, C)
  with QAB in C Lambda^6 V, on 13 distinct J; dim K_C(P) = 1 in 42 cases
  and 4 in one; C in K_C(P) always; P not in CE in all 43 cases; in the
  dimension-four case all 14 elements F outside {0, C} (7 classes) give
  an unsolvable system FG = P mod CE.
- Corollary (rank K >= 10): OK (push-forward along a quotient by a line
  lowers the rank of a bivector by at most 2).

No MINOR, GAP or ERROR. The proof file was not modified.

### Tests

`gcc -O2 -o /tmp/a56 audits/scripts/audit_lb_phase_c_05_06.c && /tmp/a56`
(about 6 s). Output:

```
T0 mu(H*)=Q: yes
T0 dim U = 8
T1 j=2: Lambda^j U dim 28, rank 28, kernel 0
T1 j=3: Lambda^j U dim 56, rank 56, kernel 0
T1 j=4: Lambda^j U dim 70, rank 69, kernel 1
T1 kernel generator == gamma_2(H*): yes ; union of its index sets 0xff
T1 j=5: Lambda^j U dim 56, rank 28, kernel 28
T1 j=6: Lambda^j U dim 28, rank 0, kernel 28
T3 rank of Lambda^3 U -> Lambda^10 V (times Q): 28
T2 d=1: 255 subspaces; dim(M cap LE) histogram: 7:255 ; dim LE histogram: 61:1 65:254 ; Q in LE for 0
T2 d=2: 10795 subspaces; dim(M cap LE) histogram: 13:10795 ; dim LE histogram: 120:1 125:126 128:1 129:10667 ; Q in LE for 0
T2 d=3: 97155 subspaces; dim(M cap LE) histogram: 18:97155 ; dim LE histogram: 183:63 187:1 188:2603 191:65 192:94423 ; Q in LE for 0 ; QABC=0 for 13
T3 J with QABC=0: 13 ; (J,C) with QAB in C Lambda^6: 43 on 13 distinct J ; dim K_C(P) histogram: 1:42 4:1 ; P in CE: 0 ; elements F of K_C(P) outside {0,C} tested: 14 ; solvable FG=P mod CE: 0
T4 survivor plane a=1 b=2 dim K_J=46 rank mu(Lambda^2 K_J)=376 fiber dim=659
T4 dim K_J histogram: 2:574 4:2750 6:3906 8:1900 10:686 12:378 14:214 16:146 18:79 20:54 22:28 24:28 26:25 28:5 30:3 32:3 34:8 38:3 40:4 46:1 ; planes with dim>=6: 7471 ; Q not in mu(Lambda^2 K_J): 7470 ; survivors: 1
```

### Not checked / for a later pass

- The claim of LB20 was audited by hand only; a direct numerical test
  (no K in Lambda^2 U of rank 4, 6, 8 other than H* has gamma_2(K) in
  ker mu_4) is immediate from the kernel being one-dimensional plus the
  uniqueness argument, but the uniqueness argument itself (gamma_2
  determines a nondegenerate K in dimension 8) was not machine tested;
  a test in dimension 4 or 6 analogues is cheap.
- No positive control was run for the relative one-product solver (a
  planted P = CD + FG).
- The Z3 statements are not evidence and were not re-run.

Verdict: second AI audit: no gap found.
