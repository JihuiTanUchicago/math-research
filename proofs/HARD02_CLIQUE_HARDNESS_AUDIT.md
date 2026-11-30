# Audit of proofs/HARD02_CLIQUE_HARDNESS.md by the Claude research session

Date: 2026-11-30 (round 326). File audited: proofs/HARD02_CLIQUE_HARDNESS.md
as of commit 9f1f1a7. Reader: an AI session (author of R029, R031); a
cross-check, not an independent human review.

## What the file proves

**Theorem.** The problem QPD (given \(Q\in\Lambda^4\mathbb F_2^n\) by its
coefficients and \(t\) in binary, is \(\sigma(Q)\le t\)?) is NP-complete.

Chain of reductions: CLIQUE \(\to\) separate-budget bipartite vertex cover
on the incidence graph \(\to\) tensor subspace cover \(\mathrm{TSC}_{0,b_L,b_R}\)
\(\to\) equal even budgets \(\mathrm{TSC}_{2k,2k,2k}\) by padding \(\to\)
relative strength \(\sigma_U(zT)\le k\) with
\(U=\Lambda^2A\oplus\Lambda^2B\oplus\Lambda^2C\) \(\to\) plain strength by a
probe forcing theorem (the case \(s=0\) of R006/R029, proved again in the
file with threshold \(8t^2+2tp\)). External input: NP-completeness of
CLIQUE only. Dependencies inside the archive: the contraction lemma (R001)
and elementary linear algebra; the file re-proves what it needs and does
not use R002, R004, R006 or R008.

## Verdict

No gap found. Every step was checked by hand; Section 5 was also tested
numerically (`experiments/a-strength/r326.py`). On the evidence of this
cross-check, NP-completeness of QPD has a complete written proof in the
archive, conditional on nothing but Karp's theorem. It remains PENDING
AUDIT: one AI system wrote it and another read it.

## Step by step

| § | Content | Finding |
|---|---|---|
| 1 | Membership in NP | OK. \(\sigma(Q)\le\binom n4\), so the certificate has polynomial length when \(t\) is below that bound, and larger \(t\) is accepted outright. |
| 2 | CLIQUE \(\to\) SBVC with budgets \((q,\,M-\binom q2)\) | OK. An edge outside \(R_0\) has both endpoints in \(L_0\); the chain \(\binom q2\le M-\lvert R_0\rvert\le\lvert E(G[L_0])\rvert\le\binom{\lvert L_0\rvert}2\le\binom q2\) forces a \(q\)-clique (uses \(q\ge2\)). |
| 3 | SBVC \(\iff\mathrm{TSC}_{0,b_L,b_R}(T_H)\) | OK. With \(A_0=0\) the \(a_e\) stay independent, so each \((b_u+B_0)\otimes(c_v+C_0)\) vanishes; basis vectors lying in a subspace are at most its dimension. Arbitrary subspaces are handled. |
| 4 | Padding to equal budgets \(K\) | OK. For \(\alpha\) vanishing on \(\widehat A_0\), the contraction has rank \(\le2K\); its projection to the private block of \(p_{A,i}\) is \(\alpha(p_{A,i})I_L\) (checked: no other summand of \(\widehat T\) has both its \(B\)-part and its \(C\)-part in that block, by the direct-sum convention), and \(L=2K+1\). Hence \(P_A\subseteq\widehat A_0\). Projecting back loses at least \(\dim P_A=K-a\). MINOR: the last sentence compresses this dimension count. |
| 5 | \(\mathrm{TSC}_{2k,2k,2k}(T)\iff\sigma_U(zT)\le k\) | OK. In \(\Lambda X/(U)\) degree 4 is \(z(A\otimes B\otimes C)\); the product formula holds (also checked on 200 random pairs); a \(k\)-product decomposition gives covering spaces spanned by the \(2k\) linear components in each direction; conversely the explicit \(F_i,G_i\) multiply to \(zT\) (checked on 200 random covers). MINOR: the labels "Forward/Reverse" are interchanged relative to the order in the claim. |
| 6 | Forcing theorem \(\sigma(Q+\sum D_iP_i)\le k+r\iff\sigma_U(Q)\le k\), threshold \(8t^2+2tp\) | OK. Pure-\(Y\) kernel element of rank \(\le2t\) with support ranks \(\le8t^2\) (same as Lemma K of ADDITIVITY_HIGH_RANK.md); the mixed products lie in \(\Lambda^2X\otimes\Lambda^2M\) with \(\dim M\le2tp\), so ranks \(\le2tp\); the dual functionals are chosen to vanish on both interference spaces; \(\alpha(h_i)=D_i\); the \(h_i\) are isotropic and independent; symplectic completion; the \((4,0)\) part gives the relative decomposition. This is the \(s=0\) case of R029 by a third route; thresholds: here \(8t^2+2tp\), R029 \(8(t+r)^2\), R006 sharp \(O(t^{3/2})\). |
| 7 | Probes, composition, sizes | OK. \(2\ell=8t^2+2tp+2\) exceeds the threshold. All sizes are polynomial (the file's estimate: \(n=O(N^{16})\)). |
| 8 | Consequences | OK as stated: "QPD in P iff P = NP" is the usual consequence of NP-completeness and is not a statement about P versus NP itself. The optimized variant HARD02-C is only sketched and was NOT audited. |

## Relation to earlier work in the archive

- The lower-bound direction does not need Claim X of
  GRAPH_STRENGTH_MOD_IDEAL.md: the ideal
  \(U=\Lambda^2A\oplus\Lambda^2B\oplus\Lambda^2C\) makes the quotient ring
  completely explicit, so relative strength equals a tensor cover number
  exactly. Claim X remains an open question of independent interest but is
  no longer needed for hardness.
- R029 could replace Section 6 (it gives the same equivalence with
  threshold \(8(k+2r)^2\), independent of \(p\)).

## Not covered

HARD02-C (Section 8), the file R007_LINEAR_HARDNESS.md (next), novelty.
