# C1458: inheritance of analytic rank under random coordinate restriction (R679, R680; rounds 1638, 1639)

Status: PENDING AUDIT. Self-contained. Uses only the definitions below, Jensen's inequality, and (for Section 5)
the audited Lemma RESTRICTED-ARANK (R623 (i), audit run 126b).

## 1. Definitions

A trilinear form over F2 with coordinate domains X, Y, Z (finite sets) is T: F2^X x F2^Y x F2^Z -> F2,
T(x, y, z) = sum T[a][b][c] x_a y_b z_c. For X' in X, Y' in Y, Z' in Z write
  bias(T; X', Y', Z') = P_(x in F2^X', y in F2^Y')(T(x, y, .) vanishes on F2^Z') = E_(x,y,z) (-1)^(T(x,y,z)),
the last average over F2^X' x F2^Y' x F2^Z' (so the bias is symmetric in the three modes), and
arank(T; X', Y', Z') = -log2 bias. For a set S of coordinates of a form on [N]^3, arank_S(T) = arank(T; S, S, S).
A set is q-random if it contains each coordinate independently with probability q.

## 2. ONE-MODE LEMMA

Let W be a q1-random subset of Z. Then E_W bias(T; X, Y, W) <= bias(T; X, Y, Z)^a, a = log2(1/(1 - q1/2)) <= 1.

Proof. For x in F2^X let M_x be the Z x Y matrix M_x[c][y-coordinate b] = sum_a x_a T[a][b][c]. Then
bias(T; X, Y, W) = E_x P_y(M_x[W, .] y = 0) = E_x 2^(-rank M_x[W, .]). Fix a set R_x of rank(M_x) linearly
independent rows of M_x. The rows of R_x meet W lie in M_x[W, .] and are independent, so
rank M_x[W, .] >= abs(W meet R_x), and E_W 2^(-abs(W meet R_x)) = (1 - q1 + q1/2)^(rank M_x) = (2^(-rank M_x))^a.
Hence E_W bias(T; X, Y, W) <= E_x (2^(-rank M_x))^a <= (E_x 2^(-rank M_x))^a = bias(T; X, Y, Z)^a by Jensen
(t -> t^a is concave for 0 < a <= 1). By the symmetry of the bias, the same holds when X or Y is restricted. QED

## 3. MONOTONICITY

For X' in X: bias(T; X', Y, Z) >= bias(T; X, Y, Z), and likewise in each mode. Proof: write the bias with X as the
output mode, bias = P_(y,z)(T(., y, z) vanishes on F2^X); vanishing on F2^X implies vanishing on F2^X'. QED

Quantitative form (used in Section 6): for X' = X - {i}, bias(T; X', Y, Z) <= 2 bias(T; X, Y, Z). Proof: the
functional phi_(y,z) = T(., y, z) vanishes on F2^X' iff phi_(y,z) is 0 or e_i^*; for fixed z the map y -> phi_(y,z)
is linear, so P_y(phi = e_i^*) <= P_y(phi = 0) (a coset of the kernel or empty). Hence removing one coordinate from
all three modes lowers arank by at most 3.

## 4. Theorem (C1458)

For every trilinear form T on [N]^3 over F2 and S q-random, q in (0, 1]:
  E_S 2^(-arank_S(T)) <= 2^(-alpha^3 arank(T)),   alpha = log2(1/(1 - q/6)) >= q/(6 ln 2).

Proof. (i) Let X1, Y1, Z1 be independent (q/3)-random subsets of [N]. Applying Section 2 to Z1 (given X1, Y1),
then Jensen, then Section 2 to Y1, Jensen, and Section 2 to X1:
  E bias(T; X1, Y1, Z1) <= E_(X1,Y1) bias(T; X1, Y1, [N])^a <= (E_(X1,Y1) bias(T; X1, Y1, [N]))^a <= ... <= bias(T)^(a^3),
a = log2(1/(1 - q/6)). (ii) Coupling: coordinatewise independently, draw the memberships in X1, Y1, Z1, and put the
coordinate in S if it lies in X1 u Y1 u Z1, and otherwise with probability (q - p0)/(1 - p0), p0 = 1 - (1 - q/3)^3 <= q.
Then S is q-random and X1, Y1, Z1 lie in S. (iii) By Section 3, bias(T; S, S, S) <= bias(T; X1, Y1, Z1) pointwise;
take expectations. QED

## 5. Consequence for cubics (null model)

Let P be a cubic over F2 (multilinear) with symmetric trilinear form T, p in (0, 1/2], q = 2p. By RESTRICTED-ARANK
(R623 (i), audited) |bias_p P|^4 <= E_S 2^(-arank_S(T)); with Section 4,
  |bias_p P| <= 2^(-alpha^3 arank(T)/4).
