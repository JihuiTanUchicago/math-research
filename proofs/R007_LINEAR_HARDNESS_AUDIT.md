# Audit of proofs/R007_LINEAR_HARDNESS.md by the Claude research session

Date: 2026-11-30 (round 327). File audited: proofs/R007_LINEAR_HARDNESS.md
as of commit 9f1f1a7. Reader: an AI session (author of the archive's
proofs of R004 and R029); a cross-check, not an independent human review.
No computation was run (the smallest faithful instance has 34 variables;
see "Not tested").

## What the file proves

**Theorem.** From a 3-CNF with \(m\) clauses one computes in polynomial time
\((\widehat Q,t)\) with \(t\le86m\) such that \(\sigma(\widehat Q)=t\) if the
formula is satisfiable and \(t+1\) otherwise; ambient dimension
\(O(m^{3/2})\) with the sharp forcing theorem R006, or \(O(m^2)\) with R029.

Chain: 3-SAT \(\to\) an affine space of tuples of \(2\times2\) matrices in
which satisfiability means "some tuple has all ranks \(\le1\)" \(\to\)
relative strength \(\sigma_U(Q_*)\in\{s,s+1\}\), \(s=2m\) (Theorem 3), using
a rigid high-rank anchor \(Q_Z\) (Theorem 1), a linear-syzygy lemma
(Lemma 2) and guard monomials \(\to\) plain strength by radical-only
forcing.

Dependencies: R001; R004 in the form "any lift of rank \(\le2t\) equals the
high-rank lift" (HALF_DIMENSION.md, final theorem; depends on R001 only);
and one of R006 sharp (conditional on the cited eigenvalue theorem) or
R029 (no external dependency).

## Verdict

No gap found. With R029 in place of R006, the whole chain depends only on
results proved inside the archive from R001, at the cost of dimension
\(O(m^2)\) instead of \(O(m^{3/2})\); the budget \(t\le86m\) is the same.
Status remains PENDING AUDIT (AI cross-check).

## Step by step

| Part | Content | Finding |
|---|---|---|
| §1 field | Tower of Artin–Schreier extensions to get \(\mathbb F_{2^\ell}\), \(\ell\) a power of two, \(4s<\ell\le8s\) | OK. \(T^2+T+a\) is irreducible iff the absolute trace of \(a\) is 1. Any explicit construction of the field would do. |
| §1 anchor | \(P_a=\sum(M_a)_{ij}l_ir_j\) has rank \(2\ell\) for \(a\ne0\); \(Q_Z=\sum_{i\le s}P_iR_i\) | OK. |
| Theorem 1 | \(\sigma(Q_Z)=s\); every \(s\)-product decomposition has lift \(T_0\) | OK by R004 with \(t=s\): minimum rank \(2\ell>8s\). The statement used is exactly the final theorem of HALF_DIMENSION.md (no minimality assumed for the other lift). |
| Lemma 2 | \(\sum H_jw_j=0\), \(H_j\) independent with all nonzero combinations of rank \(>2d\), implies \(w_j=0\) | OK. Checked: modulo the other \(s_m\), \(H'_ks_k=0\) forces \(H'_k\in s_k\wedge Z\); hence \(H'_k\in S\wedge Z\), rank \(\le2e\le2d\). |
| §2 | Clause as two rank-\(\le1\) conditions on \(\begin{pmatrix}1&\alpha\\\beta&w\end{pmatrix}\), \(\begin{pmatrix}1&w\\\gamma&0\end{pmatrix}\); affine space \(C_0+D\) | OK (determinants \(w+\alpha\beta\) and \(w\gamma\)). |
| §3 construction | \(A_i,B_i\), output blocks \(C_i\), \(U_0\), \(U\), \(Q_*\); \(k=\dim U\le42s\) | OK; the count \(4s+4s+2s+4\ell\le42s\) is right. |
| Monomial criterion | \(I_4(U)\) lies in the span of monomials with listed patterns | OK: every generator of \(U\) is a combination of monomials with a pattern (elements of \(D\) are sums of products of two outputs), and multiplying keeps the pattern. Used only as a necessary condition, as the file says. Also used implicitly and correctly: \(U\) is homogeneous for the anchor degree and for the \(y,z\) degrees, so components of an element of \(I_4(U)\) lie in \(I_4(U)\). |
| Theorem 3, bounds | \(s\le\sigma_U(Q_*)\le s+1\) | OK (projection to \(Z\) kills \(U\); \(yzC_0\) is one product). |
| Theorem 3, forward | \(F_i=P_i+A_i+yu_i\), \(G_i=R_i+B_i+zv_i\) | OK: each of the five extra terms was checked against the generators. |
| Reverse 1 | Anchor parts become \(P_i,R_i\) after a symplectic change | OK (Theorem 1 applied to the projected decomposition; the change is applied to the full factors). |
| Reverse 2 | Mixed anchor–local terms vanish | OK: the \((3\text{ anchor},1\text{ local }x)\) component of the target is zero and no such monomial with \(x\ne y,z\) has a pattern; Lemma 2 with \(d=2s\), \(2\ell>4s\). |
| Reverse 3 | Local parts equal \(A_i,B_i\) modulo \(U_0\) and \(y,z\)-terms | OK: in bidegree (2 anchor, 2 local without \(y,z\)) the ideal is \(\Lambda^2Z\otimes U_0\); independence of the \(P_i,R_i\). |
| Reverse 4 | Guard table | OK. I re-derived the anchor-free component and each of the four rows: the monomial occurs only in the stated coefficient, and its membership pattern is as stated. Result: \(v_i^{\rm out}=u_i'^{\rm out}=0\), \(u_i^{\rm out}\in\langle c_i,d_i\rangle\), \(v_i'^{\rm out}\in\langle a_i,b_i\rangle\). |
| Reverse 5 | Projection killing guards and anchor; \(yz\)-coefficient in \(D\) | OK: \(U\) maps into \(D\); the (two outputs, \(y\), \(z\)) part of \(I_4(D)\) is \(yzD\); so \(\sum u_i^{\rm out}v_i'^{\rm out}\in C_0+D\) with rank-\(\le1\) blocks. |
| §4 | Forcing with a basis of \(U\) as unpaired elements; exact values \(t\), \(t+1\); \(t\le43s=86m\) | OK. Requires the equivalence at budgets \(t-1,t,t+1\) and probes built for \(t+1\); independence of the \(H_j\) holds (basis of \(U\)). Either R006 sharp or R029 applies. |
| §5 | Transfer of running times | OK as a transfer statement; no lower bound is claimed. |

## Caveats quoted from the file

"The original reported tests (5240 candidate maps, 736 guard checks, 60
forward certificates) were not rerun and do not test reverse soundness. No
new computation or human review was performed."

## Not tested

A faithful instance for one clause needs \(s=2\), \(\ell\ge8\) (so that
\(2\ell>8s\)) and has at least 42 variables; ideal membership there is
beyond a quick pure-Python check. The forward identity and the guard table
were verified by hand only.

## Relation to HARD02

HARD02 already gives NP-completeness with a proof that passed the same
cross-check. R007 adds a linear budget (\(t\le86m\)), exact strength gap
\(t\) versus \(t+1\), and smaller dimension, which is what the
running-time transfer of §5 needs.
