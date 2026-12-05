# Audit of papers/term_rank_char2.tex (against proofs/TERM_RANK_F2_CLAUDE.md)

## Pass 1, 2026-12-05 (audit run 40)

Audited file: papers/term_rank_char2.tex, 163 lines, last modified by commit b6251f7 (round 962); repository HEAD at
audit time b182ebc. Read completely. Scope: every proof in the paper, with attention to what the paper claims beyond
the notes audited in run 39 (the even-order case over every field, the general E_d, the downward closure of hq,
Proposition 7.1); the interface with the two companion papers; compilation; a partial citation check. Not in scope:
the author's scripts in experiments/s23 (independent ones were written); the statements quoted from the companion
papers were compared with their text but not re-audited here (Theorem R143 and Proposition R138 of
papers/partition_rank_hardness.tex, Appendix A of papers/subrank_complexity.tex).

### Findings by statement

**Lemma 2.1 (Cauchy-Binet for Det), new: even d over every field.** Rederived with signs.
- Factor k >= 2: S[i, ..., sigma_k(i), ...] = sum_j A[sigma_k(i), j] X[i, ..., j, ...], so D(psi) is the determinant
  of the matrix with columns A[:, psi(i)]; for psi = iota_J o rho it is sgn(rho) det A[:, J], and the rest is the
  sigma_k = rho part of Det(X[.., J, ..]) without sgn(rho). OK, any field, any d.
- Factor 1: composing all sigma_k with the transposition (i i') changes the sign by (-1)^(d-1) and keeps the
  product. Cancellation for even d (any characteristic) or characteristic 2. Injective phi = iota_J o rho: with
  tau_k = sigma_k o rho^(-1), N(phi) = sgn(rho)^(d-1) Det(X[J, ...]). OK.
- Reduction to one factor at a time: X[..., J_d] = (A_1 x ... x A_(d-1)) T[..., J_d] has size q in every factor but
  d - 1 after replacing A_(d-1) by the identity, so (*) applies again. OK.
- Test (mode cb): signed Det, rectangular formats, arbitrary q x n_f matrices: d = 2, 4 over F_3 and F_5, d = 3, 5
  over F_2: 0 mismatches; controls d = 3 over F_3, F_5 fail as they should (62 / 200, 123 / 200).

**Theorem 1.1, subrank part.** OK (as R226; the q cells of a nonzero term are pairwise distinct in every coordinate).

**Section 3 (hq, border subrank).** The expansion along the last index of the first factor is correct (sign
prod_k (-1)^(q + j_k)); test (mode expand), 500 instances, 0 mismatches. Proposition 3.2: Lemma 2.1 over F(eps),
Det homogeneous of degree q, Det(T[J]) in F. OK. Q <= BQ is the case h = 0. OK.

**Proposition 4.1.** OK (mode sharp). Q(E_d) <= 2 by the format, = 2 because f_+, f_- are independent when 2 is
invertible.

**Corollary 5.1 (graph tensors).** OK. Both directions of "distinct in every coordinate iff the edges are disjoint"
checked (a vertex and a private index in the same part are different indices). The sentence on maximum degree 2
agrees with Theorem R143 of the companion paper (values in at most two cells, every cell has a private value,
Q = alpha of the cell graph = nu(G)). The triangle example is correct: cells (u1, u2, p), (u1, p', u3), (p'', u2, u3)
lie in M(u1, u2, u3).

**Corollary 5.2.** OK. The sentence "Q(W + A) = Q(A) + 2" agrees with Proposition R138 of the companion paper
(Q(A) = 3, Q(W + A) = 5).

**Lemma 6.1.** Identical to Lemma A of the notes (audited in run 39).

**Theorem 6.2.** OK. MINOR (wording, not changed in the tex): in "two rank-one matrices whose sum has rank two" the
rank of the sum is not given a reason. It holds: the two matrices span the pencil; if their column spaces (or row
spaces) coincided, every matrix of the pencil would have rank <= 1, but the slice alpha E_00 + delta E_11 has rank 2.
The third-factor slices and the pencil determinant lambda^2 alpha delta - mu^2 beta gamma are correct (the notes use
first-factor slices; both give the criterion "alpha beta gamma delta is a nonzero square and char != 2").

**Proposition 7.1 (new; not in the notes).** Rederived from the description of Z(phi) given in the paper.
- An odd-position cycle cell has its two cycle-edge values in S (its neighbours are even) and a third value that is
  private or shared with a clause cell only. So the box of S = S and the clause cells with three even attachments. OK.
- A transversal has t cells and the box has t values per coordinate, so it covers every value. If it contains a
  clause cell c, an attachment a of c is excluded (shared value), and the two cycle-edge values of a are then
  covered by no cell of the box. OK. So Det of the box is, up to sign, the product over S.
- Remark: the argument does not use characteristic 2 (the hypothesis is only needed for hq to be defined).
- Test (mode limit): own builder of a support with the stated properties (cycle of 4 k_x cells, attachments at 4j or
  4j + 1, clause cells; every value in at most two cells, asserted); 300 random formulas, in each the box of S has
  exactly one transversal (193 of them have a clause cell in the box). Example (x|x|x)&(~x|~x|~x): 26 cells, t = 12,
  induced matching number 11 by exhaustive search. Agrees with the paper.

**Introduction.** "Q <= BQ <= m(T), border version over algebraically closed fields" and the F[Z/2] remark agree
with papers/subrank_complexity.tex (lines 22 to 46).

### Compilation

pdflatex (two passes, copy in a scratch directory): 7 pages, no error, no undefined reference or citation.

### Citations (partial check, by web search and one page fetch; not a full bibliography audit)

- Amanov, Yeliussizov, arXiv:2107.08864: exists with this title. Proposition 3.6 (relative invariance for even d)
  and Remark 3.4 (odd d: symmetric in direction 1) confirmed in the ar5iv rendering. Proposition 3.2 ("if d is odd
  there is no such function") matches by position. Theorem 1.2 and the journal data (Linear Algebra Appl. 656) were
  NOT confirmed by this session.
- Chen, Ye, arXiv:2506.16132: exists; its abstract says it confirms an open problem of Derksen, Makam, Zuiddam on
  the maximality of the gap of subrank under direct sum. Consistent with the paper's sentence.
- Glynn, Bull. Austral. Math. Soc. 57 (1998): exists with this title; content not read. The paper's own sentence
  ("may be contained in his work") is hedged; whether Lemma 2.1 in characteristic 2 for square formats is in Glynn
  decides the novelty claim and needs a human reader.
- Other entries not checked.

### Tests run

    cd audits/scripts
    python3 audit_term_rank_paper.py cb      # 0.3 s
    python3 audit_term_rank_paper.py expand  # 0.2 s
    python3 audit_term_rank_paper.py sharp
    python3 audit_term_rank_paper.py limit   # 0.4 s

(A first version of mode limit did not terminate because of an exponential backtracking in my own cycle colouring;
replaced by a memoised search. No result was recorded from the first version.)

### Verdict

Second AI audit: no gap found. One wording remark (Theorem 6.2). The tex file was not modified. Open for a human:
novelty against Glynn 1998 and the exact content of Amanov-Yeliussizov Theorem 1.2.
