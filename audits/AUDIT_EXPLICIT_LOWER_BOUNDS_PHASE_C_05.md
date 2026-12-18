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

## Pass 2, 2026-12-18 (run 277), new angle

Audited blob: 8570093ad5 (unchanged since pass 1; file not modified by
the auditor). Scope: the 65 lines reread completely; LB19, LB20 (claim
and two-direction part), LB21 (case split, identities, corollary)
rederived by hand; the two items pass 1 left untested are now machine
tested. NOT in scope: the finite data of pass 1 (ranks of mu_j, equation
(1), the 13 / 43 / 42+1 cases) were NOT recomputed in this pass; Z3 runs;
repository scripts phase_c5_*.py.

### Findings

- **LB20, uniqueness step ("the divided square determines a
  nondegenerate bivector on U").** OK, now exhaustive: over all 2^28
  bivectors K of F_2^8, exactly one has gamma_2(K) = gamma_2(K0) (K0 the
  standard symplectic form), and gamma_2(K) = 0 for exactly 10796 =
  1 + 10795 (rank at most 2). Since nondegenerate forms are one
  GL_8-orbit, gamma_2 is injective on nondegenerate forms against every
  bivector. Together with ker mu_4 = span(gamma_2(H*)) (pass 1) this is
  the claim's core: K in Lambda^2 U with mu_4(gamma_2(K)) = 0 is of rank
  at most 2 or equal to H*. Same in dimension 6 (1 of 32768; 652 with
  gamma_2 = 0). In dimension 4 the statement is false (28 forms share
  the divided square, which is the Pfaffian); the file says "in this
  dimension" and its argument needs the quotient bivector of rank >= 4,
  that is rank K >= 6: consistent.
- **LB20, individual steps.** OK on random K of rank 4, 6, 8 (150 each):
  gamma_2(K) != 0 and iota_x gamma_2(K) = 0 exactly when iota_x K = 0
  (support statement). On 60 random nondegenerate K, all 255 covectors:
  iota_x gamma_2(K) = (iota_x K)^K and its linear annihilator is exactly
  {iota_x K}.
- **LB20, two directions.** OK by hand again: (E_1+B)^(E_2+A) =
  E_1^E_2 + E_1^A + E_2^B + A^B, so H_0' = H_0 + A^B; supports disjoint;
  rank H* <= rank H_0' + rank(H* + H_0') <= 4 + 2.
- **LB21, relative one-product solver.** OK, controls written from the
  text: planted P = CD + FG in 12 variables (3 trials): dim K_C(P) = 3
  with C, F, G inside, all three classes of span(F, G) modulo C solvable;
  after adding 5 random quartic monomials: K_C(P) = span(C), no class.
  Control with a large K_C(P), P = x_0 * (random cubic), C = x_0 x_1:
  with 8 variables dim K_C(P) = 22 and none of the 2 097 151 classes is
  solvable (expected: a generic cubic in 6 variables has no linear
  factor); with 7 variables dim K_C(P) = 20 and 127 025 of 524 287
  classes are solvable (expected: every cubic in 5 variables has a
  linear factor). So the filter F P in C Lambda^4 V is not sufficient and
  the second step of the file is needed, as the file does.
- **LB21, logic.** OK by hand: dim(U cap U') >= 3 for a rank-six lift in
  an extension by three directions; alternating form on J of rank 0 or 2;
  QAB = gamma_2(Q + AB) = gamma_2(CD + FG) = CDFG uses gamma_2(Q) = 0 and
  gamma_2 of a single product = 0; F is defined modulo C and is not in
  span(C) because P is not in CE.

Lesson recorded for later scripts: a remainder modulo a subspace is
linear only if the reduction is canonical (clear EVERY pivot position);
the first draft of the control reduced by leading bits only and returned
K_C(P) = 0 for planted instances. The pass 1 C program is not affected
by this remark as far as checked here (its planted-free data agree with
the file; its elimination routine was not reread in this pass).

### Tests

`gcc -O2 -o /tmp/a/c5p2 audits/scripts/audit_lb_phase_c_05_pass2.c` and
`/tmp/a/c5p2 4 ; /tmp/a/c5p2 6 ; /tmp/a/c5p2 8` (3 s):

```
n=4: bivectors 64 ; gamma_2(K)=0 for 36 ; gamma_2(K)=gamma_2(K0) for 28
n=6: bivectors 32768 ; gamma_2(K)=0 for 652 ; gamma_2(K)=gamma_2(K0) for 1
n=8: bivectors 268435456 ; gamma_2(K)=0 for 10796 ; gamma_2(K)=gamma_2(K0) for 1
```

`python3 audits/scripts/audit_lb_phase_c_05_pass2.py` (1 min; argument 8
for the 8-variable control, about 6 min):

```
== LB20, steps of the claim on random bivectors of F_2^8
   rank 4: gamma_2(K) != 0 and iota_x gamma_2(K) = 0 exactly when iota_x K = 0: 150 of 150
   rank 6: gamma_2(K) != 0 and iota_x gamma_2(K) = 0 exactly when iota_x K = 0: 150 of 150
   rank 8: gamma_2(K) != 0 and iota_x gamma_2(K) = 0 exactly when iota_x K = 0: 150 of 150
   rank 8: iota_x gamma_2(K) = (iota_x K)^K and its linear annihilator is {iota_x K}, all 255 x: 60 of 60
== LB21, controls for the relative one-product solver
   planted P = CD + FG (n = 12), trial 0: dim K_C(P) = 3 ; C, F, G in K_C(P): True True True ; classes mod C: 3 ; solvable: 3
      same P plus 5 random quartic monomials: dim K_C(P) = 1 ; C in K_C(P): True ; classes: 0 ; solvable: 0
   (trials 1, 2 identical)
   P = x_0 * (random cubic), C = x_0 x_1 (n = 7), trial 0: dim K_C(P) = 20 ; classes mod C: 524287 ; solvable: 127025
   P = x_0 * (random cubic), C = x_0 x_1 (n = 8), trial 0: dim K_C(P) = 22 ; classes mod C: 2097151 ; solvable: 0
```

(The n = 8 line comes from the run before the script was given its
argument; same code path.)

### For a later pass

- Recompute the 43 surviving (J, C) cases with the Python solver of this
  pass (independent of the pass 1 C program), about the cost of 43
  solver calls in 12 variables.

Verdict: second AI audit: no gap found.
