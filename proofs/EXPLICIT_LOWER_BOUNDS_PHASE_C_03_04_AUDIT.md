# Cross-check of EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md and _C_04.md by the Claude research session

Date: 2026-11-30 (round 334). Files as of commits f3bbfbd and 0d79f1e.
AI cross-check. This note says for each item whether it was re-derived,
recomputed, or only read.

## Correction of a provenance statement

C_04 says "LB15/LB16 main arguments checked by the other agent". At the
time C_04 was written this session had NOT read C_03. The checks below
are the first.

## C_03

| Item | Finding |
|---|---|
| LB15 step 3 (cancellation and rank) | Re-derived, OK. In the monomial-pair basis the blocks \((E_{13},E_{24})\)-type other than the selected one receive contributions from \(\Lambda^2W\) only; the block of \(J\) there is \(\sum_{c\ne d}e_c\otimes e_d\), i.e. the tensor \(L_1L_2L_3L_4+Q\) for either pairing, so the two cancel and the selected block must carry the whole permutation matrix of \(Q\), rank \(N\); even rank gives \(N+1\). |
| LB15 steps 1 and 2 (rectangle identities, generation of \(SL_2(\mathbb F_p)\), midpoint lines) | Read, not re-derived line by line. The owner's linear-algebra check (kernel dimension one for p = 3, 5, 7, 54 systems) covers the conclusion at those sizes. |
| LB15 "necessary condition for improvement" | Consistent with R034: the four-product witness for \(Q_3\) is outside every \(S_{ij|kl,P}\) (C_04 computes outside dimension 6 or 8). |
| LB16 rank amplification | Read only. |

## C_04

| Item | Finding |
|---|---|
| Masks of the R034 witness | Recomputed (`experiments/a-strength/r335b.py`): they multiply to \(Q_3\) and are exactly the r332 witness. |
| Support rank 8 | Recomputed, OK. |
| LB18: for all 255 nonzero \(A\in U\), \(\ker(B\mapsto AB)|_U=\langle A\rangle\) | Recomputed, OK. |
| LB18 argument (no rank drop by one rank-two kernel element) | Re-derived, OK: if \(D\cap U\) is a line the bordered matrix has Schur complement \(A^TH_U^{-1}A=0\) (alternating), so the rank stays 8; if \(D\subseteq U\) the annihilator test excludes it; if \(D\cap U=0\) ranks add. |
| LB17 projected-fibre enumeration | Read; computation not rerun. |
| "sigma(Q_3) undecided between 3 and 4" | Still true after this round, see below. |

## sigma(Q_3) = 3 or 4: status after this round

Package installs now work in this session; CaDiCaL and Glucose (python-sat)
were used.

- Plain encoding, \(t=3\): CaDiCaL unknown at 290 s.
- New normalization (`r335.py`): since the coefficient of
  \(x_0y_0z_0w_0\) is 1, some pairing has \(\omega(\varphi_P,\varphi_{P'})=1\);
  the monomial automorphisms of the tetracode fixing the zero codeword act
  as \(S_4\) on the coordinates (checked by enumeration in the script), so
  the pairing may be taken to be 12|34, and \(Sp(6,2)\) moves the two
  column vectors to \(e_1,f_1\); two more columns are normalized with the
  remaining \(Sp(4,2)\). Control: \(t=4\) stays SAT. \(t=3\): CaDiCaL and
  Glucose both unknown at 570 s.

Conclusion: general-purpose SAT does not decide \(t=3\) at this budget. A
structured elimination is needed. Plan (next rounds): grade by the degree
in the \(x\) variables. Writing \(A_i=A_i^{(0)}+A_i^{(1)}+A_i^{(2)}\):
degree 0 says \(\sum A_i^{(0)}B_i^{(0)}=0\) on the nine variables
\(y,z,w\); degree 1 is LINEAR in the degree-one parts once the degree-zero
parts are fixed; degree 2 is linear in the degree-two parts. So the
problem reduces to enumerating the degree-zero data (a kernel element of
rank at most 6 of the multiplication map in nine variables, up to
\(Sp(6,2)\) and the symmetries of \(Q_3\)) followed by linear algebra and
a small residual quadratic system.
