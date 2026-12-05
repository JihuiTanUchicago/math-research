# Audit of proofs/COVER_RIGIDITY_CLAUDE.md (R198, R199, R202, R203)

## Pass 1: 2026-12-05, run 38

Audited: blob 0acfc13df1 (HEAD ce07566; shallow clone, last author commit not visible), before the auditor revision.
Scope: the whole file (121 lines) read line by line. The sections "Consequence for C642" and "Partial write-up of
mixed Lemma F" state an OPEN problem; only their proved steps were checked. NOT reproduced: the evidence "226 tight
supports over F_2" (r826_glue.py). The literature statements (Tao, Karam) were not verified.

### Findings

- R198. Infinite field: contracting (*) with v in U_1 leaves |I_2| + |I_3| terms of rank <= 1, so
  |supp v| <= q - |I_1|; a vector with support J (union of supports) exists; |J| <= q - |I_1| <= dim U_1 <= |J|.
  Hence U_1 = F^J, the annihilator span{alpha_i} = F^{J_1} has dimension |I_1| (so the alpha_i are independent).
  Covering: contraction with e_j in legs 1 and 2 kills the I_1 and I_2 terms when j is outside J_1 and J_2, and
  the I_3 terms give a vector of F^{J_3}. Sizes add to q, so the union is disjoint. Descent to F: a vector of F^q
  lying in K^{J_1} lies in F^{J_1}; K-independence implies F-independence. OK. The remark on F_2 is correct.
- R199. The image of a part inside the slice v_s of leg 1 is (A e_{v_s}) (x) M_s, so <q> has a decomposition (*);
  for j, k in J_1 the leg-2 and leg-3 terms vanish at (., e_j, e_k), and all A e_{v_s} lie in F^{J_1}; so
  (A, P B, P C) maps T^(1) to the unit tensor on J_1. Parts of one leg in the same slice are excluded
  automatically (their leg vectors would coincide, against R198). MINOR (wording): the parenthesis of the statement
  should read "its support meets at most |I_l| slices of leg l". OK.
- Consequence section. s(Z) = n - mu(Gamma): a slice covers at most two cells, two cells are covered by one slice
  iff adjacent in Gamma, every cell is covered by a slice alone. OK. The 2-SAT remark: an induced matching of size
  s meets every part of ANY minimum cover in exactly one cell, so the question is a 2-SAT instance on a fixed
  cover. OK (not used).
- R202. For j in J_1 u J_3 and k in J_1 u J_2 the identity sum_s a_s N_s[j, k] = delta_jk e_j holds; for j != k all
  N_s[j, k] = 0. MINOR: the case "j = k in J_3" is void (k is in J_1 u J_2 and the blocks are disjoint), so j = k
  forces j in J_1; the stated conclusion (blocks (J_1 u J_3) x J_3, J_2 x [q], and the J_1 diagonal) is correct.
- R203. N_s[j, j] = c_{s, j} for j in J_1 with (c_{s, j}) the inverse of the basis matrix; a nonzero transversal
  exists. OK.
- Partial write-up: steps (1) to (4) are as proved; the gluing step is stated as missing. OK as a record.

### Tests

audits/scripts/audit_acyclic_cover.py, mode r198: for every choice of |I_1| + |I_2| + |I_3| = q pairwise
non-proportional nonzero leg vectors over F_p, membership of <q> in the span of the slice terms is decided by
elimination, and the conclusion of R198 is asserted whenever it holds (repeated or zero leg vectors are not
enumerated: they would give fewer than q terms).

    r198: p = 2 q = 2 configurations of leg vectors 36 with <q> in the span 15 ; conclusion of R198 holds in all
    r198: p = 2 q = 3 configurations of leg vectors 1330 with <q> in the span 144 ; conclusion of R198 holds in all
    r198: p = 3 q = 2 configurations of leg vectors 66 with <q> in the span 24 ; conclusion of R198 holds in all
    r198: p = 3 q = 3 configurations of leg vectors 9139 with <q> in the span 816 ; conclusion of R198 holds in all; time 1.0 s
    r198: p = 2 q = 4 configurations of leg vectors 148995 with <q> in the span 3462 ; conclusion of R198 holds in all; time 81.2 s

This covers the finite fields where the generic-vector step of the proof is not available directly.

### Verdict

Second AI audit: no gap found (R198, R199, R202, R203). Two wording remarks. Mixed Lemma F remains open, as the
file says. Status stays PENDING AUDIT.
