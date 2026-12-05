# Referee report (pass 3): papers/term_rank_char2.tex

"Subrank and term rank in positive characteristic", 8 pages (recompiled from source: 8 pages, no undefined references, one overfull hbox).

## Summary verdict

Section 5 is **correct**. Theorem thm:charp's proof checks line by line. Proposition prop:groupalg is correct, and I checked it by brute force (details below). The remark after prop:limit is mathematically right but badly written: it uses a parameter that is not defined in characteristic p > 2. Two items are required before arXiv: one stale sentence in the introduction and the remark. Neither is a mathematical error. The other items are wording, an overfull box, and the owner decisions still open from earlier passes.

## 1. Theorem thm:charp: correctness

- **Fibre groups.** G_phi = prod_j S_{m_j} acts on the right by sigma_k -> sigma_k o g. The action is free because it is free on sigma_2 already. Each summand is preserved: reindex i -> g(i) and use phi o g = phi. The sign changes by sgn(g)^{d-1} = 1 because d is odd. So N(phi) = |G_phi| * (sum over orbit representatives), and |G_phi| = prod m_j! is 0 in F exactly when some m_j >= p. Correct.
- **N(phi) = Det(Y_phi).** This holds by definition. The identity 1 = sum_phi prod_i A_1[i,phi(i)] N(phi) is the plain multilinear expansion in factor 1 and needs no hypothesis. Correct.
- **Lemma lem:CB in factors k >= 2.** The case k >= 2 of the proof of the lemma uses no hypothesis on d or the characteristic: the alternation comes from sigma_k, which carries a sign. The application is legitimate in factors d, d-1, ..., 2. At each stage the tensor has size q in every factor except the one being processed, and that is what (*) requires. Correct.
- **Extraction.** A nonzero term of Det(T_phi[:,J_2..J_d]) gives q support cells. They are distinct in coordinates 2..d (the sigma_k are bijections), and each first-coordinate value is used at most p-1 times (fibres of phi are smaller than p). So q <= nu^{(p)}_1. Reordering the factors is harmless because the hypothesis "d odd" is symmetric. Correct.
- **Border version.** The expansion and the factor-k>=2 identity hold over F(eps), which also has characteristic p. The left side is eps^{hq} + O(eps^{hq+1}) and the values Det(T_phi[:,J]) lie in F. Correct. This argument needs no algebraic closure. Note that the introduction says the [Sub] border bound is "over algebraically closed fields"; see R4.
- No gap found.

## 2. Proposition prop:groupalg: correctness

- **DFT.** A is symmetric, so B = A^{-T} = A^{-1} = m^{-1}(omega^{-kc}). The computed value m * delta_{i=k} delta_{j=k} is right. m is invertible and omega exists because m | p-1. I verified the identity numerically for (p,m) = (3,2), (7,6), (13,4), (13,6), (13,12).
- **Parity argument.** It is correct but compressed: sum_a a = 2 sum_a a forces sum_a a = 0, while sum_a a = m(m-1)/2 = m/2 (mod m). See R2.
- **Explicit partial transversal of size m-1.** Checked by hand and by script for m = 2, ..., 12 (even). Brute force gives nu = m-1 for m = 2, 4, 6.
- **nu^{(p)}_f = m.** Correct, and the upper bound is the format bound. For f = 3 the cells (a,a,2a) use each value of coordinate 3 exactly **twice**. The text says "at most m <= p-1 times", which is true but hides the point; see R2.
- **Caveat on "sharp".** Here the bound equals the trivial format bound m. The example proves that nu^{(p)} cannot be replaced by nu in characteristic p > 2. It does **not** show that the threshold p-1 is needed. Already for f = 3 a threshold of 2 gives m. See R1.

## 3. Remark after prop:limit

The mathematics is right. Because the box of S has a unique transversal, Det(T[box]) = +/- prod_{s in S} T_s over every field, whichever factor plays the role of "first". Injective phi (fibres of size 1 < p) give exactly the subtensor values. So the characteristic-p parameter is at least t for every choice of f. The wording has three problems:

- (a) hq is defined only "under the hypotheses of Theorem thm:main". The phrase "at least hq computed over F" is therefore undefined for odd d and p > 2.
- (b) The "finer parameter behind Theorem thm:charp" is never defined; it appears only in a parenthesis. It also needs a min over f.
- (c) "and so are min_f nu^{(p)}_f >= nu" is ungrammatical, and the point is trivial anyway: nu(Z(phi)) >= t because S is a matching.

The fix is in item Q2.

## 4. Consistency of title, abstract, introduction and body

