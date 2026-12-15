# Audit of proofs/HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE_CHATGPT.md

## Pass 1 (2026-12-15, run 256, second AI audit)

Audited file: blob d642b0e92b, repository HEAD 08d4c85 (last commit of the file: c702530). Scope: the whole file
(135 lines, ChatGPT round 48), read line by line. Audited step by step: Section 2 (the abstraction), Section 3
(Lemma A, Theorem B), Section 4 (Theorem C and its corollary), Section 5 (both constant fills, the zero-fill
sandwich), Section 6 (Proposition D), Section 7 (Proposition E).
NOT audited: Section 1 (report on Hirahara TR22-119 and four other papers; none was opened). Everything the
proofs take from Hirahara is therefore a hypothesis of this audit, namely: (H1) the parameter regime
(lambda >= (m Delta wmax)^4, lambda >= theta, Delta about sqrt(log2 m), ell = c0 ceil(log2(wmax lambda)),
rho <= ell/(2 c0), t_j <= Delta^2, lambda >= nu^2, threshold of order theta lambda / log(theta lambda));
(H2) the form of the decoder of Lemma 8.1 (a description of f_k given F_k of length
O(sqrt(L_k) poly(1/(eps delta)) + L_k H_2(delta) + ell)); (H3) that the published construction is an instance
of the abstraction of Section 2 (linear sharing map, mask (1), labels (2)). Section 8 (decision, next
direction) not audited.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. Theorem B is conditional on (H1), (H2);
Proposition D on (H1) and on the reading of the design recorded in MINOR 3; nothing in the file was checked
against the paper.

Findings.

- Section 2: OK as a definition. L_j = im G_j is a linear subspace, L_(j,0) = V_j = G_j(0, .) and
  L_(j,1) = G_j(1,0) + V_j; full-set correctness is G_j(1,0) not in V_j, so the two cosets are disjoint of
  equal dimension and V_j is a proper subspace.
- Lemma A: OK. If W(j,z,xi) = 1 then h.(xi + Y_j(z)) = 0. With z|S_(a*) = u and the other seed coordinates
  zero, the term of a slot a != a* depends on u only through S_a cap S_(a*) (at most rho coordinates): a table
  of at most 2^rho bits. This uses that the design property holds between the slots of ONE formula and that
  distinct slots have distinct sets; two slots may carry the same variable. The description of h (t_j bits)
  is inside the O(t_j 2^rho) term. Affine case: h.xi = h.Y + h.u0. Test T1: 2474 recoveries in the linear
  case and 9760 in the affine case (Z_0 and Z_1), all exact; control with h outside L^perp: wrong in 531 of
  600 trials.
- Theorem B: OK given (H1), (H2). Counting: for a fixed T fewer than 2^(lambda w(T) - 2m) descriptions are
  shorter than lambda w(T) - 2m, and f_T is uniform on lambda w(T) bits independently of (P, A): probability
  < 2^(-2m) per T, < 2^(-m) in total. Delta^2 sqrt(wmax lambda) / lambda <= Delta^2 sqrt(wmax) /
  (m Delta wmax)^2 = 1/(m^2 wmax^(3/2)) -> 0, uniformly in k, and w(k) >= 1 gives the sum over B as
  o(lambda w(B)) (T5, first column). Chain: lambda w(B) - 2m <= K^A(f_B | P) <= K^A(W | P) + o(lambda w(B)).
  Circuit bound (5): a circuit of g charged gates and wires is described by O((g+1) log(g + log N + 2)) bits,
  so g log g = Omega(lambda w(B)). For Z_b the checks are those of V_j (MINOR 2).
- Theorem C: OK. With full support the share map is onto F_2^t, b = h*.s for a unique h* != 0; a party set
  reconstructs iff it contains every party meeting supp(h*). The appeal to perfect privacy is not needed for
  linear schemes (MINOR 4). Test T2: exhaustive over all 44606 linear schemes with t <= 4 share bits and up
  to 3 random bits that are correct on the full set, with every partition of the coordinates into parties:
  309256 pairs of full support, all conjunctions of a nonempty mandatory set; control: 70702 pairs without
  full support have at least two minimal authorised sets. The two examples (AND: shares r, b + r; OR: shares
  b, b) are as stated.
- Corollary and the remark on the monotone DNF source: OK (a monotone DNF computing a conjunction has one
  minimal term). The statement about the gap problem uses the definition of CMMSA (not opened).
- Section 5: OK. Zero fill = Z_1, one fill = 1 - Z_0; V_j proper, so B_0 = B_1 is nonempty (MINOR 2) and
  Theorem B gives both bounds; x / log x is increasing, so lambda w(B) / log(lambda w(B)) >= lambda / log
  lambda. The sandwich p <= CC(Z) <= p + b + O(1) is correct (T4). Test T3, first part.
