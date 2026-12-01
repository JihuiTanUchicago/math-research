# Status of the Claude session's work, 2026-12-01 (rounds 486-500)

Continues proofs/STATUS_CLAUDE_2026-12-01.md (rounds 463-485). All statuses PENDING AUDIT.

## 1. What changed

| item | statement | evidence | solver use |
|---|---|---|---|
| F029 confirmed (r486) | FPT for \(S_{2,2}\) over \(\mathbb F_q\): the extension equations share one map \(J_X\); its kernel gives independent choices per direction, \(q^{(n-d)\dim\ker}\) branches; kernels occur in data (r486) | analysis + r486.py | none |
| r487 | 1+1 additivity of a-strength holds on 68 random direct sums | fresh SAT encoder r487.py | SAT |
| **R088** | ADD-K2 \(s(T+xuv)=s(T)+1\) for every cubic in \(\le6\) variables over \(\mathbb F_2\); 6 orbits of \(\Lambda^3\mathbb F_2^6\) (sizes 1, 1395, 54684, 166656, 357120, 468720) enumerated exhaustively; strengths 0,1,1,2,2,1 | r490_orbits.py, r488.py | SAT for \(s\le1\) rows and residual cases |
| **R089** | same for \(\le7\) variables; 11 orbits (count from arXiv:2606.28473, separated by a contraction-rank invariant); all strengths \(\le2\) | r491_*.py | partly SAT |
| **R090** | \(s(xuv\oplus x'u'v'\oplus x''u''v'')=3\) | r498_linear.py: FO + SO + FO3 exclude every candidate | **none** (linear algebra only) |
| 2+2, split rank 6 (r492-r495) | for the two strength-2 orbits A, B of R088: no 3-pair decomposition of \(A\oplus A\), \(A\oplus B\), \(B\oplus B\) whose six independent forms span a split killer | r492-r495, about 11,000 fixed-form SAT calls | SAT |
| tools | Lemma FO (archive), Sp(4)/Sp(6) gauge with fixed forms, K-graded second-order tests SO (rank 4 and 6) and SO3 (rank 3), each positively controlled | r488, r493, r498, r499 | n/a |

## 2. Error found and corrected (round 496)

Lemma SPLIT says that when both reductions vanish, \(K\cap V_i\) are killers; it does not say \(K\) is split. The r488 enumeration (rounds 488-491)
omitted non-split killers \(K\supset K_1\oplus\langle x\rangle\) with a mixed extra form. Added, positively controlled (round 497: such decompositions
exist and are found), and all \(s=2\) cases of R088/R089 re-run: still UNSAT. R088/R089 stand with the corrected procedure.
Two earlier bugs caught by controls: SO first version dropped the terms \(z_jn_{jj}\) (r493); a hard-coded variable offset in graph shapes (r491).

## 3. Solver dependence of R088-R090 (after round 499)

- Solver-free: R090; R089 classes 3, 6, 9, 10 (the \(s=2\) nondegenerate ones except class 7).
- SAT-dependent residue: R088 orbit 166656 (52 rank-3 slot choices), R089 class 7 (119 rank-4 killers); \(s\le1\) rows (plain SAT with 1 pair).
- Everything depends on the archive hand lemmas SPLIT and FO and on exhaustive killer enumeration by computer.

## 4. 2+2 state

Excluded: split killers, rank 6. Remaining: (i) non-split superspaces of split killers of dim 4, 5 with zero reductions; (ii) graph shapes with
\(c\ge3\), including diagonal graphs for \(A\oplus A\), \(B\oplus B\); (iii) forms of rank \(\le5\).

## 5. Impact on P vs NP (honest)

Unchanged: none directly. Additivity of strength on direct sums is the missing step from the \(S_{2,2}\)/exterior hardness results to hardness
of full strength and to gap amplification. Small-case evidence (ADD-K2 up to 7 variables, R090, 2+2 partial) supports additivity, unlike tensor
rank (Shitov). Evidence in small dimension is weak evidence for the general statement.

## 6. Directions, ranked (session's estimate)

1. Complete 2+2 for A, B (remaining cases (i)-(iii)) with FO/SO filters: P(success) ~ 70 percent, 3-5 rounds; value: first nontrivial
   \(s_1,s_2\ge2\) additivity instance beyond \(\det_3\oplus\det_3'\).
2. A hand proof pattern: ADD-K2 for all \(T\) whose killers satisfy an FO-independence condition (generalizing archive round 244): P ~ 15 percent;
   value: a general (not case-by-case) theorem.
3. Full-strength hardness via additivity for the gadget family of R082 (needs additivity only for specific structured blocks): P ~ 5 percent.
4. FPT for \(S_{2,2}\) over \(\mathbb F_q\): blocked (F029), P ~ 10 percent.
5. Explicit lower bounds: rigidity-hard, P < 1 percent.

Decision: continue with direction 1 now, keeping direction 2 in view (which structural property makes FO/SO exclude everything).

## Round 512 addendum

R091 registered: 2+2 additivity for all pairs of strength-2 cubics in 6 variables (A, B), computational, PENDING AUDIT.
