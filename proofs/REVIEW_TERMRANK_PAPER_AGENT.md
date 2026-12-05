# Referee report: "Subrank is at most the term rank in characteristic two"

File reviewed: `papers/term_rank_char2.tex` (141 lines, 6 pages compiled). It compiles cleanly with pdflatex in a scratch copy. The only warnings are two overfull hboxes, at source lines 67-68 and 101-102.

Classification: **G** = gap or mathematical/factual error; **E** = exposition, presentation or bibliography.

## 1. Summary of the paper

The paper defines the unsigned first hyperdeterminant P(S) of a q x ... x q tensor. It proves a Cauchy-Binet identity for P in every factor in characteristic 2 (Lemma 2.1) and deduces Q(T) <= BQ(T) <= pq(T) <= nu(supp T) for d-tensors over fields of characteristic 2 (Theorem 1.1, Proposition 3.2). The paper then gives:
- Q(T_G) = nu(G) for 3-coloured graph tensors (Corollary 4.1);
- a short proof of Q(W^{(+)k}) = k (Corollary 4.2);
- a classification of intersecting 3-partite families (Lemma 5.1);
- the exact subrank of 3-tensors with intersecting support, via the slice pencil of the "even cube" (Theorem 5.2);
- a limitations section showing that the parity parameter pq does not certify unsatisfiability on the SAT gadgets of the companion paper.

## 2. Overall verdict

**The mathematics is correct, but the paper needs a major revision of framing, literature and self-containment before arXiv submission.**

I checked every proof line by line and found no error in the core argument. This covers Lemma 2.1, the subrank and border-subrank deduction, Corollaries 4.1 and 4.2, Lemma 5.1 and Theorem 5.2. I also tested the identity numerically: unsigned P modulo 2 for d=3 with q=2,3, and the signed version for d=3,4 over Z (scripts in `/home/claude/scratch/ref/`). The main problems are these:

1. One headline claim of the abstract is false as stated (G1). The theorem in fact holds in **every** characteristic when d is even, by the classical invariance of Cayley's first hyperdeterminant. The new content is the odd-d case.
2. The paper does not compare itself with the bound Q(T) <= m(T) of the companion paper [Sub]. That bound holds over every field and is the immediate predecessor of this result (G2).
3. The limitations section rests on one computer example that lies outside the stated scope of the gadget construction it criticises. A short general argument closes this gap and strengthens the statement (G3).
4. Two literature statements and one bibliography entry are wrong (G4, E7).
5. arXiv blockers: no real author names, companion papers cited only as local archive paths, and no public URL for the code (B1-B3).

None of these affects the correctness of Theorem 1.1 for odd d in characteristic 2. Once they are fixed, the paper is a clean and correct short note.

## 3. Gaps and errors (G)

### G1. Even order: the theorem holds over every field, so "false whenever 2 is invertible" is wrong (abstract line 18; intro lines 26-32; Remark 2.2, line 63)

Use the signed hyperdeterminant Det(S) = sum over sigma_2..sigma_d of prod_k sgn(sigma_k) prod_i S[i, sigma_2(i), ..., sigma_d(i)]. The paper's own first-factor involution changes the sign by (-1)^{d-1}, so for **even** d the paired terms cancel in every characteristic. The injective terms give det A[:,J] (the factor sgn(pi)^{d-1} = sgn(pi)). Factors k >= 2 are fine in every characteristic for every d.

So for even d the Cauchy-Binet identity Det((A_1 (x) ... (x) A_d)T) = sum prod_f det A_f[:,J_f] Det(T[J]) holds over every field. This is Amanov-Yeliussizov, Prop. 3.6 (relative GL(n)^d invariance for even d), extended to rectangular A_f in the same way. With Det(<q>) = 1, the argument of Section 2 gives **Q(T) <= BQ(T) <= nu(supp T) for every even d over every field**. I confirmed the signed identity numerically for d=4 over Z (8/8 random instances), and confirmed that it fails for d=3 (0/8).

The F[Z/2] counterexample is consistent with this. For odd d >= 3, the tensor sum over x in {0,1}^d with |x| even of e_x equals (1/2)(f_+^{(x)d} + f_-^{(x)d}) when 2 is invertible, so it has Q = 2. Its support is intersecting because the complement of an even-weight word of odd length has odd weight. For even d, complementary even-weight words exist, so nu >= 2 and there is no contradiction.

**Required changes:**
- Restate the abstract and introduction along these lines: "for even d the bound holds over every field (a direct consequence of the classical invariance of Cayley's first hyperdeterminant); for odd d it holds in characteristic 2 and fails for every odd d >= 3 whenever char F != 2."
- Remove or qualify "The statement is false whenever 2 is invertible."
- Rewrite Remark 2.2 for general d. In characteristic != 2, the involution pairs terms of equal sign when d is odd and opposite sign when d is even. Say explicitly that the characteristic-2 lemma is new only in the first factor for odd d.
- The title may stay, but the first paragraph should make clear that the content is about odd order.