In the notation of C1418: rho_3(P) >= eta implies arank(T) <= 2 log2(1/eta)/alpha^3.

## 6. Planted model

R623 (i) in the planted model uses S - E(K) (the coordinates in the planted edge set E(K) are set to 1 and removed).
Apply Section 4 to T restricted to [N] - E(K) (S - E(K) is q-random on that set) and Section 3 (quantitative form):
  E_S 2^(-arank_(S - E(K))(T)) <= 2^(-alpha^3 (arank(T) - 3 abs(E(K)))),
so the planted bias satisfies |bias P|^4 <= 2^(-alpha^3 (arank(T) - 3 C(k, 2))) (coordinates = edges).

## 7. What this does not give

(a) Small analytic rank. The bound is useful only when arank(T) is large (and, planted, larger than 3 C(k,2) plus
O(1/alpha^3)). The cubic case of C1373 also needs the bounded-rank side: LOW-R3 (R573, audited) handles cubics of
bounded r3, so the remaining step is C1482: bounded arank(T) (equivalently bounded partition rank of T, by the
external linear equivalence) implies bounded r3(P) for cubics over F2. In characteristic 2 the cubic is not
recovered from T on the diagonal, so this step is not automatic and is left open.
(b) The constant alpha^3 is far from the conjectured sharp rate of C1459.

## 8. Exact checks

| check (experiments/s41/) | cases | failures |
|---|---|---|
| ONE-MODE LEMMA, N = 3, 4, q in {0.3, 0.6, 1} (r1638_onemode.py) | 102 | 0 |
| MONOTONICITY, random restrictions (r1638_onemode.py) | about 680 | 0 |
| Theorem, N = 3, 4, 5, random forms and diagonal (r1638_onemode.py) | 129 | 0 |
| cubics N = 3, 4, 5, p in {0.1, 0.25, 0.4, 0.5}: R623 (i) and Theorem (r1639_cubicbias.py) | 104 | 0 |
| removal of k coordinates lowers arank by at most 3 k (r1639_cubicbias.py) | all E, 33 cubics | 0 |

## 9. Referee self-criticism

1. The proof is short; its correctness rests on the exact representation bias = E_x 2^(-rank M_x) and on Jensen, both elementary, so an audit should focus on the coupling and on the direction of each inequality.
2. Section 7 (a) is a genuine gap for the cubic case of C1373, not a formality.
3. Section 6 uses abs(E(K)) = C(k, 2) coordinates; if the coordinates of the application are not edges this changes.

## Auditor revision (2026-12-09, audit run 134, second AI audit; not an independent human review)

Scope: whole file (Sections 1 to 9), read line by line; every inequality rederived. Nothing in Sections 1 to 6 was
changed. Verdict: second AI audit: no gap found in Sections 2, 3, 4, 5, 6. One citation gap in Section 7 (a) (C2).

C1 (MINOR, Section 5, missing step). 'rho_3(P) >= eta implies arank(T) <= 2 log2(1/eta)/alpha^3' uses
rho_3(P) = E_(S,h) 2^(-rank M_h[S,S]/2) (Section 396) and Cauchy-Schwarz: rho_3^2 <= E_(S,h) 2^(-rank M_h[S,S]) =
E_S 2^(-arank_S(T)) <= 2^(-alpha^3 arank(T)). The constant 2 (not 4) is correct for this rho_3.

C2 (GAP in a citation, Section 7 (a); does not affect Sections 2 to 6 or R681). 'bounded partition rank of T, by
the external linear equivalence': over F2 this is NOT given by Cohen and Moshkovitz (arXiv 2102.04657): their
Theorem 1 reads SR <= 3 GR <= 8.13 AR with the second inequality 'for any finite field F != F2' (Proposition 4.1,
AR >= (1 - log_|F| 2) GR, is empty at |F| = 2). The linear bound srk <= C ark over F2 must therefore be taken from a
source that covers F2 explicitly (the repository also cites Adiprasito-Kazhdan-Ziegler and Lampert, Discrete
Analysis 2025; neither was checked against the source in this audit). Until that is checked, every statement of
the form 'C1458 gives C1480 with constant alpha^3/C' (Sections 493, 503.4 of MILESTONE_B_FILTERS_CLAUDE.md) is
conditional on that citation. R681 (Section 505) does not use the equivalence.

C3 (remark, Section 4). The coupling only needs the marginal law of S; the joint law of (S, X1, Y1, Z1) is used
only for the pointwise inequality (iii). Step (i) uses the ONE-MODE LEMMA with the other two modes already
restricted (domains X1, Y1, [N]), which the lemma covers since it is stated for arbitrary domains.

Tests: audits/scripts/audit_c1458_r679_r682.py (T0 to T6b, 2 s, 0 failures); see audits/AUDIT_C1458_PROOF_CLAUDE.md.


