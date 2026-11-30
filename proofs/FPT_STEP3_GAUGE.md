# R008, step 3: gauge normalization (second-party proof)

Written in round 315 of the Claude session. Field \(\mathbb F_2\). Setting
and residual problem as in
[FPT_STEP1_CLUSTERING.md](FPT_STEP1_CLUSTERING.md). The archived fragment
is [gauge_normalization.tex](gauge_normalization.tex); the domain of
\(\ell\), the notion of legal solution and the admissible \(y\) are fixed
here.

## Setting

Fixed: centers \(G_1,\dots,G_m\in E=\Lambda^2V\), an alternating matrix
\(M=(M_{jk})\) over \(\mathbb F_2\) (zero diagonal), a quartic \(Q\), a
bound \(\rho\) (in R008, \(\rho=12t\)).

A *legal solution* is a tuple \((E_1,\dots,E_m)\in E^m\) with
\(\operatorname{rank}E_j\le\rho\) and
\(\sum_{j<k}M_{jk}F_jF_k=Q\), where \(F_j=G_j+E_j\). Its *total error rank*
is \(\sum_j\operatorname{rank}E_j\).

For \(C\in E\) the support \(S(C)=\{\iota_uC:u\in V^*\}\) is the smallest
subspace \(S\subseteq V\) with \(C\in\Lambda^2S\), and
\(\dim S(C)=\operatorname{rank}C\) (normal form \(C=\sum x_iy_i\)). Put
\(S_j=S(E_j)\).

For \(\ell=(\ell_1,\dots,\ell_m)\), \(\ell_j\in V^*\), define
\[
J(\ell)=\sum_{i,j}M_{ij}\,F_i\cdot\iota_{\ell_j}E_j\ \in\Lambda^3V .
\]
Since \(E_j\in\Lambda^2S_j\), \(\iota_{\ell_j}E_j\) depends only on
\(\ell_j|_{S_j}\); so \(J\) is a linear map on
\(\bigoplus_jS_j^*\).

## Lemma G1

For \(y\in V\), \(\ell\in V^*\) and \(g=\operatorname{id}+y\otimes\ell\)
(that is \(g(v)=v+\ell(v)y\)), the induced algebra map satisfies
\(\Lambda^2g(C)=C+y\cdot\iota_\ell C\) for all \(C\in E\).

*Proof.* For \(C=vw\):
\(g(v)g(w)=vw+y(\ell(w)v+\ell(v)w)+\ell(v)\ell(w)y^2\), with \(y^2=0\) and
\(\iota_\ell(vw)=\ell(v)w+\ell(w)v\) (Lemma A1 of
[BASIC_IDENTITIES.md](BASIC_IDENTITIES.md)). Extend linearly. ∎

## Lemma G2

For any linear \(g:V\to V\) and \(C\in E\):
\(\operatorname{rank}\Lambda^2g(C)\le\operatorname{rank}C\), with strict
inequality if \(g\) kills a nonzero vector of \(S(C)\).

*Proof.* \(\Lambda^2g(C)\in\Lambda^2g(S(C))\), so its support lies in
\(g(S(C))\), of dimension at most \(\dim S(C)\), and smaller if \(g\) is
not injective on \(S(C)\). ∎

## Lemma G3 (first-order formula is exact)

Let \((E_j)\) satisfy \(\sum_{j<k}M_{jk}F_jF_k=Q\). For \(y\in V\) and
\(\ell=(\ell_j)\) put \(E'_j=E_j+y\cdot\iota_{\ell_j}E_j\),
\(F'_j=G_j+E'_j\). Then
\[
\sum_{j<k}M_{jk}F'_jF'_k=Q+y\cdot J(\ell).
\]

*Proof.* With \(a_j=\iota_{\ell_j}E_j\in V\):
\(F'_jF'_k=F_jF_k+y(a_jF_k+F_ja_k)+y^2a_ja_k\) and \(y^2=0\). Summing,
\(\sum_{j<k}M_{jk}(a_jF_k+F_ja_k)=\sum_{i\ne j}M_{ij}F_ia_j=J(\ell)\)
because \(M\) is symmetric with zero diagonal. ∎

## Theorem G4 (gauge normalization)

Let \((E_j)\) be a legal solution of minimal total error rank. Then \(J\)
is injective on \(\bigoplus_jS_j^*\): if \(J(\ell)=0\) then every
\(\ell_j\) vanishes on \(S_j\).

*Proof.* Suppose \(J(\ell)=0\) and \(\ell_a\) does not vanish on \(S_a\).
Choose \(y\in S_a\) with \(\ell_a(y)=1\). By G1,
\(E'_j=\Lambda^2g_j(E_j)\) with \(g_j=\operatorname{id}+y\otimes\ell_j\).
By G3 the tuple \((E'_j)\) satisfies the equation, and by G2
\(\operatorname{rank}E'_j\le\operatorname{rank}E_j\le\rho\) for all \(j\),
so it is legal. Moreover \(g_a(y)=y+\ell_a(y)y=0\) with
\(0\ne y\in S_a\), so \(\operatorname{rank}E'_a<\operatorname{rank}E_a\).
This contradicts minimality. ∎

## Remarks

1. Existence: if a legal solution exists, one of minimal total error rank
   exists (the total is a nonnegative integer). So the algorithm may assume
   G4 for the solution it searches for.
2. Consequence: \(\sum_j\operatorname{rank}E_j=\dim\bigoplus_jS_j^*
   =\dim\operatorname{im}J\). This is what step 4 has to preserve under
   projection and what makes the linear systems of step 5 uniquely
   solvable.
3. Gauge freedom: for \(y\) and \(\ell\) with \(J(\ell)=0\) and
   \(\ell_j(y)=0\) for all \(j\), the maps \(g_j\) are invertible and send
   legal solutions to legal solutions of the same ranks.
4. Numerical check of G3: `experiments/a-strength/r315.py`, 300 random
   instances.

Review status: written and checked by its author only.