- Proposition D: OK under the reading of MINOR 3. For valid xi all syndromes h.xi equal h.Y and at least one
  valid xi exists, so the OR over the 2^(t-1) queries with h.xi = 1 equals h.Y (T3: 7792 cases). The
  completion (decode every share with the recovered F_k, apply the reconstruction functional, select by j)
  agrees with the labels on the whole support (T3: 327 instances with every used variable active). Cost:
  m t (2^t log N + t (1 + rho) 2^rho) + nu t log(nu + 2) = o(lambda / log lambda) (T5, second column).
- Proposition E: OK (a seed of length h describes the tuple given P).

MINOR.

1. Lemma A: the bound (3) needs the design inequality |S_a cap S_(a*)| <= rho only between slots of the same
   formula, and needs distinct slots to have distinct sets. Two slots with the same variable are allowed.
2. Section 5: Z_0 and Z_1 have the same direction space V_j, so B_0 = B_1, and this set contains the active
   set B of the full mask (L_j^perp is contained in V_j^perp).
3. Proposition D, "use at most m t copies": this counts pairs (variable, design set) and is right only if
   the design sets are indexed by the slot position a in [t] and shared by all formulas (the reading of
   Section 2 used here). If each formula had its own design sets the count would be nu t, and with nu up to
   sqrt(lambda) the term nu t^2 rho 2^rho = lambda sqrt(wmax) polylog is NOT o(lambda / log lambda) (T5, third
   column: the ratio is 2^20 at m = 2^16, wmax = 1 and grows). The proposition is stated for a variant and
   "retaining a design with the same ell, rho bounds", so this is a hypothesis to state, not a gap; whether
   the published design is shared across formulas was not checked.
4. Theorem C: for a linear scheme every party set either determines b or has the same view distribution for
   b = 0, 1 (the view of T is b g_T + V_T; if g_T is in V_T both distributions are uniform on V_T). So
   "authorised = reconstructing" holds automatically and perfect privacy is not an extra hypothesis.
5. Theorem B: the active set B is a function of P only; the event of the counting bound covers all subsets,
   hence the three masks at once, as the text says. The bound is void when B is empty (full support for every
   formula and no padding); by Section 5 this never happens for Z_0, Z_1.

Tests. Command: python3 audits/scripts/audit_secret_sharing_mask_leakage_pass1.py (12 s). Output:

    T1 Lemma A: linear case 2474/2474 exact recoveries (failures 0); affine case (Z_0, Z_1) 9760/9760; control (h not a parity check): recovery wrong in 531 of 600 trials; advice per slot <= 2^rho = 2 bits
    T2 Theorem C: 44606 linear schemes (t <= 4, up to 3 random bits) correct on the full set; with every set partition into parties: 309256 (scheme, partition) pairs of full support, all 309256 are conjunctions of a nonempty mandatory set; control: 70702 pairs without full support have >= 2 minimal authorised sets; AND example: full support True, single parties private True; OR example support [0, 3]
    T3 Section 5: 400 instances (3 formulas each), 1228800 addresses: supports of the two labels disjoint, direction space proper, zero fill = Z_1 and one fill = 1 - Z_0 agree with the labels on the support. Proposition D: 327 instances with every used variable active; OR over the queries with h.xi = 1 equals h.Y in all 7792 cases; the W-oracle circuits recover every F_k and the completion agrees with the labels on the whole support
    T4 zero fill = (any completion) AND mask, and the zero fill is itself a completion: 2000 random partial tables
    T5 parameters (log2 of ratios; m = 2^e, lambda = (m Delta wmax)^4, nu = sqrt(lambda), 2^rho = sqrt(wmax lambda), t = Delta^2 + Delta):
         e      wmax  Delta^2 2^rho/lambda   Prop D cost/(lambda/log lambda), m t copies   same with nu t copies
          16      1          -32.0                            0.0                           20.0
          16      m          -56.0                          -22.0                           30.0
          64      1         -128.0                          -42.5                           27.5
          64      m         -224.0                         -136.4                           61.6
         256      1         -512.0                         -228.8                           35.2
         256      m         -896.0                         -610.6                          165.4
        1024      1        -2048.0                         -990.9                           43.1
        1024      m        -3584.0                        -2524.7                          557.3
        4096      1        -8192.0                        -4057.0                           51.0
        4096      m       -14336.0                       -10198.8                         2101.2
       16384      1       -32768.0                       -16339.0                           59.0
       16384      m       -57344.0                       -40912.8                         8253.2
       65536      1      -131072.0                       -65485.0                           67.0
       65536      m      -229376.0                      -163786.8                        32837.2
       union bound: 2^m subsets, each failing with probability < 2^(-2m): total < 2^(-m)
    ALL TESTS PASSED

What a later pass should look at: Hirahara TR22-119 Lemma 8.1 (form of the description bound, H2) and
Lemma 8.3 / Theorem 8.5 (parameters, H1); whether the NW design of the paper is shared across formulas
(MINOR 3); whether the published sharing scheme is linear in (b, r) (H3).
