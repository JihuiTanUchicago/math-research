# A superlinear lower bound for decompositions of Q_p invariant under a translation subgroup of order p

Claude research session, round 343. PENDING AUDIT (not independently
checked). Scope: this is a lower bound in a RESTRICTED model (lifts
invariant under a subgroup); it says nothing about unrestricted strength.

\(p\) is an odd prime, \(Q_p=\sum_{a,b\in\mathbb F_p}x_ay_bz_{a+b}w_{a+2b}\)
over \(\mathbb F_2\), \(G\cong\mathbb F_p^2\) the group of code
translations, \(H\le G\) the subgroup \(b\mapsto b+t\) (it fixes every
\(x_a\) and acts on the labels of \(y,z,w\) by \(+t,+t,+2t\)). A lift is an
element \(\mathbf H\in\Lambda^2(\Lambda^2V)\) with \(\mu(\mathbf H)=Q_p\);
its half-rank is the number of products. Write \(\sigma^H(Q_p)\) for the
least half-rank of an \(H\)-invariant lift. Every decomposition obtained
by summing \(H\)-orbits of products and adding \(H\)-invariant products
(LB34, the orbit gadgets of R035) is an \(H\)-invariant lift.

## Theorem (R037)

\[
\sigma^H(Q_p)\ \ge\ \frac p6\,\rho_p,\qquad
\rho_p:=\max_P\frac{|P|}{\max(|\pi_1P|,|\pi_2P|,|\pi_3P|)},
\]
the maximum over nonempty \(P\subseteq\mathbb Z_p^2\) on which
\(\pi_4(i,j)=i+j\) is injective, where \(\pi_1=i\), \(\pi_2=j\),
\(\pi_3=i+2j\). Moreover \(\rho_p\ge2^{\lfloor\log_7p\rfloor}\ge
\tfrac12p^{\log_72}\). Hence
\[
\sigma^H(Q_p)\ \ge\ \tfrac1{12}\,p^{1+\log_72}\qquad(1+\log_72=1.356\ldots).
\]
Together with LB34: \(\tfrac1{12}p^{1.356}\le\sigma^H(Q_p)\le\tfrac13p^2+O(p)\).

## Proof

**Step 1 (invariant balanced rank).** As in LB11: the three complementary
cross-pair blocks of an \(H\)-invariant lift are \(H\)-invariant
four-partite tensors \(T_{12},T_{13},T_{14}\) with sum \(Q_p\), and the
flattening rank of each is at most \(\operatorname{rank}\mathbf H\). So
\(6\,\sigma^H(Q_p)\ge R:=\operatorname{rk}T_{12}+\operatorname{rk}T_{13}+
\operatorname{rk}T_{14}\) for some \(H\)-invariant triple.

**Step 2 (Fourier reduction to subspaces on lines).** Extend scalars to
\(K\supseteq\mathbb F_2\) containing a primitive \(p\)-th root of unity
\(\zeta\) (ranks do not change). Put
\(v_{y,r}=\sum_\beta\zeta^{r\beta}y_\beta\), similarly \(v_{z,r},v_{w,r}\).
\(H\) acts on \(v_{y,r},v_{z,r},v_{w,r}\) by the characters
\(-r,-r,-2r\) and trivially on the \(x_a\). The invariant four-tensors
are spanned by \(x_a\otimes v_{y,r_2}\otimes v_{z,r_3}\otimes v_{w,r_4}\)
with \(r_2+r_3+2r_4=0\); write such a tensor as an array
\(X[a,r_2,r_4]\). A direct computation gives, for \(Q_p\), the array
\(p^{-2}\zeta^{a(r_2+r_4)}\).
In the flattening \(12|34\) (rows \((a,r_2)\), columns \((r_3,r_4)\)) an
invariant tensor is block diagonal with respect to \(r_2\), the block
being the matrix \(M_{r_2}[a,r_4]\); in \(14|23\) it is block diagonal
with respect to \(r_4\) (blocks \(N_{r_4}[a,r_2]\)); in \(13|24\) with
respect to \(r_3=-r_2-2r_4\) (blocks \(K_{r_3}[a,r_4]\)). Ranks add over
blocks. Let \(U_{r_2},V_{r_4},W_{r_3}\subseteq K^p\) (vectors indexed by
\(a\)) be the column spaces of the blocks of \(T_{12},T_{14},T_{13}\).
Then for every point \((i,j)=(r_2,r_4)\) the vector
\(\chi_{i+j}:=(\zeta^{a(i+j)})_a\) lies in
\(U_i+V_j+W_{-(i+2j)}\), and \(R=\sum\dim U_i+\sum\dim V_j+\sum\dim W_s\).
Applying the invertible linear map \(\chi_c\mapsto e_c\) to all
subspaces we get a solution of:

> **Problem (\(\star\)).** Subspaces \(U_i,V_j,W_s\subseteq K^p\) indexed by
> the lines \(i=\) const, \(j=\) const, \(i+2j=\) const of \(\mathbb Z_p^2\)
> with \(e_{i+j}\in U_i+V_j+W_{i+2j}\) for all \((i,j)\); cost = total
> dimension.

(The relabelling \(s\mapsto-s\) of the third class is harmless.) So
\(R\ge\min(\star)\).

