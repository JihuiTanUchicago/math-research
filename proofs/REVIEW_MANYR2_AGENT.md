# Review: replacing the "Many rank-2 groups" paragraph (Appendix B, Section app:B6)

Scope: `papers/subrank_complexity.tex`, Appendix B, paragraph `\emph{Many rank-$2$ groups.}` (line 367). Earlier reviews flagged it as asserted rather than proved: REVIEW_SUBRANK_PAPER_AGENT.md Issue 5.12, REVIEW_SUBRANK_FULL2_AGENT.md row B-5, and REVIEW_TOGGLE_AGENT.md Section 5 (cyc_r2).
No existing file was edited. The test script is `/tmp/revm2/manyr2.py`, plus a variant `/tmp/revm2/manyr2k.py` that adds one counter.

## Summary

- **The paragraph is true in substance, with one wrong statement.** A free walk from a value of `p` to a value of a child `r` through `o` (case W3 below) is called a "killer route". In general it is not one. It is a killer route only if the cell of `p` at its end also shares the other value of `x_r` directly. In the tests 2 of 10 such walks were killer routes at d = 3, and 7 of 158 in a d = 4 sample. The correct name is "the exceptional walk of Lemma B-walk at the child's value". With this name the argument goes through, because the child's `j`-cell is safe whichever way the walk is oriented.
- **The walk classification is proved below as Lemma `lem:B-many`(a).** It has four cases, W1, W2, W3 and W3m. The proof is short and uses only (D), (O), (S), the propagation lemma and linearity.
- **(b) is proved in a precise form.** Fix the rank-2 cells by (R1)-(R2). Then every part beside `p`'s edge acts for `p` like a one-group part:
  - its far end is a free end;
  - or it ends at the forced owner `o` pointing toward `p`.
  
  A rank-2 cell at a free end is never picked, except in one case: a killer sibling's `j`-cell at a direct share. There `p`'s own cell is its unpicked `j`-cell.
- **Requests on walks never compete.** A maximal free walk is requested only by the rank-2 values at its ends. With two rank-2 ends it is W1 or W2, handled jointly by B-G4, or W3/W3m, where only the parent's request is active.
- **New fact.** If `o_p` is typed, at most one maximal free walk from `p` reaches another rank-2 group. It is the walk through `o`.
- **Tests.** Every claim was checked at pattern level: d = 3 exhaustive, d = 4 and d = 5 under time limits. There were 0 violations in about 830,000 reduced patterns. The end-to-end check also passed everywhere. It asks for a perfect induced matching in which:
  - the off-cycle rank-2 groups follow (R1), killer exception included;
  - every typed group picks an admissible cell.

## 1. Lemma and proof (LaTeX, ready to paste)

The text below replaces line 367 (the `\emph{Many rank-$2$ groups.}` paragraph). The sentence at line 288 ("...which are treated as path components (Section~\ref{app:B6}, many rank-$2$ groups)") should then cite `Lemma~\ref{lem:B-many}(b)`. In B-cons(c), "Lemma~\ref{lem:B-seg} and the paragraph on many rank-$2$ groups" becomes "Lemma~\ref{lem:B-many}(a)". The lemma uses B-killer, B-G4 and B-killsib, so it is best placed directly after Lemma B-killsib, still inside app:B6. It does not depend on B-cons. B-cons(c) depends on it. There is no circularity: B-killer, B-G4 and B-killsib(a) use only B-walk, B-share and B-struct.

