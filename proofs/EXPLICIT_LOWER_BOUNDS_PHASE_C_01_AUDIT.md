# Cross-check of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md by the Claude research session

Date: 2026-11-30 (round 332). File audited as of commit 4929c71. AI
cross-check. The literature update (Singh) was not checked.

## Verdict

LB08 to LB11: no gap found. New data on the candidate \(Q_3\) (R034
below): \(3\le\sigma(Q_3)\le4\) and \(R_{2,2}(Q_3)=5\), both far below the
invariant value \(p^2=9\).

## Findings

| Item | Finding |
|---|---|
| LB08 flattenings of \(\delta_{ij}\delta_{kl}+\delta_{ik}M_{jl}\) | OK. 12\|34: \(I\otimes M+\mathrm{vec}(I)\mathrm{vec}(I)^T\), determinant lemma with \(\operatorname{tr}M^{-1}=0\). 13\|24: \(I+\mathrm{vec}(I)\mathrm{vec}(M)^T\), \(\operatorname{tr}M=0\). 14\|23: \(X\mapsto X+X^TM\); a kernel element satisfies \(X=M^TXM\); eigenvalue products \(\alpha^{i+j}\), \(i,j\in\{1,2,4\}\), exponents \(2,3,4,5,6,8\), never \(0\) mod 7. |
| LB08 \(\sigma=2\) | OK: the coefficient of \(x_0x_3y_0y_4z_1z_3w_1w_5\) in \(ABCD\) is forced term by term and uses \(M_{45}=1\). |
| LB09 \(p\le\sigma(Q_p)\le p^2\) | OK (restriction to \(x_0\), Theorem M). |
| LB10 \(h_\gamma(Q_p)\le p-2\) | OK. The involution exchanges the second and third groups (\(y_i\leftrightarrow z_{-i}\)) and is an automorphism of the hypergraph; fixed edges all contain \(w_0\); so the number \(N\) of perfect matchings is even. For size \(p-1\): the four missing labels form a codeword (coordinate sums vanish), so the count for a vertex set is the number \(N/p\) of perfect matchings through one edge, even. |
| LB11 invariant model, \(R^G_{\rm bal}=p^2\), invariant lifts \(\ge p^2/6\), orbit tradeoff \(td\ge p^2/6\) | OK. Fourier basis over an extension field (p odd), invariant tensors supported on \(C^\perp\), pair projections of \(C^\perp\) bijective, so flattening rank = number of nonzero Fourier coefficients. |
| "Crucial limitation" | Agreed, and now quantified at \(p=3\): see below. |

## New result (R034): the candidate at p = 3

Computed with the session's own CDCL solver; every SAT answer verified by
multiplication.

1. **Balanced partition rank.** \(Q_3=T_{12}+T_{13}+T_{14}\) with
   flattening ranks \((2,2,1)\) exists
   (`experiments/a-strength/r332_Q3_R5_witness.txt`), and all 15 ordered
   splittings of total rank 4 are UNSAT. Hence \(R_{2,2}(Q_3)=5\)
   (UNSAT answers are solver output, not proof-checked).
2. **Strength.** \(\sigma(Q_3)\le4\): explicit four products
   (`r332_Q3_t4_witness.txt`), found in 12 conflicts. The witness is not
   multihomogeneous: its first product contains no \(z\) variable at all,
   and the unwanted multidegrees cancel between products. With LB09,
   \(3\le\sigma(Q_3)\le4\). The case \(t=3\) was not decided in 200 s.
3. \(p=5\): \(t=7\) and \(t=10\) not decided in 150 s (instances with
   about \(4\cdot10^5\) variables); two-pairing rank \((5,5,0)\) not
   decided in 180 s.

Reading: at \(p=3\) the true values (\(\sigma\le4\), \(R_{2,2}=5\)) sit
near the linear lower bound \(p=3\), not near \(p^2=9\). One small case
proves nothing about growth, but it removes any numerical support for
quadratic behaviour and shows that symmetry-breaking and
non-multihomogeneous cancellation both help already at the smallest size.
Also \(\sigma<R_{2,2}\) here, so the comparison
\(\sigma\le R_{2,2}\le6\sigma\) of LB03 is not an equality on the left.
