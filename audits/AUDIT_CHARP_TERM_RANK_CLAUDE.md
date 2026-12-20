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

## Pass 2: 2026-12-20, run 308

- Audited blob: d7b8f9ef95 (unchanged since pass 1; last commit that modified the file: a372a35). One auditor note
  appended to the proof file by this pass (no statement changed).
- Angle: (i) R229 and R230 against thm:charp and prop:groupalg of papers/term_rank_char2.tex (item of pass 1);
  (ii) the second item of pass 1, a discriminating test at p = 3; (iii) R229 proof re-read (items 1 to 4 of pass 1
  re-derived in the head, not re-typed here). Not read: the two REVIEW files, Glynn 1998.
- Script: audits/scripts/audit_r229_pass2.py (uses the exact program audits/scripts/audit_subrank_full_third.c).
- Verdict: second AI audit: no gap found (R229, R230). No GAP, no ERROR.

### (i) Paper against the file

- thm:charp (lines 96 to 107 of the tex): same statement (d odd, char p > 0, Q <= BQ <= min_f nu^(p)_f) and the
  same proof in the order of the review paragraph (Y = (I x A_2 ...)T first, then factor 1, then Lemma CB for
  k >= 2 on T_phi). OK.
- prop:groupalg: statement is the sharpened form of R230 (nu = m - 1 exactly, nu^(p)_f = m for all f). The paper
  proves nu^(p)_3 = m with the cells (a, a, 2a) (each third value twice), the file with (a, sigma(a), a + sigma(a))
  (multiplicity <= m <= p - 1): both correct. The lower bound nu >= m - 1 of the paper (cells (a, a, 2a) for
  a < m/2 and (a, a + 1, 2a + 1) for m/2 <= a <= m - 2) checked by hand: first coordinates 0..m-2, second
  coordinates 0..m/2-1 and m/2+1..m-1, third coordinates the even residues and the odd residues 1..m-3 (2a + 1
  mod m for m/2 <= a <= m - 2). OK.
- MINOR (file, line 7 to 8, wording only): "In characteristic 0 ... the statement is the one-free-factor bound"
  is a remark about the proof (no factor m_j! vanishes); the theorem is stated for p > 0 only. No change needed.

### (ii) Why no discriminating example exists at q = 3, and one that does exist in a weaker sense

Pass 1 found that supports with nu^(3)_3 = 2 carry no tensor with Q = 3 over F_5 or F_7 either. This is a theorem:

**Lemma M (auditor; d = 3).** Let T be a 3-tensor over any field F, f a coordinate and q >= 3. If Q(T) >= q, then
supp T contains q cells that are pairwise distinct in the two coordinates other than f and are NOT all equal in
coordinate f. (Equivalently: if every such q-set is monochromatic in f, then Q(T) < q, in every characteristic.)

