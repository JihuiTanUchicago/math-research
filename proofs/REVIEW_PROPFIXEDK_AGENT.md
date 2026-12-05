# Referee report: paragraph "Fixed thresholds over other fields", Prop. prop:fixedk, following remark
(papers/subrank_complexity.tex, lines 56-67)

Verdict: the mathematics is correct and agrees with REVIEW_R231/R232/R233. The text needs several fixes. One is a notation clash, one is an undefined symbol, two steps are compressed past the point of being checkable, and the closing sentence is inaccurate. Required fixes are R1-R8; optional suggestions are O1-O5.

## Required fixes

**R1 (index clash).** In the proposition, `M(c)=\sum_kc_kT[:,:,k]` reuses the threshold k as the summation index. Replace it with
`M(c)=\sum_{l}c_lT[:,:,l]`.

**R2 (undefined v_ij; C under-described).** The paragraph defines only v_ii but then uses v_ij. Replace the second sentence with:
> A restriction $(A,B,C)T=\langle k\rangle$ is the same as vectors $x_i=A_{i,:}$, $y_j=B_{j,:}$ for which, with $v_{ij}=T(x_i,y_j,\cdot)$, the diagonal values $v_{11},\dots,v_{kk}$ are linearly independent modulo $W=\mathrm{span}\{v_{ij}:i\ne j\}$ (the rows of $C$ are functionals vanishing on $W$ and dual to the $v_{ii}$).

**R3 (projection step; item (a)).** "Preserves the witness" and "applied in each factor" are each one inference too short. The reverse direction is also missing. Replace the last sentence of the paragraph with:
> These $k^2$ vectors span a space $U$ of dimension at most $\min(k^2,n_3)$, so the projection onto some $\min(k^2,n_3)$ coordinates is injective on $U$; an injective map on $U$ keeps the $v_{ii}$ independent modulo $W$, so $x,y$ remain a witness for the projected tensor. Conversely a coordinate subtensor is a restriction of $T$.

Then in the proof replace "applied in each factor" with:
> applied to the third factor and then, since $Q$ is invariant under permuting the factors, to the first and the second.

**R4 (BPR citation; item (b)).** `\cite{BPR}` points to a whole 660-page book. Use `\cite[Ch.~13]{BPR}` and say which algorithm. The sentence is also simpler and more evidently correct if the existential sentence is the restriction equations themselves; no witness or minors are needed. Suggested text:
> Over $\mathbb R$, after clearing denominators, each of the at most $(n_1n_2n_3)^{k^2}$ subtensors $T'$ gives the existential sentence $\exists A,B,C\colon(A,B,C)T'=\langle k\rangle$: at most $k^3$ cubic equations in at most $3k^3$ variables with integer coefficients of bit size at most that of $T$. For fixed $k$ the number of variables, the number of equations and the degree are constants, so the sentence is decided in time polynomial in the bit size~\cite[Ch.~13, Algorithm~13.1 and its complexity theorem]{BPR} (or Renegar).

I have not checked the exact theorem number in the 2nd edition. Look it up, or cite Renegar, J. Symbolic Comput. 13 (1992), Part I, Theorem 1.1, which has precisely the bit-complexity statement. Also state the exponent: the result is XP, with time $(n_1n_2n_3)^{k^2}\cdot\mathrm{poly}(\text{bit size})$, and not FPT.

**R5 (GP route; item (c)).** As written it is not checkable:
- "$k^2n_3$ coordinates" is polynomial only after $n_3$ has been reduced to at most $k^2$. Write "$k^2\min(k^2,n_3)\le k^4$".
- The equations (vanishing minors) are dropped.
- The disjunction over r is not mentioned.
- The role of $s=t^2$ is not explained. GP needs the extra variable as a quadratic coordinate of the map, and $s\ge0$ is harmless because G is a sum of squares.

Suggested replacement:
> alternatively, after reducing only $n_3$ to at most $k^2$, the vectors $v_{ij}$ are the values of a bilinear map $\Phi(x,y)$ with at most $k^4$ coordinates, and the witness condition is a disjunction over $r$ of $F_r(\Phi)=0\ne G_r(\Phi)$, where $F_r$ and $G_r$ are the sums of squares of the $(r+1)$-minors of the off-diagonal columns and of the $(r+k)$-minors of all columns. Each disjunct is the zero set of $F_r(Y)+(sG_r(Y)-1)^2$ composed with the quadratic map $(\Phi(x,y),t^2)$, so~\cite[Theorem~1.2, Corollary~1.6]{GP}, with $D=\mathbb Z$, apply.

**R6 (k = 2 proof; item (d)).** The step from "$\Delta>0$ for some restriction" to "some $f_{A,B}$ indefinite" omits the plane-restriction argument. After "is positive." insert:
> The slice pencil of $(A,B,C)T$ is $f_{A,B}$ restricted to the row space of $C$, and a quadratic form is indefinite iff its restriction to some plane has positive discriminant.

