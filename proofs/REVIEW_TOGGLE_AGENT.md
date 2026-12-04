# Review: Lemma B-toggle, gap G898 (B-nocross, both cycles), and the cycle cases of B-cross and B-killsib(c)

Paper: papers/subrank_complexity.tex, Appendix B (the same text, with the owner called q, is in
papers/partition_rank_hardness.tex, lines around 644-726). No existing file was edited.
New files: experiments/s22/r899_cycledir.py (test) and its outputs experiments/s22/r899_*.txt.

## Conclusion

G898 is closed: the configuration cannot occur. The proof needs only (D), (O), (S), Lemma B-prop and the
last claim of Lemma B-toggle. A stronger statement holds:

> **Cycle lemma.** Let p in P have owner o, and let C be a cycle of H_c' through the edge of p whose other edges
> are type-c groups. Then **o is of type c and lies on C.** Either C is free, and then C = {p, o}; or all forced
> groups on C point the same way round C, and the one nearest to p in that direction is o.
> The same holds dually in H_b'.

Consequences:
1. A cycle through p's edge (made of p and typed groups) exists only in the graph of o's type. So p's two edges
   never both lie on such cycles. The "both cycles" case of B-nocross is empty, and G898 goes away.
2. The cycle case of B-cross is correct once its first sentence is fixed. That sentence currently says "a forced
   group on the cycle is o", which is false as written.
3. The cycle exclusion in B-killsib(c) has the same gap as G898. It is closed the same way.

| Item | Verdict |
|---|---|
| Lemma B-toggle, free cycles (strict growth) | checked, correct; one sentence is loosely worded (see 1.1) |
| Lemma B-toggle, last claim ("forced group pointing toward p is o") | checked, correct; "points toward" needs to be defined (see 1.2) |
| B-nocross, gap G898 (both cycles, forced groups pointing away) | gap closed: the configuration is impossible (proof in Section 2) |
| B-nocross, first sentence "at most one ... carries a forced group" | false as written; true with "forced group pointing toward p"; replacement text below |
| B-cross, cycle case | the claim "a forced group on the cycle is o" is false; the conclusion holds; replacement text below |
| B-killsib(c), "this component is a path" | same gap as G898, closed by the Cycle lemma; replacement text below |
| B-cons(b), "on a cycle carrying a forced group the forced group is o" | same imprecision; corrected statement below |

## 1. Lemma B-toggle, checked line by line

Setting: C = p, h_1, ..., h_t (type-c groups, pairwise distinct because C is a cycle), with values
b_x = v_0, v_1, ..., v_t = b_y. The vectors at p's values lie in Pi_p, so supp b_x is contained in {i_p, j_p}.

**1.1 Free groups.** Take a free type-c group h with values u, u'. Both c-vectors are nonzero multiples of
e_{i_h}, so the off-diagonal part of M_h gives gamma b_u[l] + gamma' b_u'[l] = 0 for l != i_h. Hence the two
supports agree outside i_h. This is (O) at (l, i_h). By (D) at i_h, one of the two contains i_h. Correct.

**Strict growth.** By induction, supp b_{v_{s-1}} is contained in supp b_x together with i_{h_1}, ..., i_{h_{s-1}}.
If h_s != o, then i_{h_s} is not in {i_p, j_p}, and it differs from i_{h_1}, ..., i_{h_{s-1}} because the h's are
distinct groups. So i_{h_s} is not in supp b_{v_{s-1}}, and (D) puts it into supp b_{v_s}; in fact
supp b_{v_s} = supp b_{v_{s-1}} plus i_{h_s}. Crossing a later h_{s'} changes only the coordinate i_{h_{s'}}, so
i_{h_s} reaches b_y, which lies in Pi_p: a contradiction. Hence every h_s is o, t <= 1, and t = 0 is excluded by
linearity.

