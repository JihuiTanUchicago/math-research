# Audit of proofs/CLIQUE_LATENT_STATE_TENSOR_BARRIERS_CHATGPT.md

## Pass 1 (2026-12-14, run 226, second AI audit)
Audited file: blob f4e2e0f933, repository HEAD 61c525d. Scope: Sections 1 to 3 completely, read line by line, every step rederived; Section 4 (programme) and the literature paragraph not audited. In Section 2 the sentence on the 'previous telescoping witness' (integrals in [-1, l e_s]) is a quotation of round 6 and was not rechecked here (row 26c-34l). Upstream results used as audited: LP dual of round 3 (row 26c-34g; constraints -1 <= <mu, g> <= 0 for g in M_s), nested-cut converse (rows 26c-34c, 26c-34f), hard pair of round 5 (row 26c-34k). No external source is needed for the statements of this note.

Findings by section:
- Section 1, fiber identity: OK. On r = a: if B_i = 1 the other cuts sum to a - 1 < a, if B_i = 0 they sum to a; valid at a = 0 and a = l. H_a = h(A_i AND [sum_{j != i} B_j >= a]) is monotone and equals F on the fiber.
- Section 1, identity and bound: OK. At a point of rank a0: D_a = 1 for a < a0, D_a0 = H_a0 = F, D_a = 0 for a > a0, so sum D_a = a0 + F and sum_{a>=1} C_a = a0. All D_a, C_a are monotone of size O(l v + l^2 log^2 l + u) (one sorting network per i gives every threshold); identically zero components are dropped. Hence F is a difference of sums of members of M_s with negative mass at most l, and <mu, F> <= l for every feasible mu. Only weak LP duality is used. The count ceil(log2(l+1)) of NOT gates is the nested-cut converse for the chain C_1 >= ... >= C_l.
- Section 1, applications: OK. If mu is supported where f = F then <mu, f> = <mu, F>; in general <mu, f - F> <= |mu|(E); for mu = sum c_j D_j, <mu, f - F> <= eta sum |c_j|.
- Section 1, general h: OK. With the 2l monotone functions A_i, B_i and rank sum (A_i + B_i), both NOT A_i and NOT B_i are thresholds of the other cuts on a fiber, so z_i and NOT z_i are monotone there and h is evaluated in double rail (size 2u); the rank has 2l + 1 values, hence the bound 2l (T2).
- Section 2, labels: OK. Positive (0 < weight <= b_i): A = 1, B = 0; negative (weight 0 or > b_i): z = 0; empty: z = 0. On the support X the global OR of the local clique predicates equals OR(z_i), so Section 1 applies with h = OR.
- Section 2, parameters of round 5: OK. p = R^(-2/(alpha-1)) is the edge probability (close to 1). log2(R^k p^binom(k,2)) = -k log2 R ((k-1)/(alpha-1) - 1) = -Omega(L^(2+eta) log L); Pr[weight <= binom(k,2)] <= binom(N, K2)(1-p)^(N-K2) with N = binom(R,2), K2 = binom(k,2) = o(N), which is exp(-Omega(R^2)) (in fact exp(-Omega(R^2 log(alpha/log R)))). Conditioning on an event of probability 1 - delta moves every expectation of a Boolean test by at most delta.
- Section 3, formula (1): OK. The top coefficient of [sum g_i >= j] is sum_{k>=j} (-1)^(d-k) binom(d,k) = (-1)^(d-j) binom(d-1, j-1); lower monomials integrate to zero; the full monomial integrates to prod(-a_i). MINOR 1: the factorisation needs g_i to depend on the variables of block i only (not stated); (1) then holds for real a_i of any sign.
- Section 3, label formula and C_d: OK. <nu, F> = sum_z (-1)^(d-|z|) h(z); after symmetrisation the profile w_k is nondecreasing in [0,1], w = w_0 + sum_j (w_j - w_(j-1)) [k >= j], the constant integrates to 0 (d >= 1) and each threshold contributes at most binom(d-1, j-1) <= C_d. Exhaustively, the maximum over all monotone h is exactly C_d for d <= 5 (T4).
- Section 3, violation and correction: OK. The two maxima over j of each parity are within a factor 2 of C_d (d - 1 odd: two equal central coefficients; d - 1 = 2e: ratio e/(e+1) >= 1/2). So for either sign some G_j has <sigma nu, G_j> >= (C_d/2) prod a_i >= (lambda/2) prod a_i, and some G_j' has value <= -(C_d/2) prod a_i. Each g_i is nonconstant (a_i > 0), so G_j(1^n) = 1, G_j(0^n) = 0 and the correction shifts every G_j by -gamma; Z >= gamma + (C_d/2) prod a_i; the objective (lambda - gamma)/Z <= 2/prod a_i. Homogeneous in the scalar.
- The note claims no new lower bound and limits its conclusions to the three-state alphabet and to the extremal correction; these limits are stated correctly.

MINOR list: 1. g_i must be a function of block i alone. 2. Section 1 uses weak duality only (s >= n of round 3 is not needed), and the size bound should be read per component D_a, C_a.

Tests: python3 audits/scripts/audit_latent_state_tensor_pass1.py (0.8 s). Output:
T1 Section 1: fiber identity, monotone H_a, D_a and F = sum D_a - sum C_a on 300 random overlapping systems (n = 6, l <= 4), endpoints a = 0, l and degenerate cuts included
T2 Section 1, general h: the same identity with rank sum (A_i + B_i), both polarities, at most 2l cuts: OK
T3 Section 2: label identity on the three states; (log2 L, log2 Pr[k-clique] / L, log2 Pr[low weight] / R^2) = [(6, -1427.7, -1.11), (8, -9376.2, -1.95), (12, -311244.6, -3.83), (16, -8865559.7, -5.82), (20, -234651648.1, -7.86)]
T4 Section 3: formula (1) and the label formula exact on 120 random product measures (d <= 4); |<nu,F>| <= C_d with equality attained over all monotone h: (d, #monotone, C_d) = [(1, 3, 1), (2, 6, 1), (3, 20, 2), (4, 168, 3), (5, 7581, 6)]; parity claim for 2 <= d < 400; corrected objective <= 2/prod a_i
all tests passed
Caveats: T3 evaluates the two union bounds in floating point logarithms at eta = 0.1 only. No LP was solved; the bound <mu, F> <= l is weak duality applied to the verified identity.

Verdict: second AI audit: no gap found (Sections 1 to 3). Two MINOR, recorded in the auditor revision of the proof file.
