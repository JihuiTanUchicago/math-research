# Audit of proofs/CHARP_TERM_RANK_CLAUDE.md (R229, R230)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 50

- Audited blob: d7b8f9ef95 (last commit touching the file: a372a35; HEAD 8c3186a). The proof file was not
  changed by this audit.
- Scope: the whole file (64 lines) read line by line. Lemma 2.1 of the term-rank paper (Cauchy-Binet in the
  signed factors) is taken from the earlier audit audits/AUDIT_term_rank_char2.md. Not read: the two REVIEW
  files, Theorem thm:charp and Proposition prop:groupalg of papers/term_rank_char2.tex (added after the audit of
  that paper: to be compared in a later pass), Glynn 1998.
- Scripts: audits/scripts/audit_r228_r229_r230_r235.py (modes nphi, r229, r229b, r230) and
  audits/scripts/audit_subrank_full_third.c.
- Verdict: second AI audit: no gap found (R229, R230).

### R229

1. Expansion in factor 1: S = (A x I ... x I)X gives Det(S) = sum over all maps phi: [q] -> [n_1] of
   prod_i A[i, phi(i)] N(phi). OK (multilinearity in the rows i).
2. G_phi = permutations g of [q] with phi g = phi, acting by sigma_k -> sigma_k g for all k >= 2
   simultaneously. The product over i is reindexed by i' = g(i) and phi(g^-1 i') = phi(i'): unchanged. The sign
   changes by sgn(g)^{d-1} = 1 for odd d. The action is free. So N(phi) = |G_phi| * (sum over orbit
   representatives) over Z, hence in every ring; |G_phi| = prod m_j! vanishes in F iff some m_j >= p. OK.
3. Assembly (order made explicit by the review paragraph): Y = (I x A_2 x ... x A_d)T, then factor 1;
   N^Y(phi) = Det(Y_phi) with Y_phi = (I x A_2 ...)T_phi, and Lemma 2.1 gives
   Det(Y_phi) = sum_J prod_k det A_k[:, J_k] Det(T_phi[:, J_2, ..., J_d]). From Det(<q>) = 1 some
   Det(T_phi[:, J]) != 0 with all fibres of phi smaller than p, so some term is nonzero: the q cells
   (phi(i), J_2[sigma_2(i)], ..., J_d[sigma_d(i)]) lie in the support, are pairwise distinct in each coordinate
   2..d (the sigma_k are bijections onto J_k), and each first coordinate occurs at most p - 1 times. This is the
   definition of nu^{(p)}_1 >= q. OK.
4. Border version: Det is homogeneous of degree q; the N_J(phi) lie in F. OK.
5. p = 2: multiplicity 1 in coordinate f, so all coordinates are distinct: R226. Even d: nu <= nu^{(p)}_f
   (multiplicity 1 <= p - 1) and R227. OK.
6. Sharpness example E_3 over F_3: support {000, 011, 101, 110}; any two cells agree in exactly one coordinate,
   so nu = 1; 000 and 110 are distinct in coordinates 1, 2 with the third value used twice, so nu^{(3)}_3 = 2
   (same for f = 1, 2 by symmetry); Q = 2 since F_3[Z/2] = F_3 x F_3. OK.

### R230

1. Q(T_m) = m: checked by multiplying out the character maps (below). OK.
2. nu^{(p)}_3 = m: the m cells (a, sigma(a), a + sigma(a)); multiplicities are at most m <= p - 1. By the
   symmetry of the support {a + b - c = 0} the same holds for f = 1, 2. OK.
3. nu <= m - 1: a transversal would give sum_a (a + sigma(a)) = m(m - 1) = 0 mod m, while the sum of all
   elements of Z/m is m/2 mod m for even m. OK. nu = m - 1 confirmed for the listed cases (below).
4. "For p = 2 no even m divides p - 1": OK.

### Tests

    python3 audits/scripts/audit_r228_r229_r230_r235.py nphi
    d = 3, q = 2: 12 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 10
    d = 3, q = 3: 126 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 126
    d = 3, q = 4: 1392 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 1388
    d = 4, q = 2: 12 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 0
    d = 4, q = 3: 126 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 0
    d = 5, q = 2: 12 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 12
    d = 5, q = 3: 42 pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: 0; N(phi) != 0: 42

(integer tensors, all non-injective phi; for even d the same group action has sign sgn(g), so N(phi) = 0, as
the d = 4 lines show: the classical invariance.)

    gcc -O2 -o qfull audits/scripts/audit_subrank_full_third.c      (in a scratch directory)
    python3 audits/scripts/audit_r228_r229_r230_r235.py r229 ./qfull
    F2: 400 tensors 4x4x3, Q >= 3 for 137, characteristic-sensitive (free-factor bound >= 3 for all f, nu^(p)_f < 3 for some f) 37, violations of R229: 0
    F3: 400 tensors 4x4x3, Q >= 3 for 159, characteristic-sensitive (free-factor bound >= 3 for all f, nu^(p)_f < 3 for some f) 1, violations of R229: 0
    F5: 120 tensors 4x4x3, Q >= 3 for 35, characteristic-sensitive (free-factor bound >= 3 for all f, nu^(p)_f < 3 for some f) 0, violations of R229: 0
    python3 audits/scripts/audit_r228_r229_r230_r235.py r229b ./qfull
    F3: 450 tensors on 150 supports with nu^(3)_3 = 2 < free-factor bound 3: Q >= 3 for 0
    F5: 450 tensors on 150 supports with nu^(3)_3 = 2 < free-factor bound 3: Q >= 3 for 0
    F7: 450 tensors on 150 supports with nu^(3)_3 = 2 < free-factor bound 3: Q >= 3 for 0

Q is decided exactly by the C program (no SAT; controls in audits/AUDIT_PRIVATE_VALUE_CLAUDE.md). Honest
reading: the F2 run is a real test of the theorem at p = 2 (37 sensitive tensors); at p = 3 the random run has
one sensitive tensor, and the targeted family (r229b) is consistent with the theorem over F3 but does not
discriminate, because the same tensors also have Q < 3 over F5 and F7 (some other obstruction applies). The
test at q = 3 cannot say anything for p = 5. So the numerical support for p >= 3 is the divisibility identity
(nphi) plus the sharpness family, not the random tensors.

    python3 audits/scripts/audit_r228_r229_r230_r235.py r230
    p = 3, m = 2: nu = 1, nu^(p)_f = 2, restriction to m<m> by characters: Q = 2
    p = 5, m = 2: nu = 1, nu^(p)_f = 2, restriction to m<m> by characters: Q = 2
    p = 5, m = 4: nu = 3, nu^(p)_f = 4, restriction to m<m> by characters: Q = 4
    p = 7, m = 2: nu = 1, nu^(p)_f = 2, restriction to m<m> by characters: Q = 2
    p = 7, m = 6: nu = 5, nu^(p)_f = 6, restriction to m<m> by characters: Q = 6
    p = 13, m = 4: nu = 3, nu^(p)_f = 4, restriction to m<m> by characters: Q = 4
    p = 13, m = 6: nu = 5, nu^(p)_f = 6, restriction to m<m> by characters: Q = 6
    p = 7, m = 3: nu = 3, nu^(p)_f = 3, restriction to m<m> by characters: Q = 3
    p = 11, m = 5: nu = 5, nu^(p)_f = 5, restriction to m<m> by characters: Q = 5

(nu by exhaustive search for partial transversals; the value printed for nu^(p)_f is the argument of item 2,
not a search; the character maps are multiplied out and give m times the unit tensor.)

### For a later pass

- thm:charp and prop:groupalg of papers/term_rank_char2.tex against this file (they were added after the
  audit of that paper, item 26c-9).
- A discriminating test at p = 3: a tensor with Q = 3 over F5 or F7, Q < 3 over F3 and nu^(3)_f = 2 for some f.
