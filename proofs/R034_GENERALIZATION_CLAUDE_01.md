# Orbit gadgets for Q_p: a linear criterion, and evidence that one product covers at most three rows

Claude research session, round 340. Scope: R034 generalization (upper
bounds for \(\sigma(Q_p)\), \(Q_p=\sum_{a,b}x_ay_bz_{a+b}w_{a+2b}\)).
PENDING AUDIT. Complements the owner's R034_GENERALIZATION_01.md (LB34).

Notation: \(g\) is the code translation \(b\mapsto b+1\) (fixes every
\(x_a\); \(y_\beta\mapsto y_{\beta+1}\), \(z_\gamma\mapsto z_{\gamma+1}\),
\(w_\delta\mapsto w_{\delta+2}\)); \(W\) the span of the \(y,z,w\)
variables; \(\operatorname{Tr}=\sum_{j<p}g^j\). Row \(a\) of \(Q_p\) is
\(x_aT_a\), \(T_a=\sum_\beta y_\beta z_{a+\beta}w_{a+2\beta}
=\operatorname{Tr}(y_0z_aw_a)\).

## 1. Criterion (R035)

**Proposition.** Let \(P,P'\in\Lambda^2W\) with
\(\operatorname{Tr}(PP')=0\), and let \(R\) be the set of rows \(a\) with
\[
T_a\in S(P,P'):=\operatorname{Tr}(W\cdot P)+\operatorname{Tr}(W\cdot P').
\]
Then there are linear forms \(\lambda_a,\mu_a\in W\) (\(a\in R\)) such
that, with \(A=\sum_{a\in R}x_a\lambda_a+P'\), \(B=\sum_{a\in R}x_a\mu_a+P\),
\[
\sum_{j<p}g^j(A)\,g^j(B)=\sum_{a\in R}x_aT_a+\sum_{a<a'}x_ax_{a'}N_{aa'},
\qquad N_{aa'}=\operatorname{Tr}(\lambda_a\mu_{a'}+\lambda_{a'}\mu_a),
\]
and the \(N_{aa'}\) are \(g\)-invariant elements of \(\Lambda^2W\).
Conversely, if one product \(AB\) with \(A,B\) of this shape has an orbit
sum equal to \(\sum_{a\in R}x_aT_a\) modulo terms of \(x\)-degree two,
then \(\operatorname{Tr}(PP')=0\) and \(T_a\in S(P,P')\) for \(a\in R\).

*Proof.* \(g\) fixes the \(x_a\), so
\(\sum_jg^j(AB)=\operatorname{Tr}(PP')+\sum_ax_a\operatorname{Tr}(\lambda_aP+\mu_aP')
+\sum_{a,a'}x_ax_{a'}\operatorname{Tr}(\lambda_a\mu_{a'})\); the diagonal
terms \(a=a'\) vanish because \(x_a^2=0\). The elements
\(\operatorname{Tr}(\lambda P+\mu P')\), \(\lambda,\mu\in W\), are exactly
\(S(P,P')\) (\(\operatorname{Tr}\) is linear). \(\square\)

So whether a pair \((P,P')\) is a gadget for a set of rows is a LINEAR
question, and the rows are decided independently of each other.

**Cost of the corrections.** All \(N_{aa'}\), for all gadgets using the
same \(g\), lie in the space \(I_2\) of \(g\)-invariant elements of
\(\Lambda^2W\), of dimension \(\binom{3p}{2}/p=(9p-3)/2\) (every orbit of
pair monomials has size \(p\)). Writing the total residual as
\(\sum_k\xi_kE_k\) over a basis \(E_k\) of \(I_2\), with
\(\xi_k\in\Lambda^2X\), costs at most \((9p-3)/2\) products in total.
Hence: **if every orbit can cover \(m\) rows with \(k\) products, then
\(\sigma(Q_p)\le kp\lceil p/m\rceil+(9p-3)/2\)**. The question is the
ratio \(m/k\); LB34 has \(m/k=3\).

## 2. Evidence that m = 3 is the maximum for one product (k = 1)

Not a proof.

- Random search with the criterion (`experiments/a-strength/r350.py`,
  `r350b.py`, `r350c.py`): sparse cross-type \(P,P'\) (up to 4 + 4
  monomials; 150000 trials, 3840 valid pairs at p = 5), the family
  \(P'=u\ell\), \(P=u\ell'+\ell\ell''\) (40000 trials at p = 5, 20000 at
  p = 7), and the family \(P'=uv\), \(P=u\ell'+v\ell''\) with forms of
  weight up to 6 (p = 5) and 8 (p = 7). Maximum number of covered rows in
  every run: 3.
- SAT search with arbitrary factors (`r349.py`, CryptoMiniSat): three rows
  at p = 5 found in 11 s (a gadget different from LB34's:
  \(A=x_0w_3+x_2z_0+y_3z_4\), \(B=x_1w_2+x_2z_3+x_2z_4+y_3w_3+y_4z_4\));
  four rows at p = 5 and p = 7, five rows at p = 5: undecided at 260 to
  270 s. Two products per orbit covering all seven rows at p = 7
  (ratio 3.5): undecided at 270 s.
- In all examples the number of covered rows equals the number of
  monomials of \(P\) and \(P'\) together (three), each monomial giving one
  row: a monomial \(y_\beta z_\gamma\) can only produce row
  \(\gamma-\beta\), a monomial \(y_\beta w_\delta\) row \(\delta-2\beta\),
  a monomial \(z_\gamma w_\delta\) row \(2\gamma-\delta\).
- Parameter count: \(P,P'\) have about \(6p^2\) cross coefficients and the
  multipliers \(6pm\); the conditions (all invariant cubic orbits, about
  \(4p^2\) per row) number \(4p^2m\). For large \(p\) this allows only
  \(m\approx1.5\) in general position; the known gadgets beat the count
  through shared variables.

## 3. Reading

Within decompositions built from \(g\)-orbits of products whose factors
are linear in \(x\) plus pure, a subquadratic bound needs gadgets with
unbounded \(m/k\). The evidence points to \(m/k\le3\), i.e. to
\(\sigma(Q_p)\le p^2/3+O(p)\) being the limit of THIS construction class.
A better bound would have to use a different mechanism (factors not of
this shape, or orbits of a different group).

## 4. Exhaustive check at p = 5 (round 341)

`experiments/a-strength/r351_gen.py`, `r351.c` (criterion of section 1,
exact linear algebra, no solver): all pairs \((P,P')\) of sums of
cross-type monomials (\(yz\), \(yw\), \(zw\); 75 monomials) with
\(\operatorname{Tr}(PP')=0\), the first monomial of \(P'\) taken up to
translation:

| \(\lvert P'\rvert\le\) | \(\lvert P\rvert\le\) | pairs | valid | rows covered: 0 / 1 / 2 / 3 / 4 / 5 |
|---:|---:|---:|---:|---|
| 1 | 6 | 3 298 571 475 | 810 870 | 0 / 802 870 / 7 480 / 520 / 0 / 0 |
| 2 | 4 | 1 465 840 500 | 19 621 035 | 19 031 680 / 583 355 / 5 600 / 400 / 0 / 0 |
| 3 | 3 | 3 009 586 875 | 2 849 085 | 1 299 530 / 1 388 355 / 151 680 / 9 520 / 0 / 0 |

No pair covers four rows. (Pure parts with same-group monomials and
supports beyond these sizes are not covered by this enumeration.)

## 5. The invariant model: a clean combinatorial problem behind the barrier

Let \(H=\langle g\rangle\). Every decomposition built from \(g\)-orbits
of products plus \(g\)-invariant corrections is an \(H\)-invariant lift,
and for an \(H\)-invariant lift the three complementary cross-pair blocks
are \(H\)-invariant tensors \(T_{12},T_{13},T_{14}\) with
\(T_{12}+T_{13}+T_{14}=Q_p\) and flattening ranks at most the rank of the
lift (as in LB11). So \(\sigma^H(Q_p)\ge R^H_{\rm bal}(Q_p)/6\), where
\(R^H_{\rm bal}\) is the least rank sum over \(H\)-invariant
\(T_{12},T_{13},T_{14}\).

Over a field \(K\supseteq\mathbb F_2\) with a primitive \(p\)-th root of
unity use the Fourier bases \(v_{y,r_2},v_{z,r_3},v_{w,r_4}\) for
\(y,z,w\) (the \(x_a\) are fixed by \(H\)). The invariant four-tensors are
spanned by \(x_a\otimes v_{r_2}\otimes v_{r_3}\otimes v_{r_4}\) with
\(r_2+r_3+2r_4=0\), so they are three-tensors \(X[a,r_2,r_4]\); the
target is \(X[a,r_2,r_4]=\zeta^{-a(r_2+r_4)}\) up to normalization. An
invariant \(T_{12}\) is block diagonal in \(r_2\) with arbitrary
\(p\times p\) blocks in \((a,r_4)\); \(T_{14}\) is block diagonal in
\(r_4\); \(T_{13}\) in \(r_3=-r_2-2r_4\). The rank in the \(a\)-direction
does not depend on the basis of the \(a\)-axis; changing it to
\(c\mapsto\) (inverse Fourier) turns the target into
\(Y[c,r_2,r_4]=\delta_{c=r_2+r_4}\). Therefore:

**Problem (\(\star\)).** Points \((i,j)\in\mathbb Z_p^2\); three parallel
classes of lines: \(i=\) const, \(j=\) const, \(i+2j=\) const. Attach to
every line \(\ell\) a subspace \(S_\ell\subseteq K^p\) such that for every
point \((i,j)\) the basis vector \(e_{i+j}\) lies in the sum of the three
subspaces of the lines through it. Minimize \(\sum_\ell\dim S_\ell\).

\(R^H_{\rm bal}(Q_p)\) is the minimum of (\(\star\)). (The vector
\(e_{i+j}\) is constant along the fourth direction; this is the picture
of the four pairwise independent linear forms of the code.) Taking
\(S_\ell=K^p\) on the \(p\) lines of one class gives \(p^2\); so does
\(S_{i=\cdot}=\{\sum\text{coordinates}=0\}\), \(S_{j=\cdot}=\langle
e_0\rangle\). The trivial lower bound is \(p\).

**Open (and the real question for this direction):** is the minimum of
(\(\star\)) of order \(p^2\)? If yes, every decomposition of \(Q_p\)
whose lift is invariant under a translation subgroup of order \(p\)
fixing a variable group needs \(\Omega(p^2)\) products, which would
explain the bound of three rows per product and close the whole
construction class of LB34. If no, a cheap solution of (\(\star\)) is a
recipe for a better construction (it would still have to be realized by
an exterior lift). Restricted to two classes of lines the problem reads:
subspaces \(U_i,V_j\) with \(e_{i+j}\in U_i+V_j\); equivalently split the
cyclic-group tensor \(\sum e_i\otimes e_j\otimes e_{i+j}\) as \(U+V\)
minimizing the sum of the ranks of the slices of \(U\) along the first
axis and of \(V\) along the second.

## 6. Problem (star): small cases, a linear lower bound, and the expected order (round 342)

**Fields.** The identification \(R^H_{\rm bal}(Q_p)=\min(\star)\) of
section 5 is over a field containing a primitive \(p\)-th root of unity
(ranks do not change under field extension, but the minimum over
decompositions is taken over that field). The computations below are over
\(\mathbb F_2\) (and \(\mathbb F_4\) for \(p=3\)); they are data about the
combinatorial problem, not statements about \(Q_p\) over \(\mathbb F_2\).

**Data** (`experiments/a-strength/r352.py`, `r353.py`,
`r353_results.txt`). Two classes (\(e_{i+j}\in U_i+V_j\)): the minimum is
\(6=2p\) for \(p=3\) (exhaustive, both fields; e.g.
\(U_i=\langle\mathbf 1-e_{2i}\rangle\), \(V_j=\langle e_{2j}\rangle\));
for \(p=5\) uniform dimensions \((1,1)\) are impossible and \((1,2)\)
works (cost 15); for \(p=7\), \((1,2)\) is impossible and \((2,3)\) works
(cost 35), \((1,3)\) and \((2,2)\) undecided. Three classes: \(p=5\) has a
solution with all 15 subspaces of dimension one. So the trivial value
\(p^2\) is NOT the minimum, and the per-line dimension seen so far is
\(2/3,\ 3/5,\ \le5/7\) of \(p\) for two classes.

**Proposition (linear lower bound, two classes).** For subspaces with
\(e_{i+j}\in U_i+V_j\) and every \(m\le(p+1)/2\):
\(\sum_i\dim U_i+\sum_j\dim V_j\ge p(2m-1)/m\); with \(m=(p+1)/2\) this is
\(2p^2/(p+1)>2p-2\).

*Proof.* A solution gives a decomposition of the tensor
\(E=\sum_{i,j}e_i\otimes e_j\otimes e_{i+j}\) into
\(\sum_i\dim U_i+\sum_j\dim V_j\) rank-one tensors, each having a basis
vector \(e_i\) in the first slot (number: \(\dim U_i\)) or \(e_j\) in the
second (number: \(\dim V_j\)). Restrict the first two slots to intervals
\(I=t+\{0,\dots,m-1\}\), \(J=t'+\{0,\dots,m-1\}\): the restricted tensor is
the multiplication tensor of polynomials of degree \(<m\) (no wrap-around
since \(2m-1\le p\)), of rank at least \(2m-1\) (third flattening). Hence
\(\sum_{i\in I}\dim U_i+\sum_{j\in J}\dim V_j\ge2m-1\); summing over the
\(p^2\) pairs \((t,t')\) gives \(pm(\sum\dim U_i+\sum\dim V_j)\ge
p^2(2m-1)\). \(\square\)

This method cannot give more than a linear bound (it only uses tensor
rank of small subtensors).

**Expected order (heuristic, not a theorem).** A solution with all
dimensions \(d\) has about \(c\,p\cdot d(p-d)\) parameters (\(c\) = number
of classes) against \(p^2(p-cd)\) conditions (each point needs one vector
in a subspace of dimension \(cd\)). The count balances at
\(d=p(1-1/\sqrt2)\approx0.29p\) for two classes (cost \(\approx0.59p^2\))
and \(d=p(1-\sqrt{2/3})\approx0.18p\) for three classes (cost
\(\approx0.55p^2\)). The data fit this: \(p=5\), two classes: cost 15
(\(0.6p^2\)); three classes: 15. So the expected answer is
\(R^H_{\rm bal}(Q_p)=\Theta(p^2)\) with a constant near 0.55, hence
\(\sigma^H(Q_p)\ge cp^2\) with \(c\) near 0.09, against the \(p^2/3\) of
LB34. A proof would be a rigidity-type statement (every solution has
large total dimension although symmetric solutions cost exactly \(p^2\));
shift-covariant families \(U_i=X^iU_0\), \(V_j=X^jV_0\) and character
twists provably cost at least \(p^2\) (they force \(U_0+X^sV_0=K^p\) for
all \(s\)).

**Consequence for the direction.** Unless (\(\star\)) has unexpectedly
cheap solutions for large \(p\), constructions invariant under a
translation subgroup of order \(p\) fixing a variable group (which
includes LB34 and every orbit gadget) are quadratic, and only the
constant can improve. A subquadratic bound for \(Q_p\) must come from
decompositions without such a symmetry.


## 7. Update (round 343)

The expectation of section 6 is now partly a theorem: \(\min(\star)\ge
p\rho_p\ge\frac12p^{1+\log_72}\), see
[INVARIANT_LOWER_BOUND.md](INVARIANT_LOWER_BOUND.md) (R037). So every
orbit-gadget construction needs at least \(p^{1.356}/12\) products; the
quadratic order remains a heuristic.

## 8. The criterion R035 applied to \(\lambda=3\) (round 355): no three-row orbit product found

`experiments/a-strength/r362.py` is `r350.py` with the shift of \(w\)
equal to \(\lambda\) (criterion of section 1; random sparse cross-type
\(P,P'\) with up to 4 monomials each; `r362_results.txt`). Valid pairs
(\(\operatorname{Tr}(PP')=0\)) by number of covered rows:

| \(\lambda\) | \(p\) | trials | 0 rows | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| 2 | 7 | 1.5M | 210 | 8516 | 16606 | 61 |
| 3 | 7 | 5M | 670 | 27449 | 54757 | 0 |
| 3 | 11 | 2.5M | 86 | 5825 | 17622 | 0 |

So in this class the non-harmonic code \(\lambda=3\) has no orbit product
covering three rows (82 876 valid pairs at \(p=7\)), while for
\(\lambda=2\) about one valid pair in 400 does. This agrees with the
owner's LB38/LB41 (template covers two rows unless the cross ratio is
harmonic) on a larger class of pure parts, and leaves \((p^2+1)/2\) as
the best general bound for \(\lambda=3\). Not a proof.

Remark (both sides now point the same way): the harmonic code
\(\lambda=2\) is the one with the better constructions (\(p^2/3\)) and the
weaker provable invariant lower bound (method ceiling \(p^{1.4545}\),
R039); for \(\lambda\ge3\) the constructions are worse and the invariant
lower bounds better (\(p^{1.4596}\) and up).

## 9. Two products per orbit: a five-row gadget for \(\lambda=3\) (round 356, R040)

**Criterion for \(k\) products.** Exactly as in section 1: for pure
parts \((P_i,P_i')\), \(i\le k\), with
\(\operatorname{Tr}(\sum_iP_iP_i')=0\), the rows \(a\) with
\(T_a\in\sum_i\operatorname{Tr}(W P_i)+\operatorname{Tr}(W P_i')\) are
covered by the orbit sum of \(\sum_iA_iB_i\),
\(A_i=\sum_ax_a\lambda_{i,a}+P_i'\), \(B_i=\sum_ax_a\mu_{i,a}+P_i\), modulo
terms \(x_ax_{a'}N\) with \(N\) invariant, which are paid by the shared
corrections (at most \((9p-3)/2\) in total). The span is a sum, so two
products can cover more rows than the two separately.

**Gadget** (code \((a,b,a+b,a+3b)\), translation \(g\): \(y+1,z+1,w+3\)).
Let \(\beta=-4/3\bmod p\) and
\[
P_1=y_0w_0,\quad P_1'=y_0z_1,\qquad P_2=y_\beta w_0+z_2w_2,\quad P_2'=z_2w_0 .
\]
Both products \(P_iP_i'\) vanish (shared variable). **Computed fact:** for
every prime \(7\le p\le199\) (43 primes) the criterion gives exactly the
rows \(\{0,1,2,3,4\}\), and the explicit factors, e.g. for \(p=7\)
\[
A_1=x_0z_0+x_2y_1+y_0z_1,\ B_1=x_1w_1+y_0w_0,\quad
A_2=x_2y_0+x_4z_5+z_2w_0,\ B_2=x_3y_6+x_4z_6+y_1w_0+z_2w_2,
\]
were expanded exactly in the exterior algebra: the orbit sum of
\(A_1B_1+A_2B_2\) has no term without \(x\), its part linear in \(x\) is
\(\sum_{a\le4}x_aT_a\), and the rest has \(x\)-degree two
(`experiments/a-strength/r364.py`, `r366.py`, `r366_results.txt`). Each
product alone covers two rows; the fifth row needs both. The family was
found by search (`r363.py`) and enumeration of the shape
\(P_1=y_0w_0,P_1'=y_0z_g,P_2=y_bw_0+z_cw_e,P_2'=z_cw_0\) (`r365.py`:
solutions exactly for \(c=e=-3b/2\)).

**Consequence (R040).** Translating the gadget by \(a\mapsto a+5t\)
(\(x_{a+5t}\), \(z+5t\), \(w+5t\); commutes with \(g\)) covers
\(5\lfloor p/5\rfloor\) rows with \(2p\lfloor p/5\rfloor\) products; the
remaining \(r=p\bmod5\) rows are taken monomially (\(rp\) products). With
the corrections,
\[
\sigma\bigl(Q_p^{(\lambda=3)}\bigr)\le2p\lfloor p/5\rfloor+(p\bmod5)\,p+\frac{9p-3}2
\le\frac25p^2+O(p)
\]
for the primes \(7\le p\le199\) (verified gadget), and for all primes
\(p\ge7\) once the identity is proved for general \(p\) (not done; the
factors have the same shape for all tested \(p\)). This is smaller than
the previous general bound \((p^2+1)/2\) for \(p=61\) and every prime
\(67\le p\le199\) (e.g. \(p=61\): 1798 against 1861; \(p=199\): 17212
against 19801), not for \(p\le59\). The full decomposition (with the
corrections written out) was not expanded; the bound uses the correction
count of section 1.

Ratio rows/products per orbit: \(\lambda=3\): now \(5/2\) (was 2);
\(\lambda=2\): 3 (two products gave at most 6 rows in the same search).

## 10. Closed form and hand proof of the five-row gadget, for every \(\lambda\) (round 357)

Code \((a,b,a+b,a+\lambda b)\) over \(\mathbb F_p\), \(p\nmid\lambda(\lambda^2-1)\);
\(g\): \(y_i\mapsto y_{i+1}\), \(z_i\mapsto z_{i+1}\),
\(w_i\mapsto w_{i+\lambda}\), \(x\) fixed. A monomial \(y_iz_jw_k\) lies in
\(T_a=\operatorname{Tr}(y_0z_aw_a)\) iff \(j-i=a\) and \(k-\lambda i=a\);
then \(\operatorname{Tr}(y_iz_jw_k)=T_a\). Put
\[
c=\lambda-1,\quad \beta=-\tfrac{\lambda+1}{\lambda},\quad
c_1=\tfrac{\lambda^2-1}{\lambda},\quad c_2=\tfrac{(\lambda-1)^2}{\lambda},
\]
let \(\gamma\) be any row different from \(0,\lambda-1,\lambda,\lambda+1\), and
\[
\begin{aligned}
A_1&=x_0z_0+x_cy_\beta+y_0z_\gamma, & B_1&=x_\gamma w_\gamma+y_0w_0,\\
A_2&=x_cy_0+x_{\lambda+1}z_{c_1}+z_cw_0, &
B_2&=x_\lambda y_{-1}+x_{\lambda+1}z_{c_2}+y_\beta w_0+z_cw_c .
\end{aligned}
\]

**Proposition (R040, general form).**
\(\sum_{j<p}g^j(A_1B_1+A_2B_2)=\sum_{a\in R}x_aT_a+(\text{terms of }x\text{-degree two})\),
\(R=\{0,\gamma,\lambda-1,\lambda,\lambda+1\}\).

*Proof.* Terms without \(x\): \(y_0z_\gamma\cdot y_0w_0=0\) and
\(z_cw_0\cdot(y_\beta w_0+z_cw_c)=0\). Terms linear in \(x\), product by
product:

| product of terms | monomial | fate |
|---|---|---|
| \(x_0z_0\cdot y_0w_0\) | \(x_0\,y_0z_0w_0\) | row 0 |
| \(y_0z_\gamma\cdot x_\gamma w_\gamma\) | \(x_\gamma\,y_0z_\gamma w_\gamma\) | row \(\gamma\) |
| \(x_cy_\beta\cdot y_0w_0\) | \(x_c\,y_0y_\beta w_0\) | cancels with the next line (same monomial) |
| \(x_cy_0\cdot y_\beta w_0\) | \(x_c\,y_0y_\beta w_0\) | cancels |
| \(x_cy_0\cdot z_cw_c\) | \(x_c\,y_0z_cw_c\) | row \(c=\lambda-1\) |
| \(z_cw_0\cdot x_\lambda y_{-1}\) | \(x_\lambda\,y_{-1}z_cw_0\) | \(c+1=\lambda\), \(0+\lambda=\lambda\): row \(\lambda\) |
| \(x_{\lambda+1}z_{c_1}\cdot y_\beta w_0\) | \(x_{\lambda+1}\,y_\beta z_{c_1}w_0\) | \(c_1-\beta=\lambda+1\), \(-\lambda\beta=\lambda+1\): row \(\lambda+1\) |
| \(x_{\lambda+1}z_{c_1}\cdot z_cw_c\) | \(x_{\lambda+1}\,z_cz_{c_1}w_c\) | cancels in the trace with the next line |
| \(z_cw_0\cdot x_{\lambda+1}z_{c_2}\) | \(x_{\lambda+1}\,z_{c_2}z_cw_0\) | \(g^{c/\lambda}\) maps it to the previous monomial: \(c_2+c/\lambda=c\), \(c+c/\lambda=c_1\), \(\lambda\cdot c/\lambda=c\) |

These are all products of an \(x\)-term of one factor with a pure term
of the other. Each surviving monomial is \(x_a\) times one monomial of
\(T_a\), whose trace is \(T_a\). \(\square\)

Machine check of the closed form by direct expansion, without any
solver: `experiments/a-strength/r367.py` (3721 triples
\((\lambda,p,\gamma)\), \(2\le\lambda\le11\), \(p<60\): no failure;
\(\lambda=3,\gamma=1\) for all primes \(5\le p<200\)).

**Corollary.** With \(\gamma\) chosen so that \(R\) is a complete residue
system modulo 5 (possible iff the integer \(\lambda\not\equiv0,\pm1\pmod5\);
\(\lambda=3\): \(\gamma=1\), \(R=\{0,\dots,4\}\); \(\lambda=2\): \(\gamma=4\)),
the translates \(R+5t\), \(0\le t<T\), \(5T+\lambda+3\le p\), are disjoint
and cover \(5T\) rows; hence for every prime \(p>\lambda+1\)
\[
\sigma(Q_p^{(\lambda)})\le\tfrac25p^2+O_\lambda(p)\qquad(\lambda\equiv2,3\bmod5),
\]
and for \(\lambda=3\) precisely
\(2p\lfloor p/5\rfloor+(p\bmod5)p+(9p-3)/2\) for all primes \(p\ge5\).
**R040 is now proved for all \(p\)** (by hand, pending audit), no longer
only for \(p\le199\). For \(\lambda=2\) this is weaker than LB34.

**Structure.** The gadget is a chain: the second product is linked to the
first through the shared pure variables \(y_0,w_0\) (the cancelling pair
\(x_cy_0y_\beta w_0\)); product 1 yields 2 rows, product 2 yields 3. If a
third product can be linked to the second in the same way and again
yields 3 rows, chains of \(k\) products would give \(3k-1\) rows, i.e.
ratio tending to 3 for every \(\lambda\). Not yet examined.

## 11. Hub and spokes: \(1+m\) products per orbit cover \(2+3m\) rows (round 358, R041)

Search (`experiments/a-strength/r368.py`: third product on top of the
five-row gadget, \(p=11\), \(\lambda=3\)) found 550 third products giving
8 rows with 3 products; analysis of the factors (`r369.py`, `r364.py`)
shows that every product is linked only to the first one. General form,
for every \(\lambda\) and prime \(p\nmid\lambda(\lambda^2-1)\):

**Hub.** \(A_0=x_0z_0+y_0z_\gamma+(\text{additions})\),
\(B_0=x_\gamma w_\gamma+y_0w_0\); rows \(0,\gamma\).

**Spoke of type Z**, parameter \(v\ne0\); rows
\(\lambda v,\ (1-\lambda)v,\ -\lambda v\):
\[
A=x_{-\lambda v}w_0+x_{\lambda v}w_{\lambda v}+y_0z_{(1-\lambda)v},\qquad
B=x_{(1-\lambda)v}w_{(1-\lambda)v}+y_0z_{\lambda v}+y_vz_{(1-\lambda)v},
\]
hub addition \(x_{-\lambda v}z_{\lambda v}+x_{\lambda v}z_{-\lambda v}\).
*Check of the \(x\)-linear terms:* \(x_{\lambda v}w_{\lambda v}\cdot y_0z_{\lambda v}\)
(row \(\lambda v\)); \(y_0z_{(1-\lambda)v}\cdot x_{(1-\lambda)v}w_{(1-\lambda)v}\)
(row \((1-\lambda)v\)); \(x_{-\lambda v}w_0\cdot y_vz_{(1-\lambda)v}\)
(\((1-\lambda)v-v=-\lambda v\), \(0-\lambda v\): row \(-\lambda v\));
\(x_{-\lambda v}w_0\cdot y_0z_{\lambda v}\) equals the hub term
\(x_{-\lambda v}z_{\lambda v}\cdot y_0w_0\); \(x_{\lambda v}w_{\lambda v}\cdot
y_vz_{(1-\lambda)v}\) is mapped by \(g^{-v}\) to
\(x_{\lambda v}y_0z_{-\lambda v}w_0\), the other hub term. Pure part:
\(y_0z_{(1-\lambda)v}\cdot(y_0z_{\lambda v}+y_vz_{(1-\lambda)v})=0\).

**Spoke of type S**, parameter \(t\ne0\); rows
\((\lambda-1)t,\lambda t,(\lambda+1)t\): the second product of section 10
with all indices multiplied by \(t\); hub addition \(x_{ct}y_{\beta t}\).

**Proposition (R041).** For sets \(V,T\) of parameters such that the rows
\(0,\gamma\), the Z-triples and the S-triples are pairwise distinct, the
orbit sum of the hub and the \(m=|V|+|T|\) spokes is
\(\sum_{a\in R}x_aT_a\) modulo \(x\)-degree two, \(|R|=2+3m\). (Spokes
interact only with the hub, and the hub additions multiply only
\(y_0w_0\) and \(x_\gamma w_\gamma\); the latter gives \(x\)-degree two.)
Machine check by direct expansion, no solver:
`experiments/a-strength/r370.py`, 108 instances
(\(\lambda\in\{2,3,4,5\}\), primes up to 113), all verified.

**What it gives.** Ratio rows/products per orbit \((2+3m)/(1+m)\): \(8/3\)
at \(m=2\), tending to 3. For \(\lambda=3\) this beats \(5/2\) of R040;
examples: \(p=11\): 4 products per orbit cover all 11 rows; \(p=17\): 6
products cover all 17 rows. With the safe correction count \((9p-3)/2\):
\(p=11\): 92, \(p=17\): 177, \(p=23\): 332 products (R040: 103, 211, 355;
old bound \((p^2+1)/2\): 61, 145, 265). A randomized greedy choice of
disjoint triples covers only about 85% of the rows for large \(p\), so
with this packing the count is worse than R040 beyond \(p\approx80\)
(`r370_results.txt`). **Open:** (i) near-perfect packings of
\(\mathbb Z_p\setminus\{0,\gamma\}\) by triples \(v\{\lambda,1-\lambda,-\lambda\}\)
and \(t\{\lambda-1,\lambda,\lambda+1\}\), which would give
\(\sigma\le p^2/3+O(p)\) for every \(\lambda\) (the constant of LB34);
(ii) the true number of corrections (the count \((9p-3)/2\) dominates for
small \(p\)); (iii) whether any linked product yields four rows, i.e. a
ratio above 3. Every product seen so far has three pure monomials and
yields at most three rows.

## 12. Full verified decompositions for \(\lambda=3\) below \((p^2+1)/2\) (round 359, R042)

`experiments/a-strength/r371.py`: (1) exact maximum packing of rows by
spoke triples (MaxSAT, RC2); (2) the \(x\)-degree-two residual
\(\sum_{a<a'}x_ax_{a'}N_{aa'}\) of the orbit products is written as
\(\sum_{k\le r}\xi_kE_k\) with \(\xi_k\in\Lambda^2X\), \(E_k\) invariant
pure quadrics, \(r\) = rank of the matrix (pairs \(a<a'\)) \(\times\)
(orbit classes of pure pairs); (3) uncovered rows are added monomially;
(4) the complete list of products is expanded and compared with \(Q_p\).

| \(p\) | triples (max possible) | orbit products | corrections \(r\) (safe count) | uncovered rows | total | \((p^2+1)/2\) | full expansion \(=Q_p\) |
|---|---|---|---|---|---|---|---|
| 7 | 1 (1) | 14 | 4 (30) | 2 | 32 | 25 | yes |
| 11 | 3 (3) | 44 | 13 (48) | 0 | **57** | 61 | yes |
| 13 | 3 (3) | 52 | 12 (57) | 2 | 90 | 85 | yes |
| 17 | 5 (5) | 102 | 19 (75) | 0 | **121** | 145 | yes |
| 19 | 5 (5) | 114 | 20 (84) | 2 | **172** | 181 | yes |
| 23 | 6 (7) | 161 | 24 (102) | 3 | **254** | 265 | yes |
| 29 | 8 (9) | 261 | 32 (129) | 3 | **380** | 421 | yes |
| 31 | 9 (9) | 310 | 33 (138) | 2 | **405** | 481 | yes |
| 37 | 11 (11) | 444 | 45 (165) | 2 | **563** | 685 | yes |
| 41 | 12 (13) | 533 | 46 (183) | 3 | **702** | 841 | yes |
| 43 | 13 (13) | 602 | 48 (192) | 2 | **736** | 925 | yes |
| 47 | 14 (15) | 705 | 55 | 3 | 901 | 1105 | not expanded |
| 53 | 16 (17) | 901 | 58 | 3 | 1118 | 1405 | not expanded |
| 59 | 19 (19) | 1180 | 73 | 0 | 1253 | 1741 | not expanded |
| 61 | 19 (19) | 1220 | 68 | 2 | 1410 | 1861 | not expanded |

**R042.** \(\sigma(Q_p^{(\lambda=3)})\le57,121,172,254,380,405,563,702,736\)
for \(p=11,17,19,23,29,31,37,41,43\), each by an explicit decomposition
whose full expansion equals \(Q_p\). Witness files
`witness_lam3_p11.json`, `witness_lam3_p17.json`, `witness_lam3_p31.json`
are checked by the independent verifier `r372.py` (it only parses the
products and multiplies). The previous best for \(\lambda=3\) at
\(p=11\) was 61 (owner, LB12; the LB34-type construction gave 67).

Observations: the maximum packing is perfect or misses one triple for
every prime tested; the true number of corrections is about \(1.1p\)
to \(1.25p\), far below \((9p-3)/2\); uncovered rows are still paid
monomially (a second hub would halve that). If the packing defect stays
bounded and the corrections linear, the count is \(p^2/3+O(p)\) for
\(\lambda=3\) as well; neither is proved for general \(p\).

## 13. Extra hubs for leftover rows, choice of packing; \(\lambda=2\) comparison (round 360, R043)

`experiments/a-strength/r373.py`: as section 12, plus (a) a translated hub
\(A=x_sz_s+y_0z_{s'}\), \(B=x_{s'}w_{s'}+y_0w_s\) (rows \(s,s'\), one
product per orbit) for each pair of leftover rows; (b) up to 40 optimal
packings (RC2 with one or two random forced triples) and all choices of
\(\gamma\), keeping the smallest total. Every line is a full expansion
equal to \(Q_p\).

| \(p\) | \(\lambda=3\): total (corrections) | section 12 | \((p^2+1)/2\) | \(\lambda=2\): total | LB34 (\(\lambda=2\)) |
|---|---|---|---|---|---|
| 7 | 25 (4) | 32 | 25 | 26 | 25 |
| 11 | 57 (13) | 57 | 61 | 56 | 49 |
| 13 | **77** (12) | 90 | 85 | 77 | 71 |
| 17 | 121 (19) | 121 | 145 | 134 | 109 |
| 19 | **152** (19) | 172 | 181 | 151 | 141 |
| 23 | **228** (21) | 254 | 265 | 228 | 193 |
| 29 | **347** (28) | 380 | 421 | | |
| 31 | **369** (28) | 405 | 481 | | 353 |
| 37 | **519** (38) | 563 | 685 | | |
| 41 | **658** (43) | 702 | 841 | | |
| 43 | **691** (46) | 736 | 925 | | |

**R043.** \(\sigma(Q_p^{(\lambda=3)})\le77,152,228,347,369,519,658,691\) for
\(p=13,19,23,29,31,37,41,43\) (witnesses `witness2_lam3_p{13,19,23}.json`,
verified by `r372.py`; also \(p=7\): 25 and \(p=43\) checked by the
independent verifier, files not stored for size). Together with R042:
\(\lambda=3\) is below \((p^2+1)/2\) for every prime \(11\le p\le43\).

For \(\lambda=2\) the same construction is worse than LB34 at every
tested prime: its orbit products are as many (ratio near 3) but its
corrections are about \(p\) against \(\lfloor p/3\rfloor+2\) for LB34.
So the open improvement for both codes is the correction count; the
leading term \(p^2/3\) is the same.

## 14. Tiles: a general bound \(\sigma(Q_p^{(\lambda=3)})\le\frac{23}{68}p^2+O(p)\) (round 361, R044)

**Translation.** The map \(a\mapsto a+s\) (\(x_a\mapsto x_{a+s}\),
\(z_i\mapsto z_{i+s}\), \(w_i\mapsto w_{i+s}\), \(y\) fixed) is a symmetry
of \(Q_p\) commuting with \(g\); it sends the hub-and-spokes system of
R041 with rows \(R\) to one with rows \(R+s\).

**Definition.** A *tile* for \(\lambda\) is a choice of \(\gamma\) and of
nonzero integers \(t\in T\), \(v\in V\), \(m=|T|+|V|\), such that the
\(N=2+3m\) integers
\(R=\{0,\gamma\}\cup\bigcup_Tt\{\lambda-1,\lambda,\lambda+1\}\cup\bigcup_Vv\{\lambda,1-\lambda,-\lambda\}\)
are pairwise distinct modulo \(N\).

**Proposition (R044).** If a tile with parameters \((m,N)\) exists for
\(\lambda\), then for every prime \(p>N\), \(p\nmid\lambda(\lambda^2-1)\),
\[
\sigma\bigl(Q_p^{(\lambda)}\bigr)\le\frac{1+m}{2+3m}\,p^2+C_{\lambda,N}\,p .
\]
*Proof.* Let \([lo,hi]\) be the range of \(R\) and take the copies
\(R+s\), \(s=-lo+jN\), \(0\le j<J\), with \(-lo+(J-1)N+hi\le p-1\). All
their elements are integers in \([0,p)\), and they are pairwise distinct
(two elements of different residue mod \(N\) are different; equal
residues means the same element of \(R\) in different copies). Within
one copy the rows are distinct mod \(p\), so R041 applies to each copy:
\((1+m)p\) products cover \(N\) rows. The \(p-JN\le N+hi-lo\) remaining
rows cost \(p\) products each, the corrections at most \((9p-3)/2\).
\(\square\)

**Tiles found** (`experiments/a-strength/r374.py` exhaustive for small
\(m\); `r375.py` MaxSAT): for \(\lambda=3\): \(N=5,8,11,17,20,32,44,59,68\)
(\(m=1,2,3,5,6,10,14,19,22\)); none for \(N=14,23,26,29,\dots\) among
those tested. The largest gives \(\frac{1+m}{2+3m}=\frac{23}{68}\approx0.3382\).
Hence
\[
\sigma\bigl(Q_p^{(\lambda=3)}\bigr)\le\tfrac{23}{68}\,p^2+O(p)\quad\text{for all primes }p,
\]
improving \(\tfrac25\) (R040, the tile \(N=5\)) and \((p^2+1)/2\). Whether
tiles exist for infinitely many \(N\) (which would give
\(\tfrac13p^2+o(p^2)\)) is open; the search stopped at \(N=68\) for time.
The mechanism (translated copies, orbit sums, rows) was checked by direct
expansion for the tiles \(N=8,11,20\) at \(p=61,101,197\)
(`r376.py`, `r376_results.txt`).

**Remarks.** (i) The constant \(C\) is large (the copies are not placed
economically), so for small \(p\) the direct packings of sections 12, 13
are better; the tile bound is an asymptotic statement. (ii) Corrections:
under the translation, invariant quadrics of types \(yy\), \(zz\), \(ww\)
are fixed, those of types \(yz\), \(yw\), \(zw\) are not. A Z-spoke
contributes two \(ww\)-terms and two hub terms \(x\,x_\gamma\cdot zw_\gamma\);
an S-spoke one \(yy\)-term, two \(yz\)-terms and one hub term. So only
part of the corrections merges across copies; the rank grows linearly in
the number of copies (15, 53, 71 in the three checks). (iii) For
\(\lambda=2\) tiles exist as well (\(N=5,8,11,20,35,44\)) but LB34 already
has the coefficient \(1/3\).

## 15. Towards the barrier at ratio 3 (round 362)

**Proposition (rows \(\le\) monomials).** In the criterion of sections 1
and 9, a row \(a\) can be covered only if some cross-type monomial \(m\)
of some \(P_i\) or \(P_i'\) has \(\operatorname{row}(m)=a\), where
\(\operatorname{row}(y_iz_j)=j-i\),
\(\operatorname{row}(y_iw_k)=k-\lambda i\),
\(\operatorname{row}(z_jw_k)=(\lambda j-k)/(\lambda-1)\). Hence the number
of covered rows is at most the number of cross-type pure monomials.

*Proof.* The span \(\sum_i\operatorname{Tr}(WP_i)+\operatorname{Tr}(WP_i')\)
is contained in the span of the orbit sums \(\operatorname{Tr}(v\,m)\),
\(v\) a variable, \(m\) a pure monomial. Orbit sums of distinct orbits
are linearly independent, so \(T_a\) lies in that span only if \(T_a\)
equals some \(\operatorname{Tr}(v\,m)\), i.e. \(v\,m\) is a monomial
\(y_iz_{i+a}w_{a+\lambda i}\) of \(T_a\); then \(m\) is one of its three
sub-pairs and \(\operatorname{row}(m)=a\). \(\square\)

So a ratio above 3 needs products with more than three effective pure
monomials. **Exhaustive search** (`experiments/a-strength/r377.py`,
\(p=11\); hub pure part \(y_0w_0\); one spoke with four cross-type
monomials and termwise \(PP'=0\); \(m_0\) up to the symmetries fixing the
hub):

| \(\lambda\) | shape | spokes | rows gained: 0 / 1 / 2 / 3 / 4 |
|---|---|---|---|
| 3 | \(3+1\) | 68 880 | 33 760 / 33 862 / 1 244 / 14 / 0 |
| 3 | \(2+2\) | 55 080 | 36 931 / 17 347 / 802 / 0 / 0 |
| 2 | \(3+1\) | 68 880 | 33 810 / 33 801 / 1 225 / 44 / 0 |

No spoke gains four rows. (In the \(3+1\) cases with gain 3 one of the
three monomials of \(P\) is the hub monomial \(y_0w_0\) itself.) With
section 4 (exhaustive single products at \(p=5\)) and the random
searches, all evidence says: **\(k\) orbit products cover at most \(3k\)
rows** (conjecture; no proof). If true, every construction of this type
(orbits of the translation fixing \(x\), factors linear in \(x\) plus
pure) is limited to \(p^2/3+O(p)\), which LB34 (\(\lambda=2\)) attains and
R044 approaches for \(\lambda=3\) (\(23/68\)).

## 16. A two-product gadget with joint cancellation: six rows, ratio exactly 3, for \(\lambda=3\) (round 363)

No proof of the three-rows conjecture was found this round (a parameter
count gives about 2 rows per product in general position; the known
gadgets beat it). Instead the search with JOINT vanishing of the pure
part (`experiments/a-strength/r378.py`: two products with
\(\operatorname{Tr}(P_1P_1')=\operatorname{Tr}(P_2P_2')\ne0\); \(p=7\),
250 000 samples, 1.58 million combinations for each \(\lambda\)) gave:
maximum 6 rows with 2 products for \(\lambda=2\) and \(\lambda=3\)
(histograms in `r378_results.txt`), never 7. So the conjecture
(\(\le3k\) rows) survives also for joint cancellation, and for
\(\lambda=3\) there is a standalone two-product gadget with ratio exactly
3 (the hub-and-spokes ratio is \((2+3m)/(1+m)<3\)).

**The gadget** (`r379.py`; normal form \(a=b=0\), \(f=1\)):
\[
P_1=z_0w_0,\quad P_1'=y_cw_{-\lambda}+z_0w_e,\qquad
P_2=z_1w_0,\quad P_2'=y_gw_0+y_{c+1}w_\lambda ,
\]
with \(\operatorname{Tr}(P_1P_1'+P_2P_2')=0\) because \(g\) maps
\(z_0w_0\,y_cw_{-\lambda}\) to \(z_1w_\lambda\,y_{c+1}w_0\). For
\(\lambda=3\), enumeration of \((c,e,g)\) at \(p=7,11,13\) gives exactly
the solutions \(c=\tfrac12\), \(g=-1\), \(e=\tfrac{17}4\) (plus one more
at \(p=13\)), covering the six rows
\[
R=\{0,\ 3,\ \tfrac32,\ -\tfrac32,\ -\tfrac92,\ -\tfrac{17}8\}
\]
(the rows of the six pure monomials), verified by exact expansion
(`r364.run`) at \(p=7,11,13\). In this normal form there is no six-row
solution for \(\lambda=2\) (\(p=11,13\)) or \(\lambda=4\) (\(p=11\)).

**Not done yet:** closed form of the factors and a hand proof for all
\(p\); a tiling of the rows by affine images \(tR+s\) (scalings
\(a\mapsto ta\) and translations are symmetries, so every affine image
of \(R\) is the row set of a gadget), which would give
\(\sigma(Q_p^{(\lambda=3)})\le p^2/3+O(p)\). The set \(8R=\{0,24,12,-12,-36,-17\}\)
has five elements in one class modulo 12, so lattice tilings need a
period \(N=6k\) with \(k\nmid2tj\) (\(j\le5\)); no tile for \(N\le36\),
\(N=42\) not finished (`r380.py`).

## 17. Correction to section 16: the six-row joint gadget is sporadic (round 364)

The closed form guessed in section 16 (\(c=\tfrac12\), \(g=-1\),
\(e=\tfrac{17}4\)) was fitted to \(p=7,11,13\) only. Checked with
`r364.run` for all primes \(7\le p\le199\): it covers six rows only for
\(p=7,11,13\); five rows at \(p=17\); for every prime \(19\le p\le199\)
exactly the four rows \(\{0,3,\tfrac32,-\tfrac32\}\). [Auditor, 2026-12-04,
run 22: false at \(p=29\), where five rows \(\{0,3,\tfrac32,-\tfrac32,-\tfrac92\}=\{0,3,16,13,10\}\)
are covered; true for the other primes \(19\le p\le199\). At \(p=17\) the
closed form has \(e=0\), a degenerate triple outside the enumeration. The
conclusion "sporadic" is unaffected. See the Auditor revision at the end.] The full
enumeration of the normal form at \(p=17\) (`r379_p17.txt`: 4624 triples
\((c,e,g)\)) has no six-row solution at all (maximum 5). So the six-row
two-product gadgets at \(p=7,11,13\) are small-prime coincidences, not a
family; the statement "ratio exactly 3 for \(\lambda=3\)" of section 16
holds only for those three primes. Consequences: the best general bound
for \(\lambda=3\) remains R044 (\(\tfrac{23}{68}p^2+O(p)\)); the
three-rows conjecture is untouched (the search of section 16 never
exceeded \(3k\)).

## 18. Exact invariant decompositions under a translation fixing no group, p = 5 (round 365, F017)

**Why this class.** Every construction of sections 1 to 16 is a sum of
orbits of the translation \(b\mapsto b+1\), which fixes the \(x\)-group;
the three-rows conjecture would cap that class at \(p^2/3+O(p)\), and the
invariant lower bounds R037 to R039 also concern subgroups fixing a
group. For a translation fixing no group neither statement applies
(F014). So this is the only class where a count below \(p^2/3\) is not
excluded by anything we know.

**Encoding** (`experiments/a-strength/r381.py`). \(h\): shifts
\((s_1,s_2,s_1+s_2,s_1+\lambda s_2)\) on \((x,y,z,w)\). Unknowns: the
190 coefficients of each of \(A_1,B_1,\dots,A_k,B_k\) (20 variables,
\(p=5\)). Identity required exactly:
\(Q_5=\sum_{j<5}h^j(A_1B_1+\dots+A_kB_k)\) (plus \(e\) free products if
\(e>0\)). One XOR equation per \(h\)-orbit of quartic monomials, terms
\(a_i[u]b_i[v]\) over the six ordered splittings. CryptoMiniSat, native
XOR, one thread.

| shift \((x,y,z,w)\) | \(k\) | \(e\) | products | variables | equations | result |
|---|---|---|---|---|---|---|
| \((1,1,2,3)\), fixes no group | 2 | 0 | 10 | 58 900 | 969 | UNKNOWN (476 s) |
| \((0,1,1,2)\), fixes \(x\) | 2 | 0 | 10 | 58 900 | 973 | UNKNOWN (476 s) |

(973 = 968 orbits of size 5 plus the 5 fixed \(x\)-only monomials.)

**Status.** Nothing is decided: UNKNOWN is not UNSAT, and the encoding
has not yet been calibrated on an instance known to be satisfiable (for
the \(x\)-fixing shift, \(k=2\) orbit products plus \(e=3\) invariant
correction products has the shape of LB34 at \(p=5\), 13 products, and
the owner's 12 suggests \(e=2\)). Until the solver finds those, the two
UNKNOWNs carry no information about \(\sigma(Q_5)\le10\).

## 19. Calibration of the exact SAT encoding fails (round 366, F018)

`r381.py` on the \(x\)-fixing shift \((0,1)\), \(p=5\), \(\lambda=2\), 240 s:

| \(k\) | \(e\) | products | variables | equations | result | known status |
|---|---|---|---|---|---|---|
| 5 | 0 | 25 | 147 250 | 973 | SAT in 0 s (witness verified by r372.py) | trivially SAT (monomial orbits) |
| 2 | 3 | 13 | 148 223 | 4 845 | UNKNOWN (242 s) | SAT (LB34 shape) |

The solver does not find a 13-product decomposition known to exist in
exactly this form. So the encoding, as it stands, cannot decide anything
non-trivial at \(p=5\), and the UNKNOWNs of section 18 (F017) carry no
information. Required for any further use: a much smaller search space
(restrict factors to cross-type monomials, \(x\)-degree at most one,
symmetry breaking), or a two-step method (orbit products from a row
criterion, corrections by linear algebra), which is what made sections 9
to 14 work for the \(x\)-fixing shift.

## 20. Restricted exact encoding: calibrated, and first data for a shift fixing no group (round 367)

`experiments/a-strength/r382.py`: orbit products have factors with
cross-type monomials only (\(xy,xz,xw,yz,yw,zw\)); free products have
one factor in \(\operatorname{span}\{x_ax_b\}\) and one pure factor
(LB34 shape). Both restrictions are preserved by every translation.
\(p=5\), \(\lambda=2\), CryptoMiniSat, 240 s (`r382_results.txt`):

| shift | fixes | \(k\) | \(e\) | products | result |
|---|---|---|---|---|---|
| \((0,1)\) | \(x\) | 2 | 3 | 13 | SAT, 0 s |
| \((0,1)\) | \(x\) | 2 | 2 | 12 | SAT, 21 s (reproduces the owner's record) |
| \((0,1)\) | \(x\) | 2 | 1 | 11 | UNKNOWN |
| \((1,1)\) | nothing | 3 | 0 | 15 | SAT, 4 s |
| \((1,1)\) | nothing | 2 | 3 | 13 | UNKNOWN |
| \((1,1)\) | nothing | 2 | 2 | 12 | UNKNOWN |
| \((1,1)\) | nothing | 2 | 0 | 10 | UNKNOWN |

Witnesses for 12 (shift \((0,1)\)) and 15 (shift \((1,1)\)) verified by
the independent `r372.py`. The encoding is now calibrated (it finds the
12-product record in 21 s). New qualitative fact: \(Q_5\) is a sum of
**three orbits** of a translation fixing no variable group, with no
corrections at all (15 products); for the \(x\)-fixing shift pure
orbits cannot work (rows need corrections) [Auditor, 2026-12-04, run 22:
as written this contradicts the first line of the table of section 19,
where five monomial orbits of the \(x\)-fixing shift give \(Q_5\) with no
correction; the intended statement, for fewer than \(p\) orbit products,
has no proof in this file]. At \(p=5\) this does not
beat 12. The analogous count at \(p=7\) would be \(3\cdot7=21<25\)
(record), so the decisive test is \(p=7\), shift \((1,1)\), \(k=3\),
\(e=0\).

## 21. p = 7, translation fixing no group: the restricted encoding does not scale (round 368, F019)

`r382.py`, 250 s each (`experiments/a-strength/r382_round368.txt`):

| \(p\) | \(\lambda\) | shift | \(k\) | \(e\) | products | variables | result |
|---|---|---|---|---|---|---|---|
| 7 | 2 | \((1,1,2,3)\) | 3 | 0 | 21 | 224 910 | UNKNOWN |
| 7 | 3 | \((1,1,2,4)\) | 3 | 0 | 21 | 224 910 | UNKNOWN |
| 7 | 2 | \((1,1,2,3)\) | 4 | 0 | 28 | 299 880 | UNKNOWN |
| 5 | 2 | \((1,2,3,0)\) | 2 | 0 | 10 | 36 900 | UNKNOWN (this shift fixes \(w\); chosen by mistake) |

Even 28 products, above the record, is not found at \(p=7\), so the
UNKNOWNs at 21 say nothing about \(\sigma(Q_7)\le21\). The direct SAT
route stops at \(p=5\). To test \(p=7\) one needs structure: understand
the three-orbit solution at \(p=5\) (section 20) and impose its pattern
(sparse factors, a fixed monomial support up to the translation) at
\(p=7\).

## 22. Structure of the three-orbit solution at p = 5 (round 369)

`r383.py` (r382 plus an at-most-\(L\) bound on the number of monomials in
the six factors): \(L=40,30,26\) SAT, \(L=23,20,16\) UNKNOWN (130 s). The
\(L=26\) solution has only 11 monomials (witness
`witness_r383_L26_lam2_p5_s11_15.json`, verified by `r372.py`); shift
\(h\): \(x+1,y+1,z+2,w+3\):
\[
\begin{aligned}
A_1B_1&=y_3w_0\cdot x_4z_2,\\
A_2B_2&=(x_1z_3+z_4w_0)(x_1w_0+x_3y_1+y_2w_0),\\
A_3B_3&=(x_3z_3+z_2w_3)(x_1y_1+y_0w_3).
\end{aligned}
\]
*Reading.* The \(h\)-orbits of the 25 monomials of \(Q_5\) are the five
diagonals \(a-b=\text{const}\). \(A_1B_1\) is one monomial of \(Q_5\)
(diagonal 1). \(A_2B_2=x_1y_2z_3w_0+x_3y_1z_4w_0+x_1x_3y_1z_3\)
(diagonals 4 and 2 plus a junk term), \(A_3B_3=x_3y_0z_3w_3+x_1y_1z_2w_3+x_1x_3y_1z_3\)
(diagonals 3 and 0 plus the same junk term), so the junk cancels between
products 2 and 3. All other products of monomials vanish by a repeated
variable. The mechanism is the chain mechanism of section 9 (linked
products, junk cancelling in pairs), here with 5 diagonals for 3 orbit
products: ratio \(5/3\), worse than 3 for the \(x\)-fixing shift. So the
three-orbit solution is not evidence for a better class; to beat
\(p^2/3\) with a shift fixing no group one needs more than 3 diagonals
per orbit product, which nothing found so far suggests.

## 23. Shift (1,1): two-monomial factors cover at most two diagonals (round 370, F020)

`experiments/a-strength/r384.py`: all orbit products \((m_1+m_2)(m_3+m_4)\)
with cross-type monomials, \(m_1m_3\) a monomial of \(Q_p\) (up to \(h\);
every product covering a diagonal has such a pair), classified by the
parities of the \(h\)-orbit classes of the four monomial products:
number of diagonals covered and number of junk classes left.

| \(p\) | \(\lambda\) | products | (diagonals, junk) counts |
|---|---|---|---|
| 5 | 2 | 332 815 [Auditor, run 22: 333 015 \(=15\cdot149^2\); the four counts are correct] | (1,0) 2 220, (1,1) 30 420, (2,1) 720, (2,2) 1 080, rest 0 or 1 diagonal with more junk |
| 7 | 2 | 1 802 829 | (1,0) 4 452, (1,1) 91 098, (2,1) 1 512, (2,2) 3 780, rest 0 or 1 diagonal |
| 7 | 3 | 1 802 829 | identical counts |

So with two monomials per factor an orbit product of the shift \((1,1)\)
covers at most two diagonals and always leaves junk when it covers two;
junk-free products cover one. Linked chains of such products therefore
reach at most 2 diagonals per orbit product, i.e. at least \(p^2/2\)
products, worse than \(p^2/3\). The \(x\)-fixing class reaches 3 per
product only with three pure monomials per product, so the fair test is
3+3 monomials (not done). The selection runs (at most 3 products at
\(p=5\), at most 2 at \(p=7\)) were UNKNOWN; at \(p=7\) two products cover
at most 4 of 7 diagonals by the table, so that instance is infeasible.

## 24. Shift (1,1) with three monomials per factor: no gain (round 371, F021)

`experiments/a-strength/r385.py`: all "designed" orbit products
\((m_1+m_2+m_3)(n_1+n_2+n_3)\) with each \(m_in_i\) a monomial of \(Q_p\)
(first pair up to \(h\)), nine monomial products classified by parity of
\(h\)-orbit classes (`r385_results.txt`):

| \(p\) | \(\lambda\) | products | max diagonals, junk \(\le2\) | max diagonals overall | (diagonals, junk) with junk \(\le2\) |
|---|---|---|---|---|---|
| 7 | 2 | 898 338 | 1 | 3 | (1,0): 210, (1,2): 4 914 |
| 7 | 3 | 898 338 | 1 | 3 | same |
| 11 | 2 | 8 660 850 | 1 | 3 | (1,0): 330, (1,2): 12 870 |
| 11 | 3 | 8 660 850 | 1 | 3 | same |

Three designed diagonals never survive with little junk: when three
diagonals are hit, at least three junk classes remain, which other
products would have to cancel. For the \(x\)-fixing shift the analogous
products give three rows with all junk removable (sections 9 to 11). So
in every test so far the shift fixing no group is worse than the
\(x\)-fixing shift (ratio \(5/3\) at \(p=5\), \(\le2\) for two-monomial
factors, 1 for designed three-monomial factors with \(\le2\) junk). This
direction is closed for now.

## 25. One orbit product with \(P'\) a single monomial: exhaustive data (round 372)

No hand proof was reached. Exhaustive computation instead
(`experiments/a-strength/r386.py`, `r386_results.txt`): one orbit
product of the \(x\)-fixing shift, \(P'=m_0\) a pure cross-type monomial
(up to translation and scaling), \(P\) a sum of one to four pure
cross-type monomials such that each monomial shares a variable with
\(m_0\) or with an earlier monomial (connected configuration), and
\(\operatorname{Tr}(Pm_0)=0\). Rows covered by the criterion:

| \(p\) | \(\lambda\) | products | rows: 1 / 2 / 3 / \(\ge4\) |
|---|---|---|---|
| 7 | 2 | 107 406 | 106 662 / 696 / 48 / 0 |
| 7 | 3 | 107 406 | 106 614 / 792 / 0 / 0 |
| 11 | 2 | 745 878 | 744 638 / 1 160 / 80 / 0 |
| 11 | 3 | 745 878 | 744 558 / 1 320 / 0 / 0 |

So in this class one product covers at most 3 rows for \(\lambda=2\)
(attained by \(P'=y_0z_0\), \(P=y_0z_1+z_0w_1\)) and at most **2 rows for
\(\lambda=3\)**. For \(\lambda=3\) the third row of every spoke (sections 9
to 11) exists only through the link with the hub; a lone product cannot
do it, in agreement with the owner's two-row results for nonharmonic
codes (LB38, LB41). Not covered by the computation: disconnected \(P\)
(a component sharing no variable with the rest), more than four
monomials, and \(P'\) with several monomials. [Auditor, 2026-12-04,
run 22: also not covered by `r386.py`: four-monomial \(P\) whose three
smallest monomials do not already have trace zero (the script reaches
the fourth monomial only after the test on the first three), and
connected \(P\) that cannot be built in increasing order. At \(p=7\)
these are 66 + 6 configurations and at \(p=11\) they are 114 + 6, all
with one row, so the table is unchanged except for the totals (107 478
and 745 998 connected products). See the Auditor revision at the end.]

## 26. The line picture for one orbit product (round 373)

Setting of section 25: \(x\)-fixing shift \(g\) (\(y_i\mapsto y_{i+1}\),
\(z_j\mapsto z_{j+1}\), \(w_k\mapsto w_{k+\lambda}\)), pure parts \(P,P'\),
criterion span \(S=\operatorname{Tr}(WP)+\operatorname{Tr}(WP')\).

**Invariant plane.** The \(g\)-orbit of a cubic monomial
\(y_iz_jw_k\) is determined by \((d_1,d_2)=(j-i,\;k-\lambda i)\in\mathbb F_p^2\);
row \(a\) is the point \((a,a)\). Cubic orbit classes of the other six
types (\(yyz\), \(yzz\), \(yyw\), \(yww\), \(zzw\), \(zww\)) are never rows.

**Lemma (line picture).** To a pure cross monomial \(m\) attach a line
\(L(m)\) and an affine bijection \(\varphi_m\) from \(\mathbb F_p\) onto it:
\[
\begin{aligned}
m=y_iz_j&:\ L(m)=\{d_1=j-i\},\ \varphi_m(k)=(j-i,\,k-\lambda i)\quad(k\text{ indexes }w_k),\\
m=y_iw_k&:\ L(m)=\{d_2=k-\lambda i\},\ \varphi_m(j)=(j-i,\,k-\lambda i)\quad(j\text{ indexes }z_j),\\
m=z_jw_k&:\ L(m)=\{d_2-\lambda d_1=k-\lambda j\},\ \varphi_m(i)=(j-i,\,k-\lambda i)\quad(i\text{ indexes }y_i).
\end{aligned}
\]
For \(\ell=\sum_t\alpha_tt\in W\) write \(\alpha^y,\alpha^z,\alpha^w\subseteq\mathbb F_p\)
for its supports. Then the \(yzw\)-part of \(\operatorname{Tr}(\ell P)\)
is the set (XOR over \(m\in P\)) of the points
\(\varphi_m(\alpha^{g(m)})\), \(g(m)\) the group missing from \(m\); the
other six parts of \(\operatorname{Tr}(\ell P)\) come from
\(\alpha\)-variables in the groups of \(m\). *Proof.* \(\operatorname{Tr}(tm)\)
is a single orbit class; it has type \(yzw\) iff \(t\) lies in the group
missing from \(m\), and then its invariants are as displayed. Orbit
classes are linearly independent, so the equation splits by type.
\(\square\) (Also checked on 3000 random instances, `r387.py`.)

**Consequences.**
1. Row \(a\) is covered iff there are \(\ell,\ell'\in W\) such that the XOR
of the placed sets from \(P\) (with \(\ell\)) and from \(P'\) (with
\(\ell'\)) is exactly \(\{(a,a)\}\), and the six non-\(yzw\) parts
vanish. \(L(m)\) meets the diagonal in one point, the row of \(m\); this
reproves "rows \(\le\) monomials" (section 15).
2. The four directions are horizontal (slope 0), vertical (\(\infty\)),
slope \(\lambda\) (type \(zw\)) and the diagonal (slope 1, the rows). The
set of slopes \(\{0,\infty,1,\lambda\}\) is harmonic iff
\(\lambda\in\{-1,2,\tfrac12\}\). So the special role of \(\lambda=2\) (three
rows per product, LB34; two for \(\lambda=3\), section 25 and the owner's
LB38/LB41) is a statement about cancelling points of three line families
so that only diagonal points survive, and harmonicity enters exactly
through the slopes. This is the same four-direction structure as in the
lower bound R039.

**Not yet proved:** the bound itself (3 rows for \(\lambda=2\), 2 for
\(\lambda=3\)) from this picture; the six non-\(yzw\) parts give the
extra constraints (e.g. with a single \(yw\) monomial
\(y_iw_{k'}\) in \(P\), the \(yww\) part forces \(\alpha^w\subseteq\{k'\}\)
unless \(P'\) absorbs it), and the case analysis is the next step.

## 27. Star lemma: the non-yzw constraints (round 374)

Notation of section 26; \(\ell\in W\) with supports
\(\alpha^y,\alpha^z,\alpha^w\subseteq\mathbb F_p\); \(P'=m_0\) a single
monomial; criterion: \(\operatorname{Tr}(\ell P)\in c_a+\operatorname{span}(M_0)\),
where \(M_0=\{[t\,m_0]\}\) (the classes \([t\,m_0]\) for distinct \(t\) are
distinct, so \(\operatorname{Tr}(\ell'm_0)\) is an arbitrary subset of
\(M_0\)).

**Invariants of the non-\(yzw\) cubic classes** (unordered pairs in
\(\mathbb F_p\), i.e. edges of a graph on \(\mathbb F_p\)):
\([y_iy_{i'}z_j]\mapsto\{j-i,j-i'\}\), \([y_iz_jz_{j'}]\mapsto\{j-i,j'-i\}\),
\([y_iy_{i'}w_k]\mapsto\{k-\lambda i,k-\lambda i'\}\),
\([y_iw_kw_{k'}]\mapsto\{k-\lambda i,k'-\lambda i\}\),
\([z_jz_{j'}w_k]\mapsto\{k-\lambda j,k-\lambda j'\}\),
\([z_jw_kw_{k'}]\mapsto\{k-\lambda j,k'-\lambda j\}\). Each map is a
bijection from the orbit classes of that type onto the edges.

**Star lemma.** For a monomial \(m\in P\) let \(c(m)\) be its line value
(\(j-i\), \(k-\lambda i\) or \(k-\lambda j\) by type, section 26). The
non-\(yzw\) parts of \(\operatorname{Tr}(\ell P)\) are XORs of stars
centred at \(c(m)\):

| type | from | star at \(c(m)\) with leaves |
|---|---|---|
| \(yyz\) | \(m=y_iz_j\), \(\alpha^y\) | \(j-\alpha^y\) |
| \(yzz\) | \(m=y_iz_j\), \(\alpha^z\) | \(\alpha^z-i\) |
| \(yyw\) | \(m=y_iw_k\), \(\alpha^y\) | \(k-\lambda\alpha^y\) |
| \(yww\) | \(m=y_iw_k\), \(\alpha^w\) | \(\alpha^w-\lambda i\) |
| \(zzw\) | \(m=z_jw_k\), \(\alpha^z\) | \(k-\lambda\alpha^z\) |
| \(zww\) | \(m=z_jw_k\), \(\alpha^w\) | \(\alpha^w-\lambda j\) |

(the leaf equal to the centre comes from \(t\in m\) and is omitted).
\(M_0\) contributes, in the two types of \(m_0\)'s own kind (e.g.
\(yyz\), \(yzz\) for \(m_0=y_{i_0}z_{j_0}\)), all edges at \(c(m_0)\), and
in the \(yzw\) plane the whole line \(L(m_0)\). Hence the criterion
requires: in each of the six types, every edge surviving the XOR of
stars contains \(c(m_0)\) (when that type belongs to \(m_0\)'s kind) and
otherwise no edge survives. *Proof:* direct computation of the orbit
invariants; checked on 2000 random instances (`r388.py`). \(\square\)

**Support bound.** If a line value \(s\) carries exactly one monomial
\(m\) of the relevant type, the star at \(s\) has \(|\alpha|-1\) leaves
(\(\alpha\) the support in the table), and only edges to other centres
(or to \(c(m_0)\)) can cancel or be absorbed. So
\[
|\alpha^{g}|\le\#\{\text{centres of the same type}\}+1
\]
for each support that some singly-occupied line forces. With several
monomials on one line the XOR of translates can stay small for long
supports (arithmetic progressions), which is how linked gadgets work.

**What this gives so far.** The single-product problem is now a finite
incidence problem: supports \(\alpha^{g}\) are pinned to the centres of
the lines of \(P\), the placed points live on those lines, and the
validity condition \(\operatorname{Tr}(Pm_0)=0\) restricts \(m_0\). The
case analysis that should give 3 rows (\(\lambda=2\)) and 2 rows
(\(\lambda=3\)) is not finished.

## 28. Re-choosing the linear parts of LB34: \(\sigma(Q_{11})\le48\) (round 375, R045)

**Corrections of LB34 are optimal for LB34's own linear parts.**
`experiments/a-strength/r390.py` keeps LB34's orbit products (owner's
`construct.py`, \(\lambda=2\)) and computes the rank of the flattening
\(\Lambda^2X\otimes\Lambda^2W\) of the \(x\)-degree-two residual: it equals
LB34's number of corrections for \(p=5,\dots,23\) (3, 4, 5, 6, 7, 8, 9).

**Freedom.** For a fixed set of pure parts \((P_i,P_i')\) of the base
orbit products, the linear parts can be changed row by row by any
element of
\[
K=\Bigl\{(\ell_i,m_i)_i\in W^{2k}:\ \sum_i\operatorname{Tr}(\ell_iP_i+m_iP_i')=0\Bigr\}
\]
without changing the \(x\)-degree 0 and 1 parts (section 9 criterion).
The residual is \(\sum_{a<a'}x_ax_{a'}N_{aa'}\),
\(N_{aa'}=\sum_i\operatorname{Tr}(\ell_{i,a}m_{i,a'}+\ell_{i,a'}m_{i,a})\),
and its flattening rank is the number of correction products
\((\xi\in\Lambda^2X)\cdot(E\in\Lambda^2W)\) needed. `r391.py` minimizes
this rank by local search over \(K\) (one row changed per step).

| \(p\) | orbit bases \(k\) | \(\dim K\) | LB34 corrections | best rank found | total | LB34 |
|---|---|---|---|---|---|---|
| 5 | 2 | 12 | 3 | 2 | 12 | 13 (owner's record 12 reproduced) |
| 7 | 3 | 37 | 4 | 4 | 25 | 25 |
| **11** | 4 | 37 | 5 | **4** | **48** | 49 |
| 13 | 5 | [Auditor, run 23: 83] | 6 | 6 | 71 | 71 |
| 17 | 6 | 76 | 7 | 7 | 109 | 109 |
| 23 | 8 | 129 | 9 | 9 | 193 | 193 |

(Search times 60 to 520 s per run; \(p=7\): 400 000 steps in four runs,
no improvement.)

**R045.** \(\sigma(Q_{11})\le48\) for the main candidate
(\(\lambda=2\)), previously 49 (LB34). The decomposition (44 orbit
products, i.e. 4 base products and their 11 translates, plus 4
corrections) is stored in `witness_r391_lam2_p11_48.json`; its full
expansion equals \(Q_{11}\) (independent verifier `r372.py`); found by two
different seeds.

Remark: the single-product computation of section 25 for \(\lambda=3\)
duplicates the owner's LB38 (two rows at \(p=11,13\) for one monomial
factor and \(\le4\) monomials); it extends it to \(p=7\) and to
\(\lambda=2\) (three rows).

## 29. Kernel optimization for lambda = 3, and the p = 11 mechanism (round 376, R046)

`experiments/a-strength/r392.py` = r391 reading any decomposition from
a witness file (orbit products are grouped into \(g\)-orbits, correction
products \(\xi\cdot E\) are discarded and recomputed by rank
factorization after the search). Runs of 250 to 270 s:

| \(\lambda\) | \(p\) | start (file) | corrections before | after | total | previous record |
|---|---|---|---|---|---|---|
| 3 | 7 | witness2 (r373) | 4 | 4 | 25 | 25 |
| 3 | **11** | witness (r371) | 13 | **12** | **56** | 57 |
| 3 | 13 | witness2 (r373) | 12 | 12 | 77 | 77 |
| 3 | 17 | witness2 (r373) | 19 | 19 | 121 | 121 |

**R046.** \(\sigma(Q_{11}^{(\lambda=3)})\le56\); witness
`witness_r392_lam3_p11_56.json`, full expansion equals \(Q_{11}^{(3)}\)
(`r372.py`).

\(\lambda=2\), longer runs with multi-row moves (up to three rows per
step), 1 400 s each: \(p=13\) (255 649 steps) and \(p=17\) (229 607
steps) stay at LB34 (71, 109) (`r391_round376.txt`).

**The \(p=11\) gain (\(\lambda=2\), R045), analysed.** LB34 at \(p=11\)
groups the rows as \(\{0,1,2\},\{3,4,5\},\{6,7,8\},\{9,10\}\); its five
corrections merge the within-group pair blocks along a chain:
\((0,1)\); \((0,2)+(3,4)\); \((1,2)+(4,5)+(7,8)\); \((3,5)+(6,7)\);
\((6,8)+(9,10)\). In the 48-product witness the block \((0,1)\) is gone,
and the pairs \((0,2)\), \((0,9)\), \((0,10)\), \((1,2)\), \((2,3)\),
\((2,6)\), \((2,7)\), \((2,8)\), \((2,9)\), \((2,10)\), \((3,4)\) share one
correction; the other three are LB34's. [Auditor, 2026-12-04, run 23:
not exact for the stored file `witness_r391_lam2_p11_48.json`. There the
pair \((0,10)\) is not in the new correction (which has the ten other
pairs listed, with a pure factor that is a single orbit of 11 monomials)
but in the \(J\) correction, whose \(x\)-quadric is
\((0,10)+(1,2)+(4,5)+(7,8)\); only two corrections, those with
\(D_6\) and \(D_9\), are exactly LB34's. The \(x\)-quadric with the
eleven pairs is not in the span of the four stored ones, so this is not
a change of basis. The bound and the reading (the chain end \((0,1)\)
disappears) are unaffected. See the Auditor revision at the end.] So the saving removes the
isolated end of the chain. The search changed the linear parts of rows
0, 1, 3, 6, 7, 8, 9, 10 (random drift included); restricted searches
changing only rows \(\{0,1\}\), \(\{0,1,2\}\), \(\{9,10\}\),
\(\{0,9,10\}\), \(\{0,1,9,10\}\), \(\{0,1,2,9,10\}\) (60 s each) did not
reach rank 4, so the mechanism is not a local modification of one end.
No general construction yet.

## 30. Exact minimal correction rank by SAT: new records at p = 7 and 13 (round 377, R047)

**Encoding** (`experiments/a-strength/r393.py`). Fixed pure parts of the
base orbit products (from a witness file). Unknowns: kernel coordinates
\(c_a\in\mathbb F_2^{\dim K}\) for every row \(a\) (linear parts
\(=\) base \(+\sum_tc_{a,t}\kappa_t\), XOR definitions), and \(r\)
correction products \(\xi_k\in\Lambda^2X\), \(E_k\) an invariant pure
quadric (one bit per orbit class of pure pairs). Constraint for every
pair \(a<a'\) and every class \(C\):
\(N_{aa'}[C]=\sum_k\xi_k[aa']E_k[C]\), where
\(N_{aa'}[C]=\sum_i\sum_{(s,t)\in C}(\ell_{i,a}[s]m_{i,a'}[t]+\ell_{i,a'}[s]m_{i,a}[t])\)
(Tseitin ANDs, native XOR, CryptoMiniSat). Since the \(N_{aa'}\) are
invariant, the rank over invariant classes equals the flattening rank.
SAT means: a full decomposition with \(kp+r\) products exists with
these pure parts; UNSAT means none exists with these pure parts.
[Auditor, 2026-12-04, run 23: scope of UNSAT. It excludes decompositions
made of the \(k\) translation orbits with these pure parts (any linear
parts) plus \(r\) corrections of the shape \(\xi\cdot E\),
\(\xi\in\Lambda^2X\), \(E\in\Lambda^2W\). The residual
\(\sum x_ax_{a'}N_{aa'}\) could in principle have strength below its
flattening rank with corrections of another shape; that is not excluded.]

| \(\lambda\) | \(p\) | start | \(r\) | result | total | previous record |
|---|---|---|---|---|---|---|
| 2 | 5 | LB34 | 2 / 1 | SAT / **UNSAT** | 12 | 12 (owner) |
| 2 | **7** | LB34 | 3 | **SAT** (2 s) | **24** | 25 |
| 2 | 7 | LB34 | 2 | UNKNOWN (534 s) | (23) | |
| 2 | 11 | LB34 | 4 / 3 | SAT (10 s) / **UNSAT** (262 s) | 48 | 48 (R045) |
| 2 | **13** | LB34 | 5 | **SAT** (196 s) | **70** | 71 |
| 3 | **7** | R042/R043 (witness2) | 3 | **SAT** (1 s) | **24** | 25 |
| 3 | 7 | same | 2 | **UNSAT** (298 s) | (23) | |
| 3 | 11 | R046 witness | 11 | UNKNOWN (523 s) | (55) | 56 |

**R047.** \(\sigma(Q_7^{(2)})\le24\), \(\sigma(Q_7^{(3)})\le24\),
\(\sigma(Q_{13}^{(2)})\le70\). Witnesses `witness_r393_lam2_p7_24.json`,
`witness_r393_lam3_p7_24.json`, `witness_r393_lam2_p13_70.json`; each
full expansion equals \(Q_p\) (independent `r372.py`).

**Optimality inside the class.** With LB34's pure parts, 12 is optimal
at \(p=5\) and 48 at \(p=11\) (UNSAT one below); with the R043 pure
parts at \(p=7\), \(\lambda=3\), 24 is optimal. The local search of
sections 28, 29 missed the \(p=7\) and \(p=13\) solutions entirely, so
those negative results meant little. Every tested prime
\(p\in\{7,11,13\}\) now has LB34 minus one for \(\lambda=2\), which
suggests a general saving of one correction; not yet proved.

## 31. More exact records, and where the saving sits (round 378, R048)

`r393.py` (now with an option restricting which rows may change their
linear parts), up to 565 s per instance (`r393_round378.txt`):

| \(\lambda\) | \(p\) | \(r\) | result | total | previous |
|---|---|---|---|---|---|
| 2 | **17** | 6 | **SAT** (71 s) | **108** | 109 (LB34) |
| 2 | 17 | 5 | UNKNOWN | (107) | |
| 2 | 19 | 7 | UNKNOWN | (140) | 141 |
| 3 | **13** | 11 | **SAT** (361 s) | **76** | 77 (R043) |

**R048.** \(\sigma(Q_{17}^{(2)})\le108\) and \(\sigma(Q_{13}^{(3)})\le76\);
witnesses `witness_r393_lam2_p17_108.json`,
`witness_r393_lam3_p13_76.json`, full expansions equal \(Q_p\)
(`r372.py`). So \(\lambda=2\) is now LB34 minus one at
\(p=7,11,13,17\).

**Which rows must move** (only the listed rows may change, \(r\) =
LB34 minus one):
- \(p=7\): no single row; among the 21 pairs exactly \(\{0,1\}\) and
\(\{3,5\}\) work.
- \(p=11\): no pair (all 55 UNSAT); among the triples only
\(\{0,3,9\}\) works.
- \(p=13\): \(\{0,1\}\) works (SAT in 0 s; witness
`witness_r393_lam2_p13_70_rows01.json`, verified).
- \(p=17\): \(\{0,1\}\) UNKNOWN after 182 s.

So for \(p\equiv1\pmod 3\) (7, 13) the saving can be made by changing the
two rows of the isolated end \((0,1)\) of LB34's correction chain alone;
for \(p\equiv2\pmod3\) (11) it needs three rows from three different
groups (first rows of the groups \(\{0,1,2\}\), \(\{3,4,5\}\), \(\{9,10\}\)).
A general "LB34 minus one" construction is likely along these two
patterns; the explicit kernel change (closed form in \(p\)) is the next
step.

## 32. LB34 minus one for every prime 7 <= p <= 43 (round 379, R049)

LB34 gives \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+2\)
(\(\lambda=2\)): \(\lfloor p/3\rfloor+1\) orbit bases and
\(\lfloor p/3\rfloor+2\) corrections. With `r393.py`, keeping LB34's
pure parts and letting only a few rows change their linear parts, one
correction can be saved:

| \(p\) | \(p\bmod3\) | rows allowed to move | corrections | total | LB34 | solve time |
|---|---|---|---|---|---|---|
| 7 | 1 | \(\{0,1\}\) | 3 | 24 | 25 | 0 s |
| 11 | 2 | \(\{0,3,9\}\) | 4 | 48 | 49 | (round 378) |
| 13 | 1 | \(\{0,1\}\) | 5 | 70 | 71 | 0 s |
| 17 | 2 | \(\{0,3,15\}\) | 6 | 108 | 109 | 0 s |
| 19 | 1 | \(\{0,1\}\) | 7 | **140** | 141 | 1 s |
| 23 | 2 | \(\{0,3,21\}\) | 8 | **192** | 193 | 0 s |
| 29 | 2 | \(\{0,3,27\}\) | 10 | **300** | 301 | 1 s |
| 31 | 1 | \(\{0,1\}\) | 11 | **352** | 353 | 6 s |
| 37 | 1 | \(\{0,1\}\) | 13 | **494** | 495 | 60 s |
| 41 | 2 | \(\{0,3,39\}\) | 14 | **588** | 589 | 4 s |
| 43 | 1 | \(\{0,1\}\) | 15 | **660** | 661 | 106 s |

**R049.** For every prime \(7\le p\le43\):
\[
\sigma(Q_p)\le(\lfloor p/3\rfloor+1)\,p+\lfloor p/3\rfloor+1 .
\]
Each value is an explicit decomposition whose full expansion equals
\(Q_p\) (independent `r372.py`; witnesses
`witness_r393_lam2_p{7,11,13,17,19,23,29,31,37,41,43}_*.json`
[Auditor, 2026-12-04, run 23: no `witness_r393_lam2_p11_*` file exists;
the \(p=11\) value is witnessed by `witness_r391_lam2_p11_48.json`
(R045). The stored \(p=7\) and \(p=17\) files are the unrestricted
solutions of sections 30, 31 (rows 0, 1, 3, 5, 6 and 0, 2, 3, 15 differ
from LB34), so the row sets \(\{0,1\}\) at \(p=7\), \(\{0,3,9\}\)
at \(p=11\) and \(\{0,3,15\}\) at \(p=17\) of the table have no
stored witness; for \(p=7\) the four-monomial change below gives one.
The bound R049 itself is witnessed for all eleven primes.],
verification log `r393_round379_verification.txt`). Also
\(\lambda=3\): \(\sigma(Q_{17}^{(3)})\le120\) (was 121; witness
`witness_r393_lam3_p17_120.json`).

**Toward a proof for all \(p\).** With an extra cardinality bound on the
number of changed coefficients (`R393_MAXDELTA`), the saving at
\(p\equiv1\pmod3\) needs exactly four monomials (three is UNSAT at
\(p=7\)). In LB34's notation the four changes are, at \(p=7,13,31\):
for the base product with \(P'=y_uz_{u+1}\), \(P=y_uz_{u+2}+z_{u+1}w_v\)
(a three-row gadget): \(x_0y_u\) added to \(A\) and \(x_0w_v\) added to
\(B\) (in the kernel: \(\operatorname{Tr}(y_uP)+\operatorname{Tr}(w_vP')=\operatorname{Tr}(y_uz_{u+1}w_v)\cdot2=0\));
for the base product with \(P=z_cw_d\), \(P'=0\): \(x_0w_d\) added to
\(A\) and \(x_1y_e\) added to \(B\) (both in the kernel trivially). The
cross term \(x_0w_d\cdot x_1y_e\) is what removes the chain end
\((0,1)\). (At \(p=19\) the solver returned an equivalent variant.) The
closed form of \(u,v,c,d,e\) in terms of LB34's parameters and a hand
proof that the residual rank drops by one are the next step.

## 33. LB34 minus one: closed form, proof for p = 1 mod 3 (round 380, R050)

Notation of LB34 (owner's `construct.py`): \(k=\lfloor p/3\rfloor\);
for \(r=3j\) (\(0\le j<k\)) the triple products (\(s=1\))
\[
A^{(r)}_b=x_ry_b+x_ry_{b+1}+y_bz_{r+1+b}+x_{r+2}w_{r+2b+2},\quad
B^{(r)}_b=x_ry_b+x_ry_{b-1}+x_rw_{r+2b+2}+x_{r+1}w_{r+2b+1}+y_bz_{r+2+b}+z_{r+1+b}w_{r+2b+2},
\]
the corrections \((x_rx_{r+1})R_{01}(r)\), \((x_rx_{r+2})R_{02}(r)\),
\((x_{r+1}x_{r+2})R_{12}\) with
\(R_{01}(r)=\sum_by_b(w_{2b+r+1}+w_{2b+r-1})\),
\(R_{02}(r)=\sum_by_b(w_{2b+r+2}+w_{2b+r+4})\),
\(R_{12}=\sum_tw_tw_{t+1}\); for \(p\equiv1\) the monomial row
\(x_{3k}y_b\cdot z_{3k+b}w_{3k+2b}\); for \(p\equiv2\) a two-row triple at
\(r=3k\). Since \(R_{02}(r)=R_{01}(r+3)\) and \(R_{12}\) does not depend
on \(r\), merging identical quadrics gives \(k+2\) corrections, a chain
whose end \((x_0x_1)R_{01}(0)\) stands alone (\(R_{01}(0)=R_{02}(r')\)
would need \(r'\equiv-3\), which is not a triple start).

**Theorem (R050, \(p\equiv1\pmod3\), \(p\ge7\)).** Replace, for every
\(b\),
\[
A^{(0)}_b\to A^{(0)}_b+x_0y_b,\quad B^{(0)}_b\to B^{(0)}_b+x_0w_{2b+2},\qquad
A^{\rm mon}_b=x_{3k}y_b\to x_{3k}y_b+x_0w_{3k+2b},\quad
B^{\rm mon}_b=z_{3k+b}w_{3k+2b}\to z_{3k+b}w_{3k+2b}+x_1y_b,
\]
and drop the correction \((x_0x_1)R_{01}(0)\). The result is a
decomposition of \(Q_p\) into \((k+1)p+k+1\) products, one less than
LB34.

*Proof* (over \(\mathbb F_2\), products commute). For the \(r=0\)
triple, \(A'B'-AB=x_0y_bB+Ax_0w_{2b+2}+x_0y_b\,x_0w_{2b+2}\). In
\(x_0y_bB\) every term of \(B\) containing \(x_0\) or \(y_b\) dies,
leaving \(x_0y_b(x_1w_{2b+1}+z_{b+1}w_{2b+2})\); in \(Ax_0w_{2b+2}\)
the terms with \(x_0\) or \(w_{2b+2}\) die, leaving \(x_0w_{2b+2}y_bz_{b+1}\);
the last product is 0. The two \(x_0y_bz_{b+1}w_{2b+2}\) cancel, so
the change is \(x_0x_1y_bw_{2b+1}\). For the monomial row,
\(A'B'-AB=x_{3k}y_b\cdot x_1y_b+x_0w_{3k+2b}\cdot z_{3k+b}w_{3k+2b}+x_0w_{3k+2b}x_1y_b
=x_0x_1y_bw_{3k+2b}\), and \(3k\equiv-1\). Summing over \(b\), the orbit
products change by exactly \(x_0x_1\sum_by_b(w_{2b+1}+w_{2b-1})=x_0x_1R_{01}(0)\),
which is the dropped correction. \(\square\)

So, given LB34 (owner, LB34), \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+1\)
for every prime \(p\equiv1\pmod3\). Direct construction and full
expansion (no solver; `experiments/a-strength/r394.py`) for
\(p=7,13,19,31,37,43,61,67\): equal to \(Q_p\), totals 24, 70, 140, 352,
494, 660, 1302, 1564.

**\(p\equiv2\pmod3\) (\(p\ge11\)), closed form, verified, proof pending.**
Read off from the minimal SAT solution at \(p=11\) (eight changed
monomials; six or fewer UNSAT): for every \(b\),
\(A^{(0)}_b\mathrel{+}=x_0y_b+x_0y_{b+1}\), \(B^{(0)}_b\mathrel{+}=x_0y_{b-1}+x_0w_{2b+2}\);
\(A^{(3)}_b\mathrel{+}=x_3y_b\), \(B^{(3)}_b\mathrel{+}=x_3w_{2b+5}\); for
the two-row triple at \(r=p-2\): \(A_b\mathrel{+}=x_0w_{r+2b+2}\),
\(B_b\mathrel{+}=x_ry_b\); corrections by rank factorization. Full
expansion equals \(Q_p\) with \(k+1\) corrections (LB34 minus one) for
\(p=11,17,23,29,41,47,53,59\). The change of the orbit products is
\(x_0x_1R_{01}(0)\) plus four further pair blocks
\((0,2),(3,4),(0,p-2),(0,p-1)\), each a sum of \(p\) monomials; the
hand proof that these fit into the chain is the next step.

Also: \(\sigma(Q_{19}^{(3)})\le151\) (was 152), witness
`witness_r393_lam3_p19_151.json`, verified.

## 34. Proof of LB34 minus one for p = 2 mod 3; R050 for all primes (round 381)

Notation of section 33; write \(T_c=\sum_by_bw_{2b+c}\), so
\(R_{01}(r)=T_{r+1}+T_{r-1}\), \(R_{02}(r)=T_{r+2}+T_{r+4}\).

**Construction** (\(p\equiv2\pmod3\), \(p\ge11\), \(k=\lfloor p/3\rfloor\ge3\),
two-row triple at \(r_*=3k=p-2\)): for every \(b\)
\[
\begin{aligned}
A^{(0)}_b&\mathrel{+}=x_0y_b+x_0y_{b+1}, & B^{(0)}_b&\mathrel{+}=x_0y_{b-1}+x_0w_{2b+2},\\
A^{(3)}_b&\mathrel{+}=x_3y_b, & B^{(3)}_b&\mathrel{+}=x_3w_{2b+5},\\
A^{(r_*)}_b&\mathrel{+}=x_0w_{r_*+2b+2}, & B^{(r_*)}_b&\mathrel{+}=x_{r_*}y_b,
\end{aligned}
\]
with the \(k+1\) corrections
\[
(x_0x_2+x_3x_4+x_0x_{p-2})\,T_2,\qquad
(x_{3j}x_{3j+2}+x_{3j+3}x_{3j+4})\,R_{02}(3j)\ (1\le j<k),\qquad
\Bigl(\sum_{j<k}x_{3j+1}x_{3j+2}+x_0x_{p-1}\Bigr)R_{12}.
\]

**Theorem (R050 completed).** This is a decomposition of \(Q_p\) into
\((k+1)p+k+1\) products. Together with section 33 and the owner's
\(\sigma(Q_5)\le12\):
\[
\sigma(Q_p)\le\Bigl(\Bigl\lfloor\frac p3\Bigr\rfloor+1\Bigr)p+\Bigl\lfloor\frac p3\Bigr\rfloor+1\qquad\text{for every prime }p\ge5 .
\]

*Proof.* Write each changed product as \((A+\alpha)(B+\beta)\); the
change is \(\alpha B+A\beta+\alpha\beta\) (char. 2).

*Triple \(r=3\)* (\(\alpha=x_3y_b\), \(\beta=x_3w_{2b+5}\)): exactly as in
section 33 with \(r=3\): the change is \(x_3x_4y_bw_{2b+4}\); summed,
\(x_3x_4T_4\).

*Triple \(r=0\)* (\(\alpha=x_0y_b+x_0y_{b+1}\), \(\beta=x_0y_{b-1}+x_0w_{2b+2}\)).
Put \(A'=A+\alpha=y_bz_{b+1}+x_2w_{2b+2}\),
\(B'=B+\beta=x_0y_b+x_1w_{2b+1}+y_bz_{b+2}+z_{b+1}w_{2b+2}\); the
change is \(A'\beta+\alpha B'\) (\(\alpha\beta=0\)):
\(A'\beta=x_0y_{b-1}y_bz_{b+1}+x_0y_bz_{b+1}w_{2b+2}+x_0x_2y_{b-1}w_{2b+2}\),
\(\alpha B'=x_0x_1y_bw_{2b+1}+x_0y_bz_{b+1}w_{2b+2}+x_0x_1y_{b+1}w_{2b+1}+x_0y_by_{b+1}z_{b+2}+x_0y_{b+1}z_{b+1}w_{2b+2}\).
Summing over \(b\): the \(yyz\) terms telescope, the two
\(x_0y_bz_{b+1}w_{2b+2}\) cancel, and what remains is
\(x_0x_2T_4+x_0x_1(T_1+T_{-1})+x_0\sum_by_bz_bw_{2b}\), i.e.
\(x_0x_1R_{01}(0)+x_0x_2T_4+x_0\,\mathrm{row}_0\), where
\(\mathrm{row}_0=\sum_by_bz_bw_{2b}\) is row 0 of \(Q_p\) without \(x_0\).

*Two-row triple \(r_*\equiv-2\)* (\(\alpha=x_0w_{r_*+2b+2}=x_0w_{2b}\),
\(\beta=x_{r_*}y_b\)): \(A\beta=0\) (every term of \(A\) contains
\(x_{r_*}\) or \(y_b\)); \(\alpha\beta=x_0x_{r_*}y_bw_{2b}\) cancels the
same term of \(\alpha B\), and the rest of \(\alpha B\) is
\(x_0x_{r_*}y_{b-1}w_{2b}+x_0x_{r_*+1}w_{2b}w_{2b-1}+x_0y_bz_bw_{2b}\). Summed:
\(x_0x_{p-2}T_2+x_0x_{p-1}R_{12}+x_0\,\mathrm{row}_0\).

*Total change of the orbit products:*
\(\Delta=x_0x_1R_{01}(0)+(x_0x_2+x_3x_4)T_4+x_0x_{p-2}T_2+x_0x_{p-1}R_{12}\)
(the two \(x_0\,\mathrm{row}_0\) cancel). LB34's corrections are
\((x_0x_1)R_{01}(0)\), \((x_{3j}x_{3j+2}+x_{3j+3}x_{3j+4})R_{02}(3j)\)
(\(0\le j<k\)) and \((\sum_jx_{3j+1}x_{3j+2})R_{12}\); the new
corrections must equal LB34's plus \(\Delta\). The \(R_{01}(0)\) terms
cancel; the \(j=0\) term becomes
\((x_0x_2+x_3x_4)(R_{02}(0)+T_4)=(x_0x_2+x_3x_4)T_2\), which merges with
\(x_0x_{p-2}T_2\); \(x_0x_{p-1}R_{12}\) merges into the \(R_{12}\)
correction. That is the displayed list of \(k+1\) products. \(\square\)

Checked by direct construction with exactly these corrections (no rank
factorization): full expansion equals \(Q_p\) for
\(p=11,17,23,29,41,47,53,59\) (`r394.py explicit2`,
`r394_explicit2.txt`).

## 35. Explicit corrections for the five-row gadget (lambda = 3) (round 382, R051)

**Theorem (R051).** For every prime \(p\ge7\),
\[
\sigma\bigl(Q_p^{(3)}\bigr)\le\bigl(2\lfloor p/5\rfloor+(p\bmod5)\bigr)p+4\lfloor p/5\rfloor+1 .
\]
*Proof.* Translates by \(5t\) of the gadget of section 10 (\(\lambda=3\),
\(\gamma=1\), rows \(0..4\)), remaining rows monomial. In one gadget the
\(x\)-linear terms are \(x_0z_0,x_2y_\beta\) (in \(A_1\)), \(x_1w_1\) (\(B_1\)),
\(x_2y_0,x_4z_{c_1}\) (\(A_2\)), \(x_3y_{-1},x_4z_{c_2}\) (\(B_2\)); so its
residual has exactly the blocks \((0,1)\): \(\operatorname{Tr}(z_0w_1)\),
\((1,2)\): \(\operatorname{Tr}(y_\beta w_1)\), \((2,3)\): \(\operatorname{Tr}(y_0y_{-1})\),
\((2,4)\): \(\operatorname{Tr}(y_0z_{c_2})\), \((3,4)\): \(\operatorname{Tr}(z_{c_1}y_{-1})\).
The translation does not move \(y\), so the \((2,3)\) quadric is the same
for all copies; grouping equal quadrics gives at most
\(4\lfloor p/5\rfloor+1\) corrections. \(\square\)

This replaces the count \((9p-3)/2\) of R040 by \(4\lfloor p/5\rfloor+1\)
(e.g. \(p=43\): 850 instead of 1009). Check with the grouped corrections
and full expansion for all primes \(7\le p\le47\)
(`experiments/a-strength/r395.py`, `r395_results.txt`; sometimes further
coincidences give fewer, e.g. 63 at \(p=11\)).

## 36. Manuscript

`papers/upper_bounds_Qp.tex` (and `.pdf`, 3 pages): setting, LB34 (owner),
Theorem A = R050 with both proofs, the exact SAT method, the five-row
gadget, Theorem B = R051, hub-and-spokes and tilings, record table, the
three-rows conjecture.

## 37. Explicit corrections for hub-and-spoke tiles (round 383, R052)

**Residual of one hub-and-spoke system** (section 11; translation
\(a\mapsto a+s\) moves \(x,z,w\), not \(y\)). The \(x\)-linear terms are:
hub \(A_0\): \(x_0z_0\), the additions \(x_{\mp\lambda v}z_{\pm\lambda v}\) (Z-spokes) and
\(x_{ct}y_{\beta t}\) (S-spokes); hub \(B_0\): \(x_\gamma w_\gamma\); Z-spoke:
\(A\ni x_{-\lambda v}w_0,\ x_{\lambda v}w_{\lambda v}\), \(B\ni x_{(1-\lambda)v}w_{(1-\lambda)v}\);
S-spoke: \(A\ni x_{ct}y_0,\ x_{(\lambda+1)t}z_{c_1t}\), \(B\ni x_{\lambda t}y_{-t},\ x_{(\lambda+1)t}z_{c_2t}\).
Hence the pair blocks are: hub \((0,\gamma)\): \(\operatorname{Tr}(z_0w_\gamma)\);
per Z-spoke \((\mp\lambda v,\gamma)\): \(\operatorname{Tr}(z_{\pm\lambda v}w_\gamma)\) and
\((-\lambda v,(1-\lambda)v)\): \(\operatorname{Tr}(w_0w_{(1-\lambda)v})\),
\((\lambda v,(1-\lambda)v)\): \(\operatorname{Tr}(w_{\lambda v}w_{(1-\lambda)v})\); per S-spoke
\((ct,\gamma)\): \(\operatorname{Tr}(y_{\beta t}w_\gamma)\), \((ct,\lambda t)\):
\(\operatorname{Tr}(y_0y_{-t})\), \((ct,(\lambda+1)t)\): \(\operatorname{Tr}(y_0z_{c_2t})\),
\(((\lambda+1)t,\lambda t)\): \(\operatorname{Tr}(z_{c_1t}y_{-t})\).

**Lemma.** \(\operatorname{Tr}(y_iy_j)\) and \(\operatorname{Tr}(w_iw_j)\) are invariant
under the translation (for \(w\): \(\operatorname{Tr}(w_{i+s}w_{j+s})=\sum_uw_uw_{u+j-i}\) since
\(g\) moves \(w\) by \(\lambda\), invertible mod \(p\)).

So per copy at most \(1+2m_Z+3m_S\) quadrics are new and
\(2m_Z+m_S\) are shared by all copies (\(m_Z,m_S\) = numbers of spokes of
each type).

**Theorem (R052).** Let a tile be given (section 14: \(\gamma\), \(m=m_Z+m_S\)
spokes, \(N=2+3m\), rows \(R\) distinct mod \(N\), window \(w=\max R-\min R\)).
For every prime \(p>w\) with \(p\nmid\lambda(\lambda^2-1)\) and
\(J=\lfloor(p-1-w)/N\rfloor+1\):
\[
\sigma(Q_p^{(\lambda)})\le(1+m)pJ+(p-NJ)p+(1+2m_Z+3m_S)J+2m_Z+m_S .
\]
(The tile with \(N=5\) is R051.) For \(\lambda=3\) and the tiles found
(normalized spoke parameters, `r396.py`):

| \(N\) | \(m_Z,m_S\) | window \(w\) | per copy / shared | leading coefficient |
|---|---|---|---|---|
| 5 | 0, 1 | 4 | 4 / 1 | 2/5 |
| 8 | 2, 0 | 18 | 5 / 4 | 3/8 |
| 11 | 2, 1 | 31 | 8 / 5 | 4/11 |
| 17 | 1, 4 | 40 | 15 / 6 | 6/17 |
| 20 | 4, 2 | 57 | 15 / 10 | 7/20 |
| 68 | 17, 5 | 228 | 50 / 39 | 23/68 |

In particular, from \(N=68\): \(\sigma(Q_p^{(3)})\le\frac{23}{68}p^2+320p+39\)
for all primes \(p>228\) (using \(p-NJ\le w+N\), \((1+m)pJ\le\frac{23}{68}p(p-1-w)+23p\),
\(50J<p\)). Checked by full expansion with grouped corrections
(`r396_results.txt`): \(N=8\), \(p=31,41,61,71\) (e.g. \(p=61\): 1925,
equal to the formula; \(p=71\): 2591 against 2595); \(N=11\), \(p=61,67\);
\(N=5\), \(p=41,61\). The large linear term comes from the uncovered rows
(window); covering them by five-row gadgets instead of monomials would
lower it.

**LB34 minus two (\(\lambda=2\)).** `r393.py` on the R050 decomposition at
\(p=7\) with \(r=2\) (total 23), unrestricted: no result within this round (the run had not finished when the round was committed); the earlier unrestricted run on LB34's input was UNKNOWN after 534 s.

## 38. Table of best explicit bounds, p <= 67 (round 384)

lambda = 3 values for p = 47..67 are new full decompositions from r373.py (hub-and-spokes, exact packing, rank-factorized corrections), each verified by r372.py (witnesses witness_r373_lam3_p{47,53,59,61,67}.json, log r373_lam3_p47_67.txt). All other entries as in sections 30 to 35.

| p | lambda=2 (R050) | lambda=3 best explicit | lambda=3 R051 formula | (p^2+1)/2 |
|---|---|---|---|---|
| 7 | 24 | 24 | 33 | 25 |
| 11 | 48 | 56 | 64 | 61 |
| 13 | 70 | 76 | 100 | 85 |
| 17 | 108 | 120 | 149 | 145 |
| 19 | 140 | 151 | 203 | 181 |
| 23 | 192 | 228 | 270 | 265 |
| 29 | 300 | 347 | 427 | 421 |
| 31 | 352 | 369 | 428 | 481 |
| 37 | 494 | 519 | 621 | 685 |
| 41 | 588 | 658 | 730 | 841 |
| 43 | 660 | 691 | 850 | 925 |
| 47 | 768 | 850 | 977 | 1105 |
| 53 | 972 | 1065 | 1260 | 1405 |
| 59 | 1200 | 1253 | 1579 | 1741 |
| 61 | 1302 | 1350 | 1574 | 1861 |
| 67 | 1564 | 1597 | 1929 | 2245 |

**LB34 minus two (lambda = 2), p = 13 on the R050 input, r = 4:** rows {0,1,9,10,11,12} UNSAT (23 s); rows {0,1,2,3,9,10,11,12} UNSAT (26 s); rows {0..5, 9..12} and all rows except 6: UNKNOWN (272 s). So a second saving, if it exists at p = 13, must use the middle rows 6, 7, 8 together with others; no local trick at the second chain end.

## 39. Richer classes at p = 5: the exact encoding does not calibrate (round 385, F022)

`experiments/a-strength/r397.py` = r382 with richer factor classes:
orbit factors may contain \(x\)-\(x\) monomials (`ORB=xx`); free products
either \(x\)-\(x\) times pure (`xxpure`), general cross plus \(x\)-\(x\) on
both sides (`cross`), or cross times pure (`lin`). Calibration target:
the known 12 at \(p=5\), \(\lambda=2\), shift \((0,1)\), \(k=2\), \(e=2\).

| ORB | FREE | variables | result |
|---|---|---|---|
| lin | xxpure (= r382) | 39 440 | SAT in 21 s in round 367; UNKNOWN at a 20 s limit now |
| xx | cross | 89 950 | UNKNOWN (174 s) |
| xx | xxpure | 41 860 | UNKNOWN (203 s) |

(Two of the parallel runs were killed without output, probably by memory
pressure; the rows above are single runs whose output was read.) Since
the richer encodings cannot even recover 12, they cannot test 11; the
question whether \(Q_5\) has strength at most 11 in a class outside
"linear in \(x\) plus pure" stays open. Also: row-restricted exact runs
on the \(\lambda=3\), \(p=47\) witness do not finish building within 120 s
(the encoding is too large at that size).

## 40. Single product, P' a monomial, |P| <= 3: complete enumeration (round 386, R053)

For one orbit product of the \(x\)-fixing shift with \(P'=m_0\) a cross
monomial and \(P\) a sum of \(s\le3\) cross monomials, the validity
condition \(\operatorname{Tr}(Pm_0)=0\) means: every monomial of \(P\)
shares a variable with \(m_0\), except possibly two monomials \(m,m'\)
with the same quartic class \([mm_0]=[m'm_0]\) (a sum of single orbit
classes vanishes only if they cancel in pairs). For \(s\le2\) total
monomials \(\le3\), so "rows \(\le\) monomials" (section 15) already gives
\(\le3\) rows; the content is \(\lambda=3\) (bound 2) and \(s=3\).

`experiments/a-strength/r398.py` (\(s=2\)) and `r399.py` (\(s=3\))
enumerate all such configurations (\(m_0\) up to translation and scaling,
\(P\) arbitrary, connected or not) and count the rows covered
(`r398_r399_results.txt`):

**R053 (computational).** For \(\lambda=3\) one such product covers at most
2 rows for every prime \(7\le p\le31\) (\(s\le2\)) and \(7\le p\le19\)
(\(s=3\)); for \(\lambda=2\) at most 3 rows (\(s\le2\): \(7\le p\le23\);
\(s=3\): \(p=7,11,13\)), attained e.g. by \(P'=y_0z_0\),
\(P=y_0z_1+z_0w_1\). The numbers of two-row products for \(\lambda=3\),
\(s=2\), are exactly \(36(p-1)\) at all eight primes, which suggests a
\(p\)-uniform structure and a symbolic proof for all \(p\) (not done).
This extends the owner's LB38 (\(\lambda=3\), \(p=11,13\)).

Track B note: the \(\lambda=3\) run at \(p=71\) (r373.py) had not finished
when this round was committed; no result is claimed.

## 41. Proof of the single-product bound for all primes (round 387, R054)

Setting of section 40 with \(|P|\le2\): one orbit product of the
\(x\)-fixing shift \(g\) (\(y\mapsto y+1,\ z\mapsto z+1,\ w\mapsto w+\lambda\)), \(P'=m_0\)
a cross monomial, \(P=m_1+m_2\) (or \(P=m_1\)) cross monomials,
\(\operatorname{Tr}(Pm_0)=0\), \(\lambda\notin\{0,1\}\), \(p\) odd. Rows are the classes
\(r_a=[y_0z_aw_a]\). Write \([\,\cdot\,]\) for the \(g\)-orbit class of a cubic monomial.

**Lemma 1 (graph criterion).** Row \(a\) is covered iff, in the graph whose
vertices are cubic classes, with an edge \(\{[tm_1],[tm_2]\}\) for every variable
\(t\notin m_1\cup m_2\), the component of \(r_a\) contains a *grounded* vertex:
\([tm_0]\) (\(t\notin m_0\)), \([tm_2]\) (\(t\in m_1\)), \([tm_1]\) (\(t\in m_2\)).
*Proof.* The row criterion asks whether \(\operatorname{Tr}(r_a)\) lies in the span of
\(\operatorname{Tr}(tm_0)\) and \(\operatorname{Tr}(t(m_1+m_2))\); these are the unit vectors of the
grounded vertices and the edge vectors \(e_u+e_v\). Over \(\mathbb F_2\) a unit
vector lies in such a span iff its component is grounded. Checked against
the linear algebra of r398 on every configuration (`r400.py`; 0
disagreements at \(\lambda=3\), \(p=7,11,13,17,19\); \(\lambda=2\), \(p=11,13,17,19\);
\(p=11\), \(\lambda=4,5,6,7,10\)).

**Line picture.** \(y_iz_jw_k\mapsto\pi=(j-i,\ k-\lambda i)\in\mathbb F_p^2\) is a bijection from
\(yzw\)-classes to points; rows are the diagonal \(D=\{X=Y\}\). The \(yzw\)-classes
containing a translate of a cross monomial \(m\) form a line \(\ell(m)\):
\(X=j-i\) (\(m=y_iz_j\)), \(Y=k-\lambda i\) (\(y_iw_k\)), \(Y-\lambda X=k-\lambda j\) (\(z_jw_k\)).
Lines of the same type are parallel (equal iff the monomials are translates),
lines of different types meet in one point, and every \(\ell(m)\) meets \(D\) in
exactly one point \(d(m)\) (slopes \(\infty,0,\lambda\ne1\)). Put \(r_i=d(m_i)\).
\(r_0\) is always covered (\(\ell(m_0)\) is grounded).

**Case S (same type \(A\), group \(a\) missing from \(A\)).** Every edge with
\(t\in a\) joins \(yzw\)-vertices (it is the translation \(v\mapsto v+\delta\) from
\(\ell(m_1)\) to \(\ell(m_2)\), \(\delta\) constant); edges with \(t\notin a\) join two
non-\(yzw\) classes; grounded \(yzw\)-vertices are only \(\ell(m_0)\) (the others contain
two variables of a group of \(A\)). So a row is covered iff its \(\delta\)-component
meets \(\ell(m_0)\).
- type\((m_0)=A\): if both \(m_1,m_2\) share a variable with \(m_0\), all three lines
  are distinct and parallel, so no component of a point of \(\ell(m_1)\cup\ell(m_2)\)
  meets \(\ell(m_0)\): 1 row. [Auditor, 2026-12-04, run 24: "all three lines are
  distinct" fails when \(m_2\) is a translate of \(m_1\), e.g. \(m_0=y_0z_0\),
  \(m_1=y_0z_1\), \(m_2=y_{-1}z_0\); then \(\ell(m_1)=\ell(m_2)\ne\ell(m_0)\), the
  component of a point of that line is the line itself, parallel to
  \(\ell(m_0)\), and the conclusion (1 row) is unchanged. See the Auditor
  revision at the end.] Otherwise \([m_1m_0]=[m_2m_0]\) forces \(m_1,m_2\) to be the two
  translates \(g^{\pm c}m_0\) (decompose the quartic), all lines coincide: 1 row.
- type\((m_0)\ne A\): \(\ell(m_1)=\ell(m_2)\) is impossible (sharing would put two
  different \(s\)-variables equal to the one of \(m_0\), \(s=A\cap\mathrm{type}(m_0)\);
  equal quartic classes force the translation to fix the single variable of the
  third group, hence \(m_1=m_2\)); the latter argument also excludes the
  non-sharing alternative altogether. So \(m_1=(s_0,x_1)\), \(m_2=(s_0,x_2)\) share
  \(s_0\) with \(m_0=(s_0,y_0)\); then \(r_1\) is covered only if \(r_1+\delta\in\ell(m_0)\cap\ell(m_2)
  =[y_0s_0x_2]\), i.e. \(r_1=[y_0s_0x_1]\in\ell(m_0)\), \(r_1=r_0\); same for \(r_2\). 1 row.

**Case D (types \(A\ne B\) of \(m_1,m_2\); \(s=A\cap B\), \(a\notin A\), \(b\notin B\)).**
An edge with \(t\in a\) joins the \(yzw\)-vertex \(v=[tm_1]\in\ell(m_1)\) to the leaf
\(N_1(v)=[tm_2]\) (two \(a\)-variables and one \(s\)-variable); with \(t\in b\) it joins
\(v\in\ell(m_2)\) to \(N_2(v)=[tm_1]\); edges with \(t\in s\) join classes with two
\(s\)-variables. A leaf \(\{t,u,v\}\) contains a translate of \(m_2\) only through the
pair it came from, so it has degree one, and the profiles
\(a^2s,\ b^2s,\ s^2\ast\) are distinct. Hence the component of a row \(r\) is
\(\{r,N_1(r),N_2(r)\}\) (where defined), and only rows on \(\ell(m_1)\cup\ell(m_2)\) have
leaves: **covered rows \(\subseteq\{r_0,r_1,r_2\}\), at most 3.** The grounded
\(yzw\)-vertices are \(\ell(m_0)\), \(G_1=[b_1m_2]\in\ell(m_2)\) (\(b_1\) the \(b\)-variable
of \(m_1\)) and \(G_2=[a_2m_1]\in\ell(m_1)\); a leaf \(N_1\) can be grounded only by
some \([tm_0]\), which needs type\((m_0)=B\) (profile \(a^2s\)), and \(N_2\) only if
type\((m_0)=A\). By symmetry let type\((m_0)\in\{B,\{a,b\}\}\).
- type\((m_0)=\{a,b\}\): \(\operatorname{Tr}(Pm_0)=0\) forces both to share (the quartic
  profiles differ): \(m_1=(s_1,b_0)\), \(m_2=(s_2,a_0)\), \(m_0=(a_0,b_0)\). Then
  \(G_1,G_2\in\ell(m_0)\) and no leaf is grounded: 1 row.
- type\((m_0)=B\), \(m_0=(s_0,a_0)\): \(m_1\) must share \(s_0\): \(m_1=(s_0,b_1)\); \(m_2\)
  shares \(s_0\) or \(a_0\).
  (i) \(m_2=(s_0,a_2)\): \(G_1=G_2=[s_0a_2b_1]\in\ell(m_1)\cap\ell(m_2)\); \(r_2\) is covered
  only if \(r_2=G_1\), and then \(r_1=r_2\). At most \(\{r_0,r_1\}\): 2 rows.
  (ii) \(m_2=(s_2,a_0)\), \(s_2=g^c s_0\), \(c\ne0\): \(G_2\in\ell(m_0)\); \(r_2\) is covered iff
  \(r_2=G_1\); \(r_1\) is covered iff \(r_1=G_1\) (then \(r_1=r_2\)) or \(N_1(r_1)\) is
  grounded, and comparing \(s\)-variables, \([a_ts_2a_0]=[t'm_0]\) iff
  \(a_t=g^c a_0\), i.e. \(r_1=[(g^ca_0)\,m_1]\). Three rows iff both
  \(G_1\in D\) and \([(g^ca_0)m_1]\in D\) (they are then distinct from each other and
  from \(r_0\), on three distinct lines).

The two diagonal conditions in (ii), for the six assignments of
\((s,a,b)\) to the groups (\(m_0=s\text{-}a\) with \(s_0,a_0\) and \(m_1\)'s \(b\)-index free;
explicit coordinates in the round-387 notes below), are two affine equations
whose difference is \(\sigma\cdot(\text{linear in }\lambda)=0\) with \(\sigma\ne0\):

| \(s,a,b\) | \(G_1\in D\) and \(r_1\in D\) | difference |
|---|---|---|
| y,z,w | \(\alpha-\sigma=\beta-\lambda\sigma\), \(\alpha+\sigma=\beta\) | \(\lambda=2\) |
| z,y,w | \(\sigma-\alpha=\beta-\lambda\alpha\), \(-\alpha-\sigma=\beta-\lambda(\alpha+\sigma)\) | \(\lambda=2\) |
| y,w,z | \(\beta-\sigma=\alpha-\lambda\sigma\), \(\beta=\alpha+\lambda\sigma\) | \(\lambda=1/2\) |
| w,y,z | \(\beta-\alpha=\sigma-\lambda\alpha\), \(\beta-\alpha-\sigma/\lambda=-\lambda\alpha-\sigma\) | \(\lambda=1/2\) |
| z,w,y | \(\sigma-\beta=\alpha-\lambda\beta\), \(-\beta=\alpha+\lambda\sigma-\lambda\beta\) | \(\lambda=-1\) |
| w,z,y | \(\alpha-\beta=\sigma-\lambda\beta\), \(\alpha+\sigma/\lambda-\beta=-\lambda\beta\) | \(\lambda=-1\) |

(Coordinates: row y,z,w: \(m_0=y_0z_\alpha\), \(m_2=y_\sigma z_\alpha\), \(m_1=y_0w_\beta\),
\(G_1=[w_\beta y_\sigma z_\alpha]\), \(r_1=[z_{\alpha+\sigma}y_0w_\beta]\); the others analogously,
with \(c=\sigma\) for \(s\in\{y,z\}\) and \(c=\sigma/\lambda\) for \(s=w\).) For \(|P|=1\) the
grounded set is \(\ell(m_0)\cup\ell(m_1)\) plus non-\(yzw\) classes: at most 2 rows.

**Theorem (R054).** For \(\lambda\notin\{0,1\}\) a single orbit product with \(P'\) a
cross monomial and \(P\) a sum of at most two cross monomials covers at most
3 rows, and at most 2 unless \(\lambda\in\{2,1/2,-1\}\) (the harmonic values of
section 26), where 3 is attained (row y,z,w at \(\lambda=2\): \(P'=y_0z_0\),
\(P=y_1z_0+y_0w_1\), rows \(0,1,-1\)). In particular for \(\lambda=3\) and every prime
\(p\ge7\) the bound is 2 (for \(p=5\), \(3\equiv1/2\)). This proves the \(s\le2\) part of
R053 for all primes and explains it: the third row needs harmonicity.

Check of the dichotomy (`r400_results.txt`): at \(p=11\), \(\lambda=6\ (=1/2)\) and
\(\lambda=10\ (=-1)\) give 40 three-row products, \(\lambda=4,5,7\) give none; \(\lambda=2\) gives
\(4(p-1)\) three-row products at \(p=11,13,17,19\), \(\lambda=3\) gives \(36(p-1)\) two-row
products at \(p=7,\dots,19\).

## 42. Single product with |P| = 3 (round 388, R055)

Notation of section 41; \(P=m_1+m_2+m_3\), \(P'=m_0\). By section 40 the trace
condition leaves two kinds: (share1+pair) \(m_1\) shares a variable with \(m_0\),
\(m_2,m_3\) do not and \([m_2m_0]=[m_3m_0]\); (share3) all three share a variable with
\(m_0\).

**Support lemma (section 15).** A row \(r\) can be covered only if
\(r\in\ell(m)\) for some \(m\in\{m_0,\dots,m_3\}\): otherwise no generator
\(\operatorname{Tr}(tm_0)\), \(\operatorname{Tr}(tP)\) has \(r\) in its support. So covered rows
\(\subseteq\{d(m_0),\dots,d(m_3)\}\).

**Lemma (share1+pair).** If \(m_2,m_3\) share no variable with \(m_0\) and
\(m_2m_0=g^e(m_3m_0)\) with \(m_2\ne m_3\), then \(m_2=g^em_0\), \(m_3=g^{-e}m_0\).
*Proof.* If the type of \(m_2\) differs from that of \(m_0\), one group of
\(m_0\)'s type occurs once in the quartic \(m_2m_0\), and \(g^e\) must fix that variable,
so \(e=0\) and \(m_2=m_3\). So all three have the same type; comparing the two
variables of each group, \(e\ne0\) forces \(m_0=g^em_3\) and \(m_2=g^em_0\).
Hence \(\ell(m_2)=\ell(m_3)=\ell(m_0)\) and, by the support lemma, **at most 2 rows**
(\(d(m_0)\), \(d(m_1)\)), for every \(\lambda\) and every \(p\). (Data: \(m_0=y_0w_0\),
\(P=y_0w_1+y_1w_3+y_{10}w_8\) at \(p=11\), \(\lambda=3\).)

**share3, computational.** `r402.py` (share3 only):
\(\lambda=3\): max 2 rows at \(p=13\) (576 two-row products) and \(p=23\) (1056 \(=48(p-1)\)
two-row products, 704 880 configurations, 693 s); \(\lambda=2\), \(p=23\): max 3
(88 \(=4(p-1)\) three-row products), as at smaller \(p\) (R053, \(p\le19\)).

**Heredity (computational).** `r403.py`, `r403b.py`: every share3 product
covering at least 2 rows has a sub-product of at most 2 of its monomials whose
covered rows contain all of them (\(p=11\), \(\lambda=2,3,4,5,6,7,10\): 440 or 480
products, all hereditary; three-row products at \(p=11\), \(\lambda=2,6,10\) and
\(p=13\), \(\lambda=2\): all contain an R054 three-row pair). Multi-row patterns by
types are listed in `r401_p11_l*.txt`.

**R055.** (a) Proved for all \(\lambda,p\): a share1+pair product covers at most 2
rows. (b) Computational: share3 products cover at most 2 rows for \(\lambda=3\),
\(7\le p\le23\) (R053 to \(p=19\), r402 at \(p=23\)). (c) Conjecture (heredity):
the rows of a share3 product are covered by a sub-product of at most two of its
monomials; with R054 this would give \(|P|\le3\): at most 3 rows, at most 2
unless \(\lambda\in\{2,1/2,-1\}\), for all primes.

## 43. Proof of the share3 case; |P| <= 3 settled for all primes (round 389, R056)

\(m_0=(u_0,v_0)\) of type \(UV\), \(W\) the third group. A monomial sharing a variable
with \(m_0\) is of one of four kinds: \(\alpha=(u_0,v)\), \(\beta=(u,v_0)\) (type \(UV\)),
\(\gamma=(u_0,w)\) (type \(UW\)), \(\delta=(v_0,w)\) (type \(VW\)). \(H_t\) denotes the class
vector of \(\operatorname{Tr}(tP)\); grounded classes are \([tm_0]\).

**Peeling lemma.** If a class (not a row) occurs in exactly one remaining
generator \(H_t\) and is not grounded, \(H_t\) can be deleted (its coefficient
in any representation of a row is 0); iterate. \(H_{u_0}\) and \(H_{v_0}\) are
\(\equiv0\) modulo grounded classes (every term is zero or a \([tm_0]\)).

**Profiles.** For \(t\in W\): \(\alpha,\beta\) give \(yzw\)-points, \(\gamma\) gives \(W^2U\), \(\delta\)
gives \(W^2V\). For \(t\in U\): \(\alpha,\beta\) give \(U^2V\) (as do grounds), \(\gamma\) gives
\(U^2W\), \(\delta\) a point of \(\ell(\delta)\). For \(t\in V\): \(\alpha,\beta\) give \(V^2U\) (as do
grounds), \(\gamma\) a point of \(\ell(\gamma)\), \(\delta\) gives \(V^2W\). A single \(\gamma\) makes its
\(U^2W\) classes \([uu_0w_\gamma]\) and \(W^2U\) classes \([wu_0w_\gamma]\) private (equality forces a
translation fixing \(u_0\)), so it deletes all \(H_u\) and all \(H_w\), \(w\ne w_\gamma\);
symmetrically for a single \(\delta\).

Let \(c_\gamma,c_\delta\) be the numbers of \(\gamma,\delta\) monomials (\(c_\gamma+c_\delta\le3\)).

- \((1,1)\): only \(H_{w^*}\) can survive (\(w^*=w_\gamma=w_\delta\)), a single point: \(\le2\) rows.
- \((1,2)\), \((2,1)\): surviving \(yzw\)-points all lie on \(\ell(\gamma)\) (resp. \(\ell(\delta)\)): \(\le2\).
- \((3,0)\), \((0,3)\): only \(H_v\) (resp. \(H_u\)) carry points, triples on three parallel
  lines with disjoint supports; a point is covered only if the other two points of
  its triple are the grounded intersections with \(\ell(m_0)\); two such would make
  one triple fully grounded: \(\le2\).
- \((2,0)\), \((0,2)\): after peeling (private \(W^2U\) for \(w\notin\{w_1,w_2\}\), private
  \(U^2W\) in \(H_{g^{\pm c}u_0}\), private \(V^2U\) in \(H_v\) except one \(v^*\)) the survivors
  are \(H_{w_1}+H_{w_2}\) and \(H_{v^*}\), two weight-two vectors of ungrounded points:
  only \(d(m_0)\), 1 row.
- \((0,0)\): only \(H_w\) carry points, triples on lines parallel to \(\ell(m_0)\) and
  distinct from it; at most two of the three lines coincide (an \(\alpha\) and a \(\beta\));
  no combination has weight 1: 1 row.
- \((1,0)\) with \(X_1,X_2\in\{\alpha,\beta\}\) (and \((0,1)\) symmetrically): survivors \(H_{w_\gamma}=
  [w_\gamma X_1]+[w_\gamma X_2]\) (no non-\(yzw\) part) and \(H_v\) (point \(c_v\in\ell(\gamma)\) plus \(V^2U\)
  terms). \([w_\gamma\alpha]\in\ell(\gamma)\), \([w_\gamma\beta]\notin\ell(\gamma)\). So for \(\alpha\alpha\), \(\beta\beta\) all
  usable points are on \(\ell(\gamma)\): \(\le2\). For \(X_1=\alpha=(u_0,v_1)\), \(X_2=\beta=(u_1,v_0)\),
  \(u_1=g^eu_0\): covered rows \(\subseteq\{d(m_0),\ a_\beta=[w_\gamma u_1v_0],\ c_v\}\); \(a_\beta\) is covered iff
  \(H_{v_1}\) is grounded iff \(v_1=g^ev_0\); \(c_v\) (\(v\ne v_1\)) iff \([vu_0v_1]=[vu_1v_0]\), i.e.
  \(v_1=g^{-2e}v_0\); both would give \(3e=0\). Hence three rows iff \(v_1=g^ev_0\),
  \(a_\beta\in D\) and \(c_{v_1}=[(g^ev_0)\gamma]\in D\): exactly the conditions of R054 case (ii)
  for the sub-product \(\gamma+\beta\) (\(s=U\), \(a=V\), \(b=W\)), so \(\lambda\in\{2,1/2,-1\}\).

**Theorem (R056).** For \(\lambda\notin\{0,1\}\) and \(p\ge5\), a share3 product covers at
most 3 rows, at most 2 unless \(\lambda\in\{2,1/2,-1\}\), and a three-row share3 product
contains an R054 three-row pair. With R054 and R055(a): **one orbit product with
\(P'\) a cross monomial and \(|P|\le3\) covers at most 2 rows for every non-harmonic
\(\lambda\) and every prime \(p\ge5\)** (in particular \(\lambda=3\), \(p\ge7\)), and at most 3 for
harmonic \(\lambda\).

Check by kinds (`r404.py`, `r404_results.txt`): maxima per kind multiset at
\(p=13\), \(\lambda=2,3\) and \(p=11\), \(\lambda=4,6,10\): 3 only for \(\{\alpha,\beta,\gamma\}\), \(\{\alpha,\beta,\delta\}\)
at harmonic \(\lambda\); \(\{\alpha,\gamma,\delta\}\), \(\{\beta,\gamma,\delta\}\), \(\{\alpha,\beta,\gamma/\delta\}\) reach 2;
all others 1; every observed maximum is within the proved bound.

## 44. Single product with |P'| = |P| = 2 (round 390, R057); manuscript section

**Setup.** \(P'=m_0+m_0'\), \(P=m_1+m_2\), all cross monomials, \(\operatorname{Tr}(PP')=0\): the XOR of
the quartic classes \([mm']\) (\(m\in P\), \(m'\in P'\), no shared variable) is empty, i.e. the
"signatures" \(\{[mm_0]\}\triangle\{[mm_0']\}\) of \(m_1\) and \(m_2\) agree. The graph
criterion of section 41 holds with two edge families \(\{[tm_0],[tm_0']\}\),
\(\{[tm_1],[tm_2]\}\); grounded classes are only the at most eight classes \([tm']\)
with \(t\) in the partner monomial (so \(\ell(m_0)\) is no longer grounded and 0 rows
occur). `r405.py`; calibrated against linear algebra (`r405c.py`, 3000 random
valid configurations at \(p=7\), \(\lambda=3\): 0 disagreements).

**R057 (computational).** For \(\lambda=2\) and \(\lambda=3\), \(p=7,11,13,17,19,23,29\)
(\(m_0\) up to translation and scaling, all \(m_0',m_1,m_2\)): such a product covers
at most 2 rows; the number of two-row configurations is exactly \(12(p-1)\) and the
row histograms for \(\lambda=2\) and \(\lambda=3\) coincide (no harmonic effect). Example:
\(P'=y_0z_0+y_0w_0\), \(P=y_0z_1+y_0w_1\), rows 0, 1. (`r405_results.txt`; \(p=29\):
1 231 308 configurations, 266 s.) Proof for all primes: not done.

**Manuscript.** papers/upper_bounds_Qp.tex now has a self-contained Section 5
"One orbit product" with full proofs: graph criterion, line lemma, and
Theorem 5 (\(|P'|=1\), \(|P|\le3\): at most 3 rows, at most 2 unless \(\lambda\) harmonic)
with all cases of R054, R055(a), R056 (6 pages).

## 45. Structure of R057: reduction to two component statements (round 391)

Pairs \(\pi_0=(m_0,m_0')\), \(\pi_1=(m_1,m_2)\); for a pair \((a,b)\) the grounded classes are
\([tb]\) (\(t\in a\setminus b\)) and \([ta]\) (\(t\in b\setminus a\)).

**Lemma A (proved).** If \(a=(s,x)\), \(b=(s,y)\) share \(s\), the pair grounds exactly one
class, \(K=[sxy]\): \(t=s\) gives zero twice, \(t=x\) gives \([xb]=[xsy]\), \(t=y\) gives
\([ya]=[ysx]\), the same class. (\(K\) is a \(yzw\)-class iff \(s,x,y\) lie in three
different groups.)

**Consequence.** If both pairs share, at most two classes are grounded, so
R057 for these configurations follows from

- (C1) every grounded component contains at most one row,

and R057 in general follows from (C1) and

- (C2) if a pair does not share a variable, at most one row is covered.

**Data** (`r407.py`, all configurations): (C1) and (C2) hold at \(p=13\) (\(\lambda=2,3\)),
\(p=17\) (\(\lambda=2,3\)), \(p=19\) (\(\lambda=3\)). The extremal configurations (`r406.py`, \(p=13\))
form six type patterns of 24 each: all four products \(m_im_0^{(\prime)}\) share a
variable and both pairs share, e.g. \(P'=y_0(z_0+w_0)\), \(P=y_0(z_1+w_1)\), rows 0, 1:
both pure parts are decomposable, \(P'=s\wedge\ell'\), \(P=s'\wedge\ell\).

R057 extended: \(p=31\), \(\lambda=3\): 1 499 436 configurations, at most 2 rows, 360
\(=12(p-1)\) two-row configurations (344 s).

**Remark on the three-rows conjecture.** Rows \(\le\) number of cross pure monomials
(section 15), so \(k\) products whose pure parts have at most \(3k\) monomials in total
satisfy the conjecture trivially; R040 (5 rows, 2 products, 5 pure monomials) is
tight for that count. The conjecture is therefore only about products with many
pure monomials, where single-product results (R054 to R057: at most 3 rows with
up to 4 monomials, at most 2 in the non-harmonic case) suggest that extra monomials
do not add rows. An exhaustive two-product search with small pure parts would
not test it; the next test must use larger pure parts (e.g. \(|P|=4,5\) for one
product).

## 46. First test of the three-rows conjecture with larger pure parts (round 392)

One product, \(P'=m_0\) a cross monomial, \(P\) larger.

- `r408.py`: exhaustive over \(P\subseteq\{\)monomials sharing a variable with \(m_0\}\)
  (always valid), \(|P|=k\): \(p=11\), \(\lambda=3\), \(k=4\) (671 580 configurations): max 2
  rows; \(p=7\), \(\lambda=3\), \(k=5\): max 2; \(k=6\) (1 381 380 configurations): max **1**;
  \(p=7\), \(\lambda=2\), \(k=5\): max 2 (the harmonic third row is lost).
- `r409.py`: hill climbing over general valid \(P\) (sharing monomials and
  cancelling pairs), \(|P|\le6\), 500 s at \(p=11\): \(\lambda=3\) best 2, \(\lambda=2\) best 3
  (reached by a two-monomial \(P\)). Calibrated at \(p=7\), \(|P|\le3\) (finds 2 for
  \(\lambda=3\), 3 for \(\lambda=2\)).

So in all tests one product covers at most 3 rows (at most 2 for \(\lambda=3\)), and
the maximum is reached with few monomials; more pure monomials did not help
(\(k=6\) at \(p=7\): one row only). This is the first evidence for the three-rows
conjecture beyond the trivial range "rows \(\le\) monomials". Track A (proof of C1,
C2 of section 45): no progress this round.

## 47. Larger P' and P; no mixing of grounds in R057 (round 393)

**Hill climbing with general \(P'\), \(P\)** (`r410.py`; moves keep
\(\operatorname{Tr}(PP')=0\); full linear algebra; calibrated at \(p=7\): finds 3 for
\(\lambda=2\), \(|P'|=1\), \(|P|\le3\), and 2 in the R057 class). At \(p=11\), \(|P'|\le3\),
\(|P|\le4\), 540 s each: \(\lambda=3\) best 2 rows, \(\lambda=2\) best 3 (again reached by
\(|P'|=1\), \(|P|=2\), the R054 harmonic configuration). Together with section 46:
no single product found with more than 3 rows, or more than 2 for \(\lambda=3\).

**No mixing (R057, computational).** `r411.py`: for every R057 configuration with
a covered row at \(p=11\) (\(\lambda=3\)) and \(p=13\) (\(\lambda=2\)), the covered rows are the
union of the rows reached using only the grounded classes of \(\pi_0\) and those
reached using only the grounded classes of \(\pi_1\) (edges of both pairs kept). A
non-sharing pair together with any partner never gives more than one row; the two
rows of the extremal configurations come one from each sharing pair (each pair
grounds one class by Lemma A). So C1 is the statement that the component of
\(K_0=[sxy]\) in the union graph contains at most one row. Proofs of C1, C2: still
open.

## 48. The component of K0 is tiny (round 394); manuscript Limits section

**Data** (`r412.py`, \(p=13\), \(\lambda=3\), all both-sharing R057 configurations, the
components of \(K_0\) and \(K_1\)): every such component has 1 or 3 classes; with 3
classes it contains 2 \(yzw\)-classes and at most one row. `r412b.py` (\(p=11\)): every
3-class component is a path \(K_0\overset{\pi_1}{-}v\overset{\pi_0}{-}w\).

**Proved part.** \(K_0=\{s,x,y\}\) has no \(\pi_0\)-edge: \(K_0\) contains a translate of
\((s,x)\) or \((s,y)\) only as itself (a second copy would need a nonzero translation
fixing \(s\), or two variables of \(K_0\) in the same group forming a translate, which
forces \(c=0\)), and those occurrences give the grounding generators \(t=y\), \(t=x\).
So the component of \(K_0\) is entered only through \(\pi_1\)-edges. C1 would follow
from: (i) \(K_0\) has at most one \(\pi_1\)-edge, (ii) its neighbour \(v\) has at most one
further (\(\pi_0\)) edge, (iii) the end \(w\) has no further edge, (iv) \(v,w\) not both
rows. Not yet proved.

**Manuscript.** Section 6 now states the three-rows conjecture with the trivial
range, Theorem 7, R057 and the evidence of sections 46 and 47.

## 49. R057: dichotomy for the component of K0, and the mechanism of C2 (round 395)

**Dichotomy (data, `r413.py`, \(p=13\), \(\lambda=3\), all both-sharing configurations).**
The component of \(K_0\) is either \(\{K_0\}\) (88 596 cases) or exactly
\(\{K_0,v,K_1\}\), a path \(K_0\overset{\pi_1}{-}v\overset{\pi_0}{-}K_1\) joining the two grounded
classes (14 688 cases), and then it contains at most one row (\(K_0\), \(K_1\) or \(v\),
576 cases each). Example: \(P'=y_0(z_0+z_1)\), \(P=y_0(z_0+z_2)\): \(K_0=[y_0z_0z_1]\),
\(v=[y_0z_1z_2]\), \(K_1=[y_0z_0z_2]\); the path exists because \(P\) and \(P'\) share the
monomial \(y_0z_0\). With section 48 (no own-pair edge at \(K_0\), symmetrically at
\(K_1\)): if both components are singletons, the rows are among \(K_0,K_1\); if they
are joined, all rows lie in one three-class component. Either way at most 2 rows,
**provided the dichotomy holds** (and in the joined case not all of \(K_0,v,K_1\) are
rows).

**Mechanism of C2 (data, `r414.py`, \(p=13\)).** A configuration with a non-sharing
pair covers a row only if (a) \(P=P'\) (relation pattern `=..=`), or (b) every monomial
of \(P\) shares a variable with every monomial of \(P'\) (pattern `ssss`); in both cases
exactly one row. Example of (b): \(P'=y_0w_0+z_0w_1\), \(P=y_0w_1+z_0w_0\), so
\(P+P'=(y_0+z_0)(w_0+w_1)\).

Status: C1 and C2 remain unproved; both now have explicit target statements.

## 50. C2 case P = P' proved; structure of the all-sharing case; the joining mechanism (round 396)

**Proposition (C2(a), proved).** Let \(P=P'=a+b\) with \(a,b\) disjoint cross
monomials (then \(\operatorname{Tr}(PP')=\operatorname{Tr}(P^2)=0\)). At most one row is covered.
*Proof.* The span is that of \(\operatorname{Tr}(tP)\); graph criterion with the single
pair \((a,b)\); grounded classes \([tb]\) (\(t\in a\)), \([ta]\) (\(t\in b\)). Same type \(A\):
\(yzw\)-classes are joined only to \(yzw\)-classes (edges with \(t\) in the third group),
every grounded class has a repeated group, and edges with \(t\) in a group of \(A\) stay
among non-\(yzw\) classes: no row. Different types \(A=\{s,\alpha\}\), \(B=\{s,\beta\}\):
as in section 41 every \(yzw\)-class has only leaves of profiles \(\beta^2s\), \(\alpha^2s\),
while the non-\(yzw\) grounded classes \([a_sb]\), \([b_sa]\) have profiles \(s^2\beta\),
\(s^2\alpha\); so a row is covered only if it is one of the grounded \(yzw\)-classes
\(G_1=[a_\alpha b]\), \(G_2=[b_\beta a]\). Both contain \(a_\alpha b_\beta\), hence lie on the line
\(\ell(a_\alpha b_\beta)\), which meets the diagonal once: at most one row.

**Lemma (all-sharing structure, proved).** If \(a,b\) are disjoint and each of \(c,d\)
shares a variable with both, then \(c=(a_i,b_j)\) and \(d=(a_{i'},b_{j'})\) (each takes
one variable from each). If moreover \(c,d\) are disjoint, \(\{c,d\}\) is a perfect
matching between \(a\) and \(b\), and \(P+P'=a_1a_2+b_1b_2+c+d\) factors as
\((a_1+b_{j'})(a_2+b_j)\), a product of two binomial linear forms. (E.g.
\(P'=y_0w_0+z_0w_1\), \(P=y_0w_1+z_0w_0\), \(P+P'=(y_0+z_0)(w_0+w_1)\).)

**Joining mechanism.** If \(a=(s,x)\), \(b=(s,y)\), \(c=(s',x')\), \(d=(s',y')\) and
\(g^ec=a\) with \(g^es'=s\), then \(K_0=\{s,x,y\}=g^e\{s',x',g^{-e}y\}\) has the
\(\pi_1\)-edge to \(v=\{y,s,g^ey'\}\), which contains \(b\) with third variable
\(g^ey'\), giving the \(\pi_0\)-edge to \(\{g^ey',s,x\}=g^eK_1\), i.e. to \(K_1\) (unless one of
the third variables lies in the partner monomial, when the edge is a grounding).
Data (`r415.py`, \(p=11\)): every joined component (10 320) arises this way. Open:
that no other \(\pi_1\)-edge at \(K_0\) exists (the cases where the pair of \(K_0\) used is
\(\{x,y\}\), or \(g^es'=x\)), and that \(v\), \(K_1\) have no further edges.

## 51. Which pi1-edges occur at K0 (round 397)

`r416.py` lists, for every valid both-sharing configuration, every occurrence of a
translate \(g^e(s',z')\) (\(z'\in\{x',y'\}\)) inside \(K_0=\{s,x,y\}\):

| \(p\), \(\lambda\) | grounding (third variable = \(g^e\) of the other monomial) | pair \(\{s,x\}\), \(g^es'=s\) | pair \(\{s,y\}\), \(g^es'=s\) | pair \(\{x,y\}\) or \(g^es'\ne s\) |
|---|---|---|---|---|
| 11, 3 | 1032 | 5160 | 5160 | 0 |
| 11, 2 | 1032 | 5160 | 5160 | 0 |
| 13, 3 | 1224 | 7344 | 7344 | 0 |

So the only \(\pi_1\)-edges at \(K_0\) are the joining mechanism of section 50. The
excluded cases must be killed by the trace condition; proved so far only for
\(e=0\) with the pair \(\{x,y\}\): then \(c=(x,y)\) shares with \(a\) and \(b\) (\(\mathrm{sig}(c)=\emptyset\)),
so \(\mathrm{sig}(d)=\emptyset\) forces \(d=(x,s)=a\), and the occurrence is the grounding
\(t=s\in d\). The general case (\(e\ne0\), or \(g^es'=x\)) is open, as are the
statements about further edges at \(v\) and \(K_1\).

## 52. Proof of R057 when both pairs share a variable (round 398, R058)

Notation: \(a=(s,x)\), \(b=(s,y)\), \(c=(s',x')\), \(d=(s',y')\), \(K_0=\{s,x,y\}\),
\(K_1=\{s',x',y'\}\), \(S\) the group of \(s\). Trace condition: \(\mathrm{sig}(c)=\mathrm{sig}(d)\),
\(\mathrm{sig}(m)=\{[ma]\}\triangle\{[mb]\}\) over the members not sharing a variable.
Quartic classes are compared group by group: a translation \(g^f\) identifying two
quartics must match the variables of each group, and a group containing a single
variable forces \(f=0\).

**Step 1 (no own-pair edge, section 48).** \(K_0\) has no \(\pi_0\)-edge, \(K_1\) no
\(\pi_1\)-edge.

**Step 2 (\(\pi_1\)-edges at \(K_0\)).** A non-grounding \(\pi_1\)-edge at \(K_0\) comes from a
pair of \(K_0\) equal to \(g^e(s',z')\), \(z'\in\{x',y'\}\). Claim: the pair is \(\{s,x\}\) or
\(\{s,y\}\) and \(g^es'=s\). Write \(z'=x'\) (else swap \(c,d\)); by the \(a\leftrightarrow b\)
symmetry two cases remain.

*(1) The pair is \(\{x,y\}\), \(g^es'=x\), \(g^ex'=y\).* Then \(S,X,Y\) are distinct, \(c=g^{-e}(x,y)\)
and \(d=(g^{-e}x,y')\) with \(y'\in S\cup Y\). If \(e=0\): \(c=(x,y)\) shares with \(a\) and \(b\), so
\(\mathrm{sig}(d)=\emptyset\) forces \(d=a\) and the occurrence is the grounding \(t=s\in d\).
If \(e\ne0\): \(c\) shares with neither \(a\) nor \(b\), so \(\mathrm{sig}(c)=\{[ca],[cb]\}\) with profiles
\(X^2YS\), \(XY^2S\). If \(y'\in S\), the profiles of \(d\)'s classes are \(X^2S^2\), \(XS^2Y\): no
match. If \(y'\in Y\), matching needs \([da]=[ca]\); the single \(S\)-variable gives \(f=0\),
hence \(y'=g^{-e}y\), \(d=c\). Contradiction.

*(2) The pair is \(\{s,x\}\) but \(g^es'=x\), \(g^ex'=s\)* (so \(c=g^{-e}a\), \(e\neq0\) since \(c\ne a\) would
otherwise share \(x\) with \(d\) and the edge is a grounding), \(d=(g^{-e}x,y')\).
[Auditor, 2026-12-04, run 25: the parenthesis is incomplete. For \(e=0\): \(c=a\), \(\mathrm{sig}(c)=\emptyset\), and
\(\mathrm{sig}(d)=\emptyset\) for \(d=(x,y')\) forces \(y'=y\) (\(y'=s\) gives \(d=c\)); only then is the occurrence the
grounding \(t=y\in d\). See the Auditor revision for sections 44 to 52 at the end.]
(\(\alpha\)) \(Y\ne X\): \(\mathrm{sig}(c)=\{[ca],[cb]\}\) (profiles \(S^2X^2\), \(S^2XY\)); matching forces
\(y'\in S\), \(y'\ne s\) and \([da]=[ca]\); comparing the \(X\)-pairs \(\{g^{-e}x,x\}\) gives \(f=0\)
(else \(e=-e\)), so \(y'=g^{-e}s\) and \(d=c\). (\(\beta\)) \(Y=X\): if \(y'\notin S\) both signatures must
be empty, but \([da]=[db]\) forces (single \(S\)-variable) \(x=y\); if \(y'=s\), \(\mathrm{sig}(d)=\emptyset\) and
\([ca]=[cb]\) forces \(x=y\) or \(e=0\); if \(y'\in S\setminus\{s\}\), \([ca]\) is in \(\mathrm{sig}(c)\) (it equals
neither \([cb]\) nor, by the same pair comparison, \([da]\) or \([db]\)) but not in
\(\mathrm{sig}(d)\). Contradiction in all cases.

So every \(\pi_1\)-edge at \(K_0\) is the joining edge of section 50: \(g^ec=a\) (or \(b\)) with
\(g^es'=s\). There is at most one: two would give \(g^ec=a\), \(g^{e'}d=b\) with \(e=e'\) (matching
\(s\)), i.e. \(P'=g^eP\), and then \(K_0=g^eK_1\) and the occurrence is a grounding; or
\(a,b\) (or \(c,d\)) translates fixing the shared variable, i.e. equal.

**Step 3 (the middle vertex).** With \(g^ec=a\): \(v=\{y,s,g^ey'\}\). Its pairs are \(b\) (edge
to \(g^eK_1=K_1\)), \(g^ed\) (edge back to \(K_0\)) and \(\{y,g^ey'\}\), which contains no
\(S\)-variable and so is no translate of \(a,b,c,d\) (each contains its \(S\)-variable).
\(b\) is a translate of \(c\) or \(d\) only via \(g^e\) (matching \(s\)), giving \(b=a\) or
\(P'=g^eP\); \(g^ed\) is a translate of \(a\) or \(b\) only if \(g^ed\in\{a,b\}\), excluded likewise.
So \(v\) has exactly two edges. By Step 2 applied with the roles of \(P\), \(P'\)
exchanged, the only \(\pi_0\)-edge at \(K_1\) is the one to \(v\).

**Theorem (R058).** If \(P'=a+b\) and \(P=c+d\) with \(a,b\) sharing a variable and
\(c,d\) sharing a variable, \(\operatorname{Tr}(PP')=0\), then the component of \(K_0\) is \(\{K_0\}\)
or \(\{K_0,v,K_1\}\), and at most 2 rows are covered, for every \(\lambda\notin\{0,1\}\) and
every prime \(p\ge5\).
*Proof.* Steps 1 to 3; the grounded classes are only \(K_0,K_1\) (Lemma A), so the
covered rows lie in their components: \(\{K_0\},\{K_1\}\) (two rows at most) or
\(\{K_0,v,K_1\}\), where \(K_0\) and \(v\) both contain \(b\) and so lie on \(\ell(b)\) when they are
\(yzw\)-classes; a line meets the diagonal once, so at most two rows.

Remaining for R057 in general: configurations in which a pair does not share
(C2 case (b) and its relatives; C2 case \(P=P'\) is proved).

## 53. Non-sharing pair: classification of valid partners (round 399); manuscript

Let \(a,b\) be disjoint. For a monomial \(m\) record whether it shares a variable
with \(a\) and/or \(b\): SS, S0, 0S, 00. Then \(\mathrm{sig}(m)=\emptyset\) (SS), \(\{[mb]\}\) (S0),
\(\{[ma]\}\) (0S), \(\{[ma],[mb]\}\) or \(\emptyset\) (00, the latter iff \([ma]=[mb]\)). The condition
\(\mathrm{sig}(c)=\mathrm{sig}(d)\) leaves exactly these partner classes:

1. both of \(c,d\) have empty signature (SS, or 00 with \([ma]=[mb]\));
2. S0/S0 with \([cb]=[db]\); 0S/0S with \([ca]=[da]\);
3. S0/0S with \([cb]=[da]\) (this contains \(P=P'\): \(c=a\), \(d=b\));
4. 00/00 with \(\{[ca],[cb]\}=\{[da],[db]\}\).

By `r414.py` (\(p=13\)) rows occur only for \(P=P'\) (inside class 3; proved: at most
one row, section 50) and for SS/SS (inside class 1; structure lemma of section
50). Target for the next step: prove that classes 2, 4, the rest of 3 and the
self-cancelling part of 1 cover no row, and that SS/SS covers at most one.

**Manuscript.** Section 5 now contains Proposition (two binomials): part (1) is
R058 with proof, part (2) is C2 for \(P=P'\). Rebuilt (6 pages), sent.

## 54. Equal-type pairs cover nothing; class counts for a disjoint pair (round 400)

**Lemma Z (proved).** In the setting of R057, if \(m_0,m_0'\) have the same type and
\(m_1,m_2\) have the same type, no row is covered.
*Proof.* Let \(f\) be the indicator of all \(yzw\)-classes. An edge \(\{[tm],[tm']\}\) of a pair of
equal type \(A\) has both ends \(yzw\) (\(t\) in the group missing from \(A\)) or both ends
non-\(yzw\) (\(t\) in a group of \(A\)), so \(f\) sums to 0 on every edge. Every grounded class
\([tm']\) with \(t\in m\) has two variables in a group of \(A\), so \(f=0\) on grounded classes.
Hence \(f\) vanishes on the span while \(f(r_a)=1\) for every row.

Check (`r418.py`, \(p=11\), all R057 configurations): equal/equal types: 17 520
configurations, 0 rows; one pair of equal type: at most 1 row; both of
different types: at most 2 rows.

**Class counts for a disjoint pair** (`r417.py`, \(p=11\), \(\pi_0\) disjoint; classes of
section 53): SS/SS with \(\pi_1\) disjoint 1680 (0 rows) + 240 (1 row), with \(\pi_1\)
sharing 2160 + 480 (1 row); SS/self-cancelling 120 (0 rows); class 2: 120 (0); class 3
without \(P=P'\): 120 (0); \(P=P'\): 1680 + 240 (1 row); class 4: 240 (0); no
self-cancelling/self-cancelling pairs. Remaining to prove for R057 in general: the
cases with a disjoint pair of different types (Lemma Z covers equal types).

## 55. Parity certificates for mixed configurations (round 401)

**Lemma M (proved).** In the setting of R057 let \(\pi_E=(e_1,e_2)\) be a pair of equal
type and \(\pi_D=(d_1,d_2)\) a pair of different types, \(L_D=\ell(d_1)\cup\ell(d_2)\). The
\(yzw\)-classes split into \(\pi_E\)-components (\(\{v,v+\delta\}\) for \(v\in\ell(e_1)\) when
\(\ell(e_1)\neq\ell(e_2)\), whole lines when they coincide, singletons elsewhere). A row
whose \(\pi_E\)-component does not meet \(L_D\) is not covered.
*Proof.* Let \(f\) be the indicator of the union \(S\) of all \(\pi_E\)-components disjoint from
\(L_D\). A \(\pi_E\)-edge joins two \(yzw\)-classes of one component or two non-\(yzw\) classes;
a \(\pi_D\)-edge joins a \(yzw\)-class on \(L_D\) to a non-\(yzw\) class, or two non-\(yzw\) classes
(section 41); grounded \(yzw\)-classes come only from \(\pi_D\) and lie on \(L_D\) (\(G_1\in\ell(d_2)\),
\(G_2\in\ell(d_1)\), or \(K=\ell(d_1)\cap\ell(d_2)\)); grounded classes of \(\pi_E\) have a repeated
group. So \(f\) vanishes on every generator and equals 1 on the row.

Hence in a mixed configuration the covered rows lie on \(L_D\) or on
\(\ell(e_1)\cup\ell(e_2)\) with a \(\pi_E\)-partner on \(L_D\): at most four candidates. Data
(`r418.py`): at most 1. The same certificate with \(\pi_E\) empty gives, for two pairs
of different types, only the support bound (rows on the four lines). Closing R057
needs the leaf-level analysis (which leaves are grounded or joined by the other
pair), not done.

## 56. Remaining R057 configurations: only grounded rows (round 402)

**Lemma E (proved).** If \(a,b\) are disjoint of equal type \(A\) and
\(\operatorname{Tr}(PP')=0\), then \(c,d\) also have type \(A\).
*Proof.* By section 53 every valid partner falls in classes 1 to 4. In class 1 a
monomial with \(\mathrm{SS}\) takes one variable of \(a\) and one of \(b\), in different groups,
hence has type \(A\); a self-cancelling \(m\) has \([ma]=[mb]\), and if type\((m)\ne A\) the
group of \(m\) outside \(A\) holds a single variable, forcing the translation to be trivial
and \(a=b\). In classes 2 to 4 an equality of quartic classes \([c\,\cdot]=[d\,\cdot]\) with the
same partner type \(A\) forces type\((c)=\)type\((d)\). With Lemma Z: no row.
[Auditor, 2026-12-04, run 26: for classes 2 to 4 this shows type\((c)=\)type\((d)\), not yet that the type is \(A\);
equality is all that Lemma Z needs. The stated lemma is true; the missing lines are in the Auditor revision
for sections 53 to 60 at the end.]

**Data** (`r419.py`, \(p=11\), \(\lambda=3\); configurations with a disjoint pair, excluding
\(P=P'\) and equal/equal): all are of type different/different (no mixed ones, as
Lemma E and its analogue predict); at most one row; and **every covered row is
itself a grounded class** (a \(yzw\)-class \([tm']\), \(t\in m\)), never reached through a
longer path. Since the grounded \(yzw\)-classes of a disjoint pair of different types
lie on one line (section 50) and a sharing pair grounds one class, this would give
at most \(1+1=2\) rows. To prove: in these configurations a row that is not itself
grounded is not covered (leaf analysis).

## 57. Remaining configurations: grounded classes are isolated (round 403)

**Data** (`r420.py`, \(p=11\), \(\lambda=3\), all 6 600 remaining configurations: a
disjoint pair, both pairs of different types, \(P\neq P'\)): there are exactly four
grounded classes and **their components contain no other class** (r420 counts
the classes reachable from the grounded ones that are not grounded: 0 in every
configuration). Correction (round 404, r421.py): grounded classes are not always
isolated; 10 560 genuine edges occur at them, but each joins two grounded classes.

**Consequence.** If this "isolation lemma" holds for all primes, the covered rows
in these configurations are exactly the grounded classes that are rows. The
grounded \(yzw\)-classes of a disjoint pair of different types lie on one line
(section 50, at most one row), and a sharing pair grounds one class, so at most 2
rows; with R058, Lemma Z, Lemma E and C2 for \(P=P'\) this would prove R057 for all
primes.

**Isolation lemma (corrected statement: every edge at a grounded class ends at a
grounded class), what remains.** For a grounded class \(G=[tm']\) (\(t\in m\), \((m,m')\) a
pair) an edge at \(G\) needs one of its three pairs \((t,m'_1)\), \((t,m'_2)\), \(m'\) to be a
translate of one of \(a,b,c,d\) with a non-grounding third variable. The pair \(m'\)
with third variable \(t\) is the grounding itself; every other coincidence has to be
excluded by the partner classes of section 53 (group-by-group comparison as in
R058). Not yet written.

## 58. Correction to section 57 (round 404)

Section 57 said that each grounded class is an isolated vertex. That was a
misreading of `r420.py`, which counts the non-grounded classes reachable from the
grounded ones (0 everywhere); it does not exclude edges between grounded classes.
`r421.py` (\(p=11\), \(\lambda=3\)) finds 10 560 genuine edges at grounded classes in the
remaining configurations, all between two grounded classes. The consequence
drawn in section 57 is unchanged, since it only needs that the components of the
grounded classes contain no non-grounded class: then the covered rows are the
grounded rows, at most 2. The lemma to prove is: **every edge at a grounded class
ends at a grounded class** (in configurations with a disjoint pair of different
types and \(P\ne P'\)). Not yet proved.

## 59. The remaining R057 configurations are all-sharing (round 405)

**Reduction (proved).** Let \(a,b\) be disjoint of different types, \(P\ne P'\), and let
\(c,d\) be of different types. In partner classes 2, 3, 4 of section 53 an equality
\([c\,\cdot]=[d\,\cdot]\) of quartic classes with a common partner (\(a\) or \(b\)) forces
type\((c)=\)type\((d)\) (the profiles must agree), and a self-cancelling \(m\)
(\([ma]=[mb]\)) needs a translation carrying \(a\) to \(b\) while fixing \(m\), impossible
for disjoint \(a,b\) of different types unless the translation is trivial. So only
class 1 with SS/SS remains: every monomial of \(P\) shares a variable with every
monomial of \(P'\).
[Auditor, 2026-12-04, run 26: two steps of this paragraph do not follow as written. (i) Class 3 and the
crossed matching of class 4 have no common partner (\([cb]=[da]\) compares a quartic containing \(b\) with one
containing \(a\)), so the profile argument does not give type\((c)=\)type\((d)\) there. (ii) \([ma]=[mb]\) does not
require the translation to fix \(m\) or to carry \(a\) to \(b\); the correct reason is that \(ma\) and \(mb\) have
different profiles. The conclusion is correct: it follows from Step 1 of section 60 (which does not assume
that \(c,d\) have different types) as completed in the Auditor revision for sections 53 to 60.]

**Data** (`r422.py`, \(p=11\), \(\lambda=3\)): the remaining configurations are exactly

- (A) \(c,d\) disjoint (a perfect matching between \(a\) and \(b\), \(P+P'\) a product of two
  binomials), with the shared group of the types of \(c,d\) equal to that of \(a,b\):
  1 320 configurations, at most 1 row;
- (B) \(c,d\) share a variable of \(a\) or of \(b\), e.g. \(P=a_1(b_1+b_2)\), \(P'=a_1a_2+b_1b_2\),
  shared groups different: 5 280 configurations, at most 1 row.

So R057 for all primes reduces to: in (A) and (B) at most 2 rows (observed 1).
These are two explicit families with three free parameters after translation.

## 60. Proof of R057 for all primes (round 406, R059)

Generators: for every variable \(t\), \(E'_t\) (class vector of \(\operatorname{Tr}(tP')\)) and \(E_t\)
(of \(\operatorname{Tr}(tP)\)); a row is covered iff its unit vector is a sum of generators.
**Profile separation.** If \(P,P'\) together use all three groups and every
non-\(yzw\) class occurring in the \(E_t\), \(E'_t\) with \(t\) in group \(G\) has a profile that
occurs for no other group, then in any representation of a row the non-\(yzw\) parts
cancel group by group; a generator containing a non-\(yzw\) class that occurs in no
other generator of its group can be dropped (peeling).

**Step 1: partners of a disjoint pair of different types.** Let \(a=(a_s,a_\alpha)\),
\(b=(b_s,b_\beta)\) be disjoint, groups \(S,A,B\) distinct. In the classes of section 53:
class 2 (\([cb]=[db]\), \(c\ne d\)) needs a nontrivial translation, hence the quartic
profile \((2,2,0)\), so \(c=(a_s,c_\beta)\), \(d=(a_s,d_\beta)\), and the \(S\)-pair \(\{a_s,b_s\}\)
forces the translation to be trivial: impossible. Class 3 (\([cb]=[da]\)): a trivial
translation gives \(d=b\), \(c=a\), i.e. \(P=P'\) (section 50, at most one row);
otherwise \(c\cup b\) and \(d\cup a\) have profiles \(S^2B^2\) and \(S^2A^2\): impossible. Class 4:
either matching of the four quartics forces type\((a)=\)type\((b)\) or \(c=d\) or
\(d=a\): impossible. Self-cancelling partners: impossible (section 59). So
\(c,d\in\{(a_s,b_\beta),(a_\alpha,b_s),(a_\alpha,b_\beta)\}\), giving family (A)
\(\{(a_s,b_\beta),(a_\alpha,b_s)\}\) and family (B) (two monomials sharing \(a_\alpha\) or \(b_\beta\)).
[Auditor, 2026-12-04, run 26: in class 3 the sentence "otherwise \(c\cup b\) and \(d\cup a\) have profiles
\(S^2B^2\) and \(S^2A^2\)" omits a case. Without a common partner a nontrivial translation does not force the
profile \((2,2,0)\): for \(c\) of type \(SA\) and \(d\) of type \(SB\) both quartics have profile \(S^2AB\) and the
single \(A\)- and \(B\)-variables are not common to them. This case is also impossible; the argument is in
the Auditor revision for sections 53 to 60 at the end (second AI audit: gap repaired).]

**Step 2: family (A).** Write \(u=a_s\), \(u'=b_s\), \(\alpha=a_\alpha\), \(\beta=b_\beta\):
\(P'=u\alpha+u'\beta\), \(P=u\beta+u'\alpha\), \(u=g^{f_0}u'\), \(f_0\ne0\). For \(t\in B\) the
non-\(yzw\) classes are \(N'(t)=[tu'\beta]\), \(N(t)=[tu\beta]\) (profile \(B^2S\), zero for \(t=\beta\)),
pairwise distinct except \(N(g^{f_0}\beta)=N'(g^{-f_0}\beta)\); so the usable \(B\)-combinations
have \(yzw\)-parts in the span of \(g_1=[\beta u\alpha]\), \(g_2=[\beta u'\alpha]\) and one vector \(h\) of
weight 2 on \(\ell(u\alpha)\cup\ell(u'\alpha)\) whose points differ from \(g_1,g_2\) (a single
\(A\)-variable forces the translation to be trivial). Symmetrically for \(t\in A\):
\(g_1,g_2\) again (\([\alpha u\beta]=g_1\), \([\alpha u'\beta]=g_2\)) and a weight-2 vector \(h'\) on the \(SB\)-
lines avoiding \(g_1,g_2\); \(S\)-generators have no \(yzw\)-part. A unit vector in
\(\langle g_1,g_2,h,h'\rangle\) is \(g_1\) or \(g_2\) (parities: \(h+h'\) has even weight and avoids
\(g_i\)). Both contain \(\alpha\beta\), so they lie on \(\ell(\alpha\beta)\): **at most one row**.

**Step 3: family (B).** Groups \(X\ni a_1\), and \(Y,Z\); \(a=(a_1,a_2)\), \(a_2\in Y\),
\(b=(b_Y,b_Z)\), \(c=(a_1,b_Y)\), \(d=(a_1,b_Z)\). Peeling group by group (each listed class
has a single variable in some group, so equal classes force a trivial translation):
\(X\): the \(X^2Z\) classes \([ta_1b_Z]\) are private, then the \(X^2Y\) classes \([ta_1a_2]\); only
\(E'_{a_1}=K=[a_1b_Yb_Z]\) survives. \(Y\): the \(Y^2Z\) classes \([tb_Yb_Z]\) are private; among the
\(Y^2X\) classes only \([a_2a_1b_Y]\) occurs twice (in \(E_{a_2}\) and \(E'_{b_Y}\)), so the survivors
give \(K\) and \(Q=[a_2a_1b_Z]\). \(Z\): the \(Z^2Y\) and \(Z^2X\) classes are private except at
\(t=b_Z\): \(Q\) and \(K\). So the \(yzw\)-span is \(\langle K,Q\rangle\); both contain \(a_1b_Z=d\), so they lie on
\(\ell(d)\): **at most one row**. (Sharing \(b_\beta\) instead: exchange \(a,b\).)

**Theorem (R059 = R057 for all primes).** For \(\lambda\notin\{0,1\}\) and every prime \(p\ge5\),
one orbit product with \(P'\) and \(P\) each a sum of two cross monomials,
\(\operatorname{Tr}(PP')=0\), covers at most 2 rows.
*Proof.* Both pairs sharing: R058. A disjoint pair of equal type: Lemma E and Lemma
Z, no row. A disjoint pair of different types: Step 1, then \(P=P'\) (section 50),
family (A) or family (B): at most one row. (The roles of \(P\) and \(P'\) are
symmetric.)

Consistent with all computations: maximum 2 only in R058 configurations, 1 in
families (A), (B) and \(P=P'\) (r405, r417, r422).

## 61. Audit of R059 families; manuscript Theorem 8 (round 407)

`r423.py` computes, for random configurations of families (A) and (B), the
\(yzw\)-part of the span (reduced echelon form with non-\(yzw\) classes as leading
coordinates; vectors with leading coordinate in the \(yzw\) block span exactly the
combinations whose non-\(yzw\) part vanishes). Family (A): the span has rank \(\le4\) and
its only \(yzw\) unit vectors are \(g_1,g_2\) (279/279 at \(p=11\), \(\lambda=3\); 280/280 at \(p=13\),
\(\lambda=2\)). Family (B): the span equals \(\langle K,Q\rangle\) (252/252, 256/256). No failure.

Manuscript: the proposition of round 399 is replaced by Theorem 8 (R059) with a
condensed proof of all cases; Section 6 cites it. 6 pages, checked, sent.

## 62. Monomial P' and P of the type of P': at most two rows, any size (round 408, R060)

**Theorem (R060).** Let \(P'=m_0\) be a cross monomial of type \(UV\) and \(P\) any sum of
cross monomials of type \(UV\) with \(\operatorname{Tr}(Pm_0)=0\). Then at most 2 rows are
covered: \(d(m_0)\) and, only if all monomials of \(P\) not on \(\ell(m_0)\) lie on a single
line \(L^*\), the point \(d(L^*)\). (Any \(\lambda\notin\{0,1\}\), any odd prime \(p\).)

*Proof.* Let \(W\) be the third group. For \(t\in U\) or \(t\in V\) every class \([tm]\)
(\(m\in P\) or \(m=m_0\)) has a repeated group, so these generators have no \(yzw\)-part; the
non-\(yzw\) classes of profiles \(U^2V\), \(V^2U\) occur only for \(t\in U\cup V\) and in grounds,
and never for \(t\in W\). Hence in a representation of a row the generators with
\(t\in W\) must have zero non-\(yzw\) part on their own, which they do (for \(t\in W\) all
\([tm]\) are \(yzw\)), and the row equals \(\sum_{t\in T}E_t\) plus grounded points of
\(\ell(m_0)\), \(T\subseteq W\). Group the monomials of \(P\) by their (parallel) lines; on a line
\(L\) parametrize the points so that \(E_t\) restricted to \(L\) is the shift by \(t\) of
\(\sigma_L=\sum_{m\in P,\ \ell(m)=L}x^{\delta_m}\in\mathbb F_2[x]/(x^p-1)\) (distinct monomials give distinct
exponents, so \(\sigma_L\ne0\)). The row condition reads \(\mathbf1_T\sigma_L=0\) for every
\(L\neq\ell(m_0)\) except the line \(L^*\) of the row, and \(\mathbf1_T\sigma_{L^*}=x^k\). The last
equation makes \(\sigma_{L^*}\) a unit and \(\mathbf1_T=x^k\sigma_{L^*}^{-1}\); then \(\sigma_L\sigma_{L^*}^{-1}=0\)
forces \(\sigma_L=0\), a contradiction, unless \(L^*\) is the only line besides \(\ell(m_0)\). A
line meets the diagonal once.

Check (`r424.py`, \(p=11\), all \(P\) of 1 to 4 monomials of the type of \(m_0\) sharing a
variable with \(m_0\)): \(|P|=1\): 2 rows; \(|P|=2,3,4\): always 1 row (two monomials
sharing \(u_0\) or \(v_0\) lie on different lines, or on one line with \(\sigma=1+x^c\), not a
unit).

So for a monomial \(P'\), extra monomials of the same type never help; the
general case (several types in \(P\)) mixes three such systems through the grounds
on \(\ell(m_0)\) and is open.

## 63. Monomial P', arbitrary P: reduction and first cases (round 409, R061)

\(P'=m_0=(u_0,v_0)\) of type \(UV\), \(W\) the third group, \(P\) arbitrary with
\(\operatorname{Tr}(Pm_0)=0\).

**Reduction lemma (proved).** (i) A monomial \(m\) of \(P\) of type \(\ne UV\) sharing no
variable with \(m_0\) is impossible: \([mm_0]\) has a group with a single variable, so it
equals \([m'm_0]\) only for \(m'=m\), and the classes cannot cancel. (ii) Non-sharing
monomials of type \(UV\) come in pairs \(g^{\pm f}m_0\) (a nontrivial equality
\([mm_0]=[m'm_0]\) forces \(m=g^fm_0\), \(m'=g^{-f}m_0\)). (iii) A translate \(g^fm_0\) contributes only
grounded classes (\([t\,g^fm_0]=[g^{-f}t\,m_0]\)), so it can be deleted. Hence WLOG every
monomial of \(P\) shares a variable with \(m_0\): \(P=A+B+\Gamma+\Delta\) with kinds \(\alpha=(u_0,v)\),
\(\beta=(u,v_0)\), \(\gamma=(u_0,w)\), \(\delta=(v_0,w)\) as in R056, now of any size. Write \(\Gamma_W\), \(\Delta_W\) for
the sets of \(W\)-indices occurring.

**Group \(W\) (proved).** For \(t\in W\) the non-\(yzw\) classes are \(\{u_0,t,w\}\) (\(w\in\Gamma_W\)) and
\(\{v_0,t,w\}\) (\(w\in\Delta_W\)); \(\{u_0,w_1,w_2\}\) occurs in \(E_{w_2}\) iff \(w_1\in\Gamma_W\) and in \(E_{w_1}\) iff
\(w_2\in\Gamma_W\), and nowhere else (a single \(U\)-variable forces a trivial translation; no
grounds have profile \(W^2U\)). A combination \(\sum_{t\in T}E_t\), \(T\subseteq W\), kills these classes
iff \(T(w_2)\Gamma_W(w_1)=T(w_1)\Gamma_W(w_2)\) for all \(w_1\ne w_2\), i.e. \(T\in\{\emptyset,\Gamma_W\}\) when \(\Gamma_W\ne\emptyset\);
likewise \(T\in\{\emptyset,\Delta_W\}\) when \(\Delta_W\neq\emptyset\).

**Groups \(U\), \(V\) (proved).** If \(\Gamma\ne\emptyset\), every \(E_t\) with \(t\in U\setminus\{u_0\}\) contains the
private classes \(\{t,u_0,w\}\) (\(w\in\Gamma_W\), pairwise distinct) and is dropped, and \(E_{u_0}\) is
grounded: the \(U\)-group contributes nothing. Symmetrically \(\Delta\neq\emptyset\) kills the
\(V\)-group.
[Auditor, 2026-12-04, run 26: this paragraph is false as stated when \(\Gamma_W=W\) (resp. \(\Delta_W=W\)), and its
reason is wrong whenever \(|\Gamma_W|\ge2\): the classes \(\{t,u_0,w\}\) are not private, since
\([g^{-f}u_0,u_0,w]=[g^fu_0,u_0,g^fw]\). Counterexample: \(P=u_0\sum_{w\in W}w+v_0w_1\); then \(E_{gu_0}+E_{g^{-1}u_0}
=[gu_0,v_0,w_1]+[g^{-1}u_0,v_0,w_1]\) has no non-\(yzw\) class and is not grounded. Correct statement: the
\(U\)-group contributes nothing if \(\emptyset\ne\Gamma_W\ne W\); if \(\Gamma_W=W\) its usable combinations are the
\(\sum_{t\in T}E_t\) with \(T\setminus\{u_0\}\) symmetric about \(u_0\). Proof and consequences: Auditor revision for
sections 62 to 66 at the end.]

**Theorem (R061).** (a) If \(\Gamma\neq\emptyset\) and \(\Delta\ne\emptyset\), at most 2 rows are covered.
(b) If \(P\) consists of monomials of one type \(\neq UV\) (necessarily all \(\gamma\) or all \(\delta\)),
at most 2 rows, and only 1 when \(|P|\ge2\).
*Proof.* (a) Only the \(W\)-group survives, with \(T\in\{\emptyset,\Gamma_W\}\cap\{\emptyset,\Delta_W\}\): the
\(yzw\)-span is spanned by one vector plus the grounded line \(\ell(m_0)\), so at most one
row besides \(d(m_0)\). [Auditor, 2026-12-04, run 26: "only the \(W\)-group survives" fails when \(\Gamma_W=W\) or
\(\Delta_W=W\); in these cases only \(d(m_0)\) is covered, so (a) holds. See the Auditor revision for sections 62
to 66 at the end (second AI audit: gap repaired).] (b) \(P=u_0\wedge\sum_{w\in S}w\) (all \(\gamma\)): only \(t\in V\) gives \(yzw\)-classes,
\(E_t=\sum_{w\in S}[tu_0w]\), one point on each line \(\ell(u_0w)\) (distinct lines), and the
grounded point of each such line is \([v_0u_0w]\), i.e. \(t=v_0\). A row on \(\ell(u_0w_1)\) needs
\(T\) with \(T\in\{\emptyset,\{v_0\}\}\) on every other line and \(T\in\{\{d\},\{d,v_0\}\}\), \(d\ne v_0\), on
\(\ell(u_0w_1)\): impossible if \(|S|\ge2\); if \(|S|=1\) every point of the line is covered.

Open: \(\Gamma\neq\emptyset=\Delta\) (and symmetric) with \(A\cup B\ne\emptyset\), and \(\Gamma=\Delta=\emptyset\) (R060 when only
type \(UV\)); there the \(V\)-group (resp. \(U\)-group) mixes \(V^2U\) classes with grounds.

## 64. Monomial P': at most three rows for every P (round 410, R062)

Remaining case of section 63: \(\Gamma\ne\emptyset\), \(\Delta=\emptyset\) (the case \(\Delta\ne\emptyset=\Gamma\) is symmetric).
By section 63 the \(U\)-group contributes nothing and the \(W\)-group contributes the
single vector \(Y_W=\sum_{t\in\Gamma_W}E_t\) (or nothing). The \(V\)-group generators \(E_t\), \(t\in V\),
have \(yzw\)-part \(\sum_{w\in\Gamma_W}[tu_0w]\): one point on each \(\gamma\)-line \(\ell(u_0w)\), at the
position \(t\) of that line; these lines are parallel and pairwise disjoint, and the
grounded point of each is at position \(v_0\). Also \(E_{v_0}\equiv0\) modulo grounded classes
(its \(\alpha\)-terms are \([v_\alpha m_0]\), its \(\beta\)-terms vanish, its \(\gamma\)-terms lie on \(\ell(m_0)\)).

A covered row is \(e_r=\varepsilon Y_W+\sum_{t\in T}E_t+(\text{grounded classes})\), \(T\subseteq V\).

*\(|\Gamma_W|\ge2\).* For a row not on the \(\gamma\)-line \(\ell_2=\ell(u_0w_2)\), the part on \(\ell_2\) must
vanish: \(T\) equals the set of positions of \(\varepsilon Y_W\) on \(\ell_2\), up to adding \(v_0\). Since
\(E_{v_0}\equiv0\), every such representation is \(\varepsilon Z_2\) modulo grounded classes, for one
fixed vector \(Z_2\); so at most one row off \(\ell_2\cup\ell(m_0)\). The line \(\ell_2\) carries at
most one row. With \(d(m_0)\): **at most 3 rows**.

*\(|\Gamma_W|=1\).* The \(V\)-group's \(yzw\)-classes all lie on the one \(\gamma\)-line \(\ell_1\), so off
\(\ell_1\cup\ell(m_0)\) a covered row equals \(\varepsilon Y_W\) there: at most one; \(\ell_1\) carries at most
one; with \(d(m_0)\): **at most 3**.

**Theorem (R062).** For \(\lambda\notin\{0,1\}\) and every odd prime \(p\), one orbit product
whose pure part \(P'\) is a single cross monomial covers at most 3 rows, whatever
\(P\) is (subject to \(\operatorname{Tr}(PP')=0\)). This is the three-rows conjecture for \(k=1\)
with a monomial \(P'\); the bound is attained for \(\lambda\in\{2,1/2,-1\}\) (R054).
*Proof.* Section 63 (reduction; \(\Gamma,\Delta\ne\emptyset\): at most 2; one type: at most 2),
R060 (\(\Gamma=\Delta=\emptyset\): at most 2) and the two cases above.

Consistency: all computations of sections 40, 46, 47 (\(|P|\le6\), several \(p\), \(\lambda\)) are
within the bound; for \(\lambda=3\) they never exceed 2, which the present argument
does not yet prove for general \(P\).

## 65. Audit of R062; manuscript Theorem 9 (round 411)

`r425.py`: random valid \(P\) for \(P'=m_0\) (random monomials sharing a variable with
\(m_0\), of all four kinds, up to 12 or 15 monomials, plus with probability 1/2 a pair
\(g^{\pm f}m_0\)), full linear algebra (`r425_results.txt`):

| \(p\), \(\lambda\) | max \(|P|\) | trials | rows histogram |
|---|---|---|---|
| 11, 3 | 12 | 4000 | 1: 3667, 2: 333 |
| 11, 2 | 12 | 4000 | 1: 3657, 2: 340, 3: 3 |
| 13, 4 | 15 | 3000 | 1: 2823, 2: 177 |
| 13, 2 | 6 | 6000 | 1: 5002, 2: 990, 3: 8 |
| 11, 6 (\(=1/2\)) | 4 | 6000 | 1: 4511, 2: 1477, 3: 12 |

Never above 3; 3 only at harmonic \(\lambda\); never above 2 for \(\lambda=3,4\).

Manuscript: Theorem 9 (R060 and R062 with proof) added to Section 5, Section 6
updated; 7 pages, checked, sent.

## 66. Toward two rows for non-harmonic lambda (round 412)

**Lemma (proved).** In the case \(\Gamma\ne\emptyset=\Delta\) of R062 with \(|\Gamma_W|\ge3\), at most 2 rows.
*Proof.* For each \(\gamma\)-line \(\ell_j\), every row off \(\ell_j\cup\ell(m_0)\) is congruent to one
fixed vector \(Z_j\) modulo grounded classes (section 64). Two rows \(r\ne r'\) besides
\(d(m_0)\) each lie on at most one \(\gamma\)-line; with three lines some \(\ell_j\) avoids both,
so \(e_r\equiv Z_j\equiv e_{r'}\), and \(e_r+e_{r'}\) would be a sum of grounded classes, which
forces \(r,r'\in\ell(m_0)\). Contradiction.

So the sharpening to 2 rows for non-harmonic \(\lambda\) reduces to \(|\Gamma_W|\in\{1,2\}\) (and
symmetrically \(|\Delta_W|\)).

**Data** (`r426.py`, \(p=11\), \(\lambda=2\), all \(P\) of 2 or 3 sharing monomials): the
three-row products are exactly those containing an R054 three-row pair: kinds
\(\beta\gamma\) (20), \(\alpha\delta\) (20), \(\alpha\beta\gamma\) (20), \(\alpha\beta\delta\) (20), always with a single \(\gamma\) or \(\delta\);
e.g. \(P'=y_0z_0\), \(P=y_0w_1+y_1z_0\) (rows 0, 1, 10). This is the heredity pattern of
R056 and suggests that for \(|\Gamma_W|=1\) the third row comes only from the pair
\(\gamma+\beta\) of R054 case (ii) (harmonic \(\lambda\)), and that \(|\Gamma_W|=2\) gives at most 2.

## 67. Monomial P': at most two rows unless lambda is harmonic (round 413, R063)

Case \(\Gamma\neq\emptyset=\Delta\) of R062 (the others give at most 2 already; \(|\Gamma_W|\ge3\): section 66).
Notation of section 64: \(\gamma\)-lines \(\ell_j=\ell(u_0w_j)\), the point of \(\ell_j\) at position \(t\) is
\([tu_0w_j]\); \(Y_W=\sum_{t\in\Gamma_W}E_t\); \(S_j\) = positions of \(Y_W\) on \(\ell_j\); \(O\) = points of \(Y_W\)
on no \(\gamma\)-line; \(Z_j\equiv Y_W+\sum_{t\in S_j}E_t\) (the unique nonzero class of representations
clearing \(\ell_j\), modulo grounded classes and \(E_{v_0}\equiv0\)).

**\(|\Gamma_W|=2\).** A row off \(\ell_1\cup\ell_2\cup\ell(m_0)\) is \(\equiv Z_1\) and \(\equiv Z_2\); a row on \(\ell_1\) is \(\equiv Z_2\),
on \(\ell_2\) is \(\equiv Z_1\). If an off row exists, no row on \(\ell_1\) or \(\ell_2\) can coexist with it.
Rows \(r_1\in\ell_1\), \(r_2\in\ell_2\) together need \(O=\emptyset\) and \(S_1\triangle S_2=\{x\}\) up to \(v_0\), whence
\(r_1=[xu_0w_1]\), \(r_2=[xu_0w_2]\); both contain \((u_0,x)\), so they lie on one line of type
\(UV\), which meets the diagonal once. Hence **at most 2 rows, for every \(\lambda\)**.

**\(|\Gamma_W|=1\)**, \(\Gamma=\{(u_0,w_1)\}\). \(Y_W=E_{w_1}\) has the points \([w_1u_0v_\alpha]\) on \(\ell_1\) and the points
\([w_1u_\beta v_0]\) off \(\ell_1\) (they lie on \(\ell_1\) only for a trivial translation). A third row
needs a row off \(\ell_1\), hence \(\varepsilon=1\) and \(|B|=1\), \(B=\{(u_1,v_0)\}\), \(u_1=g^eu_0\), \(e\neq0\), and the
row \(G=[w_1u_1v_0]\); it also needs a row on \(\ell_1\). Clearing \(\ell_1\) for \(G\) uses \(T=A_V\)
(positions \(v_\alpha\)); its \(V^2U\) part: the \(\alpha\)-terms \(\{t,u_0,v_\alpha\}\), \(t,v_\alpha\in A_V\), cancel in pairs,
and the \(\beta\)-terms \(\{t,u_1,v_0\}\) are pairwise distinct and grounded only for \(t=g^ev_0\);
so \(A_V\subseteq\{g^ev_0\}\). A row on \(\ell_1\) at position \(d\) (with \(\varepsilon=0\), since \(\varepsilon=1\) would
leave \(G\)) uses \(T=\{d\}\): its \(\beta\)-term \(\{d,u_1,v_0\}\) is grounded iff \(d=g^ev_0\), and
otherwise cancels neither the \(\alpha\)-term (that would need \(3e=0\)) nor anything
else. So the three rows are \(d(m_0)\), \(G=[w_1u_1v_0]\) and \([(g^ev_0)\,u_0w_1]\): exactly the
configuration of R054 case (ii) for the pair \((u_0,w_1)+(u_1,v_0)\), which requires
\(\lambda\in\{2,1/2,-1\}\).

**Theorem (R063).** For every odd prime \(p\ge5\) and \(\lambda\notin\{0,1,2,1/2,-1\}\), one orbit
product with \(P'\) a single cross monomial covers at most 2 rows, for every valid
\(P\). In particular for \(\lambda=3\), \(p\ge7\). (For harmonic \(\lambda\): at most 3, R062.)

Consistent with every computation (sections 40, 46, 65: never above 2 for \(\lambda=3,4\)).

## 68. Targeted audit of R063; manuscript (round 414)

`r427.py`: \(P'=m_0\), \(P\) = one or two monomials \((u_0,w)\) plus random sets of 0 to 4
monomials \((u_0,v)\) and 0 to 4 monomials \((u,v_0)\) (the case of sections 64, 67), full
linear algebra (`r427_results.txt`): \(\lambda=3,4\) at \(p=11\) and \(\lambda=5\) at \(p=13\): never more
than 2 rows; \(\lambda=2\) at \(p=11,13\): 3 rows in 5 of 7000 trials, all with \(|\Gamma|=1\) and
exactly one monomial \((u,v_0)\), as the proof predicts; \(|\Gamma|=2\): always 1 row in these
samples. (\(\lambda=10\equiv-1\) at \(p=11\) gave no 3 in this sample; the harmonic third row for
\(\lambda=-1\) needs particular group assignments.)

Manuscript: Theorem 9 now states and proves the bound 2 for non-harmonic \(\lambda\);
Section 6 updated; 7 pages, checked, sent.

## 69. Binomial P' with larger P: data (round 415)

Since \(P\) and \(P'\) play symmetric roles, R062/R063 also settle \(|P|=1\) with any \(P'\).
The open single-product cases are \(|P'|,|P|\ge2\) beyond R059 (\(|P'|=|P|=2\)).

- `r410.py` (both sides free, \(|P'|\le2\), \(|P|\le6\), 520 s, \(p=11\)): \(\lambda=3\) best 2, \(\lambda=2\) best 3
  (the optimum drifts to a monomial \(P'\)).
- `r428.py` (\(P'\) a fixed random binomial, restarted often; \(P\) climbs, \(|P|\le6\), 520 s,
  \(p=11\)): \(\lambda=3\) best 2 (e.g. \(P'=y_0z_7+y_3w_7\), \(P=y_3z_7\)), \(\lambda=2\) best 3, reached with a
  single-monomial \(P\) (the R054 configuration with the roles exchanged). Calibrated at
  \(p=7\) (\(\lambda=3\): 2).

No product with \(|P'|=2\) and \(|P|\ge2\) exceeding 2 rows was found.
[Auditor, run 291: read this modulo \(P\mapsto P+P'\); for harmonic \(\lambda\) the valid \(P=m+P'\), \(|P|=3\), covers 3 rows. See the Auditor note of run 291 at the end of the file.]
Next proof
target: \(|P'|=2\), arbitrary \(P\), by combining the R059 analysis of the binomial
(sharing: one grounded class; disjoint: the partner restrictions of section 53)
with the profile-separated peeling of R062.

## 70. Sharing binomial P' with |P| = 3: exhaustive data (round 416)

`r429.py`, \(p=7\), \(P'=s(x+y)\) (\(a=(s,x)\), \(b=(s,y)\)), \(P\) = all sets of \(k\) monomials each
sharing a variable with \(a\) or \(b\), valid (empty XOR of quartic classes):

| \(k\) | \(\lambda=3\) | \(\lambda=2\) |
|---|---|---|
| 2 | max 2 (72 configurations) | max 2 (72) |
| 3 | **max 1** | max 2 (48) |

Adding a third monomial to \(P\) lowers the maximum for \(\lambda=3\) (as for monomial
\(P'\), section 46). Proof plan for \(|P'|=2\), arbitrary \(P\): (1) classify valid \(P\) by
signatures against \(a,b\) (the analogue of the reduction of R061: non-sharing
monomials must cancel in pairs, and a quartic with a single-variable group only
cancels with itself); (2) group-by-group peeling as in R062, with the generators
\(E'_t=[ta]+[tb]\) entering the \(G^2H\) balance of their group. Not carried out yet.

## 71. Signature structure for a sharing binomial P' (round 417, data)

`r430.py` (\(p=7\), \(\lambda=3\), \(P'=a+b\), \(a=(s,x)\), \(b=(s,y)\), all valid \(P\) with \(|P|=2,3\) of arbitrary
monomials): for every monomial \(m\) of \(P\) that does not share a variable with both
\(a\) and \(b\):

- \(m\) always shares a variable with exactly one of \(a\), \(b\) (a monomial disjoint from
  both never occurs);
- if \(a,b\) have different types, a monomial sharing only with \(a\) has the type of \(a\),
  and one sharing only with \(b\) has the type of \(b\);
- if \(a,b\) have the same type, both the common type and the other types occur.

Counts (\(|P|=3\)): two types: 6552 + 6552; same type: 6048 + 5184 on each side
(`r430_results.txt`). These are the expected analogues of the reduction lemma of
R061 (part (i)); a proof along the same lines (a quartic class with a
single-variable group cancels only with itself) is the next step. No result is
claimed in this round.

## 72. Reduction for a sharing binomial P' of two types (round 418, partial)

\(a=(s,x)\), \(b=(s,y)\), \(s\in S\), \(x\in X\), \(y\in Y\), \(S,X,Y\) the three groups. Every signature
class contains \(s\). A quartic class with a group holding a single variable that is
the same variable in both quartics can only be matched by the trivial translation.

**(i) Monomials sharing only with \(a\) have type \(SX\) (proved).** Such \(m\) contains \(x\) (not
\(s\in b\)): \(m=(x,z)\). If \(z\in Y\), its only signature class \(\{x,z,s,y\}\) has single variables
\(s\) (group \(S\)) and \(x\) (group \(X\)); a class equal to it must have profile \(SXY^2\), hence
be a \(b\)-class \(m'\cup\{s,y\}\) with \(m'\) of type \(XY\), and the single \(S\)-variable forces the
trivial translation, so \(m'=m\): the class cannot cancel. Hence \(z\in S\). Symmetrically for
\(b\).

**(ii) Monomials disjoint from \(a\) and \(b\) (proved).** Type \(XY\): \([ma]=\{x',y',s,x\}\) has single
\(S\)- and \(Y\)-variables, so it cancels only with an identical set, which no other
signature class is. Type \(SX\), \(m=(s',x')\): \([mb]=\{s',x',s,y\}\) can only equal an
\(a\)-class \(\{s'',y'',s,x\}\) through \(g^f\) with \(g^fs=s'\), which gives \(m=g^fa\) and partner \(g^{-f}b\).
Symmetrically for type \(SY\). So a monomial disjoint from both is a translate \(g^fa\) or
\(g^fb\), and its classes cancel against translates of the other monomial; e.g.
\(P=g^fP'+g^{-f}P'\) is valid. Such whole translates are harmless:
\(\operatorname{Tr}(t\,g^fP')=\operatorname{Tr}(g^{-f}t\,P')\) is already a generator of \(P'\).

Open: show that the translates always come in whole copies \(g^fP'\) (so that they can
be deleted), then run the group-by-group peeling with the remaining monomials,
which by (i) are of types \(SX\) (sharing \(x\)), \(SY\) (sharing \(y\)), or share with both.
(Data, section 71: no disjoint monomials for \(|P|\le3\), consistent with (ii), since a
valid set of translates needs at least four monomials.)

## 73. Normal form of P for a sharing binomial P' of two types (round 419, R064)

Setting of section 72. Write \(A_f=[g^fa\cdot a]\) (profile \(S^2X^2\), \(A_f=A_{-f}\)), \(B_f=[g^fb\cdot b]\)
(\(S^2Y^2\)), \(C_f=[g^fa\cdot b]=[g^{-f}b\cdot a]=\{g^fs,g^fx,s,y\}\) (\(S^2XY\)).

**Translates come in whole copies (proved).** Single-variable groups give: \(A_f=A_h\)
iff \(h=\pm f\); \(C_f=C_h\) iff \(h=f\) (\(Y\) holds only \(y\)); and none of \(A_f,B_f,C_f\) equals a
signature class of a monomial sharing a variable with \(a\) or \(b\) (a monomial \((x,s')\)
has class \(\{x,s',s,y\}\), matched only trivially since \(y\) is single; \((y,s'')\) has class
\(\{y,s'',s,x\}\), which equals \(C_f\) only for \(f=0\)). So the translates must cancel among
themselves. With \(D_a=\{f:g^fa\in P\}\), \(D_b=\{f:g^fb\in P\}\): the \(A\)- and \(B\)-classes give
\(D_a=-D_a\), \(D_b=-D_b\); the \(C\)-classes give \(f\in D_a\iff -f\in D_b\). Hence \(D_a=D_b\), i.e. the
translates form whole copies \(g^fP'\), which contribute only generators of \(P'\)
(\(\operatorname{Tr}(t\,g^fP')=\operatorname{Tr}(g^{-f}t\,P')\)) and can be deleted.

**Pairing (proved).** A monomial \((x,s')\) (section 72 (i): type \(SX\), \(s'\ne s\)) has the
single class \(\{x,s',s,y\}\); it equals another such class only trivially, and equals
the class \(\{y,s'',s,x\}\) of a monomial \((y,s'')\) iff \(s''=s'\). So these monomials come in
pairs \((x,s'),(y,s')\), i.e. in copies \(s'(x+y)\) of \(P'\) with \(s\) replaced by \(s'\).

**Theorem (R064, normal form).** If \(P'=s(x+y)\) with \(s,x,y\) in three different groups
and \(\operatorname{Tr}(PP')=0\), then, up to deleting whole translates of \(P'\),
\[
P=\sigma\,(x+y)+s\,L+\varepsilon\,xy ,
\]
where \(\sigma\) is a sum of variables of the group of \(s\) other than \(s\), \(L\) a sum of
variables of the other two groups, and \(\varepsilon\in\{0,1\}\). (The monomials sharing with
both \(a\) and \(b\) are those containing \(s\), and \(xy\).)

Next: the row count for this normal form (group-by-group peeling; note \(P+P'\)
contains \((\sigma+s)(x+y)\)).

## 74. Rows for the R064 normal form: data and first lemma (round 420)

**Data** (`r431.py`; random normal forms \(\sigma(x+y)+sL+\varepsilon xy\), \(|\sigma|\le3\), \(|L|\le4\), with
whole translates of \(P'\) added at random): all 17 000 samples are valid (as R064
predicts), and the maximum is **2 rows** for every \(p,\lambda\) tested, harmonic included
(\(p=7\): \(\lambda=2,3\); \(p=11\): \(\lambda=2,3,6\); \(p=13\): \(\lambda=4\); `r431_results.txt`).

**Profiles.** Groups \(S\ni s\), \(X\ni x\), \(Y\ni y\). For \(t\in Y\) the non-\(yzw\) classes are \(Y^2S\) and
\(Y^2X\), for \(t\in X\): \(X^2S\), \(X^2Y\), for \(t\in S\): \(S^2X\), \(S^2Y\); they separate by group. The
\(yzw\)-classes of the \(Y\)-group lie on lines of type \(SX\), of the \(X\)-group on type \(SY\), of the
\(S\)-group on \(\ell(xy)\) (only from \(\varepsilon xy\)). The only grounded class of \(P'\) is \(K_0=[sxy]\).

**Lemma (\(\varepsilon=1\), proved).** If \(xy\in P\), the \(Y\)-group contributes at most one vector
modulo grounded classes (and likewise the \(X\)-group). *Proof.* For \(t\in Y\setminus\{y\}\),
\(E_t\) contains the class \(\{t,y,x\}\) of profile \(Y^2X\), which occurs in no other generator
(the single \(X\)-variable \(x\) forces a trivial translation), so \(E_t\) is dropped. The
remaining generators are \(E'_t\) (\(t\in Y\)), whose \(Y^2S\) class \(\{t,s,y\}\) is private unless it
is cancelled by \(E_y\), whose \(Y^2S\) classes are \(\{y,s,l\}\), \(l\in L\cap Y\). Hence the only
usable combination is \(E_y+\sum_{l\in L\cap Y}E'_l\), and \(E'_y=[ysx]=K_0\) is grounded.

Remaining: the \(S\)-group when \(\varepsilon=1\) (its \(yzw\)-classes lie on the single line
\(\ell(xy)\)), and the case \(\varepsilon=0\) (an R062-type analysis of the \(Y\)- and \(X\)-groups).

## 75. Normal form, case eps = 0, L = 0: support of the Y-group (round 421, partial)

\(P'=s(x+y)\), \(P=\sigma(x+y)\), \(\sigma=\sum_{c\in C}g^{c}s\) (\(C\) a set of nonzero shifts). Normalize every
\(Y^2S\) class \(\{u,v,g^cs\}\) by the translation \(g^{-c}\) to the pair \(\{g^{-c}u,g^{-c}v\}\) of
\(Y\)-indices (written additively, \(y\) at index \(y_0\), shifts measured in \(Y\)-steps). Then
\(E'_t\) carries the pair \(\{t,y_0\}\) and \(E_t\) the pairs \(\{t-c,\,y_0-c\}\), \(c\in C\).

**Lemma (proved).** In a combination \(\sum_{T'}E'_t+\sum_{T}E_t\) whose \(Y^2S\) part vanishes,
\(T\subseteq y_0+\bigcap_{c\in C}(c-C_0)\), \(C_0=C\cup\{0\}\); in particular \(|T|\le|C|+1\).
*Proof.* A pair \(\{t-c,y_0-c\}\) with \(t\ne y_0\) is matched only by \(E'_{y_0-c}\) (if \(t-c=y_0\)) or by
the pair of \(E_{t'}\), \(c'\neq c\), with \(y_0-c'=t-c\) and \(t'-c'=y_0-c\) (comparing the two
elements); otherwise it is private and \(t\notin T\).

So the \(Y\)-group's \(yzw\)-part is \(T'\) on \(\ell(sx)\) plus a copy of the small set \(T\) on each
of the \(|C|\) parallel lines \(\ell(g^cs\,x)\); the \(X\)-group is symmetric on \(SY\)-lines, and the
two parts can only interact at intersections of an \(SX\)-line with an \(SY\)-line. The
row count needs that interaction analysed; not finished. (Data, section 74: at most
2 rows.)

## 76. Map of the single-product theory (round 422)

One orbit product of the \(x\)-fixing shift, pure parts \(P'\), \(P\) (cross monomials),
\(\operatorname{Tr}(PP')=0\); "rows" = rows of \(Q_p^{(\lambda)}\) it can cover; harmonic \(=\lambda\in\{2,1/2,-1\}\).

| \(P'\) | \(P\) | bound | status |
|---|---|---|---|
| monomial | any | 3; 2 if non-harmonic | proved (R062, R063) |
| monomial | same type as \(P'\), any size | 2 | proved (R060) |
| any | monomial | 3; 2 if non-harmonic | proved (R062, R063 by symmetry) |
| two monomials | two monomials | 2 | proved (R059) |
| \(s(x+y)\), three groups | any | normal form \(\sigma(x+y)+sL+\varepsilon xy\) | proved (R064) |
| \(s(x+y)\), three groups | any | 2 (data, 17 000 samples) | open |
| \(s(x+y)\), \(x,y\) same group | any | (data r429: \(\le2\)) | open |
| disjoint binomial | any | (data) | open |
| general | general | 3 (conjecture, \(k=1\)) | open |

The \(k\)-product three-rows conjecture is open beyond the trivial range (rows \(\le\) pure
monomials). Partial step for the normal form with \(L=0\), \(\varepsilon=0\), \(|C|=1\): this is the
both-sharing case of R058 (rows are the grounded classes \(K_0=[sxy]\), \(K_1=[s'xy]\));
for \(|C|\ge2\) the generator \(E_{y_0}\) is the sum \(\sum_c[s_cxy]\) rather than a single grounded
class, and the analysis of section 75 must be continued.

## 77. Normal form with eps = 0, L = 0 (round 423, R065)

\(P'=s(x+y)\), \(P=\sigma(x+y)\), \(\sigma=\sum_{c\in C}s_c\) (\(s_c=g^cs\), \(C\subseteq\mathbb Z_p\setminus\{0\}\)), \(s,x,y\) in three groups.

**Data** (`r432.py`): the \(yzw\)-span of \(Y\)-group combinations with vanishing non-\(yzw\)
part has dimension 3 for \(|C|=1\) and 2 for \(2\le|C|\le4\) (\(p=11,13\), \(\lambda=3\)); same for \(X\).

**Lemma (proved).** If \(2\le|C|\le p-2\), the \(Y\)-group contributes exactly
\(\langle K_0,\,E_{y_0}\rangle\) with \(K_0=[sxy]\) and \(E_{y_0}=\sum_{c\in C}[s_cxy]\); likewise the \(X\)-group
(\(E_{x_0}=E_{y_0}\)).
*Proof.* At \(t\in Y\) the available generators are \(\operatorname{Tr}(t\,u\,(x+y))\), \(u\in\{0,s,\sigma,s+\sigma\}\), with
\(S\)-supports \(\emptyset,\{0\},C,C\cup\{0\}\). Normalizing the \(S\)-variable, the \(Y^2S\) class coming
from \((t,c)\) is the pair \(\{t-c,\,y_0-c\}\) of \(Y\)-indices; it is matched only by \((t',c')\) with
\(t'=2y_0-t\), \(c'=c+(y_0-t)\). So for \(t\ne y_0\) the support at \(2y_0-t\) must be the support at
\(t\) shifted by \(y_0-t\ne0\). Among \(\emptyset,\{0\},C,C\cup\{0\}\) a nonzero shift maps a nonempty
member to a member only if that member is translation invariant (impossible, \(p\)
prime, unless it is all of \(\mathbb Z_p\), excluded by \(|C|\le p-2\)) or \(\{0\}\mapsto C\) with \(|C|=1\)
(excluded). Hence \(u_t=0\) for \(t\ne y_0\), and at \(t=y_0\) the generators are \(K_0\) and \(E_{y_0}\).

**Theorem (R065).** For \(P'=s(x+y)\) (three groups) and \(P=\sigma(x+y)\) with \(2\le|\sigma|\le p-2\),
at most one row is covered (only \(K_0\) can be a row: the profile-separated
\(yzw\)-span is \(\langle K_0,E_{y_0}\rangle\), whose unit vectors are \(K_0\) alone, as \(E_{y_0}\) has weight
\(|C|\ge2\) and avoids \(K_0\)). For \(|\sigma|=1\) this is R058 (at most 2). The degenerate
case \(s+\sigma=\) all variables of the group of \(s\) is not covered.

## 78. Full normal form: dimensions of the group spans (round 424, data)

`r433.py` (\(p=11\), \(\lambda=3\), random \(\sigma\) with \(|\sigma|\le4\), random \(L\) with \(1\le|L|\le4\)):

- \(\varepsilon=1\): the \(Y\)- and \(X\)-group \(yzw\)-spans have dimension 2 in all 300 samples
  (consistent with the lemma of section 74).
- \(\varepsilon=0\): mostly \((2,2)\); \((3,\cdot)\) occurs when \(|\sigma|\le2\); dimension \(p+1=12\) occurs
  only for \(\sigma=\emptyset\) (then \(P=sL\): every monomial of \(P\) and \(P'\) contains \(s\)), e.g. \(|L|=1\),
  where \(P\) is a single monomial and R062/R063 apply.

So the shift-of-support argument of R065 cannot simply bound the span by a
constant when \(\sigma=\emptyset\); that sub-case (\(P'\) and \(P\) both multiples of \(s\)) needs the
line argument of R060/R062 instead. Not finished; no new result this round.

## 79. Normal form with sigma empty: at most two rows (round 425, R066)

\(P'=s(x+y)\), \(P=sL+\varepsilon xy\), \(L=L_X+L_Y\) (variables of the groups of \(x\) and \(y\), other than
\(x,y\)). Classes \(\{t,s,z\}\) with one \(S\)-variable \(s\) admit only the trivial translation, so a
\(Y^2S\) class \([tsz]\) is just the pair \(\{t,z\}\) of \(Y\)-variables.

**\(\varepsilon=0\).** For \(t\in Y\) write \(\alpha_t,\beta_t\) for the coefficients of \(\operatorname{Tr}(ts(x+y))\) and \(\operatorname{Tr}(tsL)\).
The \(Y^2S\) part is \(\sum_t\alpha_t\{t,y\}+\sum_t\beta_t\sum_{l\in L_Y}\{t,l\}\); its vanishing gives (edge by edge)
\(\beta\) supported on \(L_Y\cup\{y\}\), constant on \(L_Y\) when \(L_Y\ne\emptyset\), and \(\alpha_a=\beta_y\) for \(a\in L_Y\), \(\alpha_a=0\)
for \(a\notin L_Y\cup\{y\}\) (if \(L_Y=\emptyset\), \(\beta\) is free and \(\alpha\subseteq\{y\}\)). The \(yzw\)-part is \(\alpha\) on \(\ell(sx)\)
plus \(\beta\) on each \(\ell(sl)\), \(l\in L_X\). With the symmetric \(X\)-group and \([ysl]=[lsy]\):
- \(L_X,L_Y\ne\emptyset\): the total span is \(\langle K_0,Y_1,Y_2\rangle\) with \(Y_1=\sum_{l'\in L_Y}[xsl']+\sum_{l\in L_X}[ysl]\),
  \(Y_2=\sum_{l\in L_X,l'\in L_Y}[sll']\); the three supports are disjoint, so the unit vectors are \(K_0\),
  and \(Y_1\) or \(Y_2\) when of weight one: at most 2 rows (\(Y_1\) has weight \(|L|\ge2\)).
- \(L_Y=\emptyset\): the total span is \(K_0\) plus the copies of one arbitrary set \(B\subseteq Y\) on all
  lines \(\ell(sl)\), \(l\in L_X\) (the \(X\)-group's points \([lsy]\) lie on these lines and are absorbed
  into \(B\)); the lines are parallel and disjoint, so a unit needs \(|L_X|=1\): at most 2 rows.

**\(\varepsilon=1\).** If \(|L|=1\), \(|P|=2\) and R059 applies. Otherwise the \(Y\)-group gives \(K_0\) and \(Y_1\)
(section 74), the \(X\)-group the same, and the \(S\)-group gives vectors on \(\ell(xy)\) (plus
\(E_s=K_0\)); the supports of \(K_0\), \(Y_1\) and the points of \(\ell(xy)\) are pairwise disjoint (a class
\([txy]\) equal to \([xsl']\) or \([ysl]\) would need a trivial translation and \(t=s\)), so a unit
vector is \(K_0\) or a single point of \(\ell(xy)\): at most 2 rows.

**Theorem (R066).** If \(P'=s(x+y)\) with \(s,x,y\) in three groups and every monomial of \(P\)
contains \(s\) or equals \(xy\), at most 2 rows are covered, for every \(\lambda\notin\{0,1\}\).

*[Auditor note, 2026-12-04, second AI audit, run 29: the proof above assumes \(x,y\notin L\), while
the statement (and the normal form of R064) allows the monomials \(sx\), \(sy\) in \(P\). If both
occur, \(P+P'\) has the same generator span and neither. The case of exactly one of them is
not covered by the text; it is treated in "Auditor revision (run 29): sections 74 to 80" at
the end of this file. The statement is unchanged and correct.]*

## 80. Audit of R065, R066; mixed case data (round 426)

`r434.py`, random instances (\(p=11\): \(\lambda=2,3,10\); \(p=13\): \(\lambda=6\); 5 500 in total):

| family | rows observed | bound proved |
|---|---|---|
| R065: \(\sigma(x+y)\), \(2\le|\sigma|\le6\) | 0 or 1 | 1 |
| R066: \(sL+\varepsilon xy\) | at most 2 | 2 |
| mixed: \(\sigma\ne\emptyset\), \(L\ne\emptyset\) | at most 1 | open |

*[Auditor note, 2026-12-04, second AI audit, run 29: the entry "mixed: at most 1" of this table
and the sentence "at most 1 row in every instance" of section 81 are sampling statements that
are false for harmonic \(\lambda\). Example: \(p=7\), \(\lambda=2\), \(s=y_0\), \(x=z_0\), \(y=w_0\), \(\sigma=y_1\), \(L=\{z_5\}\)
(\(l=g^{-2d}x\)) covers 2 rows; 168 of the 21 168 forms with \(|\sigma|=|L|=1\), \(x,y\notin L\) do, and none at
\(\lambda=3\). This is exactly the second family of R067 (section 98), which states the correct bound
(2 for harmonic \(\lambda\)). No theorem depends on the data. See "Auditor revision (run 29,
continued): sections 81, 82".]*

No violation. In the mixed case the \(Y^2S\) equations couple the coefficients at \(t\) and
\(t-c\) through the \(L\)-edges \(\{t,l\}\) (an edge \(\{t-c,y_0-c\}\) can be matched by \(\{t-c,l\}\) when
\(l=y_0-c\in L_Y\)), so the shift-of-support argument must be refined; not done.

## 81. Mixed normal form: equations and targeted data (round 427)

Coefficients \(\alpha_t\) (of \(\operatorname{Tr}(ts(x+y))\)) and \(\beta_t\) (of \(\operatorname{Tr}(tP)\)), \(t\in Y\); normalized \(Y^2S\) pairs:
\(A(t)=\{t,y_0\}\), \(B_c(t)=\{t-c,y_0-c\}\) (\(c\in C\)), \(D_l(t)=\{t,l\}\) (\(l\in L_Y\)). Writing \(t=y_0+d\), the edge
\(B_c(t)\) is matched exactly by: \(B_{c-d}(y_0-d)\) if \(c-d\in C\setminus\{c\}\); \(A(y_0-c)\) if \(d=c\); \(D_{y_0-c}(t-c)\) if
\(y_0-c\in L_Y\); \(D_{t-c}(y_0-c)\) if \(t-c\in L_Y\). So
\[
\beta_t=[c-d\in C]\beta_{y_0-d}+[d=c]\alpha_{y_0-c}+[y_0-c\in L_Y]\beta_{t-c}+[t-c\in L_Y]\beta_{y_0-c}\quad(c\in C,\ d\ne0),
\]
together with the \(A\)- and \(D\)-edge equations. Without the third term (\(y_0-C\) disjoint from
\(L_Y\)) every \(t\) with \(\beta_t=1\) lies in the finite set \(y_0+\big(\bigcap_{c}(c-C_0)\cup(L_Y-y_0+c)\big)\); with it, the
equations chain \(\beta_t\) and \(\beta_{t-c}\).

**Targeted data** (`r435.py`: \(\sigma\ni g^cs\) together with \(L\ni g^{-c}y\) and/or \(g^{-c}x\), the coupling
case; 8 500 instances at \(p=7,11,13\), \(\lambda=2,3,6\)): **at most 1 row** in every instance.
So the mixed case appears to satisfy the bound 1 (as do R065 and the generic mixed
samples); the proof needs the solution of the chained system above. Not done.

## 82. Mixed normal form: finite support when one shift is uncoupled (round 428, partial)

Notation of section 81; call \(c\in C\) *coupled* if \(y_0-c\in L_Y\) (i.e. \(g^{-c}y\in L\)).

**Lemma (proved).** If some \(c\in C\) is uncoupled, then in every combination with vanishing
\(Y^2S\) part, \(\beta_t\neq0\) only for \(t\) in the finite set
\(\{y_0\}\cup\{y_0+d:\ c-d\in C\}\cup\{y_0+c\}\cup(L_Y+c)\), of size at most \(|C|+|L_Y|+2\).
*Proof.* For \(t=y_0+d\ne y_0\) the edge \(B_c(t)\) must be matched (section 81); with \(c\) uncoupled
the only possible matches are the three listed terms, which require \(c-d\in C\), \(d=c\), or
\(t-c\in L_Y\).

If every \(c\in C\) is coupled (\(g^{-C}y\subseteq L\)), the equations chain \(\beta_t\) with \(\beta_{t-c}\) and the
support need not be finite a priori; the targeted data of section 81 (which includes
such cases) still shows at most 1 row. Turning the finite-support lemma into a row
bound needs the \(yzw\)-positions of these few generators; not done.

**Direction.** The single-product theory now covers monomial \(P'\) or \(P\) (R062, R063),
\(|P'|=|P|=2\) (R059), and most of the two-type sharing binomial (R064 to R066). Since
the three-rows conjecture is about \(k\ge2\) products (rows are covered by the *sum* of
the products' spans, so cross-product cancellations matter), the next rounds test
\(k=2\) directly: two products with monomial \(P'_i\) and larger \(P_i\), searching for 7 rows
(a counterexample) or evidence for 6.

## 83. Two products: search (round 429)

`r436.py`: two orbit products with monomial \(P'_i\) and \(|P_i|\le4\), joint validity
\(\sum_i\operatorname{Tr}(P_iP'_i)=0\); a row counts if \(T_a\) lies in the **sum** of the four spans. Calibrated
on R040 (\(\lambda=3\), \(\gamma=1\), \(p=11\)): valid, 5 rows. Hill climbing, 540 s each, \(p=11\):

| \(\lambda\) | best rows (2 products) | per-product bound | |
|---|---|---|---|
| 3 | **5** | 2 (R063) | 5 = R040; \(2+2<5\): cross-product cancellation adds one row |
| 2 | **6** | 3 (R062) | \(=3k\) |

No configuration with 7 rows (which would refute the three-rows conjecture) was
found. For \(\lambda=3\) the search never exceeded the five-row gadget, which suggests that
5 is the maximum for two products at \(\lambda=3\), i.e. that R051's density \(2/5\) (before
corrections) is locally optimal for pairs; the tilings of R044 (\(23/68<2/5\)) get their
gain from hubs shared by many spokes, not from better pairs.

## 84. Two and three products at lambda = 3: the pattern 3k - 1 (round 430)

`r437.py` (k products, \(|P'_i|\le K_1\), \(|P_i|\le K\), moves on both sides, joint validity; R040
calibration passes), \(p=11\), \(\lambda=3\), 540 s each:

| \(k\) | \(K_1\), \(K\) | best rows | hub-and-spokes (R041) |
|---|---|---|---|
| 2 | 2, 6 | 5 | 5 (hub + 1 spoke) |
| 3 | 1, 4 | 8 | 8 (hub + 2 spokes) |

Allowing binomial \(P'_i\) and up to 6 monomials did not beat 5 for two products. With
\(k=1\): 2 (R063). So at \(\lambda=3\) the best found is exactly \(3k-1\) for \(k=1,2,3\), which is
what hub-and-spokes achieves (\(1+m\) products, \(2+3m\) rows).

**Conjecture (non-harmonic three-rows, refined).** For non-harmonic \(\lambda\), \(k\) orbit
products of the \(x\)-fixing shift cover at most \(3k-1\) rows. (For \(k=1\) with a monomial
\(P'\) this is R063.) If true, a single hub-and-spoke system is optimal among single
systems, and the leading constant of any construction of this type is at least
\(1/3\); the tilings' \(23/68\) would then be within \(3\%\) of the floor.

## 85. The refined conjecture fails at special primes (round 431)

`r437.py` (540 s): \(p=11\), \(\lambda=3\), \(k=4\): best **11** \(=3k-1\); \(p=11\), \(\lambda=2\), \(k=3\): best **9** \(=3k\).
Two products (260 s): \(p=11\), \(\lambda=4\): 5; \(p=17\), \(\lambda=4\): 5; but **\(p=13\): 6 rows for \(\lambda=3\), 5 and 8**.

Independent check (`r438.py`: dense elimination over explicit orbit sums, no shared
code) confirms validity and the six rows:

| \(p,\lambda\) | product 1 (\(P'\mid P\)) | product 2 | rows |
|---|---|---|---|
| 13, 3 | \(y_{10}w_4\mid y_{10}z_0+y_{10}z_3\) | \(z_{12}w_7\mid y_6w_7+z_{12}w_8\) | 0,1,2,3,6,8 |
| 13, 5 | \(y_9z_{12}\mid y_8z_{12}+y_9z_{12}+y_9w_8\) | \(y_2w_9\mid z_7w_9+z_{10}w_9\) | 0,2,3,4,7,12 |
| 13, 8 | \(y_5z_3\mid z_3w_1+z_3w_2\) | \(y_4w_1\mid y_4z_3+y_{11}w_1\) | 4,5,7,8,11,12 |

At \(p=13\): \(3^2+3+1=13\), \(5^2+1=26\), \(8^2+1=65\) are divisible by 13. So \(\lambda\) satisfying a
low-degree relation (\(\lambda^2+\lambda+1\equiv0\), \(\lambda^2\equiv-1\)) behaves like a harmonic value for
pairs of products. **Correction to section 84:** the refined conjecture must exclude,
for fixed \(\lambda\), finitely many primes (those dividing such small polynomials in \(\lambda\));
for \(\lambda=3\) at least \(p=13\). Plausible form: for fixed non-harmonic \(\lambda\) and all
sufficiently large \(p\), \(k\) products cover at most \(3k-1\) rows. Effect on records: at
\(p=13\), \(\lambda=3\), pairs covering 6 rows exist, so the \(\lambda=3\) entry 76 at \(p=13\) may be
improvable.

## 86. Using the six-row pairs at p = 13 (round 432)

`r439.py`/`r440.py` build a full decomposition from pure parts: solve the linear parts row by
row (Gaussian elimination over the generators), add monomial rows, group the
\(x\)-degree-2 residual by distinct quadrics, and write a witness for `r372.py`.
Calibration: R040 with copies at shifts 0, 5 at \(p=11\): 63 products, verified.

At \(p=13\), \(\lambda=3\) the six-row pair (section 85, rows \(\{0,1,2,3,6,8\}\)) has no translate
disjoint from itself; the best two copies (row shifts 12, 8) cover 11 rows, and the
remaining rows \(\{4,6\}\) are covered by one product \(P'=y_0z_4\), \(P=y_0z_6+y_0w_6\) (`r441.py`).
Five orbit products cover all 13 rows; with grouped corrections the decomposition
has **82** products (`witness_r440_lam3_p13_82.json`, verified by r372). That is worse than
the record 76: the corrections (17 distinct quadrics) are too many. Exact SAT for
rank \(\le10\) (total 75) on these pure parts: UNKNOWN after 504 s; local search (2 x 450 s):
no improvement. The six-row pairs do not improve the \(p=13\) record by this route.

## 87. The 4-product 11-row system at p = 11 as a decomposition (round 433)

The \(k=4\) optimum of `r437.py` at \(p=11\), \(\lambda=3\) (all 11 rows with 4 orbit products:
\(z_7w_8\mid y_1w_8\); \(y_0w_6\mid y_0w_{10}+y_3w_6\); \(z_5w_8\mid y_9z_5+z_1w_8+z_5w_8\);
\(y_2z_4\mid y_2w_{10}+y_4z_4+z_4w_5\)) built with `r440.py`: 44 orbit products + 21 grouped
corrections = **65** (verified by r372; `witness_r440_lam3_p11_65.json`), worse than the
record 56. Exact SAT on the kernel (r393): rank \(\le11\) (total 55) UNKNOWN after 504 s,
rank \(\le15\) (total 59) UNKNOWN after 342 s, so the solver cannot reach the relevant
range on these pure parts. Conclusion: maximizing covered rows alone is not enough;
the record constructions (hub-and-spokes) win through their shared, translation-
invariant corrections. A joint objective (rows and correction structure) would be
needed; not pursued further.

## 88. Manuscript update (round 434)

Section 6 of papers/upper_bounds_Qp.tex now contains two new paragraphs: "Several
products" (the \(k\)-product searches of sections 83 to 85, the special primes of F023,
and F025) and "Single products, summary" (R059, R062 to R066 and the open mixed
case). 7 pages, checked, sent.

## 89. Two products with |P_i| <= 2: more special primes (round 435)

Class \(|P'_i|=1\), \(|P_i|\le1\) is trivial (every generator is a single class, rows \(\le\) 4 lines).
With \(|P_i|\le2\) (6 monomials, trivial bound 6), `r437.py`, \(\lambda=3\), 520 s: \(p=7\): **6 rows**
(\(P'=z_3w_4\mid y_1w_4+z_3w_1\); \(P'=y_5w_4\mid y_5w_6+y_6w_4\); rows 0,1,3,4,5,6), \(p=13\): **6**
(\(z_1w_7\mid y_5w_7+z_1w_8\); \(y_4w_2\mid y_4w_5+y_4w_8\); rows 3,4,5,6,9,11); both confirmed by the
independent `r438.py`. At \(p=7\): \(\lambda^2-\lambda+1=7\equiv0\); at \(p=13\): \(\lambda^2+\lambda+1\equiv0\). So for \(\lambda=3\) the
primes 7 and 13 are special for pairs, and \(p=11\) is not (best 5). A test of the
prediction "\(\lambda^2+\lambda+1\equiv0\) makes pairs special" at \(p=19\), \(\lambda=7\) (\(57=3\cdot19\)) found only 5 in
280 s (inconclusive: six-row pairs are rare, 7 to 27 hits per run at \(p=13\)); \(p=19\), \(\lambda=3\):
5. The \(k=2\) bound 5 for \(\lambda=3\) therefore needs \(p\notin\{7,13\}\) at least; a proof was not
attempted this round.

## 90. Six-row pairs: the gain is from cross-product cancellation (round 436)

Separately the two products of each six-row pair at \(\lambda=3\) cover only 3 rows in total
(`r438.py`): \(p=13\): \(z_1w_7\mid y_5w_7+z_1w_8\) covers rows 5, 11; \(y_4w_2\mid y_4w_5+y_4w_8\) covers row 3;
together 3, 4, 5, 6, 9, 11. \(p=7\): \(z_3w_4\mid y_1w_4+z_3w_1\) covers 1, 6; \(y_5w_4\mid y_5w_6+y_6w_4\)
covers 3; together 0, 1, 3, 4, 5, 6. So three of the six rows arise only from cancelling
non-\(yzw\) classes of one product against those of the other. In both pairs the second
product has all monomials of one type and a common variable (\(P'=y_aw_b\), \(P=y_a(w_c+w_d)\),
an R060 configuration: at most 2 rows alone), and the first has the kinds \(\alpha+\delta\) of
section 63. Deriving the polynomial condition (\(\lambda^2\pm\lambda+1\equiv0\)) from this structure is the
next step; the family has five parameters after translation, small enough for an
exhaustive scan over primes. Not done this round.

## 91. Six-row pairs exist at p = 11 too: correction to sections 84, 85, 89 (round 437)

`r442.py` scans the family \(\{z_0w_f\mid y_gw_f+z_0w_h\}\), \(\{y_0w_0\mid y_0(w_c+w_d)\}\) (both products
normalized by translation and row shift; the family is always valid). Exhaustive at
\(p=7\) (max 5) and \(p=11\) (**max 6**, 10 of 54 450 parameter sets), and at \(p=13\) (6, 18 hits in
177 825 samples). Two \(p=11\) instances confirmed by the independent `r438.py`:
\(z_0w_8\mid y_5w_8+z_0w_2\) with \(y_0w_0\mid y_0w_1+y_0w_5\) (rows 0,1,4,5,7,10), and \(z_0w_6\mid y_1w_6+z_0w_7\)
with \(y_0w_0\mid y_0w_1+y_0w_9\) (rows 0,1,2,3,8,9).

**Corrections.** (1) Section 84's "best 5 for two products at \(p=11\)" was a search artifact
(hill climbing missed configurations with frequency about \(2\cdot10^{-4}\)); the \(3k-1\)
pattern for \(k=3,4\) at \(p=11\) is therefore also unreliable. (2) Section 89's claim that
\(p=11\) is "not special" for \(\lambda=3\) is wrong. (3) The refined conjecture (section 84,
restated in 85) has no support at small primes; sampled scans at \(p=17,19,23,29,31\)
(20 000 to 100 000 samples each) found no six-row pair, but at the observed
frequency a miss is plausible, so this is inconclusive.

**Possible consequence for records.** Six rows from two products is density \(1/3\),
the harmonic density. If such pairs exist for all large \(p\) and tile with few
corrections, the leading constant for \(\lambda=3\) could drop from \(23/68\) to \(1/3\). Next:
exhaustive scans at \(p=17,19\) (chunked), and, if pairs exist, a tiling.

## 92. Family scan at p = 17 (complete) and p = 19 (partial) (round 438)

`r442c.py` (chunked exhaustive version of r442), \(\lambda=3\), family of section 91:

| \(p\) | configurations | rows histogram | six-row pairs |
|---|---|---|---|
| 17 | 554 880 (all) | 1: 22 432, 2: 355 328, 3: 156 640, 4: 19 936, 5: 544 | **none** |
| 19 | 496 087 of 994 194 (indices 0 to 248 062 and 380 000 to 628 023) | max 5 | none so far |

So in this family six-row pairs occur at \(p=11,13\) but not at \(p=17\): the small-prime
coincidence picture of section 85 is supported again (with the corrected list of
special primes 7, 11, 13 for \(\lambda=3\), the first two from other structures or families).
The remaining part of \(p=19\) is scheduled next.

## 93. Family scan at p = 19 nearly complete (round 439)

Further chunks of `r442c.py` at \(p=19\), \(\lambda=3\): indices 628 024 to 876 536 (248 513),
248 063 to 372 136 (124 074) and 878 024 to 994 193 (116 170, complete). Together with
section 92, 984 844 of the 994 194 parameter sets (99.06 %) are done; the gaps are
372 137 to 379 999 and 876 537 to 878 023. Maximum 5 rows throughout; **no six-row
pair**. So in this family: six rows at \(p=11,13\), none at \(p=17\) and (up to 0.94 %) \(p=19\).
For \(\lambda=3\): \(3^2+2=11\) and \(3^2+3+1=13\), i.e. different small polynomials vanish at
the two primes where the family produces six rows; the six-row pairs look like
small-prime coincidences, and the hoped-for density \(1/3\) for \(\lambda=3\) (section 91) is not
supported for large \(p\).

## 94. Manuscript corrected (round 440)

The "Several products" paragraph of Section 6 now states the corrected picture:
at most \(3k\) rows in every search; the \(3k-1\) pattern from hill climbing is not an
upper bound (six-row pairs at \(p=7,11,13\)); none in the five-parameter family at \(p=17\)
and in 99 % of \(p=19\); small-prime coincidences. 7 pages, checked, sent.

## 95. Mixed normal form: the whole yzw-span is tiny (round 441, data)

`r443.py`: for random mixed normal forms (\(1\le|\sigma|\le3\), \(1\le|L|\le4\), \(\varepsilon\in\{0,1\}\)) compute the
\(yzw\)-part of the full span (all groups; combinations with vanishing non-\(yzw\) part) and
count the \(yzw\) classes whose unit vector lies in it (rows or not). \(p=11\), \(\lambda=3\) (400
samples) and \(p=13\), \(\lambda=2\) (300): dimension 2 to 4, and **at most 2 unit vectors** in
every sample (mostly 1, namely \(K_0\)). So the target statement is stronger than the
row bound: the span contains at most two \(yzw\) unit vectors. A proof along the lines
of R065 (support shifts) and section 82 (finite support) would bound the dimension
by a small constant and then identify the unit vectors; not done.

## 96. Mixed normal form: the units of the span (round 442)

**Lemma (proved, trivial).** \(K_0=[sxy]\) is always a \(yzw\) unit vector of the span: the generator
\(x\cdot P'=x(sx+sy)=xsy\) has a single term.

**Data, which units occur.** `r444.py` labels every unit by the triple it comes from
(\(p=11,\lambda=3\): 400 samples; \(p=13,\lambda=2\): 300). In all samples \(K_0\) is a unit; a second unit
appears in 7 of 700 samples, never a triple of the form \([\sigma xy]\), \([slx]\), \([sly]\). `r444b.py`
(stratified by \((|\sigma|,|L|,\varepsilon)\); 500 and 400 samples): a second unit occurs only for
\((|\sigma|,|L|)=(1,1)\), \(\varepsilon=0\), apart from one sample with \((1,2)\), \(\varepsilon=1\); **at most one unit is a row in
every stratified sample**.

**Exhaustive check for \((|\sigma|,|L|)=(1,1)\)** (`r444c.py`; \(s\) at index 0 by the translation \(g\); all
group assignments, \(x,y,\sigma,l\), \(\varepsilon\in\{0,1\}\); validity not imposed, so the bound is
stronger than needed):

| \(p\) | \(\lambda\) | max units | max unit rows | configurations with 2 unit rows |
|---|---|---|---|---|
| 7 | 2 | 2 | **2** | 168 |
| 7 | 3 | 2 | 1 | 0 |
| 11 | 2 | 2 | **2** | 440 |
| 11 | 3 | 2 | 1 | 0 |

(\(p=13\) timed out at 280 s.) So for \(|P'|=2\), \(|P|=3\) (that is, \(|\sigma|=|L|=1\), \(\varepsilon=0\)) and \(|P|=4\) (\(\varepsilon=1\)) the
span has at most 2 \(yzw\) units, at most 2 rows for harmonic \(\lambda=2\) and at most 1 row for
\(\lambda=3\): the same shape as R063 (monomial \(P'\)). Not a proof for general \(p\).

**Status of the mixed normal form.** Proved: \(K_0\) is a unit (above), finite support when one
shift is uncoupled (section 82). Verified: rows \(\le2\) (\(\lambda=2\)), \(\le1\) (\(\lambda=3\)) for \(|\sigma|=|L|=1\) at
\(p\le11\); sampled for larger \(|\sigma|,|L|\). The general proof (bounding the units in the coupled
case) remains open.

## 97. The case |sigma| = |L| = 1: exact location of the second unit (round 443, data)

Write \(\sigma=g^{d}s\) (\(d\ne0\); \(g\) the x-fixing translation, so \(g^c\) shifts the \(y\)-, \(z\)-, \(w\)-indices by \(c,c,\lambda c\)).

**p = 13 completed** (`r444c.py`, now split by group permutation, 55 to 63 s each; `r444c_p13.txt`):
at most 2 \(yzw\) units; unit rows \(\le2\) for \(\lambda=2\), \(\le1\) for \(\lambda=3\). Together with section 96 the
(1,1) case is verified exhaustively for \(p\in\{7,11,13\}\), \(\lambda\in\{2,3\}\).

**Where the second unit occurs** (`r445.py`, exhaustive for one group permutation at
\((p,\lambda)=(11,3)\) and \((13,2)\); `r445_results.txt`): a second unit occurs **only for \(\varepsilon=0\)**, and then
exactly when
$$ l\in\{g^{d}x,\ g^{d}y,\ g^{-2d}x,\ g^{-2d}y\}, $$
independently of the positions of \(x\) and \(y\) (each of the four cases contributes \(p^2\)
configurations for every \(d\)). The first two are the coupling of section 82 (the translate taking
\(s\) to \(\sigma\) also takes \(x\) or \(y\) to \(l\)); the offset \(-2d\) does not depend on \(\lambda\). Consistency check
over all six group permutations: the number of two-unit configurations in r444c is
\(6\cdot4(p-1)p^2\) in all six runs (\(p=7\): 7056; \(p=11\): 29040; \(p=13\): 8112 per permutation).

**Consequence for a proof.** Outside these \(4(p-1)\) explicit families the span has \(K_0\) as its only
unit, so at most one row; inside them one has to show that the second unit and \(K_0\) are not both rows
for \(\lambda=3\). The explicit families make a hand proof feasible (a finite linear system for each of
the four cases, uniform in \(p\)); not written yet. No registry entry.

## 98. R067: the mixed case |sigma| = |L| = 1 (round 444)

**Setting.** Three groups \(S,X,Y\) (a permutation of the \(y,z,w\) groups), \(P'=s(x+y)\),
\(P=\sigma(x+y)+sl+\varepsilon xy\) with \(\sigma=g^{d}s\) (\(d\ne0\)), \(l\in X\cup Y\setminus\{x,y\}\), \(p\ge5\), \(\lambda\notin\{0,1\}\).
Let \(e,c\) be the index shifts of \(g^d\) in \(X\) and \(Y\). By the symmetry \(x\leftrightarrow y\) take \(l\in X\). Write \(K_0=[sxy]\) and, for
\(u\in X\), \(v\in Y\), \((u,v):=[s\,u\,v]\) (every \(yzw\) class has a unique representative with \(S\)-variable \(s\)).

**Theorem R067.** The \(yzw\)-part of \(\operatorname{span}(P')+\operatorname{span}(P)\) has \(K_0\) as a unit vector, and one more unit vector
\(U\) exactly when \(\varepsilon=0\) and \(l\in\{g^{d}x,\ g^{-2d}x\}\) (\(U=(l,y+c)\), resp. \(U=(l,y-c)\)). \(K_0\) and \(U\) are both rows only if
\(l=g^{-2d}x\) and \(\lambda\in\{2,1/2,-1\}\). Hence: **at most 1 row for non-harmonic \(\lambda\), at most 2 rows for harmonic \(\lambda\).**

*Proof.* Generators \(t\cdot P'\), \(t\cdot P\) produce non-\(yzw\) classes of type \(X^2S\) (only for \(t\in X\)), \(Y^2S\) (only \(t\in Y\)), \(S^2X,S^2Y\)
(only \(t\in S\)), \(X^2Y\), \(XY^2\) (only \(t\in X\), resp. \(Y\)). So the three groups of \(t\) can be treated separately. A class with a
single variable of some group is determined by the other two variables after normalizing that one
(single-variable-group principle); \([t\sigma v]\) normalizes to \(\{t-e,v-e\}\) in \(X\) (or \(\{t-c,v-c\}\) in \(Y\)).

*Case \(\varepsilon=0\), \(Y\)-group* (\(l\in X\), so \([slt]\) is \(yzw\)). Coefficients \(\alpha_t\) of \(t\cdot P'\), \(\beta_t\) of \(t\cdot P\). \(Y^2S\) part:
\(\sum_{t\ne y}\alpha_t\{t,y\}+\sum_{t\ne y}\beta_t\{t-c,y-c\}\). Since \(c\ne0\) the only coincidence is \(t=y-c\), \(t'=y+c\): so \(\alpha\) is
supported on \(\{y-c\}\), \(\beta\) on \(\{y,y+c\}\), \(\alpha_{y-c}=\beta_{y+c}\). The \(yzw\) parts: \(y\cdot P'=K_0\),
\(W_1:=y\cdot P=[\sigma xy]+[sly]=(x-e,y-c)+(l,y)\), and \(Z:=(x,y-c)+(x-e,y)+(l,y+c)\).

*Case \(\varepsilon=0\), \(X\)-group.* Coefficients \(\alpha_t\) (\(t\ne x\)), \(\gamma_t\). \(X^2S\) pairs: \(\alpha_t\{t,x\}\), \(\gamma_x\{x,l\}\), \(\gamma_t\{t-e,x-e\}\) (\(t\ne x\)),
\(\gamma_t\{t,l\}\) (\(t\ne x,l\)). Pairs through \(x\) fix \(\alpha_u=[u=l]\gamma_x+[u=x-e]\gamma_{x+e}\). The rest:
\(\sum_{t\ne x,x+e}\gamma_t\{t-e,x-e\}+\sum_{t\ne x,l}\gamma_t\{t,l\}=0\).
- *Generic* \(l\notin\{x+e,x-e,x-2e\}\): the pair \(\{x-e,u\}\) (\(u\ne x-e,x\)) gives \(\gamma_{u+e}=[u=l]\gamma_{x-e}\); so \(\gamma\) vanishes off
  \(\{x,x+e,l+e\}\), \(\gamma_{x-e}=0\) (as \(x-e\ne l+e\)), hence \(\gamma_{l+e}=0\), \(\gamma_l=0\); finally \(\{x+e,l\}\) forces \(\gamma_{x+e}=0\). Only
  \(\gamma_x=\alpha_l\) survives, with \(yzw\)-part \([\sigma xy]+[sly]=W_1\). Span \(=\langle K_0,W_1,Z\rangle\).
- \(l=x+e=g^dx\): the same chain kills everything except \(\gamma_x\) and \(\gamma_l=\alpha_{x-e}\) (\(\gamma_l\) appears in neither sum); the
  new element is \(V=l\cdot P+(x-e)\cdot P'\) with \(yzw\)-part \((x,y-c)+(x-e,y)\), and \(U:=Z+V=(l,y+c)\).
- \(l=x-2e=g^{-2d}x\): \((x-e)\cdot P\) has \(X^2S\) part \(\{x-2e,x-e\}+\{x-e,l\}=0\), so it is pure \(yzw\): \(U=[\sigma,x-e,y]=(l,y-c)\).
  Everything else as in the generic case.
- \(l=x-e=g^{-d}x\): every pair contains \(x-e\); the equations read \(\gamma_u=\gamma_{u+e}\) (\(u\ne x-e,x\)), so \(\gamma\) is
  constant \(\kappa\) on \(X\setminus\{x\}\). New element \(V'=\sum_{t\in X\setminus\{x\}}[\sigma ty]+(x-e,y)\): it has \(p-1\) terms in the
  \(Y\)-coordinate \(y-c\), while \(K_0,W_1,Z\) together have at most 2 there; so \(V'\) never enters a unit.

*Units for \(\varepsilon=0\).* Supports: \(K_0=\{(x,y)\}\), \(W_1=\{(x-e,y-c),(l,y)\}\), \(Z=\{(x,y-c),(x-e,y),(l,y+c)\}\). \(W_1\), \(Z\) never contain \(K_0\),
\(W_1\) has weight 2, \(Z\) weight 3, \(W_1+Z\) weight 5 (weight 3 if \(l=x-e\)); so \(\langle K_0,W_1,Z\rangle\) has the single unit \(K_0\). For
\(l=g^dx\) the span is \(\langle K_0,U,V,W_1\rangle\), for \(l=g^{-2d}x\) it is \(\langle K_0,U,W_1,Z\rangle\): pairwise disjoint supports, so
exactly the units \(K_0,U\).

*Case \(\varepsilon=1\).* In the \(X\)-group the terms \(\gamma_t[txy]\) (\(t\ne x\)) are distinct \(X^2Y\) classes, so \(\gamma_t=0\) for \(t\ne x\);
the span part is \(\langle K_0,W_1\rangle\). Likewise in the \(Y\)-group. In the \(S\)-group the \(S^2Y\) pairs \(\{t,s\}\) (\(\alpha_t\)) and \(\{t,\sigma\}\)
(\(\gamma_t\), \(t\ne\sigma\)) coincide only for \(\alpha_\sigma=\gamma_s\); \(\gamma_\sigma\) leaves \([\sigma sl]\) uncancelled, so \(\gamma_\sigma=0\); the \(yzw\)-part of
\(\gamma_s\) is \(K_0\). Span \(\langle K_0,W_1\rangle\): one unit.

*Rows.* Line map \(y_iz_jw_k\mapsto(j-i,\,k-\lambda i)\) is \(g\)-invariant; rows are the diagonal. Moving the \(y\)-, \(z\)-, \(w\)-variable by
\(\delta\) moves the point by \((-\delta,-\lambda\delta)\), \((\delta,0)\), \((0,\delta)\). For \(l=g^dx\): \(U=g^{d}[g^{-d}s,x,y]\), i.e. \(K_0\) with the \(S\)-variable moved
by \(-d\) units, i.e. by \((d,\lambda d)\), \((-d,0)\) or \((0,-\lambda d)\): never diagonal to diagonal (\(\lambda\ne1\)). For \(l=g^{-2d}x\): \(U=(x-2e,y-c)\),
\(K_0\) with \(X\) moved by \(-2d\) and \(Y\) by \(-d\) units; over the six group assignments the displacement is diagonal iff
\(\lambda=2\) (\(X=z,Y=w\) or \(S=z,X=y\)), \(\lambda=1/2\) or \(\lambda=-1\). \(\square\)

**Verification** (`r446.py`; `r446_results.txt`): the hand-derived span equals the computed span in every
configuration, all group permutations, \(\varepsilon=0\): \(p=7\) (\(\lambda=2,3\)): 21 168 each; \(p=11\) (\(\lambda=2,3\)): 145 200 each;
\(p=13\), \(\lambda=2\): 292 032. Consistent with the exhaustive row counts of sections 96 and 97 (two unit rows only at \(\lambda=2\)).

## 99. Manuscript update; the case |sigma| = 1, |L| = 2 (round 445)

**Manuscript.** `papers/upper_bounds_Qp.tex` Section 5 now has a paragraph "A binomial \(P'\)" with
Theorem `thm:mixed` (R067) and a proof sketch (8 pages; PDF rebuilt without errors, not tracked).

**Exhaustive data for \((|\sigma|,|L|)=(1,2)\)** (`r447.py`, \(s\) at index 0, \(\varepsilon\in\{0,1\}\); `r447_results.txt`):

| \(p\) | \(\lambda\) | permutations | max units | max unit rows | configurations with 2 units |
|---|---|---|---|---|---|
| 7 | 2 | all | 2 | **2** (168) | 7056 |
| 7 | 3 | all | 2 | 1 | 7056 |
| 11 | 2 | one | 2 | **2** (110) | 4840 |
| 11 | 3 | one | 2 | 1 | 4840 |

So the R067 bound (1 row non-harmonic, 2 harmonic) persists for \(|L|=2\). The number of two-unit
configurations equals the \((1,1)\) count (\(6\cdot4(p-1)p^2\) at \(p=7\), \(4(p-1)p^2\) per permutation at \(p=11\)),
which suggests the second unit again comes from a single coupled \(l\); unlike \((1,1)\), two-unit
configurations also occur with \(\varepsilon=1\) (e.g. the \(\lambda=3\) maxima listed). Extending the proof of
R067 to \(|L|\ge2\) requires the \(X\)-group chain with several \(l\); not done.

## 100. The case |sigma| = 1, |L| = 2: location of the second unit (round 446, data)

`r448.py`: exhaustive over one group permutation (\(s\) at index 0, all \(x,y\), \(d\), pairs \(L\), \(\varepsilon\)); for every
configuration with two \(yzw\) units, write each \(l\in L\) as \(l=g^{kd}a\) (\(a\in\{x,y\}\) in the group of \(l\), \(\sigma=g^ds\)).
Runs: \((p,\lambda)=(7,3)\) perm 0, \((11,3)\) perm 0, \((11,2)\) perm 3 (`r448_results.txt`). In all three runs the
two-unit configurations are exactly four families, each with \(p^2(p-1)\) members:

| \(\varepsilon\) | \(L\) |
|---|---|
| 0 | \(\{g^{-d}x,\ g^{-2d}x\}\) |
| 0 | \(\{g^{-d}y,\ g^{-2d}y\}\) |
| 1 | \(\{g^{d}x,\ g^{d}y\}\) |
| 1 | \(\{g^{-d/2}x,\ g^{-d/2}y\}\) |

(\(k=-1/2\) read as 3 at \(p=7\) and 5 at \(p=11\).) Remarks. (i) The \((1,1)\) families \(g^{d}a\), \(g^{-2d}a\) do not
survive the addition of an arbitrary second \(l\): a second unit needs the specific partner. (ii) For
\(\varepsilon=0\) the partner of \(g^{-2d}a\) is \(g^{-d}a\), the chain case of R067 (the vector \(V'\)). (iii) For \(\varepsilon=1\),
\(L=\{g^dx,g^dy\}\) makes \(sL=g^{d}\big(g^{-d}s\,(x+y)\big)\) a translate of \(P'\) with \(S\)-variable \(g^{-d}s\); the family \(-d/2\)
is the analogous midpoint case. Together with section 99 (rows \(\le1\) for \(\lambda=3\), \(\le2\) for \(\lambda=2\)), this
gives an explicit target for an R068 proof (\(|\sigma|=1\), \(|L|=2\)) by the method of R067; not written yet.

## 101. R068: support lemma for one group of the mixed form (round 447)

Setting of R067 but with an arbitrary set \(L=L_X\cup L_Y\) and \(\varepsilon=0\): \(P'=s(x+y)\), \(P=\sigma(x+y)+sL\), \(\sigma=g^ds\);
\(e\) is the \(X\)-shift of \(g^d\). As in R067 the groups of \(t\) decouple. In the \(X\)-group let \(\alpha_t\) (\(t\ne x\)) and \(\gamma_t\) be
the coefficients of \(t\cdot P'\) and \(t\cdot P\). The \(X^2S\) part is (pairs = classes with \(S\)-variable \(s\))
\[\textstyle\sum_{t\ne x}\alpha_t\{t,x\}+\sum_{t\ne x}\gamma_t\{t-e,x-e\}+\sum_t\gamma_t\sum_{l\in L_X,\,l\ne t}\{t,l\};\]
\(L_Y\) enters only the \(yzw\)-outputs, not the equations.

**Lemma R068.** If \(|L_X|\ge2\), or \(L_X=\{l\}\) with \(l\ne x-e\), then in every combination with vanishing \(X^2S\) part
\[\operatorname{supp}\gamma\setminus\{x\}\ \subseteq\ T^*:=\big(\{x-e\}\cup L_X\big)\cap\big(\{x+e\}\cup(L_X+e)\big),\qquad |T^*|\le |L_X|+1,\]
and \(\alpha\) is determined by \(\gamma\) (\(\alpha_u=[u\in L_X]\gamma_x+[u=x-e]\gamma_{x+e}\)).

[Auditor note, 2026-12-04, run 31: the lemma and its proof need \(x\notin L_X\) (as in R067). With \(x\in L_X\) it is false,
for example \(L_X=\{x,x-e\}\); the correct statement is then the same with \(L_X\setminus\{x\}\) in place of \(L_X\), also in the
hypothesis. See "Auditor revision (run 31)" at the end of the file.]

*Proof.* Pairs through \(x\) give the formula for \(\alpha\). Take \(u\notin\{x,x-e\}\cup L_X\) and \(l_j\in L_X\) with \(l_j\ne x-e\) (it exists by
hypothesis). The pair \(\{u,l_j\}\) occurs only in \(\gamma_u\{u,l_j\}\) (the term \(\gamma_{l_j}\{l_j,u\}\) needs \(u\in L_X\); a term
\(\{t-e,x-e\}\) needs \(l_j=x-e\)), so \(\gamma_u=0\). Hence \(\operatorname{supp}\gamma\subseteq\{x,x-e\}\cup L_X\). Now take \(t\) in this set, \(t\ne x\),
and \(u=t-e\notin\{x\}\cup L_X\cup\{x-e\}\) (if \(u=x-e\) then \(t=x\)). The pair \(\{u,x-e\}\) occurs in \(\gamma_t\{t-e,x-e\}\) and
otherwise only as \(\gamma_u\{u,l\}\) with \(l=x-e\in L_X\), where \(\gamma_u=0\). So \(\gamma_t=0\) unless \(t-e\in\{x\}\cup L_X\). \(\square\)

For \(L_X=\emptyset\) the solution is the one of the \(Y\)-group in R067 (\(\alpha_{x-e}=\gamma_{x+e}\), \(\gamma_x\) free), and for
\(L_X=\{x-e\}\) it is the constant chain \(V'\). So in every case the \(X\)-group contributes an explicit
space of dimension at most \(|L_X|+3\), determined by the coincidences among \(x\pm e\), \(l\pm e\).

**Verification** (`r449.py`, `r449_results.txt`): computed kernel support versus \(T^*\), \(|L_X|=2\), all six group
permutations, all \(d,x\), all pairs \(L_X\), random \(L_Y\) of size 0 to 2: \(p=7\) (\(\lambda=2,3\)): 3 780 each; \(p=11\) (\(\lambda=2,3\)):
29 700 each; no violation.

**Use.** With R068 the \(\varepsilon=0\) case of \(|\sigma|=1\) reduces to finitely many coincidence types (which of
\(l_i\in\{x+e,x-2e\}\), \(l_i-l_j=\pm e\) hold), each with an explicit span; section 100 says only the type
\(L_X=\{x-e,x-2e\}\) gives a second unit when \(|L|=2\). Writing out the types and the \(\varepsilon=1\) case is the
remaining step for \(|\sigma|=1\).

## 102. |sigma| = 1, |L| = 2: the eps = 0 second unit explained; p = 13 data (round 448)

**The second unit for \(\varepsilon=0\) (proved).** Let \(L=L_X=\{x-e,x-2e\}\) (\(L_Y=\emptyset\)). The generator \((x-e)\cdot P\) has \(X^2S\) part
\([(x-e)\sigma x]+[(x-e)s(x-2e)]=\{x-2e,x-e\}+\{x-e,x-2e\}=0\) and \(yzw\)-part \([\sigma,x-e,y]=(x-2e,y-c)\): a unit vector \(U\). It is the
same point as the unit of R067 for \(l=g^{-2d}x\), so by the displacement argument of section 98 (X moved by \(-2d\),
Y by \(-d\)) \(K_0\) and \(U\) are both rows only for \(\lambda\in\{2,1/2,-1\}\). Within R068 this is the type \(T^*=\{x-e\}\) with the
singleton solution \(\gamma=\delta_{x-e}\); a singleton \(\gamma_t\) (\(t\ne x\)) is a solution only when the \(X^2S\) pairs of \(t\cdot P\) cancel
among themselves, which for \(|L_X|=2\) forces \(t=l_1=x-e\), \(l_2=x-2e\) (two pairs \(\{t-e,x-e\}\), \(\{t,l_2\}\) must coincide).

**Not yet proved:** that no other combination (several \(\gamma\)'s, the \(Y\)-group, \(\varepsilon=1\)) gives a further unit. The
\(\varepsilon=1\) families \(\{g^dx,g^dy\}\), \(\{g^{-d/2}x,g^{-d/2}y\}\) of section 100 involve the \(S\)-group and are not explained yet.

**Data, \(p=13\)** (`r447x.py` = r447 split by the index of \(x\); \(\lambda=3\), permutation 0, \(\varepsilon\in\{0,1\}\); `r447x_results.txt`):
1 119 520 configurations, at most 2 units, **at most 1 unit row**; two-unit configurations \(8112=4\cdot12\cdot13^2\), the
four families of section 100. So for \((|\sigma|,|L|)=(1,2)\) and \(\lambda=3\) the bound "1 row" holds exhaustively at
\(p=7\) (all permutations), \(p=11\) and \(p=13\) (one permutation each).

## 103. R069: the S-group for eps = 1 explains the remaining (1,2) families (round 449)

Setting: \(P'=s(x+y)\), \(P=\sigma(x+y)+s(l_X+l_Y)+xy\) with \(\sigma=g^ds\) and \(l_X=g^kx\), \(l_Y=g^ky\) (\(k\ne0\)). Index the \(S\)-variables
by the exponent \(j\) of \(g^js\) (so \(s=0\), \(\sigma=d\)). Coefficients \(\alpha_t\) of \(t\cdot P'\) (\(t\ne0\)), \(\gamma_t\) of \(t\cdot P\), \(t\in S\).

*Pairs.* A class with one \(X\)-variable is the pair of its \(S\)-variables after moving the \(X\)-variable to \(x\):
\([tsx]=\{t,0\}\), \([t\sigma x]=\{t,d\}\), \([ts\,g^kx]=\{t-k,-k\}\); the \(S^2Y\) classes give the same pairs. So the \(S^2X\) and
\(S^2Y\) equations coincide:
\[\textstyle\sum_{t\ne0}\alpha_t\{t,0\}+\gamma_0\{0,d\}+\gamma_d\{d-k,-k\}+\sum_{t\ne0,d}\gamma_t\big(\{t,d\}+\{t-k,-k\}\big)=0 .\]
*Outputs.* \(t\cdot P'\) has no \(yzw\) term; \(t\cdot P\) has exactly one, \(D_t:=[g^ts\,x\,y]\), and the \(D_t\) are distinct. So the \(S\)-group
\(yzw\)-part of a solution is \(\sum_t\gamma_tD_t\), a unit iff \(\gamma\) is a singleton \(\delta_t\).

**Lemma R069.** \(\delta_t\) extends to a solution exactly for \(t=0\) (giving \(K_0\)), for \(t=d\) when \(k=d\), and for \(t=d/2\) when
\(k=-d/2\). The resulting unit \(D_d=[\sigma xy]\), resp. \(D_{d/2}\), is never a row together with \(K_0\), for every \(\lambda\notin\{0,1\}\).

*Proof.* \(\delta_0\): \(\{0,d\}\) is cancelled by \(\alpha_d\). \(\delta_d\): \(\{d-k,-k\}\) must be a pair through 0, so \(k=d\) (\(\alpha_{-d}=1\)).
\(\delta_t\), \(t\ne0,d\): \(\{t,d\}\) does not contain 0, so it must equal \(\{t-k,-k\}\), i.e. \(t=-k\), \(d=-2k\): \(k=-d/2\), \(t=d/2\). Rows:
\(D_j\) is \(K_0\) with only the \(S\)-variable moved, which moves the line point by \((j,\lambda j)\), \((-j,0)\) or \((0,-\lambda j)\)
(as in R067, family A): never from the diagonal to the diagonal. \(\square\)

So the two \(\varepsilon=1\) families of section 100 are exactly these, and they never give two rows, for any \(\lambda\).

**Verification** (`r450.py`, `r450_results.txt`): for all \(k\), all \(x,y,d\), all six group permutations, the computed
units equal \(\{K_0\}\cup\{D_d:k=d\}\cup\{D_{d/2}:k=-d/2\}\): \(p=7\) (\(\lambda=2,3\)) 10 584 each, \(p=11\) (\(\lambda=2,3\)) 72 600
each, no mismatch; no configuration with two unit rows (also for \(\lambda=2\)).

**State of \((|\sigma|,|L|)=(1,2)\).** All second units found in the exhaustive data (four families) are now explained
by proved lemmas (section 102 for \(\varepsilon=0\), R069 for \(\varepsilon=1\)). Still missing for a theorem: that no other
combination (across \(t\)-groups, several coefficients) produces a unit, i.e. the uniqueness part.

## 104. Manuscript: R068 and R069; plan for the uniqueness step (round 450)

`papers/upper_bounds_Qp.tex` Section 5: new paragraph "Two further monomials \(sl\)" stating the support
lemma (R068), the \(S\)-group lemma (R069) and the exhaustive \(|L|=2\) data (four families; uniqueness verified,
not proved). PDF rebuilt (8 pages, no errors).

**Uniqueness, the missing step for \((|\sigma|,|L|)=(1,2)\).** A unit is a sum of an \(X\)-, a \(Y\)- and an \(S\)-group output. By
R068 (and its two exceptional cases \(L_X=\emptyset\), \(L_X=\{x-e\}\)) the \(X\)- and \(Y\)-group solution spaces are spanned by
vectors supported on points \((u,v)\) with \(u\in x+\mathbb Z e\cup L_X+\mathbb Z e\), \(v\in y+\mathbb Z c\cup L_Y+\mathbb Z c\), with bounded offsets,
except the chain vector, which has \(p-1\) points on one line. So the unit structure depends only on the
coincidence type of these offsets (which of \(l_i=x+ke\), \(l_i-l_j=ke\), \(|k|\le3\), hold), provided \(p\) is large enough
that offsets in \([-6,6]\) are distinct (\(p\ge13\)). The \(S\)-group needs a support lemma of its own for \(\varepsilon=1\)
and general \(L\) (R069 covers only \(L=\{g^kx,g^ky\}\)). With both lemmas, the exhaustive runs at a prime realizing
every type would complete the proof; this requires \(p\ge17\) for a generic pair, beyond the present
exhaustive range. Not done.

## 105. R070: S-group support lemma for eps = 1 and any L (round 451)

Setting: \(P'=s(x+y)\), \(P=\sigma(x+y)+sL+xy\), \(\sigma=g^ds\), \(L=L_X\cup L_Y\) arbitrary. Index \(S\)-variables by \(j\) (\(g^js\)), and put
\(K_X=\{k\ne0:\ g^kx\in L_X\}\), \(K_Y=\{k\ne0:\ g^ky\in L_Y\}\). As in R069, with the single \(X\)- (resp. \(Y\)-) variable moved to \(x\) (resp. \(y\)),
\(S^2X\) classes are pairs of \(S\)-indices: \(\alpha_t\{t,0\}\), \(\gamma_t\{t,d\}\) (\(t\ne d\)), \(\gamma_t\{t-k,-k\}\) (\(t\ne0\), \(k\in K_X\)); the \(S^2Y\) equation is
the same with \(K_Y\). The \(yzw\)-part of a solution is \(\sum_t\gamma_tD_t\), \(D_t=[g^ts\,xy]\).

**Lemma R070.** (a) \(\gamma_k=0\) for every \(k\in K_X\,\triangle\,K_Y\). (b) If \(-d\notin K_X\cup K_Y\) (no coupling), then
\(\operatorname{supp}\gamma\subseteq\{0,d\}\cup-(K_X\cap K_Y)\); in particular the \(S\)-group contributes at most \(2+|K_X\cap K_Y|\) points \(D_t\).

*Proof.* (a) Pairs through 0 in the \(S^2X\) equation give \(\alpha_u=[u=d]\gamma_0+\sum_{k\in K_X}[u=-k]\gamma_k\) (the pair \(\{t-k,-k\}\) contains
0 only for \(t=k\)); the \(S^2Y\) equation gives the same with \(K_Y\). Comparing at \(u=-k\) gives \(\gamma_k=0\) for \(k\) in exactly
one of \(K_X,K_Y\). (b) For \(u\notin\{0,d\}\) the pair \(\{u,d\}\) in the \(S^2X\) equation occurs in \(\gamma_u\{u,d\}\) and in \(\gamma_t\{t-k,-k\}\)
only if \(-k=d\) (excluded) or \(-k=u\), \(t=d+k=d-u\). So \(\gamma_u=[-u\in K_X]\gamma_{d-u}\), and likewise \(\gamma_u=[-u\in K_Y]\gamma_{d-u}\). Hence
\(\gamma_u=0\) unless \(-u\in K_X\cap K_Y\). \(\square\)

Together with R068 (\(X\)-, \(Y\)-groups, \(\varepsilon=0\)) this bounds every group's contribution by an explicit finite
set of points in the uncoupled case; the coupled cases (\(g^{-d}x\in L\) or \(g^{-d}y\in L\)) are the chains seen
throughout (sections 81, 82, 98).

**Verification** (`r451.py`, `r451_results.txt`): exact kernel support of the \(S\)-group generators, random \(L_X,L_Y\)
of size 0 to 3 (not both empty), all six permutations, all \(d\), 40 samples each: (a) (checked for \(k\ne d\))
1 350 (\(p=7\)) and 2 256 (\(p=11\)) instances per \(\lambda\in\{2,3\}\), (b) 730 to 1 581 uncoupled instances per run; no violation.

## 106. R071: the mixed case |sigma| = 1, |L| = 2 (round 452)

**Theorem R071.** Let \(P'=s(x+y)\), \(P=\sigma(x+y)+sL+\varepsilon xy\) with \(\sigma=g^ds\), \(|L|=2\), \(p\ge7\), \(\lambda\notin\{0,1\}\). The \(yzw\)-span has
the unit \(K_0\), and a second unit exactly in the four families of section 100:
\(\varepsilon=0\), \(L=\{g^{-d}a,g^{-2d}a\}\) (\(a\in\{x,y\}\)), unit \((x-2e,y-c)\) resp. \((x-e,y-2c)\); \(\varepsilon=1\), \(L=\{g^dx,g^dy\}\), unit \(D_d\);
\(\varepsilon=1\), \(L=\{g^{-d/2}x,g^{-d/2}y\}\), unit \(D_{d/2}\). Hence at most 1 row for non-harmonic \(\lambda\), at most 2 for harmonic \(\lambda\).

[Auditor note, 2026-12-04, run 31: the proof below assumes \(x,y\notin L\). For \(L=\{x,y\}\) there is a second unit
\([\sigma xy]\) outside the four families; the row bound holds for every 2-subset \(L\) of \(X\cup Y\). Proofs of the cases with
\(x\) or \(y\) in \(L\), and of one subcase missing below (\(l=x-e\), \(m\ne y-c\), after the chain is discarded): "Auditor
revision (run 31)" at the end of the file.]

*Proof.* Groups of \(t\) decouple (section 98). Notation \((u,v)=[s\,u\,v]\).

\(\varepsilon=1\). In the \(X\)-group the \(X^2Y\) classes \([txy]\) are distinct, so \(\gamma_t=0\) for \(t\ne x\), and the group gives \(K_0\) and
\(W=(x-e,y-c)+\sum_{l\in L_X}(l,y)+\sum_{m\in L_Y}(x,m)\); the \(Y\)-group gives the same. The \(S\)-group gives \(\sum_{t\in T}D_t\) for its
solutions \(T\) (R069, R070). The non-\(D\) part of \(W\) has weight \(|L|=2\) and no \(D_t\) meets it (a \(D_t\), \(t\ne0\), moves both
coordinates of \(K_0\)), so a unit has no \(W\) and is a single \(D_t\) with \(\delta_t\) a solution. As in R069: \(\delta_d\) needs every
pair \(\{d-k,-k\}\) (\(k\in K_X\), resp. \(K_Y\)) to pass through 0 and the two \(\alpha\)'s to agree, so \(K_X=K_Y=\{d\}\); \(\delta_t\) (\(t\ne0,d\))
needs \(\{t,d\}=\{t-k,-k\}\) for some \(k\) and all other pairs to vanish, so \(t=d/2\), \(K_X=K_Y=\{-d/2\}\) (or \(\{\pm d/2\}\), impossible
for \(|L|=2\) with agreeing \(\alpha\)). The units \(D_j\) are never rows together with \(K_0\) (R069).

\(\varepsilon=0\), \((|L_X|,|L_Y|)=(2,0)\) (and symmetrically \((0,2)\)). The \(Y\)-group (as in R067 with \(L_Y=\emptyset\)) gives \(K_0\),
\(W=(x-e,y-c)+(l_1,y)+(l_2,y)\) and \(Z=(x,y-c)+(x-e,y)+(l_1,y+c)+(l_2,y+c)\). By R068 the remaining \(X\)-group vectors are
\(Q=\sum_{t\in T'}(t-e,y-c)+\gamma_{x+e}(x-e,y)\), \(T'\subseteq T^*\). In a unit: \(Z\) is absent (its row \(y+c\) has two points and
nothing else reaches that row); \(W\) is absent (its row-\(y\) part \((l_1,y)+(l_2,y)\) can lose at most the point \(x-e\) through
\(Q\), and then \(x+e\in T'\) puts \((x,y-c)\) into row \(y-c\) together with \((x-e,y-c)\), which only \(t=x\) could cancel). So the
unit is \(K_0\) or a \(Q\) with \(\gamma_{x+e}=0\), \(|T'|=1\): a single \(\gamma_t\) whose \(X^2S\) pairs \(\{t-e,x-e\}\), \(\{t,l\}\) cancel among
themselves, which forces \(t=l_1=x-e\), \(l_2=x-2e\) (section 102).

\(\varepsilon=0\), \((1,1)\): \(L_X=\{l\}\), \(L_Y=\{m\}\). The \(X\)-group is that of R067 (\(L_Y\) does not enter the equations), now with the
extra outputs \((t,m)\); the \(Y\)-group is symmetric. Spans: \(K_0\), \(W=(x-e,y-c)+(x,m)+(l,y)\), plus \(V_X=(x,y-c)+(x+e,m)+(x-e,y)\) if
\(l=x+e\), \(U_X=(x-2e,y-c)+(x-e,m)\) if \(l=x-2e\), the chain \(C_X=\sum_{t\ne x}[(t-e,y-c)+(t,m)]+(x-e,y)\) if \(l=x-e\), and the
\(Y\)-analogues \(V_Y,U_Y,C_Y\). *Chains:* if \(l=x-e\), \(m\ne y-c\), then \(C_X\) has \(p-1\) points in row \(m\), all other generators
at most 2 there, so \(C_X\) is not in a unit (\(p\ge5\)); if \(l=x-e\), \(m=y-c\), the chains telescope to \(C_X=C_Y=W\). *No chains:* the
nine type combinations \(\{\text{generic},x+e,x-2e\}\times\{\text{generic},y+c,y-2c\}\) are finite symbolic configurations (points
\(x+ke\), \(y+kc\), \(|k|\le2\), and a generic \(l,m\), distinct for \(p\ge7\)); `r452.py` enumerates all subsets: the only unit is \(K_0\).

*Rows:* the \(\varepsilon=0\) second unit is \(K_0\) moved by \((-2d,-d)\) on \((X,Y)\) (or \((-d,-2d)\)): diagonal-preserving only for
harmonic \(\lambda\) (section 98). \(\square\)

**Verification.** `r452b.py`: the \((1,1)\), \(\varepsilon=0\) spans above (chains included) equal the computed spans in every
configuration: \(p=7\) all permutations (\(\lambda=2,3\)): 63 504 each; \(p=11\) one permutation each (\(\lambda=3\): perm 0, \(\lambda=2\):
perm 4): 121 000 each; no mismatch. `r452.py`: symbolic unit enumeration (output "ALL ONLY K0"). Consistent with the
exhaustive data of sections 99, 100, 102 (\(p=7,11,13\)). Results in `r452_results.txt`.

## 107. Wrap-up: manuscript and open-problems status (round 453)

`papers/upper_bounds_Qp.tex` Section 5: the sentence "verified but not proved" for \(|L|=2\) is replaced by the
\(S\)-group support lemma (R070) and Theorem `thm:mixed2` (R071) with a proof sketch; PDF rebuilt (8 pages, no
errors). `OPEN_PROBLEMS.md`, three-rows conjecture: a single-product status note (R059, R061 to R071).

**Single-product picture.** For one orbit product the bound "\(\le3\) rows, \(\le2\) for non-harmonic \(\lambda\)" is proved for
monomial \(P'\); for the binomial \(P'=s(x+y)\) the normal forms with \(\sigma=\emptyset\), \(2\le|\sigma|\le p-2\), and \(|\sigma|=1\), \(|L|\le2\) give
at most 1 row (non-harmonic) or 2 (harmonic). Open: \(|\sigma|=1\), \(|L|\ge3\) (R068 and R070 reduce it to coincidence types;
the coupled chains remain), and the multi-product conjecture.

## 108. The case |sigma| = 1, |L| = 3: data (round 454)

`r453.py` (r447 with \(|L|=3\); exhaustive, all six group permutations, \(s\) at index 0, \(\varepsilon\in\{0,1\}\), \(p=7\)):

| \(\lambda\) | configurations | max units | max unit rows | two-unit configurations |
|---|---|---|---|---|
| 3 | 776 160 | 2 | 1 | 3 528 |
| 2 | 776 160 | 2 | **1** | 3 528 |

So at \(|L|=3\) even the harmonic \(\lambda=2\) gives at most one row (at \(p=7\)). `r453b.py` (histogram of the two-unit
configurations, permutation 0, \(\lambda=3\)): exactly two families, each with \(p^2(p-1)=294\) members, both with \(\varepsilon=0\):
\[L=\{g^{-d}x,\ g^{-2d}x,\ g^{-2d}y\}\quad\text{and}\quad L=\{g^{-d}y,\ g^{-2d}y,\ g^{-2d}x\}.\]
No \(\varepsilon=1\) family survives (consistent with R070: for \(|L|=3\), \(K_X\neq K_Y\) and the \(\triangle\)-part kills the
translate solutions). The pattern continues: second units only from chain-completing configurations
around \(g^{-d}a\). Two-unit count \(3528=6\cdot2\cdot(p-1)p^2\). Results in `r453_results.txt`, `r453b_results.txt`.
No proof attempted.

## 109. |L| = 3 family explained; |L| = 4 data; conjecture (round 455)

**The \(|L|=3\) family (proved that it gives the unit \([\sigma xy]\)).** Let \(\varepsilon=0\), \(L_X=\{x-e,x-2e\}\), \(L_Y=\{y-2c\}\). In the \(X\)-group
the single generator \((x-e)\cdot P\) has self-cancelling \(X^2S\) pairs (section 102) and \(yzw\)-output
\((x-2e,y-c)+(x-e,y-2c)\) (the second point from \(m=y-2c\in L_Y\)). In the \(Y\)-group the single generator \((y-c)\cdot P\) has
self-cancelling \(Y^2S\) pairs (type \(-2c\) of R067: \(\{y-2c,y-c\}+\{y-c,m\}=0\)), with output
\((x-e,y-2c)+(x-e,y-c)+(x-2e,y-c)\) (the last two from \(L_X\)). Their sum is the single point \((x-e,y-c)=[\sigma xy]=D_d\), which moves only
the \(S\)-variable of \(K_0\); so it is never a row together with \(K_0\) (R069), for every \(\lambda\). This matches `r455.py`:
in all 588 two-unit configurations (\(p=7\), \(\lambda=3\), permutation 0) the second unit is \([\sigma xy]\).

**\(|L|=4\)** (`r455.py`, \(p=7\), \(\lambda=2\), permutation 0, exhaustive): at most 2 units, **at most 1 unit row**; the only
two-unit family is \(\varepsilon=1\), \(L=\{g^{\pm d/2}x,\ g^{\pm d/2}y\}\) (\(k\in\{3,4\}=\{-1/2,1/2\}\) at \(p=7\); 294 configurations),
with a second unit other than \([\sigma xy]\) (by R070 it is one of \(D_{\pm d/2}\), again an \(S\)-move of \(K_0\)).

**Conjecture (single product, \(|\sigma|=1\)).** For \(|L|\ge3\) the product covers at most one row for every \(\lambda\); every
second unit is an \(S\)-move \(D_j\) of \(K_0\). Evidence: \(|L|=3\) at \(p=7\) (all permutations, section 108), \(|L|=4\) at \(p=7\)
(one permutation), and the two explicit families above. Results in `r455_results.txt`.

[Auditor note, 2026-12-05, run 32: the conjecture needs the hypothesis \(x,y\notin L\) (all the data have it). As worded
it is false: \(\varepsilon=0\), \(L=\{x,y,g^{-2d}x\}\) has two rows for harmonic \(\lambda\), because \(P+P'\) is the form with
\(L\,\triangle\,\{x,y\}=\{g^{-2d}x\}\) (R067). See "Auditor revision (run 32)" at the end of the file.]

## 110. R072: singleton solutions of one group (round 456)

Setting of R068 (\(\varepsilon=0\), any \(L\)). Call \(t\ne x\) a *singleton* of the \(X\)-group if \(\gamma=\delta_t\) (with \(\gamma_x=0\)) plus some \(\alpha\) has
vanishing \(X^2S\) part.

**Lemma R072.** \(t\) is a singleton iff \(t=x-e\) and \(L_X\in\{\{x-2e\},\{x-e,x-2e\}\}\), or \(t=x+e\) and \(L_X\in\{\emptyset,\{x+e\}\}\). The
\(yzw\)-output of the first is \((x-2e,y-c)+\sum_{m\in L_Y}(x-e,m)\); of the second (with \(\alpha_{x-e}=1\)) it is
\((x,y-c)+(x-e,y)+\sum_{m\in L_Y}(x+e,m)\).

[Auditor note, 2026-12-05, run 32: lemma and proof need \(x\notin L_X\). With \(x\in L_X\) the lemma is false, for example
\(L_X=\{x\}\) (singleton \(t=x+e\)) or \(L_X=\{x,x-2e\}\) (singleton \(t=x-e\)); it holds with \(L_X\setminus\{x\}\) in place of \(L_X\).
See "Auditor revision (run 32)" at the end of the file.]

*Proof.* The \(X^2S\) pairs of \(t\cdot P\) are \(\{t-e,x-e\}\) and \(\{t,l\}\), \(l\in L_X\setminus\{t\}\) (pairwise distinct); \(\alpha\) cancels exactly
the pairs through \(x\), and only \(\{t-e,x-e\}\) can pass through \(x\) (iff \(t=x+e\)). If \(t\ne x+e\), all pairs must cancel
among themselves, so \(\{t-e,x-e\}=\{t,l\}\) for one \(l\) and there is no other pair: \(t=x-e\), \(l=x-2e\),
\(L_X\setminus\{x-e\}=\{x-2e\}\). If \(t=x+e\), \(\alpha_{x-e}\) cancels \(\{x,x-e\}\) and the pairs \(\{x+e,l\}\) must vanish:
\(L_X\subseteq\{x+e\}\). \(\square\)

**Consequence for the conjecture of section 109.** For \(|L|\ge3\) with \(L_X\in\{\{x-2e\},\{x-e,x-2e\}\}\) we have \(L_Y\ne\emptyset\), so the
singleton output has weight \(1+|L_Y|\ge2\): the R067/R071 unit \((x-2e,y-c)\) is no longer produced by one generator.
It can only reappear through cancellation with other groups, which in the observed \(|L|=3\) family
(section 109) yields \([\sigma xy]\) instead, an \(S\)-move that is never a second row. A full proof still needs the
non-singleton combinations.

**Verification** (`r456.py`, `r456_results.txt`): singleton sets computed exactly versus the lemma, all \(L_X\) of
size \(\le3\), random \(L_Y\), all permutations and \(d\): \(p=7\), \(\lambda=3\): 1 512 of 1 512; \(p=11\), \(\lambda=2\): 10 560 of 10 560.

## 111. |L| = 3 at p = 11 (round 457, data)

Symmetry used: for a group assignment with \(S\) the \(y\)-group, the row shift (\(z,w\) indices \(+r\), \(y\) fixed) commutes
with \(g\), maps rows to rows and fixes \(s\); so besides \(s\) at index 0 the variable \(x\) can be put at index 0.
`r457.py` (r447x with \(|L|=3\)), \(p=11\), \(\varepsilon\in\{0,1\}\), permutations 0 and 1 (the two with \(S\) the \(y\)-group), \(x\) at
index 0, all \(y,d,L\): 250 800 configurations per run.

| \(\lambda\) | permutation | max units | max unit rows | two-unit configurations |
|---|---|---|---|---|
| 3 | 0, 1 | 2 | 1 | 220 each |
| 2 | 0, 1 | 2 | **1** | 220 each |

\(220=2(p-1)p\), the two \(\varepsilon=0\) families of section 108 with \(x\) fixed. So the conjecture "\(|\sigma|=1\), \(|L|\ge3\): at most one
row for every \(\lambda\)" holds exhaustively at \(p=7\) (\(|L|=3\), all permutations) and at \(p=11\) (\(|L|=3\), the two
permutations with \(S=y\)-group). Recorded in OPEN_PROBLEMS.md. Results in `r457_results.txt`.

## 112. |sigma| = 2 with |L| = 1, 2: data (round 458)

`r458.py`: exhaustive mixed normal forms with \(|\sigma|=2\) (\(s\) at index 0; all pairs \(\sigma\subset S\setminus\{s\}\)), \(|L|\in\{1,2\}\),
\(\varepsilon\in\{0,1\}\); \(p=7\) all six assignments, \(p=11\) one assignment with \(S\) the \(y\)-group and \(x\) at index 0 (row shift).

| \(|L|\) | \(p\) | \(\lambda\) | configurations | max units | max unit rows |
|---|---|---|---|---|---|
| 1 | 7 | 2, 3 | 105 840 | **1** | 1 |
| 1 | 11 | 2, 3 | 19 800 | **1** | 1 |
| 2 | 7 | 2, 3 | 582 120 | 2 | 1 |
| 2 | 11 | 2, 3 | 188 100 | 2 | 1 |

So \(|\sigma|=2\), \(|L|=1\): the only unit is \(K_0\) (as for \(|\sigma|\ge2\), \(L=\emptyset\), R065); \(|L|=2\): a second unit occurs (1 764
configurations at \(p=7\), 110 at \(p=11\) with \(x\) fixed) but **never two rows**, for \(\lambda=2\) as well. Together with sections
96 to 111, every mixed normal form tested beyond \(|\sigma|=1\), \(|L|\le2\) covers at most one row for every \(\lambda\); the
harmonic second row appears only in R067 and R071. Results in `r458_results.txt`.

## 113. R073: group lemmas for |sigma| = 2, |L| = 1 (round 459)

Setting: \(P'=s(x+y)\), \(P=\sigma_1(x+y)+\sigma_2(x+y)+sl\), \(\sigma_i=g^{d_i}s\) (\(d_1\ne d_2\), both \(\ne0\)), \(l\in X\), \(\varepsilon=0\); \(e_i,c_i\) the \(X\)-, \(Y\)-shifts of \(g^{d_i}\).

**Lemma R073.** (a) The \(Y\)-group contributes exactly \(\langle K_0,B\rangle\), \(B=[\sigma_1xy]+[\sigma_2xy]+[sly]\).
(b) If \(l\notin\{x-e_1,x-e_2\}\), every \(X\)-group combination with vanishing \(X^2S\) part has
\(\operatorname{supp}\gamma\setminus\{x\}\subseteq V\cap(V+e_1)\cap(V+e_2)\), \(V=\{x,x-e_1,x-e_2,l\}\).

*Proof.* (a) \(Y^2S\) pairs (with \(S\)-variable normalized to \(s\)): \(\alpha_t\{t,y\}\) and \(\beta_t\{t-c_i,y-c_i\}\) (\(t\ne y\), \(i=1,2\)); \(L_Y=\emptyset\).
Pairs through \(y\) give \(\alpha_{y-c_i}=\beta_{y+c_i}\). A pair \(\{u,y-c_1\}\) with \(u\notin\{y,y-c_1,y-c_2\}\) occurs only in \(\beta_{u+c_1}\) (the
\(i=2\) terms through \(y-c_1\) are \(\{y-c_1,y-c_2\}\)), so \(\beta_t=0\) unless \(t-c_1\in\{y,y-c_1,y-c_2\}\), and likewise for \(c_2\). The
intersection of \(\{y+c_1,y,y+c_1-c_2\}\) and \(\{y+c_2,y,y+c_2-c_1\}\) is \(\{y\}\), plus \(y+c_1\) if \(c_2=2c_1\) (or \(y+c_2\) if \(c_1=2c_2\)). In
that special case \(\beta_{y+c_1}\) has the pair \(\{y-c_1,y-2c_1\}\) (\(i=2\)), which only \(\beta_{y-c_1}=0\) could cancel; so \(\beta_{y+c_1}=0\). Hence only
\(\beta_y\) (pure \(yzw\), output \(B\)) and \(y\cdot P'=K_0\) survive. (b) For \(u\notin V\) the pairs \(\{u,x-e_i\}\) occur only in \(\gamma_{u+e_i}\), and \(\{u,l\}\)
only in \(\gamma_u\) (since \(l\ne x-e_i\)); so \(\gamma_u=0\) and \(\gamma_{u+e_i}=0\) for \(u\notin V\). \(\square\)

So for \(|\sigma|=2\), \(|L|=1\) everything reduces to finitely many coincidence types of \(l\) relative to \(x\pm e_i\), as in R068.
The exhaustive data of section 112 (only \(K_0\)) is the target; the type enumeration is not written.

**Verification** (`r459.py`, `r459_results.txt`): (a) computed \(Y\)-group \(yzw\)-span versus \(\langle K_0,B\rangle\), (b) exact \(X\)-kernel
support versus the bound, all permutations, all pairs \(d_1<d_2\), all \(x,l\): \(p=7\), \(\lambda=3\): (a) 3 780, (b) 2 520 cases;
\(p=11\), \(\lambda=2\): (a) 29 700, (b) 23 760 cases; no failure.

## 114. R074: |sigma| = 2 with L in one group (round 460)

**Theorem R074.** Let \(P'=s(x+y)\), \(P=\sigma_1(x+y)+\sigma_2(x+y)+sL+\varepsilon xy\) with \(\sigma_i=g^{d_i}s\) distinct, \(\emptyset\ne L\subseteq X\) (or \(\subseteq Y\)).
If \(\varepsilon=0\), or \(\varepsilon=1\) and \(|L|=1\), the only \(yzw\) unit vector of the span is \(K_0\). In particular \(|\sigma|=2\), \(|L|=1\) gives
**at most one row for every \(\lambda\)**.

*Proof.* \(\varepsilon=0\). The \(S\)-group has no \(yzw\) output. The \(Y\)-group gives \(\langle K_0,B\rangle\), \(B=\sum_i[\sigma_ixy]+\sum_{l\in L}[sly]\) (R073(a); its
proof uses only \(L_Y=\emptyset\)). In the \(X\)-group, \(t\cdot P\) has \(yzw\)-output \(\sum_i(t-e_i,\,y-c_i)\) (no \(L_Y\)), \(t\cdot P'\) has \((t,y)\). Write
\(\Gamma=\operatorname{supp}\gamma\) and let \(b\) be the coefficient of \(B\). In rows \(y-c_1\) and \(y-c_2\) (distinct, and different from \(y\)) a
combination has the points \((\Gamma\triangle b\{x\})-e_1\) and \((\Gamma\triangle b\{x\})-e_2\), two sets of the same size. A unit therefore has
\(\Gamma=b\{x\}\). The \(X^2S\) pairs through \(x\) determine \(\alpha\) from \(\gamma\) (\(\alpha\) alone gives the distinct pairs \(\{t,x\}\)), so the
\(X\)-part is \(b\) times the solution \(\gamma=\delta_x\), \(\alpha=\mathbf 1_L\), whose output is \(\sum_i(x-e_i,y-c_i)+\sum_{l\in L}(l,y)=B\). Hence the
combination is \(aK_0+bB+bB=aK_0\).
\(\varepsilon=1\), \(L=\{l\}\), \(l=g^kx\). The distinct \(X^2Y\) classes \([txy]\) force \(\gamma_t=0\) for \(t\in X\setminus\{x\}\), and likewise in \(Y\); both groups give
\(\langle K_0,B\rangle\). In the \(S\)-group (indices \(j\) of \(g^js\)) the \(S^2Y\) pairs are \(\alpha_t\{t,0\}\), \(\gamma_t\{t,d_i\}\); pairs through 0 give \(\alpha_{d_i}=\gamma_0\), a pair
\(\{u,d_1\}\), \(u\notin\{0,d_1,d_2\}\), occurs only in \(\gamma_u\), and \(\{d_1,d_2\}\) gives \(\gamma_{d_1}=\gamma_{d_2}\). The \(S^2X\) equation has in addition
\(\gamma_t\{t-k,-k\}\); with the common part already zero it reduces to \(\gamma_{d_1}(\{d_1-k,-k\}+\{d_2-k,-k\})=0\), so \(\gamma_{d_1}=0\). The \(S\)-group
gives only \(D_0=K_0\). The span is \(\langle K_0,B\rangle\), and \(B\) has the point \((l,y)\) besides \(D_{d_1},D_{d_2}\): no unit other than \(K_0\). \(\square\)

**Correction to section 113.** R073(b) is not needed. A first version of the checker also asserted that for \(\varepsilon=0\)
the span equals \(\langle K_0,B\rangle\); this is false: 87 of 2 160 cases at \(p=7\) have a third dimension, coming from other
\(X\)-group solutions. The proof above uses only the row-count argument, which does not depend on that.

**Verification** (`r460.py`, `r460_results.txt`): units equal \(\{K_0\}\) (\(\varepsilon=0\), \(|L|=1,2,3\); \(\varepsilon=1\), \(|L|=1\)), and for
\(\varepsilon=1\), \(|L|=1\) the span is \(\langle K_0,B\rangle\): all permutations, all pairs \(d_1<d_2\), 6 random \((x,y,L)\) each: \(p=7\)
(\(\lambda=2,3\)): 2 160 cases each, \(p=11\) (\(\lambda=2\)): 6 480 cases; no violation. Consistent with section 112.

## 115. |sigma| = k >= 2, L in one group: reduction to a Y-group condition (round 461)

Setting: \(\sigma_i=g^{d_i}s\) (\(i=1..k\), distinct), \(\emptyset\ne L\subseteq X\), \(\varepsilon=0\); \(c_i\) the \(Y\)-shift of \(g^{d_i}\).

**Lemma R075 (Y-group structure).** Let \(B'\subseteq\mathbb Z_p\setminus\{0\}\) be the set of \(\tau\) with \(\beta_{y+\tau}=1\) in a \(Y\)-group combination with vanishing \(Y^2S\)
part, \(Z_0=\{0,-c_1,\dots,-c_k\}\). Then \(B'\subseteq T:=\bigcap_i(Z_0+c_i)\setminus\{0\}\), and for all \(i\ne j\): \([c_i-c_j\in B']=[c_j-c_i\in B']\); \(\alpha\) is
determined by \(B'\) (\(\alpha_{y-c_i}=[c_i\in B']\)). Conversely every such \(B'\) is a solution.
*Proof.* The \(Y^2S\) part is a sum of stars: centre \(y\) with leaves \(\operatorname{supp}\alpha\), and centre \(y-c_i\) with leaves \(B-c_i\) (\(B=y+B'\)); the centres are
distinct. An edge from \(y-c_i\) to a non-centre lies in one star only, so \(B-c_i\subseteq\) centres, i.e. \(B'\subseteq Z_0+c_i\). The edge
\(\{y,y-c_i\}\) fixes \(\alpha_{y-c_i}\), and the edge \(\{y-c_i,y-c_j\}\) lies in star \(i\) iff \(c_i-c_j\in B'\) and in star \(j\) iff \(c_j-c_i\in B'\). \(\square\)

For generic \(d_i\) (no relation \(c_i\in\{c_m,\ c_m-c_n\}\) shifts) \(T=\emptyset\); for \(k=2\), \(T\subseteq\{c_1\}\) or \(\{c_2\}\) and the symmetry condition
forces \(B'=\emptyset\) (this is R073(a)).

**Proposition (conditional).** If \(B'=\emptyset\) is the only solution (equivalently the \(Y\)-group contributes \(\langle K_0,B\rangle\),
\(B=\sum_i[\sigma_ixy]+\sum_{l\in L}[sly]\)), then \(K_0\) is the only unit. *Proof:* the row-count argument of R074 with \(k\ge2\) rows
\(y-c_i\), each carrying the translate \((\Gamma\triangle b\{x\})-e_i\). \(\square\)

**Data** (`r461.py`, `r461_results.txt`): \(k=2,3,4\), random \(d_i\), \(x,y\), \(L\subseteq X\) of size 1 to 3, all permutations, 60 samples per
\((\text{permutation},k)\): at \(p=7\) (\(\lambda=3\)), \(p=11\) (\(\lambda=2\)), \(p=13\) (\(\lambda=3\)), 1 080 samples each: the \(Y\)-group span is \(\langle K_0,B\rangle\) and
the only unit is \(K_0\) in every sample. Whether \(B'=\emptyset\) always (for \(k\ge3\) the set \(T\) can contain \(\pm(c_i-c_j)\) in
principle) is open; the data suggest yes.

## 116. R076: the Y-group condition always holds; |sigma| = k with L in one group (round 462)

**Lemma.** In R075, if \(2\le k\le p-2\), the only solution is \(B'=\emptyset\).
*Proof.* Let \(C=\{c_1,\dots,c_k\}\), \(C'=C\cup\{0\}\). \(\tau\in T\) iff \(c_i-\tau\in C'\) for all \(i\), i.e. \(C-\tau\subseteq C'\). Since \(k\ge2\), every
\(\tau\in T\) is a difference \(c_i-c_j\) (otherwise \(\tau=c_i\) for all \(i\)), so the symmetry condition makes \(B'\) closed under
\(\tau\mapsto-\tau\). Suppose \(\tau,-\tau\in T\): \(C-\tau\subseteq C'\) and \(C+\tau\subseteq C'\). Walk from any \(c\in C\) forward (\(+\tau\)): each step from an
element of \(C\) lands in \(C'\), and the walk cannot stay in \(C\) forever (translation by \(\tau\) is one \(p\)-cycle and \(0\notin C\)), so it
reaches 0 through elements of \(C\). Likewise backward. Hence the whole cycle minus 0 lies in \(C\), \(k=p-1\). So for \(k\le p-2\)
no \(\tau\) has \(\pm\tau\in T\), and \(B'=\emptyset\). \(\square\)

**Theorem R076.** Let \(P'=s(x+y)\), \(P=\sum_{i=1}^k\sigma_i(x+y)+sL\) with \(2\le k\le p-2\) distinct \(\sigma_i=g^{d_i}s\), \(\emptyset\ne L\subseteq X\) (or \(\subseteq Y\)),
\(\varepsilon=0\). Then \(K_0\) is the only \(yzw\) unit vector of the span; the product covers at most one row for every \(\lambda\).
*Proof.* By the lemma and R075 the \(Y\)-group contributes \(\langle K_0,B\rangle\); the conditional proposition of section 115 (row
count over the \(k\ge2\) rows \(y-c_i\)) applies. \(\square\)

This extends R074 (\(k=2\)) and complements R065 (\(L=\emptyset\)).

**Check** (`r462.py`, `r462_results.txt`): exhaustive over all \(k\)-subsets \(C\subseteq\mathbb Z_p^*\), \(k=3,4,5\), \(p=7,11,13,17\), and all subsets
\(B'\subseteq T\): no nonempty solution; in fact \(|T|\le1\) throughout. With `r461.py` (spans, units; \(k\le4\)) this calibrates the lemma.


## Auditor revision (2026-12-04, second AI audit, run 19): sections 1 to 4

Scope: sections 1 to 4 only (the rest of this file is not yet audited).
No statement was changed. Two MINOR points; details in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.

1. (Section 1, "Hence: if every orbit can cover m rows with k products,
   then sigma(Q_p) <= kp ceil(p/m) + (9p-3)/2".) The hypothesis is
   informal. What the argument proves is: if row sets R_1, ..., R_c cover
   F_p and each R_i admits a k-product orbit gadget, then
   sigma(Q_p) <= kpc + (9p-3)/2. (Make the cover a partition by setting
   x_a = 0 in a gadget for the rows a it should not cover; this is a
   substitution in an identity, and for k = 1 it is also the independence
   of rows in the criterion.) The number c = ceil(p/m) is available when
   the R_i can be taken to be translates of one set that tile up to one
   incomplete piece, for example arithmetic progressions as in LB34: the
   row translation (a,b) -> (a+c,b) (x_a -> x_{a+c}, z -> z_{+c},
   w -> w_{+c}, y fixed) is a symmetry of Q_p commuting with g. For an
   arbitrary m-set of rows, ceil(p/m) translates need not cover F_p. The
   later sections use explicit packings, so nothing depends on the informal
   wording.

2. (Section 4, table.) The columns "pairs" and "valid" count the tuples
   enumerated by r351.c, not distinct pairs (P, P'): P' is formed as
   m_1 + S (sum over F_2) with m_1 one of the 15 orbit representatives and
   S any set of at most KP - 1 of the 75 monomials, m_1 itself allowed. So
   a P' is listed once for each of its monomials that is a representative,
   and S containing m_1 gives a smaller P', including P' = 0 when KP = 2
   (15 x 1,285,825 = 19,287,375 of the 19,621,035 "valid" tuples of the
   second row have P' = 0; they are valid trivially). The enumeration is a
   superset of all pairs with 1 <= |P'| <= KP, |P| <= KQ up to translation,
   so the conclusion "no pair covers four rows" is unaffected. The column
   "pairs" equals 15 (1 + 75 + ... + C(75, KP-1)) (C(75,1) + ... +
   C(75, KQ)) in all three rows (checked by hand).

Reproduced: the Proposition, by full expansion of sum_j g^j(A) g^j(B) on
300 random valid pairs at p = 5, on the LB34 gadget and on the gadget of
section 2; dim I_2 = (9p-3)/2 for p = 3, 5, 7, 11; an independent
implementation of the criterion agrees with r351.c on the complete
enumerations (KP, KQ) = (1, 2) and (2, 2); the second table row was
re-run with the archived r351.c and agrees. NOT reproduced: table rows 1
and 3 (about 3 x 10^9 tuples each), the random and SAT searches of
section 2 (evidence, not proof).
Verdict for sections 1 to 4: second AI audit: no gap found.

## Auditor revision (2026-12-04, second AI audit, run 20): sections 5 to 11

Scope: sections 5 to 11 only (sections 12 onward are not yet audited). No
statement was changed. One MINOR wording point and three remarks; details
in audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.

1. MINOR (section 6, "the per-line dimension seen so far is 2/3, 3/5,
   <= 5/7 of p"). The three numbers are cost / p^2, that is
   (dim U_i + dim V_j) / p for one line of each class, not the dimension of
   one line (which is 1 of 3 at p = 3, and 1 and 2 of 5 at p = 5).

2. Remark (section 5, fields). Over F_2 the statement used later is the
   inequality sigma^H(Q_p) >= R^H_bal / 6 >= min(star over K) / 6: an
   H-invariant decomposition over F_2 stays one over K, with the same
   ranks. Equality R^H_bal = min(star) holds over K only, as section 6
   says. The factor 6 is 3 blocks times rank(T) = 2 (number of products).

3. Remark (section 5, "a translation subgroup of order p fixing a variable
   group"). The reduction is written for the subgroup fixing the x group.
   For the other three groups the same computation gives three parallel
   classes and a target direction which form the same configuration of
   four directions in Z_p^2: the four directions have a harmonic cross
   ratio for lambda = 2, and the Klein four-group, which preserves the
   cross ratio, moves any direction to the target position. So (star) is
   the same problem for all four subgroups (checked by hand for the y
   group: i = r_3, j = 2 r_4 gives e_{i+j} and the classes i, j, 2i + j).

4. Remark (section 11). The hypothesis "pairwise distinct rows" is what
   prevents hub additions of two spokes from cancelling (Z spokes v and -v
   have the same hub additions and the same outer rows). For lambda = 3 a
   perfect packing of Z_p minus {0, gamma} by spoke triples exists at
   p = 11 and p = 17 (gamma = 1) and for no gamma at p = 23 and p = 29
   (exhaustive exact cover); this is why the count at p = 23 is 332
   (six spokes and three monomial rows) and not 286.

Reproduced by independent programs (no SAT solver, archived scripts of
rounds 342 and 356 to 358 not read): the Fourier form of Q_p in
characteristic 2 (p = 3 over F_4, p = 5 over F_16); minimum 6 of the
two-class problem at p = 3 over F_2 and F_4 (exhaustive); at p = 5 over
F_2: no two-class solution with all dimensions one (exhaustive, 31^5
tuples), a two-class solution with dimensions (1, 2), a three-class
solution with 15 lines; the closed form of section 10 by direct expansion
on 3721 triples (lambda, p, gamma) and for lambda = 3, gamma = 1 at all
primes 5 <= p < 200, with negative controls; the criterion statement of
section 9 at the 43 primes 7 <= p <= 199 (rows exactly 0 to 4, each
product alone two rows); the hub-and-spoke identity on 216 random
instances (up to 29 spokes); all numerical bounds quoted in sections 9
and 11. NOT reproduced: the p = 7 and p = 11 data of section 6 (SAT), the
random searches of sections 8 and 11 (evidence, not proof), the 550 third
products of section 11.
Verdict for sections 5 to 11: second AI audit: no gap found.

## Auditor revision (2026-12-04, second AI audit, run 21): sections 12 to 14

No statement was changed. Full record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md,
audit pass 3; script audits/scripts/audit_r034_claude_sec12_14.py.

1. (Section 12, MINOR, wording.) "the true number of corrections is
   about \(1.1p\) to \(1.25p\)" should read "between \(0.9p\) and
   \(1.25p\) for \(p\ge11\)": the table has 12 corrections at \(p=13\)
   (and 4 at \(p=7\)).
2. (Section 14, remark.) In Proposition R044 the hypothesis \(p>N\) is
   not needed, and the constant is \(C=N+hi-lo+9/2\), where \(hi-lo\) is
   the range of the chosen INTEGER representatives of \(R\) (it is not
   determined by \(N\)): when \(hi-lo\ge p\) no copy fits and the bound is
   the trivial one. The spoke parameters are nonzero modulo \(p\) because
   \(t\) and \(v\) are differences of two elements of \(R\); this is the
   fact that makes R041 applicable to a copy.
3. (Sections 12, 13, remark.) All values of R042 and R043 were confirmed
   (stored witnesses multiplied out by an independent verifier; the
   others re-obtained by an independent implementation). The same
   construction with other packings gives 346, 518, 656 products at
   \(p=29,37,41\) (R043: 347, 519, 658); witnesses, literally expanded:
   `audits/witnesses/auditor_lam3_p29_346.json`, `..._p37_518.json`,
   `..._p41_656.json` (format of the repository witness files, accepted
   by `r372.py`). Registry and manuscript tables were not edited by the
   auditor.
4. (Section 14.) Tiles for \(\lambda=3\): existence for
   \(N=5,8,11,17,20,32,44\) and non-existence for
   \(N=14,23,26,29,35,38,41\) confirmed by an exhaustive search; the
   listed tiles \(N=59,68\) verified directly; the translated-copies
   mechanism expanded for \(N=68\) at \(p=307\).

Verdict for sections 12 to 14: second AI audit: no gap found.

## Auditor revision (2026-12-04, second AI audit, run 22): sections 15 to 27

No statement was deleted; four inline annotations marked "[Auditor ...]"
(sections 17, 20, 23, 25). Full record:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, audit pass 4; script
audits/scripts/audit_r034_claude_sec15_27.py.

1. (Section 17, ERROR in a data statement, no consequence.) "for every
   prime \(19\le p\le199\) exactly the four rows" is false at \(p=29\):
   the closed form \(c=\tfrac12\), \(g=-1\), \(e=\tfrac{17}4\) covers the
   five rows \(\{0,3,16,13,10\}=\{0,3,\tfrac32,-\tfrac32,-\tfrac92\}\) there
   (at \(p=29\) the row \(-\tfrac{17}8\) of \(z_0w_e\) coincides with the
   row \(\tfrac32\) of \(z_1w_0\)). Confirmed by the auditor's criterion
   code and by the author's own exact checker `r364.run`. For the other
   41 primes in \(19\le p\le199\) the statement is correct, and so are
   "six rows at \(p=7,11,13\)" and "five rows at \(p=17\)". At \(p=17\)
   one has \(e=0\), so \(z_0w_e=P_1\): the closed form is degenerate there
   and lies outside the 4624 triples of `r379_p17.txt`. The conclusion of
   section 17 (the six-row gadget is sporadic) stands; the histograms of
   the normal form at \(p=7,11,13,17\) were reproduced exactly.
2. (Section 20, MINOR, wording.) "for the \(x\)-fixing shift pure orbits
   cannot work" contradicts, as written, the row \(k=5\), \(e=0\) of
   section 19. No proof is given that fewer than \(p\) orbit products of
   the \(x\)-fixing shift always need corrections; it is an aside and
   nothing uses it.
3. (Section 23, MINOR, misprint.) The number of products at \(p=5\) is
   \(15\cdot149^2=333\,015\), not 332 815. All listed counts of the table
   (\(p=5\) and \(p=7\), both \(\lambda\)) were reproduced.
4. (Section 25, MINOR, scope of the computation.) `r386.py` tests a
   fourth monomial only when the first three already satisfy
   \(\operatorname{Tr}(Pm_0)=0\), and it builds \(P\) in increasing order
   of the monomials. So it misses the four-monomial configurations in
   which the largest monomial is one of a cancelling pair
   \(g^{j}m_0,g^{-j}m_0\) (66 at \(p=7\), 114 at \(p=11\)) and six
   connected configurations that have no increasing build order. The
   auditor enumerated ALL connected configurations with one to four
   monomials: \(p=7\), \(\lambda=2\): 107 478 products, rows
   106 734 / 696 / 48 / 0; \(p=7\), \(\lambda=3\): 106 686 / 792 / 0 / 0;
   \(p=11\), \(\lambda=2\): 745 998 products, 744 758 / 1 160 / 80 / 0;
   \(p=11\), \(\lambda=3\): 744 678 / 1 320 / 0 / 0. The
   conclusions (at most 3 rows for \(\lambda=2\), at most 2 for
   \(\lambda=3\)) are unchanged. With the script's own convention the
   auditor's independent enumeration gives the script's numbers exactly.
5. (Section 27, remark on the support bound.) The star at a line value
   \(s\) has \(|\alpha|-1\) leaves when the index of the centre's own
   variable lies in \(\alpha\) and \(|\alpha|\) leaves otherwise, so the
   bound holds in both cases. Two situations where a star is absorbed
   completely, so that no bound follows, are excluded for the following
   reasons, which the text does not state: (a) \(m=m_0\in P\) (replace
   \(B\) by \(B+A\), i.e. assume \(m_0\notin P\)); (b) \(m=g^{j}m_0\),
   \(j\ne0\): then \(\operatorname{Tr}(Pm_0)=0\) forces \(g^{-j}m_0\in P\)
   as well (the class of \(m_0\,g^jm_0\) is produced only by these two
   monomials), so the line value \(c(m_0)\) is not singly occupied.
6. (Sections 15, 26, 27.) The proposition "rows \(\le\) monomials", the
   line picture and the invariants of the star lemma were rechecked by
   hand; the invariants were verified exhaustively on all cubic monomials
   for \(p=5,7,11\), \(\lambda=2,3\) (constant on orbits, injective on
   classes, the stated counts). The three-orbit decomposition of section
   22 was multiplied out (the witness and the three displayed products).

Not reproduced: every SAT run of sections 18 to 22 (they are UNKNOWN or
existence statements whose witnesses were checked), the random search
`r378.py` of section 16, the table of section 15 independently (the
\(\lambda=3\), \(3+1\) line was only re-run with the author's `r377.py`),
and the \(p=11\) lines of section 24.

Verdict for sections 15 to 27: second AI audit: no gap found in the hand
arguments; one false data statement (item 1) and three MINOR points
annotated. These sections contain no theorem of the registry beyond the
proposition of section 15; the three-rows statement is a conjecture here.

## Auditor revision (2026-12-04, second AI audit, run 23): sections 28 to 32

No statement was deleted; four inline annotations marked "[Auditor ...
run 23 ...]" were added (table of section 28, sections 29, 30, 32).
Details, commands and outputs:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 5. Script:
audits/scripts/audit_r034_claude_sec28_32.py (independent of
`construct.py`, `r372.py`, `r390.py` to `r393.py`; seconds).

1. (Hand part, section 28 "Freedom" and section 30 "Encoding": no gap.)
   Since \(g\) fixes every \(x_a\), the part of the orbit sum of
   \(\sum_iA_iB_i\) that is linear in \(x\) is
   \(\sum_ax_a\sum_i\operatorname{Tr}(\ell_{i,a}P_i+m_{i,a}P_i')\), row by
   row, and the part of degree two is \(\sum_{a<a'}x_ax_{a'}N_{aa'}\)
   with the stated \(N_{aa'}\) (the terms \(a=a'\) vanish). Hence a
   change by \(K\) in any row keeps degrees 0 and 1. Multiplication
   \(\Lambda^2X\otimes\Lambda^2W\to\Lambda^4\) is injective, so the least
   number of corrections \(\xi\cdot E\) is the rank of the matrix
   \((N_{aa'})\); its rows are invariant, so its row space has a basis
   of invariant \(E\), which justifies one bit per class. The class
   coefficient used in `r393.py` (ordered pairs \((s,t)\) of a class) is
   the coefficient of the class in \(N_{aa'}\) because \(g\) acts freely
   on pure quadratic monomials.
2. (ERROR in a description, section 29, no consequence.) The stored
   48-product witness does not have the correction structure described:
   see the annotation there.
3. (MINOR, section 30.) Scope of the UNSAT statements: see the annotation.
4. (MINOR, section 32.) Dangling file pattern and three row sets without
   stored witness: see the annotation.
5. (Confirmed.) All sixteen existing witness files of R045 to R049 expand
   to \(Q_p^{(\lambda)}\) with the stated numbers of products; each
   consists of \(k\) complete \(g\)-orbits and corrections
   \(\xi\cdot E\). For \(\lambda=2\) the pure parts are LB34's in every
   file, and the rows whose linear parts differ from LB34 lie inside the
   stated row sets for \(p=13\) (rows01 file), 19, 23, 29, 31, 37, 41, 43.
   The rows changed in the R045 witness are 0, 1, 3, 6, 7, 8, 9, 10 as
   stated. LB34's residual flattening rank is 3, 4, 5, 6, 7, 8, 9 for
   \(p=5,\dots,23\); \(\dim K=12,37,37,83,76,143,129\) for
   \(p=5,7,11,13,17,19,23\); LB34's correction chain at \(p=11\) is as
   stated.
6. (Confirmed and made explicit, end of section 32.) With LB34 for
   \(s=1\), the triple \(r=0\) and the monomial row \(a=p-1\)
   (\(p\equiv1\bmod3\)), the four changes, for every \(b\): add
   \(x_0y_b\) to \(A_b\) and \(x_0w_{2b+2}\) to \(B_b\) (triple
   \(r=0\)); add \(x_0w_{a+2b}\) to the factor \(x_ay_b\) and \(x_1y_b\)
   to the factor \(z_{a+b}w_{a+2b}\) (so \(e=0\) relative to \(b\)). The
   residual stays of \(x\)-degree two and its rank drops by one for
   \(p=7,13,19,31\) (to 3, 5, 7, 11); among the triples \(r=3j\) and
   the shifts \(e\in\mathbb F_p\) this is the only choice that works.
   This is an explicit \(\{0,1\}\) witness for \(p=7\).

Not reproduced (no SAT solver in the audit environment): every UNSAT and
UNKNOWN line of sections 30 to 32 (in particular "12 is optimal at
\(p=5\)", "48 at \(p=11\)", "24 at \(p=7\), \(\lambda=3\)" inside
their classes, the row-restriction statements of section 31, and "three
monomials is UNSAT at \(p=7\)"); the local-search step counts and times.
These are negative statements of an exploratory kind; no registry bound
depends on them.

Verdict for sections 28 to 32: second AI audit: no gap found (R045 to
R049 are upper bounds with verified witnesses); one inaccurate
description (item 2) and two MINOR points annotated.

## Auditor revision (2026-12-04, second AI audit, run 23): sections 33, 34

No statement was changed and nothing was annotated inline. Details:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 6. Script:
audits/scripts/audit_r034_claude_sec33_34.py (one second; does not use
`construct.py` or `r394.py`).

1. Both proofs of R050 were checked term by term (every product of
   \(\alpha\) with \(B\) or \(B'\), of \(A\) or \(A'\) with \(\beta\), and
   \(\alpha\beta\); the reindexings \(b\to b\pm1\); the merging of the
   corrections, using \(R_{02}(0)+T_4=T_2\)). No gap found. The count of
   LB34's corrections (\(k+2\), isolated end \(x_0x_1R_{01}(0)\)) is
   correct: \(T_c+T_{c'}\) determines \(\{c,c'\}\), so the quadrics
   \(R_{01}(3j)\), \(0\le j\le k\), are pairwise different.
2. The decompositions were built with exactly the displayed factors and
   corrections and expanded: equal to \(Q_n\) with \((k+1)n+k+1\)
   products, and the change of the orbit products equal to the stated
   \(x_0x_1R_{01}(0)\), respectively \(\Delta\), for every prime
   \(7\le p\le97\) (both residues).
3. (Remark.) Neither proof uses that \(p\) is prime: the same test passes
   for the odd composite \(n\le100\) prime to 3 (25, 35, 49, 55, 65, 77,
   85, 91, 95). With the remark of the Auditor revision of
   R034_GENERALIZATION_01.md, R050 holds for \(Q_n\) over \(\mathbb Z/n\)
   for every odd \(n\ge7\) prime to 3. (Not used anywhere.)
4. The witnesses `witness_r393_lam3_p19_151.json` (151 products) and
   `witness_r382_lam2_p5_s01_12.json` (the case \(p=5\) of the theorem, 12
   products) expand to \(Q_p\).

Not reproduced: "six or fewer UNSAT" at \(p=11\) (section 33; no SAT
solver; not used by the theorem).

Verdict for sections 33, 34: second AI audit: no gap found (R050 for every
prime \(p\ge5\), given LB34, which was audited in run 19).

## Auditor revision (2026-12-04, second AI audit, sections 35 to 39)

No statement was changed. Details: `audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md`
(pass of run 24), script `audits/scripts/audit_r034_claude_sec35_39.py`.

1. R051 and R052 were rechecked by hand (block lists of sections 35 and
   37 rederived from the factors of sections 10, 11) and by an
   independent construction in which the corrections are exactly the
   displayed ones (not read off the residual): equality with \(Q_p\) for
   the tile \(N=5\) at all primes \(5\le p\le67\) (\(\lambda=3\) and
   \(\lambda=2\), \(\gamma=4\)), for \(N=8,11,17,20\) at several primes and
   for \(N=68\) at \(p=229,233,307\); the block list of section 37 on 300
   random systems with \(\lambda\in\{2,3,4,5\}\).
2. (Remark.) In the bound from \(N=68\) one has \(p-NJ\le w\); the linear
   coefficient is below 151 for all primes \(229\le p<20000\). The stated
   constant 320 is valid.
3. (Wording, section 38.) "All other entries as in sections 30 to 35":
   the entries 228, 347, 369, 519, 658, 691 are those of R043 (section
   13). The auditor's witnesses of run 21 (`audits/witnesses/`) have 346,
   518, 656 products at \(p=29,37,41\).
4. Not reproduced: the SAT reports of sections 37 to 39 (no SAT solver);
   no theorem depends on them.

Verdict for sections 35 to 39: second AI audit: no gap found.

## Auditor revision (2026-12-04, second AI audit, sections 40 to 43)

No statement of a theorem was changed. Details:
`audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md` (second pass of run 24),
script `audits/scripts/audit_r034_claude_sec40_43.py`.

1. (Section 41, Case S, type\((m_0)=A\); MINOR, annotated inline.) The
   sentence "all three lines are distinct and parallel" is false when
   \(m_1=(u_0,v_1)\) and \(m_2=(u_2,v_0)\) are translates of each other.
   Then \(\ell(m_1)=\ell(m_2)\), the edges \(v\mapsto v+\delta\) make this line one
   cycle, and it is parallel to and different from \(\ell(m_0)\): still 1 row.
2. (Section 43, case \((3,0)\); remark.) The bound can be read off
   directly: for \(v\ne v_0\) no point \([v\gamma_i]\) lies on \(\ell(m_0)\)
   (a translation fixing \(u_0\) is the identity), i.e. the three grounded
   intersections \(\ell(\gamma_i)\cap\ell(m_0)=[v_0\gamma_i]\) all belong to the
   triple of \(H_{v_0}\). So no usable triple has a grounded point and the
   case gives 1 row (the text states \(\le2\), which is correct).
3. (Section 43, case \((1,0)\); MINOR, missing lines.) (a) For
   \(\beta\beta\) the two points of \(H_{w_\gamma}\) are not on \(\ell(\gamma)\); they
   are ungrounded and occur in no other generator, so \(H_{w_\gamma}\) has
   coefficient 0; this is what "all usable points are on \(\ell(\gamma)\)"
   means. (b) For \(\alpha\beta\) the three "iff" use that only one \(H_v\) can
   occur: in a representation of \(a_\beta\) (resp. of a row \(c_v\)) the
   \(yzw\)-coordinates read \(a_\beta+c_{v_1}+\sum_{v'\in S}c_{v'}=a_\beta\)
   (resp. \(\sum_{v'\in S}c_{v'}=c_v\), without \(H_{w_\gamma}\)), and the points
   \(c_{v'}\), \(v'\ne v_0\), are distinct and ungrounded, so \(S=\{v_1\}\)
   (resp. \(S=\{v\}\)). With one generator the \(V^2U\) part is as stated.
   (For \(v_1=g^{-e}v_0\) there is a relation among many generators,
   \(\sum_{v\ne v_0}H_v\equiv\sum_{v\ne v_0}c_v\); it has weight \(p-1\) and plays
   no role.)
4. Independent exhaustive test, with the row criterion of section 1
   applied literally (no graph criterion, no line picture): all
   \(\lambda\in\{2,\dots,p-1\}\) for \(p=5,7,11,13,17\); \(\lambda=2,3,1/2,-1\) for
   \(p=19,23\); \(\lambda=3\) for \(p=29,31\); every valid \(P\) with
   \(|P|\le3\) (products with \(m_0\in P\) included). In all 53 cases: at most
   3 rows, 3 only for \(\lambda\in\{2,1/2,-1\}\); share1+pair at most 2; every
   three-row share3 product contains a three-row pair; every share3
   product with at least 2 rows is hereditary; maxima by kinds as in the
   last paragraph of section 43. Counts per \((p-1)\), for the three
   representatives \(y_0z_0,y_0w_0,z_0w_0\) of \(m_0\) and \(m_0\notin P\):
   two-row products 18 (\(|P|=2\)) and 24 (share3) for non-harmonic
   \(\lambda\); 14 and 20, plus 2 and 2 three-row products, for harmonic
   \(\lambda\). These are half the numbers of the text (\(36(p-1)\),
   \(48(p-1)\), \(4(p-1)\)), whose scripts use six representatives. This
   extends R053 (\(s=3\), \(\lambda=3\)) from \(p\le19\) to \(p\le31\).
5. (Remark.) A product with \(m_0\in P\) is not treated separately in
   sections 41 to 43; it reduces to \(P+m_0\) because \(A\cdot A=0\) for a
   quadratic form \(A\) in characteristic 2 (so \(AB=A(B+A)\)) and the span
   of the criterion is the same.

Verdict for sections 40 to 43: second AI audit: no gap found (R054,
R055(a), R056: every case of the three proofs rechecked by hand; two
MINOR points completed above).

## Auditor revision (2026-12-04, run 25): sections 44 to 52 (R057, R058)

Second AI audit of sections 44 to 52 (state of the file after commit
0b479f8). Full record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
No statement of the original text was deleted; one inline annotation was
added (section 52, Step 2, case (2)).

1. (MINOR, section 52, Step 2, case (2), completed.) The reason given for
   \(e\ne0\) is not a proof. Complete argument: if \(e=0\) then \(c=a\) and
   \(s'=x\), so \(d=(x,y')\). \(\mathrm{sig}(c)=\mathrm{sig}(a)=\emptyset\) (\(a\) shares \(s\) with
   \(b\)), hence \(\mathrm{sig}(d)=\emptyset\); \([da]=0\) and \([db]=[x\,y'\,s\,y]\) vanishes only for
   \(y'\in\{s,y\}\); \(y'=s\) gives \(d=c\). So \(d=(x,y)\) and the occurrence of \(c\) in
   \(K_0\) has third variable \(t=y\in d\): a grounding, not an edge.
2. (MINOR, section 52, case (2)(\(\beta\)), sub-case \(y'\in S\setminus\{s\}\), completed.)
   "By the same pair comparison" covers \([ca]\ne[da]\) (the \(X\)-pairs are
   equal) but not \([ca]\ne[db]\), where the \(X\)-pair of \(db\) is \(\{g^{-e}x,y\}\).
   Argument: compare the \(S\)-pairs \(\{g^{-e}s,s\}\) and \(g^f\{y',s\}\). Either
   \(f=0\), \(y'=g^{-e}s\), and then the \(X\)-pairs give \(y=x\); or \(g^fs=g^{-e}s\),
   \(g^fy'=s\), and then \(g^{-e}\{g^{-e}x,y\}=\{g^{-e}x,x\}\) needs \(g^{-2e}x\in\{g^{-e}x,x\}\),
   i.e. \(e=0\) (\(p\) odd). Both are excluded. In (\(\beta\)) the possibility
   \(y=g^{-e}x\) (then \([cb]=0=[db]\)) is not mentioned; the three sub-cases
   remain valid for it (checked).
3. (Remark, section 47.) "No mixing" is not only data: by the graph
   criterion a row is covered iff its component contains a grounded
   class, so the covered rows are always the union, over the grounded
   classes, of the rows of their components.
4. (Remark, section 52, sharpening; proves (C1) in the both-sharing
   case.) In the joined case the component \(\{K_0,v,K_1\}\) contains at most
   ONE row, so a both-sharing product with two rows has two singleton
   components. Proof: \(K_0\) and \(v\) contain \(b\); \(v\) contains \(g^ed\) and \(K_1\)
   contains \(d\); \(K_0\) contains \(a=g^ec\) and \(K_1\) contains \(c\). Translates have
   the same line, so any two of the three classes that are \(yzw\)-classes
   lie on a common line \(\ell(b)\), \(\ell(d)\) or \(\ell(a)\), which meets the diagonal
   once. (Data: in every joined component 0 or 1 row.)
5. (Convention.) The counts of sections 44 to 51 are over six
   representatives of \(m_0\) and unordered \(\{m_1,m_2\}\). With the three
   representatives \(y_0z_0,y_0w_0,z_0w_0\) every count is exactly half:
   two-row configurations \(6(p-1)\); at \(p=13\): 44 298 singleton and 7 344
   joined components of \(K_0\), the row being \(K_0\), \(v\), \(K_1\) in 288 cases
   each; table of section 51: 516 / 2580 / 2580 / 0 (\(p=11\)), 612 / 3672 /
   3672 / 0 (\(p=13\)).
6. Independent enumeration (audits/scripts/audit_r034_claude_sec44_52.py;
   validity tested literally; rows by Gaussian elimination and by
   components, 0 disagreements on all configurations for \(p=5,7,11\)):
   \(p=5\) (\(\lambda=2,3,4\)), \(p=7\) (2, 3), \(p=11\) (2, 3, 6, 10), \(p=13\) (2, 3),
   \(p=17\) (3, 5), \(p=19\) (2). In all cases: at most 2 rows; \(6(p-1)\)
   two-row configurations; histogram independent of \(\lambda\); (C1) and (C2)
   hold; a non-sharing pair covers a row only for \(P=P'\) or pattern ssss;
   the component of \(K_0\) is \(\{K_0\}\) or a path \(K_0-v-K_1\) with the edge
   labels of section 49; no occurrence outside the joining mechanism. The
   number of configurations is a cubic polynomial in \(p\) on these six
   primes whose values at 29 and 31 are half of 1 231 308 and 1 499 436.

Verdict for sections 44 to 52: second AI audit: no gap found (Lemma A,
section 48, the three statements of section 50 and R058 rechecked by
hand, every sub-case of Step 2 and Step 3 redone; two MINOR points
completed above). R057 itself is still only computational at this point
of the file (its proof is section 60, not yet audited).

## Auditor revision (2026-12-04, run 26): sections 53 to 60 (R059)

Second AI audit of sections 53 to 60 and of the data paragraph of section
61 (state of the file after commit ebcd2a0, blob c76999ed51). Full record:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md. No statement of the
original text was deleted; three inline annotations were added (section
56, Lemma E; section 59, Reduction; section 60, Step 1).

1. (GAP, small, section 60, Step 1, class 3; repaired.) Class 3 is
   \([cb]=[da]\) with \(c\) sharing a variable with \(a\) only and \(d\) with \(b\)
   only. The text treats the trivial translation (\(P=P'\)) and then says
   that otherwise the profiles are \(S^2B^2\) and \(S^2A^2\). That uses
   "a nontrivial translation needs the profile \((2,2,0)\)", which is
   justified in class 2 (the common partner \(b\) always owns a group in
   which it is alone, and that variable is fixed) but not here. Complete
   argument. Equal profiles: type\((c)+SB=\) type\((d)+SA\) as multisets of
   groups; the only solution is type\((c)=SA\), type\((d)=SB\) (profile
   \(S^2AB\); type\((c)=SB\) gives \(S^2B^2\), type\((c)=AB\) gives \(SAB^2\), and
   neither is of the form type\((d)+SA\)). Write \(c=(c_s,c_\alpha)\),
   \(d=(d_s,d_\beta)\) and let \(g^f(cb)=da\). Then \(g^fc_\alpha=a_\alpha\),
   \(g^fb_\beta=d_\beta\), \(g^f\{c_s,b_s\}=\{d_s,a_s\}\). If \(f\ne0\): \(c_\alpha\ne a_\alpha\),
   so \(c\) shares \(a_s\) with \(a\), \(c_s=a_s\); \(d_\beta\ne b_\beta\), so \(d_s=b_s\); hence
   \(g^f\) maps \(\{a_s,b_s\}\) to itself with \(a_s\ne b_s\), so it exchanges
   them, \(2f=0\), \(f=0\) (\(p\) odd). So \(f=0\), \(c\cup b=d\cup a\), and
   disjointness gives \(c=a\), \(d=b\), i.e. \(P=P'\), as in the text.
2. (MINOR, section 60, Step 1, classes 2 and 4, wording.) Class 2: the
   claim "hence the quartic profile \((2,2,0)\)" is correct for the reason
   given in item 1 (common partner \(b\)). Class 4: the matching
   \([ca]=[db]\), \([cb]=[da]\) gives type\((c)+SA=\) type\((d)+SB\) and
   type\((c)+SB=\) type\((d)+SA\), whose sum forces type\((c)=\) type\((d)\) and
   then \(SA=SB\); the matching \([ca]=[da]\), \([cb]=[db]\) forces \(c=d\) (for
   each of the three possible common types of \(c,d\) one of \(a,b\) owns a
   group alone in its quartic). The alternative "or \(d=a\)" of the text
   does not occur (\(d\) is disjoint from \(a\) in class 4).
3. (MINOR, section 59, superseded.) See the inline annotation: the
   paragraph "Reduction (proved)" is not a proof for class 3 and for the
   crossed matching of class 4, and the reason given for self-cancelling
   partners is not the right one. Section 59 is not used by the Theorem
   of section 60, whose Step 1 redoes the classification.
4. (MINOR, section 56, Lemma E, completed.) For classes 2 to 4 the proof
   gives type\((c)=\) type\((d)=T\) only. \(T=A\) holds: let \(A=UV\) and suppose
   \(T\ni W\), say \(T=UW\). Class 2 (\([cb]=[db]\)): \(b_V\) is alone in its
   group, \(f=0\), \(c=d\). Class 3 (\([cb]=[da]\)): \(c_U=a_U\) and \(d_U=b_U\)
   (sharing), so \(g^f\{a_U,b_U\}=\{b_U,a_U\}\), \(f=0\), and the \(V\)-variables
   give \(b_V=a_V\), against disjointness. Class 4: \([ca]=[da]\) fixes \(a_V\),
   so \(c=d\); \([ca]=[db]\) and \([cb]=[da]\) give \(g^fa_V=b_V\), \(g^{f'}b_V=a_V\),
   \(g^fc_W=d_W=g^{f'}c_W\), so \(f=f'=-f\), \(f=0\), \(a_V=b_V\). (Lemma Z needs
   only type\((c)=\) type\((d)\), so the Theorem was not affected.)
5. Rechecked by hand without finding a fault: the list of partner
   classes of section 53; Lemma Z; Lemma M; Steps 2 and 3 of section 60
   (every generator \(E_t\), \(E'_t\) written out for the three groups; the
   coincidences \(N(g^{f_0}\beta)=N'(g^{-f_0}\beta)\) and \([a_2a_1b_Y]\) are the
   only ones; \(h,h'\) have weight two and avoid \(g_1,g_2\)); the case
   division of the Theorem (both pairs share: R058; a disjoint pair of
   equal type: Lemmas E, Z; a disjoint pair of different types: Step 1).
   The hypothesis of "profile separation" always holds: a non-\(yzw\) class
   of a generator with \(t\) in group \(G\) has profile \(G^2H\).
6. Independent enumeration
   (audits/scripts/audit_r034_claude_sec53_60.py; rows by Gaussian
   elimination on the generators; \(p=5\) (\(\lambda=2,3,4\)), 7 (2, 3, 5),
   11 (2, 3, 6), 13 (2, 3), 17 (3); every configuration): no violation
   of Lemma Z, Lemma E (in the strong form), Lemma M, the classification
   of Step 1, "only grounded rows", "edges at grounded classes end at
   grounded classes", "all-sharing"; in family (A) the \(yzw\)-part of the
   span has rank 4 and its only unit vectors are \(g_1,g_2\); in family (B)
   it is exactly \(\langle K,Q\rangle\); at most 2 rows overall and at most 1 in
   \(P=P'\), (A), (B). With three representatives of \(a\) every count of
   sections 54, 57, 59 at \(p=11\) is reproduced as exactly half: 8760
   equal/equal; 840 + 120, 1080 + 240, 60, 60, 60, 840 + 120, 120;
   3300 remaining configurations, four grounded classes each, 660 in
   (A) and 2640 in (B); 2640 weight-two generators at grounded classes
   (each counted at both ends and doubled: the text's 10 560).

Verdict for sections 53 to 60: second AI audit: gap repaired (one missing
case in Step 1 of the proof of R059; the statement of R059 is unchanged).

## Auditor revision (2026-12-04, run 26): sections 62 to 66 (R060, R061, R062, lemma of section 66)

Second AI audit of sections 62 to 65 and of the Lemma of section 66
(state of the file after commit ebcd2a0 plus the auditor revision for
sections 53 to 60). Full record:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md. No statement of the
original text was deleted; two inline annotations were added (section
63).

1. (ERROR in an intermediate statement, section 63, "Groups \(U\), \(V\)
   (proved)"; GAP in the proof of R061(a); repaired, R061 and R062
   unchanged.) Use the index \(k\) for \(g^ku_0\in U\) and for \(g^kw\in W\).
   The class \(\{g^ku_0,u_0,w\}\) equals \(\{g^{-k}u_0,u_0,g^{-k}w\}\) (apply
   \(g^{-k}\)), so it occurs in \(E_{g^ku_0}\) iff \(w\in\Gamma_W\) and in
   \(E_{g^{-k}u_0}\) iff \(g^{-k}w\in\Gamma_W\); the classes are therefore not
   private. Corrected lemma: a combination \(\sum_{t\in T}E_t\), \(T\subseteq U\),
   has no \(U^2W\) class iff for all \(k\ne0\) and all \(w\):
   \(T(k)\Gamma_W(w)+T(-k)\Gamma_W(g^{-k}w)=0\). If \(T(k)=1\), \(T(-k)=0\) this
   gives \(\Gamma_W=\emptyset\); if \(T(k)=T(-k)=1\) it gives \(g^k\Gamma_W=\Gamma_W\), i.e.
   \(\Gamma_W=W\) (\(p\) prime). Hence: (1) if \(\emptyset\ne\Gamma_W\ne W\), then
   \(T\subseteq\{u_0\}\) and the \(U\)-group contributes nothing (the conclusion of
   the text); (2) if \(\Gamma_W=W\), exactly the \(T\) with \(T\setminus\{u_0\}\)
   symmetric pass this test. Counterexample to the text in case (2):
   \(P=u_0\sum_{w\in W}w+v_0w_1\), \(E_{gu_0}+E_{g^{-1}u_0}=[gu_0,v_0,w_1]+[g^{-1}u_0,v_0,w_1]\).
   Symmetrically for \(V\) and \(\Delta_W\).

   Repair of R061(a) (\(\Gamma\ne\emptyset\ne\Delta\)). If neither \(\Gamma_W\) nor \(\Delta_W\) is
   all of \(W\), the proof of the text applies. Let \(\Gamma_W=W\).
   (i) \(\Delta_W\ne W\): the \(W\)-group has \(T\in\{\emptyset,W\}\cap\{\emptyset,\Delta_W\}=\{\emptyset\}\), the
   \(V\)-group contributes nothing by (1), and the \(yzw\)-part of a usable
   \(U\)-combination is \(\sum_{t\in T}\sum_{w\in\Delta_W}[t\,v_0w]\): on every \(\delta\)-line
   \(\ell(v_0w)\) the points at the positions \(t\in T\), where the position
   \(u_0\) is the grounded point \([u_0v_0w]\). A nonempty symmetric set of
   nonzero positions has at least two elements, so no unit vector off
   \(\ell(m_0)\) arises: only \(d(m_0)\) is covered.
   (ii) \(\Delta_W=W\): the \(W\)-group gives \(T\in\{\emptyset,W\}\) and
   \(\sum_{t\in W}E_t\) has \(yzw\)-part \(\sum_\alpha\sum_{t\in W}[tu_0v]+\sum_\beta\sum_{t\in W}[tuv_0]\), a sum
   of full lines parallel to \(\ell(m_0)\); the \(U\)-group gives
   \(\sum_{t\in T}\sum_{w\in W}[t\,v_0w]\), the full lines \(\ell(t\,v_0)\), and the
   \(V\)-group the full lines \(\ell(u_0t)\). A sum of full parallel lines and
   of points of \(\ell(m_0)\) is not a unit vector off \(\ell(m_0)\): only
   \(d(m_0)\) is covered. The case \(\Delta_W=W\ne\Gamma_W\) is symmetric. So
   R061(a) holds, with one row when a \(W\)-set is full.

   R061(b), section 64 and the Lemma of section 66 are not affected:
   they use the \(U\)-group only when \(\Delta=\emptyset\), and then no generator
   \(E_t\), \(t\in U\), contains a \(yzw\)-class at all (for \(t\in U\) only the
   \(\delta\)-monomials give \(yzw\)-classes), so the \(U\)-group contributes
   nothing whatever \(\Gamma_W\) is.
2. Rechecked by hand without finding a fault: R060 (the ring argument:
   \(\mathbf 1_T\sigma_{L^*}=x^k\) makes \(\mathbf 1_T\) a unit, so \(\mathbf 1_T\sigma_L=0\) forces
   \(\sigma_L=0\); a row on a line carrying no monomial of \(P\) is not
   covered; the hypothesis \(\operatorname{Tr}(Pm_0)=0\) is not used); the
   Reduction lemma (i), (ii), (iii); "Group \(W\)" (\(T\in\{\emptyset,\Gamma_W\}\) and
   \(T\in\{\emptyset,\Delta_W\}\)); R061(b); both cases of section 64; the Theorem
   R062 (its case list is exhaustive after the reduction); the Lemma of
   section 66.
3. Exhaustive independent test
   (audits/scripts/audit_r034_claude_sec62_66.c): ALL \(2^{4p-2}\) sums \(P\)
   of monomials sharing a variable with \(m_0\), three types of \(m_0\),
   rows by elimination on the generators: \(p=5\), \(\lambda=2,3,4\) (\(2^{18}\)
   each) and \(p=7\), \(\lambda=2,3\) (\(2^{26}\) each). No violation of R060
   (including "two rows only if one line"), R061(a), R061(b), R062, or
   the Lemma of section 66. With a full \(W\)-set: always exactly one row
   (1 036 288 + 8 190 + 2 sums per type at \(p=7\)). By-product at \(p=7\),
   \(\lambda=3\) (not harmonic): no \(P\) at all covers three rows; at
   \(\lambda=2\): three rows occur only with \(|\Gamma_W|=1\) or \(|\Delta_W|=1\) (24, 0, 0
   sums for the three types of \(m_0\)).
   audits/scripts/audit_r034_claude_sec62_66.py: the counterexample; the
   coincidence of classes; Reduction lemma (ii), (iii) on random \(P\) with
   added pairs \(g^{\pm f}m_0\) (\(p=7\), \(\lambda=3\); \(p=11\), \(\lambda=2\)).

Verdict for sections 62 to 66 (lemma): second AI audit: gap repaired
(R061(a) when \(\Gamma_W\) or \(\Delta_W\) is all of \(W\)); statements of R060, R061,
R062 unchanged. Section 65 (r425 data) and the data of section 66 were
not reproduced as such (the exhaustive test at \(p=5,7\) is stronger than
a random sample there, but says nothing about \(p=11,13\)).

## Auditor revision (2026-12-04, run 27): sections 66 (data) to 68 (R063)

Second AI audit of the data paragraph of section 66 and of sections 67
and 68 (state of the file: blob da5e77b28d, i.e. after the auditor
revision for sections 62 to 66). Full record:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md. No text was changed;
remarks only.

1. R063 does not depend on the false paragraph "Groups \(U\), \(V\)" of
   section 63. In the case \(\Gamma\ne\emptyset=\Delta\) the generators \(E_t\), \(t\in U\), carry only
   classes of profiles \(U^2V\) and \(U^2W\), which occur in no generator of
   the \(V\)- or \(W\)-group, and the grounded classes of profile \(U^2V\) are
   unit generators; so a \(U\)-combination that can be used is a sum of
   grounded classes, whatever \(\Gamma_W\) is.
2. (MINOR, \(|\Gamma_W|=2\).) "need \(O=\emptyset\)" is correct but uses two facts not
   written out: a covered row off \(\ell(m_0)\) has \(\varepsilon=1\) (with \(\varepsilon=0\)
   clearing the other \(\gamma\)-line forces \(T\subseteq\{v_0\}\)), and no point of
   \(Y_W\) lies on \(\ell(m_0)\) (\([w_ju_\beta v_0]\in\ell(m_0)\) would need a translation
   fixing \(v_0\) and moving \(u_\beta\) to \(u_0\)), so points of \(O\) cannot be
   absorbed by grounded classes. With these, \(Z_2\) has \(yzw\)-part
   \(O+\ell_1[S_1\triangle S_2]\) and the argument of the text goes through.
3. (MINOR, \(|\Gamma_W|=1\).) The hypothesis \(p\ge5\) is used exactly at
   "\(3e=0\)". The last sentence quotes R054 case (ii) for a product that
   may contain the extra monomial \((u_0,g^ev_0)\); what is used is only the
   pair of diagonal conditions \(G\in D\), \([(g^ev_0)u_0w_1]\in D\) of the table
   of section 41, which do not involve \(A\). Direct check for
   \(U,V,W=y,z,w\), \(u_0=y_a\), \(v_0=z_b\), \(w_1=w_c\), rows \([y_0z_iw_i]\):
   \(G=[y_0z_{b-a-e}w_{c-\lambda(a+e)}]\) and \([(g^ev_0)u_0w_1]=[y_0z_{b+e-a}w_{c-\lambda a}]\);
   both on the diagonal gives \(-2e=-\lambda e\), \(\lambda=2\). The six assignments
   were confirmed by machine (item 4).
4. Independent test (audits/scripts/audit_r034_claude_sec67_68.c; same
   literal model as the program for sections 62 to 66): for every
   \(\Gamma_W\) of size 1 or 2 and ALL \(2^{2p-2}\) pairs \((A,B)\): \(p=5\) and \(p=7\),
   every \(\lambda\ne0,1\), the six ordered choices of the groups of \(u_0,v_0\);
   \(p=11\), \(|\Gamma_W|=1\): \(\lambda=3\) for the six choices, \(\lambda=4,5,7,8,9\) for
   \((y,z)\), and the harmonic values on the two choices where they act
   (\(\lambda=2\): \((y,z),(z,y)\); \(1/2\): \((y,w),(w,y)\); \(-1\): \((z,w),(w,z)\));
   \(p=11\), \(|\Gamma_W|=2\): \(\lambda=2,3\) for \((y,z)\) (57 671 680 products each);
   random \((A,B)\) for the other combinations at \(p=11\) and for \(p=13\).
   No violation. Every three-row product found has \(|B|=1\),
   \(A_V\subseteq\{g^ev_0\}\) and the three rows of the text (20 per run at \(p=11\),
   12 at \(p=7\)); conversely in the family \(|\Gamma_W|=1\), \(|B|=1\),
   \(A_V\subseteq\{g^ev_0\}\) "three rows" coincided with the two diagonal
   conditions in every case.
5. Observation (not claimed in the text, not proved here): with
   \(|\Gamma_W|=2\) and \(\Delta=\emptyset\) the exhaustive runs never show a second row
   (only \(d(m_0)\)), so the bound 2 of the text is probably not attained
   in this sub-case. Section 68 reports the same on samples.

Verdict for sections 66 (data) to 68: second AI audit: no gap found.
The files r426.py, r427.py and their result files were not read or
run; the data paragraphs are confirmed only through the independent
program (three-row products at \(p=11\), \(\lambda=2\), \(|P|\le3\) all contain
the pair \(\gamma+\beta\) with a single \(\gamma\): consistent with item 4).

## Auditor revision (2026-12-04, run 28): sections 69 to 73 (R064)

Second AI audit (same model family as the author; not an independent
human review). No statement was changed and no inline annotation was
needed. Details: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass of
run 28; script audits/scripts/audit_r034_claude_sec69_73.py.

1. R064 and the two reductions of section 72 were rederived
   independently and no gap was found. Implicit hypotheses of R064:
   \(P\) is a sum of cross monomials, \(p\) is odd (a class \(A_f\) is not
   its own partner because \(2f\ne0\)), \(\lambda\ne0\) (\(g\) moves every
   variable). The rule "a single-variable group forces the trivial
   translation" is used in sections 72, 73 only for a variable that is
   the same in both 4-sets, which is the correct form.

2. Equivalent formulation, verified completely by machine for
   \(p=5,7,11,13,17,19,23\) (several \(\lambda\), all positions of \(x,y\), the
   six assignments of groups): the kernel of the \(\mathbb F_2\)-linear map
   \(P\mapsto\operatorname{Tr}(PP')\) on the \(3p^2\) cross monomials has dimension
   \((7p-1)/2\), with basis \(s\,l\) (\(2p\) vectors), \(xy\), \(s'(x+y)\)
   (\(s'\ne s\), \(p-1\) vectors) and \(g^fP'+g^{-f}P'\) (\(1\le f\le(p-1)/2\)).

3. "Whole translates can be deleted": precisely, removing one copy
   \(g^fP'\) from \(P\) does not change the span of the generators
   \(\operatorname{Tr}(tP),\operatorname{Tr}(tP')\), hence not the covered rows. \(P\) minus a single
   copy is not valid; the copies occur in pairs \(\pm f\) (\(D_a=-D_a\)) and
   \(P\) minus a pair is valid.

4. Data of sections 70, 71: reproduced. Every count in the text and in
   `r429_results.txt`, `r430_results.txt` is exactly twice the number of
   products with \(a\in\{y_0z_0,y_0w_0,z_0w_0\}\) (72 is 36 products, 48 is
   24, 6552 is 3276, and so on); the maxima agree. The table of section
   70 covers both kinds of \(P'\); the two-row products all have \(a,b\) of
   two types (same type: maximum 1 for \(k=2,3\), \(\lambda=2,3\), \(p=7\)).
   Section 69 (heuristic search) was not reproduced.

## Auditor revision (2026-12-04, run 29): sections 74 to 80 (lemmas of 74, 75, 77; R065; R066)

Second AI audit (same model family as the author; not an independent
human review). One inline annotation (after the statement of R066 in
section 79); no statement was changed. Details:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass of run 29; scripts
audits/scripts/audit_r034_claude_sec74_77.py and
audits/scripts/audit_r034_claude_sec78_80.py.

1. Sections 74, 75, 77 and R065: no gap found. Points left implicit,
   written out: (a) in the Lemma of section 74 the sum runs over
   \(l\in(L\cap Y)\setminus\{y\}\) (if \(sy\in P\), it contributes nothing to
   \(E_y\)); (b) the matching rule of sections 75, 77 uses \(p\) odd
   (\(2y_0-t\ne t\) for \(t\ne y_0\)) and \(\lambda\ne0\) (indices of \(Y\) are measured in
   steps of \(g\)); (c) R065 also needs that the \(S\)-group has no
   \(yzw\)-class at all (its generators are sums of \(S^2X\) and \(S^2Y\)
   classes, because \(P\) and \(P'\) have no monomial of type \(XY\)) and
   that the non-\(yzw\) profiles of the three groups are different, so
   that the \(yzw\)-span of all generators is the sum of the three group
   spans.

2. The degenerate case left open in R065, \(|\sigma|=p-1\) (\(s+\sigma\) = all
   variables of the group of \(s\)): at most one row as well. *Proof.*
   With \(C=\mathbb Z_p\setminus\{0\}\) the supports are \(\emptyset,\{0\},C,\mathbb Z_p\); by the
   argument of section 77 a nonzero shift maps a nonempty member to a
   member only for \(\mathbb Z_p\mapsto\mathbb Z_p\). So the \(Y\)-group span is generated by
   \(K_0\), \(E_{y_0}\) and the vectors
   \(W_t=\sum_{c\in\mathbb Z_p}([t\,s_c\,x]+[(2y_0-t)\,s_c\,x])\), \(t\ne y_0\). The sum
   \(\sum_c[t\,s_c\,x]\) is the set of the \(p\) classes \([t's'x']\) with \((t',x')\) in
   the \(g\)-orbit of \((t,x)\) and \(s'\) arbitrary; these sets are disjoint
   for different orbits, the orbit of \((y,x)\) gives \(K_0+E_{y_0}\), and the
   \(X\)-group gives the same vectors (the orbit of \((t,x)\) contains a
   pair \((y,t'')\)). Hence every element of the span is
   \(\epsilon_1K_0+\epsilon_2E_{y_0}\) plus a sum of \(W\)'s with pairwise disjoint supports of
   size \(2p\), disjoint from \(K_0\) and \(E_{y_0}\); \(E_{y_0}\) has weight \(p-1\ge2\).
   The only unit vector is \(K_0\). (Dimension \((p+3)/2\); confirmed for
   \(p=5,7,11,13\).)

3. R066, case of exactly one of \(sx\), \(sy\) in \(P\) (small GAP,
   repaired). By adding \(P'\) we may assume \(sx\in P\), \(sy\notin P\). Write
   \(L=x+M+N\), \(M\subseteq X\setminus\{x\}\), \(N\subseteq Y\setminus\{y\}\), and
   \(a=\sum_{n\in N}[xsn]\), \(b=\sum_{m\in M}[ysm]\), \(c=\sum_{m\in M,n\in N}[smn]\); the supports
   of \(K_0,a,b,c\) are pairwise disjoint (all classes contain \(s\), so
   only the trivial translation occurs). A line \(\ell(\cdot\,\cdot)\) contains
   exactly one row (line picture of section 41; needs \(\lambda\ne1\)).

   \(\varepsilon=0\). The \(Y^2S\) equations of section 79 involve only \(N\), the
   \(X^2S\) equations (written for \(P+P'=s(M+N+y)\), same span) only \(M\).
   So the \(Y\)-group gives \(\langle K_0,\,a+b,\,a+c\rangle\) if \(N\ne\emptyset\), and \(K_0\) with
   all \(E_t=[tsx]+\sum_{m\in M}[tsm]\) (\(t\in Y\)) if \(N=\emptyset\); the \(X\)-group gives
   \(\langle K_0,\,a+b,\,b+c\rangle\) if \(M\ne\emptyset\), and \(K_0\) with all
   \(E_t+E'_t=[tsy]+\sum_{n\in N}[tsn]\) (\(t\in X\)) if \(M=\emptyset\); the \(S\)-group gives
   nothing.
   - \(M,N\ne\emptyset\): the span is \(\langle K_0\rangle\) plus the even-weight combinations of
     the disjoint nonzero vectors \(a,b,c\); the only unit is \(K_0\).
   - \(M\ne\emptyset=N\): the span is \(\langle K_0\rangle\) plus the vectors
     \(v_B=\sum_{t\in B}([tsx]+\sum_M[tsm])\), \(B\subseteq Y\) (\(b=v_{\{y\}}+K_0\)); \(v_B\) has
     weight \(|B|(1+|M|)\) and contains \(K_0\) only if \(y\in B\). Units: \(K_0\),
     and \([ysm]\) when \(M=\{m\}\). At most 2 rows. The case \(N\ne\emptyset=M\) is
     symmetric.
   - \(M=N=\emptyset\) (\(P=sx\)): the span is generated by the points of the two
     lines \(\ell(sx)\), \(\ell(sy)\), each with one row. At most 2 rows.

   \(\varepsilon=1\). The Lemma of section 74 (valid for every \(L\)) gives
   \(\langle K_0,\,E_y+\sum_NE'_n\rangle=\langle K_0,a+b\rangle\) for the \(Y\)-group and
   \(\langle K_0,\,E_x+\sum_ME'_m\rangle=\langle K_0,a+b\rangle\) for the \(X\)-group; the \(S\)-group lies
   on \(\ell(xy)\ni K_0\), disjoint from the support of \(a+b\). A unit vector is
   a point of \(\ell(xy)\) (one row), or \(a+b\) when \(|M|+|N|=1\). At most 2
   rows.

   Machine check: all \(2^{2p}\) sets \(L\) (with \(x\), \(y\) allowed), both
   \(\varepsilon\), at \(p=5\), \(\lambda=2,3,4\) (122 880 configurations each), and random
   samples at \(p=7,11,13\): never more than 2 rows; 2 rows do occur with
   exactly one of \(sx,sy\) in \(P\).

4. Two remarks on the text of section 79. (a) "\(L_Y=\emptyset\): a unit needs
   \(|L_X|=1\): at most 2 rows": for \(L_X=\{l\}\) the span contains ALL
   points of the line \(\ell(sl)\); the bound uses that a line contains
   exactly one row (and \(K_0\notin\ell(sl)\)). (b) For \(\varepsilon=1\), \(x,y\notin L\),
   \(|L|\ne1\) the argument of the text gives at most ONE row: \(K_0\) is
   itself a point of \(\ell(xy)\), and that line has one row (confirmed by
   the same enumeration; also for \(L=\emptyset\), i.e. \(P=xy\), which the text
   does not mention and where the same argument applies with \(Y_1=0\)).

5. Data: the dimensions of sections 77, 78 (3 for \(|C|=1\), 2 for
   \(2\le|C|\le p-2\); 2 for \(\varepsilon=1\); \(p+1\) for \(\sigma=\emptyset\), \(\varepsilon=0\), one of
   \(L_X,L_Y\) empty) were reproduced. The "mixed" row of the table of
   section 80 was not re-run.

## Auditor revision (2026-12-04, run 29, continued): sections 81, 82

Second AI audit (same model family as the author; not an independent
human review). One inline annotation (section 80, before "No
violation"); no statement was changed. Details:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass of run 29
(continued); script audits/scripts/audit_r034_claude_sec81_82.py.

1. The equation of section 81 and the Lemma of section 82: no gap
   found. The list of matches of \(B_c(t)\) is complete, also when
   \(y\in L\) (then \(D_y(y_0-c)\) coincides with \(A(y_0-c)\) and is the fourth
   term with \(d=c\)) and when \(d=-c\), \(t-c\in L_Y\) (then \(B_c(t)\) and
   \(D_{t-c}(t)\) are the same class inside \(E_t\) and cancel; the fourth
   term is \(\beta_t\) itself). The equation was verified on a basis of the
   formal kernel of the non-\(yzw\) part for 15 000 random \((C,L)\)
   (\(p=7,11,13\)), and the support set of section 82 for every uncoupled
   \(c\). The set of section 82 has at most \(|C|+|L_Y|+1\) elements (the
   condition \(c-d\in C\), \(d\ne0\) leaves \(|C|-1\) values); "finite" means
   bounded independently of \(p\). The formula of section 81 for the
   finite set is to be read as
   \(y_0+\bigcap_c\big((c-C_0)\cup(L_Y-y_0+c)\big)\).

2. ERROR in a data statement (sections 80, 81): "mixed: at most 1 row"
   fails for harmonic \(\lambda\); see the inline note of section 80.
   Complete enumeration of the mixed forms with \(|\sigma|\le2\), \(|L|\le2\),
   \(\varepsilon=0\) at \(p=7\): for \(\lambda=3\) at most 1 row; for \(\lambda=2\) two rows occur
   exactly for \(|\sigma|=1\), \(x,y\notin L\) (168 forms with \(|L|=1\), 168 with
   \(|L|=2\)), in agreement with the later statements R067 and R071;
   never for \(|\sigma|=2\) (in agreement with R074). The same at \(p=5\),
   \(\lambda=2\) (80 and 80).

## Auditor revision (2026-12-04, run 30): sections 83 to 98 (data of 83 to 97; R067)

Second AI audit (same model family as the author; not an independent human review).
No statement of the file was changed. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 30).

**R067 (section 98): no gap found for the stated range \(l\in X\cup Y\setminus\{x,y\}\).** Every step of the
proof was redone by hand (pair equations of the \(Y\)- and \(X\)-group, the four positions of \(l\), the
case \(\varepsilon=1\), the displacement of \(U\)), and the spans written in the proof were compared, group
by group and in total, with the computed spans in every configuration at \(p=5\) (\(\lambda=2,3,4\)),
\(p=7\) (all \(\lambda\)), \(p=11\) (\(\lambda=2,3\)) by `audits/scripts/audit_r034_claude_sec98.py`. Two points
left unsaid by the proof:

1. *Case \(\varepsilon=0\), \(S\)-group.* For \(t\in S\) the generators \(t\cdot P'\), \(t\cdot P\) contain only classes of
   profile \(S^2X\), \(S^2Y\) (a \(yzw\) class would need a monomial of type \(XY\)); so the \(S\)-group has no
   \(yzw\)-part, which is why only the \(X\)- and \(Y\)-groups appear.
2. *Generic case of the \(X\)-group, last step.* After \(\gamma_{x-e}=\gamma_{l+e}=0\), the edges \(\{t,l\}\) with
   \(t\notin\{x,l,x-e\}\) can be matched only by edges through \(x-e\), which they are not (\(l\ne x-e\));
   this gives \(\gamma_t=0\) for those \(t\), in particular \(\gamma_{x+e}=0\) (the text's "\(\{x+e,l\}\) forces
   \(\gamma_{x+e}=0\)").

**Range of \(l\): the case \(l\in\{x,y\}\) (small coverage gap, repaired here).** The normal form of R064
allows \(x,y\in L\), and the registry row of R067 says "one \(l\)" without the restriction
\(l\notin\{x,y\}\) made in section 98. For \(l\in\{x,y\}\) the unit clause of R067 is false: there is
always a second unit, also for \(\varepsilon=1\). The row bound survives, with a stronger conclusion:

*Remark (auditor). Let \(P'=s(x+y)\), \(P=\sigma(x+y)+sl+\varepsilon xy\), \(\sigma=g^ds\), \(d\ne0\), \(l\in\{x,y\}\), \(p\ge5\),
\(\lambda\notin\{0,1\}\). Then the units of the \(yzw\)-span are exactly \(K_0=[sxy]\) and \(A=[\sigma xy]\), and at most
one of them is a row, for every \(\lambda\) (harmonic or not).*

*Proof.* \(P\) and \(P+P'\) have the same span together with \(P'\), and \(P+P'\) is the form with the other
\(l\); so take \(l=x\). Notation of section 98, \(A=(x-e,y-c)\).
\(\varepsilon=0\), \(Y\)-group: \(t\cdot P=[t\sigma x]+[t\sigma y]+[tsx]\); the \(Y^2S\) pairs are those of section 98, so the span is
generated by \(K_0\), \(y\cdot P=A+K_0\) and \((y-c)\cdot P'+(y+c)\cdot P\), with \(yzw\)-part
\(Z'=(x,y-c)+(x-e,y)+(x,y+c)\). \(X\)-group: \(x\cdot P=[x\sigma y]=A\) is pure; for \(t\ne x\) the \(X^2S\) part is
\((\alpha_t+\gamma_t)\{t,x\}+\gamma_t\{t-e,x-e\}\), and \(\{t-e,x-e\}\) is a pair through \(x\) only for \(t=x+e\); so
\(\gamma\) is supported on \(\{x+e\}\) and \(\alpha_{x+e}=\alpha_{x-e}=\gamma_{x+e}\) (\(x+e\ne x-e\)), giving
\(T=(x,y-c)+(x+e,y)+(x-e,y)\). \(S\)-group: no \(yzw\) class. Span \(\langle K_0,A,Z',T\rangle\); \(Z'\), \(T\),
\(Z'+T=(x,y+c)+(x+e,y)\) have weight \(\ge2\) and are disjoint from \(K_0\), \(A\): the units are \(K_0\), \(A\).
\(\varepsilon=1\): the classes \([txy]\) (\(t\ne x\) in \(X\), \(t\ne y\) in \(Y\)) are private, so the \(X\)-group gives
\(\langle K_0,A\rangle\) (\(x\cdot P=A\)), the \(Y\)-group \(\langle K_0,A+K_0\rangle\) (the pairs \(\{t,y\}\) of \(t\cdot P'\) are unmatched), and
the \(S\)-group \(\langle K_0\rangle\) exactly as in section 98 (\(\alpha_\sigma=\gamma_s\); \(\gamma_\sigma=0\) because \([\sigma sx]\) then has
coefficient \(\gamma_\sigma\)). Span \(\langle K_0,A\rangle\).
Rows: \(A=[g^ds,x,y]\) is \(K_0\) with the \(S\)-variable moved by \(d\) steps, a displacement \((-d,-\lambda d)\),
\((d,0)\) or \((0,\lambda d)\) of the line map, never from the diagonal to the diagonal (\(\lambda\ne1\), \(d\ne0\)). \(\square\)

Verified in every configuration with \(l\in\{x,y\}\) at \(p=5\) (\(\lambda=2,3\)), \(p=7\) (\(\lambda=2,3,6\)), \(p=11\)
(dimension 4 for \(\varepsilon=0\), 2 for \(\varepsilon=1\); two units; at most one row) by the same script, mode `xy`.
So with R067 the bound "at most 1 row for non-harmonic \(\lambda\), at most 2 for harmonic \(\lambda\)" holds for every
\(l\in X\cup Y\); the unit clause of R067 and of the registry row needs the hypothesis \(l\notin\{x,y\}\).
Sections 99 onward (\(|L|\ge2\)) should be read with the same question: is \(x\) or \(y\) allowed in \(L\)?

**Sections 83 to 97 (searches and data).** Read; hill-climbing and SAT results are not reproducible
here and were not re-run. Reproduced independently (`audits/scripts/audit_r034_claude_sec83_97.py`):
all seven displayed six-row pairs of sections 85, 89, 91 (row sets as stated), the "separately 2 + 1
rows" of section 90, the product of section 86 (rows 4, 6), the four products of section 87 (all 11
rows). Arithmetic of sections 85, 89, 92, 93, 97 (special values, chunk counts 984 844 = 99.06 %,
family sizes \(p^2(p-1)\binom{p-1}{2}\), counts \(6\cdot4(p-1)p^2\)) rechecked. Table of section 96: the
entries for \(p=7,11\) follow from the R067 run (two units at most; 168 and 440 configurations with two
unit rows at \(\lambda=2\), none at \(\lambda=3\)); \(p=13\) not re-run.

## Auditor revision (2026-12-04, run 31): sections 99 to 106 (R068, R069, R070, R071)

Second AI audit (same model family as the author; not an independent human review). Two inline
notes (after the statements of R068 and R071); no statement was changed. Record:
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 31); script
`audits/scripts/audit_r034_claude_sec99_106.py`.

**R068 (section 101): no gap found when \(x\notin L_X\); false when \(x\in L_X\).** The setting says "an arbitrary
set \(L\)". If \(x\in L_X\), the generator \(t\cdot P\) has the additional pair \(\{t,x\}\), which the displayed equation
counts but the proof does not (the pair \(\{u,l_j\}\) with \(l_j=x\) also occurs in \(\alpha_u\{u,x\}\); the formula for
\(\alpha\) gets the extra term \(\gamma_u\)). Counterexample: \(L_X=\{x,x-e\}\). The hypothesis \(|L_X|\ge2\) holds and
\(T^*=\{x-e,x\}\cap\{x+e,x\}=\{x\}\), so the lemma claims \(\operatorname{supp}\gamma\subseteq\{x\}\); but \(\gamma\) constant on \(X\setminus\{x\}\) is a
solution (the chain). Also \(L_X=\{x\}\): \(T^*=\emptyset\), and \(\gamma=\delta_{x+e}\) is a solution.
*Correct statement for \(x\in L_X\).* Since \(\gamma_t\,t\cdot P+\alpha_t\,t\cdot P'=\gamma_t\,t\cdot(P+P')+(\alpha_t+\gamma_t)\,t\cdot P'\) and \(P+P'\) is the form
with \(L\,\triangle\,\{x,y\}\), the possible \(\gamma\) are those of \(L_X\setminus\{x\}\): the lemma holds with \(L_X\setminus\{x\}\) in place of \(L_X\)
(hypothesis included), and \(\alpha_u\) is the stated formula for \(L_X\setminus\{x\}\) plus \(\gamma_u\). The uses of R068 in
sections 102 and 106 have \(x\notin L_X\) and are not affected.
Two steps of the proof written out (for \(x\notin L_X\)): the pairs through \(x\) are \(\alpha_u\{u,x\}\), \(\gamma_{x+e}\{x,x-e\}\) and
\(\gamma_x\{x,l\}\); in the second step the pair \(\{t-e,x-e\}\) could also be \(\gamma_{x-e}\{x-e,l\}\) with \(l=t-e\), which needs
\(t-e\in L_X\), excluded.

**Section 102, R069 (103), R070 (105): no gap found** (with \(x,y\notin L\), which is the meaning of
\(K_X,K_Y\subseteq\{k\ne0\}\)). In section 102 "a singleton \(\gamma_t\) is a solution only when the \(X^2S\) pairs of \(t\cdot P\)
cancel among themselves" omits the pairs through \(x\), which \(\alpha\) cancels; this only adds \(t=x+e\) with
\(L_X\subseteq\{x+e\}\), impossible for \(|L_X|=2\). R070 (a) is also true for \(k=d\) (the verification of
section 105 excluded it; the proof covers it, and the script confirms it).

**R071 (section 106): no gap found for \(x,y\notin L\), except one subcase not listed (small GAP, repaired);
the cases with \(x\) or \(y\) in \(L\) are not covered (coverage GAP, repaired; one exception to the unit
clause).**

1. *Missing subcase, \(\varepsilon=0\), type \((1,1)\), exactly one chain.* For \(l=x-e\), \(m\ne y-c\) the proof shows that
   \(C_X\) is in no unit, and then enumerates the nine types with \(l\in\{\text{generic},x+e,x-2e\}\); the remaining
   span for \(l=x-e\) (not generic) is not among them, and `r452.py` does not contain it. It is
   \(\langle K_0,W\rangle\) with \(W=(x-e,y-c)+(x,m)+(x-e,y)\) for generic \(m\); with in addition
   \(V_Y=(x-e,y)+(x-e,y+c)+(x,y-c)\) for \(m=y+c\), or \(U_Y=(x-e,y-2c)+(x-e,y-c)\) for \(m=y-2c\). Weights:
   \(W\): 3, \(V_Y\): 3, \(W+V_Y\): 4, \(U_Y\): 2, \(W+U_Y\): 3, and none contains \(K_0=(x,y)\). The only unit is \(K_0\).
   (In the count for \(C_X\): the other generators have at most 2 points in row \(m\), and the point
   \((x,m)\) of \(W\) is not a point of \(C_X\), so at least \(p-2\ge3\) points remain.) The symmetric case
   \(m=y-c\), \(l\ne x-e\) is the same.

2. *\(L=\{x,y\}\).* \(P+P'=\sigma(x+y)+\varepsilon xy\) has the same span together with \(P'\). \(\varepsilon=0\): the \(Y\)-group is that
   of section 98 without \(l\): \(K_0\), \(y\cdot P=[\sigma xy]=:A=(x-e,y-c)\), \(Z=(x,y-c)+(x-e,y)\); the \(X\)-group gives the
   same three vectors; the \(S\)-group nothing. \(\varepsilon=1\): the classes \([txy]\) are private, the \(X\)- and
   \(Y\)-groups give \(\langle K_0,A\rangle\), the \(S\)-group \(\langle K_0\rangle\) (section 98). Units: exactly \(K_0\) and \(A\); \(A\) is \(K_0\) with the
   \(S\)-variable moved, so at most one of them is a row, for every \(\lambda\ne1\). **So the unit clause of R071
   needs the hypothesis \(L\ne\{x,y\}\)** (as R067 needs \(l\notin\{x,y\}\)).

3. *Exactly one of \(x,y\) in \(L\).* Adding \(P'\) exchanges \(\{x,l\}\) and \(\{y,l\}\); by the symmetry \(X\leftrightarrow Y\)
   take \(L=\{l,y\}\) with \(l\in X\setminus\{x\}\). Claim: the only unit is \(K_0\) (at most one row).
   \(\varepsilon=0\), \(Y\)-group: \(t\cdot P\) has the pairs \(\{t-c,y-c\}\) and \(\{t,y\}\) (\(t\ne y\)), so with \(\alpha+\beta\) in place of \(\alpha\) the
   equations are those of section 98: \(\beta\) on \(\{y,y+c\}\), \(\alpha+\beta\) on \(\{y-c\}\), \((\alpha+\beta)_{y-c}=\beta_{y+c}\). Outputs: \(K_0\),
   \(W=A+(l,y)\), \(Z''=(x-e,y)+(l,y+c)+(x,y+c)+(x,y-c)\). \(X\)-group: the equations of section 98, each
   \(t\cdot P\) with the extra output \((t,y)\): \(K_0+W\) always; \(V=(x,y-c)+(x+e,y)+(x-e,y)\) if \(l=x+e\);
   \(U'=(x-2e,y-c)+(x-e,y)\) if \(l=x-2e\); the chain \(C=\sum_{t\ne x}(t-e,y-c)+\sum_{t\ne x,x-e}(t,y)\) if \(l=x-e\).
   \(Z''\) has two points in row \(y+c\), where nothing else has a point (for \(l=x-e\), generic: \(W+Z''\) has
   weight 4), so \(Z''\) is in no unit; \(C\) has \(p-2\ge3\) points in row \(y\) outside \(x\) and \(x-e\), where no
   other generator has a point, so \(C\) is in no unit; \(W\), \(V\), \(U'\), \(W+V\), \(W+U'\) have weights 2, 3, 2,
   3, 4 and do not contain \(K_0\).
   \(\varepsilon=1\): \(X\)-group \(\langle K_0,W\rangle\), \(Y\)-group \(\langle K_0,W\rangle\) (\(y\cdot P=A+(l,y)\) is pure). \(S\)-group, \(l=g^kx\): the \(S^2Y\)
   equation is \(\sum(\alpha_t+\gamma_t)\{t,0\}+\sum_{t\ne d}\gamma_t\{t,d\}=0\), so \(\gamma_t=0\) and \(\alpha_t=0\) for \(t\ne0,d\); in the \(S^2X\)
   equation \(\gamma_d\{d-k,-k\}\) must then pass through 0, so \(k=d\), and needs \(\alpha_{-d}=1\): impossible. So
   the \(S\)-group gives only \(K_0\), and the span is \(\langle K_0,\,A+(l,y)\rangle\).

   Hence for every 2-subset \(L\) of \(X\cup Y\): at most 1 row for non-harmonic \(\lambda\), at most 2 for
   harmonic \(\lambda\), and two rows only in the family \(\varepsilon=0\), \(L=\{g^{-d}a,g^{-2d}a\}\).

**Machine check** (all 2-subsets \(L\) of \(X\cup Y\), both \(\varepsilon\), all \(x,y,d\), \(s\) in each of the three groups; unit
vectors by a membership test for every class): \(p=7\), \(\lambda=2,3\): 160 524 configurations each;
\(p=5\), \(\lambda=2,3\): 27 000 each; \(p=11\): \(\lambda=3\) with \(S=y\) and \(\lambda=2\) with \(S=z\), two positions of \(x\),
101 640 each. For \(x,y\notin L\) the units are exactly those of R071 (also at \(p=5\), below the stated
range \(p\ge7\)); two unit rows occur only for harmonic \(\lambda\) in the \(\varepsilon=0\) families; for exactly one of
\(x,y\) in \(L\) there is one unit, for \(L=\{x,y\}\) two units and at most one row. R068: all \(L_X\) of size
1 to 3 at \(p=7,11\) (\(\lambda=2,3\)), with the counterexamples above for \(x\in L_X\). R069, R070 and the
singleton solutions used in R071 (\(\varepsilon=1\)): all \(K_X,K_Y\) of size at most 2 at \(p=7,11\).

## Auditor revision (2026-12-05, run 32): sections 107 to 116 (R072 to R076; data of 108, 109, 111, 112)

Second AI audit (same model family as the author; not an independent human review). Two inline
notes (after the statement of R072 and after the conjecture of section 109); no statement was
changed. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 32); script
`audits/scripts/audit_r034_claude_sec107_116.py`.

**General remark used below (already in run 31).** \(P\) and \(P+P'\) generate the same span together with
\(P'\), and \(P+P'\) is the same form with \(L\,\triangle\,\{x,y\}\) in place of \(L\). So every statement about "a set \(L\)" is
really a statement about the class \(\{L,\ L\triangle\{x,y\}\}\), and \(|L|\) is not an invariant when \(x\) or \(y\) is in \(L\).

**R072 (section 110): no gap found when \(x\notin L_X\); false when \(x\in L_X\).** The setting says "any \(L\)". The proof
lists the \(X^2S\) pairs of \(t\cdot P\) as \(\{t-e,x-e\}\), \(\{t,l\}\) and says that only the first can pass through \(x\); with
\(x\in L_X\) the pair \(\{t,x\}\) also does, and \(\alpha_t\) cancels it. Counterexamples: \(L_X=\{x\}\), \(t=x+e\) (the lemma
allows only \(\emptyset\), \(\{x+e\}\)); \(L_X=\{x,x-2e\}\), \(t=x-e\). Correct statement for all \(L\): the lemma with
\(L_X\setminus\{x\}\) in place of \(L_X\) (same proof; the outputs get the extra point \((t,y)\) from \(\alpha_t=1\)). For
\(x\notin L_X\) every step was checked: the pairs \(\{t,l\}\) are pairwise distinct, \(\{t-e,x-e\}=\{t,l\}\) forces
\(t=x-e\), \(l=x-2e\), and both outputs are as stated. The use in section 110 ("Consequence") has
\(x\notin L_X\).

**Conjecture of section 109 (and its copy in OPEN_PROBLEMS.md, round 457): hypothesis \(x,y\notin L\) missing.**
All the data of sections 108, 109, 111 exclude \(x,y\) from \(L\) (the counts \(776\,160=6\cdot49\cdot6\cdot2\cdot\binom{12}{3}\) show
it). As worded ("for \(|L|\ge3\) at most one row for every \(\lambda\)") the conjecture is false: for \(\varepsilon=0\),
\(L=\{x,y,g^{-2d}x\}\) the span is that of \(L=\{g^{-2d}x\}\), which has the two unit rows of R067 for harmonic
\(\lambda\); likewise \(|L|=4\), \(L=\{x,y,g^{-d}x,g^{-2d}x\}\) (R071). Machine confirmation: \(p=7\), \(\lambda=2\), \(S=y\), \(X=z\),
\(s=y_0\), \(x=z_0\), \(y=w_0\), \(\sigma=y_1\), \(L=\{z_0,z_5,w_0\}\), \(\varepsilon=0\): two unit rows. The conjecture should be stated for \(x,y\notin L\), \(|L|\ge3\), which is what the data
test. The sets containing both \(x\) and \(y\) then reduce to \(L\setminus\{x,y\}\) (so R067, R071 or the conjecture,
according to \(|L|-2\)); the sets containing exactly one of \(x,y\) form a separate family (closed under
\(L\mapsto L\triangle\{x,y\}\)) that the author's data do not cover: for \(|L|=3\) the auditor's run found at most one
row there (\(p=7\), \(\lambda=2\), \(x\) at one position, 33 264 configurations).
No theorem depends on the conjecture.

**Section 109, first paragraph (the \(|L|=3\) family gives \([\sigma xy]\)): no gap found.** Both generators and the
sum \((x-e,y-c)\) recomputed by hand.

**R073 (section 113): no gap found** ((a) for \(p\ge5\), also a special case of R075 and the lemma of
section 116; (b) for \(l\ne x\): for \(l=x\) the pair \(\{u,l\}\) also occurs in \(\alpha_u\), so the proof does not apply,
but (b) is not used anywhere).

**R074 (section 114): no gap found; also valid when \(x\in L\).** Points checked: the groups decouple;
for \(\varepsilon=0\) the rows \(y-c_1\ne y-c_2\) (both \(\ne y\)) carry the translates of \(\Gamma\triangle b\{x\}\), and nothing else has a
point there (\(K_0\), the \(\alpha\)-outputs and the points \((l,y)\) of \(B\) are in row \(y\)). One detail: if \(x\in L\) the
solution with \(\gamma=\delta_x\) has \(\alpha=\mathbf 1_{L\setminus\{x\}}\) and output \(B+K_0\), not \(B\) (\(B\) then contains \([sxy]=K_0\)); the
combination is \((a+b)K_0\), same conclusion. For \(\varepsilon=1\), \(l=x\): \(B+K_0=D_{d_1}+D_{d_2}\) has weight 2, same
conclusion; the \(S\)-group argument does not use \(k\ne0\).

**R075, lemma of section 116, R076: no gap found.** Star argument rederived: an edge from the centre
\(y-c_i\) to a non-centre lies in star \(i\) only; an edge \(\{y,y-c_i\}\) lies in the star of \(y\) and in star \(i\)
only; an edge \(\{y-c_i,y-c_j\}\) in stars \(i\), \(j\) only. In the lemma: \(\tau\in T\), \(\tau\ne c_i\) for some \(i\), gives
\(\tau=c_i-c_j\) with \(j\ne i\), so the symmetry condition applies to every \(\tau\in B'\); the walk argument is
correct (first exit from \(C\) lands in \(C'\setminus C=\{0\}\); forward and backward arcs cover the cycle). The
bound \(k\le p-2\) is sharp for the lemma (for \(k=p-1\), \(T=\mathbb Z_p^*\) and nonempty \(B'\) exist), although at
\(p=7\), \(k=6\) the unit set was still \(\{K_0\}\) in every case computed. R076 holds for \(x\in L\) as R074 does.

**Machine checks** (independent script, modes N, C, Y, K, M, D; outputs in the audit record).
R072: all \(L_X\) of size \(\le3\), all permutations, \(x\), \(d\), \(p=7\) (\(\lambda=3\)), \(p=11\) (\(\lambda=2\)): as stated for
\(x\notin L_X\) (10 584 / 116 160 cases); false in 1 008 / 2 640 of the cases with \(x\in L_X\); true in all cases
with \(L_X\setminus\{x\}\). Lemma of section 116: all \(C\), \(2\le k\le p-1\), \(p\le13\): no nonempty \(B'\) for \(k\le p-2\),
\(|T|\le1\); nonempty solutions for \(k=p-1\). \(Y\)-group kernel at \(p=7\), all \(C\): supported on \(y\) for
\(k\le5\). R074/R076: units \(=\{K_0\}\) for all \(C\) with \(2\le k\le5\), all \(L\subseteq X\) of size 1, 2 (\(x\) included),
\(\varepsilon=0\), and \(\varepsilon=1\), \(k=2\), \(|L|=1\) (dimension 2): \(p=7\), \(\lambda=2\) (140 532 configurations), \(\lambda=3\)
(70 266). Data: section 108 reproduced for \(x\) at one position (\(p=7\), \(\lambda=2\): 252 two-unit
configurations \(=3528/14\), never two rows with \(x,y\notin L\)); section 112 reproduced at \(p=7\), \(\lambda=2\)
(\(|L|=1\): one unit in all 61 740 configurations with \(X<Y\), \(l\in\{x,y\}\) included; \(|L|=2\), \(x\) at one position: 126 two-unit
configurations \(=1764/14\), never two rows). Not re-run: \(p=11\) data of 111, 112; `r455.py` (\(|L|=4\));
\(p=13\) samples of section 115.


## Auditor revision (2026-12-18, second AI audit, run 282): sections 12 to 14, second pass

No statement was changed. Full record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md,
"Audit pass 2 of sections 12 to 14"; scripts audits/scripts/audit_r034_claude_sec14_pass2.c,
audits/scripts/audit_r034_claude_sec12_14_pass2.py.

1. (Section 14, remark (ii).) The correction ranks 15, 53, 71 of the three r376 checks were reproduced by
   an independent implementation with the same tiles and integer representatives (3, 6, 5 copies).
2. (Section 14, tiles.) Exhaustive exact-cover search over all \(\gamma\), no solver: for \(\lambda=3\) tiles
   exist for \(N=5,8,11,17,20,32,44,59,68\) and for no other \(N\equiv2\pmod 3\), \(N\le68\); for
   \(\lambda=2\) exactly for \(N=5,8,11,20,35,44\) in the same range.
3. (Section 14, addition by the auditor, not a correction.) The same search continued to \(N=125\) finds
   exactly two more tiles for \(\lambda=3\):
   \(N=80\), \(m=26\), \(\gamma=1\), S-parameters \(53,36,64\), Z-parameters
   \(13,33,7,1,39,25,15,29,11,3,37,23,17,31,9,76,5,35,20,28,12,21,19\) (modulo 80);
   \(N=122\), \(m=40\), \(\gamma=61\), S-parameters \(86,110,96,44,90,118,30,112,42,108\), Z-parameters
   \(41,51,5,33,47,7,27,25,111,43,9,49,37,35,83,105,13,29,119,45,55,53,57,91,107,121,23,63,103,101\)
   (modulo 122). By Proposition R044 they give
   \(\sigma(Q_p^{(\lambda=3)})\le\frac{27}{80}p^2+O(p)\) and
   \(\sigma(Q_p^{(\lambda=3)})\le\frac{41}{122}p^2+O(p)\); \(\frac{41}{122}=0.33607<\frac{27}{80}=0.3375<\frac{23}{68}=0.33824\).
   The tile property was checked directly and the translated-copies identity was expanded at
   \(p=401,499\) (\(N=80\)) and \(p=523,647\) (\(N=122\)). There is no tile for any other
   \(N\equiv2\pmod3\), \(71\le N\le125\); \(N\ge128\) was not searched. Registry rows R044, R052 and the
   manuscript were not edited by the auditor; the explicit correction count of R052 for these tiles was
   not computed.

Verdict for sections 12 to 14, second pass: second AI audit: no gap found.

## Auditor revision (2026-12-19, second AI audit, run 284): sections 33, 34, second pass

No statement was changed. Remarks (details and commands in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 33, 34):

1. Both theorems of sections 33, 34 were re-proved by a computation with
   formal indices that does not depend on \(p\)
   (`audits/scripts/audit_r034_claude_sec33_34_pass2.py`); they hold for
   every odd \(n\) prime to 3 (\(n\ge7\), resp. \(n\ge11\)), primality is
   not used.
2. The construction of section 34 also works at \(p=5\) (\(k=1\),
   \(r_*=3\); the changes of "triple 3" and of the two-row triple are
   applied to the same product; corrections
   \((x_0x_2+x_3x_4+x_0x_3)T_2\) and \((x_1x_2+x_0x_4)R_{12}\)): full
   expansion equals \(Q_5\), 12 products. The hypothesis \(p\ge11\) of
   section 34 is sufficient, not necessary.
3. "Three is UNSAT at \(p=7\)" (section 32) was confirmed without a
   solver, by exhaustive enumeration with every row allowed to move; the
   same holds at \(p=13\) and \(p=11\) (at most three changed
   coefficients never lower the rank). "Six or fewer UNSAT at \(p=11\)"
   (section 33) is still not reproduced beyond three.

Verdict for sections 33, 34, second pass: second AI audit: no gap found.

## Auditor revision (2026-12-19, second AI audit, run 285): sections 35 to 39, second pass

No statement was changed. Remarks (details and commands in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 35 to 39;
script `audits/scripts/audit_r034_claude_sec35_39_pass2.py`):

1. The block list of section 37 was typed again from the text and agrees,
   as a formal sum, with the residual of an independent implementation of
   sections 10, 11, for all eleven known tiles of \(\lambda=3\) at three
   primes each. In every case the flattening rank of the residual equals
   the number of distinct quadric classes: grouping equal quadrics is
   optimal among corrections (quadric in \(x\)) times (invariant pure
   quadric).
2. Rows missing from the table of section 37 (window with parameters
   reduced to \((-N/2,N/2]\)): \(N=32\): \(m_Z,m_S=8,2\), \(w=93\),
   \(23/18\); \(N=44\): \(12,2\), \(w=127\), \(31/26\); \(N=59\): \(9,10\),
   \(w=195\), \(49/28\); and the auditor's tiles of run 282, \(N=80\):
   \(23,3\), \(w=261\), \(56/49\); \(N=122\): \(30,10\), \(w=354\),
   \(91/70\). For every tile R052 gives
   \(\sigma\le\frac{1+m}{N}p^2+\frac{(2m+1)w+c}{N}p+c+s\) with
   \(c=1+2m_Z+3m_S\), \(s=2m_Z+m_S\); for \(N=122\):
   \(\sigma(Q_p^{(3)})\le\frac{41}{122}p^2+236p+161\) for all primes
   \(p>354\) (full expansion checked at \(p=359\), and \(N=80\) at
   \(p=263\)).
3. Reading note: with monomial rows in the window, the R052 value is
   below \((p^2+1)/2\) at every prime only from \(p=911\) (\(N=68\)),
   \(1063\) (\(N=80\)), \(1361\) (\(N=122\)); the tile \(N=122\) beats
   \(N=68\) at every prime only beyond \(p=58913\).
4. The SAT reports of sections 37 to 39 are still not reproduced.

Verdict for sections 35 to 39, second pass: second AI audit: no gap found.

## Auditor revision (2026-12-19, audit run 286): second pass of sections 40 to 43

No statement was changed. Remarks (proofs, commands and outputs in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 40 to 43;
script `audits/scripts/audit_r034_claude_sec40_43_pass2.py`):

1. Lemma 1 of section 41 (graph criterion) was tested on its own against
   F2 elimination on every valid \(P\) with \(|P|\le2\), all \(\lambda\) for
   \(p=5,7,11\), selected \(\lambda\) for \(p=13,17\): no disagreement.
2. The counts called "not done" in section 40 have a proof for all primes
   \(p\ge5\) (Propositions C, D of the audit file). With
   \(m_0\in\{y_0z_0,y_0w_0,z_0w_0\}\) and \(m_0\notin P\): two-row products
   with \(|P|=1\): \(12(p-1)\); with \(|P|=2\): \(18(p-1)\) for non-harmonic
   \(\lambda\), and \(14(p-1)\) two-row plus \(2(p-1)\) three-row for
   harmonic \(\lambda\); share3: \(24(p-1)\), resp. \(20(p-1)\) plus
   \(2(p-1)\). The numbers \(36(p-1)\), \(48(p-1)\), \(4(p-1)\) of sections
   40 to 42 are twice these (six representatives).
3. Exact row sets. Case D(ii) of section 41: rows \(=\{r_0\}\), plus
   \(r_1\) iff \(d(m_1)=[(g^ca_0)m_1]\), plus \(r_2\) iff \(d(m_2)=G_1\)
   (the alternative "\(r_1=G_1\)" cannot occur there: \(G_1\notin\ell(m_1)\)).
   Section 43: the kinds \((1,2),(2,1),(3,0),(0,3)\) and \((1,0)\) with
   \(\alpha\alpha\) or \(\beta\beta\) give exactly one row (the text proves
   \(\le2\)); in case \((1,0)\), \(\alpha\beta\), the point \(c_v\) is covered
   for \(v=g^{-e}v_0\) only (and \(v_1=g^{-2e}v_0\)). Consequently every
   multi-row share3 product is of kind \(\alpha\beta\gamma\), \(\alpha\beta\delta\),
   \(\alpha\gamma\delta\) or \(\beta\gamma\delta\), and its rows are those of a
   sub-product of at most two monomials: the heredity conjecture R055 (c)
   holds for all \(p\ge5\) (it was already implied for three-row products
   by R056).

Verdict for sections 40 to 43, second pass: second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 287): second pass of sections 44 to 52

No statement of sections 44 to 52 is changed. Exhaustive data that supplement the hill climbing of
sections 46 and 47 (program audits/scripts/audit_r034_claude_sec44_52_pass2.c, details in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 44 to 52; three representatives
of \(m_0\)):

1. \(P'=m_0\), every valid \(P\) (sharing monomials and cancelling pairs), by \(\mathbb F_2\) elimination:
   \(p=7\), \(|P|\le 8\), all \(\lambda\): at most 2 rows for \(\lambda=3,5\), at most 3 for \(\lambda=2,4,6\);
   \(p=11\), \(|P|\le5\) (\(\lambda=2\): 3, \(\lambda=3\): 2); \(p=13\), \(\lambda=3\), \(|P|\le4\): 2. Consistent
   with R062, R063.
2. \(|P'|=2\), \(|P|=3\), every valid \(P\): at most 2 rows for non-harmonic \(\lambda\) (\(p=7,11,13\)), at
   most 3 for harmonic \(\lambda\) (\(p=5,7,11\)); observed counts \(36(p-1)\) two-row (non-harmonic),
   \(32(p-1)\) two-row and \(4(p-1)\) three-row (harmonic), three representatives of \(m_0\).
3. R057, (C1), (C2) confirmed on all configurations at \(p=23,29,31,37\) (\(\lambda=2,3\); \(p=31\): \(\lambda=3\)).
4. Reading note for section 46: "\(k=6\) at \(p=7\): one row only" concerns the all-sharing family; it
   persists for \(k=7,8\) and all \(\lambda\), while general valid \(P\) keeps 2 (resp. 3) rows up to \(|P|=8\).

second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 288): second pass of sections 53 to 60 (R059)

No statement of sections 53 to 60 is changed. Lemma Z, Lemma E (weak form), Lemma M, Step 1 (with the
case added on 2026-12-04), Steps 2 and 3 were rederived from the definitions; details in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 53 to 60. Supplements:

1. Step 2, explicit vectors: with \(u=g^{f_0}u'\), \(h=[g^{f_0}\beta\,u'\alpha]+[g^{-f_0}\beta\,u\alpha]\) and
   \(h'=[g^{f_0}\alpha\,u'\beta]+[g^{-f_0}\alpha\,u\beta]\). That the points of \(h'\) differ from \(g_1,g_2\) and from
   the points of \(h\) uses, for the pairs without a common \(S\)-variable, that the two required exponents are
   \(f_0\) and \(-f_0\) and that \(p\) is odd (not a single-variable argument). The parity argument of the text
   does not depend on it.
2. Program audits/scripts/audit_r034_claude_sec53_60_pass2.py asserts on every valid configuration, in both
   roles: Lemmas Z, E, M; Step 1; in family (A) the \(yzw\)-part of the span is exactly
   \(\langle g_1,g_2,h,h'\rangle\); in family (B) exactly \(\langle K,Q\rangle\); at most 2 rows, 2 only when both pairs
   share. No violation for \(p=5,7,11,13,17,19,23,29,31\) (\(\lambda=2\) and/or 3; all \(\lambda\) at \(p=5\)). The
   number of configurations with a disjoint pair of different types is \(12p(p-1)\) for \(P=P'\), \(12p(p-1)\) for
   (A), \(24p(p-1)\) for (B) (three representatives of the first monomial, both roles); of these
   \(24(p-1)\), \(24(p-1)\), \(48(p-1)\) cover one row (observed).
3. Steps 1 to 3 and Lemmas Z, E, M use only \(p\) odd and \(\lambda\notin\{0,1\}\); the program finds no violation at
   \(p=3\), \(\lambda=2\) either.

second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 289): second pass of sections 62 to 65 and the Lemma of section 66

No statement of these sections is changed. R060, the Reduction lemma, "Group \(W\)", the corrected "Groups
\(U\), \(V\)" criterion, R061 (with the repair of 2026-12-04), section 64, R062 and the Lemma of section 66
were rederived from the definitions before reading the proofs; details in
audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 62 to 66. Supplements:

1. Sharper form of R060 (same proof): for any sum \(P\) of monomials of type \(UV\) the number of covered rows
   is \(1+[\)exactly one line \(L^*\ne\ell(m_0)\) carries monomials of \(P\) and \(\gcd(\sigma_{L^*},x^p-1)=1\) over
   \(\mathbb F_2]\). Verified as an equality on all \(P\) with \(|P|\le3\) at \(p=5,7,11\), \(|P|\le2\) at
   \(p=13,17\), and on random \(P\) of any size on one or two lines.
2. Reading notes. (a) In section 63, \(P\) may also contain \(m_0\) itself; it contributes only grounded classes
   and is deleted like a translate (\(f=0\) in (iii)). (b) The counts "(20)" of section 66 are sums over the
   six representatives of `r399.py`; for one \(m_0=y_0z_0\) at \(p=11\), \(\lambda=2\) they are 10 for each of the four
   kinds (\(p-1\) at \(p=5,7,13\)). (c) In R061(b) a single \(\gamma\) or \(\delta\) gives 2 rows except when the row
   of its line is the grounded point (then 1).
3. New program audits/scripts/audit_r034_claude_sec62_66_pass2.py: all \(P\) of at most 4 sharing monomials at
   \(p=11\) (\(\lambda=2,3\)), at most 3 at \(p=13,17\), and random large \(P\) (including full \(W\)-sets) for
   \(p\le23\): no violation of R061(a), R061(b), R062, the Lemma of section 66 or the corrected \(U\), \(V\)
   criterion (tested as a dimension count); three rows only for \(\lambda=2\) and a single \(\gamma\) or \(\delta\).

second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 290): second pass of sections 66 (data), 67, 68 (R063)

No statement of these sections is changed. R063 was rederived from the definitions before reading the proof;
record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 66 to 68. The rederivation gives the
exact set of covered rows in the case \(\Gamma\ne\emptyset=\Delta\), which contains R063 and the bounds of section 64 and of
the Lemma of section 66, and settles the observation of the first pass (item 5 of the Auditor revision of
run 27).

Coordinates. \(g\) acts simply transitively on each group; put \(u_k=g^ku_0\), \(v_k=g^kv_0\), \(w_k=g^kw_0\) for a
base point \(w_0\in W\). Every \(yzw\) class has a unique representative \([u_0,v_x,w_y]\); call it \((x,y)\in\mathbb Z_p^2\)
(\([u_a,v_b,w_c]=(b-a,c-a)\)). Lines of type \(UV\) are the columns \(x=\) const, lines of type \(UW\) the lines
\(y=\) const, lines of type \(VW\) the lines \(y-x=\) const; \(\ell(m_0)\) is the column \(x=0\). The rows form an affine
line \(D\) of slope \(\mu\notin\{0,1,\infty\}\) (\(\mu=1/\lambda\) for \((U,V,W)=(y,z,w)\)). A class \(\{u,v,v'\}\) of profile \(V^2U\)
has a unique representative \([u_0,v_i,v_j]\); call it \(\{i,j\}\); the grounded ones are the \(\{0,t\}\).
Write \(P=\sum_{a\in A}(u_0,v_a)+\sum_{b\in B}(u_b,v_0)+\sum_{c\in C}(u_0,w_c)\) with \(A,B\subseteq\mathbb Z_p\setminus\{0\}\), \(C=\Gamma_W\ne\emptyset\). Then

- \(E_{w_c}\) has \(yzw\)-part \(\sum_{a\in A}(a,c)+\sum_{b\in B}(-b,c-b)\);
- \(E_{v_x}\) has \(yzw\)-part \(\sum_{c\in C}(x,c)\) and \(V^2U\)-part \(\sum_{a\in A\setminus\{x\}}\{x,a\}+[x\ne0]\sum_{b\in B}\{x-b,-b\}\);
- the \(U\)-group and \(E_{v_0}\) contribute grounded classes only, and the \(W\)-group enters through
  \(\varepsilon Y_W\), \(Y_W=\sum_{c\in C}E_{w_c}\) (sections 63, 64, Auditor revision of run 27, item 1).

So a row off \(\ell(m_0)\) is covered iff for some \(\varepsilon\in\{0,1\}\) and \(T\subseteq\mathbb Z_p\setminus\{0\}\): (V) the \(V^2U\)-part of
\(\sum_{x\in T}E_{v_x}\) has no class \(\{i,j\}\) with \(i,j\ne0\), and (R) the vector
\[(\varepsilon A\,\triangle\,T)\times C\;+\;\varepsilon\sum_{b\in B}\{-b\}\times(C-b)\]
is that row.

**Proposition (auditor; case \(\Gamma\ne\emptyset=\Delta\), any odd prime \(p\), any \(\lambda\notin\{0,1\}\)).**
(1) If \(|\Gamma_W|\ge2\), the only covered row is \(d(m_0)\).
(2) If \(\Gamma_W=\{w_c\}\), the covered rows are \(d(m_0)\) and exactly the points of \(D\) of the following two
forms: (a) \((x,c)\), \(x\ne0\), with \(A\subseteq\{x,2x\}\), \(B\subseteq\{x,-x\}\) and \(2x\in A\iff-x\in B\); (b) \((-b,c-b)\) when
\(B=\{b\}\) and \(A\subseteq\{b\}\).
(3) Hence three rows occur iff \(B=\{b\}\), \(A\subseteq\{b\}\) and both \((b,c)\) and \((-b,c-b)\) lie on \(D\) (if \(p\ge5\));
this forces \(\mu=1/2\), i.e. \(\lambda\) harmonic in the two assignments of the groups where the slope is \(1/2\),
and gives exactly \(2(p-1)\) three-row products for each such assignment (the 20 at \(p=11\), 12 at \(p=7\) of
the run 27 revision). The case \(\Gamma=\emptyset\ne\Delta\) is the same with \(U\) and \(V\) exchanged.

*Proof.* Let \(S=\varepsilon A\triangle T\) and \(B'=-B\); in the column \(x\ne0\) the vector (R) is
\([x\in S]\,C+\varepsilon[x\in B']\,(C+x)\).

(1) If \(\varepsilon=0\), (R) is \(T\times C\), a single point only if \(|C|=1\). Let \(\varepsilon=1\). If \(C=\mathbb Z_p\), every column
of (R) is empty or full. If \(2\le|C|<p\), then \(C+x\ne C\) for \(x\ne0\) (\(p\) prime), so the column \(x\) is nonzero
for every \(x\in S\cup B'\); a single point needs \(S\cup B'=\{x^*\}\), and the column is \(C\), \(C+x^*\) or
\(C\triangle(C+x^*)\), of sizes \(|C|\), \(|C|\), and an even number. None is 1.

(2) \(C=\{c\}\). For \(\varepsilon=0\): \(T=\{x\}\), the row is \((x,c)\), and (V) reads: the classes \(\{x,a\}\),
\(a\in A\setminus\{x\}\) (none grounded, pairwise distinct) and \(\{x-b,-b\}\), \(b\in B\) (pairwise distinct since \(2x\ne0\);
grounded iff \(b=x\)) cancel. \(\{x,a\}=\{x-b,-b\}\) iff \(b=-x\), \(a=2x\). This is (a). For \(\varepsilon=1\): the points
\((x,c)\), \(x\in S\), and \((-b,c-b)\), \(b\in B\), are pairwise distinct, so \(|S|+|B|=1\). If \(B=\emptyset\), \(T=A\triangle\{x\}\)
and the coefficient of \(\{i,j\}\) in (V) is \([i=x]A(j)+[j=x]A(i)\), so \(A\subseteq\{x\}\), a case of (a). If
\(B=\{b\}\), \(S=\emptyset\): \(T=A\), the row is \((-b,c-b)\), the \(\alpha\)-classes cancel in pairs and the classes
\(\{x-b,-b\}\), \(x\in A\), are distinct and grounded iff \(x=b\): this is (b).

(3) \(D\) meets the line \(y=c\) once, so (a) gives at most one row and (b) at most one. With \(B=\{b\}\),
\(A\subseteq\{b\}\), (a) holds for \(x=b\), and for \(x=-b\) only if \(-2b\in A\), i.e. \(3b=0\). The two points on \(D\):
\(c=\mu b+\nu\), \(c-b=-\mu b+\nu\), so \(2\mu=1\). \(\square\)

Consequences. (i) For one orbit product with monomial \(P'\), three rows occur only with a single \(\gamma\) and no
\(\delta\) (or a single \(\delta\) and no \(\gamma\)), exactly one \(\beta=(g^eu_0,v_0)\) (resp. \(\alpha\)), and at most one further monomial, necessarily
\((u_0,g^ev_0)\); the "at most 2" of section 67 for \(|\Gamma_W|=2\) and of the Lemma of section 66 for \(|\Gamma_W|\ge3\) is in fact
"exactly 1" (this is what `r427.py` and all auditor runs saw). (ii) The harmonic condition enters only through
the slope of \(D\) in step (3); parts (1), (2) do not depend on \(\lambda\). (iii) For \(p=3\) part (3) changes (then
\(-2b=b\)); R063 assumes \(p\ge5\).

Test (audits/scripts/audit_r034_claude_sec67_68_pass2.py, literal span of all generators and grounds, six
ordered choices of the groups of \(u_0,v_0\); the SET of covered rows is compared with the Proposition):
every \((A,B,C)\) at \(p=3\), \(p=5\) (all \(\lambda\)) and \(p=7\) (all \(\lambda\); 3 121 152 products each); all
\(|A|,|B|\le3\) at \(p=11\) (\(\lambda=2,3\)), \(\le2\) at \(p=11\) (\(\lambda=6,10\)), \(p=13\) (\(\lambda=2,7\)), \(p=17\) (\(\lambda=9\)), with
every \(|C|=1\) and sampled larger \(C\); random products at \(p=19,23,29,31\). No mismatch.

second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 291): second pass of sections 69 to 73 (R064)

Nothing in the statements or proofs of sections 72, 73 is changed. R064 was rederived by hand once more and found
correct; it also holds for \(p=3\) (the first pass started at \(p=5\)). Three additions.

**1. The rows depend only on the span of \(P\) and \(P'\) (remark on section 69).** Since \(\operatorname{Tr}(P'P')=0\)
(the pair \((a,b)\) is counted twice), \(P+P'\) is valid whenever \(P\) is, and the generators \(\operatorname{Tr}(tP)\),
\(\operatorname{Tr}(tP')\) span the same space for \(P\) and for \(P+P'\). So every statement "for \(|P|\ge2\)" must be read
for the smaller of \(|P|\), \(|P+P'|\). Literally, the last sentence of section 69 has the counterexample
\(P'=y_0z_0+y_1w_0\), \(P=y_0z_0+y_1z_0+y_1w_0=P'+y_1z_0\) (\(p=5\) or \(7\), \(\lambda=2\)): valid, \(|P|=3\), 3 rows, the same
rows as for the monomial \(P=y_1z_0\) (the R054 configuration with the roles exchanged, as section 69 says). The
sentence is a report of a search, not a claim; the hill climbing did not visit these \(P\).

**2. Section 69 replaced by exhaustive enumeration at small \(p\).** Every binomial \(P'\) up to translation (555 at
\(p=5\), 1533 at \(p=7\)), every valid \(P\) with \(|P|\le4\) (monomials of \(P'\) allowed), \(\lambda=2,3\); maximum number of rows
over the \(P\) with \(|P|\le|P+P'|\):

| \(P'\) | \(|P|=1\) | \(|P|=2\) | \(|P|=3\) | \(|P|=4\) |
|---|---|---|---|---|
| disjoint | 3 (\(\lambda=2\); \(\lambda=3=1/2\) at \(p=5\)), 2 (\(p=7\), \(\lambda=3\)) | 1 | 1 | 1 |
| sharing, same type | 2 | 1 | 1 | 1 |
| sharing, two types, \(p=7\), \(\lambda=3\) | 2 | 2 | 1 | 1 |
| sharing, two types, harmonic (\(p=5\); \(p=7\), \(\lambda=2\)) | 2 | 2 | 2 | 2 |

(\(p=5\): both \(\lambda=2\) and \(\lambda=3=1/2\) are harmonic.) The same enumeration at the author's prime \(p=11\) (5973
binomials, \(|P|\le3\), \(\lambda=2,3\)) gives the same columns \(|P|=1,2,3\) (\(\lambda=3\): rows 1 and 3 of the table; \(\lambda=2\):
rows 1 and 4). So at these primes a binomial \(P'\) with \(2\le|P|\le4\) (\(\le3\) at \(p=11\)) never
exceeds 2 rows, modulo \(P\mapsto P+P'\); consistent with R059, with the table of section 70 and with section 76.
Histograms: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 2 of sections 69 to 73.

**3. Normal form for a sharing binomial of ONE type (not in the file; the analogue of R064).**

*Proposition (auditor).* Let \(p\) be an odd prime, \(\lambda\ne0\), \(P'=s(x+x')\) with \(s\in S\), \(x\ne x'\) in the same group
\(X\ne S\), \(T\) the third group, \(P\) a sum of cross monomials. Then \(\operatorname{Tr}(PP')=0\) iff
\[
P=s\,L+\sigma\,(x+x')+\sum_{f\in D}\bigl(g^fP'+g^{-f}P'\bigr),
\]
with \(L\) a sum of variables of \(X\cup T\), \(\sigma\) a sum of variables of \((S\setminus\{s\})\cup T\), \(D\) a set of exponents
taken up to sign. The kernel of \(P\mapsto\operatorname{Tr}(PP')\) has dimension \(2p+(2p-1)+(p-1)/2=(9p-3)/2\). Differences
from R064: no \(\varepsilon\)-term (\(xx'\) is not a cross monomial); \(\sigma\) may contain variables of the third group; and
two translates meet the sharing monomials (below).

*Proof.* Index each group by \(\mathbb Z_p\) so that \(g\) adds 1 to every index (divide the indices of the \(w\)-group
by \(\lambda\)), with \(s=S_0\), \(x=X_0\), \(x'=X_d\), \(d\ne0\); \(a=S_0X_0\), \(b=S_0X_d\). A monomial \(m\) contributes \([ma]\) if
\(m\cap a=\emptyset\) and \([mb]\) if \(m\cap b=\emptyset\). Monomials containing \(S_0\) contribute nothing (the term \(sL\)).
Classes of different profiles are different.

Profile \(SX^2T\) (from \(m=X_jT_k\)): every such set contains \(S_0\) as its only \(S\)-variable, so equal classes are
equal sets. The sets are \(\{S_0,T_k,X_j,X_0\}\) and \(\{S_0,T_k,X_j,X_d\}\) for \(j\notin\{0,d\}\) and \(\{S_0,T_k,X_0,X_d\}\), the last
one from \(X_0T_k\) (with \(b\)) and from \(X_dT_k\) (with \(a\)); otherwise pairwise distinct. So \(P\) has no \(X_jT_k\),
\(j\notin\{0,d\}\), and \(X_0T_k\in P\) iff \(X_dT_k\in P\): the part \(\sigma_T(x+x')\).

Profile \(S^2XT\) (from \(m=S_iT_k\), \(i\ne0\)): \([ma]=\{S_i,S_0,T_k,X_0\}\), \([mb]=\{S_i,S_0,T_k,X_d\}\). Two classes with the
same \(X\)-variable are equal only as sets (same monomial). Here the single \(X\)-variables \(X_0\), \(X_d\) are NOT the
same, and there is a nontrivial coincidence: \(g^{d}\{S_i,S_0,T_k,X_0\}=\{S_{i+d},S_d,T_{k+d},X_d\}\) is a \(b\)-class iff
\(i=-d\), namely \([S_{-d}T_k\cdot a]=[S_dT_{k+d}\cdot b]\). So \([ma]\) has a second source only if \(i=-d\), and \([mb]\) only if
\(i=d\). As \(d\ne-d\), every \(m=S_iT_k\) has a class with no other source: \(P\) contains no such monomial.

Profile \(S^2X^2\) (from \(m=S_iX_j=:(i,j)\), \(i\ne0\)): \(\alpha(i,j)=[ma]\) for \(j\ne0\), \(\beta(i,j)=[mb]\) for \(j\ne d\). Write
\((i;u,v)\) for the class of \(\{S_i,S_0,X_u,X_v\}\); \((i;u,v)=(i';u',v')\) iff they are identical or \(i'=-i\),
\(\{u',v'\}=\{u-i,v-i\}\). With \(\alpha(i,j)=(i;j,0)\), \(\beta(i,j)=(i;j,d)\) this gives the complete list of the other sources
of a class:

- \(\alpha(i,j)\): (A1) \(\alpha(-i,-i)\) if \(j=i\); (A2) \(\beta(i,0)\) if \(j=d\); (A3) \(\beta(-i,-i)\) if \(j=i+d\); (A4) \(\beta(d,j+d)\) if \(i=-d\).
- \(\beta(i,j)\): (B1) \(\beta(-i,d-i)\) if \(j=i+d\); (B2) \(\alpha(i,d)\) if \(j=0\); (B3) \(\alpha(-i,d-i)\) if \(j=i\); (B4) \(\alpha(-d,j-d)\) if \(i=d\).

Here \((i,i)=g^ia\), \((i,i+d)=g^ib\), \((i,0)\) and \((i,d)\) are the monomials sharing \(x\), resp. \(x'\); note
\((d,d)=g^da\) and \((-d,0)=g^{-d}b\) are both. The vectors \((i,0)+(i,d)=S_i(x+x')\) are valid by (A2)/(B2), and
\(g^fP'+g^{-f}P'=(f,f)+(f,f+d)+(-f,-f)+(-f,d-f)\) is valid: \(\alpha(f,f)=\alpha(-f,-f)\), \(\beta(f,f+d)=\beta(-f,d-f)\),
\(\alpha(f,f+d)=\beta(-f,-f)\) (both exist iff \(f\ne-d\)), \(\beta(f,f)=\alpha(-f,d-f)\) (both exist iff \(f\ne d\)).

Conversely let \(U\) be the set of the \((i,j)\in P\), \(i\ne0\); its classes cancel.
(a) If \(j\notin\{0,d,i,i+d\}\): only (A4), (B4) can apply; if \(i\ne-d\), \(\alpha(i,j)\) has no other source, and if \(i=-d\),
\(\beta(i,j)\) has none. So \(U\) has no such monomial.
(b) Add \(S_i(x+x')\) for every \((i,0)\in U\): now no \((i,0)\) is in \(U\), so no class \(\beta(i,0)\) occurs.
(c) Fix a half system \(H\ni d\) of \(\mathbb Z_p\setminus\{0\}\). For \(f\in H\) with \((f,f)\in U\) add \(g^fP'+g^{-f}P'\), and for
\(f=d\) also \(S_{-d}(x+x')\), to keep \((-d,0)\) out. Now \((f,f)\notin U\) for \(f\in H\), in particular \((d,d)\notin U\).
(d) \((i,d)\in U\) with \(i\ne\pm d\): for \(\alpha(i,d)\), (A1), (A3), (A4) do not apply and (A2) is excluded by (b):
impossible. So the only possible monomial \((i,d)\) is \((-d,d)\).
(e) \((-f,-f)\in U\), \(f\in H\): \(\alpha(-f,-f)\) has the sources \(\alpha(f,f)\) (absent by (c)), \(\beta(-f,0)\) if \(f=-d\) (absent, and
\(-d\notin H\)), \(\beta(d,0)\) if \(f=d\) (absent): impossible. So \(U\) contains no \((i,i)\).
(f) \((i,i+d)\in U\), \(i\ne-d\): \(\alpha(i,i+d)\) has the only other source \(\beta(-i,-i)\), absent by (e): impossible.
(g) \(U\subseteq\{(-d,d)\}\): the other sources of \(\alpha(-d,d)\) are \(\beta(-d,0)\) (A2) and \(\beta(d,2d)\) (A4), absent by (b), (c) and
by (f). So \(U=\emptyset\). The vectors are independent: \(g^fP'+g^{-f}P'\), \(f\in H\), is the only one containing \((f,f+d)\). \(\square\)

Test (audits/scripts/audit_r034_claude_sec69_73_pass2.py, mode E): for every sharing binomial up to translation
the kernel of \(P\mapsto\operatorname{Tr}(PP')\) was computed by Gaussian elimination and equals the span above (same type,
dimension \((9p-3)/2\)) resp. the R064 span (two types, \((7p-1)/2\)): \(p=3\) (\(\lambda=1,2\)), 5 (2, 3), 7 (2, 3, 5),
11 (2, 3, 6), 13 (3, 4). For disjoint binomials the kernel dimension takes several values (for example 6, 7, 8,
9 and 30 at \(p=7\); the value \((9p-3)/2\) exactly for \(P'=a+g^fa\), checked at \(p=5,7\)); no normal form is proposed for them.

The row count for this one-type normal form is not proved here (data: at most 2 rows, and at most 1 when
\(2\le|P|\le4\) modulo \(P\mapsto P+P'\), \(p=5,7\), and \(|P|\le3\) at \(p=11\)).

second AI audit: no gap found.

## Auditor note (2026-12-19, audit run 292): second pass of sections 81, 82

Second AI audit (same model family as the author; not an independent human review). No statement of
the file was changed. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 292); script
audits/scripts/audit_r034_claude_sec81_82_pass2.py.

The equation of section 81 and the Lemma of section 82 were rederived (the four matches of \(B_c(t)\) are
complete) and the Lemma was tested as a statement about the whole solution space: no gap found. One
addition, on the sentence of section 82 "the support need not be finite a priori" (fully coupled case):
it is in fact not bounded independently of \(p\) in one explicit family, and only there in the data.

*Proposition (auditor).* Setting of section 81 (\(\varepsilon=0\), \(p\ge5\)). There is a combination with vanishing \(Y^2S\) part
and \(\beta_t=1\) for every \(t\in Y\) if and only if \(L_Y\setminus\{y\}\) equals \(g^{-C}y=\{y_0-c:\ c\in C\}\) or its complement in
\(Y\setminus\{y\}\). (In the first case every \(c\) is coupled; in the second none is.)

*Proof.* For a monomial \(m=uv\), \(u\in S\), \(v\in Y\), let \(N(m)=\sum_{t\in Y\setminus\{v\}}[t\,u\,v]\), the \(Y^2S\) part of \(\sum_{t\in Y}t\cdot m\). Since
\(\sum_{t\in Y}t\) is invariant, \(N(g^jm)=N(m)\); and \(N(sv)\) is, in the normalized pairs, the star \(\sum_{t\ne v}\{t,v\}\) at \(v\). The
monomials of \(P\) with a \(Y\)-variable are \(g^cs\cdot y=g^c(s\cdot g^{-c}y)\), \(c\in C\), and \(s\,l\), \(l\in L_Y\). So the \(Y^2S\) part of
\(\sum_{t\in Y}t\cdot P\) is the sum of the stars at the points of \(D=(y_0-C)\,\triangle\,L_Y\), that is the set of pairs \(\{u,v\}\) with
exactly one element in \(D\). The generators \(t\cdot P'\) only supply pairs through \(y_0\), each of them freely. Hence
a solution with \(\beta\equiv1\) exists iff no pair inside \(Y\setminus\{y\}\) is cut by \(D\), i.e. iff \(D\setminus\{y\}\) is empty or all of
\(Y\setminus\{y\}\). \(\square\)

For \(|C|=|L|=1\) the first case is \(l=g^{-d}y\): the constant solution \(\kappa\) of the fourth bullet of section 98
(there in the \(X\)-group). Data (same script; all \(C\), all \(L_Y\) with \(y\) allowed, all \(y_0\), all group
assignments at \(p=5,7\), \(\lambda=2,3\); sampled with forced coupling at \(p=11,13,17\)): the criterion above
holds in every configuration; when every \(c\) is coupled and \(L_Y\setminus\{y\}\ne g^{-C}y\), the set of \(t\) with \(\beta_t\ne0\)
in some solution had at most \(|C|+|L_Y|+1\) elements in every configuration (not proved); when some \(c\) is
uncoupled, the support lies in the set of the Lemma for every uncoupled \(c\) (as proved).

## Auditor note (2026-12-19, audit run 293): second pass of sections 99 to 106 (R068 to R071)

Second AI audit (same model family as the author; not an independent human review). No statement of
the file was changed. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 293); script
audits/scripts/audit_r034_claude_sec99_106_pass2.py.

All proofs of sections 101, 102 (proved paragraph), 103, 105, 106 were rederived, the nine "no chain"
types of the \((1,1)\) case of R071 by hand, and R071 (with the hypotheses of the run 31 notes) was tested
as one exact statement on the joint \(yzw\)-span for every 2-subset \(L\) of \(X\cup Y\) (exhaustive at
\(p=5,7,11\); sampled at \(p=13,17\)): no gap found. Two additions.

*1. R070 (b), sharper support (proved).* In the uncoupled case (\(-d\notin K_X\cup K_Y\)) the proof of (b) shows
\(\gamma_u=[-u\in K_X]\gamma_{d-u}=[-u\in K_Y]\gamma_{d-u}\) for every \(u\notin\{0,d\}\). Since \(d-u\notin\{0,d\}\) as well, the same identity
at \(d-u\) reads \(\gamma_{d-u}=[u-d\in K_X]\gamma_u=[u-d\in K_Y]\gamma_u\). Hence
\[\operatorname{supp}\gamma\ \subseteq\ \{0,d\}\cup\{u:\ -u\in K_X\cap K_Y\ \text{and}\ u-d\in K_X\cap K_Y\},\]
and \(\gamma_u=\gamma_{d-u}\) on the second set (for \(u=d/2\) the condition is \(-d/2\in K_X\cap K_Y\), the family of R069). In the
kernels computed (all \(K_X,K_Y\) of size at most 3 at \(p=5,7\), at most 2 at \(p=11,13\)) the set of R070 (b) is
attained only at \(p=5\); the set above is also attained in few kernels only (usually \(d\) is absent from the support,
sometimes a pair \(u,d-u\)); it is an inclusion, not a description of the support.

*2. R071, case \(\varepsilon=0\), type \((1,1)\): two coincidences.* The generators listed in the proof are not always
distinct: \(V_X=V_Y\) when \(l=x+e\), \(m=y+c\) (both are \((x,y-c)+(x+e,y+c)+(x-e,y)\)), and \(U_X=U_Y\) when \(l=x-2e\),
\(m=y-2c\) (both are \((x-2e,y-c)+(x-e,y-2c)\)); with \(C_X=C_Y=W\) for two chains this gives
\[\dim(yzw\text{-span})=2+[l\ \text{special}]+[m\ \text{special}]-[\text{same kind}]-[\text{both chains}],\]
special meaning \(g^{d}a\), \(g^{-2d}a\) or \(g^{-d}a\) of the own \(a\in\{x,y\}\) (confirmed in every configuration). The unit
analysis is not affected: in each of the nine types the listed vectors other than \(K_0\) have pairwise
disjoint supports of size at least 2, none containing \(K_0\).

*Data.* The dimension of the \(X\)-group solution space of section 101 (bounded there by \(|L_X|+3\)) was at most 3
in every kernel computed (\(|L_X|\le3\), \(p\le17\)); not proved.

## Auditor note (2026-12-19, audit run 293): second pass of sections 107 to 116 (R072 to R076)

Second AI audit (same model family as the author; not an independent human review). No statement of
the file was changed. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 293); script
audits/scripts/audit_r034_claude_sec107_116_pass2.py.

The proofs of sections 109 (first paragraph), 110, 113 to 116 were rederived, and R074, R076 were tested
as exact statements on the joint \(yzw\)-span (all \(C\) with \(2\le|C|\le p-2\) at \(p=5,7\); sampled at \(p=11,13\)): no gap
found. Two additions.

*1. The excluded case \(k=p-1\) of R076 (proved).*

**Proposition (auditor).** Let \(p\ge5\), \(P'=s(x+y)\), \(P=\sum_{u\in S\setminus\{s\}}u\,(x+y)+sL\) with \(L\) a nonempty proper subset of \(X\)
(or of \(Y\)), \(\varepsilon=0\). Then \(K_0\) is the only \(yzw\) unit vector of the span.

*Proof.* Replace \(P\) by \(Q=P+P'=N(x+y)+sL\), \(N=\sum_{u\in S}u\) (same span together with \(P'\)). Let \(e',c'\ne0\) be the \(X\)-, \(Y\)-shifts of
\(g\) and \((u,v)=[s\,u\,v]\). Since \([g^js\,u\,v]=(u-je',v-jc')\), the \(yzw\)-part of \(N\,u\,v\) is the *line*
\(\ell(u,v)=\{(u,v)+j(e',c')\}\): \(p\) points, one in every row (value of the \(Y\)-coordinate) and one in every column.
For \(t\in Y\setminus\{y\}\) the \(Y^2S\) part of \(N\,y\,t\) is the set \(O_\delta\) of the \(p\) translates of the pair \(\{y,t\}\), \(\delta=\pm(t-y)\); the \(O_\delta\) are
pairwise disjoint, and \(O_\delta\) contains two pairs through \(y\) and \(p-2\) others.
\(S\)-group: no \(yzw\) output. \(Y\)-group: \(t\cdot Q=\ell(x,t)+\sum_{l\in L}(l,t)+O_{t-y}\), \(t\cdot P'=(x,t)+\{t,y\}\). The pairs of \(O_\delta\) not through \(y\) force
\(\beta_{y+\delta}=\beta_{y-\delta}\), and then \(\alpha_t=0\) for \(t\ne y\). So the \(Y\)-group contributes \(K_0\), \(F_0=\ell(x,y)+\sum_l(l,y)\) and, for every \(\delta\ne0\) up to
sign, \(F_\delta=\ell(x,y+\delta)+\ell(x,y-\delta)+\sum_l[(l,y+\delta)+(l,y-\delta)]\). \(X\)-group: the \(yzw\)-output of \(t\cdot Q\) is \(\ell(t,y)\), that of \(t\cdot P'\) is \((t,y)\).
Take any combination; let \(\mathcal L\) be the set of lines with odd multiplicity, \(m=|\mathcal L|\), and \(D\) the set of rows \(y\pm\delta\) with
\(F_\delta\) present. A row \(v\ne y\) contains exactly the \(m\) line points (distinct columns) and, if \(v\in D\), the points of
the columns \(L\) (mod 2). Suppose the combination has at most one point.
(i) \(m=0\): then \(D=\emptyset\) (two rows with \(|L|\ge1\) points otherwise).
(ii) \(m=1\): a row outside \(D\) has one point, and the number of such rows \(\ne y\) is even, so \(D\) is everything; a row
\(v\) is then empty only if \(L\) is the single column of the line in row \(v\), which happens for at most one \(v\); the
other \(p-2\ge3\) rows are nonempty. Impossible.
(iii) \(m\ge2\): rows outside \(D\) have \(m\ge2\) points, so \(D\) is everything, and in at least \(p-2\ge3\) rows the columns of
\(\mathcal L\) equal \(L\). The columns of \(\mathcal L\) in row \(v\) are \(T+(v-y)e'/c'\) (\(T\) the columns in row \(y\)); two such rows give
\(L=L+\kappa\), \(\kappa\ne0\), so \(L=\emptyset\) or \(L=X\). Excluded.
So \(m=0\), \(D=\emptyset\). The lines present are \(\ell(x,y)\) (from \(bF_0\)) and \(\ell(t,y)\), \(t\in\Gamma=\operatorname{supp}\gamma\), pairwise distinct; hence \(\Gamma=b\{x\}\).
The \(X^2S\) pairs of \(x\cdot Q\) are \(\{x,l\}\), \(l\in L\setminus\{x\}\), so \(\alpha=b\,\mathbf 1_{L\setminus\{x\}}\) off \(x\), and the \(X\)-part is
\(b\big(\ell(x,y)+\sum_{l\in L\setminus\{x\}}(l,y)\big)+a'K_0\). Adding \(bF_0\) leaves a multiple of \(K_0\). \(\square\)

With R076 this gives: for \(2\le k\le p-1\) distinct \(\sigma_i\), \(\varepsilon=0\) and \(L\) inside one group (proper if \(k=p-1\)), the only unit
is \(K_0\). Machine check: all nonempty \(L\) in one group, all \(x,y\), all group assignments at \(p=5,7\) (\(\lambda=2,3\)), sampled
\(L\) at \(p=11\). For \(L\) the whole group (not covered by the proof) the computed unit set is also \(\{K_0\}\).

*2. \(|\sigma|=1\), \(|L|=3\) with \(x\) or \(y\) in \(L\) (data; complements section 108 and the run 32 note).* For every 3-subset \(L\) of
\(X\cup Y\), exhaustively at \(p=5,7\) and sampled at \(p=11,13\): if \(x,y\notin L\) the unit set is \(\{K_0\}\), plus \([\sigma xy]\) exactly in the
two \(\varepsilon=0\) families of section 108 (also at \(p=5\)); if \(x,y\in L\) it is the unit set of R067 for the third element;
if exactly one of \(x,y\) is in \(L\) there is at most one unit row, and a second unit exactly for
\[\varepsilon=0,\qquad L=\{a,\ g^{d}x,\ g^{d}y\},\quad a\in\{x,y\},\]
namely \([\sigma xy]\) (an \(S\)-move of \(K_0\), never a second row); \((p-1)p^2\) configurations per group assignment and per \(a\).
This family is not in the author's data (which have \(x,y\notin L\)); no proof is given here.
