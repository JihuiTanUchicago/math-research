# Q_3, case (rho, r) = (5, 4): working notes of the Claude research session (round 337)

Setting: a hypothetical decomposition \(Q_3=A_1B_1+A_2B_2+A_3B_3\) in which
the pure part (no \(x\) variable) of \(A_1\) vanishes:
\(A_1=\sum_ax_a\ell_a+\xi\), \(\ell_a\in W=\langle y,z,w\rangle\),
\(\xi\in\Lambda^2X\). Pure parts: \(C_0\) of \(B_1\); \(F_i,G_i\) of
\(A_i,B_i\) (\(i=2,3\)), with \(F_2G_2+F_3G_3=0\); \(U_4=\langle
F_2,G_2,F_3,G_3\rangle\). Degree one in \(x\):
\(T_a=\ell_aC_0+\sum_{i=2,3}(a_{i,a}G_i+b_{i,a}F_i)\).
For \(c\in\mathbb F_2^3\) write \(T(c)=\sum c_aT_a\), \(\ell(c)=\sum c_a\ell_a\).
Nothing here is audited; dependencies on the owner's LB25 to LB31 are
taken as given at the owner's request.

## 1. Two filters that turned out to be vacuous (negative results)

- Substituting \(x_a=c_ax\) and reducing modulo \(\ell(c)\) gives the
  necessary condition \(\sigma(x\cdot(T(c)\bmod\ell))\le2\). Computed for
  \(c=100,110,111\) and ALL 511 nonzero \(\ell\in W\) (`r342b.py`,
  CryptoMiniSat, every answer SAT): the condition always holds. So it only
  says \(\ell(c)\ne0\) where \(\sigma(xT(c))=3\).
- Reducing modulo \(\Lambda=\langle\ell_0,\ell_1,\ell_2\rangle\): of 25
  random three-dimensional \(\Lambda\), all pass with \(\xi\ne0\) and 21
  pass with \(\xi=0\) (4 undecided) (`r343.py`). Not selective either.

Consequence: enumerating the kernel element \(A_1\) alone (about
\(2^{27}\) maps \(\ell\)) has no cheap strong filter; the structure of
\(U_4\) must be used.

## 2. An exact identity

\(T(c)+\ell(c)C_0\) is the \(x\)-coefficient of a two-product form with
zero pure part, so by Theorem M its third divided power vanishes. Since
\(\gamma_3(T+\ell C_0)=\gamma_3(T)+\gamma_2(T)\,\ell C_0\):
\[
\gamma_3(T(c))=\ell(c)\,C_0\,\gamma_2(T(c))\qquad\text{for all }c .
\]
For \(c\) of weight one the left side is the top form of \(W\): seven
bilinear equations in \((\ell,C_0)\), of which three are inhomogeneous.
[Auditor correction 2026-12-04: FOUR are inhomogeneous, not three: \(\gamma_3(T(c))\) is the top form also for \(c=111\); see "Auditor revision" at the end.]

## 3. Support of rank-four kernel lifts (independent evidence for LB29)

Before LB29 was received, this session sampled rank-four kernel lifts
\(FG+F'G'=0\) on nine variables (`r344.py`): 27 samples, combined linear
supports 6, 7, 8, never 9. A direct search for one with FULL support
(`r344b.py`) finds examples at once for \(n=7\) and \(n=8\) and none for
\(n=9\) (undecided at 120 s and at 560 s). This agrees with LB29
(support at most 8) and is not a proof of it.

## 4. Gauge normalization in the hyperplane picture (for the next step)