```latex
\begin{lemma}[many rank-$2$ groups]\label{lem:B-many}
Let $p\in P$ lie off the owner cycles, $o=o_p$, and fix the cells of all rank-$2$ groups other than $p$ by (R1)--(R2).
\begin{itemize}\setlength\itemsep{0pt}
\item[(a)] Let $\omega=a-g_1-v_1-\dots-g_k-a''$, $k\ge1$, be a walk of free typed groups of one type from a value $a$ of a cell
$u$ of $p$ to a value $a''$ of a cell $u''$ of $p''\in P\setminus\{p\}$. Then the $g_t$ are distinct, lie in $\{o,o_{p''}\}$, and
exactly one of the following holds:
 (W1) $k=1$, $g_1=o=o_{p''}$ is typed ($p,p''$ siblings), and $a,a''$ are exactly on $e_{j_p}=e_{j_{p''}}$, so $u,u''$ are the $j$-cells;
 (W2) $k=2$, $\omega=a-o_{p''}-v_1-o-a''$ with $o\ne o_{p''}$ both typed, $\operatorname{supp}a=\{j_p\}$,
      $\operatorname{supp}v_1=\{j_p,j_{p''}\}$, $\operatorname{supp}a''=\{j_{p''}\}$ ($u,u''$ the $j$-cells);
 (W3) $k=1$, $g_1=o$ typed, $o_{p''}=p$, $\operatorname{supp}a=\{i_p,j_p\}$ and $a''$ is exactly on $e_{i_p}$ ($u''$ is the $j$-cell of the child $p''$);
 (W3$'$) the mirror image of (W3): $g_1=o_{p''}$ typed, $o_p=p''$, $a$ exactly on $e_{i_{p''}}$ ($u$ the $j$-cell of $p$),
      $\operatorname{supp}a''=\{i_{p''},j_{p''}\}$.
In all cases $p''$ lies off the owner cycles. (W1), (W2) are the walks of Lemma~\ref{lem:B-G4}; (W3) and (W3$'$) are the
exceptional walk of Lemma~\ref{lem:B-walk} at the value of the child's $j$-cell (a killer route of Lemma~\ref{lem:B-killer}
exactly when $u$ also shares the other value of $u''$). If $o$ is typed, (W3$'$) does not occur, $\omega$ contains $o$ and lies
in the graph of $o$'s type, and at most one maximal free typed walk from a value of $p$ reaches a value of another rank-$2$ group.
\item[(b)] Let $o$ be typed, and let $L$ be a part beside $p$'s edge in $H_c'$ (dually $H_b'$): the maximal sequence of typed
edges of the component starting at a value $a$ of $p$, away from $p$'s edge, that stops at a path end, at the other value of
$p$ (a cycle of Lemma~\ref{lem:B-toggle}) or at a value $a''$ of a cell $u''$ of a rank-$2$ group $p''\neq p$.
 (b0) If $L$ is empty, i.e.\ $a$ is a value of a cell $u''$ of $p''\in P$, then either $u''$ is unpicked, or $p''$ is a sibling
      that takes its $j$-cell $u''$ by the killer rule, $u$ is the $j$-cell of $p$, and $p$ takes its non-$j$-cell.
 (b1) If $L$ ends at $a''$ and all its groups are free, $L$ is a walk of type (W1), (W2) or (W3), and $u''$ is unpicked.
 (b2) If $L$ contains forced groups $f_1,\dots,f_m$ (in order from $a$), then: if $f_1$ points toward $p$, $f_1=o$; no $f_s$
      points toward $f_{s+1}$ while $f_{s+1}$ points toward $f_s$; if $L$ ends at $a''$ and $f_m$ points toward $a''$, then
      $f_m=o_{p''}$, $u''$ is the $j$-cell of $p''$, and $u''$ is unpicked. Hence the groups of $L$ beyond $f_1$ have an
      orientation, independent of the choices between $a$ and $f_1$, that respects the picks of all rank-$2$ groups and
      orients every free run ending at a rank-$2$ value whose other end is a forced group pointing away from it, away from
      that value.
 (b3) Consequently, for the orientation problem of $p$ every part is a path of free typed groups from $a$ whose far end is
      either \emph{free} (a value at which no cell outside the part is picked: a path end, a cell of the other type that
      vanishes, a forced group pointing away from $p$, or an unpicked rank-$2$ cell) or the forced group $o$ pointing toward $p$;
      parts with an empty free run ending at a killer sibling's picked $j$-cell are the case (b0).
 (b4) Every free typed group lies on exactly one maximal free walk, and its orientation is requested only by the rank-$2$
      values at the ends of that walk. If both ends are rank-$2$ values, the walk is (W1) or (W2), oriented by
      Lemma~\ref{lem:B-G4}, which keeps both $j$-cells safe, or (W3)/(W3$'$), where only the parent $p$ requests an
      orientation and the child's $j$-cell is safe under either orientation (Lemma~\ref{lem:B-killer}(d) without a killer,
      Lemma~\ref{lem:B-killsib}(b) with one). So the requirements of different rank-$2$ groups never compete for a walk.
\item[(c)] Lemmas~\ref{lem:B-onepath}--\ref{lem:B-cross} use, about the parts beside $p$'s edges, exactly:
 (P1) each part is a path of typed groups of the graph's type whose far end is free, or the component is a cycle whose other
      edges are typed (Lemma~\ref{lem:B-toggle});
 (P2) a forced group pointing toward $p$ with only free groups between it and $p$ is $o$;
 (P3) two forced groups of a part with only free groups between them never point at each other;
 (P4) a typed group sharing a value of $p$ across type is $o$ (Lemma~\ref{lem:B-share}(a));
 (P5) the orientation of each part that they request (away from $p$, or with every group covering its value on the side of
      a given value) is not requested by any other rank-$2$ group, except on walks (W1), (W2), where Lemma~\ref{lem:B-G4}
      replaces the request by a joint choice that keeps the $j$-cells safe.
(b3) gives (P1)--(P3), and (b4) gives (P5).
\end{itemize}
\end{lemma}

\begin{proof}
(a) \emph{Path.} $H_c$ has maximum degree $2$, and $a$ lies in $u$ and in at most one other cell, so a walk from $a$ that does
not reuse a group never returns to $a$; the $g_t$ are distinct and the indices $I_t=i_{g_t}$ are distinct (S).
\emph{Groups.} For a free typed group the vectors at its two values agree outside its index, and one of them contains it ((O),
(D)). Since $I_t$ is changed only when crossing $g_t$, it lies in $\operatorname{supp}a$ or in $\operatorname{supp}a''$, hence in
$S_p\cup S_{p''}$; $I_t\ne i_p,i_{p''}$, so $g_t\in\{o,o_{p''}\}$ and $k\le2$ (Lemma~\ref{lem:B-seg}). All $g_t$ are typed and
all vectors of rank-$2$ cells are nonzero (Lemma~\ref{lem:B-struct}).
\emph{$k=1$, $g_1=o$.} Then $R:=\operatorname{supp}a\setminus\{j_p\}=\operatorname{supp}a''\setminus\{j_p\}\subseteq\{i_p\}\cap S_{p''}$.
If $i_p\in S_{p''}$, then $i_p=j_{p''}$ (as $i_p\ne i_{p''}$), so $o_{p''}=p$, $S_{p''}=\{i_{p''},i_p\}\not\ni j_p$ ($j_p=i_o$ is
the index of a typed group), hence $\operatorname{supp}a''=R=\{i_p\}$; one of $a,a''$ contains $j_p$, so $\operatorname{supp}a=\{i_p,j_p\}$:
this is (W3). Otherwise $R=\emptyset$, $\operatorname{supp}a=\operatorname{supp}a''=\{j_p\}$, and $j_p\in S_{p''}$, $j_p\ne i_{p''}$,
so $j_p=j_{p''}$, $o_{p''}=o$: this is (W1).
\emph{$k=1$, $g_1=o_{p''}\ne o$.} Exchange $p,p''$: (W1) would need $o_{p''}=o$, so this is (W3$'$).
\emph{$k=2$.} $o\ne o_{p''}$ are both typed, so $j_p\ne j_{p''}$, $j_p,j_{p''}\notin\{i_p,i_{p''}\}$, $j_{p''}\ne i_p$
($o_{p''}\ne p$) and $j_p\ne i_{p''}$. In the order $a-o-v_1-o_{p''}-a''$:
$\operatorname{supp}v_1\setminus\{j_p\}=\operatorname{supp}a\setminus\{j_p\}\subseteq\{i_p\}$ and
$\operatorname{supp}v_1\setminus\{j_{p''}\}\subseteq\{i_{p''}\}$, so $\operatorname{supp}v_1=\emptyset$ and the cells at $v_1$
vanish, against freeness. In the order $a-o_{p''}-v_1-o-a''$: $j_{p''}\notin S_p$, so $j_{p''}\notin\operatorname{supp}a$ and
$j_{p''}\in\operatorname{supp}v_1$; likewise $j_p\in\operatorname{supp}v_1$, $j_p\notin\operatorname{supp}a''$; and
$\operatorname{supp}v_1\setminus\{j_p,j_{p''}\}=\operatorname{supp}a\setminus\{j_p\}=\operatorname{supp}a''\setminus\{j_{p''}\}\subseteq\{i_p\}\cap\{i_{p''}\}=\emptyset$.
This gives the supports of (W2), so $u,u''$ are the $j$-cells (Lemma~\ref{lem:B-struct}(S3)).
\emph{Cycles.} In (W1), (W2), (W3$'$) the group $p''$ has a typed owner, so it is not a cycle group (on an owner cycle
every owner is rank $2$); in (W3) $o_{p''}=p$ is off the owner cycles, hence so is $p''$.
\emph{Exceptional walks.} In (W3) the vector at $a''$ is exactly $e_{i_p}$, with no typed index, and the walk from $a''$ is
the single group $o_{p}$ with $S=\{i_p\}$: the exceptional case of Lemma~\ref{lem:B-walk}. It is a killer route iff $u$ is the
$i$-cell and shares the other value of $u''$ (definition in Section~\ref{app:B0}).
\emph{Typed owner.} If $o$ is typed, (W3$'$) needs $o_p=p''\in P$: impossible. (W1)--(W3) contain $o$, so they lie in
the graph of $o$'s type. Since $o$ is one edge of one graph, it lies on one maximal free walk, which has at most two ends.

(b0) By Lemma~\ref{lem:B-share}(b), $p''=o_p$ (excluded, $o$ typed), $p''$ is a child of $p$ (then $u''$ is its $j$-cell;
$p''$ has the rank-$2$ owner $p$, so it has no killer, takes its non-$j$-cell, and $u''$ is unpicked), or a sibling ($u,u''$
the $j$-cells), or $S_p=S_{p''}$ (a $2$-cycle, excluded). For a sibling, $p''$ has a typed owner, so it is off the cycles and
takes its non-$j$-cell unless it has a killer; then $p$ has none (Lemma~\ref{lem:B-killsib}(a)) and takes its non-$j$-cell,
and $u$ is protected by Lemma~\ref{lem:B-killsib}(c).

(b1) $L$ is a free walk as in (a); (W3$'$) is excluded since $o$ is typed. In (W3), $u''$ is the $j$-cell of the child $p''$
(off the cycles, rank-$2$ owner, no killer by Lemma~\ref{lem:B-cons}(a)), so $p''$ takes its non-$j$-cell. In (W1), (W2),
$u''$ is the $j$-cell and $p''$ has the typed owner $o''=o_{p''}$. A killer of $p''$ would need the edge of $o''$ to join a
value of the $i$-cell $w''$ of $p''$ to a value of a child's $j$-cell $x_{r''}$. But the edge of $o''$ is $(a,a'')$ in (W1)
and $(a,v_1)$ in (W2). Each value lies in at most two cells: $a$ lies in $u\in p$ and in a cell of $o''$, $a''$ lies in
$u''\neq w''$ (Lemma~\ref{lem:B-struct}(S3)) and in a cell of $o''$, and $v_1$ lies in two typed cells. Here $p\ne p''$ and
$p\ne r''$, because $o_p$ is typed. So no endpoint of the edge of $o''$ is a value of $w''$ or of $x_{r''}$, and $p''$ has no
killer. So $p''$ takes its non-$j$-cell, and $u''$ is unpicked. The same argument for $p$ shows that $p$ takes its non-$j$-cell
$\bar u$.

(b2) If $f_1$ points toward $p$, Lemma~\ref{lem:B-prop} along the free groups between $f_1$ and $a$ gives
$i_{f_1}\in\operatorname{supp}a\subseteq S_p$, so $i_{f_1}=j_p$ and $f_1=o$. Two forced groups pointing at each other across
free groups are impossible. The index of the first propagates into the admissible vector of the second, which is supported in
$\{i_{f_{s+1}},r'\}$ with $r'$ the index of a group of the other type (Lemmas~\ref{lem:B-prop}, \ref{lem:B-rankone}(3)).
If $f_m$ points toward $a''$, then likewise $i_{f_m}\in\operatorname{supp}a''\subseteq S_{p''}$, so $f_m=o_{p''}$ is typed and
$p''$ is off the cycles. Then:
\begin{itemize}\setlength\itemsep{0pt}
\item $\operatorname{supp}a''\subseteq\{j_{p''},r,i_{g_1},\dots\}\cap S_{p''}$, as in the proof of Lemma~\ref{lem:B-cons}(b)
(one-sided case), so $a''$ is exactly on $e_{j_{p''}}$ and $u''$ is the $j$-cell.
\item A killer of $p''$ would need the edge of $o_{p''}$ to join a value of $w''$ to a value of $x_{r''}$. But one endpoint of
that edge is $a''$ (in $u''$ and $o_{p''}$) or a value shared with a free typed group. Neither lies in $w''$ or $x_{r''}$.
\item So $p''$ takes its non-$j$-cell, and $u''$ is unpicked.
\end{itemize}
Orientation beyond $f_1$: the forced groups are fixed; a free run between $f_s$ and $f_{s+1}$ is oriented as in
Lemma~\ref{lem:B-rankone}(3) (at most one of them points into it), and a final run between $f_m$ and $a''$ (or a path end) is
oriented away from $a''$ when $f_m$ points away from $a''$ (valid whatever $p''$ picks), and toward $a''$ when $f_m$ points
toward it (valid since $u''$ is unpicked). These runs meet the segment between $a$ and $f_1$ only through the fixed cell of $f_1$.

(b3) is (b0)--(b2): the segment between $a$ and the first forced group, or the whole of $L$ if there is none, is a path of
free groups; its far end is $f_1$ (pointing toward $p$ only if it is $o$), a path end, a vanishing cell of the other type (a
non-vanishing one would make the last cell bad, against freeness), or a rank-$2$ cell, which is unpicked by (b1).

(b4) $H_c$ and $H_b$ have maximum degree $2$, so the free groups through a given free group form a unique maximal path.
(R3) and Lemmas~\ref{lem:B-onepath}--\ref{lem:B-cross} request orientations only of walks starting at a rank-$2$ value, so only
the ends of that path can request. If both ends are rank-$2$ values, the end groups are off the cycles by
Lemma~\ref{lem:B-cycles}(a) (segments between cycle values have length $0$) or by (a), and (a) applies from an off-cycle end.
In (W1), (W2) Lemma~\ref{lem:B-G4} gives a joint choice keeping $u,u''$ safe. Its proof needs the other values of $u,u''$ to
be covered only through cross contact with the owner. This holds:
\begin{itemize}\setlength\itemsep{0pt}
\item the walk from that value lies in the graph not of $o$'s type, so it is not exceptional by (a), and B-walk orients it away;
\item $p$ is not one-sided there, because a group forced toward $p$ would be $o$.
\end{itemize}
In (W3) let $r=p''$, so $u''=x_r$. A value of $x_r$ is covered only directly by the $i$-cell $w$ of $p$, or by $o$ through
this walk (Lemma~\ref{lem:B-killer}(a)). If $o$ joins a value of $\bar w$ to $\beta$, and $w$ shares the other value $\alpha$
of $x_r$, then (S1) at $p$ puts $\bar w$'s vector at $\beta$'s coordinate on $\{j_p\}$. That contradicts
$\operatorname{supp}a=\{i_p,j_p\}$ from (a). So $x_r$ loses both values only through a killer:
\begin{itemize}\setlength\itemsep{0pt}
\item without a killer it is safe under both orientations of $o$;
\item with a killer, $p$ takes $\bar w$ and $\alpha$ is uncovered under both orientations (Lemma~\ref{lem:B-killsib}(b)).
\end{itemize}
So $r$ requests nothing. Finally, a free group on no walk from a rank-$2$ value is requested by nobody. Its maximal path ends at
path ends or forced groups and is oriented by Lemma~\ref{lem:B-rankone}(3).

(c) Lemma~\ref{lem:B-onepath} uses (P1) and (P3) to solve each part by Lemma~\ref{lem:B-rankone}, (P2) to show that both parts
cannot force toward $p$, and (P1)--(P3) for the interval of feasible uncovered vertices. Lemma~\ref{lem:B-nocross} uses (P2),
(P1) (the cycle case only through Lemma~\ref{lem:B-toggle}) and (P5) to leave the value of $\bar z$ uncovered.
Lemma~\ref{lem:B-cross} uses:
\begin{itemize}\setlength\itemsep{0pt}
\item (P4) for $y$;
\item (P2) on the $c_x$ side;
\item (P1) and (P5) to orient the $c_x$ side away from $c_x$.
\end{itemize}
When the $c_x$ side is a (W1)/(W2) walk at the $j$-cell $x$, Lemma~\ref{lem:B-G4} protects $x$ instead. Its case analysis
covers the cross contact: the cross-contact cell of $o$ is its cell at the other end of the walk, by linearity. None of the
three lemmas uses anything else about the parts.
\end{proof}
```

