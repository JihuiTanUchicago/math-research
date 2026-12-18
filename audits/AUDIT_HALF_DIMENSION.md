# Audit of proofs/HALF_DIMENSION.md (R004)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 3598be0; repository HEAD d8fc761.
- Scope: whole file, lines 1 to 151, read line by line. Interfaces checked:
  R001 as proved in BASIC_IDENTITIES.md (Theorem A2, audited in item 1);
  the registry row R004; the use of H4 in RANK_GAP_DECODING.md (Claim 4).
  Not checked: proofs/high_rank_uniqueness.tex beyond its statement; the
  use of R004 inside R007 (hardness proofs are later checklist items).
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Setting | T in ker mu of rank 2r, written with exactly r terms, so A_i, B_i is a basis of the support S. T: E^* -> E factors as E^* -> S^* -> S (restriction, then an isomorphism); tau(T(phi), T(psi)) = phi(T(psi)) is a symplectic form on S. | OK |
| H1 | T(x^y) = L(x,y) by the formula T(phi) = sum phi(A_i)B_i + phi(B_i)A_i and (x^y)(A) = A(x,y). R001 with Q = 0 gives L = E in characteristic 2, rank <= 4r. The functionals C -> y(iota_x C), y in V^*, are exactly those vanishing on K_x (they factor through the injection S/K_x -> V and all of V^* is available). Image under S^* -> S is the tau-orthogonal of K_x. | OK |
| H2 | S_x cap U' = 0 gives dim K_x >= u. Radical of C has 2^(n - rank C) elements; rank > 4r and rank even give <= 2^(n-4r-2). Union bound (2^u - 1) 2^(n-4r-2) < 2^n needs only u <= 4r+2. | OK (evenness of rank used silently: MINOR, annotated) |
| Remark r = 1 via R003 | Superseded by H4; R003 is conditional on (T), but the final proof does not use it. | OK |
| H3 | Kernel of an alternating map equals the annihilator of its image. dim H(U'^0) = dim(U+U') - dim U' = c. Rank of E^* -> E -> E/U equals rank of the dual map, which is T restricted to U^0 because T is self-dual (alternating, characteristic 2); T = H' on U^0; dimension c'. Case split c' <= r or c' > r gives >= r. The hypothesis dim U' <= dim U is used only for c' <= c. | OK |
| Round-311 consequence | Correct as a description of that state; superseded. | OK |
| H1' | iota_x A_i, iota_x B_i lie in Lambda_x, dim Lambda_x = 2r - dim K_x = dim S_x; each term of E(x,y) is (element of Lambda_x) times (vector); collecting along a basis gives rank <= 2 dim S_x. | OK |
| H4 | (i) dim S_x <= r from S_x cap U'' = 0 and dim U'' = r. (ii) elements of S_x + S_x' have rank <= 2r + 2r = 4r, so the sum meets U'' trivially, has dimension <= r, and K_x cap K_x' = (S_x + S_x')^perp has dimension >= r. (iii) bad set <= (2^r - 1) 2^(n-4r-2) < 2^(n-1); for good x, dim K_x = r exactly; two good x have the same K. (iv) more than half of V^* cannot lie in a proper subspace; iota_x C = 0 for all x gives C = 0; contradiction with r >= 1. | OK |
| Theorem (R004) | rank T <= 4t so r <= 2t; H3 applies because dim U' <= 2t = dim U; elements of S cap U have rank > 8t >= 4r; H4 with U'' = S cap U. No minimality of the decomposition is used. Matches the registry row. | OK |

MINOR: the title and first paragraph still say "partial" although the
note is complete since round 312. Annotated in an "Auditor revision"
section at the end of the proof file (no text deleted).

No GAP, no ERROR.

### A testable consequence of H4 (derived by the auditor)

Let c_1..c_r be independent with every nonzero element of U'' = <c_i> of
rank > 4r, and suppose sum_i c_i d_i = 0, d_i in Lambda^2 V. Put
T = sum_i c_i ^ d_i in ker mu. T = 0 iff d_i = sum_j M_ij c_j with M
symmetric. If T != 0, let 2r' = rank T (r' <= r), S' its support and rho
the dimension of the image of <d_i> in E/U''. Then dim S' = dim(S' cap
U'') + rho, and S' cap U'' contains T(U''^0) = {sum_i phi(d_i) c_i},
of dimension rho; so dim(S' cap U'') >= r', and all its nonzero elements
have rank > 4r >= 4r', contradicting H4. Hence the solution space of
sum c_i d_i = 0 has dimension exactly r(r+1)/2. This is non-vacuous for
small n and was confirmed (below). For r = 1 it says: multiplication by a
2-form of rank >= 6 on Lambda^2 V has kernel {0, A}.

### Tests

`python3 audits/scripts/audit_half_dimension.py` (seeded, about 11 s):

```
H3: 4000 random pairs (N in 6,8,10): dim(S cap U) = 2r - c', >= c, >= r all hold; equality dim = r > 0 in 622
H1/H1': n=6, dim of ambient span 6: 66 kernel elements T, ranks [(2, 22), (4, 26), (6, 18)]; dim S_x = 2r - dim K_x and rank <= min(4r, 2 dim S_x) for all x,y; bound 2 dim S_x attained 56240 times
H1/H1': n=6, dim of ambient span 8: 18 kernel elements T, ranks [(4, 1), (6, 10), (8, 7)]; dim S_x = 2r - dim K_x and rank <= min(4r, 2 dim S_x) for all x,y; bound 2 dim S_x attained 752 times
H1/H1': n=7, dim of ambient span 10: 6 kernel elements T, ranks [(8, 2), (10, 4)]; dim S_x = 2r - dim K_x and rank <= min(4r, 2 dim S_x) for all x,y; bound 2 dim S_x attained 0 times
H4 consequence: n=6, r=1: 20 random U'' (all nonzero ranks > 4; 45 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 1
H4 consequence: n=7, r=1: 20 random U'' (all nonzero ranks > 4; 23 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 1
H4 consequence: n=8, r=1: 20 random U'' (all nonzero ranks > 4; 21 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 1
H4 consequence: n=10, r=2: 12 random U'' (all nonzero ranks > 8; 160 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 3
H4 consequence: n=11, r=2: 6 random U'' (all nonzero ranks > 8; 11 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 3
H4 consequence: n=14, r=3: 2 random U'' (all nonzero ranks > 12; 124 tries): solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = 6
control (rank 4, n=8): solution space dimension 5 (> 1, so the rank hypothesis matters)
ALL CHECKS PASSED
```

Limits of the tests: H1 and H1' are checked on kernel elements found
inside random 6- to 10-dimensional subspaces for n = 6, 7, where the bound
4r is weak; the bound 2 dim S_x is the informative one there. H4 itself is
tested only through the consequence above, which covers the configuration
where U'' is Lagrangian in S. The configuration with tau non-degenerate on
U'' (for example c_1 c_2 = c_3 c_4 with <c_1, c_2> of high rank) is a
nonlinear search and was not tested numerically; it is covered by the
proof only.

### Verdict

Second AI audit: no gap found. A later pass should: rederive H4 without
reading it; test the non-Lagrangian configuration for r = 2, n = 10 (a
search over c_3, c_4); check the use of R004 inside R007.

## Pass 2, 2026-12-18 (second AI audit, run 266)

- Audited file revision: blob ace119e920 (repository HEAD 055338b); the proof text
  is unchanged since pass 1 (only the pass-1 auditor revision follows it).
- Scope: whole file, lines 1 to 175, reread line by line. New angle: H1, H2,
  H1', H3, H4 and the final theorem rederived on paper before comparing with
  the text; two new tests (below). Not checked: the use of R004 inside R007
  (belongs to the hardness items); proofs/high_rank_uniqueness.tex.

### Rederivation (points where a referee would push)

| Statement | Point checked | Finding |
|---|---|---|
| H1 | S_x = K_x^perp needs that the map S^* -> S, phi|_S -> T(phi), is well defined and bijective (kernel of T = annihilator of S because T is alternating) and that tau(T(phi), C) = phi(C); then T(phi) lies in K^perp iff phi kills K. The functionals C -> y(iota_x C) are all functionals vanishing on K_x because S/K_x embeds in V. | OK |
| H2 | x = 0 is always bad (K_0 = S); it is inside the counted radicals. Count needs rank >= 4r + 2 (even ranks). | OK |
| H3 | kernel of H = U^0 (H alternating, hence self-dual); dim H(U'^0) = dim(U + U') - dim U' = c; rank of E^* -> E -> E/U = rank of the dual map = dim T(U^0) = dim H'(U^0) = c'. | OK |
| H1' | needs A_i, B_i in S (true: T is written with exactly r terms), so iota_x A_i, iota_x B_i lie in Lambda_x. | OK |
| H4 | (ii) uses dim U'' = r and dim S = 2r; (iii) for good x both inequalities give dim K_x = r, and dim(K_x cap K_x') >= r forces equality of the two spaces; (iv) more than 2^(n-1) good elements span V^*, and iota_x C is linear in x. The rank hypothesis enters only through "(S_x + S_x') cap U'' = 0" and through the count of bad x. | OK |
| Theorem | r <= 2t, so 8t >= 4r; H3 needs dim U' <= dim U = 2t. | OK |

Remark (not a defect): the registry row R004 still carries, in its proof
column, the round-311 sentence "the boundary case ... is open there"; its
status column records the round-312 closure. Not edited (shared file, no
gap).

### Tests

`python3 audits/scripts/audit_half_dimension_pass2.py` (seeded, 7 s):

```
A: n=6 d=6 r=1: 12 kernel elements, 36 subspaces U'' of dimension r: (a) and (b) never both; (a) only 0, (b) only 36, neither 0  [2s]
A: n=6 d=6 r=2: 18 kernel elements, 630 subspaces U'' of dimension r: (a) and (b) never both; (a) only 0, (b) only 630, neither 0  [2s]
A: n=6 d=6 r=3: 10 kernel elements, 13950 subspaces U'' of dimension r: (a) and (b) never both; (a) only 0, (b) only 13950, neither 0  [2s]
A: n=6 d=8 r=2: 4 kernel elements, 140 subspaces U'' of dimension r: (a) and (b) never both; (a) only 0, (b) only 140, neither 0  [7s]
A: n=6 d=8 r=3: 36 kernel elements, 50220 subspaces U'' of dimension r: (a) and (b) never both; (a) only 0, (b) only 50220, neither 0  [7s]
B: n=10: 12 random pencils <c1, c2> with all nonzero ranks >= 10: kernel of c -> c*c1*c2 on Lambda^2 V has dimension exactly 2 in all; so c3 c4 = c1 c2 forces <c3, c4> = <c1, c2>  [7s]
B: n=11: 6 random pencils <c1, c2> with all nonzero ranks >= 10: kernel of c -> c*c1*c2 on Lambda^2 V has dimension exactly 2 in all; so c3 c4 = c1 c2 forces <c3, c4> = <c1, c2>  [7s]
B: n=12: 4 random pencils <c1, c2> with all nonzero ranks >= 10: kernel of c -> c*c1*c2 on Lambda^2 V has dimension exactly 2 in all; so c3 c4 = c1 c2 forces <c3, c4> = <c1, c2>  [7s]
B control (ranks 4, n=8): kernel dimension 10 > 2; pairs (c3, c4) in the kernel with c3 c4 = Q and span != <c1, c2>: not enumerated
ALL CHECKS PASSED  [7s]
```

Part A is the logical core of H4 (ii) to (iv) with the rank hypothesis
removed: for every kernel element T of rank 2r and every r-dimensional
subspace U'' of its support (Lagrangian or not, 65 000 subspaces in all),
"(a) (S_x + S_x') meets U'' trivially for all good x, x'" and "(b) the good
x span V^*" never hold together. The same run checks dim S_x = 2r - dim K_x,
rank <= min(4r, 2 dim S_x) on S_x, and dim(K_x cap K_x') = 2r - dim(S_x +
S_x') on sampled pairs. Limit: at n = 6 alternative (b) always held and (a)
never did, so only one side of the dichotomy is exercised.

Part B closes the item left open by pass 1 (non-Lagrangian configuration,
r = 2): if c3 c4 = c1 c2 = Q then c3 Q = c4 Q = 0; for 22 random pencils
<c1, c2> with all nonzero ranks >= 10 (n = 10, 11, 12) the kernel of
c -> cQ on Lambda^2 V is exactly <c1, c2>, so c3 ^ c4 = c1 ^ c2. This is an
exact confirmation, on these instances, of H4 for r = 2 with U'' = <c1, c2>
non-degenerate and of R004 for t = 1. The control (ranks 4) has a kernel of
dimension 10, as derived by hand beforehand (z0 z2 Q = 0).

### Verdict

Second AI audit: no gap found (pass 2). Proof file not modified. A later
pass could: find instances where alternative (a) of Part A holds (needs
larger n); R004 for t = 2 on an instance (n >= 18) is untested.