Let \(\lambda\in W^*\) with \(U_4\subseteq\Lambda^2\ker\lambda\) (LB29),
\(B(c)=\iota_\lambda T(c)\), \(w=\iota_\lambda C_0\), \(b(c)=\lambda(\ell(c))\).
Contracting the degree-one equations: \(B(c)=b(c)C_0+\ell(c)w+V(c)\),
\(V(c)\in U_4\) (this is LB31).
If \(b(c)=1\) for some \(c\): replacing \(B_1\) by \(B_1+u\) with \(u\) in
the span of \(A_2,B_2,A_3,B_3\) (and compensating the other factors by
multiples of \(A_1\), a symplectic change fixing \(A_1\)) changes \(C_0\)
by an arbitrary element of \(U_4\). Hence one may assume \(V(c)=0\):
\[
C_0=B(c)+\ell(c)\,w .
\]
So in the branch \(b\ne0\), \(C_0\) is determined by
\((\lambda,c,\ell(c),w)\), and then \(V(c')=B(c')+b(c')C_0+\ell(c')w\)
exhibits up to two more elements of \(U_4\) as explicit functions of
\(\ell\). Modulo \(w\) these do not depend on \(\ell\) at all:
\(\bar C_0=\bar B(c)\), \(\bar V(c')=\bar B(c')+b(c')\bar B(c)\). The
remaining unknown is a complement of \(\langle V\rangle\) in \(U_4\).
The branch \(b=0\) is treated in LB31.

## 5. Branch b != 0 written inside the hyperplane (round 338, derivation only)

Fix \(e\in W\) with \(\lambda(e)=1\), \(H=\ker\lambda\), and split every
cubic as \(T=e\,\iota_\lambda T+T_H\), \(T_H\in\Lambda^3H\). Let \(c^*\)
with \(b(c^*)=1\), \(\ell(c^*)=e+h\) (\(h\in H\)), and \(k\) run over
\(\ker b\) (three nonzero values), where \(\ell(k)\in H\). With the gauge
of section 4, \(C_0=B(c^*)+(e+h)w\), whose \(H\)-part is
\(C_0^H=B(c^*)+hw\). Since \(U_4\subseteq\Lambda^2H\),
\(W\cdot U_4=eU_4\oplus HU_4\), and the degree-one equations become,
entirely inside \(\Lambda H\) (\(\dim H=8\)):

1. \(T_H(c^*)+h\,B(c^*)\in H\cdot U_4\);
2. \(T_H(k)+\ell(k)\,C_0^H\in H\cdot U_4\) for \(k\in\ker b\);
3. \(V(k)=B(k)+\ell(k)w\in U_4\) for \(k\in\ker b\);
4. \(U_4\) is the support of a rank-four kernel lift in \(\Lambda^2H\).

(The \(e\)-component of the equation for \(c^*\) cancels identically; the
\(e\)-component for \(k\) is item 3.) Unknowns: \(\lambda\), \(b\), \(w,h\in H\),
\(\ell(k_1),\ell(k_2)\in H\), and a complement of
\(D=\langle V(k_1),V(k_2)\rangle\) in \(U_4\). Modulo \(w\),
\(D\) is the two-dimensional contraction image \(\bar B(\ker b)\),
independent of \(\ell\): the branch \(b\ne0\) has the same shape as the
two-dimensional leftover of the branch \(b=0\) (owner's LB32), with the
extra known element \(C_0\).

Two sub-cases for the symplectic form of \(U_4\) on \(D\): if \(D\) is
isotropic the kernel relation reads \(V_1R_1+V_2R_2=0\), LINEAR in the
complement \((R_1,R_2)\); if not, it reads \(R_1R_2=V_1V_2\).
Consequences free of the complement (by LB30, any three elements of
\(U_4\) multiply to zero): the cubics of items 1 and 2 are killed by
\(V(k_1)V(k_2)\), and the product of two of them by any \(V(k)\).

## 6. Sizes of the completion problems modulo w, branch b != 0 (round 338, exploration)

`experiments/a-strength/r345.py`, 300 random \((\lambda,b,w)\): the image
\(\bar D=\bar B(\ker b)\subseteq\Lambda^2(H/w)\) (seven variables) has
dimension 2 in 299 cases. The linear system \(\bar V_1R_1+\bar V_2R_2=0\)
(isotropic sub-case) has solution spaces of dimension 8 to 23, of which 3
are trivial; the annihilator \(\{R:R\bar V_1\bar V_2=0\}\) (candidates for
\(R_1\) in the non-isotropic sub-case \(R_1R_2=\bar V_1\bar V_2\)) has
dimension 14 to 18. So a complete enumeration of the projected kernels
containing \(\bar D\) costs between \(2^5\) and \(2^{20}\) candidates per
triple in the first sub-case and about \(2^{12}\) to \(2^{16}\) linear
solves in the second; with about \(9\cdot10^5\) triples (before the 108
symmetries) this needs compiled code. Cheap tests that avoid the
completion (products with \(\bar V_1\bar V_2\), the \(\gamma_3\) identity)
give only one equation each and do not prune.

## 7. Where the degree-two obstruction sits (data)

- For three solutions of the \(x\)-degree \(\le1\) relaxation (one in case
  (5,4)), the residual system of `r341.py` is already inconsistent when
  only ONE of the three pairs \(x_ax_{a'}\) is imposed (`r346.py`).
- Conversely a 3-product decomposition of \(Q_3|_{x_2=0}\) gives pure data
  for which the pair \(x_0x_1\) is consistent; in the one sample obtained
  (`r347.py`) \(T_0,T_1\in W\cdot U_0\) but \(T_2\notin W\cdot U_0\)
  (\(\dim U_0=6\), \(\dim W\cdot U_0=42\) of 84).
So the two kinds of partial solutions found so far fail at different
stages: either a single degree-two pair, or the degree-one membership of
the third slice.

## Owner instruction: FROZEN

The user has explicitly stopped all further sigma(Q3) decision work, including this branch. Preserve the historical results above. The sole active task is [R034 generalization](R034_GENERALIZATION_01.md). Do not continue the proposed compiled completion or degree-two search.

## Auditor revision (2026-12-04, second AI audit, recurring audit session)

Section 2, count of inhomogeneous equations: the original sentence says
three of the seven equations \(\gamma_3(T(c))=\ell(c)C_0\gamma_2(T(c))\)
are inhomogeneous. This is false: there are four. For \(c=111\),
\(T(c)=\sum_{b,k}y_bz_kw_{b+k}\) (nine monomials), and a triple of
disjoint monomials is a permutation \(\pi\) of \(\mathbb Z_3\) with
\(b\mapsto b+\pi(b)\) a permutation; exactly the three translations
\(\pi(b)=b+k\) qualify, an odd number, so \(\gamma_3(T(111))\) is the
top form of \(W\). For \(c\) of weight two the count is 2 (even), so
\(\gamma_3=0\). Machine check: `audits/scripts/audit_item23.py`. The
identity itself, the gauge argument of section 4 and the splitting of
section 5 were rechecked by hand and are correct; sections 1, 3, 6, 7
(solver data) were not re-run. Nothing else in the archive quotes the
count. Details: [audits/AUDIT_Q3_NOTES.md](../audits/AUDIT_Q3_NOTES.md).