**Step 3 (the inequality).** Let \(P\subseteq\mathbb Z_p^2\) with
\(i+j\) injective on \(P\). For a solution of (\(\star\)):
\[
|P|\ \le\ \sum_{i\in\pi_1P}\dim U_i+\sum_{j\in\pi_2P}\dim V_j+\sum_{s\in\pi_3P}\dim W_s .
\]
Proof: write \(e_{i+j}=u_{ij}+v_{ij}+w_{ij}\) with \(u_{ij}\in U_i\),
\(v_{ij}\in V_j\), \(w_{ij}\in W_{i+2j}\). Fix \(i\in\pi_1P\) and let
\(J_i=\{j:(i,j)\in P\}\). The linear map
\(K^{J_i}\to U_i\), \(\mu\mapsto\sum_j\mu_ju_{ij}\), has a kernel of
dimension at least \(|J_i|-\dim U_i\), and for \(\mu\) in the kernel
\(\sum_j\mu_je_{i+j}=\sum_j\mu_j(v_{ij}+w_{ij})\in Y:=\sum_{j\in\pi_2P}V_j
+\sum_{s\in\pi_3P}W_s\). The vectors \(e_{i+j}\), \(j\in J_i\), are
independent, so \(Y\) contains a subspace \(\Omega_i\) of dimension
\(\ge|J_i|-\dim U_i\) supported on the coordinates \(\{i+j:j\in J_i\}\).
By injectivity of \(i+j\) on \(P\) these coordinate sets are pairwise
disjoint for different \(i\), so the \(\Omega_i\) are in direct sum and
\(\dim Y\ge\sum_i(|J_i|-\dim U_i)=|P|-\sum_{i\in\pi_1P}\dim U_i\). Finally
\(\dim Y\le\sum_{j\in\pi_2P}\dim V_j+\sum_{s\in\pi_3P}\dim W_s\). \(\square\)

**Step 4 (averaging).** Translates of \(P\) are again injective for
\(i+j\). Summing the inequality over the \(p^2\) translates, each line
of each class is counted \(p\,|\pi_kP|\) times:
\(p^2|P|\le p\,(|\pi_1P|D_U+|\pi_2P|D_V+|\pi_3P|D_W)\) with
\(D_U=\sum\dim U_i\) etc. Hence
\(D_U+D_V+D_W\ge p\,|P|/\max_k|\pi_kP|\), i.e. \(\min(\star)\ge p\rho_p\).

**Step 5 (a good point set).** Let
\(S=\{(0,1),(0,3),(1,0),(1,3),(3,0),(3,1)\}\) (the Katz–Tao
sums–differences example: \(a,b,a+b\) take three values each on \(S\) and
\(a-b\) six). For \(k\ge1\) let \(P_k\) be the set of
\((i,j)=(-2a,\,a+b)\) with \(a=\sum_ta_t7^t\), \(b=\sum_tb_t7^t\),
\((a_t,b_t)\in S\) for \(t<k\). Then \(i=-2a\), \(j=a+b\), \(i+2j=2b\) take
at most \(3^k\) values each, and \(i+j=b-a=\sum(b_t-a_t)7^t\) with digits
in \(\{\pm1,\pm2,\pm3\}\) takes \(6^k\) distinct integer values of
absolute value \(<7^k/2\). If \(7^k\le p\) these stay distinct modulo
\(p\). So \(\rho_p\ge6^k/3^k=2^k\) with \(k=\lfloor\log_7p\rfloor\).
(Checked by machine for \(k\le4\): `experiments/a-strength/r354.py`.)
\(\square\)

## Remarks

1. **Two classes.** For the problem with only \(U_i,V_j\) the same proof
   with \(P=\{0,s,2s,\dots\}\times\{0,\dots,s-1\}\), \(s\approx\sqrt p\),
   gives total dimension \(\ge cp^{3/2}\).
2. **Limits of the method.** \(\rho_p\le\sqrt p\) always
   (\(|P|\le|\pi_1P||\pi_2P|\) and \(|P|\le p\)), so this argument cannot
   give more than \(p^{3/2}\); better sums–differences constructions for
   the slopes \(0,\infty,-1/2\) versus \(-1\) would raise the exponent
   \(\log_72\) but not beyond \(1/2\). The heuristic count of
   R034_GENERALIZATION_CLAUDE_01.md section 6 suggests the truth for
   (\(\star\)) is of order \(p^2\).
3. **Other subgroups.** The argument uses only that the four coordinate
   forms of the code are pairwise independent and that the direction
   \(i+j\) has a harmonic conjugate among the other three (so that the
   Katz–Tao configuration can be transported); the quadruple
   \(a,b,a+b,a+2b\) is harmonic, so the same bound holds for the three
   other subgroups of order \(p\) fixing a variable group. Subgroups
   fixing no variable group lead to a similar problem (three slicings of
   a \(p\times p\times p\) array) not treated here.
4. **Checks.** Step 3 was tested on a computed solution (p = 5, two
   classes, dimensions 1 and 2): the inequality holds for 20000 random
   injective \(P\), with equality on a full line. LB11's full
   \(G\)-invariant bound \(p^2/6\) is stronger in its smaller model.
