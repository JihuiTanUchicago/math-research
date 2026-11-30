# Literature and originality

Originality is unassessed for every registry entry. No bibliographic
priority or first-result claim is recorded. The P1 literature review
should compare exact problem definitions, fields, constraints, and
parameter regimes against primary literature.

| Registry scope | Comparison to document |
|---|---|
| R001–R009 | Exterior versus polynomial strength, low-rank alternating lifts, relative strength, and fixed-parameter algorithms. Recover the affine invertible-matrix dimension theorem invoked by R002. |
| R010–R014, R017 | Exterior divided-power identities, saturated quadratic systems and linear syzygies, hardness under padding promises. |
| R015–R016 | Alternating pencils and Kronecker form, common isotropic spaces, matrix-space rank over finite fields. |
| R018–R021 | Concise exterior tensors, contraction supports, exterior ideals and indecomposable detection certificates. |

For each comparison, record the exact bibliographic identity and locator,
the matching theorem and hypotheses, and whether the claim is known,
extends prior work, or remains unresolved after the comparison.

## Initial comparisons

- Clément de Seguins Pazzis, *Large affine spaces of non-singular
  matrices*, gives the maximum dimension \(r(r-1)/2\) of an affine
  space of nonsingular \(r\times r\) matrices. This identifies the
  published input invoked in R002. Priority of the application to
  low-rank representatives is unassessed. [Preprint](https://arxiv.org/abs/1102.2493)
- Arthur Bik, Jan Draisma and Rob H. Eggermont, *Polynomials and tensors
  of bounded strength*, treats related strength notions, including
  exterior powers. Comparison requires checking the allowed degree
  splits, base field and algorithmic claims against the restricted
  quadratic-product definition in this archive. [Preprint](https://arxiv.org/abs/1805.01816)
- Xiaohui Bei, Shiteng Chen, Ji Guan, Youming Qiao and Xiaoming Sun
  reduce maximum independent set to maximum isotropic space for
  alternating matrix spaces. This is relevant prior work for R015.
  The three-generator restriction and the two-generator formula need
  separate comparison. [Article](https://doi.org/10.1137/19M1299128)

## Affine spaces of alternating matrices with rank bounded below (for R002)

Added in round 309 from a web search; statements are as read from the
abstracts and a machine summary of the PDF, and must be verified against
the papers before being cited.

- C. de Seguins Pazzis, *On affine spaces of alternating matrices with
  constant rank*, arXiv:2307.10347 (2023). Reported main result: for even
  \(r=2s\le n\), an affine subspace of alternating \(n\times n\) matrices
  with all ranks at least \(r\) has dimension at most
  \(\binom n2-s^2\), under a hypothesis on the field size of order \(n\).
  The field with two elements is not covered.
- C. de Seguins Pazzis, *Large affine spaces of matrices with rank bounded
  below*, arXiv:1102.4027. Rectangular matrices: codimension at least
  \(\binom{r+1}2\), stated for arbitrary fields.

Relation to R002: R002 is equivalent to "all ranks at least \(2s\) forces
codimension at least \(s(s+1)/2\)" over \(\mathbb F_2\). The first paper
gives the stronger \(s^2\) over large fields. Novelty of R002 over
\(\mathbb F_2\) is therefore plausible but unassessed; the stronger bound
over \(\mathbb F_2\) is recorded as an open problem.

## Rank condensers (pointer for R008, step 4)

Added in round 316 from memory, to be verified before citing: A. Gabizon
and R. Raz, *Deterministic extractors for affine sources over large
fields* (lossless rank condensers from Vandermonde-type matrices);
M. Forbes and A. Shpilka, work on rank condensers and polynomial identity
testing. The construction in
[proofs/FPT_STEP4_PROJECTION.md](proofs/FPT_STEP4_PROJECTION.md) uses the
same lowest-term idea and is proved there from scratch; the extension to
third exterior powers was not checked against the literature.
