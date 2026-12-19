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

## Pass 2: 2026-12-19, run 300

Audited: blob 6d446417eb (the file with the auditor revision of run 38; last commit touching it is an auditor
commit, no research change since pass 1). Scope: whole file re-read line by line; new angle: R198 rederived in a
dual form and tested through it (different method from pass 1), R202 and R203 tested on full solution spaces of
(*), interface with Lemma F checked. NOT reproduced: experiments/s22/r826_glue.py (needs pysat, numpy, networkx;
read only). Literature statements (Tao, Karam) not verified.

### R198 in dual form (auditor derivation)

Let W be the span of all slice terms with the given leg vectors (matrices A_i, B_i, C_i free). The annihilator of
alpha (x) F^{q x q} is alpha^perp (x) F^q (x) F^q, the annihilator of a sum is the intersection, and
(U_1 (x) V (x) V) n (V (x) U_2 (x) V) n (V (x) V (x) U_3) = U_1 (x) U_2 (x) U_3. So with U_l the annihilator of the
leg-l vectors, <q> lies in W iff sum_j u_j v_j w_j = 0 for all u in U_1, v in U_2, w in U_3, i.e. iff U_3 is
orthogonal to the Hadamard product U_1 * U_2 = span{u * v}. Hence R198 is equivalent to

  (H) for subspaces U, V of F^q: dim(U * V) >= dim U + dim V - q; if equality holds and dim U + dim V >= q, then
      U = F^S and V = F^{S'} are coordinate subspaces with S u S' = [q].

(H) implies R198: dim U_3 <= q - dim(U_1 * U_2) <= 2q - dim U_1 - dim U_2, while dim U_l >= q - |I_l| gives
sum dim U_l >= 2q; so all are equalities, the leg vectors of each leg are independent, U_1 = F^S, U_2 = F^{S'},
U_3 = (F^{S n S'})^perp, and J_1 = [q] \ S, J_2 = [q] \ S', J_3 = S n S' partition [q]. Conversely R198 gives (H)
by taking U_3 = (U * V)^perp. The proof in the file (generic vector over the closure, rank of diag(v)) was
re-read against this form: OK, including degenerate inputs (zero or repeated leg vectors make dim U_1 > q - |I_1|,
which the chain |J| <= q - |I_1| <= dim U_1 <= |J| excludes).

### Other findings

- R199, R202, R203: re-read, OK. The two wording remarks of pass 1 stand.
- Interface with Lemma F (Consequence section and step (2) of the partial write-up). Lemma F needs: support tight,
  every value in at most two cells, the tensor full in the leg. Tight means injective labels with
  alpha + beta + gamma = 0 on the support; a sub-support of a tight support is tight with the same labels, and the
  degree condition is inherited, so the hypotheses hold for each leg part Z^(l). OK. The file cites Lemma F as
  "R172, pending audit": the written proof that passed the second AI audit is Appendix B of
  papers/subrank_complexity.tex (STATUS rows 26c-5i and runs 41 to 44); proofs/LEMMA_F_PROOF_CLAUDE.md is an older
  assembly with a recorded gap. Step (2) is conditional on Lemma F in that sense. MINOR (pointer only).
- MINOR (evidence wording). experiments/s22/r826_glue.py, read: its counter "r202ok" checks only that the supports
  of the leg vectors of the three legs have sizes summing to s and cover [s] (the partition of R198); it does not
  test the vanishing pattern of R202. The counters "nu=s" and "readoff" are what the evidence sentence of the
  partial write-up reports, and that sentence does not claim an R202 test, so nothing in the proof file is wrong;
  the header comment of the script ("check R202 numerically") overstates. The R202 pattern is tested below.

### Tests

audits/scripts/audit_cover_rigidity_pass2.py (standard library; field tables checked against the axioms).

    python3 audit_cover_rigidity_pass2.py cross 2 2 | 2 3 | 3 2 | 3 3
    cross: p = 2 q = 2 configurations of leg vectors 36 with <q> in the span (dual criterion) 15
    cross: p = 2 q = 3 configurations of leg vectors 1330 with <q> in the span (dual criterion) 144
    cross: p = 3 q = 2 configurations of leg vectors 66 with <q> in the span (dual criterion) 24
    cross: p = 3 q = 3 configurations of leg vectors 9139 with <q> in the span (dual criterion) 816

These are the pass 1 counts (obtained there by elimination in F^{q^3}), so the dual criterion is validated.

    python3 audit_cover_rigidity_pass2.py dual Q N     (all pairs of subspaces of GF(Q)^N)
    dual: GF(2)^6 subspaces 2825, pairs with dim U + dim V >= n: 5391096, equality pairs 729 = 3^6, all coordinate with covering supports; time 54.9 s
    dual: GF(3)^5 subspaces 2664, pairs with dim U + dim V >= n: 5027190, equality pairs 243 = 3^5, all coordinate with covering supports; time 37.6 s
    dual: GF(4)^4 subspaces 529, pairs with dim U + dim V >= n: 210871, equality pairs 81 = 3^4, all coordinate with covering supports; time 1.9 s
    dual: GF(5)^4 subspaces 1120, pairs with dim U + dim V >= n: 976355, equality pairs 81 = 3^4, all coordinate with covering supports; time 5.5 s
    dual: GF(7)^4 subspaces 3652, pairs with dim U + dim V >= n: 10889803, equality pairs 81 = 3^4, all coordinate with covering supports; time 51.5 s
    dual: GF(8)^4 subspaces 5917, pairs with dim U + dim V >= n: 29105183, equality pairs 81 = 3^4, all coordinate with covering supports; time 137.4 s
    (also GF(2)^3, ^4, ^5, GF(3)^3, ^4, GF(4)^3, GF(5)^3, GF(7)^3, GF(8)^3, GF(9)^3: same result)

So R198 holds exhaustively, for ALL leg vector configurations including degenerate ones, for q <= 6 over F_2,
q <= 5 over F_3, q <= 4 over F_4, F_5, F_7, F_8, q <= 3 over F_9. This closes the item left by pass 1 (q = 4 over
F_3 or F_4). The inequality part of (H) is the statement that <q> has slice rank q.

    python3 audit_cover_rigidity_pass2.py blocks P N R
    blocks: p = 2 q = 3 instances 200, solutions checked 2080, dimensions of the solution space of (*) seen: [0, 6, 8]; R202 pattern (three legs), R203 identity and transversal hold in all
    blocks: p = 3 q = 3 instances 100, solutions checked 1040, dimensions of the solution space of (*) seen: [0, 6, 8]; ...
    blocks: p = 5 q = 3 instances 50, solutions checked 520, dimensions of the solution space of (*) seen: [0, 6, 8]; ...
    blocks: p = 2 q = 4 instances 75, solutions checked 1320, dimensions of the solution space of (*) seen: [0, 12, 16, 18]; ...
    blocks: p = 3 q = 4 instances 30, solutions checked 528, dimensions of the solution space of (*) seen: [0, 12, 16, 18]; ...

Leg vectors are random bases of the blocks of a random partition; the whole affine solution space of (*) is
computed, and on the particular solution, on each translate by a kernel basis vector and on five random solutions
the vanishing pattern of R202 (all three legs), the identity sum_s a_s M_s[j, j] = e_j and the existence of the
transversal of R203 are asserted. The solution spaces are not trivial (dimension up to 18), so the test is not
vacuous. Since R202 and R203 are linear consequences, the check on a basis of translates is complete for these
instances.

### Verdict

Second AI audit, pass 2: no gap found (R198, R199, R202, R203). No new finding in the proofs; two MINOR pointers
(which text is the audited proof of Lemma F; the counter name in r826_glue.py). Mixed Lemma F remains open, as the
file says. Status stays PENDING AUDIT.