- The title, the abstract and the "Odd characteristic" paragraph of the introduction agree with Section 5.
- **Stale sentence.** The introduction still says "Our contribution is the case of odd d in characteristic 2, via ...". That is no longer the only new result (Q1).
- "For p = 2 Theorem thm:charp is Theorem thm:main" is true only for odd d, the only d that thm:charp covers. Fine as stated, but see R3.
- Section 5 opens with "In characteristic p > 2", while the theorem says p > 0. This is consistent, because p = 2 is the case already done, but a reader may stumble. Optional.
- Prop:limit is stated "over a field of characteristic 2", but its proof works over every field. The remark then has to patch this (Q2).
- Novelty claims are reasonable:
  - Even d is attributed to Cayley / [AY, Prop 3.6].
  - Glynn is hedged ("may be contained in his work").
  - [AY, Thm 1.2] is described as the opposite direction.
  - The sentence about Glynn in Section 5 ("we do not know") is appropriately modest.
  - I did not re-verify the numbering [AY, Remark 3.4 / Prop 3.2 / Prop 3.6 / Thm 1.2]; earlier passes did.
- **Cross-references.** All resolve. The labels sec:charp, sec:proof and sec:limits are defined but never referenced, which is harmless.
- **Notation.** nu^{(p)}_f, T_phi, Y_phi and G_phi are introduced before use.
  - The letter p is overloaded: it is the characteristic, and in Section 6 it is also a cell ("majority family of a cell p", M(p), p = (a,b,c)). Now that p is the characteristic throughout Section 5, rename the cell (R5).
  - **More serious overload:** phi denotes both the map [q] -> [n_1] (Lemma CB, Section 5) and the 3-CNF formula (Section 7). The remark after prop:limit uses both in adjacent sentences ("maps phi ... t(varphi)"). The source does use \phi versus \varphi, so the typeset glyphs differ, but the clash is still confusing. Optional rename (O1).

## 5. Bibliography (spot-checked)

| Entry | Status |
|---|---|
| HP: Hall, Paige, Complete mappings of finite groups, Pacific J. Math. 5 (1955) 541-549, doi 10.2140/pjm.1955.5.541 | **Verified** (msp.org page: vol 5 no 4, pp. 541-549, that DOI) |
| Paige: A note on finite abelian groups, Bull. AMS 53 (1947) 590-593 | **Verified** (verbatim in the reference list of A. B. Evans, CMUC paper) |
| Glynn: The modular counterparts of Cayley's hyperdeterminants, Bull. Austral. Math. Soc. 57 (1998) 479-492 | **Verified** (Cambridge Core: vol 57 issue 3, pp. 479-492, DOI 10.1017/S0004972700031890). The abstract has format (n+1)^{r+2} in characteristic p, consistent with the text. Optional: add the DOI. |
| AY: LAA 656 (2023) 224-246; arXiv:2107.08864 | Title and arXiv number confirmed by search. Volume and pages not re-fetched in this pass; checked in pass 2 / response E7. |
| Maillet 1894 | **Not verified online** in this pass. The usual citation form is "Sur les carrés latins d'Euler, Assoc. Franç. Caen 23 (1894) 244-252". Recommend checking it against Dénes-Keedwell or the Evans monograph, or dropping it and citing Euler (1782) as the origin, as in Eberhard-Manners-Mrazović (arXiv:2003.01798). |

Attribution: the parity argument for cyclic groups goes back to Euler. Paige (1947) handles abelian groups. Hall-Paige (1955) gives the necessary condition for all finite groups. Citing all three for "cyclic groups of even order have no complete mapping" is acceptable. A precise version is in R2.

## 6. arXiv readiness

- The source compiles cleanly (two passes, 8 pages, no undefined references).
- **Overfull hbox of 19 pt at source line 101**, the display "1 = Det<q> = sum_phi ... , N(phi) = ..." in the proof of thm:charp. Fix in Q3.
- Blockers carried over from earlier passes (owner decisions, unchanged):
  - the author line "math-research archive" (B1);
  - [PR] and [Sub] cited as archive paths (B2);
  - no repository URL for the scripts (B3).
  arXiv will accept the file, but these should be settled before submission.
- The "Computations" paragraph lists no script for Section 5 (O2).

---

## Prioritised list

### Required

**Q1. Introduction, stale novelty sentence.** Replace
> Our contribution is the case of odd $d$ in characteristic $2$, via a Cauchy--Binet identity in every factor (Lemma~\ref{lem:CB});

with
> Our main contribution is the case of odd $d$ in characteristic $2$, via a Cauchy--Binet identity in every factor (Lemma~\ref{lem:CB}), together with its analogue for odd $d$ in odd characteristic (Theorem~\ref{thm:charp});

**Q2. Proposition prop:limit and the remark after it.** Make the proposition characteristic-free and define the parameter of Section 5 explicitly.

(i) Replace the statement of Proposition prop:limit with
> For every $\varphi$, every field $F$ and all nonzero coefficients on $Z(\varphi)$, the box of the $t(\varphi)$ even-position cells has $\Det(T[\text{box}])=\pm\prod_{s\in S}T_s\neq0$. In particular $hq(T)\ge t(\varphi)$ in characteristic $2$.

In the last line of the proof, replace "$\Det(T[\text{box}])=\prod_{s\in S}T_s\ne0$" with "$\Det(T[\text{box}])=\pm\prod_{s\in S}T_s\ne0$ (only one tuple $(\sigma_2,\sigma_3)$ contributes)".