### G2. Missing comparison with the companion bound Q <= m(T) over every field (intro, Section 2)

[Sub], Theorem "det" (`papers/subrank_complexity.tex`, lines 22-29), already proves Q(T) <= BQ(T) <= m(T) for every order-(k+1) tensor over every field, using Cayley's first hyperdeterminant with one free factor. Here m(T) is the largest set of support cells pairwise distinct in all coordinates except one free coordinate. [Sub] (line 46) also already notes that the version with all coordinates constrained fails for F[Z/2] when char != 2.

The present theorem is exactly the statement that, in characteristic 2, the free coordinate can also be constrained. The paper never mentions this, so a reader cannot see what is new. It also matters for the corollaries:
- At order 3, m(T) is a bipartite matching number.
- For graph tensors, m(T_G) can exceed nu(G).
- The improvement from m to nu is precisely what gives Corollaries 4.1 and 4.2.

**Required change:** state the [Sub] bound in the introduction, explain that Theorem 1.1 strengthens it from m(T) to nu(supp T) in characteristic 2, and say why that matters at order 3.

### G3. The limitations example is outside the scope of the cited construction, and a general argument is available (Section 6, line 120; abstract, last sentence)

The construction of [Sub] (`subrank_complexity.tex`, line 145; also `partition_rank_hardness.tex`, line 278) is stated for **3-CNF formulas whose clauses have three distinct variables**. The example (x v x v x) ^ (~x v ~x v ~x) violates this. The parenthetical "(with repeated literals allowed, which the construction of [Sub] accommodates)" is asserted without proof. The tightness lemma and the colouring lemma of [Sub] would have to be rechecked for repeated variables. They probably go through, but that is the authors' burden.

The abstract's general claim ("does not separate satisfiable from unsatisfiable formulas on the standard gadgets") is supported only by this one computer instance (`experiments/s23/r958_pq.txt`, `r958_detail.txt`).

A short argument proves the claim for **every** formula in the construction, with arbitrary nonzero coefficients over any field of characteristic 2. I suggest replacing the example by it (or adding it):

> Let S be the set of even-position cells of every variable cycle. This is an independent set of the cell graph with |S| = t. Every cycle cell outside S has a value not used by S: a private value (non-attachment cells), or a clause edge whose clause cell is not in S (attachment cells). So the box of S consists of S together with the clause cells whose three attachments all lie in S. Let R be a transversal of this box, i.e. t cells pairwise distinct in each coordinate. R covers each of the t values of S exactly once in each coordinate. If R contained such a clause cell c, then its attachment a_i, which shares c's colour-i value, is not in R. But the two cycle-edge values of a_i occur only in a_i and its cycle neighbours, and those neighbours are not in the box. So these values are uncovered, a contradiction. Hence S is the unique transversal, P(T[box]) = prod_{s in S} T_s != 0, and pq(T_phi) >= t for every phi.

This also makes the abstract's claim precise. It is consistent with the computed instance: 13 box cells, exactly one transversal.

**Required change:** replace the single example (or supplement it) with this lemma and proof. Drop the unsupported "accommodates" remark, or prove it.

In the same paragraph, "matchings, which on these supports are independent sets of the cell graph and exceed t" should read "are at least t" (alternating classes). "Exceed" (strictly) is not shown.

### G4. False literature claim: subrank is not bounded above by analytic rank (line 22)

"it is bounded above by slice rank, geometric rank and analytic rank [Tao, ST, KMZ, DMZ]" is wrong for analytic rank. Over F_p one has AR(<1>) = 2 - log_p(2p - 1) < 1 (for example about 0.415 over F_2). So Q <= AR fails already for <1>. Only Q <= AR / c_p, or bounds up to constants, hold. DMZ is also not a source for any of these upper bounds.

**Required change:** say "slice rank [Tao, ST] and geometric rank [KMZ] (and, up to a constant factor depending on the field, analytic rank; cite Lovett, Discrete Analysis 2019, or similar)". Remove DMZ from this citation.

### G5 (minor). Definition 3.1: the "iff" needs downward closure of pq (line 72)

"pq(T) >= q iff some q x ... x q sub-box ... contains an odd number of transversals" needs this fact: if P(T[J]) != 0 for some q-box, then some (q-1)-box also has P != 0.

This follows from the Laplace expansion of P along the last first-factor index: P(S) = sum over j_2..j_d of S[q, j_2, ..., j_d] P(S with first index q and j_k removed in factor k), using reordering invariance in characteristic 2. Without it, the "iff" is only proved for "pq(T) = q exactly".

