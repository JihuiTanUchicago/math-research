# Audit of proofs/R006_SHARP_FORCING.md by the Claude research session

Date: 2026-11-30 (round 325). File audited: proofs/R006_SHARP_FORCING.md as
of commit 9f1f1a7 (both the short version and the "Expanded proof"
section). Reader: the author of R029 (PROBE_GADGET.md), an AI session; this
is a cross-check, not an independent human review. No computation: the
thresholds exceed any enumerable instance.

## Verdict

No gap found in the expanded proof. The equivalence
\(\sigma(\widehat Q)\le t\iff\sigma_U(Q_{\rm res})\le t-s-r\) follows for
probe span of minimum rank \(>\Theta=4(t+s)q(2t+2s)+4t\,q(2t+k)\),
CONDITIONAL on the cited theorem on linear spaces of matrices without
nonzero eigenvalues (Section 1 of the file, attributed to R. Quinlan,
2011). I have not verified that reference; only the cases \(h\le3\) over
\(\mathbb F_2\) were checked exhaustively earlier (`r309c.py`).

## Step by step

| Step | Content | Finding |
|---|---|---|
| §1 | Low-rank dual representatives (R002) | OK given the cited theorem. Same argument as LOW_RANK_REPRESENTATIVE.md. The reduction "all of \(I+L\) invertible over \(\mathbb F_2\) iff no element of \(L\) has eigenvalue 1" is correct. Bibliographic claim not verified by me. |
| §2 | Kernel support bound (R003 upper bound) | OK. Same as KERNEL_SUPPORT_RANK.md. |
| §3 | Statement and definitions | OK. \(Q_{\rm res}\), \(U_{\rm rad}\), \(\sigma_U\) coincide with those reconstructed in R029 (there with \(r_0=\dim U_{\rm rad}\) when the unpaired \(A_i\) are dependent; here independence is assumed). |
| §4 | Forward direction | OK (direct expansion; identical to R029 item 1). |
| §5, pure interference | \((0,4)\) part: \(K=K_\beta+K_B\in\ker\mu\), rank \(\le2(t+s)\); support \(D\) of rank \(\le4(t+s)q(2t+2s)\) | OK. The \((0,4)\) part of \(\sum F_jG_j\) is \(\mu(\Lambda^2\beta\,\Omega)\) and that of \(\widehat Q\) is \(\sum B_{2j-1}B_{2j}\). §2 applies with \(a\le t+s\); the bound is monotone. |
| §5, mixed interference | \((2,2)\) part: \(\sum A_i\otimes B_i=C+R\); \(R^\sharp\) factors through \(W=\langle A_i\rangle+\operatorname{im}\alpha\); \(R^\sharp(x\wedge y)\) has rank \(\le4t\); \(M=\operatorname{im}R^\sharp\) has ranks \(\le4t\,q(k+2t)\) | OK. Checked: \(R=\sum A_i\otimes B_i+C\in W\otimes\Lambda^2Y\); the contraction formula \(\gamma_x(e)\gamma_y(f)+\gamma_y(e)\gamma_x(f)\) follows from Leibniz applied to a product of two elements of \(X\otimes Y\); R002 is applied inside \((\Lambda^2X)^*\) to \(W\) of dimension \(\le k+2t\). |
| §5, probe separation | \(P\cap(D+M)=0\); \(\lambda_i\) dual to \(B_i\) and vanishing on \(D+M\); \(h_i\) with \(\omega(h_i,v)=\lambda_i(\beta v)\) | OK. This is exactly the point I could not close in round 322 with naive dual functionals: the error terms disappear because the \(\lambda_i\) are chosen to vanish on both interference spaces, which lie in \(\Lambda^2Y\). |
| §5, \(\alpha(h_i)=A_i\) | Apply \(\operatorname{id}\otimes\lambda_i\) to the \((2,2)\) identity | OK. \((\operatorname{id}\otimes\lambda_i)C=\alpha(h_i)\) by expanding \(h_i\) in the symplectic basis; \((\operatorname{id}\otimes\lambda_i)R=0\) because \(\xi((\operatorname{id}\otimes\lambda_i)R)=\lambda_i(R^\sharp\xi)=0\) for all \(\xi\). |
| §5, Gram matrix | \(\omega(h_i,h_j)=K_\beta(\lambda_i,\lambda_j)=K_B(\lambda_i,\lambda_j)\) | OK. \(K(\lambda_i,\lambda_j)=\lambda_j(K^\sharp\lambda_i)=0\) since \(K^\sharp\lambda_i\in D\). Result \(J_{2s}\oplus0_r\). |
| §5, completion | Symplectic basis extending \(h_1..h_{2s}\), isotropic \(h_i\) with partners \(h'_i\), and \(t-s-r\) further pairs; \((4,0)\) part | OK. Independence of the \(h_i\), \(i>2s\), uses independence of the \(A_i\). The \((4,0)\) part of \(\sum F_jG_j\) is \(\mu(\Lambda^2\alpha\,\Omega)\), and \(\Omega\) has the same expression in every symplectic basis. Gives \(Q_{\rm res}+\sum_{i>2s}A_i\alpha(h'_i)=\sum_{j\le t-s-r}\alpha(u_j)\alpha(v_j)\). |
| §6 | Explicit probes, \(\Theta\le24\sqrt2\,t^{3/2}\) | OK (same family as in PROBE_GADGET.md; arithmetic of the bound checked). |
| §7 | Radical-only specialization, constants \((8+4\sqrt6)t^{3/2}\) | OK for the displayed equivalence and the constant (using \(r\le t\)). The paragraph on exact strengths at the boundary \(a=0\) is plausible but terse; MINOR: it should state which budget \(t\) the probes are built for in each use. |

## Comparison with R029

- Same statement. R029: threshold \(8(t+s+r)^2\), depends on R001 only, no
  external citation, allows dependent unpaired \(A_i\) (with \(r_0\)).
- This file: threshold \(O(t^{3/2})\), depends on R001, R002, R003 and on
  the cited eigenvalue theorem.
- The two proofs are different in method (direct-sum splitting of the lift
  versus dual probes and symplectic completion) and agree on the result.
  For a reduction either suffices: both give polynomial-size gadgets.

## Not covered

The cited theorem itself; novelty; the files R007_LINEAR_HARDNESS.md and
HARD02_CLIQUE_HARDNESS.md added in the same commit (to be audited next).
