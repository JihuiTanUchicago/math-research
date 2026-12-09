# SPARSE-VDC in general degree: a self-contained account (Claude line; R574, R573 COUPLING-D)

Status: PENDING AUDIT as a whole document. Its two ingredients were audited in run 119 (MILESTONE_B_FILTERS Sections 395.2 and 396.1: OK, with exact checks for d = 2, 3, 4); this document writes the general-degree proof in one place for the audit requested in audits/AUDIT_SGEN_MULTIPARTITE_CLAUDE.md ('R574 in general degree: common root of every s'), with a new exact check of every inequality of the chain for D = 3, 4, 5 (experiments/s41/r1627_sparsevdc.py).

## Theorem (SPARSE-VDC)

Let P : F2^N -> F2 be a polynomial of degree at most D >= 2, p in (0, 1/2], q = 2p. Let x have independent Bernoulli(p) coordinates. Let S be a q-random subset of [N] (each coordinate independently with probability q) and, given S, let h_1, ..., h_(D-2) be independent uniform subsets of S (equivalently uniform vectors of F2^N supported in S). Let M = M_(h_1..h_(D-2)) be the alternating matrix of the quadratic part of D_(h_1) ... D_(h_(D-2)) P. Then
  |E (-1)^(P(x))|^(2^(D-2)) <= E_(S, h) 2^(-rank M[S, S]/2).
For D = 2 the right side is E_S 2^(-rank M[S,S]/2) with M the alternating matrix of P itself.

Planted version: if a set E of coordinates is forced to 1 (the planted sample is x OR 1_E), the same holds with S replaced by S' = S - E and h_i uniform subsets of S'.

## 1. Notation

- bias_mu(F) = E_mu (-1)^F for a measure mu; bias_unif on F2^S means y uniform on vectors supported in S.
- P_S(y) = P(y) for y supported in S (the restriction setting the other coordinates to 0).
- D_h F(y) = F(y + h) + F(y) over F2. If F has degree <= k then D_h F has degree <= k - 1.
- For a quadratic Q(y) = sum over i < j of a_ij y_i y_j + linear + constant on F2^S, its alternating matrix is A[i,j] = A[j,i] = a_ij (i != j), A[i,i] = 0.

## 2. Step 1: coupling (COUPLING-D, R573)

Let y be uniform on F2^N and z have independent Bernoulli(q) coordinates, independent of y. Then x = y AND z (coordinatewise) has independent Bernoulli(q/2) = Bernoulli(p) coordinates. Given z with support S, P(y AND z) = P_S(y_S), where y_S is uniform on F2^S. Hence
  bias_p(P) = E_S bias_unif(P_S)  (identity),  |bias_p(P)| <= E_S |bias_unif(P_S)|.
Planted: x OR 1_E = (y AND z) OR 1_E, and P((y AND z) OR 1_E) is P with the coordinates of E set to 1 and those outside S u E set to 0, a polynomial in y restricted to S' = S - E of degree <= D whose degree-D part consists of the degree-D monomials of P inside S'.

## 3. Step 2: Jensen

t -> |t|^(2^(D-2)) is convex, so |bias_p P|^(2^(D-2)) <= (E_S |bias_unif P_S|)^(2^(D-2)) <= E_S |bias_unif P_S|^(2^(D-2)).

## 4. Step 3: uniform van der Corput tower

For any F : F2^S -> F2 and y, h independent uniform on F2^S,
  bias_unif(F)^2 = E_y E_y1 (-1)^(F(y) + F(y1)) = E_h E_y (-1)^(D_h F(y)) = E_h bias_unif(D_h F)
(substitute y1 = y + h). Hence |bias(F)|^2 <= E_h |bias(D_h F)|. Iterating j times and using Jensen for t -> t^2 at each step,
  |bias(F)|^(2^j) <= E_(h_1..h_j) |bias(D_(h_1) ... D_(h_j) F)|.
With F = P_S and j = D - 2, Q = D_(h_1) ... D_(h_(D-2)) P_S has degree <= 2 on F2^S.