5. **Meaning for the program.** All constructions found so far for
   \(Q_p\) (LB12 is \(G\)-invariant; LB34 and the gadgets are
   \(H\)-invariant) live in models where superlinear lower bounds are now
   proved. A linear, or even \(O(p^{1.35})\), decomposition of \(Q_p\)
   would have to break every such symmetry. This is not evidence about
   unrestricted strength by itself.

## Addendum (round 344): self-check, and a better exponent

**Self-check of the proof (same session, so not independent).**
- Step 1: the block of the alternating matrix of a lift between \(E_{12}\)
  and \(E_{34}\) is \(\sum_i(A_i^{12}\otimes B_i^{34}+B_i^{12}\otimes
  A_i^{34})\), so it already contains both orders; the three blocks sum to
  the \((1,1,1,1)\) component of \(\mu(\mathbf H)\), and each has rank at
  most \(\operatorname{rank}\mathbf H=2\sigma\). The factor 6 is correct.
- Steps 2 to 4 re-derived; no change.
- Numerical end-to-end test at p = 5 (`experiments/a-strength/r355.py`,
  arithmetic in \(\mathbb F_{16}\)) on the \(H\)-invariant lift given by the
  orbit of the three-row gadget of R035: the three blocks sum to rows
  0, 1, 2 of \(Q_5\); each block is supported on \(r_2+r_3+2r_4=0\); its
  flattening rank over \(\mathbb F_2\) equals the sum of the ranks of its
  Fourier blocks (0, 5 and 10); the block vectors at \((r_2,r_4)\) add up
  to \([a\le2]\,\zeta^{a(r_2+r_4)}\). All checks pass.

**Better exponent.** In Step 5 replace the base-7 digits by random
multipliers: for \(\lambda\in\mathbb Z_p^k\) let
\(a=\sum_ta_t\lambda_t\), \(b=\sum_tb_t\lambda_t\) (mod \(p\)),
\((a_t,b_t)\in S\). The three projections still take at most \(3^k\)
values. Two different digit strings give the same value of \(b-a\) with
probability exactly \(1/p\) (their difference is a nonzero vector modulo
\(p\) for \(p\ge7\)), so for some \(\lambda\) at most \(\binom N2/p\) pairs
collide, \(N=6^k\). Deleting one point of each colliding pair leaves a
set \(P\) with \(i+j\) injective and \(|P|\ge N-N^2/(2p)\ge N/2\) when
\(N\le p\). With \(k=\lfloor\log_6p\rfloor\):
\(\rho_p\ge2^k/2\ge\tfrac14p^{\log_62}\), hence
\[
\min(\star)\ \ge\ \tfrac14\,p^{1+\log_62},\qquad
\sigma^H(Q_p)\ \ge\ \tfrac1{24}\,p^{1+\log_62}\quad(1+\log_62=1.3868\ldots).
\]
More generally, a finite configuration with three projections of size
\(m_0\) and \(g_0\) distinct values in the fourth direction gives the
exponent \(2-\log m_0/\log g_0\); the method is limited by the
sums–differences exponent (at most \(11/6\) by Katz–Tao), i.e. to
\(p^{2-6/11}=p^{1.4545\ldots}\) for three classes.

## Round 345: subgroups fixing no variable group, and the limit of symmetrization