Proof. Take f = 1 and <q> = (A x B x C)T with A of size q x n_1. Let M(t) = sum_c t_c M_c be the pencil of
1-slices of T and P(t) = B M(t) C^t (q x q). The i-th 1-slice of <q> is P(row i of A) = E_ii, so
P(sA) = diag(s) and g(sA) = s_1 ... s_q for g(t) := det P(t). By Cauchy-Binet and the Leibniz formula, g(t) is a
combination of the products prod_j t_{c_j} over q-sets of cells (c_j, b_j, b'_j) in supp T with distinct b_j and
distinct b'_j; by hypothesis all c_j are equal, so g(t) = sum_c D_c t_c^q.
If char F divides q: the coefficient of s_1 ... s_q in (sum_i s_i A[i,c])^q is q! prod_i A[i,c] = 0, so g(sA)
has no monomial s_1 ... s_q: contradiction.
Otherwise: dg/dt_c = tr(adj P(t) P_c). At t = row i of A, P(t) = E_ii has rank 1 <= q - 2, so adj P(t) = 0 and
the gradient of g vanishes there. But dg/dt_c = q D_c t_c^(q-1), so A[i,c] = 0 for every i and every c with
D_c != 0. Then g(sA) = sum_c D_c (sum_i s_i A[i,c])^q = 0, contradiction. QED.

Remarks. (1) For p = 3, q = 3 the hypothesis "every admissible triple is monochromatic" is exactly
nu^(3)_f <= 2. So for q = 3 the bound "Q >= 3 implies nu^(3)_f >= 3" holds over every field, and a support-level
discriminating example at p = 3, q = 3 cannot exist; this explains the r229b output of pass 1. A support-level
test of R229 at p = 3 beyond Lemma M needs q >= 4 (triples of equal f-value inside a 4-set), which is outside what
the exact program does in the time box over F_5, F_7. (2) q = 2 is a true exception: the even cube over F_3 has
Q = 2 and both admissible pairs monochromatic (rank 1 is not <= q - 2). (3) Lemma M is a small step towards the
question left open in the paper after prop:groupalg (a threshold independent of p): threshold q - 1 always works
for d = 3. It is an auditor remark with a complete proof above, not a registry result; status: second AI audit
text, unreviewed.

A discriminating instance in the weaker sense (integer tensor, support depends on p): the structure tensor of
Z[x]/(x^3 - 1) in the basis 1, u, u^2 with u = x - 1 (u^3 = -3u^2 - 3u). Mod 7 and mod 13 it is the split algebra,
Q = 3; mod 3 the support shrinks to {(a, b, a + b): a + b <= 2}, where the one-free-factor bound is 3 for every f
but nu^(3)_f = 2 for every f, and Q < 3. Confirmed by the exact program:

    gcc -O2 -o qfull audits/scripts/audit_subrank_full_third.c      (in a scratch directory)
    python3 audits/scripts/audit_r229_pass2.py ./qfull z3
    integer tensor: [((0, 0, 0), 1), ((0, 1, 1), 1), ((0, 2, 2), 1), ((1, 0, 1), 1), ((1, 1, 2), 1), ((1, 2, 1), -3), ((1, 2, 2), -3), ((2, 0, 2), 1), ((2, 1, 1), -3), ((2, 1, 2), -3), ((2, 2, 1), 9), ((2, 2, 2), 6)]
       mod  2: 11 cells, Q >= 3: 0, nu^(p)_f (f = 1, 2, 3): [3, 3, 3], one-free-factor bound: [3, 3, 3]
       mod  3:  6 cells, Q >= 3: 0, nu^(p)_f (f = 1, 2, 3): ['<3', '<3', '<3'], one-free-factor bound: [3, 3, 3]
       mod  5: 12 cells, Q >= 3: 0, nu^(p)_f (f = 1, 2, 3): [3, 3, 3], one-free-factor bound: [3, 3, 3]
       mod  7: 12 cells, Q >= 3: 1, nu^(p)_f (f = 1, 2, 3): [3, 3, 3], one-free-factor bound: [3, 3, 3]
       mod 13: 12 cells, Q >= 3: 1, nu^(p)_f (f = 1, 2, 3): [3, 3, 3], one-free-factor bound: [3, 3, 3]

(mod 2 and mod 5 the algebra is F x F_{p^2}, so Q = 2 for a different reason; mod 3 it is local.)

    python3 audits/scripts/audit_r229_pass2.py ./qfull q2
    even cube, f = 3: 2-transversals in coordinates 1, 2 have third values [(0, 0), (1, 1)]
       F2: Q >= 2: 0
       F3: Q >= 2: 1
       F5: Q >= 2: 1

    python3 audits/scripts/audit_r229_pass2.py ./qfull mono
    format (4, 4, 3), q = 3, f = 1: 200 supports (of 701781 tried) with a q-transversal in the other two coordinates, all of them monochromatic in f; colours carrying one: {1: 200}
       F2: 600 tensors, Q >= 3 for 0
       F3: 600 tensors, Q >= 3 for 0
       F5: 600 tensors, Q >= 3 for 0

Honest reading of the 'mono' run: it is consistent with Lemma M but weak. In all 200 random supports only one
f-slice carries a transversal (g is a single cube), so the case with several cubes, where the gradient argument
matters, is not exercised; supports with two or more such slices are rare (in a 3 x 3 grid they cannot have a
third nonzero slice at all). A first, larger configuration (F_7; f = 2, 3; q = 4) was cut by the time limit after
7 minutes and gave only the lines above. Lemma M therefore rests on its proof, not on this test.

### For a later pass

- Lemma M: second reading by another run; a structured family with at least two monochromatic slices and
  n_f >= 3 nonzero slices (needs sides >= 4 in the other coordinates), then the exact program over F_5, F_7.
- A support-level test of R229 at p = 3 with q = 4 (exact program with MAXQ = 4; minutes per batch over F_3).
- Glynn 1998 still unread (fetch not available unattended).

### Addendum of the same run: the several-cubes case at q = 3 is degenerate

    python3 audits/scripts/audit_r229_pass2_search.py
    4 4 3 3 (2, 2) [((0, 0), [1]), ((0, 1), [2]), ((1, 1), [1]), ((1, 2), [2]), ((3, 0), [2]), ((3, 2), [1])]
    tries 1160902 keys [(2, 2)]
    5 5 3 3 (2, 2) [((1, 1), [2]), ((1, 3), [0]), ((2, 0), [2]), ((2, 1), [0]), ((4, 0), [0]), ((4, 3), [2])]
    tries 417423 keys [(2, 2)]

(grid of the two coordinates other than f, cells coloured by sets of f-values; key = (colours carrying a
3-matching, colours used).) In 1.16 million random 4 x 4 grids and 0.42 million 5 x 5 grids with all 3-matchings
monochromatic, two carrying colours occur only as a 6-cycle with alternating colours and no further cell, i.e.
with two nonzero f-slices, where Q <= 2 by flattening rank. By hand: a cell added to such a 6-cycle in a new row
or column, or a second colour on a cycle edge, always gives a mixed 3-matching. So for q = 3 the relevant case of
Lemma M is a single carrying slice, which is the case the 'mono' run above samples; the gradient argument with
several cubes matters only for q >= 4 (not tested).
