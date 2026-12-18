# R009: reconstructed definition of the effective obstruction dimension d(t)

Provenance: reconstruction supplied by the repository owner on 2026-11-29
(produced in the originating ChatGPT conversation after re-reading the
registry entry R009), recorded here by the Claude research session in
round 330. It is a mathematically precise reconstruction; it has NOT been
confirmed to coincide with the original historical definition. The bound
of R009 is not proved in this file and its status is unchanged.

## Definition

Let \(\sigma(Q)=\min\{r:Q=\sum_{i\le r}A_iB_i\}\) for \(Q\in\Lambda^4V\),
\(V\) a finite-dimensional vector space over \(\mathbb F_2\). For
\(t\ge0\), \(d(t)\) is the least integer \(d\) such that for every such
\(V\) and every \(Q\in\Lambda^4V\) with \(\sigma(Q)>t\) there is a linear
map \(\pi\colon V\to\mathbb F_2^d\) with
\(\sigma((\Lambda^4\pi)(Q))>t\). If no such integer exists,
\(d(t)=\infty\).

## Equivalent form

Linear maps do not increase strength
(\((\Lambda^4\pi)(\sum A_iB_i)=\sum(\Lambda^2\pi A_i)(\Lambda^2\pi B_i)\)).
Hence \(d(t)\) is the least \(d\) such that for all \(V,Q\):
\[
\sigma(Q)\le t\iff\sigma((\Lambda^4\pi)(Q))\le t
\ \text{ for every linear }\pi\colon V\to\mathbb F_2^{d}.
\]

## Claim of R009 (not proved here)

\(d(t)\le2^{O(t^2\log t)}\). Recorded proof route: enumerate finitely many
decomposition skeletons (R008); for each, take minimum-rank error
candidates; detect failure of a candidate by the unique rank-preserving
extension; enlarge the anchored space by projections that keep all
residuals nonzero; a potential (error rank) increases by at least 2 per
round, with a claimed bound on the number of rounds.

## Checked by the recording session

- The definition is well posed and the equivalent form is correct.
- \(d(0)=4\): a nonzero \(Q\) has a nonzero coefficient at some monomial
  \(x_ax_bx_cx_d\), and the coordinate projection to these four variables
  keeps it; no projection to fewer than four dimensions can, since
  \(\Lambda^4\mathbb F_2^d=0\) for \(d<4\).
- \(d\) is nondecreasing is NOT claimed (not checked).
- Trivial lower bound: \(d(t)\ge n_{\min}(t)\), the least \(n\) for which
  some \(Q\in\Lambda^4\mathbb F_2^n\) has \(\sigma(Q)>t\). By R011
  (\(\sigma(S_4)=\lfloor n/4\rfloor\)) \(n_{\min}(t)\le4t+4\), and by LB02
  (\(\sigma\le n^2/6+O(n)\)) \(n_{\min}(t)\ge(1-o(1))\sqrt{6t}\).

## Lost in transmission

The pasted message contained a table of "known properties" (value at
zero strength, general lower bound, R009 upper bound, exact asymptotics
open) whose formula cells did not survive the paste. Only the entries
re-derived above are recorded. The original lower bound claimed in that
table is unknown to this session.

## Auditor note (2026-12-18, second AI audit, recurring audit session, pass 2)

No statement above is changed. Two additions to the item "trivial lower
bound", both for \(t=1\):

1. \(n_{\min}(1)\le8\) does not need R011. Let
   \(Q=x_1x_2x_3x_4+x_5x_6x_7x_8\). If \(Q=AB\) then \(AQ=A^2B=0\) and
   \(BQ=0\) (squares of 2-forms vanish in characteristic 2). For a
   monomial \(x_ix_j\) inside one block, \(x_ix_j\cdot Q\) is a single
   sextic monomial, and these twelve monomials are distinct; a mixed
   monomial (one variable in each block) kills \(Q\). So \(A\) and \(B\)
   are sums of mixed monomials, and \(AB\) has bidegree \((2,2)\) in the
   two blocks, whereas \(Q\) has bidegrees \((4,0)\) and \((0,4)\):
   contradiction. Hence \(\sigma(Q)=2\).
2. The bound \(4t+4\) is not sharp: \(n_{\min}(1)=7\) exactly, hence
   \(d(1)\ge7\). Exact computation
   (`audits/scripts/audit_item23_pass2b_nmin.c`): for \(n\le6\) every
   quartic is a single product (all \(2^{30}\) pairs \((A,B)\) enumerated
   for \(n=6\)); for \(n=7\), 127 of 300 random quartics are not a single
   product, and one witness was re-decided over all \(2^{21}\) forms
   \(A\) without any shortcut. The same program gives
   \(\sigma(e_4)\le1\) for \(n=4,\dots,7\) and \(\sigma(e_4)>1\) for
   \(n=8\), in agreement with R011 at these sizes.

Details: [audits/AUDIT_R009_DEFINITION.md](../audits/AUDIT_R009_DEFINITION.md).
