# Second referee pass: "Subrank is at most the term rank in characteristic two" (revised version)

File reviewed: `papers/term_rank_char2.tex` (161 lines). The revision was checked against the first report `proofs/REVIEW_TERMRANK_PAPER_AGENT.md` and the response table `proofs/REVIEW_TERMRANK_RESPONSE_CLAUDE.md`. A scratch copy compiles cleanly with pdflatex (7 pages, no overfull boxes). The only warning is a hyperref "Token not allowed in a PDF string", caused by `$3$` in the Section 7 title. Scratch scripts are in `/home/claude/scratch/ref2/` (`cb.py`, `p61.py`). Nothing in the repository was changed apart from this file.

## Verdict

**Mathematically correct; accept.** I found no error in the new material: Lemma 2.1 with signs, Proposition 4.1, the downward closure of hq, Proposition 6.1, or the justification of Theorem 5.2. All five G items of the first report are resolved. There are **no required mathematical fixes**. The polish items listed below are optional. Still open are the arXiv blockers B1 to B3 (author line, public companion papers, code URL), which the response table marks as owner decisions.

## 1. Lemma 2.1 (signed Cauchy-Binet)

**Reduction to one factor ($*$).** The reduction is correct. One step deserves checking: after applying ($*$) in factor d, the tensor $X[\dots,J_d]$ equals $(A_1\otimes\cdots\otimes A_{d-1}\otimes I)(T[:,\dots,:,J_d])$. That tensor again has size q in every factor except the next one to be treated, so ($*$) applies to it.

**Factors $k\ge2$, any field and any d.** The expansion is correct, including the $\sigma_l(i)$ in every position (E2 is fixed).
- $D(\psi)$ is the determinant of the matrix with columns $A[:,\psi(i)]$, because $D(\psi)=\sum_{\sigma_k}\operatorname{sgn}\sigma_k\prod_i M[\sigma_k(i),i]$ with $M[r,i]=A[r,\psi(i)]$.
- If $\psi$ is not injective, two columns repeat, so $D(\psi)=0$ in every characteristic.
- If $\psi=\iota_J\circ\rho$, then $D(\psi)=\operatorname{sgn}(\rho)\det A[:,J]$. The remaining sum is the $\sigma_k=\rho$ part of $\Det(X[\dots,J,\dots])$ without $\operatorname{sgn}\rho$, so summing over $\rho$ restores the sign.
- No hypothesis on d or the characteristic is used. This is confirmed numerically below for d = 3 over $\mathbb F_5$, where the identity holds when only factors 2 and 3 are acted on.

**Factor 1.**
- The involution $\sigma_k\mapsto\sigma_k\circ(i\,i')$, applied simultaneously for all $k\ge2$, is fixed-point free.
- It preserves the product, because rows i and i' read the same slice $\phi(i)=\phi(i')$ and only their factors are exchanged.
- It changes the sign by $(-1)^{d-1}$. So the non-injective terms vanish exactly when d is even or 2 = 0.
- For injective $\phi=\iota_J\circ\rho$, reindex and set $\tau_k=\sigma_k\circ\rho^{-1}$. Then $\operatorname{sgn}\sigma_k=\operatorname{sgn}\tau_k\operatorname{sgn}\rho$, so $N(\phi)=\operatorname{sgn}(\rho)^{d-1}\Det(X[J,:,\dots])$.
- The outer sum is $\sum_\rho\operatorname{sgn}(\rho)^{d-1}\prod_i A[i,\iota_J\rho(i)]$. This is $\det A[:,J]$ for even d, and $\operatorname{per}=\det$ in characteristic 2. For odd d with 2 invertible it is $\operatorname{per}$, consistent with Remark 2.2.

Optional cosmetic point: the text says "substituting $\sigma_k\mapsto\sigma_k\circ\rho$". With the reindexing $i\mapsto\rho^{-1}(i)$, the natural substitution is $\sigma_k\mapsto\sigma_k\circ\rho^{-1}$ (or the reverse direction). The sign is the same either way.

