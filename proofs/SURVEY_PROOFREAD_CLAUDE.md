# Proofread of papers/strength_hardness_survey.tex (round 531)

Read end to end against THEOREM_REGISTRY.md (R077-R093). Findings:

| # | location | finding | action |
|---|---|---|---|
| 1 | abstract | "NP-complete over finite fields" for both invariants omitted that characteristic 2 for \(S_{2,2}\) is conditional on R007 (R086/R087) | fixed: abstract states the condition |
| 2 | Thm 1.1 | char \(\ne2\), coefficients \(\{0,\pm1\}\), NP-complete for \(\mathbb F_q\), \(q\) odd: matches R082/R083 | none |
| 3 | Sec 1.6 parameters | \(2\ell>8sf_F(4s)\) with \(f_F(d)=d\) gives \(\ell=16s^2+1\); \(\Theta(\rho)=2\rho(f(\rho)+f(k+\rho))\le5\rho^2\le6\rho^2\) since \(k\le\rho/2\): consistent | none |
| 4 | Sec 1.7 | conditional status of characteristic 2 stated explicitly; scope "multilinear quartics" stated | none |
| 5 | Lemma 2.2 | needs the reduced echelon basis with pivot = smallest index of each row (stated); "\(b\le a\)" direction consistent with the antichain checks | none |
| 6 | Thm 2.3 | ranges \(k=1,d\ge3\); \(k\ge2,d\ge2k\): matches R093 after round 524 | none |
| 7 | Sec 3 | "equivalent to robustness" is correct for our instances via R084 (full \(\ge t+1\) on NO instances iff every codimension-\(a\) restriction keeps \(S_{2,2}\ge t+1-a\)) | none |
| 8 | references | dangling reference to the omitted appendix replaced in round 530; no undefined references remain | none |
| 9 | typesetting | double subscript in \str_F fixed in round 530 (both files) | none |

No mathematical inconsistency with the registry found; one scope statement corrected.
