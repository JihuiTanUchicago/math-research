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
