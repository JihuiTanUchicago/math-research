# The fixed-degree low-degree barrier for planted clique over F2 (consolidated, round 1695)

Status: PENDING AUDIT as a whole. Each step lists its registered source and audit status (from audits/STATUS.md, runs up to 141). This file assembles MILESTONE_B_FILTERS_CLAUDE.md Sections 553 to 555 and the auditor extension of audit run 141; it introduces no new mathematics except the order of presentation.

## 1. Setting

- Edge variables x in F2^U, U = E(K_n), N = C(n, 2).
- Null: every edge independently present with probability p, 0 < p <= 1/2.
- Planted: a uniform k-set K of vertices; the edges inside K are set to 1, all other edges independent with probability p. Here k = n^delta with 0 < delta < 1/2 fixed.
- For a bounded G: F2^U -> complex numbers, Adv(G) = abs(E_planted G - E_null G).
- A non-classical polynomial of degree <= D over F2 is a map P: F2^U -> T = R/Z with all (D+1)-fold additive derivatives zero; it takes values in a coset of 2^(-D) Z.
- s_D(n) = sup over non-classical P of degree <= D of Adv(e(P)), e(t) = exp(2 pi i t).
- T_P(h_1, ..., h_D) = 2 D_(h_1) ... D_(h_D) P in F2 (added round 1701 after audit run 142): symmetric, D-linear, independent of the base point, and for non-classical P not necessarily alternating. The D-fold multiplicative derivative of e(P) is (-1)^(T_P(h)), so L3 holds for every non-classical P of degree <= D.

## 2. Theorem

For every fixed D >= 1, s_D(n) -> 0 as n -> infinity. Consequently every function Gamma o P with abs(Gamma) <= 1 and P of degree <= D has planted advantage o(1), uniformly in P.

## 3. Cited external theorems (stated as recorded; none re-proved here)

E1 (Tao-Ziegler, The inverse conjecture for the Gowers norm over finite fields in low characteristic, arXiv 1101.1469, Theorem 1.20, as recorded by audit run 140): GIP(s) is true for all choices of F and s: a polynomial Q of degree <= s + 1 with ||e(Q)||_(U^(s+1)) >= delta is a function of K(delta, s, F) polynomials of degree <= s with values in T. (AI reading of an extract; the extract prints the range of Q differently; human confirmation on the published text pending.)

E2 (Milicevic, GAFA 2019; Moshkovitz-Zhu, arXiv 2211.05780, as cited in R687): partition rank is bounded by a function of analytic rank, prank <= f(arank), over every finite field.

E3 (Draisma-Karam 2023, as cited in R687): partition rank at least G_D(r) gives an F_D(r)^D subtensor of partition rank at least r, over any field.

E4 (Lampert, Discrete Analysis 2025:25, as cited in R684, used only in the degree-3 integration route R698): srk(f) <= 5 ark(f) + 4 log_q(ark(f) + 1) + 29 over every finite field F_q.

E5 (Kazhdan-Ziegler; Lovett, The analytic rank of tensors and its applications, Discrete Analysis 2019:7; added round 1701 after audit run 142): bias(T) >= q^(-prank(T)) for every multilinear form T over F_q, that is arank(T) <= prank(T); and analytic rank does not increase under restriction to a subspace (same paper). The first part is used once, in Step 2; the monotonicity is used in L2 (R687).

## 4. Internal lemmas used

| Label | Statement (short) | Source | Audit status |
|---|---|---|---|
| L1 | abs(E e(P))^(2^(D-1)) <= E_S 2^(-arank_S(T)) <= 2^(-a^D arank(T)) (null large rank) | R686 (SPARSE-VDC, R685) | no gap found (run 135); non-classical extension written by the auditor (run 141) |
| L2 | planted large rank: E_K abs(E_planted e(P)) small when prank(T_P) >= G_D(r); order (audit run 142): E3 gives I_1, ..., I_D of size F_D(r), restrict to I = union of the I_j (at most D F_D(r) edges, avoided by E(K) with probability >= 1 - D F_D(r) C(k,2)/C(n,2)), then E2, then monotonicity of arank (E5) to add back the coordinates outside E(K) | R687 with E2, E3, E5 | no gap found (run 135), external theorems not opened; non-classical extension (run 141) |
| L3 | ||e(P)||_(U^D)^(2^D) = bias(T_P) for degree-D phases | R721 (i) (D = 4), R727 (D = 2, 3) | R721 (i) no gap found (run 140); R727 audited run 141 with minor points |
| L4 | Fourier over a finite factor: a function of K polynomials with values in cosets of 2^(-s) Z is a combination of at most 2^(sK) phases of the same degree with coefficients of modulus <= 1 | Section 553 Step 4 (r1686_factor.py) | no gap found (audit run 142) |
| L5 | base: s_1(n) <= 2 (C(k,2) + m) C(k,2)/C(n,2) + 2 (1-2p)^m = n^(-(2 - 4 delta) + o(1)) | R728 (i) | audited run 141 (minor point on the choice of m) |

## 5. Proof

Induction on D; the case D = 1 is L5 (a degree <= 1 non-classical polynomial over F2 is c + l/2 with l classical linear, and Adv(e(c + l/2)) = abs(Delta(supp l))).

Let D >= 2 and eps > 0. All choices below depend only on (D, eps, p, delta), never on P.

Step 0. P takes values in alpha + 2^(-D) Z, so any Gamma o P is a combination of at most 2^D phases e(c (P - alpha)), each of degree <= D, coefficients of modulus <= 1. It suffices to show Adv(e(P)) <= eps 2^(-D).

