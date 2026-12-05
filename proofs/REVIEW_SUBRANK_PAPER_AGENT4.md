# Referee report 4: papers/subrank_complexity.tex

Scope: the Parameterized complexity section (Prop. W1, Prop. fpt, the "Fixed thresholds" paragraph, Prop. fixedk and the text after it), Section 5.1 (sec:barriers), abstract and introduction, cross-references, bibliography, arXiv readiness. The source compiles cleanly (two pdflatex passes, 27 pages, no undefined references, no overfull boxes). The PDF in the repository is not byte-identical to a fresh build, probably only because of timestamps. Rebuild it before posting anyway.

## Verdict

Every mathematical claim in the scope is correct, or correct once a gap is closed: three gaps can be closed in one or two sentences each (C1–C3). Two statements claim more than is proved: the abstract on R/C at every order (A1), and "nor Lemma K" in the closed-bounds paragraph (B1). Notation in Section 3 clashes with the rest of the paper in several places. Prop. fixedk is too long: it should be split, and its two parenthetical "alternative" proofs should be dropped or moved into a remark. The bibliography entries I spot-checked are correct.

---

## Required fixes

### A1. The abstract overstates the R/C result (it is proved only at order 3)
The abstract says: "at every fixed order it is fixed-parameter tractable over finite fields (...) and also over R and C (by generic projection to format r^2 x r^2 x r^2 at order 3)". As written, R and C fall under "at every fixed order", but Prop. fixedk is stated and proved only for 3-tensors. There are two ways to fix this.

(a) Change the abstract. Replacement text:
> "...while at every fixed order it is fixed-parameter tractable over finite fields (time $q^{O(dr^d)}n^{O(d)}$), and at order $3$ also over $\mathbb R$ and $\mathbb C$ (by projection to format $r^2\times r^2\times r^2$);"

(b) Generalise the proposition, which is easy. For a d-tensor, the vectors $v_{i_1\dots i_{d-1}}=T(x^1_{i_1},\dots,x^{d-1}_{i_{d-1}},\cdot)$ are $k^{d-1}$ in number. The projection then goes to $\min(k^{d-1},n_f)$ in each factor, and the existential sentence has $dk^d$ variables and $k^d$ equations of degree $d$. Every step of the proof goes through unchanged, with $k^2$ replaced by $k^{d-1}$ and $N=6k^2$ by $N=2dk^{d-1}$.

### A2. Prop. fixedk does not say "order three"
The statement begins "Over every field, $Q_F(T)\ge k$ iff ... $k^2\times k^2\times k^2$". Order three is implicit only through the $(A,B,C)$ of the preceding paragraph. Replacement: "For order-three tensors $T$ over every field, ..." (or adopt the generalisation in A1(b)).

### A3. Prop. fpt: $n$ is undefined, and the threshold letter is inconsistent
- Prop. fpt states "time $q^{O(dk^d)}(kn)^{O(d)}$" without defining $n$. Add "where $n=\max_f n_f$".
- The abstract and Prop. W1 call the threshold $r$, but Props. fpt and fixedk call it $k$. In Section 2, $k$ means order minus one; in Cor. hard and the abstract's definition of $Q$, $q$ is the threshold, while in Prop. fpt $q$ is the field size. Proposal: use $r$ for the threshold throughout Section 3, as in the abstract and Prop. W1. The proof of Prop. fixedk already uses $r$ for a minor size and for a rank index; rename those to $\rho$ (or $s$) before switching.
- The abstract writes $n^{O(d)}$ where the proposition writes $(kn)^{O(d)}$. These agree because one may assume $k\le\min_f n_f$ (otherwise the answer is no). Either say so, or write $(rn)^{O(d)}$ in the abstract.

### A4. Notation clash: two different tensors are both called $T_G$
Prop. W1 defines $T_G$ for the independent-set reduction (order $m+1$). Section 5.1, under "Graph tensors", uses $T_G$ for the 3-coloured graph tensors of [PRH]. Rename the W1 tensor. Replacement in the proof of Prop. W1: "let $S_G=\sum_v e_{a_1(v)}\otimes\cdots\otimes e_{a_m(v)}\otimes e_v$ ... so $m(S_G)=\alpha(G)$ and Theorem 1 gives $Q(S_G)\le\alpha(G)$".

