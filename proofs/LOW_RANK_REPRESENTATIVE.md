# Low-rank representatives of functionals (second-party proof of R002, conditional on one cited theorem)

Written in round 309 of the Claude session. Field: \(\mathbb F_2\) (the
argument is field independent).

**Cited theorem (T).** An affine subspace of \(M_r(K)\) consisting of
nonsingular matrices has dimension at most \(r(r-1)/2\). Source recorded in
[LITERATURE](../LITERATURE.md): C. de Seguins Pazzis, *Large affine spaces
of non-singular matrices*, arXiv:1102.2493. The validity of (T) for the
field with two elements must be confirmed in that paper; independently,
`experiments/a-strength/r309c.py` confirms it exhaustively for \(r=2,3\)
over \(\mathbb F_2\).

**Setting.** \(\mathcal A=\Lambda^2V^*\) is the space of alternating forms
on \(V\); \(W\subseteq\Lambda^2V\) has dimension \(d\);
\(W^\perp\subseteq\mathcal A\) is its annihilator, of codimension \(d\).
Two forms induce the same functional on \(W\) iff they differ by an element
of \(W^\perp\). \(q(d)=\max\{r:r(r+1)/2\le d\}\).

**Theorem (R002).** Every coset \(\beta_0+W^\perp\) contains a form of rank
at most \(2q(d)\), assuming (T).

*Proof.* Let \(\beta\) be an element of minimal rank \(2r\) in the coset.
Choose a basis \(x_1,\dots,x_r,y_1,\dots,y_r,z_1,\dots\) of \(V\) with
\(\beta(x_i,y_j)=\delta_{ij}\) and \(\beta=0\) on all other pairs of basis
vectors. For \(M\in M_r(\mathbb F_2)\) let \(c_M\in\mathcal A\) be the form
with \(c_M(x_i,y_j)=M_{ij}\) and \(c_M=0\) on all other pairs of basis
vectors. Then \(\beta+c_M\) has Gram matrix
\(\begin{pmatrix}0&I+M\\(I+M)^{\top}&0\end{pmatrix}\oplus0\), so
\[
\operatorname{rank}(\beta+c_M)=2\operatorname{rank}(I+M).
\]
\(L=\{M:c_M\in W^\perp\}\) is a linear subspace of \(M_r(\mathbb F_2)\) of
codimension at most \(d\), since \(M\mapsto c_M\) is linear and injective
and \(W^\perp\) has codimension \(d\). For \(M\in L\) the form \(\beta+c_M\)
lies in the coset, so its rank is at least \(2r\), that is, \(I+M\) is
nonsingular. Thus \(I+L\) is an affine space of nonsingular matrices of
dimension at least \(r^2-d\). By (T), \(r^2-d\le r(r-1)/2\), i.e.
\(r(r+1)/2\le d\), i.e. \(r\le q(d)\). ∎

**Remarks.**

1. This matches the registry synopsis ("minimal-rank representative with
   cross-block perturbations in an affine space of invertible matrices").
2. Only cross-block perturbations are used. Using all perturbations one may
   hope for the stronger bound \(r\le\lfloor\sqrt d\rfloor\); see
   OPEN_PROBLEMS and LITERATURE (known over large fields, not over
   \(\mathbb F_2\)).

Review status: written and checked by its author only; conditional on (T).


## Field-hypothesis update

The published abstract of Rachel Quinlan (2011), [DOI 10.1016/j.laa.2010.11.038](https://doi.org/10.1016/j.laa.2010.11.038), explicitly states the trivial-spectrum dimension theorem over any field. Over F_2, I+L invertible for every element of L implies L has no nonzero ground-field eigenvalue. Thus (T) in this proof holds for the field used here. See [R006_SHARP_FORCING](R006_SHARP_FORCING.md) §1 and LITERATURE.md. The original conditional wording is retained as historical provenance; there is no outstanding field hypothesis for the application. Independent proof audit and novelty review remain pending.

## Auditor revision (2026-11-30, second AI audit)

Added by the audit session, see
[audits/AUDIT_LOW_RANK_REPRESENTATIVE.md](../audits/AUDIT_LOW_RANK_REPRESENTATIVE.md).
No statement or proof step was changed. Three remarks.

1. Reduction of (T) to the linear statement, written out. If \(P+L'\) is an
   affine space of nonsingular matrices then \(P\) is nonsingular and
   \(I+P^{-1}L'\) consists of nonsingular matrices; so (T) is equivalent to:
   a linear subspace \(L\subseteq M_r(K)\) with \(I+N\) nonsingular for all
   \(N\in L\) has dimension at most \(r(r-1)/2\). Since \(L\) is closed
   under scalars, the hypothesis says that no element of \(L\) has a nonzero
   eigenvalue in \(K\). This is the form quoted from Quinlan (2011) in the
   field-hypothesis update. The audit did not re-read that paper.
2. (T) over \(\mathbb F_2\) is now machine-verified for \(r\le4\): the
   exhaustive search `audits/scripts/audit_T_affine_nonsingular.c` finds no
   7-dimensional subspace \(L\subseteq M_4(\mathbb F_2)\) with \(I+L\)
   nonsingular (and none of dimension 4 for \(r=3\), none of dimension 2 for
   \(r=2\), in agreement with `r309c.py`).
3. Consequence: R002 holds for \(d\le9\) with no cited theorem. The proof
   above only needs (T) for a size \(r'\le r\) of one's choice: perturb only
   the top left \(r'\times r'\) part of the cross block, that is, take
   \(c_M\) with \(c_M(x_i,y_j)=M_{ij}\) for \(i,j\le r'\) and zero on the
   other basis pairs. Then
   \(\operatorname{rank}(\beta+c_M)=2\operatorname{rank}(I_{r'}+M)+2(r-r')\),
   so minimality of \(\beta\) again forces \(I_{r'}+M\) nonsingular on a
   linear space of codimension at most \(d\) in \(M_{r'}\), and (T) for size
   \(r'\) gives \(r'(r'+1)/2\le d\). If \(r>q(d)\), take \(r'=q(d)+1\); this
   contradicts the definition of \(q\). So R002 for a given \(d\) uses (T)
   only for the size \(q(d)+1\), which is at most 4 exactly when \(d\le9\).
