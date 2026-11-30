# Cross-check of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md by the Claude research session

Date: 2026-11-30 (round 331). File audited as of commit 3daf9d7. AI
cross-check, not a human review. The literature paragraph (Karam) was not
checked against the paper.

## Verdict

LB05, LB06, LB07: no gap found. All listed witnesses re-verified by an
independent script. One remark on R010 usage (below). R032 of this session
(sigma = 2 for XOR8 and AP8) was obtained concurrently and independently
of the same result in this file; the two pairs of witnesses differ and
both verify.

## Findings

| Item | Finding |
|---|---|
| LB05 (= historical Theorem M): \(\sigma(zT)\ge h_\gamma(T)\) | OK. Bidegree split \(A_iB_i=z(a_iG_i+b_iF_i)+F_iG_i\); a term of \(\gamma_j(T)\) with \(d\) double and \(s\) single indices contains \(\prod_DP_i\); \(\gamma_d\) of \(\sum_DP_i=\sum_{\notin D}P_i\) gives \(\prod_DP_i=e_d(P_i:i\notin D)\); if \(j>t\) then \(d>u\) and every \(J\) meets \(S\), where \(G_i^2=0\) or \(F_i^2=0\) kills the term. |
| Use of R010 for the cubics \(a_iG_i\) | OK, with a remark: DIVIDED_POWER_BOUND.md states \(\Gamma(AB)=1+\tau AB\) for quadrics. The same proof works for any \(A,B\) without constant term: in \(\prod_{i,j}(1+\tau a_ib_j)\) over the monomials, a \(k\)-subset of index pairs contributes only if it is a partial matching, and the \(k!\) matchings on the same index sets give the same product; \(k!\) is even for \(k\ge2\). |
| LB06 residual ideal certificate, \(\sigma(Q_0+zT)\ge h_\gamma(T)-h_\gamma(Q_0)\) | OK. \(\prod_DP_i=\sum_\ell\gamma_\ell(Q_0)\,e_{d-\ell}(P_i:i\notin D)\); survivors need \(J\subseteq U\), so \(\ell\ge d-u=j-t\). |
| Example \(z\sum_{i\le m}a_ib_ic_i\): \(\sigma=m\), \(h_\gamma=1\) | OK. |
| LB07 (odd \(n\ge9\): cyclic AP form not a pair-sum-colour form) | OK. Checked: linearity and translation equivariance; averaging over the \(n\) translates (odd); \(h_{st}=g(s-t)\); coefficient \(g(u)+g(v)+g(w)\) including the diagonal case; Hadamard change of variables; distinct labels iff distinct sign classes; AP iff the classes are \(\{[0],[q],[2q]\}\) (verified both directions, including \(3\mid n\)); the final contradiction needs at least four nonzero classes, i.e. \(n\ge9\). |
| Table and witnesses | Re-verified by `experiments/a-strength/r331.py`: XOR8 (2 products), AP8 (2), AP9 (3), AP10 (4), and the identity XOR10 = XOR8 + \(x_8x_9(x_0x_1+x_2x_3+x_4x_5+x_6x_7)\). Z3 runs and random searches not rerun. |

## Ceiling of the residual divided-power method

\(\gamma_j(T)\) has degree \(3j\) in \(\Lambda W\), \(\dim W=n-1\), so LB05
and LB06 certify at most \(\sigma\ge\lfloor(n-1)/3\rfloor\). This exceeds
the cap \(n/4\) of plain divided powers (M0 of
LOWER_BOUND_METHODS_NOTES.md) but is still linear; the file says so.

Consequence worth recording: the family \(z\sum a_ib_ic_i\) has
\(\sigma=(n-1)/3\) exactly. It is the largest ratio \(\sigma/n\) proved
for an explicit family in the archive (S4 gives 1/4).

## Open after this file

t = 2 for AP9, AP10 and XOR10 (intervals [2,3], [2,4], [2,3]); this
session's solver did not decide AP9 or XOR10 in 400 s either.