Note that in (W3') `p''` has a typed owner, because `g_1 = o_{p''}` is typed.

**Corrected replacement for the second sentence of the old paragraph** (if a short paragraph is kept as well):

> With other rank-2 groups, a maximal free typed walk from a value of `p` either ends as in the one-group case or reaches a value of `p''∈P`. Then it is (W1)/(W2) of Lemma B-G4, or the exceptional walk (W3) of `o` from `p` to a child's `j`-cell. That walk is a killer route only when the cell of `p` also shares the other value of that `j`-cell (Lemma `lem:B-many`).

## 2. Tests (pattern level, SAT)

Script `/tmp/revm2/manyr2.py`. It enumerates labelled supports as pairs of partial matchings, as in `r877_pat.py`, and keeps those that are linear, connected and tight and have a perfect induced matching. For each support it takes up to `K` reduced patterns (Z)(D)(O)(S) from SAT, blocking earlier ones. For each rank-2 group `p` off the owner cycles, each graph and each cell, it checks:

- **(a)** the maximal free typed walk from the value; if it reaches another rank-2 value it must be exactly W1, W2, W3 or W3' with the stated supports, and `p''` must be off the cycles;
- **(b1)** in W1, W2, W3 the end cell `u''` is not the (R1) pick of `p''` (structural killer test of `r877_rule.py`); in W1, W2 `p`'s own pick is not `u` either;
- **(b2)** the stretch through forced groups:
  - if the forced group nearest to `p''` points toward `a''`, it is `o_{p''}`, `u''` is `p''`'s `j`-cell, and `u''` is unpicked;
  - the forced group nearest to `p` pointing toward `p` is `o_p`;
- **(b0)** at a direct share with `p''` whose cell is picked, `p`'s cell is its `j`-cell, and `p` picks the other cell (for typed-owner `p`);
- **e2e** some perfect induced matching has:
  - every off-cycle rank-2 group on its (R1) cell, killer exception included;
  - every typed group on an admissible cell (non-vanishing, non-bad).

The counters count each walk once from each off-cycle end, so the W3 and W3m counts are equal. `multi` counts patterns in which some off-cycle `p` meets another rank-2 group through a direct share, a free walk or a stretch.

| run (command) | result line, as printed |
|---|---|
| `python3 /tmp/revm2/manyr2.py 3 all 50 1 480` (complete, 33 s) | `3 all 50 complete {'sup': 1240, 'pat': 56720, 'multi': 2570, 'walks': 204, 'W1': 184, 'W2': 0, 'W3': 10, 'W3m': 10, 'W3m_endpicked': 0, 'stretch_forced': 722, 'stretch_toward_end': 361, 'direct': 3161, 'direct_picked': 0, 'e2e_fail': 0, 'e2e_fail_multi': 0, 'bad': 0}` |
| `manyr2.py 4 all 5 1 500` | `4 all 5 stopped at time limit 500s {'sup': 48238, 'pat': 241190, 'multi': 1972, 'walks': 516, 'W1': 4, 'W2': 96, 'W3': 208, 'W3m': 208, 'W3m_endpicked': 0, 'stretch_forced': 1512, 'stretch_toward_end': 756, 'direct': 1542, 'direct_picked': 16, 'e2e_fail': 0, 'e2e_fail_multi': 0, 'bad': 0}` |
| `manyr2.py 4 3000000 20 2 500` (random) | `4 3000000 20 stopped at time limit 500s {'sup': 12719, 'pat': 254380, 'multi': 15133, 'walks': 418, 'W1': 96, 'W2': 60, 'W3': 131, 'W3m': 131, 'W3m_endpicked': 0, 'stretch_forced': 12966, 'stretch_toward_end': 6469, 'direct': 13664, 'direct_picked': 9, 'e2e_fail': 0, 'e2e_fail_multi': 0, 'bad': 0}` |
| `manyr2.py 5 10000000 3 3 500` (random) | `5 10000000 3 stopped at time limit 500s {'sup': 42416, 'pat': 127248, 'multi': 380, 'walks': 182, 'W1': 0, 'W2': 88, 'W3': 47, 'W3m': 47, 'W3m_endpicked': 0, 'stretch_forced': 213, 'stretch_toward_end': 105, 'direct': 329, 'direct_picked': 9, 'e2e_fail': 0, 'e2e_fail_multi': 0, 'bad': 0}` |
| `manyr2.py 5 10000000 10 4 500` (random) | `5 10000000 10 stopped at time limit 500s {'sup': 15262, 'pat': 152620, 'multi': 2112, 'walks': 110, 'W1': 8, 'W2': 48, 'W3': 27, 'W3m': 27, 'W3m_endpicked': 0, 'stretch_forced': 1514, 'stretch_toward_end': 746, 'direct': 2648, 'direct_picked': 0, 'e2e_fail': 0, 'e2e_fail_multi': 0, 'bad': 0}` |
| `/tmp/revm2/manyr2k.py 3 all 50 1 180` (adds the W3-is-killer counter) | `... 'W3': 10, 'W3m': 10, 'W3_killer': 2, ... 'bad': 0` (complete) |
| `manyr2k.py 4 3000000 20 7 180` | `... 'W3': 158, 'W3m': 158, 'W3_killer': 7, ... 'e2e_fail': 0, 'bad': 0` (stopped at 180 s) |

Totals: 0 violations of (a), (b0), (b1), (b2), and 0 e2e failures. About 832,000 patterns were checked in the five main runs. The d = 4 "all" run is partial: 48,238 of the 80,160 supports that `r899` saw with the pim filter. Every type W1, W2, W3, W3' occurs. Direct shares with a picked killer-sibling `j`-cell occur (`direct_picked` = 16, 9, 9), and in all of them `p`'s cell is its own unpicked `j`-cell, as (b0) states.

**Counterexample to the paragraph's wording, not to the lemma.** At d = 3, 8 of the 10 W3 walks are not killer routes; in the d = 4 sample, 151 of 158 are not. The paragraph's statement "it is a killer route" is false as written. The lemma's (W3) classification, and the fact that the child requests nothing under either orientation, are what the proof needs.

## 3. Remarks for the authors

1. Proof step (b4) for W3 uses (S1) to exclude the configuration "`o` joins a value of `\bar w` to `β` while `w` shares `α` with `x_r`". This step is only implicit in Lemma B-killer(a), and it should be stated there too.
2. (b0) is not in the old paragraph. It is the one place where another rank-2 group's pick does sit at a value of `p`: a killer sibling's `j`-cell. Distinctness holds because `p` takes its non-`j`-cell, and B-killsib(c) protects `p`'s `j`-cell.
3. The corollary "if `o_p` is typed, only the maximal walk through `o` can reach another rank-2 group" simplifies B-cons(c). It also explains why the cycles in REVIEW_TOGGLE's cyc_r2 count (282 at d = 4) are harmless. Such a cycle is split by the fixed rank-2 edges into parts covered by (b0)–(b2).