**Numerical checks** (`cb.py`): random tensors and random rectangular $A_f$, comparing the full left and right sides.

| case | result |
|---|---|
| d=4, F_7, q=2, format 3x3x3x3 | 6/6 |
| d=4, F_5, q=2, format 3x2x4x3 | 6/6 |
| d=4, F_3, q=3, format 4x3x3x4 | 2/2 |
| d=3, F_2, q=2 and q=3 | 6/6, 6/6 |
| d=3, GF(4) (char 2, not prime), q=2 and q=3 | 6/6, 3/3 |
| d=5, GF(4), q=2 | 6/6 |
| d=3, F_5, only factors 2,3 acted on | 6/6 |
| control: d=3 over F_5 / d=5 over F_7 (all factors) | 1/6, 3/6 (fails, as it should) |
| Laplace expansion with sign prod_k (-1)^{q-j_k}: d=3 F_5, d=4 F_7, d=3 GF(4), q=3 | 5/5 each |

## 2. Proposition 4.1 ($E_d$, odd d)

The proposition is correct. Two words that differ in every coordinate are complements, and for odd d the complement of an even-weight word has odd weight, so $\nu(\operatorname{supp}E_d)=1$.

For the subrank: $f_+^{\otimes d}+f_-^{\otimes d}=2E_d$. The vectors $f_\pm$ are linearly independent when $\operatorname{char}F\ne2$, so $E_d$ is equivalent to $\langle2\rangle$, and $\operatorname{Q}\le2$ because the format is $2\times\cdots\times2$.

For d = 3, $E_3$ is the support $\{a+b+c\equiv0\}$, which is the structure tensor of $F[\mathbb Z/2]$ up to dualising the third factor.

I checked d = 3 to 7 by computer: for odd d no pair of support words is distinct in every coordinate, for even d such pairs exist, and the decomposition holds over $\mathbb F_5$.

## 3. Downward closure of hq and the $\mathbb F_2$ reading

Grouping the terms of $\Det(S)$ by $(\sigma_2(q),\dots,\sigma_d(q))=(j_2,\dots,j_d)$ gives $\operatorname{sgn}\sigma_k=(-1)^{q-j_k}\operatorname{sgn}\tau_k$, with $\tau_k$ the induced permutation of $[q-1]$. This is the stated expansion, valid over every field and for every d, and verified numerically above. A nonzero q-value therefore forces a nonzero (q-1)-value, which resolves G5.

Over $\mathbb F_2$, the terms of $\Det(T[J])$ correspond bijectively to transversals of the box: the cell in row $j^{(1)}_i$ determines every $\sigma_k(i)$. So "odd number of transversals" is correct.

## 4. Proposition 6.1 ($hq\ge t$ on every reduction instance)

I checked the proof against the construction of [Sub, App. A] and the builder `r925_acycgadget.py` / `r947_branch.py`. In that construction cells are vertices, and two cells share a value exactly when they are adjacent; the shared value is the coloured edge.

- **S is pairwise distinct in every coordinate.** Even positions on a cycle of even length $4k_x$ are pairwise non-adjacent. Cycle vertices are adjacent only to their two cycle neighbours and, for attachments, to a clause vertex. Private values are unique. So $|S|=t$ and S is independent.
- **The box is as described.** A cell outside S lies in the box only if all three of its values are edges incident to S. That rules out:
  - odd non-attachment cycle cells, which have a private value;
  - odd attachments (positions $4j+1$), whose clause edge joins two cells outside S.

  It leaves exactly the clause cells whose three attachments are all at even positions $4j$, i.e. clauses whose three literals are all negative. Each coordinate of the box has exactly t values.