Two further changes:
- Give the parenthetical a reason: "(a plane $K\cup -K$, $K$ the closed convex cone of its positive semidefinite forms, forces $K$ to contain a line, i.e. a nonzero form that is both positive and negative semidefinite)".
- Name the degenerate case: "so $L$ is $0$ or spanned by one semidefinite form".

The rest (the orbit $\{\Delta>0\}$, $\Delta$ = pencil discriminant, multilinearity, the Cauchy-Binet spanning, the multilinear lemma, the converse) matches R231 and is correct. One phrase is wrong: "hyperdeterminant, the discriminant of the slice pencil". They agree only up to the normalization $b^2-4ac$ of $\det(sS_1+tS_2)$; say "the discriminant of the binary quadratic form $\det(sS_1+tS_2)$ (Cayley's hyperdeterminant)".

**R7 (notation).** $Q_{\mathbb R}$ and $Q_{\mathbb C}$ are not defined anywhere in the paper. They first appear at line 62. Add "($Q_{\mathbb F}$ denotes subrank over $\mathbb F$)" at the first use.

**R8 (closing sentence; item (e)).** "the real analogue of the open inequality of Section~\ref{sec:barriers} is as open as the finite-field one" has two problems:
1. The inequality in sec:barriers, $Q(T_{Z(\varphi)})\le t(\varphi)-1$ for unsatisfiable $\varphi$, is not a finite-field statement. That section says it is open over every field.
2. $Q_{\mathbb R}\le Q_{\mathbb C}$, since a real restriction is a complex one. So the real inequality is implied by the complex one and is formally weaker, not equally open.

Replace with:
> Hardness over $\mathbb R$ through Theorem~\ref{thm:r136} would need $Q_{\mathbb R}(T_{Z(\varphi)})\le t(\varphi)-1$ for unsatisfiable $\varphi$ (Section~\ref{sec:barriers}); this is implied by the complex inequality and, like it, is open.

The reference to sec:barriers itself is appropriate, since that is where the inequality is stated.

## Mismatch with line 56 (item (g))
Line 56 says "For fixed $q$ and $r$ ... decidable in time $n^{O(qr^3)}$ ... so hardness at fixed order requires growing thresholds." Prop. prop:fixedk now supersedes this. Over $\mathbb F_q$, brute force on each constant-size subtensor gives time $(n_1n_2n_3)^{r^2}q^{O(r^3)}$: the exponent of n no longer depends on q, and the q-dependence is polynomial for fixed r. Either:
- add after the proposition: "Over $\mathbb F_q$ the first statement improves the bound $n^{O(qr^3)}$ above to $(n_1n_2n_3)^{r^2}q^{3r^3}$" (A, B, C are $r\times r^2$ matrices); or
- shorten line 56 and refer forward.

"For fixed order the question is open" is consistent with the new text, because it refers to hardness at growing thresholds. Consider changing it to "For fixed order and growing thresholds the question is open".

The heading says "other fields", but only $\mathbb R$ is treated. See O1.

## Bibliography (item (f))
- BPR: correct (2nd ed., Springer, 2006). Optionally add "Algorithms and Computation in Mathematics 10".
- BDE: arXiv 2503.17273 exists with the title "Real subrank of order-three tensors" (confirmed by search). Authors and year as given.
- GP: Comput. Complexity 14 (2005) 20-52 matches R232's reading, which also gives arXiv cs/0403008. Adding the arXiv number is optional.
- If R4's Renegar alternative is used, add a bibitem for it.

## Optional suggestions
- O1. Add a sentence on other fields. Over $\mathbb C$, or any algebraically closed field with rational input, the constant-size system is decided in polynomial bit time by effective Nullstellensatz linear algebra, so the same XP result holds. Over $\mathbb Q$ the first statement still reduces to constant size, but decidability of $Q_{\mathbb Q}(T)\ge k$ is not known, since it is an existential question over $\mathbb Q$.
- O2. State that the $k=2$ criterion is checkable in polynomial time by linear algebra: the rank of the span of the minors, plus the inertia of one rational form.
- O3. In the example, write the slices: $M(c)=\begin{pmatrix}c_1&c_2\\c_2&-c_1\end{pmatrix}$, $\det=-(c_1^2+c_2^2)$. Then "$Q_{\mathbb R}=1$" visibly follows from the proposition. "$Q_{\mathbb C}=2$" follows from $\Delta\ne0$ over $\mathbb C$.
- O4. Since R4 makes the GP route unnecessary, consider moving it to a footnote, or dropping it.
- O5. Note the trivial case $k=0,1$, where $U\ne0$ for $k\ge1$ (R233 §2). It is not needed in the paper.