### B1. "Closed bounds": the reference is wrong, and "nor Lemma K in general" is not justified
- "By the remark above" points to the paragraph after Prop. acyclic. The only `remark` environment nearby is the computer-verification remark, a different statement. Replace with "By the observation after Proposition~\ref{prop:acyclic}".
- "...nor Lemma K in general": Lemma K is not an upper-bound statement. The ⟨2,2,2⟩ example shows that a border-valid version of Lemma K and a border-valid version of Lemma F cannot both hold on this class. It does not show which one fails, and it does not show that a closed bound cannot help prove Lemma K. Either delete the clause, or make it precise. Suggested replacement for the first sentence:
> "By the observation after Proposition~\ref{prop:acyclic}, no upper bound that also bounds border subrank can prove $Q=\nu_{\mathrm{ind}}$ on all tight supports of degree two (on the support of $\langle2,2,2\rangle$ such a bound is at least $3>2=\nu_{\mathrm{ind}}$)."

### C1. Prop. fixedk, deterministic projections: the Cauchy–Binet sketch is garbled
"the term of each $m$-subset of columns has a lowest monomial of positive weight" does not parse ("positive weight" means nothing here). Moreover, the minor to use is of size $\rho=\dim U\le m$, not $m$. The argument is correct; I checked it with weights. Replacement:
> "(take the first $\rho=\dim U$ rows of $V_t$ and a basis matrix $B$ of $U$; by Cauchy–Binet $\det(V_t[[\rho],:]B)=\sum_S\det V_t[[\rho],S]\det B[S,:]$, and the $S$-term, $S=\{s_1<\dots<s_\rho\}$, has lowest monomial $\pm\det B[S,:]\,t^{w(S)}$ with $w(S)=\sum_j(\rho-j+1)(s_j-1)$; the greedy basis $S^*$ is componentwise smallest among all $S$ with $\det B[S,:]\neq0$, hence the unique minimiser of $w$, so the determinant is a nonzero polynomial in $t$ of degree at most $(n-1)\rho(\rho+1)/2$)"

Also add "over a field of characteristic $0$", because the values $t\in\{0,\dots,D\}$ must be distinct. Also say that the algorithm enumerates all triples $(t_1,t_2,t_3)$. "Enumerating ... in each factor" reads as if the three choices could be made independently, but the good $t_1$ depends on $t_3$. There are $O(n^3k^{12})$ triples, which is still FPT.

### C2. Prop. fixedk, threshold 2 over R: "a multilinear map with partial images of dimension at most 1 has image in a line" needs a proof sentence
The statement is true, but it is not obvious: a span of rank-one maps need not have rank one. Suggested addition:
> "(Indeed $\varphi(p)$ lies in each partial image at $p$, so where $\varphi(p)\ne0$ every partial derivative of $\varphi$ at $p$ lies in $F\varphi(p)$; hence $p\mapsto[\varphi(p)]$ is locally constant on the open set $\{\varphi\ne0\}$, so $\varphi\wedge\varphi(p_0)$ vanishes on a nonempty open set and therefore identically.)"

I checked the rest of the k=2 argument and it is correct:
- the hyperdeterminant sign criterion for real 2x2x2 tensors;
- the restriction-to-a-plane argument (dependent rows of C give discriminant 0);
- Cauchy–Binet spanning L;
- the $K\cup(-K)$ argument;
- the converse;
- the example of C as an R-algebra.

### C3. Prop. fixedk, "generic projection": genericity is iterated
The proof chooses $\pi_3$, then fixes a witness of $(1\otimes1\otimes\pi_3)T$, then chooses $\pi_1$ generic depending on it, and so on. This proves "for generic $\pi_3$, then generic $\pi_1$ (depending on $\pi_3$), then generic $\pi_2$". It does not directly prove "a generic triple". Over an algebraically closed field the two are equivalent, by constructibility. Over R the good set is only semialgebraic. The algorithms use only the iterated form, so the cheapest fix is in the statement. Replacement:
> "Over an infinite field the same holds for linear projections $\pi_3,\pi_1,\pi_2$ of the factors to dimension $\min(k^2,n_f)$ chosen successively, each outside a proper Zariski-closed set depending on the previous choices."