**Reduction for a generic subgroup.** Let \(H'=\langle s\rangle\),
\(s=(s_1,s_2,s_3,s_4)\in C\) with all \(s_k\ne0\). All four variable
groups are regular representations; invariant four-tensors are supported
on \(\mathcal Z=\{r:s\cdot r=0\}\cong\mathbb F_p^3\), with basis
\(d_{12}=(s_2,-s_1,0,0)\), \(d_{13}=(s_3,0,-s_1,0)\),
\(d_{14}=(s_4,0,0,-s_1)\) and coordinates \((\alpha,\beta,\gamma)\). The
target is the indicator of the plane \(\Pi=C^\perp\subset\mathcal Z\),
\(a\alpha+b\beta+c\gamma=0\) with \(a,b,c\ne0\). The flattening \(12|34\)
is block diagonal with respect to \(s_3\beta+s_4\gamma\); in each block the
rows are indexed by \(\alpha\). Likewise \(13|24\): blocks
\(s_2\alpha+s_4\gamma\), rows \(\beta\); \(14|23\): blocks
\(s_2\alpha+s_3\beta\), rows \(\gamma\). So:

> **Problem (\(\star\star\)).** Write \(1_\Pi=X_1+X_2+X_3\) on
> \(\mathbb F_p^3\); \(X_1\) restricted to each plane
> \(s_3\beta+s_4\gamma=\) const is a matrix (rows \(\alpha\), columns the
> points of the line) of some rank, similarly \(X_2\) (rows \(\beta\)) and
> \(X_3\) (rows \(\gamma\)); minimize the sum of all these ranks.

The difference from (\(\star\)): the three row directions are different
axes. In (\(\star\)) all three structures have the same row axis, which is
what made a common vector space and the kernel trick available.

**What the method gives here: only a linear bound (negative result).**
Every term of a solution is a slice-rank-one tensor, so the cost is at
least the slice rank of \(1_\Pi\), which is \(p\). To use the supports,
restrict to a box \(A\times B\times\Gamma\) on which \(1_\Pi\) is diagonal
(a tricoloured sum-free configuration) and count the terms meeting the
box: a term of the first family meets it only if its line meets
\(B\times\Gamma\), and the number of such lines is \(|s_3B+s_4\Gamma|\ge
|B|+|\Gamma|-1\) (Cauchy–Davenport). The resulting inequality is
\(|P|\le\sum\) (ranks on at least \(2|P|-1\) planes per family), which
after averaging gives a cost \(\ge p/2\) or so: nothing beyond linear. In
(\(\star\)) the corresponding count was a projection size, which can be
much smaller than \(|P|\); here it is a sumset, which cannot.
So whether lifts invariant under a generic subgroup of order \(p\) can be
cheap is OPEN; (\(\star\star\)) has no known solution below order \(p^2\)
and no lower bound above order \(p\). (A direct search at p = 5 with
`experiments/a-strength/r356.py` was inconclusive: rank sums 9 to 18
undecided for the generic shift \((1,1,2,3)\); rank sum 9 is impossible for
the shift \((0,1,1,2)\).)

**Limit of symmetrization.** R037 does not give an unrestricted bound: if
a lift has half-rank \(t\), the sum of its \(p\) translates under \(H\) is
an \(H\)-invariant lift of half-rank at most \(pt\) (\(p\) is odd), so
R037 yields \(t\ge p^{\log_62}/24\), weaker than the bound \(t\ge p\) of
LB09. As in LB11, a restricted-model bound of order \(p^{1+\varepsilon}\)
would have to exceed \(p^2\) to say anything after averaging over a group
of order \(p\).

## Round 346: general codes and all four subgroups (R038)

**Theorem (R038).** Let \(p\) be an odd prime and
\(\ell_1,\dots,\ell_4\colon\mathbb F_p^2\to\mathbb F_p\) pairwise
independent linear forms; \(C=\{(\ell_1(c),\dots,\ell_4(c))\}\),
\(Q_C=\sum_{c}x_{1,\ell_1(c)}x_{2,\ell_2(c)}x_{3,\ell_3(c)}x_{4,\ell_4(c)}\)
over \(\mathbb F_2\) (this covers \(Q_p\), \(\lambda=2\), and the variant
with \(a+3b\), and any \(\lambda\ne0,1\)). For each \(g\in\{1,2,3,4\}\) let
\(H_g=\ker\ell_g\) act by code translations (it fixes the variables of
group \(g\)). Then every \(H_g\)-invariant lift of \(Q_C\) has half-rank
\[
\ge\ \tfrac1{18}\,p^{\,2-\log_32}\qquad(2-\log_32=1.369\ldots).
\]
For harmonic quadruples (in particular \(\lambda=2\)) the exponent
\(1+\log_62=1.387\) of R037 holds for all four subgroups.

**Proof.** Choose parameters \((a,b)\) with \(\ell_g=a\); for \(k\ne g\)
write \(\ell_k=\mu_ka+\nu_kb\); \(\nu_k\ne0\), and the pairs
\((\mu_k,\nu_k)\) are pairwise independent. \(H_g\) shifts the labels of
group \(k\) by \(\nu_kt\). Steps 1 and 2 of the proof of R037 go through
verbatim: invariant tensors are supported on the plane
\(\mathcal P=\{r=(r_k)_{k\ne g}:\sum\nu_kr_k=0\}\); the flattening pairing
\(g\) with \(k\) is block diagonal with respect to \(r_k\), with rows
indexed by the label \(a\) of group \(g\); the Fourier coefficient of
\(Q_C\) at \((a,r)\) is \(\zeta^{-a\,\tau(r)}\) with
\(\tau(r)=\sum_k\mu_kr_k\). So we get subspaces of \(K^p\) on the lines
\(r_k=\) const (three classes) of \(\mathcal P\cong\mathbb F_p^2\) with
\(e_{\tau(r)}\) in the sum of the three subspaces through \(r\). The
forms \(r_{k}\) (three of them) and \(\tau\) are pairwise independent on
\(\mathcal P\): \(\tau\propto r_{k_1}\) on \(\mathcal P\) would mean
\((\mu_{k_2},\mu_{k_3})\propto(\nu_{k_2},\nu_{k_3})\), i.e. \(\ell_{k_2},
\ell_{k_3}\) dependent. Steps 3 and 4 use nothing else and give: cost
\(\ge p\,|P|/\max_k|r_k(P)|\) for every \(P\subseteq\mathcal P\) on which
\(\tau\) is injective.

*Point sets.* Let \(0,v_1,v_2\in\mathcal P\) be a triangle whose sides are
parallel to the kernels of \(r_{k_1},r_{k_2},r_{k_3}\) (it exists and is
unique up to scaling). Each \(r_k\) takes two values on it, and \(\tau\)
takes three distinct values because it is not proportional to any
\(r_k\). For \(\lambda\in\mathbb F_p^m\) and
\(\varepsilon\in\{0,1,2\}^m\) put \(P(\varepsilon)=\sum_t\lambda_tv_{\varepsilon_t}\)
(\(v_0=0\)). Each \(r_k\) takes at most \(2^m\) values on these points.
Two different strings have the same \(\tau\) with probability exactly
\(1/p\) over \(\lambda\), so for some \(\lambda\), after deleting one point
per colliding pair, at least \(3^m-9^m/(2p)\ge3^m/2\) points remain
(\(3^m\le p\)) with \(\tau\) injective. With \(m=\lfloor\log_3p\rfloor\):
\(|P|/\max\ge\tfrac12(3/2)^m\ge\tfrac13p^{1-\log_32}\). Hence the rank sum
of the three blocks is at least \(\tfrac13p^{2-\log_32}\) and the
half-rank at least one sixth of it. For a harmonic quadruple the
six-point configuration of R037 can be used instead of the triangle
(\(\tau\) then has a harmonic conjugate among the \(r_k\)). \(\square\)

Machine check of the triangle for \(\lambda=2,3\), \(p\le13\), all four
fixed groups: `experiments/a-strength/r357.py`.

**Position relative to the owner's results.** LB11: invariance under the
whole translation group (order \(p^2\)), bound \(p^2/6\). R037/R038:
invariance under one of the four subgroups of order \(p\) fixing a
variable group, bound \(p^{1.369}/18\) (\(p^{1.387}/24\) for
\(\lambda=2\)); LB34 and the orbit gadgets (upper bound \(p^2/3\)) and the
row constructions of R034_GENERALIZATION_03/04 that are sums of
\(b\)-translation orbits plus invariant corrections belong to this model.

## Round 348: better exponents from larger configurations

For the subgroup fixing the first group and the code
\((a,b,a+b,a+\lambda b)\), the plane \(\mathcal P\) has coordinates
\((i,j)=(r_2,r_4)\), the three classes of lines are \(i\), \(j\),
\(i+\lambda j\) constant, and the target form is \(i+(\lambda-1)j\). Any
finite set \(G\subset\mathbb Z^2\) on which the three small forms take at
most \(m_0\) values and the target form \(g_0\) distinct values can
replace the triangle in the proof of R038 (digits in \(G\), random
multipliers; \(p\) larger than the differences of the target values on
\(G\)): with \(m=\lfloor\log_{g_0}p\rfloor\) one gets
\(|P|/\max\ge\tfrac{m_0}{2g_0}\,p^{1-\log m_0/\log g_0}\).

Computer search (`experiments/a-strength/r358.py`, sets
\(A\times B\cap\{i+\lambda j\in S\}\) in a small grid):

| \(\lambda\) | \(m_0\) | \(g_0\) | configuration \(A;B;S\) | exponent \(2-\log m_0/\log g_0\) |
|---|---|---|---|---|
| 2 | 4 | 10 | \(\{0,2,6,8\};\{0,1,2,3\};\{2,6,8,12\}\) | 1.3979 |
| 3 | 3 | 7 | \(\{0,3,6\};\{0,1,2\};\{3,6,9\}\) | 1.4354 |

(Both verified directly: 10, respectively 7, points with pairwise
distinct target values and projections of sizes 4,4,4, respectively
3,3,3.) Hence, for the subgroup fixing the \(x\)-group:
\[
\lambda=2:\ \tfrac12\operatorname{rank}\mathbf H\ge\tfrac1{30}\,p^{1.3979},\qquad
\lambda=3:\ \tfrac12\operatorname{rank}\mathbf H\ge\tfrac1{28}\,p^{1.4354}
\]
(exponents \(2-\log4/\log10\) and \(2-\log3/\log7\)). Larger \(m_0\) were
searched only with a greedy choice of \(S\) and gave nothing better; the
optimal exponents for each \(\lambda\) are not known. For the other three
subgroups the triangle bound of R038 stands.

## Round 349: the upper side of the gap in problem (star)

**What explicit decompositions cost in (star)** (`experiments/a-strength/r359.py`,
`r359_results.txt`; \(\lambda=2\), subgroup fixing the \(x\)-group). The
cost induced by an invariant lift is the sum of the flattening ranks of
its three cross-pair blocks.

| \(p\) | products in LB34 | block ranks \(xy|zw\), \(xz|yw\), \(xw|yz\) | induced cost | monomial decomposition |
|---|---|---|---|---|
| 5 | 13 | 8, 0, 15 | 23 | 25 |
| 7 | 25 | 19, 0, 28 | 47 | 49 |
| 11 | 49 | 40, 0, 77 | 117 | 121 |
| 13 | 71 | 61, 0, 104 | 165 | 169 |
| 23 | 193 | 176, 0, 345 | 521 | 529 |

So the saving of LB34 (from \(p^2\) to \(p^2/3\) products) is invisible in
(star): its induced cost is \(p^2-O(p)\), about three per product. The
inequality cost \(\le6\sigma^H\) is far from tight on it, and the model
gap is really \(p^{1.4}\) (lower bound) against costs of order \(p^2\).

**Direct solutions** (`r353.py`, three classes, coefficients in
\(\mathbb F_2\) on the Fourier side, `r353_p7_round349.txt`): \(p=7\):
cost 30 is attained (dimensions \(1,1,1,1,2,2,2\) in each class,
\(0.61p^2\)); costs 21 and 28 (uniform profiles) undecided after 240 s.
With \(p=5\) (cost 15, \(0.6p^2\)) this still fits the counting heuristic
\(0.55p^2\).

**What a solution of (star) is worth (both directions, precisely).**
Let \(c_K\) be the minimum of (star) over a field \(K\ni\zeta\), and
\(d=[\mathbb F_2(\zeta):\mathbb F_2]=\operatorname{ord}_p(2)\).

* A solution of cost \(c\) is, by inverse Fourier transform, three
  invariant tensors \(T_{12}+T_{13}+T_{14}=Q_p\) over \(K\) with flattening
  ranks summing to \(c\), that is, an honest decomposition of \(Q_p\) over
  \(K\) into \(c\) products of bilinear forms (no terms of other
  multidegrees appear). Hence \(\sigma_K(Q_p)\le c_K\).
* Descent: applying an \(\mathbb F_2\)-linear functional \(\varphi:K_0=\mathbb
  F_2(\zeta)\to\mathbb F_2\) with \(\varphi(1)=1\) to the three tensors
  multiplies flattening ranks by at most \(d\):
  \(\sigma(Q_p)\le R_{\rm bal}(Q_p)\le d\,c_{K_0}\). For a solution stable
  under Frobenius (which acts on the Fourier indices by multiplication by
  2) there is no loss.
* Conversely \(c_K\le 6\,\sigma^H_K(Q_p)\) (three blocks, each of rank at
  most twice the number of products).

Numerically nothing is gained at small \(p\): \(p=5\): \(4\cdot15\) or a
Frobenius-stable solution of cost at most 11 would be needed to beat 12;
\(p=7\) (\(d=3\)): a Frobenius-stable solution of cost at most 24 would
beat LB34 (25); the cost 30 found is neither stable nor small enough.
For Mersenne primes \(d=\log_2(p+1)\), so any family of solutions of cost
\(o(p^2/\log p)\) would give \(\sigma(Q_p)=o(p^2)\); none is known.

## Round 350: direct search over \(\mathbb F_2\) for cheap invariant balanced decompositions (negative)

`experiments/a-strength/r356.py` (invariant tensors \(T_{12},T_{14}\) free,
\(T_{13}=Q_5+T_{12}+T_{14}\), rank factorizations with prescribed ranks,
CryptoMiniSat with native XORs), \(p=5\), subgroup fixing \(x\), 130 s per
instance (`r356_r350.txt`): rank triples \((7,6,7),(6,6,6),(8,0,8),(5,5,5),
(4,4,4),(4,3,4)\) all UNKNOWN. The encoding does not even recover a
decomposition below the cost 23 induced by LB34, so it decides nothing
about the targets (total \(\le11\) at \(p=5\), \(\le24\) at \(p=7\)). The
counting heuristic (\(\approx0.55p^2\), i.e. 14 and 27) says these
targets are below the generic minimum anyway; the balanced invariant
route is not expected to beat the unbalanced bounds 12 and 25 at small
\(p\).

## Round 351: the point-set step is the sums-differences problem (R039)

**Identification.** The point-set step of R037/R038 asks for finite
\(E\subset\mathbb Z^2\) on which three linear forms take few values
(\(M=\max\) of the three numbers) while a fourth is injective, and uses
only the ratio \(\alpha_E=\log|E|/\log M\). This is exactly the
sums-differences problem of Bourgain and Katz–Tao. In the notation of
Tao (arXiv:2511.15135): \(\pi_r(x,y)=x+ry\), \(\pi_\infty(x,y)=y\), and
\(\mathrm{SD}(R;s)\) is the least exponent with
\(|\pi_s(E)|\le(\max_{r\in R}|\pi_r(E)|)^{\mathrm{SD}(R;s)}\) for all finite
\(E\subset\mathbb Q^2\); it is invariant under projective maps of the
slopes. For the subgroup fixing the \(x\)-group and the code
\((a,b,a+b,a+\lambda b)\) the forms are \(i,\ j,\ i+\lambda j\) and the
target is \(i+(\lambda-1)j\): slopes \(R=\{0,\infty,\lambda\}\),
\(s=\lambda-1\). Dividing slopes by \(\lambda\) and applying
\(r\mapsto r/(r-1)\) (which fixes 0 and exchanges \(1,\infty\)):
\[
\mathrm{SD}_\lambda:=\mathrm{SD}(\{0,\infty,\lambda\};\lambda-1)=\mathrm{SD}(\{0,1,\infty\};1-\lambda).
\]
For \(\lambda=2\) this is the classical exponent
\(\mathrm{SD}(\{0,1,\infty\};-1)\) (harmonic position); for \(\lambda=3\)
it is \(\mathrm{SD}(\{0,1,\infty\};-2)\).

**Theorem (R039).** Let \(\lambda\ge2\) be a fixed integer and
\(\alpha<\mathrm{SD}_\lambda\). There is \(c=c(\lambda,\alpha)>0\) such that
for all primes \(p\), every lift of the code form of
\((a,b,a+b,a+\lambda b)\) over \(\mathbb F_p\) that is invariant under the
translation subgroup fixing the \(x\)-group has half-rank at least
\(c\,p^{2-1/\alpha}\).

*Proof.* By the definition of \(\mathrm{SD}_\lambda\) there is a finite
\(E_0\subset\mathbb Q^2\) with \(|\pi_s(E_0)|>M_0^{\alpha}\), \(M_0\) the
maximum of the three small projections. Keep one point for each value of
\(\pi_s\) and clear denominators: \(E\subset\mathbb Z^2\), target
injective on \(E\), \(|E|\ge M^{\alpha}\), \(M\le M_0\). Now repeat the
proof of R038 with \(E\) in place of the triangle: for \(p\) larger than
the differences of target values on \(E\) choose \(n\) with
\(|E|^n\le p<|E|^{n+1}\), random multipliers \(u\in\mathbb F_p^n\), and
map \(E^n\ni((x_k,y_k))_k\mapsto(\sum u_kx_k,\sum u_ky_k)\in\mathbb F_p^2\).
The three small forms take at most \(M^n\le p^{1/\alpha}\) values on the
image. Two distinct points have the same target value with probability
\(1/p\) (their target difference is a nonzero vector with entries nonzero
mod \(p\) or zero), so some \(u\) leaves at most \(|E|^{2n}/2p\le|E|^n/2\)
colliding pairs; deleting one point of each gives \(P\) with target
injective and \(|P|\ge|E|^n/2\ge p/(2|E|)\). The key inequality and the
averaging step of R037 give cost \(\ge p|P|/M^n\ge p^{2-1/\alpha}/(2|E|)\),
and half-rank \(\ge\) cost\(/6\). Small \(p\) are absorbed in \(c\).
\(\square\)

**Consequences from the literature** (not re-proved here; see
LITERATURE.md).

* \(\lambda=2\): \(1.77898\le\mathrm{SD}_2\le11/6\) (Lemm 2015; Katz–Tao
  1999). Hence the invariant half-rank is at least \(c\,p^{1.4378}\)
  (\(2-1/1.77898=1.43788\)); this replaces the exponent 1.398 of round
  348 (the six-point and ten-point configurations give
  \(\alpha=1.631,\ 1.661\)). The constant is not explicit.
* Ceiling: the point-set method with sets lifted from \(\mathbb Z^2\)
  cannot give an exponent above \(2-6/11=1.4545\) for \(\lambda=2\). So
  for the harmonic candidate the remaining room of this method is
  \([1.4378,1.4545]\), not up to \(3/2\).
* \(\lambda=3\): from the seven-point configuration of round 348,
  \(\mathrm{SD}_3\ge\log7/\log3=1.7712\) (exponent 1.4354); no better
  explicit value was located. Tao's theorem gives
  \(2-c_2/\log\lambda\le\mathrm{SD}_\lambda\le2-c_1/\log\lambda\): the
  ceiling of the method tends to \(3/2\) as \(\lambda\) grows, and is
  strictly below \(3/2\) for each fixed \(\lambda\).

For the other three subgroups the same theorem holds with the cross
ratio of the corresponding four directions; for \(\lambda=2\) these were
not worked out this round (R038 stands for them).

## Round 352: all four subgroups, and non-uniform measures for \(\lambda\ge3\)

**All four subgroups.** For the subgroup fixing group \(g\), the proof of
R038 uses a plane with three small linear forms and a target form.
Normalizing the three small slopes to \(\{0,1,\infty\}\), the target slope
\(s_g\) is (exact computation, `experiments/a-strength/r360.py`):
\(\lambda=2\): \(-1,\tfrac12,\tfrac12,2\) for \(g=x,y,z,w\);
\(\lambda=3\): \(-2,\tfrac23,\tfrac13,3\); in general \(s_g\) lies in the
orbit of \(1-\lambda\) under the six projective maps permuting
\(\{0,1,\infty\}\) (checked for \(\lambda=2,\dots,5\)). By projective
invariance the same exponent \(\mathrm{SD}_\lambda\) governs all four
subgroups. **R039 therefore holds for each of the four subgroups**; in
particular the exponent 1.4378 for \(\lambda=2\).

**Entropy form.** In Tao's definition \(\mathrm{SD}(R;s)\) is the least
constant with \(H(\pi_s(X,Y))\le\mathrm{SD}\cdot\max_{r\in R}H(\pi_r(X,Y))\)
for all \(\mathbb Q\)-valued random variables; the equivalence with the
cardinality form used in the proof of R039 is quoted there from
Green–Ruzsa (not re-proved here). So any probability vector on a finite
configuration gives a lower bound for \(\mathrm{SD}\).

**Proposition (\(\lambda\ge3\)).** On the seven points
\(\{(0,1),(0,2),(\lambda,0),(\lambda,1),(\lambda,2),(2\lambda,0),(2\lambda,1)\}\)
with weights \((94,94,107,355,107,121.5,121.5)/1000\): the entropies of
\(i\), \(j\), \(i+\lambda j\) are \(0.978822,\ 0.979999,\ 0.979999\) and
the entropy of the target \(i+(\lambda-1)j\) (injective for
\(\lambda\ge3\)) is \(1.802650\) (natural logarithms; direct evaluation).
Hence
\[
\mathrm{SD}_\lambda\ \ge\ 1.8394\qquad(\lambda\ge3),
\]
and by R039 invariant lifts of the code form of \((a,b,a+b,a+\lambda b)\),
\(\lambda\ge3\) fixed, for each of the four subgroups, have half-rank at
least \(c\,p^{1.4563}\) (\(2-1/1.8394\)). (Numerical optimum on this
configuration: \(1.84018\). The incidence pattern of the three small
forms does not depend on \(\lambda\); for \(\lambda=2\) two target values
coincide.)

**Comparison.** For \(\lambda=2\) the method cannot exceed
\(2-6/11=1.4545\) (Katz–Tao); for \(\lambda\ge3\) it already gives
\(1.4563\). So in the invariant model the non-harmonic codes are provably
ahead of what this method can ever show for the harmonic one. Sanity
checks of the optimizer: the \(\lambda=2\) triangle gives \(1.72598\)
(Ruzsa's value \(\log27/\log(27/4)\)), the \(\lambda=2\) grid
\(\{0,1,2\}^2\) gives \(1.7729\) (below Lemm's \(1.77898\)). The values
for larger grids in `r360_results.txt` come from a weak local optimizer
and are not optimal.

## Round 353: better weighted configurations for \(\lambda=3,4,5\)

Optimizer `experiments/a-strength/r361.py` (SLSQP on the constraints
\(H(\text{target})\ge r\,H_k\), restarts), supports
\(\{0,\lambda,\dots,(m-1)\lambda\}\times\{0,\dots,n-1\}\); certification
`r361b.py`: weights rounded to integers over \(10^4\) and all four
entropies re-evaluated directly (`r361b_results.txt`, which lists the
weights).

| \(\lambda\) | support | \(H(i)\) | \(H(j)\) | \(H(i+\lambda j)\) | \(H(\)target\()\) | certified ratio | exponent \(2-1/\alpha\) |
|---|---|---|---|---|---|---|---|
| 3 | \(4\times3\), 12 points | 1.036725 | 1.036632 | 1.037052 | 1.919157 | 1.8505 | 1.4596 |
| 4 | \(5\times4\), 18 points | 1.289389 | 1.289891 | 1.289170 | 2.424858 | 1.8798 | 1.4680 |
| 5 | \(5\times5\), 25 points | 1.447563 | 1.447563 | 1.448118 | 2.741369 | 1.8930 | 1.4717 |

Hence \(\mathrm{SD}_3\ge1.8505\), \(\mathrm{SD}_4\ge1.8798\),
\(\mathrm{SD}_5\ge1.8930\), and by R039 (all four subgroups) invariant
lifts have half-rank at least \(c\,p^{1.4596}\), \(c\,p^{1.4680}\),
\(c\,p^{1.4717}\) for \(\lambda=3,4,5\). Larger grids for \(\lambda=3\)
(\(5\times4\), \(5\times5\), unit grid \(10\times4\)) gave no more than
\(1.8511\) numerically; for \(\lambda=2\) the same optimizer gives
\(1.7729\) on \(3\times3\) and \(4\times4\) grids (Lemm's \(1.77898\) uses
a different support). The increase with \(\lambda\) agrees with Tao's
\(2-c/\log\lambda\). These lower bounds for sums-differences exponents at
slopes \(-2,-3,-4\) may well be known (Tao's paper plots machine-found
values); no novelty is claimed for them, only their use in R039.

## Round 354: R039 for \(\lambda\ge3\) without the quoted equivalence (type classes)

**Lemma.** Let \(E\subset\mathbb Z^2\) be finite with the target form
injective on \(E\), \(w\) a rational probability vector on \(E\),
\(h=H(w)\), \(h_k\) the entropies of the images of \(w\) under the three
small forms, and \(\alpha<h/\max_kh_k\). Then the conclusion of R039 holds
with this \(\alpha\).

*Proof.* Let \(N_0\) be a common denominator of \(w\), \(N=tN_0\), and
\(E_N\subseteq E^N\) the type class (every \(e\) occurs \(w_eN\) times):
\(|E_N|\ge(N+1)^{-|E|}e^{Nh}\). A small form applied coordinatewise maps
\(E_N\) into one type class of sequences of its values, of size at most
\(e^{Nh_k}\). Take \(t\) maximal with \(|E_N|\le p\) (so
\(|E_N|\ge p/|E|^{N_0}\), \(N=O(\log p)\)) and use \(E_N\) instead of
\(E^n\) in the proof of R039: random multipliers \(u\in\mathbb F_p^N\),
image point \(\sum_tu_te_t\). The value of a small form at the image
depends only on the sequence of its values, so it takes at most
\(e^{Nh_k}\le((N+1)^{|E|}|E_N|)^{h_k/h}\) values; the collision argument
for the target is unchanged and leaves \(|P|\ge|E_N|/2\). Hence
\(|P|/\max\ge\tfrac12|E_N|^{1-\max h_k/h}(N+1)^{-|E|}\ge c\,p^{1-1/\alpha}\).
\(\square\)

So the exponents 1.4596, 1.4680, 1.4717 (\(\lambda=3,4,5\)) depend only on
the certified entropies of round 353 (the target is injective on those
grids: checked) and on R037; only the \(\lambda=2\) value 1.4378 and the
ceiling \(2-6/11\) rest on quoted theorems. The manuscript
`papers/invariant_lower_bound.tex` (now 6 pages) has a new Section 6 with
this lemma, the theorem, the cross-ratio statement and the table.