- **The transversal is unique, including the delicate case.** That case is an attachment at an even position $4j$ whose clause cell c is in the box. If a transversal R contains c, the attachment a ∈ S that shares a value with c is not in R. The two cycle-edge values of a are used by S, and they occur only in a and in its neighbours at positions $4j\pm1$. Those neighbours are odd, are not clause cells, and are not in the box. So these values are uncovered, which contradicts the fact that R covers all t values of each coordinate. Hence R ⊆ S, so R = S, and $\Det(T[\text{box}])=\pm\prod_{s\in S}T_s\ne0$. (In fact this is nonzero over any field. Characteristic 2 is needed only for hq to be defined at d = 3.)

**Numerical check** (`p61.py`). I built 4401 random formulas with the repository builder, using a scratch copy of its source with `build` patched to also return the vertex names. About 60% of the formulas were multiset clauses (repeated variables allowed), about 40% had three distinct variables, and half were biased towards negative literals; the paper's 26-cell example was included. All 4401 passed, all with no colouring failures:
- S is pairwise distinct in every coordinate;
- the box equals S together with the clause cells whose three attachments lie in S;
- S is the unique transversal of the box.

Of these instances, 2527 had between 1 and 5 clause cells inside the box, so the delicate case is well exercised.

The sentence after the proposition, "$\nu\ge hq\ge t$", follows. The 26-cell example agrees with the counts in `r958_pq.py`: 6 occurrences give $24+2=26$ cells and t = 12.

## 5. Theorem 5.2

The justification is now complete and correct.

**The case split is exhaustive.**
- A full even cube lies in no star, since no value is common to all four cells.
- It lies in no majority family. Each coordinate value covers at most two of the four cells, so at most 6 agreements are available, but 8 are needed.
- Every three of its cells lie in $M$ of the antipode of the fourth (checked).

**The remaining cases are correct.**
- Star: slice rank 1, so Q ≤ 1.
- Majority family: the decomposition as an image of W is correct.
- Full even cube: conciseness makes every map in a restriction onto $\langle2\rangle$ invertible. Two non-proportional rank-one members of the third-factor pencil span the pencil. Their column vectors (and row vectors) are independent, again by conciseness, so they can be moved to $E_{11},E_{22}$.
- The pencil determinant is $\lambda^2\alpha\delta-\mu^2\beta\gamma$. In characteristic $\ne2$ its distinct roots are $\pm s$ with $s^2=\beta\gamma/(\alpha\delta)$. In characteristic 2 the polynomial is a square and has at most one root.

Optional: in "two rank-one matrices whose sum has rank two", add "(by conciseness)".

## 6. Status of the first report's G items

| Item | Status | Comment |
|---|---|---|
| G1 (even d over every field) | resolved | Theorem 1.1, Lemma 2.1 with signs, Remark 2.2, abstract and introduction are all consistent. The failure is stated only for odd d (Prop. 4.1). |
| G2 (comparison with Q ≤ m(T) of [Sub]) | resolved | Intro, line 26. It matches [Sub], Thm "det" and line 46, including "border version over algebraically closed fields". |
| G3 (general limitation argument) | resolved | Prop. 6.1 is proved for every formula (verified above), and "exceed" is gone. Optional residue: the phrase "which the construction admits with one attachment per occurrence" (line 138) is still asserted. It is harmless, because the 26-cell example only needs the instance to exist, and its induced matching number 11 is computed. "can be carried out (we built it by computer)" would be more precise. |
| G4 (analytic rank) | resolved | Now "up to a constant factor depending on the field", and DMZ was removed. Optional: add a citation for that statement (e.g. Lovett, Discrete Analysis 2019). |
| G5 (downward closure) | resolved | Laplace expansion and the $\mathbb F_2$ remark were added; verified above. |

The E items were spot-checked and are implemented: E2, E3, E4, E5, E6 (triangle case verified: the three cells lie in $M(u,v,w)$), E7 (BILPS SODA title, AY in LAA, CVZ in JAMS, Strassen 1988, Cayley 1843), E8, E9, E10, E11, E12. Minor leftovers from E7: "25 pp." for KMZ and the DMZ doi are not added. Both are trivial.