(ii) Replace the paragraph "The argument uses only ... $\ge\nu$." with
> For $\mathrm{char}\,F=p>2$ let $hq^{(p)}(T)$ be the smallest, over the choice of the distinguished factor $f$, of the largest $q$ for which there are a map $\phi:[q]\to[n_f]$ with all fibres smaller than $p$ and $q$-subsets $J_g$, $g\ne f$, with $\Det(T_\phi[J_g:g\ne f])\ne0$. The proof of Theorem~\ref{thm:charp} shows $\BQ(T)\le hq^{(p)}(T)\le\min_f\nu^{(p)}_f(\supp T)$. Injective $\phi$ give subtensors, and the box of $S$ has a unique transversal whichever factor is distinguished, so $hq^{(p)}(T)\ge t(\varphi)$ as well. Trivially $\min_f\nu^{(p)}_f\ge\nu\ge t(\varphi)$, since $S$ is a matching.

(If thm:charp's proof is meant to establish $\BQ\le hq^{(p)}$, add one sentence at its end: "The proof gives the sharper bound $\BQ(T)\le hq^{(p)}(T)$ of Section~\ref{sec:limits}.")

**Q3. Overfull display (line 101).** Split it:
```
\[1=\Det(\langle q\rangle)=\sum_{\phi:[q]\to[n_1]}\ \prod_iA_1[i,\phi(i)]\ N(\phi),\]
where
\[N(\phi)=\sum_{\sigma_2,\dots,\sigma_d}\prod_{k\ge2}\sgn(\sigma_k)\prod_iY[\phi(i),\sigma_2(i),\dots,\sigma_d(i)].\]
```

### Recommended

**R1. Precise sharpness claim.** After "The theorem is sharp for every odd prime, with a gap over $\nu$:" add, after the proposition:
> The example shows that $\nu^{(p)}$ cannot be replaced by $\nu$ in odd characteristic. It does not show that the threshold $p-1$ is needed: for $f=3$ the cells $(a,a,2a)$ repeat each value only twice. Whether the bound holds with a threshold independent of $p$ is open.

Optionally add the threshold question to the final Question environment.

**R2. Proof of prop:groupalg, two clarifications.**
- Replace "use each value of coordinate $3$ at most $m\le p-1$ times" with "use each value of coordinate $3$ exactly twice, and $2\le p-1$".
- Replace "summing over $a$ gives $\sum_a a=2\sum_a a$, so $\sum_aa=m/2$ would vanish in $\mathbb Z/m$, which is false for even $m$" with "summing over $a$ gives $\sum_a a=2\sum_a a$, so $\sum_a a=0$ in $\mathbb Z/m$. But $\sum_a a=m(m-1)/2\equiv m/2\not\equiv0 \pmod m$ for even $m$."
- Optionally replace "This is the classical fact ..." with "This is the classical fact, going back to Euler, that cyclic groups of even order have no complete mapping~\cite{Maillet,Paige}; Hall and Paige~\cite{HP} extended the obstruction to all groups with a nontrivial cyclic Sylow $2$-subgroup."

**R3. Even d in thm:charp.** Add after the theorem: "For even $d$ the bound holds as well, by Theorem~\ref{thm:main}, since $\nu\le\nu^{(p)}_f$." This makes "interpolates" accurate for all d.

**R4. Border version in [Sub].** The introduction says [Sub] has the border bound "over algebraically closed fields". The characteristic-0 run of the Section 5 argument gives it over every field. Either add "(the argument of Section~\ref{sec:charp} removes this restriction)", or check that this is consistent with [Sub].

**R5. Rename the cell p in Section 6.** In the definition of the majority family and in the proof of thm:nu1, rename the cell p to $u$ (e.g. $M(u)$, $u=(a,b,c)$), so that p is only the characteristic.

**R6. Maillet entry.** Verify the bibliographic data (I could not confirm it online), or replace it with L. Euler, "Recherches sur une nouvelle espèce de quarrés magiques", Verh. Zeeuwsch. Genootsch. Wetensch. Vlissingen 9 (1782) 85-239 (E530).

### Optional

- **O1.** Rename the formula $\varphi$ in Section 7, e.g. to $\Phi$, so that it does not clash with the map $\phi$ in Sections 2 and 5.
- **O2.** Add a script for prop:groupalg to "Computations": DFT over F_p, nu(T_m) = m-1 by brute force, and the explicit partial transversal. A check like the one used for this review takes about 30 lines.
- **O3.** Add DOIs for Glynn (10.1017/S0004972700031890) and AY.
- **O4.** Remove the unused labels sec:proof, sec:charp and sec:limits, or reference them.
- **O5.** In the first paragraph of Section 5, write "In characteristic $p>2$ (the case $p=2$ being Theorem~\ref{thm:main})".
- **O6.** Owner decisions B1-B3 (author line, public companion papers, repository URL) remain open and are the real arXiv blockers.