## 5. Step 4: bias of a quadratic

For a quadratic Q on F2^S with alternating matrix A, |bias_unif(Q)| is either 0 or exactly 2^(-rank A/2) (standard: after a symplectic change of basis Q is a sum of rank A/2 products y_1 y_2 plus an affine function; each product has bias 1/2 in absolute value and an affine function on the remaining coordinates has bias 0 or 1 in absolute value). Hence |bias(Q)| <= 2^(-rank A/2).

## 6. Step 5: the matrix A is M[S, S]

The quadratic part of D_(h_1) ... D_(h_(D-2)) P_S depends only on the degree-D part of P_S (lower-degree monomials lose all quadratic terms after D - 2 derivatives) and, since all h_i are supported in S, coincides with the restriction to S x S of the alternating matrix M of the quadratic part of D_(h_1) ... D_(h_(D-2)) P: a monomial of P with a variable outside S is killed in P_S, and in M it contributes only entries with a row or column outside S, or terms that contain an h-coordinate outside S, which vanishes. So A = M[S, S].

## 7. Assembly

Steps 1-5 give |bias_p P|^(2^(D-2)) <= E_S |bias_unif P_S|^(2^(D-2)) <= E_S E_h |bias(Q)| <= E_(S, h) 2^(-rank M[S,S]/2). For the planted version replace P_S by the planted restriction on S'. QED.

## 8. How the clique proofs use it

In S4/S5/S6_CHAIN and SGEN_MULTIPARTITE the polynomial is the s-clique parity after conditioning on the non-free edges (edges inside parts; in the planted case also the edges at K), of degree <= D in the free variables, D = C(s,2) (multipartite) or floor(s/2) ceil(s/2) (bipartite). Only its degree-D part enters M, and D_(h_1) ... D_(h_(D-2)) has quadratic part given by DET-FORM (R633). The proofs then bound E 2^(-rank F/2) <= (E 2^(-rank F))^(1/2) for a submatrix F of M[S, S] (rank M[S,S] >= rank F, Cauchy-Schwarz).

## 9. Exact check (experiments/s41/r1627_sparsevdc.py)

Random polynomials of degree <= D with at least one degree-D monomial, D = 3 (N = 6, 12 polynomials), D = 4 (N = 6, 8), D = 5 (N = 5, 6), each at p = 1/2, 1/4, 1/8: 78 cases, full enumeration over x, S, (h_1, ..., h_(D-2)) and y. Checked: (a) the coupling identity bias_p P = E_S bias_unif P_S (78 cases, error < 1e-12); (b) each of the three inequalities of Section 7 separately (0 violations); (c) |bias(Q)| in {0, 2^(-rank/2)} for every derivative Q (0 failures). The ratio of the two ends of the chain is at most 0.9465 (mean 0.19).

## Dependencies

None beyond elementary facts: the coupling y AND z, Jensen, the identity bias(F)^2 = E_h bias(D_h F), and the classification of quadratic forms over F2.


## Auditor revision (second AI audit, run 132, 2026-12-09)

Scope: the whole file (60 lines) at commit 61ce4d6. Verdict: second AI audit: no gap found (every step rederived; Theorem checked exactly, null and planted, for D = 2, 3, 4, N = 5, p = 1/2, 1/4, 1/10: audits/scripts/audit_sparse_vdc.py, 171 cases, 0 violations). One MINOR addition to Section 8, which the clique proofs use silently: the Theorem is applied to the conditional polynomial P_omega for each value omega of the conditioned (non-free) edges, and bias(P) = E_omega bias(P_omega), so by Jensen for t -> |t|^(2^(D-2)) once more, |bias P|^(2^(D-2)) <= E_omega E_(S,h) 2^(-rank M_omega[S,S]/2); in the multipartite route the degree-D part, hence M, does not depend on omega (only transversal cliques have D free edges). In Step 5 the shortest justification is the identity D_h (P_S) = (D_h P)_S for h supported in S, after which A = M[S,S] is the restriction of a polynomial of degree <= 2 to the coordinates of S.
