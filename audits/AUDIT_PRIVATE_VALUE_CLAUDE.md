# Audit of proofs/PRIVATE_VALUE_CLAUDE.md (R228; rounds 962 to 966)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 50

- Audited blob: 252ceaec15 before the auditor revision (last commit touching the file: a372a35; HEAD 8c3186a).
- Scope: the whole file (51 lines) read line by line. R228 (round 965) is the only proof; rounds 963, 964, 966
  are records of computations. proofs/REVIEW_R228_AGENT.md was read after my own check, for the definition of
  T_G and of the instance 'prism-v0'. R220 (sum form) is taken from audits/AUDIT_SUBRANK_GAIN_CLAUDE.md.
  Not re-run: the author's SAT scripts (no SAT solver in this environment), r964_lm.py, r966_fc.py.
- Scripts: audits/scripts/audit_subrank_full_third.c, audits/scripts/audit_r228_r229_r230_r235.py (modes graphs,
  controls).
- Verdict: second AI audit: no gap found (R228). Data of round 965 over F2, F3 reproduced by an independent
  exact method; the case left undecided over F5 is decided by the same method (Q >= 3 false; also over F7).

### Opening paragraph (C962)

1. "Q >= nu always (every matching is induced)": under the hypothesis that every cell has a private value, a
   cell outside a matching M has a coordinate value used by no cell of M, so the sub-box on the values of M
   contains exactly M: a diagonal tensor. OK.
2. "All private values in one coordinate": the free-factor bound (R119) with that coordinate free gives cells
   distinct in the other two coordinates; their private values are distinct, so they form a matching. OK.

### R228 (round 965)

1. Slice step: T_G = B + C with C the cells of the edges at v; they lie in one slice (index v of the factor of
   colour c(v)), so sr(C) <= 1; for a restriction <r> = phi(B) + phi(C), sr(phi(C)) <= 1 and the sum form of
   R220 gives <r - 1> <= phi(B) <= B. B is T_{G - v} with some zero slices. OK, over every field.
2. If v lies in every maximum matching then nu(G - v) = nu(G) - 1. OK. Iteration ends in an induced subgraph F
   (properly 3-coloured, degrees not increased) in which every vertex is missed by a maximum matching; a
   maximum matching of F restricts to maximum matchings of the components, so each component K is connected
   with nu(K - v) = nu(K) for all v: factor-critical by Gallai's lemma (K_1 included). OK.
3. Q(T_G) <= (nu(G) - nu(F)) + Q(T_F). OK. With Q >= nu (item 1 above) the registry statement follows.
4. Prism: colouring proper; prism - v0 = triangle 3,4,5 plus path 4-1-2-5; nu = 2; factor-critical (checked the
   five vertex deletions). T_{prism - v0} has format 4 x 4 x 3 (cells listed below).
5. Note on m(T): triangle cells (0,0,0), (1,0,1), (0,1,1); the last two are distinct in coordinates 1, 2, so
   the free-factor bound is 2 > nu = 1. OK.

### Round 966

Ear step: an ear with k interior vertices (k even) has k + 1 edges; covering them by interior vertices needs
k/2 + 1 slices (vertices 1, 3, ..., k - 1 cover the first k edges, one more for the last), while nu grows by
k/2. So the tools give one more than needed, as stated. OK. The data lines are records (not re-run).

### Tests

Exact decision of Q >= q for a tensor whose third side equals q (derivation in the header of the C file):

    gcc -O2 -o qfull audits/scripts/audit_subrank_full_third.c      (in a scratch directory)
    python3 audits/scripts/audit_r228_r229_r230_r235.py graphs ./qfull
    triangle format [2, 2, 2] cells [(0, 0, 0), (1, 0, 1), (0, 1, 1)]
       F2  Q >= 2 : False      F3  Q >= 2 : False      F5  Q >= 2 : False      F7  Q >= 2 : False
    C5 format [3, 3, 4] cells [(0, 0, 0), (1, 0, 1), (1, 1, 2), (2, 1, 3), (0, 2, 3)]
       F2  Q >= 3 : False      F3  Q >= 3 : False      F5  Q >= 3 : False      F7  Q >= 3 : False
    prism-v0 format [4, 4, 3] cells [(0, 0, 0), (1, 1, 1), (2, 2, 1), (2, 1, 2), (3, 0, 1), (2, 3, 0)]
       F2  Q >= 3 : False      F3  Q >= 3 : False      F5  Q >= 3 : False      F7  Q >= 3 : False
    P3 format [2, 1, 2]: Q >= 1 True, Q >= 2 False over F2, F3, F5, F7

(output condensed; 2.5 s in all.) Controls of the program:

    python3 audits/scripts/audit_r228_r229_r230_r235.py controls ./qfull
    F2 planted controls 4x4x3: agree with expectation on 20 of 20
    F3 planted controls 4x4x3: agree with expectation on 20 of 20
    F5 planted controls 4x4x3: agree with expectation on 20 of 20
    F7 planted controls 4x4x3: agree with expectation on 20 of 20
    F2, 3x3x2, q = 2: 300 tensors, C program = direct enumeration on 300, Q >= 2 for 224
    F3, 3x3x2, q = 2: 12 tensors, C program = direct enumeration on 12, Q >= 2 for 9

(planted: scrambled <3> padded to 4 x 4 x 3, expected 1; scrambled <2> padded, expected 0. Direct enumeration:
all pairs of 2 x 3 matrices, no projective reduction, no Rado condition.) In the r229 mode the same program
answers 'true' on 137 / 159 / 35 random tensors over F2 / F3 / F5, so it is not biased to 'false'.

Consequence recorded in the auditor revision of the proof file: Q(T_{prism-v0}) = 2 over F5 and F7 (Q >= 2 by
the matching), hence Q(T_prism) = 3 = nu over F5 and F7. This agrees with the author's two SAT models over F2
and F3. Limits: one AI-written program; the positive direction Q >= 2 of prism-v0 is by the matching, not by
the program (no side of length 2).

### For a later pass

- The same program can decide the 7-vertex factor-critical instances of round 966 that timed out over F3 if a
  side of the tensor equals nu + 1 = 4 (MAXQ = 4 is supported; cost grows like (number of projective points
  of F_p^{n_1}) choose 4). That is new data, a matter for the research session.
- Rounds 963, 964, 966: the scripts were not re-run.