**Required change:** add this one-line Laplace expansion. Also say that over F_2 all nonzero coefficients equal 1, which is why P counts transversals mod 2.

## 4. Exposition (E)

- **E1. Lemma 2.1, "one factor at a time" (line 51).** The induction is not spelled out. Write P((A_1 (x) ... (x) A_d)T) = P((A_1 (x) I ...)X) with X = (I (x) A_2 (x) ... (x) A_d)T, which has format n_1 x q x ... x q. Then note X[J_1, :, ..., :] = (I (x) A_2 (x) ...)(T[J_1, :, ...]) and induct on the factors. Also point out that the one-factor lemmas need the other factors to have size q, since P is only defined for cubical formats.
- **E2. Line 58 notation.** The displayed formula writes X[i, ..., psi(i), ...] and drops sigma_l(i) in the other positions. Write X[i, sigma_2(i), ..., psi(i), ..., sigma_d(i)] with psi in position k.
- **E3. Theorem 5.2, slice pencil (line 115).** The displayed pencil [[lambda alpha, mu beta], [mu gamma, lambda delta]] is the pencil of slices along the **third** factor. Along the first factor the slices are diag(alpha, beta) and [[0, gamma], [delta, 0]]. The criterion (alpha beta gamma delta is a square) is the same either way, but say which factor is used. Also add the one-line justification of "concise 2x2x2 has Q = 2 iff the pencil has two non-proportional singular members": conciseness makes nonzero singular members rank one, and two independent rank-one slices force T to be equivalent to <2>. Drop "nonzero" in "nonzero square", since all coefficients are nonzero. In the theorem statement, say that the subrank is computed on the 2x2x2 box carrying the support.
- **E4. Theorem 5.2 proof.** "and two cells lie in a slice" is redundant, because subfamilies of size <= 2 of an even cube are contained in three-cell subfamilies. Also note that a full even cube is in neither a star nor a majority family, so the case split really is exhaustive.
- **E5. Lemma 5.1 (line 107).** "If any two distinct cells share at least two coordinates" means "if every two distinct cells ...". Rephrase. The classification is elementary but close to known structure results for intersecting 3-partite 3-graphs (tau <= 2; compare the tau = 2 nu extremal structures for Ryser's conjecture, e.g. Haxell-Narins-Szabo). Search for and cite a source, or say it is folklore.
- **E6. Corollary 4.1 and the open question (lines 34, 89, 123).** [PR], Theorem R143 (`partition_rank_hardness.tex`, line 397) proves Q = alpha(Gamma) over every field for supports of degree <= 2 with private values. For graph tensors this gives Q(T_G) = nu(G) over every field when G has maximum degree <= 2. Say "open for graphs of maximum degree >= 3" instead of "open". Also explain the triangle case: T_triangle is in a majority family, so Q <= 1 over every field by Theorem 5.2.
- **E7. Bibliography.**
  - [BILPS]: the title "Variety membership testing, algebraic natural proofs, and geometric complexity theory" is the arXiv:1911.02534 title. The SODA 2021 paper by the same five authors is "On the orbit closure containment problem and slice rank of tensors", Proc. SODA 2021, 2565-2584, doi:10.1137/1.9781611976465.152. Cite the SODA version under its own title (the arXiv number may be added as the full version). The NP-hardness of slice rank is stated in the arXiv abstract.
  - [AY]: published in Linear Algebra Appl. 656 (2023) 224-246, doi:10.1016/j.laa.2022.09.027. [Sub] already cites it this way; add it.
  - [CVZ]: J. Amer. Math. Soc. 36 (2023), no. 1, 31-79.
  - [KMZ]: Discrete Analysis 2023:1 is correct; add "25 pp."
  - [DMZ]: J. London Math. Soc. (2) 110 (2024), no. 2, e12963 is correct; add doi:10.1112/jlms.12963. Its non-additivity theorem is proved over algebraically closed fields; say so where it is cited.
  - [CY]: Q. Chen, K. Ye, arXiv:2506.16132 (2025) is correct. Its relevance is the confirmation of the maximal gap question of DMZ; say so.
  - [Strassen87]: add pages 406-443.
  - Line 22: "its asymptotic version is described by the asymptotic spectrum" is Strassen's duality (J. reine angew. Math. 384 (1988) 102-152). Cite Strassen 1988 (and 1991); CVZ constructs universal points.
  - [ST]: it is Tao's blog post with Sawin; author order "T. Tao, W. Sawin" is fine, but give the date (Aug. 2016).
  - Cite Cayley (1843 or 1845) for the first hyperdeterminant rather than only AY.
- **E8. AY's characteristic-p theorem.** AY Theorem 1.2 (Thm 4.5) shows that over characteristic p, Det(T) != 0 implies prank(T) >= n/(p-1). For p = 2 this is a characteristic-2 statement for all d, including odd d. Mention it next to the description of AY on line 32, which currently says only "their invariance results are for even order". The claims about AY Prop. 3.6 (even-d invariance) and Remark 3.4 (symmetry instead of skew-symmetry in direction 1 for odd d) are accurate.
- **E9. Corollary 4.2 and its context (lines 34, 97-98).** "known over every field" refers only to the unpublished companion [PR], Theorem R142. Say "proved over every field in [PR]" and, ideally, include its eight-line proof as a remark, since the paper uses it as context. The citation format "[PR, Theorem on sums of restrictions of W, Section ...]" is non-standard; use theorem numbers once [PR] is public. The F_2 example Q(W (+) A) = Q(A) + 2 rests on an exhaustive computation in [PR]; say so.
- **E10. Graph tensor definition (line 84).** State the parts explicitly. Part c consists of the vertices of colour c together with the private indices of the edges between the two other colours. Also state that "nonzero coefficients" are arbitrary.
- **E11. Section 2 heading and Theorem 1.1 for d = 2.** Note that for d = 2 the result is the classical rank <= term rank (P = per = det in characteristic 2), as a sanity check.
- **E12. Typesetting.** Fix the overfull boxes at lines 67-68 and 101-102. The macro `\sr` is defined but unused. The `question` environment uses remark style, which is acceptable.

## 5. arXiv blockers (B)

- **B1.** `\author{math-research archive}` (line 14). arXiv requires real author names, and affiliations are expected.
- **B2.** [PR] and [Sub] are cited as `papers/partition_rank_hardness.pdf` and `papers/subrank_complexity.pdf` of a private archive, with section titles instead of numbers. The paper relies on them for:
  - the gadget construction and t(phi) (Section 6);
  - Q(W^{(+)k}) = k over every field;
  - the W (+) A example;
  - NP-hardness of geometric rank for T_G;
  - the m(T) bound (G2).

  Either post the companion papers first and cite their arXiv identifiers and theorem numbers, or make Section 6 self-contained by giving the construction in one paragraph (it is short: [Sub], Appendix A).
- **B3.** "Scripts are in the folder experiments/s23 of the accompanying repository" gives no URL. Give a public repository link, or upload the scripts as arXiv ancillary files. Describe `r952_c598.py`, which is listed without a description. The scripts also depend on `../s22/r947_branch.py` through `exec` (`r958_pq.py`, lines 6-8), so that file must ship too.

## 6. Verification table

| Item | Status | How checked |
|---|---|---|
| Lemma 2.1, first factor (involution, injective terms) | correct | line by line; numerics mod 2, d=3, q=2,3 |
| Lemma 2.1, factors k >= 2 | correct (valid in every characteristic) | line by line |
| Subrank deduction (transversal gives nu) | correct | line by line |
| Proposition 3.2 (border) | correct | homogeneity of P; Lemma 2.1 over F(eps) |
| Definition 3.1 "iff" | needs Laplace monotonicity | G5 |
| Even d, all fields | **true** (paper implies false) | signed identity, d=4 over Z, 8/8; fails for d=3, 0/8 |
| Corollary 4.1 | correct | private indices give induced matchings; nu(supp) = nu(G) |
| Corollary 4.2 | correct | supp W intersecting; superadditivity |
| Lemma 5.1 | correct | full case analysis rechecked |
| Theorem 5.2 | correct (pencil taken along 3rd factor) | E3 |
| Section 6 example (26 cells, t=12, nu_ind=11, unique transversal) | matches script output | `r958_pq.txt`, `r958_detail.txt` |
| Section 6 general claim | unproved as stated; general proof given above | G3 |
| AY claims (Prop 3.6, Rem 3.4) | accurate; Thm 1.2 (char p) omitted | arXiv:2107.08864 PDF |
| DMZ non-additivity | accurate (alg. closed field) | JLMS 110 (2024) e12963 |
| CY | accurate bib data | arXiv:2506.16132 |
| BILPS | wrong title/venue pairing | E7 |
| "Q <= analytic rank" | false | G4 |

## 7. Required changes, in priority order

1. G1: restate the abstract, intro and Remark 2.2 (even d holds over all fields; the failure is for odd d only).
2. G2: compare with the m(T) bound of [Sub].
3. G3: prove pq >= t on all gadgets, or remove the general claim; fix "exceed".
4. G4: fix the analytic-rank statement and the citations on line 22.
5. B1-B3: authors, public companion papers or a self-contained Section 6, code URL or ancillary files.
6. E7: fix the bibliography (BILPS title, AY journal, CVZ journal, Strassen pages and the Strassen 1988 citation).
7. G5 and E1-E6, E8-E12.