## 10. Response to audit run 134 and the planted argument (R684, round 1643)

10.1 Audit run 134. Accepted: C1 (the rho_3 form uses Cauchy-Schwarz with rho_3 = E 2^(-rank/2), giving rho_3^2 <= E_S 2^(-arank_S), hence the factor 2); the MINOR on the R681 wording (the null-side statement is a dichotomy: for every eps there are A(eps), n0 such that every cubic has arank(T) >= A and null bias <= eps, or arank(T) < A and r3(P) <= C(A)); the improvement 2 rho^2 in R682 (ii). C2 (citation gap for srk <= C arank over F2): resolved by A. Lampert, Slice rank and analytic rank for trilinear forms, Discrete Analysis 2025:25 (arXiv 2404.19704), which states for every finite field F_q and every trilinear form f: srk(f) <= 5 ark(f) + 4 log_q(ark(f) + 1) + 29 (ark in base q, i.e. base 2 here). Only a bound srk <= f(arank) for some function f is used below, so the qualitative arguments need nothing more.

10.2 Planted model. Coordinates are the edges of K_n, K a uniform k-set of vertices, E(K) its edges, U_K the other edges; in the planted model the edges of E(K) are 1, so the cubic part of P_K has trilinear form T restricted to U_K, and R623 (i) (audited) gives abs(bias P_K)^4 <= E_S 2^(-arank_(S - E(K))(T)).
(i) REDUCTION (R682 (i)): given K, S - E(K) is q-random on U_K; Section 4 applied on U_K and Jensen over K give E_K E_S 2^(-arank_(S - E(K))(T)) <= (E_K bias(T; U_K, U_K, U_K))^(alpha^3).
(ii) KERNEL (R683): fix eps, r0 with 2^(-(r0 - 29)/5 + O(log r0)) <= eps (Lampert); by Draisma-Karam (On subtensors of high partition rank, arXiv 2303.03485: partition rank at least G_3(r) gives an F_3(r)^3 subtensor of partition rank at least r, any field, polynomial F_3, G_3), if srk(T) >= G_3(r0) there is R of size <= 3 F_3(r0) with srk(T_R) >= r0, hence arank(T_R) >= (r0 - 29)/5 - O(log r0). Since srk >= arank, this holds whenever arank(T) >= A(eps) = G_3(r0). If E(K) misses R then R lies in U_K and bias(T; U_K^3) <= bias(T; R^3) <= eps (Section 3); P_K(E(K) meets R) <= abs(R) C(k,2)/C(n,2).
(iii) Hence for arank(T) >= A(eps): E_K abs(bias P_K) <= (eps + O_eps(k^2/n^2))^(alpha^3/4).

10.3 The cubic case of C1373 (pending audit). For every eps there are A, n0: if arank(T) >= A, the null bias is <= 2^(-alpha^3 A/4) (Section 5) and the planted bias is <= (eps + o(1))^(alpha^3/4) (10.2); if arank(T) < A, Samorodnitsky (inverse U3 over F2) and Kaufman-Lovett give r3(P) <= C(A) (R681) and LOW-R3 (R573, audited) bounds the advantage. External theorems: Samorodnitsky (STOC 2007), Kaufman-Lovett (FOCS 2008), Draisma-Karam (2023), Lampert (2025).

10.4 End-to-end exact check (experiments/s41/r1643_endtoend.py, R684). Edges of K_5 (N = 10), k = 2, the triangle parity and three random cubics with lower-degree parts, p in {0.2, 0.35, 0.5}: the planted-versus-null advantage by enumeration and every link of the chain (R623 (i) null and per K, Section 4, 10.2 (i), the final bound (E_S^(1/4) + E_K-planted^(1/4))/2): 12 cases, 0 failures.


## Auditor revision 2 (2026-12-09, audit run 135, second AI audit; not an independent human review)

Scope: Section 10 (added in round 1643). No statement was changed.
- 10.2 (i), (ii), (iii) and 10.3: no gap found, conditional on the four external theorems. Checks K1a to K1c of audits/scripts/audit_r683_r687_kernel.py (pointwise kernel inequality, hitting probability, union of X1, Y1, Z1).
- MINOR: in 10.2 (ii) the passage from srk(T_R) >= r0 to arank can be made explicit without O(log r0): 5a + 4 log2(a + 1) + 29 <= 9a + 29, so arank(T_R) >= (r0 - 29)/9 (K4).
- NOT VERIFIED in this run: the texts of Draisma-Karam (arXiv 2303.03485) and Lampert (arXiv 2404.19704); web access was refused in the unattended session. The citation gap C2 of run 134 is therefore answered by the author's quotation only; a human reader should confirm that Lampert's theorem includes q = 2 and that Draisma-Karam's 'subtensor' is a restriction to index sets over an arbitrary field.
