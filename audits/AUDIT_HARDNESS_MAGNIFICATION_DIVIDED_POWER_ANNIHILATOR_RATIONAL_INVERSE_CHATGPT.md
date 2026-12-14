# Audit of proofs/HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md

## Pass 1 (2026-12-14, run 235, second AI audit)

Audited file: blob be93bcde96, repository HEAD 5620f55 (last commit of the file: b9e2156). Scope: the whole file
(147 lines, ChatGPT round 65), read line by line. Audited as proofs and rederived by hand: Section 2 (identity (1),
inclusion (2)), Section 3 (Lemma A, Theorem B), Section 4 (Theorem C), Section 5 (Theorem D: degrees, recursion H,
circuit size, uniform choice of the chart), Section 6 (tripartite colouring of the gadget, projection to M_m),
Section 7 (Theorem E, both versions; Theorem F including the division elimination), Section 8 (all three finite
checks and the count 3255 reproduced). Interfaces read in this run: round 63 Section 2 (definition of gamma_j) and
Section 6 Steps 1 to 3 (exact cover and gadget); round 64 Lemma B (i) and the definition of a good point.
Not audited: Section 1 (literature; no paper opened, the web-fetch agent was not launched), Section 9 (status table
and commentary), Valiant's theorem that HC is VNP-complete over F2, the division-elimination literature (the note
gives its own argument, which was checked).

Verdict: second AI audit: no gap found. No GAP, no ERROR, eight MINOR (remarks and wording; no statement changed).
Sections 2 to 5 are unconditional and self-contained. Section 6 depends on round 63 Section 6 Steps 1, 2 (read and
checked in run 234 and again here) and on Valiant's theorem. Theorem E (identity part) is unconditional; its hardness
reading and Theorem F are conditional on VP_F2 != VNP_F2, as the note says; the high-rank version of Theorem E uses
round 64 Lemma B (i) (row 31m, no gap found).

Findings by statement:

- Section 2, identity (1): OK. gamma_j is additive in the sense gamma_j(H + H') = sum gamma_p(H) gamma_q(H')
  (round 63 Section 2); with gamma_j(A_i B_i) = 0 for j >= 2 only the term with all exponents 1 survives in
  gamma_t(sum_(i<=t) A_i B_i), and no term survives for j > t. MINOR 1: the vanishing gamma_j(AB) = 0 is proved in
  the note by the integral identity; a direct involution proof over any characteristic-two field is in
  audits/AUDIT_HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md (run 233). Both are correct.
  Tests T1.
- Inclusion (2): OK. C in span(A_i, B_i) is a combination of factors of gamma_t(Q) and D^2 = 2 gamma_2(D) = 0 for
  every quadratic D. Needs rank T = r only to identify the span with U(T).
- Lemma A: OK. A cross monomial xy (x, y from two different pairs) goes to xy P_k with k the third pair; these 12
  images are distinct monomials with two singleton pairs; P_j goes to sum_(i != j) P_i P_j; so the kernel is
  {b_1 = b_2 = b_3} = K A. The matrix is a 0/1 matrix defined over F2, so its rank is the same over every field of
  characteristic two. Test T2 (rank 6 on Lambda^1, rank 14 on Lambda^2, kernel = A; for a 4-dimensional block the
  kernel has dimension 5, as the remark after Theorem B says).
- Theorem B: OK. Multidegree with respect to (W_0; W_1, ..., W_r) separates the summands Lambda^2 W_i and
  W_i (x) W_j of Lambda^2 V after multiplication by P (the multidegree of the image determines the summand). On
  Lambda^2 W_i (i >= 1) the map is C -> (C A_i) (x) prod_(j != i) A_j, kernel K A_i; on W_i (x) W_j it is a tensor
  product of injective maps and a nonzero vector. (4): the products A_i A_j have distinct multidegrees. Test T3
  reproduces Section 8 exactly: (n, e, nonzero rows, rank, nullity) = (12, 66, 234, 64, 2), (24, 276, 9396, 272, 4),
  (36, 630, 196830, 624, 6), and checks that the kernel is U_0 and that (4) holds (ranks 1, 6, 15).
