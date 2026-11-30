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