## 7. Optional polish (not required)

1. Abstract, last sentence: "so it does not give hardness of order-three subrank" is slightly broader than what is proved. Suggested wording: "so it cannot certify unsatisfiability on this reduction".
2. Lemma 2.1, factor 1: the direction of the substitution ($\rho$ vs $\rho^{-1}$), as noted in Section 1.
3. Wrap `$3$` in the Section 7 title in `\texorpdfstring` to silence the hyperref warning.
4. Possible remark on the literature (see Section 8). For invertible $A_f$, Lemma 2.1 says that in characteristic 2 the first hyperdeterminant is a relative $GL$-invariant for **every** d, including odd d. AY Prop. 3.2, which states that no normalised alternating invariant exists for odd d, rests on $\Delta(I)=-\Delta(I)$, an argument that needs characteristic $\ne2$. A one-sentence remark would place the lemma correctly.

## 8. Literature search: Cayley's first hyperdeterminant in positive characteristic

The search was brief, and I found nothing that anticipates Lemma 2.1 (Cauchy-Binet for the first hyperdeterminant in characteristic 2 at odd order) or the subrank bound.

- Amanov, Yeliussizov, "Tensor slice rank and Cayley's first hyperdeterminant", arXiv:2107.08864, https://arxiv.org/pdf/2107.08864
  - Prop. 3.6 (relative invariance) assumes d even.
  - Prop. 3.2 (no such function for odd d) is proved via $\Delta(I)=(-1)^d\Delta(I)$, which implicitly requires characteristic $\ne2$.
  - Remark 3.4 treats odd d with symmetry in direction 1.
  - Thm 1.2/4.5 concerns characteristic p (prank < n/(p-1) implies Det = 0).
  - The paper contains no statement on invariance in characteristic 2.

  The paper's citations of AY are accurate.
- A. Amanov, "Group and algebra hyperdeterminant", arXiv:2603.14378 (March 2026), https://arxiv.org/html/2603.14378. This works over $\mathbb C$ with d even. It mentions Cauchy-Binet and Laplace expansion as known properties but does not use them, and it says nothing about characteristic 2. It could be cited as a recent use of the first hyperdeterminant.
- "The modular counterparts of Cayley's hyperdeterminants", Bull. Austral. Math. Soc., https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/modular-counterparts-of-cayleys-hyperdeterminants/E73F48C4C3BD347C870C76F1C65A9A1D. The title is directly on topic (positive characteristic). **I could not open the full text**: the fetch needed an approval that was not given. I have not verified its content, authors or year. The authors should check whether it contains the characteristic-2 odd-order invariance before claiming novelty for Lemma 2.1 in factor 1.
- A. K. Narayanan, "Hyperdeterminants are hard in four dimensions", ECCC TR25-131, https://eccc.weizmann.ac.il/report/2025/131/download. This is about the Gelfand-Kapranov-Zelevinsky hyperdeterminant, not Cayley's first, so it is not relevant to the results.
- Other hits are background on the first hyperdeterminant, Latin hypercubes and Alon-Tarsi in characteristic 0. None of them is relevant to characteristic 2:
  - Amanov-Yeliussizov, "Fundamental invariants of tensors, Latin hypercubes, and rectangular Kronecker coefficients", https://ar5iv.labs.arxiv.org/html/2202.11059
  - https://arxiv.org/pdf/1106.5068
  - https://arxiv.org/pdf/1204.5276

## 9. Summary of required fixes

None mathematical. Before submission the following remain: B1 (author names), B2 (public companion papers or their arXiv numbers) and B3 (code URL or ancillary files). Optionally, check the Bull. Austral. Math. Soc. paper above for priority on the characteristic-2 odd-order invariance.
