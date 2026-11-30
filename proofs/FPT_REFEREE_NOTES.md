# R008: adversarial re-read of the proof chain (round 319)

Files re-read from disk: BASIC_IDENTITIES.md (Part A),
FPT_STEP1_CLUSTERING.md, FPT_STEP3_GAUGE.md, FPT_STEP4_ALTERNATIVE.md,
FPT_STEP5_EXTENSION.md. Reader: the Claude session, i.e. the author of four
of the five notes; this is a second pass, not an independent review.

| # | Point examined | Verdict |
|---|---|---|
| 1 | Lift of a decomposition with dependent factors | OK. \(U\) is the image of \(H:E^*\to E\), \(m=\dim U=\operatorname{rank}H\) is even and at most \(2t\); the \(L_p=H(\varphi_p)\) span the image because the \(\varphi_p\) span \(E^*\). Degenerate case \(H=0\) means \(Q=0\), \(m=0\): the skeleton with no factors must be allowed (clarification C1). |
| 2 | Pairing matrix and residual equation | OK. For any alternating \(M\), \(\sum_{j<k}M_{jk}F_jF_k=\mu(\sum_{j<k}M_{jk}F_j\wedge F_k)\); soundness needs nothing else. On a positive instance \(H\) has such an expression in the basis \(u_j\). |
| 3 | Legal solutions and fixed centers in the gauge move | OK. The move changes only \(E_j\); ranks do not increase, so the tuple stays legal. Linear independence of the \(F_j\) is used nowhere (not in G4, X1 to X3, soundness or completeness). |
| 4 | External sum \(\bigoplus S_j^*\) versus internal sum \(\sum S_j\) | OK. \(J\) lives on the external sum, of dimension \(\sum\operatorname{rank}E_j\le24t^2\); step 4 needs injectivity of \(\pi\) on each \(S_j\), implied by injectivity on \(\sum S_j\) (dimension at most \(24t^2\)). |
| 5 | Universality of the projection family | OK. The family depends on \(n\) and \(D=48t^2\) only; later rounds use the coordinate basis of the previous target. |
| 6 | Section and bidegrees in step 5 | OK. One basis \(x_i,o_k\) is fixed per projection; \(L_j\), the parts \(G_i^X,g_i^k\), \(Q_k\) and \(b_k\) are all taken in it. Bidegree \((3,1)\) of a product of two elements of \(\Lambda^2V\) arises only from \((2,0)\times(1,1)\). |
| 7 | Completeness | OK. \(e_j=\Lambda^2\pi(E_j)\) has the same rank as \(E_j\) and support \(\pi(S_j)\); it is enumerated; X2 gives a solution of each system and X3 its uniqueness; X1 rebuilds \(E_j\). |
| 8 | Running time | OK. Greedy centers: \(O(n^2)\) contractions, each compared with at most \(2^{2t}\) centers. Per candidate: \(n-D\) linear systems in at most \(24t^2\) unknowns. With the alternative step 4, \(D=O(t^2)\). |
| 9 | Use of characteristic two | Essential in: R001 as stated (signs), symmetry of \(M\) in G3, and G4 (the map \(\operatorname{id}+y\otimes\ell\) kills \(y\) when \(\ell(y)=1\) because \(1+1=0\)). In odd characteristic one would use \(\operatorname{id}-y\otimes\ell\) and track signs; not examined. |

**Result.** No gap found on these nine points.

**Clarifications to carry into a write-up.**

- C1. Allow \(m=0\) (accept iff \(Q=0\)).
- C2. Section 3 of FPT_STEP5_EXTENSION.md names the family of Corollary P4;
  the algorithm and Lemmas X1 to X3 work verbatim with the family of
  FPT_STEP4_ALTERNATIVE.md, which gives the exponent \(2^{O(t^4)}\).
- C3. In step 4 the budget must cover \(\dim\sum_jS_j+\dim\operatorname{im}J
  \le48t^2\).

Limits of this pass: same reader as author; no new computation; the
parameter regime of the theorem is untested numerically.

## Auditor revision (2026-11-30, second AI audit)

See [audits/AUDIT_FPT_SUMMARY_REFEREE_NOTES.md](../audits/AUDIT_FPT_SUMMARY_REFEREE_NOTES.md).
The nine points were checked against the audited step files; no gap found.
Three reading notes, no statement changed:

1. Point 1, "\(H=0\) means \(Q=0\)": only the implication
   \(H=0\Rightarrow Q=0\) holds and only it is used. The converse is false
   (\(x_1x_2\cdot x_1x_3=0\) has a lift of rank 2); a positive instance with
   \(Q=0\) is accepted through the empty skeleton whatever lift one starts
   from.
2. Points 5 and 8 use the letter \(D\) in two senses. In point 5 and in C3,
   \(D=48t^2\) is the dimension budget of FPT_STEP4_ALTERNATIVE.md. In
   point 8, "\(n-D\) linear systems" and "\(D=O(t^2)\)" refer to the target
   dimension \(\dim X\le256(48t^2+1)\) of the projection.
3. Point 8: each system has at most \(\sum_j\operatorname{rank}e_j\le24t^2\)
   unknowns and \(\dim\Lambda^3X=O(t^6)\) equations.