Step 1 (r_D). By L1 and L2 choose r_D and the threshold G = G_D(r_D) such that prank(T_P) >= G implies abs(E_null e(P)) <= eps 2^(-D-2) and E_K abs(E_planted e(P)) <= eps 2^(-D-2) for all n >= n1.

Step 2. If prank(T_P) < G then arank(T_P) <= prank(T_P) < G (E5), so by L3 ||e(P)||_(U^D) > delta0 := 2^(-G/2^D).

Step 3 (K_D). By E1 with s = D - 1, P is a function of K_D = K(delta0, D - 1, F2) polynomials of degree <= D - 1 with values in T, hence (as polynomials over F2) in cosets of 2^(-(D-1)) Z.

Step 4. By L4, e(P) is a combination of at most 2^((D-1) K_D) phases e(R) with deg R <= D - 1 and coefficients of modulus <= 1, so Adv(e(P)) <= 2^((D-1) K_D) s_(D-1)(n).

Step 5 (n_D). By the induction hypothesis choose n_D >= n1 with 2^((D-1) K_D) s_(D-1)(n) <= eps 2^(-D-2) for n >= n_D.

In both cases Adv(e(P)) <= eps 2^(-D-1) for n >= n_D, and Step 0 gives the theorem. The decomposition of Step 3 holds pointwise on the whole cube, so it is valid under both distributions; only Step 1 uses restrictions to U_K.

## 6. Exact checks

| Check | Script | Result |
|---|---|---|
| base formula and bound, n = 5 (brute force), n = 7 | r1688_base.py | 0 mismatches, 0 violations |
| base formula and bound, n = 6, k = 3, all S with abs(S) <= 2, p in {1/4, 1/2} | r1695_base6.py | 120 sets each, 0 mismatches, 0 violations, max abs(Delta) = 3/10 (p = 1/4), 1/5 (p = 1/2) |
| L3 for D = 2, 3, 4 | r1687_u3.py, r1680_u4.py | differences 0 |
| L4 | r1686_factor.py | error 3.0e-15 |

## 7. What this does not give

The constants K_D in E1 are not explicit, and the induction compounds the loss 2^((D-1) K_D) over D levels (R729, R730, F366), so the argument gives no degree growing with n; C1373 at degree n^(c delta) remains open.


## Auditor revision (audit run 142, 2026-12-09)

Second AI audit of this file as an assembly (Steps 0 to 5 and the interfaces with L1 to L5): no gap found. The theorem stays conditional on E1, E2, E3 and on E5 below, none of which was opened by the auditor. Nothing above was changed; the following points are additions.

1. MINOR (missing citation). Step 2 uses arank(T) <= prank(T). This is not among E1 to E4 and is not proved in the repository. Add: E5 (Kazhdan-Ziegler; Lovett, The analytic rank of tensors and its applications, Discrete Analysis 2019:7): bias(T) >= q^(-prank(T)) for every multilinear form T over F_q. It is used exactly once (Step 2).
2. MINOR (definition). T_P is never defined in this file: T_P(h_1, ..., h_D) = 2 D_(h_1) ... D_(h_D) P in F2, which is symmetric, D-linear, independent of the base point and, for non-classical P, not necessarily alternating (auditor note of run 141). L3 in this generality: the D-fold multiplicative derivative of e(P) is (-1)^(T_P(h)), so the norm identity holds for every non-classical P of degree <= D (checked from value tables, D = 2, 3, 4, part F of the script below).
3. MINOR (Step 1, order of the argument in L2). E3 gives index sets I_1, ..., I_D of size F_D(r); the restriction used must be to the coordinate set I = union of the I_j (at most D F_D(r) edges), which K avoids with probability >= 1 - D F_D(r) C(k,2)/C(n,2); then prank(T restricted to I) >= r, E2 gives arank >= f^(-1)(r), and arank does not decrease when further coordinates outside E(K) are added back (restriction to a subspace does not increase analytic rank; Lovett, same paper). This monotonicity is a second use of E5's source and should be cited where R687 uses it.
4. L4 was marked 'pending'. It is a finite Fourier expansion on (Z/2^s)^K: H(R_1, ..., R_K) = sum over c of hat H(c) e(sum c_i (R_i - alpha_i)), abs(hat H(c)) <= max abs(H) <= 1, and every sum c_i R_i has degree <= s. Second AI audit: no gap found (also Step 0, the case K = 1). Numerical check, part F.
5. Step 0 to Step 5 arithmetic: both cases give Adv(e(P)) <= eps 2^(-D-1), hence Adv(Gamma o P) <= eps/2. The order of choices (eps, then r_D and G, then delta0, then K_D, then n_D) is correct and none depends on P or on n. The base D = 1 is c + l/2 (Tao-Ziegler normal form: terms c abs(x^i)/2^(j+1) with abs(i) + j <= D), and the coset 2^(-D) Z follows from the same normal form.
6. What a human must still confirm on the published texts: E1 (i) GIP(s) allows a T-valued polynomial Q of degree <= s + 1, (ii) K depends only on (delta, s, F), (iii) 'function of' is pointwise on the whole space (the last sentence of Section 5 depends on it); E2, E3 as quoted in R687; E5.

Script: audits/scripts/audit_r1691_r1697_single_step.py (part F). Details: audits/AUDIT_FIXED_DEGREE_PLANTED_CLAUDE.md.