### D1. Prop. fpt proof: undefined symbols
- $a^f_l$ is used but never defined. Add "where $a^f_l$ is the $l$-th row of $A_f$".
- "every set $S_j$ above meets the support": $S_j$ is never introduced. Replacement for the last sentence:
> "Let $D_j$ be an explicit $\varepsilon$-biased set in $\mathbb F_q^{k\times n_j}$ with $\varepsilon=q^{-k^d}/2$. At step $j$ the affine set of completions has codimension $c\le k^d$, so $D_j$ meets it with probability at least $q^{-c}-\varepsilon>0$. Hence enumerating $D_1\times\cdots\times D_{d-1}$ and solving for $A_d$ finds a witness whenever one exists."
- The test for $A_d$ ("diagonal vectors independent modulo the off-diagonal ones") is correct, but it is simpler just to solve the linear system $A_dM_d=U$.

I checked the rest: codimension $k\operatorname{rank}M_1\le k^d$, the character-sum bound $|\Pr_D[Mx=b]-q^{-c}|\le\varepsilon$ (the actual error is $(1-q^{-c})\varepsilon$), the $\mathbb F_q\to\mathbb F_p^{s}$ identification, and the running time. All correct. Note that AGHP is over $\mathbb F_2$ only, so write "[AGHP] for $p=2$, [AMN] for general $p$". Fixing $q$ in the statement is unnecessary, because the bound is explicit in $q$ (the problem is FPT in $k+q$).

---

## Recommended changes