*Wording problem (no mathematical gap).* The sentence "an index i_{h_s} present at v_{s-1} or v_s stays present at
every later v_{s'}" is not what is used, and for s' = s it is false: an index present at v_{s-1} can disappear when
h_s is crossed. Suggested replacement:

> By induction supp b_{v_{s-1}} is contained in supp b_x together with i_{h_1}, ..., i_{h_{s-1}}; if h_s != o, the
> index i_{h_s} lies in neither (the h's are distinct and i_{h_s} is not in {i_p, j_p}), so (D) at i_{h_s} puts it
> into supp b_{v_s}, and crossing any later h_{s'} != h_s changes only the coordinate i_{h_{s'}}.

**1.2 Last claim.** A forced group f has exactly one admissible cell (Lemma B-rankone(1)). Its b-vector contains
i_f and is supported in {i_f} (if the other cell vanishes) or in {i_f, r} with r a type-b index (if the other cell
is bad) (Lemma B-prop). Along free type-c groups, i_f persists, so it lies in the support of p's value, which is
contained in {i, j}. Since i_f != i, we get i_f = j and f = o. Correct.

"Points toward p" must be read as: *the admissible cell of f lies at the end of the arc of free groups that leads
from f to a value of p.* Suggest saying exactly this in the statement.

The proof does not use that o is typed. If o is rank 2, the same argument shows that no such cycle exists.

## 2. Proof of the Cycle lemma (closes G898)

Let C = p, h_1, ..., h_t be as in Section 1, and let f_1, ..., f_m be the forced groups among the h's, listed in
order from b_x to b_y. Say f_k points *forward* if its admissible cell is at its value nearer to b_y, and
*backward* otherwise.

**(i) No forward group is immediately followed by a backward one.** Suppose f_k points forward with admissible
value u, and f_{k+1} points backward with admissible value u'. Then u and u' are joined by free type-c groups (or
u = u'). By Lemma B-prop, i_{f_k} lies in supp b_{u'}, which is contained in {i_{f_{k+1}}, r'} with r' the index of
a type-b group. But i_{f_k} != i_{f_{k+1}} by (S), and i_{f_k} != r' because it is a type-c index: a
contradiction. This is the sub-path argument of Lemma B-rankone(3).

(The case is even simpler on a cycle: every value of C lies in two cells of C, which are rank 2 or type c, so no
cell on C is bad. Forced groups on C are therefore forced by vanishing cells, and their admissible vectors are
exactly on e_{i_f}.)

**(ii) Ends.** If f_1 points backward, it is joined to b_x by free groups pointing toward p, so f_1 = o by the last
claim of B-toggle. If f_m points forward, f_m = o for the same reason.

**(iii) Conclusion.** By (i) the direction sequence has the form backward^a forward^b. If a >= 1 and b >= 1, then
f_1 = f_m = o, so m = 1, which contradicts a + b = m >= 2. So all forced groups point the same way, and if m >= 1,
the one nearest to p in that direction is o. In particular o lies on C, so o is of type c. If m = 0, the cycle is
free, and B-toggle gives C = {p, o} with o of type c.

**(iv) Addition used in B-cons(b).** Suppose the forced groups point forward. Then o's admissible b-vector is
exactly on e_j, because no cell of C is bad. By strict growth, supp b_y is {j} together with the indices of the
free groups between o and b_y. Since this must be contained in {i, j}, o is adjacent to b_y and b_y is on e_j. So y
is the j-cell, and p must take x, its non-j-cell. Dually for backward.

**G898.** o has one type, so by the Cycle lemma at most one of p's two edges lies on a cycle of p and typed
groups. The case "both cycles" never occurs.

## 3. Computation (experiments/s22/r899_cycledir.py)

For every p in P off the owner cycles, and every cycle of H_c' or H_b' through p's edge with no other rank-2 group,
the script checks:
- (A) o is of the graph's type and lies on C;
- (B) the forced groups all point the same way, each has exactly one admissible cell, and the forced group nearest
  to p in that direction is o;
- (C) no p has such cycles in both graphs;
- (X) under cross contact of o with a cell z of p, the forced groups on the cycle point toward z's value.

Counters: cyc = cycles examined; cyc_forced = cycles carrying a forced group; cyc_forced_nono = cycles carrying a
forced group other than o; cross = cross-contact incidences checked; cyc_r2 = cycles containing another rank-2
group (skipped).
All runs: tight connected linear supports, 2 cells per group; patterns from pattern_sat (rules (Z)(D)(O)(S)).

Outputs, copied from the files:

| file | output line |
|---|---|
| r899_d3_pim.txt | `3 all 5 pim {'sup': 1240, 'pat': 6200, 'cyc': 473, 'cyc_r2': 0, 'cyc_forced': 273, 'cyc_forced_nono': 215, 'cross': 200, 'bad': 0}` |
| r899_d4_all_pim.txt | `4 all 5 pim complete {'sup': 80160, 'pat': 400800, 'cyc': 16858, 'cyc_r2': 282, 'cyc_forced': 9792, 'cyc_forced_nono': 4741, 'cross': 6900, 'bad': 0}` |
| r899_d5_pim.txt | `5 10000000 3 pim stopped at time limit 480s {'sup': 88906, 'pat': 266718, 'cyc': 6611, 'cyc_r2': 34, 'cyc_forced': 3979, 'cyc_forced_nono': 1732, 'cross': 2610, 'bad': 0}` |
| r899_d3_nopim_K50.txt | `3 all 50 nopim complete {'sup': 1752, 'pat': 56720, 'cyc': 5888, 'cyc_r2': 352, 'cyc_forced': 2900, 'cyc_forced_nono': 1330, 'cross': 2422, 'bad': 0}` |
| r899_d5_nopim.txt | `5 10000000 3 nopim stopped at time limit 480s {'sup': 75000, 'pat': 59172, 'cyc': 1509, 'cyc_r2': 10, 'cyc_forced': 896, 'cyc_forced_nono': 385, 'cross': 610, 'bad': 0}` |

Coverage of each run:
- **d = 4 ("all"):** every pair of matchings of the 8 cells, deduplicated by cell list but not up to isomorphism.
  At most 5 patterns per support, so this is not every pattern.
- **d = 5:** random pairs of matchings, stopped at the 480-second limit.
- **"nopim":** also includes tight connected supports that have no perfect induced matching.

Cycles with forced groups other than o are common (215 at d = 3), and none violates (A), (B), (C) or (X). This
agrees with the remark at the end of B-toggle and with the earlier r898 runs.

## 4. Proposed replacement text (LaTeX)

**Lemma B-toggle: add a second paragraph to the statement, and add to the proof.**

```
\begin{lemma}[free cycles]\label{lem:B-toggle}
Let $p\in P$ have owner $o$, and let $C$ be a cycle of $H_c'$ through the edge $(b_x,b_y)$ of $p$ whose other edges
are type-c groups. Then $o$ is of type c and lies on $C$. If the groups of $C$ other than $p$ are free, $C$ consists
of $p$ and $o$. A forced group $f$ on $C$ \emph{points toward} $p$ if its admissible cell lies at the end of the arc
of free groups from $f$ to a value of $p$; such an $f$ is $o$. All forced groups on $C$ point the same way round
$C$, the one nearest to $p$ in that direction is $o$, it is adjacent to $p$, and the value it shares with $p$ is
exactly on $e_{j_p}$ (so it is the value of the $j$-cell of $p$). Dually in $H_b'$.
\end{lemma}
\begin{proof}
Walk from $b_x$ around $C$ through $h_1,\dots,h_t$ (distinct groups) to $b_y$, with values $b_x=v_0,\dots,v_t=b_y$.
For a free type-c group $h$ with values $u,u'$, the supports of $b_u,b_{u'}$ agree outside $i_h$ ((O) at
$(l,i_h)$), and one of them contains $i_h$ ((D) at $i_h$). \emph{Free cycles.} By induction
$\operatorname{supp}b_{v_{s-1}}\subseteq\operatorname{supp}b_x\cup\{i_{h_1},\dots,i_{h_{s-1}}\}$. If $h_s\ne o$,
then $i_{h_s}$ lies in neither set, so (D) puts it into $\operatorname{supp}b_{v_s}$; crossing a later
$h_{s'}\ne h_s$ changes only the coordinate $i_{h_{s'}}$, so $i_{h_s}\in\operatorname{supp}b_y\subseteq\{i_p,j_p\}$,
a contradiction. So every $h_s$ is $o$, $t\le1$, and $t=0$ is impossible by linearity.
\emph{Forced groups.} A forced $f$ pointing toward $p$ puts $i_f$ into the support of every value of the free arc
from $f$ to $p$ (Lemma~\ref{lem:B-prop}), hence into $\Pi_p$, so $i_f=j_p$ and $f=o$. Let $f_1,\dots,f_m$ be the
forced groups in the order from $b_x$ to $b_y$; $f_k$ points \emph{forward} if its admissible cell is on the side
of $b_y$. If $f_k$ points forward and $f_{k+1}$ backward, the index $i_{f_k}$ propagates along the free groups
between them into the admissible vector of $f_{k+1}$, which is supported in $\{i_{f_{k+1}},r'\}$ with $r'$ the
index of a type-b group (Lemma~\ref{lem:B-prop}): impossible. So the directions read backward${}^a$forward${}^b$.
If $b\ge1$, $f_m$ points toward $p$, so $f_m=o$; if $a\ge1$, $f_1=o$; both would give $m=1<a+b$. Hence all forced
groups point the same way and the nearest one to $p$ in that direction is $o$, so $o$ lies on $C$ and is of type
c; if $m=0$, the free case applies. Finally, every value of $C$ lies in two cells of $C$, so no cell of $C$ is bad,
and $o$'s admissible vector is exactly on $e_{j_p}$; by the growth argument no free group lies between $o$ and $p$,
and the value they share is exactly on $e_{j_p}$.
\end{proof}
```

Also replace the remark after the old proof ("Forced groups pointing away from p can occur on such cycles together
with o (computed examples at d=3).") with:

```
Forced groups other than $o$ do occur on such cycles (computed examples from $d=3$ on); by the lemma they all point
the same way as $o$.
```

**Lemma B-nocross.** Statement: drop "and the edges of p in H_c', H_b' do not both lie on cycles". Proof:

```
By Lemma~\ref{lem:B-toggle} a cycle of $p$ with typed groups lies in the graph of $o$'s type and contains $o$, so
at most one of the two components is a cycle; a forced group pointing toward $p$ is $o$ (Lemmas~\ref{lem:B-toggle},
\ref{lem:B-onepath}), so at most one component is one-sided or carries a forced group pointing toward $p$. If both
are paths, say the $H_b'$ one is not one-sided: choose $z$ allowed in $H_c'$ and leave $c_{\bar z}$ uncovered in
$H_b'$ (Lemma~\ref{lem:B-onepath}). If one is a cycle, it lies in the graph of $o$'s type, so the path in the other
graph is not one-sided. If the cycle carries forced groups, they fix $z$ (Lemma~\ref{lem:B-toggle}: $p$ covers the
value away from $o$); choose this $z$ and leave the other value of $\bar z$ uncovered in the path. If the cycle is
free, it is $\{p,o\}$; choose $z$ in the path with $\bar z$'s value uncovered and orient the cycle accordingly.
```

**Lemma B-cross, cycle case.** Replace "Cycle case: ... $b_x$ is uncovered." by:

```
Cycle case: by Lemma~\ref{lem:B-toggle} the cycle of $H_b'$ through $p$'s edge contains $o$. If it is free, it is
$\{p,o\}$, and orienting so that $p$ takes $c_y$ gives $c_w=c_y$, $c_{w'}=c_x$ (linearity); then $o$ takes $w'$
and $b_x$ is uncovered. Otherwise its forced groups all point the same way and the one nearest to $p$ in that
direction is $o$; they do not point toward $c_y$ ($j\notin\operatorname{supp}c_y=\{i\}$), so they point toward
$c_x$, and the groups $g_1,\dots,g_k$ between $o$ and $c_x$ are free. With $p$ on $y$ every typed group of the
cycle covers its value on the side of $c_x$; this orientation is valid, and $o$ picks its cell on the side of
$c_x$. If this is $w'$, $b_x$ is uncovered; if it is $w$, the path argument above ($k=0$: $w,x$ share two values;
$k\ge1$: $i_{g_1}$ propagates into $\operatorname{supp}c_x\subseteq\{i,j\}$) gives a contradiction.
```

Checked: b_x lies in exactly the cells x and w, so "b_x uncovered" is equivalent to "o does not pick w".

**Lemma B-killsib(c).** Replace "this component is a path, since a cycle would carry no forced group pointing
toward q (o is the only candidate and has the other type); if it is free it would be {q,o} with o of this type
(Lemma toggle);" by:

```
the value shared with $\bar w$ is exactly on $e_j$, so it is the value of $\bar w$ in the coordinate of $o$'s type
(with $o$ of type b, $c_{\bar w}$ is on $e_j$ and $\operatorname{supp}b_{\bar w}=\{i,j\}$, Lemma~\ref{lem:B-killer}(c));
the other value of $x_q$ therefore lies in the graph of the other type, where the component through $q$'s edge is a
path by Lemma~\ref{lem:B-toggle} ($o=o_q$ is not of that type);
```

Checked: the shared vector lies in Pi_p ∩ Pi_q = <e_j> (siblings), and b_{\bar w} has two-element support. So the
shared value is the c-value (with o of type b), and x_q's other value is its b-value, in H_c'.

**Lemma B-cons(b), "No cross contact, not one-sided".** Replace "on a cycle carrying a forced group the forced
group is o pointing toward p, whose covered side is the j-cell as in the one-sided case" by:

```
on a cycle carrying forced groups they all point the same way, the one nearest to $p$ is $o$, adjacent to $p$ at
the value of its $j$-cell (Lemma~\ref{lem:B-toggle}), so $p$ covers the value of its non-$j$-cell
```

## 5. Remaining points (outside the requested scope)

- **Other rank-2 groups on the cycle.** The Cycle lemma covers cycles whose other edges are typed. Cycles through
  other rank-2 groups are handed to the "many rank-2 groups" paragraph (line 264 of the paper), which was not
  re-checked here. The tests skipped such cycles: 282 at d = 4 and 34 at d = 5 (cyc_r2).
- **Same text in the second paper.** papers/partition_rank_hardness.tex carries the same B-toggle, B-nocross,
  B-cross and B-killsib text, with the owner called q; the same replacements apply there.