- Theorem C: OK. Checked in this order. (i) The coefficient of gamma_t(Q) on a 4t-set S is the sum over partitions
  of S into t four-sets of the products of the coefficients of Q, so K(Q) has polynomial entries of degree t.
  (ii) rank K <= e - r on the images of rank-r points by (2), hence on Y_t (closure; X_t is irreducible as the image
  of E^(2t)). (iii) K_(I,J) (-adj(K_(I,J)) K_(I,j)) + Delta K_(I,j) = 0, so N_j is in the kernel of the rows I; the
  P-coordinates Delta e_j make the N_j independent; where Delta != 0 on Y_t the rank is exactly e - r, the rows I
  span the row space and the N_j are a basis of ker K(Q). (iv) At an image Q = mu(T) of a rank-r point with
  Delta Theta != 0: U(T) = ker K(Q) by (2) and dimensions, T is in Lambda^2 ker K(Q), its coordinates solve the
  selected c x c system, which is nonsingular, so R(Q) = T. The set of such T is a nonempty open subset of X_t (it
  contains T_0), so its image is dense in Y_t. (v) Theta mu(R(Q)) = Theta Q is a polynomial identity on a dense
  subset of Y_t, hence on Y_t. (vi) Uniqueness: gamma_t(Q) != 0 (K(Q) != 0), a lift of rank < r would give
  gamma_t(Q) = 0, so every lift has rank r, its support is ker K(Q), and mu is injective on Lambda^2 ker K(Q)
  because L(Q) has full column rank. (vii) R o mu = id on mu^(-1)(O) by (vi), mu o R = id on O by (v): birational.
  MINOR 2: in the statement, 'for every point of O that is in mu(X_t)' is redundant: by (v) every point of O is in
  mu(X_t). MINOR 3 (remark): by (v), R(Q) is a lift of rank <= r on the larger set Y_t with Theta != 0 (Delta is not
  needed for existence; it is used for uniqueness). MINOR 4 (remark): Delta and Theta have coefficients in F2 (chosen
  at the F2-point Q_0), so for Q in O with coordinates in a subfield k the lift R(Q) has coordinates in k.
  Test T4 executes the construction with one fixed chart (I, J, rows of Theta chosen at Q_0): t = 1, n = 12 on 1500
  random dense pairs (A, B) over F2 and on 160 points g T_0 (g a product of 1 to 8 transvections); t = 2, n = 24 on
  18 points g T_0. Every point with Delta != 0 has N_j in the full annihilator, and every point with
  Delta Theta != 0 is reconstructed exactly (mu(R) = Q on all coordinates and R = T as bivectors).
  MINOR 5 (numerical remark, not a defect): over F2 the fixed chart is small. Among 1500 random dense F2 points
  (t = 1, n = 12) only 15 have Delta != 0 and 5 have Delta Theta != 0, although the intrinsic statement
  Ann_2(Q) = U(T) held at 300 of 300 such points. The note claims nothing over F2 points ('No bound on all-input
  finite-field success'); an F2 algorithm would need many charts or an extension field.
- Theorem D: OK. deg N_j = t(e - r - 1) + t = d_0, deg Delta = d_0, entries of L of degree 2 d_0,
  deg Theta = 2 d_0 c = D, Cramer numerators (c - 1) 2 d_0 + 1, coordinates of N_i ^ N_j (2 x 2 minors) 2 d_0, total
  D + 1; D = t(e - r) 2t(2t - 1) = O(n^2 t^3). Recursion H: the block containing min(R) is determined by the
  partition, so every partition is counted once; C(4t - 1, 3) choices; at most 2^(4t) subsets per entry and
  (e - r) e entries. Test T5: H(R) equals the coefficient of gamma_(|R|/4)(Q) on all 8-sets and on the 12-set for
  6 random Q at n = 12 (2970 coefficients). Uniform choice of the chart: gamma_t(Q_0) has 3^r monomials, K(Q_0) has
  at most e 3^r nonzero entries (234 <= 594 rows at t = 1), elimination is polynomial in e 3^r. OK.
- Section 6: OK. The gadget is literally that of round 63 Section 6 Step 2 (triplication is already there); the
  new content is the colouring. With u_j of colour j mod 3 (the three copies of the k-th element of e get colours
  1, 2, 0, the same global colour for a given copy in every set that contains the element), a_j: d_j + 1,
  b_j, c_j: d_j + 2: S_j is rainbow; U_j = {a_j, b_(j+1), c_j} has colours d_j + 1, d_j, d_j + 2 (cyclically
  b_1 has colour 0 = d_l because 3 divides l); G_k has three consecutive c's. Each of u, a, b, c contributes h
  vertices of each colour, so the parts are equal. Two modes only (a_j: S_j or U_j; b_j: S_j or U_(j-1)).
  M_m is the perfect-matching polynomial of the complete tripartite hypergraph (a perfect matching is a pair
  (pi, sigma)). Membership in VNP is immediate. Test T6: 3255 = 7 (1 + ... + 30) rainbow conditions, simplicity,
  balance; the two modes by exhaustive enumeration for set sizes 1 to 3. MINOR 6: sets must be nonempty (true in
  round 63 Step 1: every set contains a private element); the weights of round 63 sit on S_1 only, as restated.
  Conditional on Valiant's theorem for HC (not audited).
- Theorem E: OK. In prod_i C_i the coefficient of y_1 ... y_m z_1 ... z_m is the sum over choices (j_i, k_i) with
  j and k permutations: M_m(w), every matching once, no signs in characteristic two. MINOR 7 (wording): 'VNP-hard'
  for the coefficient f_S(Q) means: M_m(w) = f_S(Q(w)) with Q(w) a quadratic map computed by a circuit of
  polynomial size, so f_S in VP would put M_m in VP; this is a circuit-size reduction, not a projection. High-rank
  version: the alternating matrix of sum c_i A_i contains the principal block c_i H_i for every i with c_i != 0,
  so its rank is >= B = 32t^2 + 2 > 32t^2 over every field; round 64 Lemma B (i) then gives uniqueness (its proof
  uses only this minimum-rank condition; the ambient dimension 4t + 2t(32t^2 + 2) also satisfies the standing
  hypothesis of round 64). The core coefficient of prod (C_i + H_i) is that of prod C_i. Test T7 (m = 2 and m = 4,
  85 random w, 39 with value 1; coefficient computed from the coefficients of Q alone by the recursion of
  Theorem D, with and without padding; minimum rank on toy blocks).
- Theorem F: OK. Composition with the dominant parameterization keeps every denominator nonzero (hypothesis:
  every division is defined generically on Y_t). Division elimination: syntactic numerators and denominators have
  degree <= 2^s', their product degree <= s' 2^s', so an extension of degree O(s') contains a point where all of
  them are nonzero; after the shift every inverted gate has a nonzero constant term and the inverse through degree
  2t is a truncated geometric series; homogeneous components cost O(t^2) per gate; the output has degree <= 2t so
  the truncation is exact; the shift is undone by a linear substitution; arithmetic of the extension is simulated
  over F2 and the answer, a polynomial with F2 coefficients, is the scalar coordinate. The order (eliminate
  divisions first, specialize to the family of Theorem E afterwards) is necessary and is respected. MINOR 8
  (remark): the statement needs n(t) >= 4t only; n(t) >= 12t is the range of Theorem C and is not used in the proof.