### R1. Split Prop. fixedk (strongly recommended)
At present one proposition carries four results and a 25-line proof with two parenthetical alternative proofs. Suggested structure:
1. **Lemma (projection).** For order-3 tensors over any field, $Q(T)\ge k$ iff $Q(T')\ge k$ for some coordinate subtensor of format at most $k^2\times k^2\times k^2$. Over an infinite field, the same holds for successive generic projections (C3). Move the "Fixed thresholds" paragraph into its proof.
2. **Theorem (FPT over R and C).** Randomised (Schwartz–Zippel) and deterministic (Vandermonde, cf. [GR]) projection, then [Renegar, Thm 1.1].
3. **Proposition (threshold 2 over R).** The minor-space criterion. Put the C-as-R-algebra example right after it, as a remark.
4. Delete both parentheticals ("Without projections: ... an XP bound", and "Alternatively, after reducing only $n_3$ ... [GP] apply"). The XP aside is subsumed by item 2. The [GP] aside never says what it yields: with only $n_3$ reduced, the quadratic map has about $k^4+1$ target coordinates, so [GP] gives $n^{O(k^4)}$, worse than item 2. The sum-of-squares trick also works only over R. If you want to keep it, state the bound it gives, in a remark. If it is deleted, [GP] (and possibly [BPR]) become uncited and should be removed from the bibliography.

### R2. The introduction does not mention Section 3 or Section 5.1
The introduction ends with "This note records hardness results for subrank and the exact subrank of the 2x2 and 3x3 matrix multiplication tensors." The abstract has four items, and the introduction mentions only parts of (1) and (3). Suggested replacement for that sentence:
> "This note records NP-hardness and inapproximability of subrank at order four (Section 2), W[1]-hardness at unbounded order and fixed-parameter tractability at fixed order over finite fields, $\mathbb R$ and $\mathbb C$ (Section 3), the exact subrank of the $2\times2$ and $3\times3$ matrix multiplication tensors (Section 4), and a reduction of NP-hardness at order three to a deletion lemma, together with limits on the upper-bound methods (Section 5)."

### R3. Other notation clashes in Section 3
These are local but confusing:
- $m$ means $m(T)$ (Section 2), the number of edges (Prop. W1), the dimension in the ε-bias argument (Prop. fpt), and $m=k^2$ in Prop. fixedk.
- $M(c)$ (Prop. fixedk) collides with $M(x,z)$ (Section 4) and $M_1$ (Prop. fpt).
- $s$ is used for $q=p^s$, for the pencil variable, and for $s=t^2$ in the [GP] aside.

At least rename $m=k^2$ to $\mu$ (or write $k^2$), and $M(c)$ to $T(c)$ or $T_c$.

### R4. Barrier preamble: define $t(\varphi)$ directly
"where $t(\varphi)$ is the induced matching number in the satisfiable case" is imprecise, since $t$ is defined for every $\varphi$. Replace with "where $t(\varphi)=\sum_x2k_x$ (Appendix~\ref{app:r136}), which equals $\nu_{\mathrm{ind}}(Z(\varphi))$ exactly when $\varphi$ is satisfiable".

### R5. "Matchings in characteristic two": an undefined term
"the same unique-transversal box shows" uses a term defined only in [TR2]. Either add a pointer ("the box of [TR2, Section Limitations]") or give a half-sentence definition.

### R6. Abstract item (2): match the ETH statement exactly
"with an $N^{\Omega(r)}$ lower bound under ETH" should read "and has no $f(r)N^{o(r)}$ algorithm under ETH", as in Prop. W1.

### R7. Prop. W1: degenerate cases
If $G$ has no edges, the order is 1. Add "(we may assume $m\ge2$, e.g. by adding isolated edges on new vertices, which changes $\alpha$ by a known amount)", or just "for graphs with at least two edges".

### R8. Text after Prop. fpt
"Hardness at fixed order therefore requires growing thresholds" is fine. The sentence on the bipartite induced-matching encoding $\sum_{uv}e_u\otimes e_v\otimes e_u$ having subrank equal to the rank of the biadjacency matrix is correct (I checked both bounds), but a reader needs a reason. Add "(flattening gives $\le$; an invertible $\rho\times\rho$ submatrix gives $\ge$)".

### R9. Prop. cert
Correct. The appeal to promise problems is not needed for the proof. One sentence suffices: "$V$ would put 3-UNSAT in NP." Keep the [ESY] remark as context if you like.

### R10. Graph tensors paragraph
I checked the slice-deletion argument ($P=I-a e_{i_0}^*/a_{i_0}$ kills $a$ and fixes $e_i$ for $i\ne i_0$) and the Gallai reduction: both correct. The prism $C_3\times K_2$ has 6 vertices and is not factor-critical. Say why it is included (as a non-reduced example with $Q=\nu=3$).

---

## Optional
- O1. Add issue numbers to the bibliography entries: Renegar 13(3), GR 28(4), AGHP 3(3), AMN 18(2). Renegar's full title is "Part I: Introduction. Preliminaries. The geometry of semi-algebraic sets. The decision problem for the existential theory of the reals". Abbreviating it is acceptable.
- O2. [Renegar, Theorem 1.1] and [GP, Theorem 1.2, Corollary 1.6]: I could not check the theorem numbers (the full texts are paywalled). Confirm locally.
- O3. Prop. fpt holds for $d=2$ as well; "$d\ge3$" is only for interest.
- O4. After Prop. fixedk, "Over a finite field Proposition fpt is stronger" could be made concrete: the lemma alone gives only the XP bound $q^{3k^3}n^{3k^2}$.
- O5. "Fixed thresholds over other fields" is a run-in paragraph heading inside a section that has no subsections. Consider making it a subsection.

---

## Bibliography spot-checks (via web search and fetch)
| Entry | Status |
|---|---|
| Renegar, J. Symbolic Comput. 13 (1992) 255–299 | correct (issue 3; long subtitle, see O1) |
| Gabizon–Raz, Combinatorica 28 (2008) 415–440 | correct (issue 4). I could not confirm that the Vandermonde rank lemma appears in it ("cf." is appropriate) |
| AGHP, Random Structures Algorithms 3 (1992) 289–304 | correct (issue 3); over GF(2) only, see D1 |
| Azar–Motwani–Naor, Combinatorica 18 (1998) 151–171 | correct (issue 2); covers linear tests mod d, so it supplies the odd-$p$ case |
| Yang, arXiv:2405.11699 | correct: Jason Yang, "Fixed-parameter tractability of canonical polyadic decomposition over finite fields", 2024; parameters are the rank R and the field, for 3-tensors |
| Biaggi–Draisma–Eggleston, arXiv:2503.17273 | correct: "Real subrank of order-three tensors"; typical real subranks of small formats, and $P(Q=2)=\pi/4$ for Gaussian 2x2x2 |
| Grigoriev–Pasechnik, Comput. Complexity 14 (2005) 20–52, arXiv:cs/0403008 | correct |

## arXiv readiness
The mathematics in the reviewed parts is sound once C1–C3 are filled in. Before posting:
1. Make the fixes A1–A4, B1, C1–C3, D1.
2. Split Prop. fixedk (R1).
3. The author field reads "math-research archive". arXiv needs real author names.
4. [PRH] and [TR2] are cited as "math-research archive, papers/...pdf", which a reader cannot access. Post them first and cite their arXiv numbers, or make the cited facts self-contained. [TR2] carries the whole "Matchings in characteristic two" paragraph and the equality $Q=\nu$ in characteristic 2.
5. Rebuild the PDF from the final source.