- Section 8: reproduced exactly (T3, T6). Not reproduced because not specified: nothing.

Tests: audits/scripts/audit_divided_power_annihilator_pass1.py (Python 3 standard library, 5 s with --t3).

    $ python3 audits/scripts/audit_divided_power_annihilator_pass1.py --t3
    PASS S2 gamma_2(AB)=0, 300 random pairs, n=8
    PASS S2 identity (1) for t=2, n=12, 40 random Q
    PASS S2 gamma_3(Q)=0 for t=2
    PASS S2 inclusion (2): U(T) annihilates gamma_t(Q)
    PASS Lemma A: injective on Lambda^1 (rank 6) : 6
    PASS Lemma A: kernel on Lambda^2 is F2.A (rank 14, kernel = A) : (14, 1)
    PASS Remark after Thm B: 4-dim block has kernel of dimension 5 : 5
    PASS Thm B t=1: gamma_t(Q_0) = prod A_i (3^r = 9 monomials)
    PASS Thm B / Sec 8 t=1: (n,e,nonzero rows,rank,nullity) = (12, 66, 234, 64, 2) : (12, 66, 234, 64, 2, '0.0s')
    PASS Thm B t=1: kernel equals U_0 (eq. (3))
    PASS Thm B t=1: mu injective on Lambda^2 U_0 (eq. (4)) : 1
    PASS Thm B t=2: gamma_t(Q_0) = prod A_i (3^r = 81 monomials)
    PASS Thm B / Sec 8 t=2: (n,e,nonzero rows,rank,nullity) = (24, 276, 9396, 272, 4) : (24, 276, 9396, 272, 4, '0.0s')
    PASS Thm B t=2: kernel equals U_0 (eq. (3))
    PASS Thm B t=2: mu injective on Lambda^2 U_0 (eq. (4)) : 6
    PASS Thm B / Sec 8 t=3: (n,e,nonzero rows,rank,nullity) = (36, 630, 196830, 624, 6) : (36, 630, 196830, 624, 6, '0.2s')
    PASS Thm B t=3: kernel equals U_0 (eq. (3))
    PASS Thm B t=3: mu injective on Lambda^2 U_0 (eq. (4)) : 15
         chart test t=1 n=12, 1500 random dense (A,B) over F2: {'points': 1500, 'delta': 15, 'theta': 5, 'recovered': 5, 'fullann': 15}
    PASS Thm C t=1: every point with Delta != 0 has N_j in the full annihilator
    PASS Thm C t=1: every point with Delta.Theta != 0 is reconstructed exactly (mu(R)=Q, R=T) : {'points': 1500, 'delta': 15, 'theta': 5, 'recovered': 5, 'fullann': 15}
         nullity of K(AB) at 300 random dense F2 points (t=1, n=12; 2 means Ann_2 = U(T)): {2: 300}
         chart test t=1 n=12, g.T_0 with k in (1, 2, 4, 8) transvections: {'points': 160, 'delta': 144, 'theta': 144, 'recovered': 144, 'fullann': 144}
    PASS Thm C t=1 (moved witness): N_j in the full annihilator when Delta != 0
    PASS Thm C t=1 (moved witness): reconstruction exact when Delta.Theta != 0 : {'points': 160, 'delta': 144, 'theta': 144, 'recovered': 144, 'fullann': 144}
         chart test t=2 n=24, g.T_0 with k in (1, 2, 3) transvections: {'points': 18, 'delta': 18, 'theta': 18, 'recovered': 18, 'fullann': 18}
    PASS Thm C t=2 (moved witness): N_j in the full annihilator when Delta != 0
    PASS Thm C t=2 (moved witness): reconstruction exact when Delta.Theta != 0 : {'points': 18, 'delta': 18, 'theta': 18, 'recovered': 18, 'fullann': 18}
    PASS Thm D: recursion H(R) = coefficient of gamma_{|R|/4}(Q) (all 8-sets and the 12-set, n=12, 6 random Q) : 2970
    PASS Sec 6: every triple of the gadget is rainbow, simple hypergraph, sizes 1..30 (3255 conditions) : 3255
    PASS Sec 6: colour classes balanced within each gadget
    PASS Thm E: core coefficient of gamma_t(Q(w)) = M_m(w), also for the padded family (m = 2, 4) : 85 instances, 38 with value 1
    PASS Thm E: nonzero combinations of A_i = C_i + H_i have rank >= B (toy sizes)
    ALL PASS

A later pass should look at: the construction over an extension field (F4 or F16) to measure how large the chart is
there; the degree bounds of Theorem D on an actual symbolic instance (not attempted); a toy run of the division
elimination of Theorem F; Valiant's theorem for HC over F2 in the cited source; full audit of round 63 (Sections 2,
7, 8 and Step 3 of Section 6 have no audit file).
