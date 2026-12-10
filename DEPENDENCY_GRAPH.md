# Dependency graph

Arrows go from prerequisites to downstream claims. Edges reflect the
available sources and are provisional where primary proofs are missing.

~~~mermaid
flowchart TD
 R001 --> R003
 R002 --> R003
 R001 --> R004
 Half[Half-dimension lemma] --> R004
 R004 -. shared high-rank machinery .-> R005
 R002 --> R006
 R003 --> R006
 R004 --> R007
 R006 --> R007
 R001 --> R008
 Gauge[Gauge normalization] --> R008
 Proj[Universal projection] --> R008
 R008 -. shared method .-> R009
 R010 --> R011
 R006 --> R014
 R007 --> R014
 R010 --> R014
 R018 --> R019
 Pair[Exterior pairing and quotient-map equivalence] --> R021
~~~

R012 and R013 use saturation-related arguments. An exact dependency from
R013 to the syzygy step of R007 requires the source. R015 needs separate
source proofs for the inverse pencil construction, degeneration lemma and
module criterion. R016's polynomial case and R017's two-stage argument
await primary sources. R020 blocks the attempt to bound the parameter
\(d\) of R019 by \(t\) alone.

Note (round 312): the second-party proof of R004 uses R001 only; the edge
from the half-dimension lemma is now backed by
[proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md).

Note (round 313): the second-party proof of R005 uses R001 and the
half-dimension lemma (the same machinery as R004), matching the dotted
edge above.

Note (round 317): the second-party proof of R008 depends on R001 only;
the Gauge and Proj nodes are backed by proofs/FPT_STEP3_GAUGE.md and
proofs/FPT_STEP4_PROJECTION.md.

## a-strength block (R022–R026)

~~~mermaid
flowchart TD
 Kill[Killer enumeration for C5] --> R022
 Kill --> R025
 Graded[Graded first and second order tests] --> R022
 Graded --> R024
 Graded --> R025
 Shape[Shape classification of killers of a direct sum] --> R025
 R001 --> R028
 R003 -. sharper threshold .-> R028
 R028 -. special case of .-> R006
 R001 --> R029
 R010 --> R030
 R030 --> R031
 R029 -. conditional reduction, Claim X open .-> R007
 R031 -. conditional reduction, Claim X open .-> R007
 R029 -. reconstruction of .-> R006
 R028 -. special case of .-> R029
 R025 --> R026
 R025 --> R027
~~~

R023 rests on exact SAT only. No dependency on R001–R021 is used; the link
to the exterior strength \(\sigma\) is the identity \(s(T)=\sigma(aT)\).


## Recovered hardness dependencies

The missing definitions and proof material for R006 and R007 have been supplied. The following graph is the current proof dependency chain for the recovered routes.

~~~mermaid
flowchart TD
 Quinlan[Quinlan 2011 arbitrary-field dimension theorem] --> R002
 R001 --> R003
 R002 --> R003
 R002 --> R006
 R003 --> R006
 R001 --> R006
 R001 --> R004
 R004 --> R007
 R006 --> R007
 R029 -. weaker ambient dimension alternative .-> R007
 SAT[Classical 3-SAT NP-completeness] --> R007
 CLIQUE[Classical CLIQUE NP-completeness] --> HARD02
 Elementary[Elementary kernel bound and symplectic completion] --> HARD02
~~~

See [R006](proofs/R006_SHARP_FORCING.md), [R007](proofs/R007_LINEAR_HARDNESS.md), and [HARD02](proofs/HARD02_CLIQUE_HARDNESS.md). HARD02 does not depend on R002–R008. Historical graph notes are preserved.

## Explicit lower-bound program

- LB01: elementary homogeneous-component ideal induction; related prior work Brand–Kaski–Wang (ESA 2026).
- LB02: lift formulation, alternating normal form, support counting.
- LB03: multidegree projection, elementary contraction and multiplication maps.
- LB04: R010, R011, alternating normal form.
- Phase B exact tests: R010–R011 and complete enumeration of Ann_2(Q) for one-product feasibility.

## Phase B second batch

- LB05: historical Theorem M (NOTES §6bd), rederived using R010.
- LB06: R010 and the cancellation mechanism of Theorem M; nonzero residual generalization.
- LB07: LB04 representation model, elementary cyclic translation and sign classes.
- Exact finite strengths use R010–R011, historical Theorem M, previous complete one-product exclusions, and verified upper witnesses. No inference from timeout.

- R032 (round 329): depends on R010 (lower bound) and on explicit witnesses (upper bound). Closes the two n = 8 intervals of the Phase B table of EXPLICIT_LOWER_BOUNDS_PHASE_A.md.

## Phase C first batch

- LB08: R010, matrix determinant lemma and elementary finite-field eigenvalue calculation.
- LB09: historical Theorem M/LB05 and monotonicity under linear projections.
- LB10: R010 divided-power coefficients, matching involution and code translations.
- LB11: elementary finite-field Fourier transform, dual code, lift block projection, rank subadditivity. Depends on LB09's candidate and code property. No unrestricted superlinear claim.

- R033 (round 330): depends on R001 (double contraction). Barrier statements use only rank ≤ n and partition rank ≤ n.

## Phase C second batch

- LB12: R010, LB09 and alternating normal form.
- LB13: LB12, pair projection bijectivity, elementary SL_2 generation over F_p, multidegree equations.
- LB14: LB03, LB09, LB11, sparse diagonal matrix bound and basis-column support. No symmetry assumption in necessary conditions.

## Phase C third batch

- LB15: LB12, LB13 rectangle mechanism, prime-field shear generation, four-partite projection, even lift rank. Extends the restricted rigidity result to half-dimensional quadratic spaces.
- LB16: elementary matrix reshuffling and centralizer dimension; identifies a barrier to ordinary rank-error control, not a bound on actual kernel corrections.

- R034 (round 332): depends on LB09 (lower bound) and explicit witnesses; the equality \(R_{2,2}(Q_3)=5\) depends on solver UNSAT answers.

## Phase C fourth batch

- LB17: LB15, linear quotient and exact affine block projection enumeration. No nonlinear exclusion for the ten exceptional directions.
- LB18: R034's verified witness, exact support annihilator computation, rank-two perturbation lemma. Does not prove global minimality.

## Phase C fifth batch

- LB19: R034 witness, exact finite linear intersection certificates.
- LB20: LB19, R010, LB09/LB10, exact higher multiplication kernel, divided-square recovery.
- LB21: LB19/LB20, symplectic completion, R010 and exact relative product tests. Excludes three-or-more-dimensional support intersection for a rank-six lift, not all rank-six lifts.

## Phase C sixth batch

- LB22: R010 divided-square identity and symplectic completion; independent of R034.
- LB23: LB22, R034, exact plane-annihilator computations and Theorem M for exceptional-plane slice exclusions. Rank distance by quotient rank inequality.
- LB24: Theorem M, cubic matching parity, exact group projection tests.

- LB25: R010, disjoint-triple quotient lemma, exhaustive finite binary enumeration.
- LB26: LB25, code symmetries, symplectic restriction rank, elementary zero-product classification.

- LB27: Theorem M, symplectic completion and coordinate slices.
- LB28: LB26–LB27, LB24, R010, finite plane and shared factor enumeration; independent final-check routine.

- LB29: alternating pencil congruence classification (arXiv:1406.3163), LB26 zero-product lemma, exhaustive finite rank computation, analytical remaining cases.
- LB30: R010, LB06 cancellation mechanism.
- LB31: LB28–LB30, contraction identity and exact GF(2) computations.

- LB32: LB29, LB31, symplectic restriction/completion, exact product equation elimination.
- LB33: LB32, cubic cover membership, simultaneous linear graph recovery, exhaustive GF(2) linear systems and verified target symmetries.

- LB33 graph-lift recovery: same mechanism as R008 step 5 (FPT_STEP5_EXTENSION.md, X1–X2); no independent new technique claim.
- LB34: R034 archived witness structure, code translations, elementary exterior multiplication, shared correction factors. Independent of LB19–LB33 lower-bound arguments.

- R035 (round 340): elementary; uses only the definition of \(Q_p\) and the translation \(b\mapsto b+1\). Related to LB34 (same construction class).

- R037 (round 343): uses the block argument of LB11 (cross-pair blocks of an invariant lift), R036 (problem (star)), and elementary linear algebra; no dependence on R001-R034.

- R038 (round 346): same proof as R037 with a three-point configuration; no further dependencies.

- R039 (round 351): R037/R038 (key inequality, averaging) plus external inputs: Lemm, Proc. AMS 143 (2015) (lower bound 1.77898), Katz–Tao 1999 (upper bound 11/6), projective invariance and combinatorial formulation as stated in Tao, arXiv:2511.15135.

- R040 (round 356): R035 (criterion and correction count), extended to several products per orbit; computer verification of the gadget (r364.py, r366.py). Related: LB34, LB38–LB41 (owner).

- R041 (round 358): extends R040 (same hub); uses R035 for corrections.

- R042 (round 359): R041 construction; the statement itself is a finite verified identity (independent of R035/R041 proofs).

- R044 (round 361): R041 (hub and spokes), R035 (corrections), translation symmetry in the row direction; computer search only for the existence of tiles (a finite check each).

- LB42 depends on Theorem M for minimality (as invoked by LB40), elementary exterior multiplication and invariance of the projected factor span. It does not depend on LB41 or on the solver.

- LB43 uses LB40, the common pure factors, and pairwise intersection at most one across rows. [Proof](proofs/R034_TWO_ROW_COORDINATE_COVERS.md)

- LB44 uses LB40's common factors and block-line cover lemma, followed by coordinate projection and coefficient comparison. [Proof](proofs/R034_ONE_COORDINATE_COVER.md)

- LB45 uses LB40, LB44, the block multigrading and prime cyclic translation; the p=3 extension also uses exhaustive quotient tensors. [Proof](proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md)

- LB46 uses LB40, Theorem M, and LB45's multidegree/translate argument. [Proof](proofs/R034_RANK_TWO_COMMON_DIVISOR.md)

- LB47 uses LB46, the LB43 matching argument adapted to punctured rows, and elementary alternating-form linear algebra. [Proof](proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md)

- R045 (round 375): finite verified identity (witness); construction uses LB34's pure parts and the R035 kernel freedom.

- R046 (round 376): finite verified identity (witness); construction from R042 plus kernel optimization.

- R047 (round 377): finite verified identities (witnesses); optimality statements are SAT/UNSAT results of r393.py for fixed pure parts.

- R048 (round 378): finite verified identities (witnesses).

- R049 (round 379): finite verified identities for each listed p; extends R045, R047, R048; LB34 (owner) supplies the pure parts.

- R050 (round 380): LB34 (owner) -> R050 (p = 1 mod 3 proved; p = 2 mod 3 verified up to 59).

- R051 (round 382): R040 (gadget) -> R051 (explicit corrections). Manuscript papers/upper_bounds_Qp.tex collects R040, R041, R044, R050, R051.

- R052 (round 383): R041, R044 -> R052 (explicit linear term for tiles).

- R054 (round 387): R053, line picture (section 26) -> R054 (single product, |P| <= 2, all primes; third row iff lambda harmonic). Manuscript updated with R052, R054 and the p <= 67 table.

- R055 (round 388): R054, support lemma (section 15) -> R055 (|P| = 3: share1+pair proved; share3 computational to p = 23; heredity conjecture).

- R056 (round 389): R054, R055 -> R056 (share3 case; |P| <= 3 settled for all primes).

- R057 (round 390): section 41 graph criterion -> R057 (|P'| = |P| = 2, computational to p = 29).

- Round 391: R057 -> reduction (Lemma A proved; C1, C2 computational).

- Round 392: evidence for the three-rows conjecture (section 46), no new result node.

- Round 393: R057 note (no mixing), evidence for the three-rows conjecture.

- Round 394: R057 note (component of K0).

- Round 395: R057 notes (dichotomy, C2 mechanism).

- Round 396: R057 partial (C2 for P = P', joining mechanism).

- Round 397: R057 note (pi1-edges at K0).

- R058 (round 398): Lemma A, sections 48-51 -> R058 (R057 for both-sharing pairs, all primes).

- Round 399: manuscript proposition (R058, C2(a)); R057 open part classified.

- Round 400: Lemma Z (R057 partial).

- Round 401: Lemma M (R057 partial).

- Round 402: Lemma E (R057 partial).

- Round 403: R057 isolation lemma (data).

- Round 404: correction of the R057 isolation statement.

- Round 405: R057 reduction to families (A), (B).

- R059 (round 406): R058, Lemmas E, Z, C2(a), families (A), (B) -> R059 (R057 for all primes).

- Round 407: R059 audit, manuscript Theorem 8.

- R060 (round 408): section 26 lines, R054 setting -> R060 (monomial P', P of the same type, any size).

- R061 (round 409): R056 kinds, R060 -> R061 (monomial P', arbitrary P: reduction, two cases).

- R062 (round 410): R060, R061 -> R062 (k = 1, monomial P', any P: at most 3 rows).

- Round 411: R062 audit, manuscript Theorem 9.

- Round 412: R062 sharpening (partial).

- R063 (round 413): R054, R062 -> R063 (monomial P', any P, non-harmonic lambda: at most 2 rows).

- Round 414: R063 audit, manuscript.

- Round 415: data only.

- Round 416: data only.

- Round 417: data only.

- Round 418: partial reduction (|P'| = 2, two types).

- R064 (round 419): sections 72, 73 -> R064 (normal form of P for a two-type sharing binomial P').

- Round 420: R064 data and eps = 1 lemma.

- Round 421: partial lemma.

- Round 422: summary only.

- R065 (round 423): R064, R058 -> R065 (normal form with L = 0, eps = 0).

- Round 424: data only.

- R066 (round 425): R064, R059, section 74 -> R066 (normal form with sigma empty).

- Round 426: audits.

- Round 427: data only.

- Round 428: partial lemma.

- Round 429: k = 2 evidence.

- Round 430: refined conjecture (3k - 1, non-harmonic).

- Round 431: F023 (special primes).

- Round 432: F024.

- Round 433: negative record attempt.

- Round 434: manuscript only.

- Round 435: data only (F023 extended).

- Round 436: data only.

- Round 437: F026 correction.

- Round 438: data only.

- Round 439: data only.

- Round 440: manuscript correction.

- Round 441: data only.

- Round 442: data and a trivial lemma on the mixed normal form; no new edges.

- Round 443: data only; no new edges.

- R067 (round 444): R054-style single-variable-group principle, section 82 (coupling), sections 96-97 (data) -> R067 (mixed case |sigma|=|L|=1).

- Round 445: R067 -> manuscript Theorem thm:mixed; data only otherwise.

- Round 446: data only.

- R068 (round 447): R067 method (section 98) -> R068 (support lemma for one group, any L).

- Round 448: section 102 uses R067, R068; no new registry node.

- R069 (round 449): R067 (displacement), single-variable-group principle -> R069 (S-group for eps=1).

- Round 450: R068, R069 -> manuscript; no new edges.

- R070 (round 451): R069 -> R070 (S-group support, any L).

- R071 (round 452): R067, R068, R069, R070 -> R071 (mixed case |sigma|=1, |L|=2).

- Round 453: R070, R071 -> manuscript; no new edges.

- Round 454: data only.

- Round 455: data and an explained family; no new edges.

- R072 (round 456): R068 -> R072 (singleton solutions).

- Round 457: data only.

- Round 458: data only.

- R073 (round 459): R065, R068 -> R073 (|sigma|=2 group lemmas).

- R074 (round 460): R073(a) -> R074 (|sigma|=2, L in one group).

- R075 (round 461): R073(a), R074 -> R075 (|sigma|=k Y-group structure; conditional unit result).

- R076 (round 462): R075, R074 -> R076 (|sigma|=k, L in one group, eps=0).

- Round 463: no new edges (literature and plan).

- Round 464: analysis only.

- R077, R078 (round 465): R006 (as template) -> R077 -> R078; toward a symmetric R006 for quartic strength S_{2,2}.

- R079 (round 466): R077, R078 -> R079 (symmetric forcing).

- R080 (round 467): R078 -> R080 (symmetric anchor, lift uniqueness).

- R081 (round 468): R080, R007 (gadget) -> R081. R082: R079, R081 -> R082 (NP-hardness of quartic strength over C).

- Round 469: audit only.

- Round 470: manuscript only.

- R083 (round 471): R077 (field-free variant via Quinlan, as in R002), R078-R082 -> R083.

- Round 472: manuscript and a negative note.

- Round 473: wording only.

- R084 (round 474): standalone lemma (full strength via restrictions); reduces full-strength hardness to robustness of R081 instances.

- R085 (round 475): R079, R084 -> R085 (robust forcing).

- Round 476: analysis only.

- Round 477: manuscript only.

- Round 478: verification only.

- Round 479: plan only.

- R086 (round 480): R007 (+R080 anchor) -> R086 (S_{2,2} over F_2[x] NP-complete).

- Round 481: verification only.

- R087 (round 482): R004, R006, R007 (field check), R080, R086 -> R087.

- Round 483: survey only.

- Round 484: analysis only.

- Round 485: status file only.

- Round 486: analysis only.

- Round 487: experiment only (OPEN_PROBLEMS additivity, ADD-K2).

- Round 488: infrastructure only (ADD-K2 procedure).

- Round 489: computational evidence for ADD-K2 (OPEN_PROBLEMS).

- R088 <- ADDITIVITY.md Lemmas SPLIT, FO; r488 procedure; r490 orbit enumeration.

- R089 <- R088, arXiv:2606.28473 orbit count, r488 procedure.

- Round 492: analysis only (2+2 additivity).

- Round 493: tooling only.

- Round 494: partial computation (2+2).

- Round 495: computation (2+2 split rank 6) <- Lemma FO, SO test, Sp(6) gauge.

- R088, R089 now depend on the corrected r488 (INCLUDE_NONSPLIT), re-run round 496.

- Round 497: control only.

- R090 <- Lemma SPLIT (enumeration), Lemma FO, Sp(4) gauge, SO test (r498), FO3 (r489).

- Round 499: SO3 tool; R089 class 7 rank-3 part now linear-algebra only.

- Round 500: status file; 2+2 case (i) partial.

- Round 501: computation (2+2 case (i)).

- Round 502: computation in progress.

- Round 503: computation.

- Round 504: computation.

- Round 505: computation.

- Round 506: 2+2 case (i) computation complete.

- Round 507: 2+2 case (ii) analysis.

- Round 508: 2+2 case (ii) complete.

- Round 509: 2+2 rank 4.

- Round 510: R088/R089/R090 rank-3 parts and 2+2 r508/r509 re-verified after XOR bug fix.

- Round 511: 2+2 rank 5 partial.

- R091 <- R088 (orbits), Lemmas SPLIT, FO, Sp(6) gauge, SO/SO5/product tests, rounds 492-512.

- Round 513: paper only.

- Round 514: analysis (F032).

- Round 515: analysis (F032).

- Round 516: computation.

- Round 517: analysis note ADDITIVITY_VALUE_CLAUDE.md.

- Round 518: tooling (r518_ext_full.py), F033.

- Round 519: analysis; direction change.

- R092 <- arXiv:2607.02241 Lemmas 7, 9, 10; new characteristic-free Lemma (proofs/SLICE_STRENGTH_FQ_CLAUDE.md).

- Round 521: R092 audit.

- Round 522: paper only.

- R093 <- R092 substitution lemma.

- Round 524: R093 extension.
- R094 <- slice rank NP-hardness (Blaeser et al. 2021, external); new copy-contraction lemma (round 538). Independent of R092/R093.
- R095 <- R094; Blaeser et al. 2021 Sec. 5 gadget and Lemma 5.3; Tao-Sawin; bounded-occurrence Gap-3SAT (PCP, Feige 1998).
- R096 <- Sawin-Tao pivot method (external); independent of R094/R095. Partial case of C543.
- R097 <- Sawin-Tao (external); same contraction idea as R094. Implies R094 for antichain-supported T3; covers all splits in the class of injective-antichain 3-projections.
- R098 <- R095 (gadget, gap), Sawin-Tao, torus degeneration lemma (new). Strengthens R092 (d = 3) to inapproximability.
- R099 <- R098 degeneration method, R095, R094 copy support. Upgrades R092 (exact) to inapproximability for S_{d-1,1}.
- R100 <- round 542 constant-sum labelling lemma, Sawin-Tao, external VC hardness (Chlebik-Chlebikova; UGC via arXiv:1612.00156); transfers through R094/R097/R098/R099. Supersedes R095 constant.
- R101 <- R100 construction generalized to d colours; R097 (partition rank), R099 (slice strength), Sawin-Tao; UG VC on d-partite graphs (arXiv:1612.00156).
- R102 <- R101 construction; external: Dinur-Safra 1.36 on bounded-degree graphs (arXiv:1502.03316 Cor. 15), greedy colouring.
- R103 <- R100 construction (graph tensors), KMZ geometric rank definition; external VC hardness as in R100. Independent of Sawin-Tao.
- R104 <- R103 stratification (exact count over F_q); R100/R102 VC hardness on bounded-degree graphs.
- R105 <- R104 + restriction of scalars (trace form).
- R106 <- R101 construction, R103 stratification.
- R107 <- R103 stratification generalized; class of the constant-sum labelling lemma.
- R108 <- R107 + semicontinuity of geometric rank (KMZ).
- R109 <- R107 proof (condition (P)), KMZ symmetry of GR.

- Round 525: analysis.

- Round 526: paper/status only.

- Round 527: computation.

- Round 528: analysis (F034).

- Round 529: paper only.

- Round 530: paper only.

- Round 531: proofread.

- Round 532: computation.

- Round 533: analysis.

- Round 534: planning.
- R110 <- labelling lemma (R100), Strassen tight-tensor formula (CVZ Thm 4.4, Cor 4.5), KMZ Q <= GR <= SR; finite witness r580_verify.py.
- R111 <- R110, KMZ sandwich, Strassen/CVZ tight formula, Tao-Sawin power bound, Sawin-Tao covering lemma (exact values).
- R112 <- R100, R103, R111, direct-sum additivity of SR (arXiv:2105.08394) and GR.
- R113 <- definition of subrank (restriction), C584; feeds C572 for disjoint unions of triangles.
- R114 <- labelling lemma, Sawin-Tao covering lemma, R097, R099, R106-style stratification, hypergraph vertex cover hardness (Sachdeva-Saket, Guruswami-Saket).
- R115 <- R114, R104 counting.
- R116 <- R114, singular-locus bound for strength, stratification (as R103/R106).
- R117 <- R103, R106, R114, R116, upper semicontinuity of fibre dimension.
- R118 <- definition of subrank; C597 <= C598.
- R119 <- definition of subrank, Cauchy-Binet type expansion; hardness from 3DM (Karp, Kann) and k-DM (Hazan-Safra-Schwartz). Supersedes the route through C598.
- R120 <- R114, R117, R119, Aharoni's theorem (Ryser for k = 3).
- R121 <- R119, R110, R111, R112 method.
- R122 <- linear algebra; supports R110/R111 (tightness checks).
- R123 <- CGLV/Strassen characterization of tightness, Schwartz-Zippel.
- R124 <- NAE-3SAT (Schaefer), labelling-lemma style sum positions; contrasts R122.
- R125 <- R119, R118, Chlebik-Chlebikova.
- R126 <- R120, NP-completeness of 3-regular 3DM.
- R127 <- R110, R119, R126.
- R128 <- R100, R111, R121, labelling lemma, Sawin-Tao.
- R129 <- R100, R103, R111, R128.
- R130 <- R100, R103, R107, labelling lemma, Sawin-Tao.
- R131 <- R104, R130.
- R132 <- R114, R117, R130.
- R133 <- R131, linear Cauchy-Davenport (Eliahou-Lecouvey; Bachoc-Serra-Zemor).
- R134 <- R130, elimination theory, Schwartz-Zippel.
- R135 <- C627 (special case), F052.
- R136 <- R122, R135; conditional on C642 for subrank.
- R137 <- R135, R136, Sawin-Tao; links C642 to C584.
- R138 <- C647 (refutes over F2), lemma Q(S+R) <= Q(S)+sr(R).
- R139 <- Strassen support functionals, C642.
- R140 <- C584 (case k = 2).
- R141 <- R119, R135 (context).
- R142 <- substitution method; implies R140; with R137 gives C642 for triangle/path/even-cycle components.
- R143 <- substitution method (R142); implies R137, R139, R142.
- R149 <- R148, round 677 (1)-(6); reduces C676 to all-pairs cancellation-bound supports.
- R150 <- linear algebra (round 701); Lemma K' is its diagonal special case; reduces C698 to non-concise (B, C)-images.
- R151 <- R150; normal form <r> + e_0 (x) L of the codimension-one hard case of C698.
- R152 <- R149, R148, d <= 2 enumeration, round 694 d = 3 census, exact Groebner computation (r704_gb.py); Lemma F for d <= 3 in characteristic 0 and over F2.
- R153 <- R149, R152, d = 4 census (r705_d4.py) and F2 SAT; GF(p) Groebner for d = 3.
- R154 <- R149, R153 census, rank-one/rank-two case lemma for two-cell groups, exact case-split Groebner bases (r706_case2.py); Lemma F for d <= 4 in characteristic 0.
- R155 <- R154 (case lemma), R149, R153 census; propagation certificate, Lemma F for d <= 4 over every field; C707 would give Lemma F in general.
- R156 <- R155, R154, R146; reduces C708(a) for all-rank-1 cases to alternating share/mate cycles inside type-c (type-b) groups.
- R157 <- R154, R146, R149; Lemma F for full restrictions with all group matrices rank one of a single type (orientation of the b-value path/cycle graph with coordinate propagation).
- R158 <- R157, R154, R146; Lemma F for all rank-one full restrictions (mixed types, bad cells); remaining: rank-2 groups (C708(b)).
- R159 <- linear algebra (Laplace expansion); fullness passes to Z - G_q for suitable q (induction tool for Lemma F).
- R160 <- R149, R154, R155; SAT zero-pattern certificate + symmetry-reduced d = 5 census; Lemma F for d <= 5 over every field.
- R161 <- R157, R158 (proof uses only the C712 rule families); C712 reduces to pattern-level rank reduction.
- R162 <- C712 rules; pattern-level analogue of R159 (deletion of an index and its SDR owner); induction tool for C712.
- R163 <- C712 rules; pairing-free subsystem and its all-rank-1 type problem (2-SAT); pairing carries most of the contradiction.
- R164 <- R158, R161 (propagation), R154 (rank-2 groups on coordinate planes); C714 without cross-type contact between p and q.
- R165 <- R164, R158, R161, R154; C714 proved (Lemma F with at most one rank-2 group matrix).
- R166 <- R154 (coordinate planes), pattern rules (carrier, pairing); segment lemma for walks between rank-2 groups; reduces Lemma F to a local 2-SAT over rank-2 choices.
- R167 <- R164, R165, R166, R158; Lemma F when no rank-2 group owns another (C717 (a) in that case).
- R168 <- R164, R165, R166, Lemma S2 (round 751); V4 for a single owner pair (chain of length 2 ending at a typed owner).
- R169 <- R158, R164, R166, tightness (the crossed parity support is not tight); isolated mutual owner pair.
- R170 <- R158, R166, R169; owner cycles decouple; reduces cycles to C718 (all-rank-2, single owner cycle).
- R171 <- R169, R170, structure lemma (S1-S3); owner cycles of length >= 3; closes C718 and the all-cycle case of Lemma F.
- R172 <- R158, R164-R171, R149; Lemma F in general (sketch): uniform rule RC5.
- R173 <- R149, R160 method; d = 6 census complete (Lemma F certified d <= 6).
- R174 <- R154, R151, Sylvester's inequality; |K| = 1 codimension-one case of Lemma K on sampled d = 4, 5 supports (every field).
- R148 <- R146 (PIM), round 680 structure (J_p unicyclic), Q(W) = 1; partial C676.
- R147 <- R146; explains why R136 needs unbounded deficiency d - target.
- R146 <- (self-contained); answers C682 negatively for hardness: the full-factor route (C676) gives only polynomial cases.
- R145 <- R143 (base case), R144 (generalised); R136 + C665 (lemma L*) => order-3 subrank NP-hard.
- R144 <- R143 (base case); C642 on supports with non-adjacent centres <=> C663 (claw-deletion lemma).
- R175 <- R154; circuit propagation (ratio transfer + rank-one neighbour); proves the round 774 radius-1 obstruction by hand; pattern rule r775_rule.py.
- R176 <- R175, R154; chained ratio transfer and single-class rank-one rule for all diagonal lists (r776_rule.py).
- R177 <- R176, R175; dependence propagation on dump r777_dump_4_171_1 (D_1, D_2 forced dependent); exposes F098 (missing independence in exact checks).
- R178 <- R176, R177; partial ratio transfer (remainder on the transfer row) and block rank-one collapse; decides both timeout dumps of one d = 4 support.
- R179 <- R154; binomial lattice rule (two-monomial entries as torus relations); decides r773_dump_0 and r778_dump_4_181_1.
- R180 <- R176, R175; merged-term rank-one collapse; hand proof for r783_dump_4_191_1.
- R181 <- R154; linear substitution propagator; subsumes the hand proofs R175, R178, R179, R180 on the recorded dumps.
- R182 <- R181; reduced exact check; decides r785_dump_4_191_1 (with independence) and r785_dump_4_181_1.
- R183 <- R181, R182; factor-and-split propagator; decides the |K| = 3 timeout dumps of round 788.
- R184 <- F096 setting; anchor symmetry: test each circuit once (q = min C).
- R185 <- R184, R179, R181; anchor pair constraints for full circuits.
- R186 <- linear algebra; uniform codimension-one form: offdiag(M_g) = u_g X and det[diag(M_g); u] != 0.
- R187 <- R186; full-circuit case as affinely independent points on a determinantal surface.
- R188 <- R186; exact finite-field C642 checks at d = 4 by linear solving in (c, X).
- R189 <- R186, R188; the hard d = 4 support is the polarized Segre map S((a,b),(d,c)) = a c^T + d b^T; compact Q >= 3 criterion.
- R190 <- R189, R186; Q(polarized Segre tensor) = 2 over every field (split-determinant argument); C642 for the hard d = 4 support over every field.
- R191 <- R186; Q(<2,2,2>) = 2 over every field.
- R192 <- R190, R191, R135, R172; C642 at d = 4 on the two-cell-group class over every field (exhaustive classification: 2 types).
- R193 <- R186, R172; single-anchor codimension-one case is deletable.
- R194 <- R186; rank <= 2 of the restricted single-value slices.
- R195 <- R194; full-support diagonal differences of rank-two slices.
- R196 <- R186, R188; exact F_2 decision for d = 5 sampled types 1-4.
- R197 <- R192, R196; exhaustive d = 5 classification: 10 types.
- R198 <- (none); rigidity of q-term slice decompositions of <q>.
- R199 <- R198, R172; splitting of cover-tight restrictions into full leg parts.
- R200 <- R199 (without its Lemma F remark); one-clause R136 gadget has Q = 6 over every field.
- R201 <- R136 (+ hypothesis H_F); conditional NP-hardness of order-3 subrank.
- R202 <- R198, R199; cross-block vanishing of part images.
- R203 <- R198, R199; carriers with distinct indices.
- R204 <- R158, R166, R168, R154; Lemma A1' (closes gap A1 of the Lemma F proof).
- R205 <- R204, R158, R164, R165, R166, R168, R171; walk lemma and j-cell protection (Section 5 of Lemma F).
- R206 <- R205, R164, R165, R166, R168; item G4 of Lemma F; completes the self-audit of the Lemma F proof.
- R207 <- R186, R172; merged diagonal form, reduction of K1 (|supp u| <= 2) to Lemma F for one four-cell group.
- R208 <- R150, R186, R207; fixed (B, C) never suffice when X != 0; merged-group pattern rules (Z4), (D4), (O4).
- R209 <- R172, R204-R206, R136; conditional: Lemma K implies C642 and NP-hardness of order-3 subrank.
- R210 <- R119; W[1]-hardness and ETH bound for subrank of sparse unbounded-order tensors.
- R211 <- R191, Dieudonne (singular subspaces); Q(<n,n,n>) <= n^2 - n, Q(<3,3,3>) <= 6.
- R212 <- R211 (+ explicit induced matching); Q(<3,3,3>) = 6.
- Round 873: R172 (Lemma F) note: written gap G873 (consistency lemma for several rank-2 groups) found by the independent review; R209/thm:condK now conditional on Lemma F and Lemma K.
- R213 <- SAT computation (experiments/s22/r873_im_nnn.py); compared with KMZ upper bound.
- R214 <- Appendix B lemmas (onepath, nocross, cross, killer, G4, jcell, cycles, G1), R172.
- R215 <- R211 setup, Dieudonne equality case, Cauchy-Binet, SL_{n-1} invariance.
- R216 <- rules (O), (D), (S), propagation lemma; used by B-nocross, B-cross, B-killsib.
- R217 <- R216, B-prop, B-seg, B-struct, B-share, B-killer, B-killsib, B-cons, B-G4, B-walk, B-cycles.
- R218 <- R136 (Appendix A construction, recoloured), Lemma F (R172), Theorem condK; used to restrict C698 to acyclic supports.
- R219 <- R119 (border part), R120, R125.
- R219: duplicate of R121(a).
- R220 <- (none; linear algebra); used by R138 (upper bound).
- R221 <- R136 (Appendix A lemmas A0-A2).
- R222 <- R221, R201, C947 (U, B, C).
- R223 <- R220 (upper bound), R138 (g(W) = 2 over F2); generalises R113.
- R224 <- Q(W) = 1 (standard), F045 (sharpness); settles C952.
- R225 <- R220, R224.
- R226 <- (none; char-2 Cauchy-Binet for Cayley's first hyperdeterminant); contains R224.
- R227 <- R226 (and its order-d version), R100 construction.
- R228 <- R225, R220, Gallai's lemma.
- R229 <- R226 (method), [Sub] Theorem det (characteristic 0 case).
- R230 <- R229 (bound), classical complete-mapping facts.
- R231 <- classical real 2 x 2 x 2 orbit classification (de Silva-Lim), Cayley hyperdeterminant as pencil discriminant; independent of R1-R230.
- R232 <- witness formulation (R231 proof, part (a)/(c) generalised), Grigoriev-Pasechnik 2005, Basu-Pollack-Roy sign-condition reduction.
- R233 <- R232, coordinate-projection lemma (any field).
- R234 <- witness formulation (R233), eps-biased distributions; supersedes R141 and the finite-field part of prop:fixedk (since round 990: Lemma lem:proj and Theorem thm:fptR); context R210.
- R235 <- witness formulation (R233), Schwartz-Zippel, Gabizon-Raz explicit families, Renegar; supersedes R232, R233 (XP); parallels R234.
- R236 <- code argument (classical slice-code lemma), uniqueness of the binary [8,4,4] code, exhaustive check experiments/s27/r1078_tight.py; independent of R1-R235.
- R237 <- C991 criterion (square hyperdeterminant gives two rational roots of the slice pencil; R231 review, part P1, any field of characteristic != 2); independent of R1-R236 otherwise.
- R238 <- R237, C991 2x2x2 criterion (R231 review P1), compression spaces of rank-<= 1 matrices (classical).
- R239 <- restriction criterion (x_i y_j with functionals, elementary), Lagrange interpolation (classical), norm-form lemma of round 1089 for the product-algebra examples; independent of R1-R238.
- R240 <- R239 (i) (field case of the upper bound), restriction criterion of Section 5 (elementary); lower bound by direct sum and R239 (ii).
- R241 <- Kane-Williams (STOC 2016, external, statement from abstract), closure of LTF o LTF under projections (elementary), Lemma 1 gadget (proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md); independent of R1-R240.
- R242 <- R241 (Lemma 1 gadget and Kane-Williams transfer), signed-lift padding (proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Section 5).
- R243 <- Forster (sign-rank of Hadamard matrices, external), Lemma 4 (elementary), Lemma 3 IP-to-Clique projection, R242 padding for the regular version.
- R244 <- Lemma 5 gadget (unconditional), hypothesis H_KW (Kane-Williams restriction lemma for unbalanced blocks, unverified), KW random-function lemma (external), projection closure (R241).
- R245 <- Erdos-Littlewood-Offord inequality (classical), counting of threshold functions (classical), R244 (i) projection (Lemma 5); replaces the H_KW hypothesis of R244 (ii).
- R246 <- R245 (counting step, projection), Lemma A' (Erdos-Littlewood-Offord, support refinement).
- R247 <- R245, R246, R242 padding (with triangles in Z, Z'), Lemma 5.
- R248 <- R245 (counting, projection), Lemma A'' (Erdos-Littlewood-Offord, support refinement, literal merging), R247 padding for the regular version.
- R249 <- R245, R248 (Lemmas A, A'', B, projection), Hoeffding inequality, discriminator lemma (Hajnal-Maass-Pudlak-Szegedy-Turan 1993, external).
- R250 <- R245 (Lemma A, projection), depth-three extension of Lemma B (halfspace dichotomy counting), uniformity of the restricted truth table.
- R251 <- R245 (Lemma A), R250 (depth-three counting), union bound over middle-gate inputs.
- R252 <- walk gadget (parity projection), Minsky-Papert (threshold degree of parity, classical), Klivans-Servedio (DNF threshold degree, external).
- R253 <- R244 Lemma 5 (edge-storage projection), shrinkage of De Morgan formulas (Hastad 1998, Tal 2014; external), counting of formulas.
- R254 <- R244 Lemma 5, trivial shrinkage of B2 formulas, counting of B2 formulas.
- R255 <- pequalnp L115544/L115547 (halving reduction, Lean, external; re-proved in proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md), Alon-Boppana monotone lower bound for CLIQUE (classical), Fischer (negation upper bound, for context only).
- R256 <- Lemma D (first-NOT dichotomy for block hosts, proved in proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 6; same case analysis as R255, not using R255 as a premise), Alon-Boppana monotone lower bound (classical), random deletion (probabilistic method).
- R257 <- Lemma D' (Lemma D of R256 with the weaker clique condition; proved in proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 7), Alon-Boppana (classical), first-moment method and Markov (probabilistic method).
- R258 <- Lemma D0 (proved in proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 8), Cavalar-Kumar-Rossman monotone circuit lower bound (external), counting bound r 2^r for monotone functions (classical).
- R259 <- Lemma D0 depth/formula form (proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 9), Raz-Wigderson monotone depth of perfect matching (classical).
- R260 <- R259 (Lemma D0 depth/formula form), Goos-Pitassi monotone depth bound, Pitassi-Robere monotone formula bound, CCC 2025 monotone formula bound for a P function (all external), counting (classical).
- R261 <- Karp's SAT-to-CLIQUE reduction (classical), Turan's theorem (classical), Lemma CS (proofs/SLICE_FUNCTIONS_CLAUDE.md Section 3), Lemma LW1 (Section 5, for the monotone remark).
- R262 <- Lemma SAND and Theorem BAND (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 11, 12), Berkowitz pseudo-complements (classical), Lemma ASM with Fischer's inverter (Fischer 1975, Beals-Nishino-Tanaka; external), Kardes Thm 5.2 (external, constant-width case).
- R263 <- R258, Lemma ASM (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 11), Tardos monotone lower bound (external, classical). Central-strip form: Lemma PAD (Section 15).
- R264 <- Markov-type alternation counting (classical), Lemma ASM (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 11), Fischer's inverter (external).
- R265 <- R264 (a), Lemma PAD (Section 15), Fischer's construction (external), de Rezende-Vinyals monotone lower bound (external, CCC 2025).
- R266 <- Lemma BR (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 20), Turan's theorem (classical), Cavalar-Kumar-Rossman clique lower bound (external), R264 (for the symmetric-NOT corollary).
- R267 <- ChatGPT round 24 simultaneous-sprinkling theorem (premise by user instruction), McDiarmid's inequality (classical), Lemmas CW1 and UNB (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 22, 23).
- R268 <- Lemma KC and Lemma ALPHA (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 29, 31), sprinkling and density-shift steps of R267 / ChatGPT round 24 (premise), Chernoff and McDiarmid inequalities (classical).
- R269 <- R267, R268 and Section 33 corollary, Lemma COMP (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 30-34), ChatGPT round-24 certificate argument (premise).
- R270 <- Lemma KC first-order regime (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 31), colouring count of complete multipartite blocks (elementary); bears on R268 / R269 (constants), Lemma COMP (*), C1179.
- R271 <- definition of C_P (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 40), R270 (for the two-sided statement); bears on Lemma COMP (*), C1179.
- R272 <- definition of C_P (Section 40), Lemma ID, Gibbs-measure local marginal bound (elementary; cf. arXiv:2408.04727); corrects the scope of R270 consequence (2).
- R273 <- Lemma ID, auditor Lemma SPARSE' (audit run 70; R272 as repaired), Lemma GATE (Section 39); Theorem CT60 <- R268, R272/SPARSE', R273, Lemma COMP, Section 38 reduction, C1179 (assumption), ChatGPT reduction to milestone B (premise).
- R274 <- Harris inequality (classical), Lemma ID, SPARSE' (audit run 70), R273 for the Delta-large case; plan: spread lemma (Alweiss-Lovett-Wu-Zhang; Rao; Frankston-Kahn-Narayanan-Park) for the recursive decomposition.
- R275 <- construction CW with the giant-part partition (Sections 22-24), Chernoff bounds, Lemma ID; refutes (*) / C1179 for that witness; makes Theorem CT60 vacuous.
- R276 <- R275 (mechanism), Cauchy-Schwarz, LP duality (von Neumann minimax), first-moment count of transversal cliques; candidate witness SPW for C1186.
- R277 <- R276 (witness SPW), label-transfer argument (elementary); bears on C1186.
- R278 <- R276 (witness SPW), Lemma COMP with Russo weights (Section 30), label transfer as in R277; contrasts R270.
- R279 <- R277 (DOM), R278 (UNI, label transfer), weighted colouring measure local bound (as in SPARSE').
- R280 <- Lemma SP (Section 24) with two density levels, Beta integral; Claim GR analogue numerical; R277 / R279 for the gated-pair remark.
- R281 <- R269 (Theorem MS, Lemma CL), Lemma SUB with two rates, R278, R280 (primitives on SPW).
- R282 <- R274 (JH, constant kappa per audit run 71), R278 (UNI) term by term; witness SPW (R276).
- R283 <- R278 (UNI), Russo's formula for counts, density integration over p; supersedes the omega factor of R282 for the B-target; C1196.
- R284 <- R283 (LAM), Russo's formula for event counts, SF' (audit run 71) for sunflower groups; C1196.
- R285 <- R274 (JH, audit-71 constant), R283, R284; spread lemma literature (ALWZ, Rao, FKNP) for the open inputs; C1196.
- R286 <- R283, R284, R285 (structure), R278 (UNI) per level, Russo for pivotal counts.
- R287 <- R283 (LAM structure), Russo, orbital homomorphism counts of the host; witness VTW (Sections 61-70).
- R288 <- R284 (GRP), R287 (orbital rates), Russo; VTW.
- R289 <- R274 (JH, audit-71 constant), R287 (orbital pattern constants), R288; Harris inequality.
- R290 <- R289 (JHV), Harris inequality, exchangeable labels; improves R289; uses SF (R273/SF') for sunflower groups.
- R291 <- R288 (VGRP), R290 (LW), SF' (R273 as revised by audit); replaces the JHV route for sunflower groups.
- R292 <- R288 (VGRP), R291 (SFV), R287; Riordan-Warnke (Janson for up-sets).
- R293 <- R288 (VGRP), Janson inequality (principal up-sets); replaces the direct use of R292 (F169).
- R294 <- first moment; combined with auditor Proposition TT (F170) and F171 closes item 64.
- R295 <- Markov alternation theorem, Blais-Canonne-Oliveira-Servedio-Tan structure theorem, hypothesis (S) (Amano-Maruoka reduction); C1225 -> milestone B via R295.
- R296 <- Russo-Margulis, density mixture; C1225 (size n^O(1)) <- R296 with C_n <= Delta n (log n)^(o(1))/k^2.
- R297 <- R296 (HYB), Russo-Margulis; reduces C1225 for constant-width DNFs to the multiplicity bound M (planted-clique form of the lambda-reduction problem, R288/R293).
- R298 <- auditor Lemma EW (generalised); C1229 + R295 + hypothesis (S) -> milestone B; R296/R297 not applicable (non-ordered).
- R299 <- Russo-Margulis (pair-dependent probabilities), R298 (density matching); reduces C1229 to averaged mixed-derivative bounds plus a third-order remainder.
- R300 <- monotonicity of q -> E m(G(n,q)), sprinkling coupling; C1229 <- (SPR) via R300; (SPR) is the planted-clique form of the ChatGPT round-25 sprinkling lemma.
- R301 <- Harris inequality, R300 (RDOM, delta = 0), R297 (missing sets); witness changed to binomial vertex planting.
- R302 <- R301 generalised; F173 limits its union-bound form.
- R303 <- Russo (vertex and pair variables), R301/R302 (binomial planting, matched sprinkling), R299 (cherry term); avoids F173.
- R304 <- R303 (VB, corrected); reduces (SPR) to the absolute cherry bound J_abs and the single-pair measure change MC'.
- R305 <- R303, R304, R300 (budget); F174 refutes the absolute / budget-free cherry conditions.
- R306 <- binomial planting (R301), Russo; complements r1241 (star-local computation).
- R307 <- R306 (STAR), C1243 (conjecture).
- R308 <- p-biased Fourier expansion; C1243'' <=> signed level-2 inequality; F177 (Talagrand level-2 + Cauchy-Schwarz insufficient).
- R309 <- R308 + LV1 (q-biased level-1 inequality) + Russo-Margulis; gives C1243'' for phi' <= 1 (and up to sqrt(1 + log M)), feeding R307 (D2S).
- R310 <- R306 (a) + R309 + LV1 (Lemma WR, Theorem SST); replaces C1243'' in R307: single-star (SPR) given LV1. Remaining for (SPR): MC' (R304), hypothesis (S).
- R311 <- R308 + R309 + LV1 + LV2 (vertex-moment expansion; order a^3 = cherries + triangles). (SPR) for all monotone g <- R311 + C1249; bypasses MC' (R304).
- R312 <- R311 + LVk; (SPR) for all monotone g <- R311 + R312 + tail of C1249 (v > c log n / log log n).
- F178: (SPR) = low layers (R311, R312, all monotone g) + high layers (circuit-size dependent; open, average-case monotone clique lower bound at k = Theta(log n)).
- R313 <- Mobius / inclusion-exclusion; F179; (SPR) <=> R311 + R312 + C1252.
- R314 <- R301 (SDNF setting) + union bound over exact missing sets; first positive case of C1252 (clique-indicator DNFs of polynomial size).
- R315 <- robust sunflowers; F180 (approximation method fails at constant density, scale 1/N); item 67 closed, item 68 (C1252) opened.
- R316 <- R314 method extended to arbitrary monomials; C1252 holds for depth-2 DNFs (high part, missing-set grouping).
- R317 <- branching count of minimal repairs; with R316: C1252 high part for depth-2 circuits and OR-of-CNF depth-3 circuits.
- R318 <- branching with term weights; C1252 at depth 3 (AND-of-DNFs) <- R318 + C1257.
- F181: C1257 false; C1252 at depth 3 (AND-of-DNFs) <- C1258 (expected weight of minimal repairs).
- R319 <- independence over disjoint E(w, U); C1252 at depth 3 (AND-of-DNFs) <- C1259.
- R320 <- Markov + Cauchy-Schwarz; C1258 <=> C1259 up to poly factors; corrects R319 (iii).
- R321 <- Mobius of up-sets + Cauchy-Schwarz; (SPR) two-sided marginal <= R311 + R312 + R321 + C1261.
- R322 <- R319 extended to multi-vertex anchored sets; C1261 for DNFs <- R322 + pendant-completion bookkeeping.
- R323 <- Harris on W' given (K, omega); C1261 (DNFs) <- R323 + C1263.
- R324 <- binomial tail; R325 (CT68) <- U-expansion + PL1/WR + R311 + R312 + R321/ULR' + (H1) + (H2); milestone B <- R325 + (S) + R295.
- F182: R323 too lossy; R326 (exact forcing of outside parts) ; (H2) for DNFs <- R326 + C1265.
- R327 <- edge-disjointness; (H2) for linear DNFs <- R327 + C1266.
- R328 <- R327 + spanning-tree counting; (H2) for linear bounded-support DNFs (any size).
- R329 <- R326 + R328 + Janson; (H2) for bounded-support bounded-pair-degree DNFs; general bounded-support DNFs <- R329 + C1268.
- F183: heavy/light pair split insufficient; (H2) for polynomial-size bounded-support DNFs <- R329 + C1269.
- R330 <- case split on a kernel pair + R329; (H2) for bounded-support DNFs <- R329 + R330 + C1270.
- R331 <- conditioning on the heavy pattern + Janson + Harris + BK-type step + spanning trees; (H2) for bounded-support DNFs <- R329 + R331 (constant threshold d).
- Audit run 82: R328/R329 deduction repaired (split at n^(1/8)); C1265 false; R331 restricted (single heavy pair, minimal-repair event); F184.
- R332 <- minimality case analysis + R329 + R331; (H2) for bounded-support DNFs with rich heavy residuals; open C1272 (moderate-degree heavy pairs).
- R333 <- witness clusters; completes R331; (H2) for bounded-support DNFs with rich heavy residuals <- R329 + R331 + R332 + R333.
- R334 <- minimal-repair comparison; (H2) for poly-size DNFs <- R329-R333 at support O(log n) (C1274); item 69 closed, item 70 opened.
- R335 <- R328/R329/R333 techniques + j_0 union bound + Janson; (H2) for poly-size DNFs of pair-degree n^(o(1)) <- R334 + R335.
- R336 <- R335 with split at n^(1/2); (H2) for DNFs <- R334 + R336 + C1276.
- F185: heavy configurations inside K not rare; (H2) for DNFs <- R334 + R336 + R331/R333 + C1277.
- F186: C1277 false (minimality); (H2) for DNFs <- R334 + R336 + R331/R333 + R330 recursion (C1278).
- R337 (Lemma SLS) <- topological order of negations + lexicographic case analysis; hypothesis (S) of R295 <- R337; milestone B <- (SPR) <- C1229 (R300) <- R295 + R337.
- R338 (Lemma ENC-m) <- auditor Lemma ENC / Fact 1 (audit run 83) applied to the minterm DNF; (H2) for functions with minterms of n^(o(1)) pairs <- R338 + C1279 (large-repair event). C1278 superseded by auditor Corollary ENC' + R334.
- F187: (H2) of CT68 false (edge-count threshold); C1279 false. R339 (Lemma FM) <- auditor ULR' first inequality; (SPR) <- (H1) + (H2') [(**) for all poly-size monotone circuits]; (H2') for DNFs <- ENC/ENC' + R334; (H2') for short-minterm functions <- R338 + C1280.
- R341 (CT68') <- Section 124 + auditor ULR' first inequality; milestone B <- (H1) + (H2') + R295 + R337. R340 (RMI) <- pivotal shift + Russo; (H2') single repairs within polylog of the allowance <- R340 + mixture.
- F188: (H2') false at kappa = Theta(log n) (max-degree threshold); C1281 false. Milestone B <- (H1) + C1282 (signed tail) + R295 + R337; (H2') remains sufficient for DNFs and localized circuits.
- Item 70 closed (round 1284). C1282 for degree-threshold functions <- C1283 (Moebius support of degree-type functions); evidence r1284.
- R342 (Lemma CSV) <- Moebius product structure + threshold Moebius transform; C1282 for max degree <- R342 + C1284 (several critical vertices).
- R343 (Lemma GEO) <- binomial theorem + R342; C1282 for degree thresholds <- R343 + C1284 (refined).
- R344 (Lemma GEO-Phi) <- binomial expansion of lambda^Phi; C1282 for subgraph-count thresholds <- R344 + local CLT (Gilmer-Kopparty, Berkowitz); C1282 in general <- R344 + C1285 (structural reduction).
- R345 (Lemma COMP) <- R344 + multilinear expansion; C1282 for bounded combinations of smooth thresholds <- R345 + joint local CLT; C1282 for poly-size circuits <- C1286.
- Round 1289: no counterexample to C1282 (count of high degrees cancels); C1287 (last-crossing principle) <- R342-R345; possible counterexamples need arithmetic last crossings.
- R346 (Lemma LAT) <- roots-of-unity filter on R343 (a); C1287 <- C1288 (local smoothness of last crossings) + R342-R346.
- F189: kappa = O(1) planting set aside. Round 1291: approximate lattice cancels via R345.
- R347 (Lemma ACT) <- R345 + constancy of inactive gates; C1282 for circuits with O(1) expected active gates <- R347 + C1288; general case <- C1286 (restricted).
- R348 (Lemma ONE) <- R344; C1289 <- R348 (d = 1) + computation; C1282 for poly-size circuits <- R347 + C1289 + C1288 + bound on the rank of active statistics.
- R349 (Lemma DIFF) <- Newton forward differences + R343 (a); item 71 closed. C1282 for count-threshold circuits <- R347 + R348 + R349 + C1290; general gates <- C1285.
- C1282 for general circuits <- C1291 (dichotomy) + ENC / R338 (local half) + R342-R349 + C1290 (global half).
- R350 (Lemma SPLIT) <- monotonicity + ULR (b) bound; C1291 <- R350 + splitting existence + ENC-type bound for R + R349 under conditioning.
- R351 (Lemma LOCPAT) <- monotonicity + truncated Moebius bound; generalizes R350; C1291 <- R351 + decomposition existence + local repair union + C1290.
- R352 (Lemma REM) <- R340 + R351; C1291 <- C1292 (influence cut) + R351 + R352 + C1290.
- Round 1299: computation only (influence cut on random circuits, n = 9); C1292 unchanged.
- R353 (Lemma DISJ) <- independence of disjoint supports; F190: C1292 false; C1291 <- C1293 (cut at count-threshold gates) + R351 + R352 + C1290.
- R354 (Lemma DIFF-Phi, Lemma SUB) <- Newton differences + binomial local limit; C1290 for subset-count gates <- R354.
- R355 (Proposition EDGE) <- R354 + C1294 (LLT') + Russo; C1282 for edge-count thresholds <- R355. R347 aligned with audit 86 (ACT').
- R356 (Lemma BIN-DIFF) <- mean value theorem for finite differences + polygamma bounds; R355 (EDGE) <- R354 + R356 (C1294 discharged); (SPR) for edge-count thresholds <- CT68' (R341) + (H1) + R355.
- R357 (Proposition DEG-EDGE) <- R349 + R354 + R355 + R356 + large-|K| reduction; item 72 closed. C1282 for count-threshold outputs with binomial laws <- R357; general circuits <- C1293 + C1290 for non-binomial laws.
- R358 (Lemma CHF) <- Fourier inversion; F191; C1282 for subgraph-count thresholds <- R354 + R358 + C1295 + conditioning on pairs touching K.
- Round 1306: computation only (triangle-count characteristic function); C1295 unchanged.
- R359 (Lemma MESO) <- truncated Moebius bound + Taylor + window kernel; C1282 for subgraph-count thresholds <- R359 + C1296 (replaces R354 + R358 + C1295 route).
- R360 (Lemma DEC1) <- Cauchy-Schwarz decoupling; C1296 (ii) for triangles <- R360 (middle range) + C1297 (near 0, near pi).
- R361 (Lemma PAR) <- GF(2) Gauss sums + alternating rank counts; C1296 (ii) for triangles <- R360 + R361 + C1297 (two windows of width n^(-1+delta)).
- Round 1310: G2 non-cancelling at n = 60 (computation); C1282 for general circuits <- C1298 outcome + C1293.
- Round 1311: C1298 resolved as composition loss (v_0 = 7 cancels); C1282 for general circuits <- C1299 (bounded number of simultaneously active independent statistics) + C1293.
- Round 1312: G4 computation; C1299 refined (probability-weighted accounting); C1282 for general circuits <- C1299 (refined) + C1293 + single-threshold results (R357, R359-R361).
- R362 (Lemma BAL) <- Moebius product structure + R349 + R356; C1299 for degree-type ANDs <- R362. R360 corrected by auditor DEC1'/DEC1'' (audit 88); C1297 (b) closed.
- R363 (Lemma CUM) <- Feray-Meliot-Nikeghbali cumulant bound; C1296 (ii) for triangles <- R363 + auditor DEC1'' + C1300; item 73 closed.
- R364 (TAU) <- R295 + R337 + R341; R365 (MDIFF) <- Newton in each coordinate; R366 (CTC) <- R347 + R351 + R352 + R365 + R364 + C1301 ((J), (A)). Milestone B' via planted cliques <- (H1) + C1282 + R295 + R337 (+ R364).
- Round 1316: C1293 core <- C1302 (fine-precision quasi-sunflower approximation; Rossman 2014 at constant precision). C1282 at B' scale <- R366 + C1301 + C1302.
- Round 1317: C1302 <- robust-sunflower approximation (per-gate error N^(-c-1), affordable) + C1303 (quasi-polynomial ENC') + R366 for global parts.
- R367 (Lemma QENC) <- auditor ENC' + choice of j_0; C1302 <- C1304 (fine-precision approximation with bounded term count) + R367 + R366.
- F192: vertex-based encoding does not widen QENC at s = Theta(log n); C1304 needs log L <= (log n)^(5/4 - eps).
- F193: classical approximators fail at constant density; C1302 <- C1305 (count-threshold approximation) + R366 + R367.
- F194: (A) of R366 fails for majority-of-subset-majorities; C1302 <- C1306 (mean-field form) + R365 + R359 + R367.
- Round 1322: computation supports C1306 (many gates); intermediate regime open.
- Round 1323 synthesis: milestone B' <= (H1) + C1282 + R295 + R337 (+ R364); C1282 <= R366 + R367 + R357 + R359-R363 (+ C1300, C1301) + C1306 (main difficulty).
- Round 1324: consistency check (simple monotone tests at polylog/N); item 74 closed.

- Round 1325: R368 (consistency check of C1306, spectral-type tests); no new edge into the main chain.

- Round 1326: R365 + R356 -> R369 (AND2) -> base case of C1306.

- Round 1327: R369 + R370 -> two-level step of C1306; C1306 <= C1307 (no multiplicative loss over depth).

- Round 1328: R370 + R357 + R364 -> R371 (FLIP); milestone B' <= (H1) + C1308 + R295 + R337 + R364 + R371 (replaces C1282 <= ... + C1306 at the B' scale).

- Round 1329: R372 shows C1308 <=> (SPR) up to polylog; the edge C1308 -> milestone B' is circular (F195). Main chain reverts to milestone B' <= (H1) + C1282 + R295 + R337 + R364, with C1282 <= ... + C1306 (+ C1307).

- Round 1330: R370 -> R373 (NEWTON); C1282 (fixed |K|) <=> C1309; C1306 -> C1309; C1307 subsumed by C1309.

- Round 1331: R373 + Janson -> R374 (consistency of C1309 for subgraph circuits).

- Round 1332: R373 -> R375 (INC); C1310 + (H1)-type constant-clique bound -> C1309; monotonicity route F196 (circular via R372).

- Round 1333 (item 75 synthesis): milestone B' <= (H1) + C1282 + R295 + R337 + R364; C1282 (fixed |K|) <=> C1309 [R373]; C1309 <= C1310 + constant-clique bound [R375]; C1306/C1307 -> C1310 (one mechanism); circular routes F195, F196; evidence R368, R374, R376.

- Round 1334: R370 -> R377 (NEWTON', replaces the symmetric clause of R373); C1282 <=> C1309 (averaged profile) via R377; item 75 closed, item 76 targets C1310.

- Round 1335: R375 + R377 -> R378 (STAR); C1310 <=> smoothness of rho_m along the clique path; width-theorem route F197.

- Round 1336: R370 + R377 -> R379 (VJUNTA, low-influence local case of C1310); junta-approximation route F198.

- Round 1337: R379 + Poisson model -> R380 (consistency of C1310 for OR-type circuits).

- Round 1338: R379 + Poisson model -> R381; C1311 (dichotomy) -> C1310 (proposed mechanism).

- Round 1339: Efron-Stein + R378 -> R382 (PROJ); R382 + local limit law -> spread side of C1311 for thresholds of counts.

- Round 1340: R377 + p-biased Fourier -> R383 (VSPEC, Corollary CS); C1282 (averaged) <=> C1312 (high-span spectrum at spans >= omega(n,p)); C1306, C1307, C1309-C1311 subsumed (low spans unconditional by Corollary CS); F199.

- Round 1341: R295 + R383 -> R384 (route regime above omega); milestone B' <= (H1) + C1312 + R295 + R337 + R364 + R383.

- Round 1342: R311 + R312 + R383 -> R385 (LAYERS); milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385; C1313 <=> C1312 at k in [t, (1+eps) t].

- Round 1343: R313 + R314 + R385 -> R386; C1313 <=> C1252 (B' scale, fixed k) given R385. Item 76 synthesis: milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385.

- Round 1344: item 76 closed; chain milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385; item 77 targets C1313 via CID (R314) extended to approximators.

- Round 1345: R370 + R377 + R383 + R385 -> R387 (WERR); C1313 <= (approximator A with errors polylog/N under both laws) + (window bound for A, e.g. CID R314); F200.

- Round 1346: R314 + R385 -> R388 (CIDW, conditional on the Section 113 regrouping); C1314 + R387 + R388 + R383 -> C1313; F201.

- Round 1347: R370 + R377 -> R389 (PROD); C1314 <= ... + C1315 (cross term) + CIDW on edge-count slices.

- Round 1348: R356 + R388 + R389 -> R390 (CROSS); C1315 <= R390 + (LL) + (SM) + slice/link version of CIDW.

- Round 1349: R314 + R388 -> R392 (CIDW'); R389 + R390 + R391 + R392 + R356 -> C1315 for edge-count G and DNF D (first composition layer of C1314).

- Round 1350: R383 -> R393 (MU); F202 refutes the single-set form of R388; R388, R392 and C1315 (DNF part) now depend on C1316 (CIDU).

- Round 1351: R393 -> R394 (CIDU-P); C1316 <= R394 + correlation inequality for overlapping terms; R388 and R392 restored in the Poisson model for polynomially many terms.

- Round 1352: R393 + R394 -> R395 (CIDU-S); C1316 for sunflower DNFs (unions of sunflowers: sketch).

- Round 1353 (item 77 synthesis): C1313 <= C1314 + R387 + {R393-R395 (D-parts), R382/R383 (G-parts), R389-R392 (one layer)}; R396 obstructs C1314 via classical plucking.

- Round 1354: item 77 closed; chain milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385, C1313 <= C1314 + R387 + window bounds; item 78 reconsiders the planted distribution (R295 requirements).

- Round 1355: R295 + R337 -> R397 (PREC); C1317 + R397 -> superpolynomial lower bound for k-CLIQUE with C log log n negations (C > 1/6), a re-targeted milestone below B'.

- Round 1356: R397 = Rossman's negation lemma in TV/slice form (R398); C1317 sits between Amano-Maruoka and Rossman 2015 on the trade-off.

- Round 1357: R397 + (approximation-method bound with delta(k) <= (log n)^(-C), eps_gate = n^(-omega(1))) -> C1317 (R399).

- Round 1358: R295 + R337 + domination -> R400 (PREC1); C1317 <= R400 + one-sided approximation bound with delta(k) <= (log n)^(-C) for Y = G(n,p) + K_k; F203.

- Round 1359: R401 (computation) and F204; C1317 <= R400 + (trimming-based bound on approximator advantage at threshold density, growing k).

- Round 1360: Harris + R401 -> R402 (HARRIS); C1317 <= R400 + R402 + (correlation control for approximator terms) + per-gate errors with l >> sqrt(k); sanity check flags the correlation step as the obstruction.

- Round 1361: R402 + core conditioning -> R403 (HARRIS-S); dominated laws: precision floor k^2/n (edge count) -> negations <= log2 n - 2 log2 k; F205 (plucking at threshold density); C1317 needs quasi-sunflower error analysis with explicit k-dependence.

- Round 1362: R400 + edge-count floor -> R404 (COMP); slice route = {one-sided regime: C1317, ceiling ~ log2 n} or {two-sided regime: C1313/C1314, ceiling ~ log2 N}; F206.
- Round 1363: R404 + first-order p-biased expansion -> R405 (SIGN); R405 refines F206 and motivates C1318 (hybrid negative side, ceiling ~ 1.5 log2 n, conditional); item 78 synthesis in Section 224.
- Round 1364: R397 + R295 -> R406 TWODIR (both directions); R403 + R405 + min-degree -> R406 FLOOR; F207 refutes R404 matched clause; C1318 premise false; new C1319 (degree-corrected planting); item 78 CLOSED (Section 225), item 79 opened.
- Round 1365: R377 + R385 + R406 -> R407 (MDW): min-degree floor is low-layer; C1313 safe for it; F207 affects only PREC (negation counts), not the B' chain. Thread C of item 79 closed.
- Round 1366: R406 + C1319 -> R408 (DC1): degree-corrected planting lowers the floor by about 10x; residual second-order (dispersion, triangles); C1319 continues (moment-matching depth).
- Round 1367: R408 -> R409 (MOM, calibration); F208 (codegree-tilted triangle correction compresses degree profiles); C1319 refined to C1319' (star-law matching); Thread B pauses, Thread A next.
- Round 1368: R400 + R402/R403 + ALWZ robust sunflowers -> R410 (QSF-ACC, OBST); F209: edge-coordinate robust sunflowers with union bounds fail at threshold density; C1317 now routed through vertex-level (clique-)sunflowers.
- Round 1369: R410 + disjoint families -> R411 (OBST-V, HARRIS-AND); F210; C1317 reduced to C1320 (vertex-spread robust clique-sunflower with exponent constant c < 1/2, l above sqrt(k)) plus the gate-level Harris question.
- Round 1370: R411 + clique family -> R412 (CLQF); F211 refutes C1320 for k < (ln n)^3/(ln l)^2; union-bound accounting dead for all l in that range; C1317 -> C1320' (k >= (ln n)^3) or HARRIS-AND gate charging.
- Round 1371: R412 + Harris + random families -> R413 (RANDF); F212: C1320' false; one-sided per-gate accounting (union bound and Harris charging) closed at threshold density; C1317 -> C1321 (differential, advantage-charged accounting).
- Round 1372: R413 + telescoping -> R414 (DIFF): differential charges track input advantages, not error probabilities; per-gate summation still fails at superpolynomial size; C1321 -> C1321' (influence-weighted global budget).
- Round 1373: R414 -> R415 (TL): along an OR remainder the differential charges are context-weighted and tight; item 79 synthesis (Section 234): one-sided approximation at threshold density closed, C1321' and C1319' open.
- Round 1374: R415 + order averaging -> R416 (SHAP); C1321' restated in Shapley form; item 79 CLOSED (Section 235), item 80 ACTIVE 1375-1384 on C1321'.
- Round 1375: R416 -> R417 (SHF closed forms, sign criterion); F213 (credit stealing: Shapley charges not automatically nonnegative); C1321' target clarified: context-weighted input advantage sum_g a_g I_g.
- Round 1376: R417 + multilinear extension -> R418 (OWEN); F214: the path-influence-only bound fails for complementary remainders; C1321' budget = sum_g a_g W_g (path influence plus interaction).
- Round 1377: R418 -> R419 (RO): read-once trees show no depth blow-up of Shapley charges; C1322 (absolute Shapley sum <= C sum a_j Inf_j for read-once remainders); next obstacle: fan-out.
- Round 1378: R418 + d/dt R~(tq) -> R420 (PIS, dichotomy); F215 refutes C1322 (influence at q is the wrong weight); C1322' (relative advantages times q-weighted influence); fan-out does not inflate charges.
- Round 1379: R420 + exact clique lifts -> R421 (RA); C1322' supported with C = 2 on mixed DNFs; C1321' (first order) reduced to C1323 (polynomial q-weighted influence of remainders).
- Round 1380: F216 (independent-gate framework invalid under duplication) -> R422 (GROUP, quotient game); C1323 replaced by C1323' (distinct gate functions, true joint law).
- Round 1381: R422 + graph Monte Carlo -> R423 (CORR: no cancellation under positive correlation); R420 identity at the point g + monotone coupling -> R424 (COUP); C1323' now needs P[planted clique flips an error event] or a weighted COUP.
- Round 1382: R424 -> R425 (WCOUP: total plus substitution loss); single-gate flip probability = adv(g) about rho(l); C1323' reduced to substitution loss among many distinct gates.
- Round 1383: R425 -> R426 (SUBS): WCOUP loss grows with the number of gates while true charges do not cancel; item 80 synthesis (Section 244).
- Round 1384: R424 -> R427 (GCOUP); matched-law cancellation invisible to couplings; item 80 CLOSED (Section 245), item 81 ACTIVE 1385-1394 (bounded-overlap HARRIS extensions for approximator totals).
- Round 1385: R402 + Janson -> R428 (JH): C1324 holds for families with polylog Janson overlap; open for heavy overlap (Delta >> 1).
- Round 1386: R428 + Chebyshev -> R429 (SM size-independent bound; CF heavy-overlap data): C1324 holds for polylog local overlap degree; heavy overlap shows no growth beyond g/e.
- Round 1387: R413 (non-robustness) + R429 (SM) -> R430 (MSF): plucked sunflower unions have polylog local overlap, so C1324 holds under bounded multiplicity.
- Round 1388: R428 + non-robustness -> R431 (LOD); F218 (recursion loses exp(l)); C1324 for plucked families reduced to C1325 (polylog local overlap of non-robust families).
- Round 1389: R431 + sunflower structure of top kernels -> R432 (TRI: C1325 for triangles; top kernel level for all l); open: middle kernel sizes.
- Round 1390: R432 + degree caps -> R433 (L4: C1325 for l = 4, fixed-l bound L1^(l-2)); C1325' (linear exponent) suggested by kernel-mass search.
- Round 1391: R433 -> R434 (STARS: quadratic tight); F219 refutes C1325'; C1326 (nested stars, local overlap ln(1/beta)^(Theta(sqrt k))) threatens C1325 for growing k.
- Round 1392: R434 + conditioning on the kernel -> R435 (GATE): advantage charged per kernel level; local overlap is the wrong quantity; C1324 now routed through C1327 (kernel-chain lifts), C1326 threatens only C1325.
- Round 1393: R435 -> R436 (MK: few kernels consistent with GATE sums); item 81 synthesis (Section 254).
- Round 1394: R402 + R435 -> R437 (PIV: advantage <= weighted expected pivotal counts); item 81 CLOSED (Section 255), item 82 ACTIVE 1395-1404 (pivotal counting for C1324/C1327 and for AND-gate charges).
- Round 1395: R437 + Russo -> R438 (PAIR): pair part of C1328 proved for every clique family; remaining: pivotal sets of size >= 3.
- Round 1396: R437 + R438 + R429 -> R439 (MIX): overlap only multiplies the a >= 3 part; C1324 needs Delta/mu <= n^(1 - O(1/k)) (C1329) instead of polylog (C1325).
- Round 1397: R434 one level deeper -> R440 (NS2: ln(1/beta)^3 reached, but overlap only V^0.46); F221 (separate caps cannot prove C1329).
- Round 1398: R437 + R438 -> R441 (PIVG): gate errors charged by minimal switching sets; pair part bounded via Russo for ORs of monomials; a >= 3 part of errors open.
- Round 1399: R441 + monotone coupling -> R442 (TV): the global budget collapses to P[planted clique switches some step]; C1331 (distinct switching sets of all gate errors); the R410 discard obstruction returns for superpolynomial size.
- Round 1400: R441 + R442 -> R443 (COVER): lower bounds = covering of planted k-sets by switching sets of gate errors; per-gate capacity measured by PIVG.
- Round 1401: R443 + R432 -> R444 (CAP): per-gate capacity >= n^(-2+o(1)); F222: per-gate covering cannot give superpolynomial bounds; only C1331 (cross-gate overlap) remains in this framework.
- Round 1402: R443 + R444 -> R445 (DIST); F223 (naive C1331); C1332 (propagation-weighted covering) replaces C1331.
- Round 1403: R443 (two-sided, audit run 101) + R445 -> R446 (PROP); F224; C1332 refined to C1333 (decay must come from the approximation step).
- Round 1404: R438-R446 + audit run 101 -> R447 (CON82); F222 depends on R444 (OPEN GAP) only; item 82 CLOSED; item 83 targets C1333.
- Round 1405: R443 (two-sided) + R445 -> R448 (DROP3); C1333 refined to C1334 (decay in j = l+1-a).
- Round 1406: R448 + CAP setting -> R449 (CAPS); F225 (C1334 fails for constant-probability inputs); C1335 (dichotomy by input probability) replaces C1334; R449 gives a rigorous special case of the R444 mechanism.
- Round 1407: R443 (two-sided) + R448 + R449 -> R450 (TWO-OFF); C1336 (background-robust Razborov share) + R450 + R443 -> S >= n^(Omega(log n)) for k = ln n (conditional).
- Round 1408: R438 + R439 + R450 + Harris -> R451 (D2): C1336 for depth 2 with edge-disjoint inputs; C1337 (internal gates) + R450 + R443 -> C1336 -> S >= n^(Omega(log n)) (conditional).
- Round 1409: R451 + Harris (two levels) -> R452 (D3): C1336 for read-once formulas with prod d_i <= n^(2-eps) p; remaining: sharing (C1337 for circuits).
- Round 1410: R452 + canonical charging -> R453 (SHARE): fan-out above the leaves costs only nu; C1338 (product of witness counts, leaves read-once) + R450 + R443 -> C1336 for leaf-read-once circuits (conditional).
- Round 1411: R453 + R450 -> R454 (LEAF): leaf sharing costs nu_sh; labeling of R452/R453 corrected (double switches through one leaf are small); C1339 (correlation factor gamma of overlapping supports) remains.
- Round 1412: R454 + Harris -> R455 (GAMMA): (L') removed; ceiling small <= 2 rho* ln(1/beta) prod (nu + nu_sh) gamma/(1-m)^A; C1340 (per-level factors n^(o(1))) -> C1336 -> S >= n^(Omega(log n)) (conditional).
- Round 1413: R437 (PIV, leaf level) + R455 -> R456 (NU, INF): depth-free small-switch ceiling rho* gamma w (1 - beta); F226 (product ceiling geometric); C1341 (leaf-level pivotal expansion) replaces C1340.
- Round 1414: audit run 102 + Janson -> R457 (CON83): output step of R451-R455 corrected (ln(1/beta) + Delta_W/2); R456 unaffected; item 83 CLOSED; item 84 targets C1341.
- Round 1415: R437 + R456 + negative association -> R458 (EXP): exact leaf-level expansion; C1342 (growth ratio of N_t <= n^(2-eps) p for t <= l/2) + R450 (repaired) -> C1341.
- Round 1416: R458 -> R459 (KILL): expansion = rho*^t E[M_t] <= (rho* W)^t (1 - beta); F227 (vertex-disjoint hypothesis vacuous); C1343 (overlapping supports, certificate size W) replaces C1342.
- Round 1417: R455 + R459 -> R460 (OVL): K-correlation of overlapping leaves quantified; C1344 (split at t = k/2; small-t constant, large-t Razborov regime via R450) refines C1343.
- Round 1418: R459 + R460 -> R461 (CERT): real detection lives in t > k/2; C1345 (forced-overlap Razborov counting) refines C1344.
- Round 1419: R461 -> R462 (EXACT): small-t switches = near-clique events (exact circuits) or local false positives (erring circuits); C1346: small-t channel = approximator term (C1329), large-t channel = Razborov counting (C1345).
- Round 1420: R462 + R437 + R439 -> R463 (FP): small-t channel <= approximator advantage <= (1 + Delta/mu) mu n^(-2+o(1)); C1347: C1341 reduced to C1329 + C1345.
- Round 1421: R450 (repaired) + Erdős-Rado + R462 -> R464 (RZ): Razborov part gives n^(0.44 k); F228 (X-side and small parts not chargeable per gate); C1348 (path statement) + R464 -> S >= n^(0.44 k - o(k)) (conditional).
- Round 1422: R463 + R464 -> R465 (PATH): small negative errors are not false positives; path restriction needs unconditioned trees; F229 (test circuits are small-t, outside C1348); small-t switches of the true circuit need a separate bound (C1343-C1344 applied to C).
- Round 1423: R462 + R465 -> R466 (SMALLC; share data); F230 (C1348 false as stated); C1349 (constant share) + R464 -> S >= n^(0.44 k - o(k)) (conditional).
- Round 1424: audit run 103 + R458-R466 -> R467 (CON84): KILL repair propagated to R460, R461; item 84 CLOSED; item 85 targets C1349.
- Round 1425: R465 + R466 -> R468 (CHAIN1): C1349 for the chain detector (c -> 0.98 at k = ln n); F230 reclassified as small-n artefact (extra k-cliques of Y).
- Round 1426: R468 + exact enumeration -> R469 (TREE): C1349 for chain, balanced, drop3 with c >= 0.61 (p <= 0.43), >= 0.957 (p = 0.14); audit run 104 propagated (R466 (a), R468 (iv) polynomial terms; C1343, C1344 withdrawn).
- Round 1427: R469 -> R470 (UNC): adversarial OR-chain defeats C1349 on trees alone (F231) but fires on null graphs; C1350 (share under beta and the R466 hypothesis) replaces C1349.
- Round 1428: R470 + first moment -> R471 (DENSE): omitting d edges per k-set costs p^(-d) null-side firing; C1351 (per-k-set detectors are near-exact, so R468-R469 apply) refines C1350.
- Round 1429: R471 + Janson -> R472 (SHAPE): per-k-set assumption replaced by the certificate overlap condition; C1352 (certificate-level C1329) refines C1351.
- Round 1430: R472 + second moment -> R473 (CORE): certificate overlap removed by core grouping; core family weakly overlapping at threshold density; C1353 (a) proved under the extension hypothesis, (b) = tree share (R468, R469 for natural trees).
- Round 1431: R468-R470 -> R474 (ONE): C1353 (b) proved for single-candidate trees with constant 1 - 3p^2; F232; C1354 (multiple candidates) remains.
- Round 1432: R474 + second moment + independence of N(K) and X -> R475 (CAND): candidate-rich leaves are on in X; C1355 (pair-moment condition per leaf) + R474 -> share >= 1 - 3p^2 - n^(-Omega(1)).
- Round 1433: R474 + R475 + independence of T(K) and X -> R476 (XS): inside-K X-side negligible; remaining term E_K[sum q_g] (C1356) + R464 -> S >= n^(0.44 k - o(k)) (conditional).
- Round 1434: R464-R476 + audit run 105 -> R477 (CHAIN85): conditional S >= n^(c sqrt k) under H1-H6; n^(0.44 k) needs a robust-sunflower bound; item 85 CLOSED; item 86 targets C1356 and positive-error pricing.
- Round 1435: R474 + R476 -> R478 (LOCAL): H6 automatic for vertex-local gates; C1357 (mixing gates) carries the content of C1356.
- Round 1436: R474-R478 -> R479 (MIX0): mixing above the discard level harmless; C1358 (vertex-local branch above L2 on most certificates) refines C1357.
- Round 1437: R473 + R476 (tree on E(K)) + second moment -> R480 (CUT): S >= beta P[detected]/((1 + D) N*) directly; C1359 (bounded overlap D at the cut, sunflower cores) -> S >= n^(Omega(log n)) at k = ln n (conditional).
- Round 1438: R480 -> R481 (CORECUT): per-gate min(core bound, spread bound); C1360 (ALWZ-type decomposition of cut families + spread-to-Delta translation) -> S >= n^(Omega(k)) or n^(Omega(sqrt k)).
- Round 1439: R480 + R481 -> R482 (SPREAD): spread needed is about n^(u/k); C1361 (number of pieces m = n^(o(c_min)) in the core decomposition) -> S >= n^(Omega(min(c_min, k))).
- Round 1440: R482 -> R483 (PIECES): piece count removed; F233: single-level cut arguments limited to n^(c_min) (anchored gates); C1362 (multi-level anchors) replaces C1361.
- Round 1441: R483 -> R484 (ANCHOR): F234 (anchors can stay fixed); C1363 (sharing across anchors only via mixing gates) -> S >= n^(k/4 - o(k)) (conditional).
- Round 1442: R484 + literature -> R485 (CAL): route-B monotone line reaches Rossman's tight n^(k/4 + O(1)); F235; open only: uniformity in k.
- Round 1443: R485 + literature -> R486: route-B monotone line fully covered (also in k); F236; item 87 proposal: slice barrier analysis.
- Round 1444: R472 + R480-R484 + R486 -> R487 (SLICE-BREAK: the cut argument fails on the slice at the certificate-shape step); item 86 closed; item 87 (mixed certificates: clique pieces plus non-edges) opened.
- Round 1445: R480 + R487 -> R488 (MIXED-RATIO: few non-edges cost exp(nu K2/M)); C1364 partly answered; C1365 (global non-edge certificates).
- Round 1446: R480 + R488 -> R489 (MIXED-OVERLAP: D unchanged, shared non-edges only in null Janson Delta); mixed cut inequality; C1366.
- Round 1447: R488 + R489 + sunflower plucking -> R490 (CORE-COND: common non-edge cores condition out; residual = sunflower-free global families); C1366 -> C1367.
- Round 1448: R488-R490 + Janson -> R491 (MIXED-JANSON: null side costs only polynomial factors); C1367 answered; C1365 -> C1368 (planted ratio of global gates).
- Round 1449: R480 + R487-R491 -> R492 (PER-GATE-CAP: additive per-gate counting on the slice capped at n^(3/2+o(1))); F237; C1368 closed as vacuous; item 87 turns to non-additive mechanisms (C1369).
- Round 1450: R487 + R491 + R492 -> R493 (SLICE-LITERAL-ERROR: approximation method fails at a threshold literal); F238; C1369 -> C1370 (non-monotone approximator class).
- Round 1451: R488 + R492 + R493 -> R494 (CLASS-TEST: PTFs contain the threshold, width-bounded DNFs fail at NOT, constructive classes are natural); F239; C1370 reduced to a non-natural requirement.
- Round 1452: R492-R494 + Razborov-Rudich + HILL/GGM -> R495 (STRETCH-IDENTITY: stretch = -log2 E_X[cl_k]; natural proofs of the target are self-defeating); literature map; item 88 input (magnification).
- Round 1453: R495 + parameter check -> R496 (seed Theta(n^2), quasi-polynomial security: SELF-NATURAL void, F240); self-reductions leave the threshold (C1371 refined).
- Round 1454: R496 -> R497 (SHRINK-POLY: self-reductions relate sizes only polynomially); F241; item 87 closed; item 88 (GF(2) low-degree correlation, AC0[parity]) opened from R494 (a).
- Round 1455: R498 (GF2-BIAS: small characters n^(-Theta(1)), clique-count parity degree C(k,2) with advantage about 1); F242; C1372 false; C1373 (k = n^delta) opened.
- Round 1456: R498 -> R499 (STAR-BIAS: small GF(2) tests have no advantage at k = n^delta); literature: AC0 covered (Rossman, Chen-Flum), AC0[parity] not found.
- Round 1457: R498 + R499 -> R500 (GF2-OBSTRUCTION: spectral bounds void for GF(2) polynomials; reverse Razborov-Smolensky needs k >= sqrt(n)); F243; C1374 (degree-2 base case).
- Round 1458: R498-R500 + Dickson -> R501 (LOW-RANK: uniform character bound n^(-(2-4delta)); low-rank quadratics and linear-form juntas done); C1374 reduced to C1375 (high rank).
- Round 1459: R501 -> R502 (WITNESS: (1-2p^2)^t bias bound; evidence for the rank bound C1376); C1375 reduced to C1376 plus a middle-rank gap.
- Round 1460: R502 -> R503 (COUPLING: C1376 follows from C1377, a random principal-submatrix rank inequality; local pivot facts); C1377 opened.
- Round 1461: R503 -> R504 (NO-FILL: C1377 proved for the NF class; exhaustive for N <= 6); C1377 reduced to C1378 (non-NF matrices).
- Round 1462: R504 -> R505 (CERTIFY: monotonicity of f, reduction to nonsingular matrices, NF certificates); C1378 reduced to C1379.
- Round 1463: R501-R505 -> R506 (QUAD-CLOSE: middle-rank gap closed asymptotically for constant advantage, conditional on C1377; C1377 holds for orders <= 6).
- Round 1464: R503-R506 -> R507 (SMALL-Q: C1377 to second order in q); item 88 closed; item 89 (C1377 general, cubic GF(2) forms) opened.
- Round 1465: R507 -> R508 (INTERP: g decreasing from e/r to 1); C1381 (monotonicity) implies C1377.
- Round 1466: R505 + R508 -> R509 (DOMINATE: good matching gives Bin(r,q^2) domination and C1377); C1382 (domination in general) implies C1377.
- Round 1467: R509 -> R510 (RECURSE: distributional pivot recursion; C1382 follows from C1383).
- Round 1468: R510 -> R511 (INJECT: (REC) from an exact-weight injection, C1384; BIASED-VDC: cubic reduced to heterogeneous quadratic via h = x + x2).
- Round 1469: R509 + R511 -> R512 (CUBIC-BOUND: heterogeneous good-matching bound; unconditional U^3-type cubic bias bound).
- Round 1470: R512 -> R513 (ACTIVATION: sparse forms bounded by activation, dense forms by derivative ranks); C1385 dichotomy.
- Round 1471: R513 -> R514 (RESPONSE: adv = |E_X[(-1)^P G]|/2); F244; C1385 -> C1386 (self-correlation).
- Round 1472: R511 -> R515 (CANON: local maps suffice up to 6 vertices, global matching needed at 7); C1384 -> C1387 (Hall condition).
- Round 1473: R515 -> R516 (HALL-CHECK: C1387 holds for the min-degree pivot on 7- and 8-vertex samples).
- Round 1474: audit run 110 -> R517 (record; R493 (i) slice form corrected, R497 (ii) conditional); item 89 closed; item 90 opened.
- Round 1475: R515 -> R518 (BAD-CHAR: exact characterization of bad sets; degree-ratio Hall test fails at 7 vertices).
- Round 1476: R518 -> R519 (SLOT-CHAR: surplus slots characterized by col(A_T) and the pairing omega).
- Round 1477: R518 + R519 -> R520 (LEVEL-CHAR: level drop iff w outside the kernel support; Hall graph nearly complete).
- Round 1478: R518-R520 -> R521 (INDEG: exceptions are bad-to-bad; in-degree <= 2); C1387 -> C1388 (structural).
- Round 1479: R516 + R521 -> R522 (PIVOT-CE: min-degree Hall fails at 9 vertices; in-degree up to 4); F245; C1384/C1383 survive with other pivots.
- Round 1480: R504 + R522 -> R523 (MIN-FILL: bad sets contain fill; minimum-fill rule Hall-good on all tests); C1389 replaces C1387.
- Round 1481: R510 + R511 + R523 -> R524 (REC-SLACK: injection too strong, (REC) has q-dependent slack); F246; C1389 false; C1390 opened.
- Round 1482: audit run 111 + R524 -> R525 (REC-ADV: no all-pivot (REC) failure found on 8-10 vertices).
- Round 1483: R511 + R514 -> R526 (SELF-VDC: cubic self-correlation via D_h P against G G_h); C1391; seeded (REC) search negative.
- Round 1484: R510 + R525 -> R527 (AVG-REC: uniform pivot average suffices and holds on all tests); C1392; item 90 closed; item 91 opened.
- Round 1485: R503 + R527 -> R528 (DOUBLE-COUNT: exact subset form of C1392; local versions fail, F247).
- Round 1486: R528 -> R529 (T-CERT: q = t/(1+t) gives integer coefficients; C1393 implies C1392 -> C1382 -> C1377 -> C1376).
- Round 1487: R529 -> R530 (C1393 verified on all 7-vertex graphs; C1376 proved for order <= 7).
- Round 1488: R529 -> R531 (CLOSED-FORM: c = P1 + P2 - N_bad); C1393 reduced to C1394 (N_bad <= P1).
- Round 1489: R531 -> R532 (LOCAL-HALL: local matching N_bad -> P1 inside U); F248; C1394 -> C1395; audit run 112 recorded.
- Round 1490: R532 -> R533 (PER-U-FRAC: fractional certificate for local Hall); C1396 -> C1395 -> C1394 -> C1393
- Round 1491: R534 (DROP-OMEGA) -> C1396 revised (I >= 3b, load <= 1) -> R533 -> C1395; F249 kills C1396 (a)
- Round 1492: R535 (N8-SPLIT); F250 kills C1395, F251 kills C1396 (c) and R533 beyond N = 7; live chain C1394 -> C1393 -> C1376
- Round 1493: R536 (EXT-HALL, J1-FORM); C1397 -> C1394 -> C1393 -> C1376; R534 -> J1-FORM
- Round 1494: J1-FORM -> R537 (J1-CENSUS, star images); F253; item 91 closed, item 92 opened (target C1394 at j = 1)
- Round 1495: R538 (N8-EXHAUST): C1394 at N = 8 -> C1393 -> C1376 for order <= 8; C1398 -> C1394 at j = 1; F254
- Round 1496: R539 (N9-EXHAUST): C1376 for order <= 9; C1399 (ONE-SWAP) -> C1394 at j = 1; F255
- Round 1497: R540 (ONE-SWAP-ALL); C1400 -> C1394 (all j) -> C1393 -> C1376; C1400 supersedes C1395, C1397, C1399; F256
- Round 1498: R541 (GIRTH5); F257 refutes C1400, C1394; F258 refutes C1393 and uniform C1392; C1377 and C1376 remain open with proof for order <= 9; next: non-uniform pivot distributions via R527
- Round 1499: R542 (PIVOT-LP); F259: the one-step pivot recursion (R510, R527, any pivot distribution) cannot prove C1382 in general; C1382, C1377, C1376 remain open (proved for order <= 9)
- Round 1500: R543 (EXPAND, TWO-STEP); C1401 -> C1382 -> C1377 -> C1376; EXPAND makes F259 rigorous
- Round 1501: R534 -> GOOD-EDGE -> R544 (MIXED-PIVOT) = C1382 -> C1377 -> C1376 (with R503) -> quadratic case of C1373 (with R506); C1387, C1392-C1401 superseded; F260
- Round 1502: R501 + R503 + R506 + R544 -> R545 QUAD-THM (quadratic case of C1373); C1402 -> cubic null bias via R512 (ii)
- Round 1503: R546 (CUBIC-TESTS); F262 restricts C1402 to s <= 1/2; C1403 -> C1402 -> cubic null bias via R512 (ii)
- Round 1504: R547 (CUBIC-REDUCE): C1404 + induction -> C1403 -> C1402 -> cubic null bias via R512 (ii); F263; item 92 closed, item 93 opened
- Round 1505: R548 (SHIFT): C1405 -> C1404 -> (R547) C1403 -> C1402; F264
- Round 1506: R549 (PIVOT-RULES); F265 kills C1405 as a universal route; chain is C1404 -> (R547) C1403 -> C1402
- Round 1507: R550 (E3-COUNTER); F266 refutes C1404, so the R547 induction as stated cannot prove C1403; C1406 -> C1403 at j = 1
- Round 1508: R551 (DELETION) -> C1406 -> C1403 at j = 1
- Round 1509: R551 -> R552 (ONE-MONOMIAL: C1403 for j = 1, nu = 1); F268; C1406 for nu >= 2 open
- Round 1510: R553 (FIBRE): C1407 -> C1406 -> C1403 at j = 1; F269
- Round 1511: R553 + R554 (NU2-EXHAUST) -> C1403 at j = 1 for nu <= 2; F270
- Round 1512: R555 (BIAS-FORM); F271 refutes C1402, C1403, C1408 at j = 2; live target C1409 (bias form) -> cubic null bias via R512 (ii); C1407 = j = 1 part
- Round 1513: R556 (NU2-BIAS): C1409 for nu <= 2 -> cubic null bias for nu <= 2 via R512 (ii); F272
- Round 1514: R557 (NU2-CERT): C1409 exact for nu <= 2 -> cubic null bias for nu <= 2; item 93 closed, item 94 opened
- Round 1515: R526 + R544 (heterogeneous) -> R558 (JUNTA-VDC): planted advantage of cubics <= null bias + high-rank-derivative term
- Round 1516: R559 (TRIRANK, LOW-RANK-CUBIC); cubic case of C1373 <- R558 (high-rank derivatives) + C1409 (null bias) + C1410 (structure) + LOW-RANK-CUBIC + R545
- Round 1517: R558 + KRON + C1411 -> R560 TRI-PLANT (planted advantage of triangle parity small for n >~ 300 at delta = 0.3, eps = 0.1)
- Round 1518: R561 (BLOCK, KERNELS); F273; C1412 -> (sketch) C1411 -> R560 TRI-PLANT
- Round 1519: R511 + R514 + R526 + R558 + VDC2 + SUBSPACE + STAR -> R562 TRI-UNCOND (first unconditional cubic planted bound); C1411 no longer needed
- Round 1520: R562 generalizes to R563 SUPPORT-RANK (all cubics); cubic case of C1373 <- R563 + LOW-RANK-CUBIC (R559) + C1413 (structure) + a decomposition step
- Round 1521: R511 + VDC2 + SUBSPACE -> R564 (CUBIC-BIAS, PLANT-BIAS, DECOMP); cubic case of C1373 <- R564 + C1413; R514/R526/R558 route superseded for cubics
- Round 1522: R564 + INDUCED-FAMILY -> R565; C1414 -> C1413 (via R565) -> cubic case of C1373; F274
- Round 1523: R564 + MULTI-STAR -> R566; C1415 -> cubic case of C1373 (with DECOMP)
- Round 1524: R567 (SIGMA-SCALING) supports the high-support-rank class; item 94 closed, item 95 opened
- Round 1525: R511 (iterated) -> R568 DEG-D-BIAS (degree up to about log2 N); F275 (degree n^(c delta) out of reach of iteration)
- Round 1526: R564 + R568 -> R569 DEG-D-PLANT; F276
- Round 1527: R511 + R534 + R544 + R503 + R501 + R506 + R564 + R559 + R566 -> R570 WRITEUP-LOWDEG (documentation; triangle corollary 4.7 from R564 + R566 only)
- Round 1528: R564 + R566 -> R571 STS-SIGMA; F277 (multi-star witness incomplete); C1416
- Round 1529: R564 + R571 + SUBSPACE -> R572 STS-BIAS (COSET-BLOCK, Reed-Muller duality); F278
- Round 1530: R564 + R566 + R572 -> BLOCK-BIAS; R503 -> COUPLING-D; R545 -> LOW-R3; COUPLING-D + LOW-R3 + Kaufman-Lovett + C1417 -> cubic case of C1373 (R573)
- Round 1531: R573 (COUPLING-D) + uniform van der Corput -> R574 SPARSE-VDC; PLANT-BIAS + SPARSE-VDC + block grouping -> TRI-GROUP (supersedes R562 constants)
- Round 1532: R574 SPARSE-VDC + SUBSPACE + random-matrix rank count -> R575 TRI-QUAD
- Round 1533: R574 SPARSE-VDC -> R576 K4-SPARSE (computation, DET-ENTRY); F281; C1420
- Round 1534: R568-R576 -> R577 (item 95 summary, write-up Section 7)
- Round 1535: R573 (COUPLING-D) + CONDITION + PARTIAL-VDC + RANDOM-RANK-MASKED (from R575) -> R578 K4-STAR; F282
- Round 1536: R578 (K4-STAR blocks) + projective plane incidence (C4-free) -> R579 K4-PLANE; F283
- Round 1537: R578 + iterated PARTIAL-VDC + BIASED-SZ + Janson -> R580 KS-STAR; C1423 -> degree Theta((log n)^2) for the clique family
- Round 1538: Janson -> CLIQUE-PACK (C1423) -> R580 growing s = R581 KS-GROW; BIASED-SZ -> ROW-ESCAPE; F285; C1425
- Round 1539: CONDITION + PARTIAL-VDC + ROW-ESCAPE + LEADING-VARIABLE + BIASED-SZ -> R582 JOIN-PATTERN; F286
- Round 1540: CONDITION + PARTIAL-VDC + TRI-QUAD (R575) -> R583 MM-WITNESS; F287; C1426 (replaces C1419)
- Round 1541: R574 SPARSE-VDC -> R584 RANK-DELETION, LOCAL; F288; C1427
- Round 1542: R574 + PARTIAL-VDC + Cauchy-Schwarz -> R585 AVG-DELETION; C1428; write-up Section 8
- Round 1543: R573 (COUPLING-D) + PARTIAL-VDC + R544 MIXED-PIVOT -> R586 SPLIT-PIVOT; XOR-AMPLIFY; C1429 -> C1418
- Round 1544: R578-R586 -> R587 (item 96 summary, write-up Section 9)
- Round 1545: Bogolyubov -> BIAS-COMPARE; BIAS-COMPARE + U^3 inverse (Green-Tao, Samorodnitsky) + Kaufman-Lovett -> R588 C1429-FULL; R586 + BIAS-COMPARE -> partial U^3 norm -> C1430 (F289)
- Round 1546: COUPLING-D + Kaufman-Lovett -> R589 DIRECT-NULL; null side of cubic C1373 <=> C1417 (null half); C1430 superseded; F290
- Round 1547: Fourier (R3-CORR) + Dickson + MIXED-PIVOT (R544) -> R590 PIVOT-SUM (null half of C1417 for pivot sums); C1431; F291
- Round 1548: R590 + CONDITION + Dickson + Fourier over subspaces -> R591 GENERAL-PIVOT; F292; C1432 (replaces C1431)
- Round 1549: R591 (q1 = 0) + R544 MIXED-PIVOT (inside the average) + WEIGHT-AVERAGE -> R592 PIVOT-BIAS; C1433
- Round 1550: R592 + Bogolyubov -> R593 PIVOT-BOGOLYUBOV, COMPRESSION-DECOMP; C1433 <= C1434 (bounded-rank alternating spaces are compressions) + C1435 (gluing over pivot sets)
- Round 1551: R592 PIVOT-BIAS (bipartite form) + MIXED-PIVOT + Jensen + Kaufman-Lovett -> R594 PIVOT-KL-TRI (C1434 not needed); remaining C1435
- Round 1552: R594 -> R595 RAINBOW (random sub-cubics of a biased cubic have bounded r3); F294; C1436 (sub-cubic rank inheritance) -> C1435
- Round 1553: WEIGHT-AVERAGE + Jensen -> INVERSE-COMPARE; trilinear invariance -> U3-FIX-INVARIANCE; SPLIT-PIVOT + Jensen -> R596 bias chain |bias|^2 <= E Lambda(S1, S1^c)^0.00889; C1437
- Round 1554: R588-R596 -> R597 (item 97 summary, write-up Section 10)
- Round 1555: R591 + R592 (amended) + WEIGHT-AVERAGE + 3-separated pivots -> R598 SPARSE-CUBIC; R545 + LOCAL -> LOCAL-QUAD; cubic C1373 for coordinate degree <= n^(1/2 - delta - eps)
- Round 1556: R598 + PRIVATE-RANK + random pivots -> R599 PRIVATE-PIVOT; cubic C1373 for primal degree <= n^(2 - 4 delta - eps)
- Round 1557: conditioning + R598 SPARSE-CUBIC -> R600 INDUCED-MATCHING; F2 identities (e3 = e1 e2) + DECOMP -> THREE-EDGE (all 3-edge subgraph parities)
- Round 1558: SPARSE-VDC + RANDOM-RANK over the random coefficients -> R601 RANDOM-DENSE; C1438
- Round 1559: tricoloured sum-free sets + TENSOR-POWER + R600 -> R602 CONV-CUBIC; F299 (join candidates)
- Round 1560: random deletion on the conflict graph/hypergraph of a matching -> R603 INDUCED-DELETION -> CODEGREE-INDUCED, LINEAR-INDUCED; first moment + random alternating rank -> F300 (C1439 false); C1440 replaces C1439 (three-way split LOW-R3 / INDUCED-MATCHING / SPARSE-VDC)
- Round 1561: SPARSE-VDC + sequential alternating pivots -> R604 PRIVATE-PAIR-RANK (contains R600); SPARSE-VDC + rank-metric coset count -> R604 RANK-SPAN; C1441 (rank-metric form of branch II of C1440); F301
- Round 1562: degree-4 SPARSE-VDC with free graph K_(L,R) -> R605 CYCLE-FLAT (4-clique parity reduced to the flattening rank of random 4-cycle tensors, C1442 -> C1420 at s = 4); F302 (private pairs cap at O(n) for the 4-clique parity)
- Round 1563: R605 + Chernoff over independent columns + RANDOM-RANK on G_L -> R606 FLAT-LINEAR (rank >= c m with tail exp(-c m^2)); F303 (combining diagonal blocks needs an induced matching of G_R, size O(log m)); WRITEUP Section 11
- Round 1564: R605 + block-toggle structure + Schur complement pivots -> R607 FLAT-LEVEL (rank >= c m^2 except exp(-c m)); R606 + R607 -> both halves of C1442 separately; F304 (one bit per block); C1443 (block non-degeneracy) -> C1442; item 98 closed (Section 429)
- Round 1565: block formula + Koenig + RANDOM-RANK -> R608 LIVE-PIVOT; F305 (C1443 false as stated; B x C freshness lasts O((pq)^-2) pivots); C1444 (live-matching, mask-randomness version) -> C1442
- Round 1566: finite-field trace form + window lemma for linear recurrences + RANK-SPAN + SPARSE-VDC -> R609 TRACE-CUBIC (deterministic cubic in branch II of C1440/C1441); C1445 (generalization to cubics with an F_(2^r)-bilinear link structure); F306 (N^(1/2) loss from overcompleteness)
- Round 1567: R609 link lemma + code distance + Gilbert-Varshamov + planted SPARSE-VDC -> R610 CODE-CUBIC (C1445 proved, linear rate exp(-c N), planted version for delta < 1/2); C1446 (cubics with an F_(2^r)-structure up to a change of basis)
- Round 1568: row-block independence + one-bit anti-concentration per column block + RANDOM-RANK -> R611 ROW-BLOCK; C1447 (dispersion) -> C1442; F308 (union bound over row spaces fails)
- Round 1569: block independence (rows and columns) + Fourier identity E(-1)^(x^T M y) = 2^(-rank M) -> R612 EXP-MOMENT (fixed blocks drop out) -> dual count over Lambda in F2^(A x D) -> C1448 -> C1442; F309 (sparse Lambda carry no 2^(-c m^2) bound individually, only through counting)
- Round 1570: independence across columns c of the dual-count conditions -> R613 COLUMN-FACTORIZATION, P(Lambda) = E phi_Lambda(y)^m -> C1449 (phi <= 2^(-gamma m) for typical Lambda, y) -> C1448 -> C1442
- Round 1571: one-column matrix N_u = sum_d u_d E_d + HYPERCUBE (B + B in low-rank set) -> R614 -> C1450 (density of low-rank combinations) -> C1449 -> C1448 -> C1442; DIAG-PIVOT (Bin(t, min(p,1-p)) rank from a matching of ones); F311 (code version false)
- Round 1572: planted SPARSE-VDC + monotonicity of privacy -> R615 (i); deletion of rows/columns meeting K + exact null distribution of the remaining submatrix -> R615 (ii), planted CYCLE-FLAT chain with m -> m - k
- Round 1573: R616 (computation at planted parameters) -> F313 (HYPERCUBE lossy for small p; C1450 should be replaced by a p-biased anti-concentration statement C1451 for the one-column rank); WRITEUP Section 12
- Round 1574: R617 (computation supporting C1451 at m >= 100); F314 (p-biased sequential pivot fails: u_d enters a whole block); item 99 closed (Section 439), item 100 opened
- Round 1575: RANDOM-RANK for masked matrices -> R618 MASKED-RANDOM-RANK; independence of (u, R, C1) from G_L + Markov -> C1451 reduced to the pattern statement C1452 (randomness of G_L used fully); F315 (outer variables y, Lambda only give exp(-c m) concentration by Markov)
- Round 1576: averaging over uniform Lambda + union over triples (u, R, C1) + LIGHT-SUBSPACE echelon count -> R619 PATTERN-DENSE (C1452 for p > 0.293) -> C1451 -> C1449 -> C1448 -> C1442 -> C1420 (s = 4) for p in (0.293, 1/2], null and planted; F316 (count fails for p < 0.293, in particular at p = e^-2)
- Round 1577: row independence of Lambda + column independence of K + rank of X -> R620 BILINEAR-LIGHT -> C1453 (C1452 for all p in (0, 1/2]) -> C1451 -> C1449 -> C1448 -> C1442 -> C1420 (s = 4) for all fixed p, incl. p = e^-2, null and planted
- Round 1578: R621 (end-to-end Monte Carlo consistent with exp(-c m^2) for CYCLE-FLAT; FIVE-FLAT top-degree identification for the 5-clique parity: 4-cycle plus apex network) -> C1454 restated as C1455 (rank of the apex flattening)
- Round 1579: R622 AFFINE-EXP-MOMENT (general form of R612) + CROSS-SUPPORT of the h1-coefficients of F5 -> C1456 (cross-supported dual count); F319 (row-block independence lost for s = 5)
- Round 1580: design computation for the 5-clique free set -> F320 (apex sums intrinsic for every bipartite free set); C1456 stays the target, with C1457 (cross-supported dual count with a triangular order of the bits)
- Round 1581: SPARSE-VDC + AFFINE-EXP-MOMENT -> R623 (i) RESTRICTED-ARANK (|bias|^4 <= E_S 2^(-arank_S)); block formula + RANDOM-RANK + Hamming-ball bound -> R623 (ii) PRODUCT-CUBIC in branch II; C1458 (analytic rank inherited under q-random restriction) <-> branch II of C1441, and the inheritance core C1436/C1437
- Round 1582: additivity of analytic rank -> R624 DIAGONAL-EXACT; C1458 (precise: arank^(q) >= c arank) + R623 (i) + LOW-R3 -> cubic case of C1373 (single statement replacing the three-way split C1440/C1441); F322 (tail form of inheritance false, expectation form needed)
- Round 1583: R625 (adversarial search: diagonal cubics minimize arank^(q)/arank at N <= 7) -> C1459 (sharp form of C1458); WRITEUP Section 13
- Round 1584: bordered-rank computation + additivity + matching lower bound -> R626 BLOCK-ARANK and C1459 for block-disjoint cubics (q <= 0.7); F324; item 100 closed (Section 449), item 101 opened
- Round 1585: R574, R575, R605, R607, R612, R613, R615, R618, R619, R620, R622 (i) -> R627 (consolidated proof document proofs/S4_CHAIN_CLAUDE.md for C1420, s = 4)
- Round 1586: R623 (i) + per-coordinate posterior computation -> R628 BIASED-ARANK; C1460 (biased analytic-rank inequality) -> C1458; F326 (pivot argument fails for trilinear forms: low-rank sets are varieties, not subspaces)
- Round 1587: off-block bits h1 on A1 x D2 + apex structure -> R629 APEX-ROW (row-local affine family, row factorization) -> C1461 (one-row statement) -> 5-clique parity exp(-c n^2) (C1420, s = 5) via degree-6 SPARSE-VDC; F327
- Round 1588: row-linearity in h2(a, .) + triangle mask (edge-disjoint) + HYPERCUBE (uniform bits) + MASKED-RANDOM-RANK union -> R630 -> C1462 (pattern statement) -> C1461 -> 5-clique parity; F328 (rows of Q_w independent only for fixed w; need exp(-c m^2) per w)
- Round 1589: row configuration fixed + RANDOM-RANK on G_R[D1,D2] + MASKED-RANDOM-RANK on h(B x D2) and on G_R[C,D2] + independence over rows c -> R631 ROW-SPAN (C1461, C1462 proved modulo S-masks) -> 5-clique parity exp(-c n^2) (C1420, s = 5, null); F329 (S-mask bookkeeping and planted version to be written)
- Round 1590: R574, R575, R618, R621, R622 (i), R629, R631 + S-mask bookkeeping -> R632 (proofs/S5_CHAIN_CLAUDE.md): C1420 for s = 5, null and planted; F329 resolved; F330 (where the masks change the argument)
- Round 1591: multilinear derivative coefficient = permanent = det over F2 -> R633 DET-FORM; s = 6 flattening (two apices); F331 (off-block bits leak through the second apex); C1463 restated
- Round 1592: part types + DET-FORM cofactor -> R634 APEX-PAIR (bits on A2 x E enter through one apex pair); AFFINE-EXP-MOMENT -> global dual conditions; F332 (no factorization); C1464 (apex-pair dual count)
- Round 1593: R635 (end-to-end Monte Carlo for s = 5, consistent with R632); WRITEUP Section 14
- Round 1594: R636 (APEX-FACTOR) <- R622, R628, R634; C1464 <- C1465 (analytic rank of the apex tensor T^x0)
- Round 1595: R637 (K-INDEPENDENCE) <- R633, R634; R636 now unconditional; R638 (B x E LINEARIZATION) <- R637, R618; C1465 <- C1466
- Round 1596: R639 (COLUMN-PROCESS) <- R638, R575 (column process), Odlyzko small ball; C1466 <- C1467; C1465 <- C1467
- Round 1597: R640 (RANK-CODE SELECTION, elementary); C1467 <- C1468 (rank-code property of the family Lam_c(delta), c in C)
- Round 1598: R641 (ROW-BLOCK PROCESS) <- R640, R639; C1468 <- C1469; chain for s = 6: C1464 <- C1465 <- C1467 <- C1468 <- C1469
- Round 1599: R642 (TYPE-KRONECKER) <- R575, R640, R641; closes C1469 at p = 1/2 and with R636-R641, R634, R574 gives C1420 for s = 6 at p = 1/2 (null); open C1470 (general p, planted)
- Round 1600: R643 (S6 document; SHARP RANK-CODE SELECTION) <- R640, R642; F334 (beta = 0.15)
- Round 1601: R644 (BOOTSTRAP: monotone, deletion, tower) <- R623; C1458 (all q) <- C1471 (C1458 at one q0 near 1)
- Round 1602: R645 (s = 6 for p in (0.08, 1/2], null) <- R636-R643, PIVOT bound; open C1472 (p <= 0.08 and planted)
- Round 1603: R646 (PLANTED-REDUCTION) <- R574; with R645: planted 6-clique parity for p in (0.08, 1/2], k <= (1 - eps) n; C1472 (b) closed; write-up Section 15
- Round 1604: F335 (s = 7: apex bits couple through a second L-apex, APEX-FACTOR independence fails); C1473; item 102 closed, item 103 opened
- Round 1605: R647 (MULTIPARTITE-FLAT) <- R633, R574; F336 (independent-set decoupling); C1474 (rank of the multipartite flattening)
- Round 1606: R648 (C1474 for s = 4, mask-free) <- R574, R622, R640, R647; template for C1474 at s >= 5 (C1475)
- Round 1607: R649 (adversarial computation for C1471 at q0 = 0.9) <- R644
- Round 1608: R650 (C1475 for s = 5, multipartite) <- R648, R640, R647; general s: C1476 (iterated peeling)
- Round 1609: R651 (PEELING-INDUCTION, NONDEGENERACY for all s) <- R648, R650, R640, R646, R647; claimed: C1420 for every fixed s at p = 1/2, null and planted; open C1477 (general p for all s)
- Round 1610: R652 (general-s proof document, column process, Janson typicality) <- R574, R622, R640, R646-R651; F337, F338 repaired
- Round 1611: R653 (DERIVATIVE implies INHERITANCE) <- R644; C1458 (all q) <- C1478 (sum of single-coordinate deletion losses <= 3 a)
- Round 1612: R654 (details of SGEN Sections 6 (e), 7 (b)) <- R652, Janson inequality
- Round 1613: R655 (C1478 search at N = 7, 8) <- R653; write-up Section 16
- Round 1614: R656 (C1478 for single slices; additivity) <- R653; item 103 closed, item 104 opened
- Round 1615: R657 (C1477, every p, multipartite) <- R651-R654, R646, R574; supersedes the p-range restriction of the bipartite s = 6 result (R645) in the multipartite route
- Round 1616: R658 (referee pass on SGEN; F339, F340 repaired) <- R652, R654, R657
- Round 1617: R659 (C1478 for single slices, proved) <- R656
- Round 1618: R660 (SGEN 13.6 repaired) <- R654, R658
- Round 1619: R661 (two-slice C1478 exhaustive; pencil formula) <- R659
- Round 1620: R662 (SPLIT: per-member drop bound, z-part for two slices) <- R659, R661; F341 (FKG route fails)
- Round 1621: R663 ((I2) in W-form; structure lemma) <- R662; F342 (positive definiteness insufficient)
- Round 1622: R664 ((I2) at k = 3, 4 computationally; SC fails) <- R663; F343
- Round 1623: R665 (disjoint supermultiplicativity) <- R662; F344 (full supermodularity fails); write-up Section 17
- Round 1624: F345 (audit run 131 accepted: the general-s claim holds for s <= 6 only; s >= 7 conditional on NESTED MULTILINEAR SMALL BALL, C1479); item 104 closed, item 105 opened
- Round 1625: R666 (s = 7: C1479 for r = 2) <- R654, R660, audit run 131 R1-R4; C1479 open for r >= 3 (s >= 8)
- Round 1626: R667 (NESTED ROW PROCESS, C1479 for every r) <- R666, SGEN Section 10 (i), audit run 131 R1-R4; claimed (pending audit): C1420 for every s at every p; F346 (audit run 129 accepted)
- Round 1627: R668 (SPARSE-VDC general-degree document) <- R573, R574; supports every clique document (S4, S5, S6, SGEN)
- Round 1628: R669 (C1478 on symmetric cubic forms; partition-rank reformulation C1480) <- R653; external: AKZ, Cohen-Moshkovitz, Lampert (srk <= C ark for trilinear forms)
- Round 1629: R670 (exact slice rank for N = 4; failure of disjoint witnesses, F347) <- R669, C1480
- Round 1630: R671 (GENERAL NRP with explicit constants) <- R667, R666, audit run 132 (R5 to R8)
- Round 1631: R672 (exact C1480 test at N = 4, witness notions; F348; C1481) <- R670, F347, C1480
- Round 1632: R673 (greedy witness lemma, fast exact slice rank, C1480 at N = 5; F349) <- R672, C1481
- Round 1633: R674 (C1480 at N = 6; write-up Section 18) <- R673, R666 to R672, audit runs 131 and 132
- Round 1634: R675 (DET-FORM general degree) <- none (elementary); used by R647, R668 and the SGEN theorem for every s
- Round 1635: R676 (R647 derived from DET-FORM, every s) <- R675
- Round 1636: R677 (AFFINE-EXP-MOMENT restated; dependency audit table of C1420) <- R622 (audited run 126)
- Round 1637: R678 (audit run 133 accepted; INDUCED-DIAGONAL INHERITANCE, C1480 for forms with im >= c srk; F350) <- R673, C1480, Tao (slice rank of the diagonal)
- Round 1638: R679 (C1458 proved: ONE-MODE LEMMA, Jensen, monotonicity, coupling) <- none beyond the definitions; consequences via R623 (cubic bias bound) and AKZ/Cohen-Moshkovitz/Lampert (C1480)
- Round 1639: R680 (C1458 document; cubic bias bound null and planted; C1482 open) <- R679, R623 (audited), R573 LOW-R3 (audited)
- Round 1640: R681 (C1482 via U3 identity, Samorodnitsky inverse U3 over F2, Kaufman-Lovett; null cubic case complete; planted middle regime C1483) <- R680, R573 (audited); external: Samorodnitsky 2007, Kaufman-Lovett 2008
- Round 1641: R682 (C1483 reduced to the removal statement C1484; one-mode removal with additive 4 rho) <- R679, R680
- Round 1642: R683 (C1484, C1483 via a bounded kernel; cubic case of C1373 null and planted) <- R679 to R682, R623 and R573 (audited); external: Draisma-Karam 2023, AKZ / Cohen-Moshkovitz / Lampert, Samorodnitsky 2007, Kaufman-Lovett 2008
- Round 1643: R684 (audit run 134 answered; Lampert 2025 replaces Cohen-Moshkovitz for srk <= C ark over F2; end-to-end check) <- R679 to R683
- Round 1644: R685 (R679 for k-linear forms) <- R679
- Round 1645: R686 (RESTRICTED-ARANK every degree; null large-arank bound every degree; F351) <- R574 / R668 (audited), R622 (audited), R685
- Round 1646: R687 (planted large-arank side in every degree) <- R686, R685, R682, R683; external: Draisma-Karam, Milicevic, Moshkovitz-Zhu
- Round 1647: R688 (LINEAR-MOD lemma; symmetric polynomials of degree up to n^(1/2 - delta - eps) are harmless; C1486) <- F351, C1485; external: Tao-Ziegler (route only)
- Round 1648: R689 (i^Q: third derivative is (-1)^(T_Q), U3^8 = bias(T_Q); large-arank side of the Q/4 part of C1486, null and planted) <- R573, R679, R682, R683
- Round 1649: R690 (odd graph G: bias formula, arank <= 3 tau, structure for bounded cover, degree-2 vdC; C1488, C1489) <- R685, R689
- Round 1650: R691 (audit run 135 answered; arank(T_Q) <= 3 rank_F2(A); sub-box lower bound; structure for bounded rank A; C1487 reduced to C1488b and C1489) and F352 (C1488 false) <- R688 to R690
- Round 1651: R692 (C1488b with c0 = 0.2284, C1489, C1487: integer quadratics mod 4 have advantage o(1)) <- R685, R688 to R691
- Round 1652: R693 (third derivative of a mixed non-classical cubic phase; large-rank side; reduction of the bounded-rank side to C1490) <- R679, R682, R683, R689, R692
- Round 1653: R694 (write-up Section 20; end-to-end check of R693 at K_5) <- R693
- Round 1654: R695 (small-case inverse U3 data for non-classical cubic phases) <- R693
- Round 1655: R696 (balanced trilinear forms are exactly the third derivatives of non-classical cubic phases; C1490 (a) by Tao-Ziegler; C1491) <- R693
- Round 1656: R697 (integration at N = 4: every balanced form is a sum of at most srk forms of explicit low-rank phases, linear forms mod 8 needed; C1491b) <- R696
- Round 1657: R698 (C1491 proved with O(r^2) degree-2 blocks; C1490 (b) in degree 3) <- R693, R696; external: Lampert 2025
- Round 1658: R699 (audit run 136 answered; realizable 4-linear forms; degree-4 bias-rank reduced to C1492) <- R698; external: Milicevic, Moshkovitz-Zhu
- Round 1659: R700 (degree-4 block forms at N = 4) <- R699
- Round 1660: R701 and F353 (small U4 norm does not control the planted advantage; the bypass of C1492 fails) <- C1490
- Round 1661: R702 (pair integration lemma: T of the product phase of two mixed degree-2 lifts is REAL(S(B,B2))) <- R699, R698; C1492 reduced to C1493 (pair-plus-slice decomposition of realizable forms)
- Round 1662: R703 (span of pair pieces = {L = 0}; cokernel L spanned by e(x_a/16)) <- R702, R699; Naslund 2020 (partition rank of diagonal tensors, cited)
- Round 1663: R704 (T of e(lt/16) = l^4) <- R699; F354 (C1493b in coordinates fails) <- R704; C1493c replaces C1493b
- Round 1664: R705 (classical slice phases e(l c/2): T = SL(l, T3)) <- R699; F355 (non-classical slices need a correction not of the simple pair form) <- R702, R704
- Round 1665: R706 (closed form of non-classical slice phases; pair-piece identification) <- R699, R702, R705; resolves F355
- Round 1666: R707 (GL equivariance of T; slice phases vanish on (ker l)^4, partition rank <= 4) <- R706, R699
- Round 1667: R708 (halving map Phi, exact sequence, Phi(T_P) = T3(2P)) <- R699, R698; C1493d <- C1494 (prank of Phi) + C1495 (classical quartics of bounded partition rank)
- Round 1668: R709 (C1494 analytic version <- C1496 diagonal lemma, by Jensen) <- R708, R687
- Round 1669: R710 (Fourier form, monotonicity, normal form, affine lemma, weak step for C1496) <- R709; C1496 <- C1497 (good-coordinate induction step)
- Round 1670: R711 (counting form |Z| <= 3^d of C1496; coordinate rules; F357) <- R710. Correction after audit run 138: F354 withdrawn as a refutation; C1493b = C1493c = C1493d (single name C1493d).
- Round 1671: R712 (parity, spectrum at d = 3, tensor form, entropy obstruction) <- R711; F358 (single-entry compression fails)
- Round 1672: R713 (C1496 for rank D <= 4, exhaustive; equality = GL orbit of the diagonal; F4 counts) <- R710 (ii), R711; C1498 (F_q version) open
- Round 1673: R714 (stability data, minimal drop 4 * 3^(d-3)) <- R713; C1499 (stability) would imply C1496 by induction if the drop survives the coordinate step
- Round 1674: R715 (diagonal lemma holds over F4, fails over F3 at d = 3; F359) <- R713; C1498 restricted to characteristic 2
- Round 1675: R716 (C1500 rank dominance implies C1496, Abel summation; t = 0 proved) <- R711; F360 (pointwise rank bound fails)
- Round 1676: R717 (C1500 exhaustive at d = 4; t = 1 case proved: rank-one fibres are linearly independent) <- R716
- Round 1677: R718 (support-VC fails, F361; basis rescue in all failing cases) <- R717; C1500 <- C1501 (VC <= t in some basis) + Sauer-Shelah
- Round 1678: R719 (greedy low-rank basis: VC(R_t) <= t in all data; t = 1 proved via R717) <- R717, R718; C1501 <- C1502 (greedy basis). Audit run 139 answered (minor notes on R710 (iv), the count of 573892, Abel range).
- Round 1679: R720 (sigma_4: alternating form J4 of partition rank <= 10, phase a function of |x|/8) <- F351, R704; F362 (classical C1495 false); C1495 replaced by C1495b (non-classical)
- Round 1680: R721 (||e(P)||_U4^16 = bias(T_P); conditional on H-TZ (Tao-Ziegler low-characteristic structure, as described in the BFHHL abstract): C1490 (b) in degree 4, hence C1492, C1493d, C1495b qualitatively) <- R686, R687
- Round 1681: R722 (degree-4 case of C1373 conditional on H-TZ) <- R686, R687, R721, R680-R684, R693, R694, R698, H-TZ (literature, unconfirmed)
- Round 1682: R723 (derivative step: many D_h P are low-complexity cubics by R698) <- R698, R721; H-TZ (degree 4) <- C1503 (derivative integration) or the Tao-Ziegler correlation form plus exact measurability (unconfirmed for p = 2)
- Round 1683: F363 (small-N derivative statistics do not separate structured from random degree-4 phases); write-up Section 23
- Round 1684: R724 (C1502 exhaustive at d = 4) <- R719, R716
- Round 1685: audit run 140 answered: C1502 refuted at d = 5, t = 3 (F364, auditor forms F1-F5); H-TZ located by the auditor as Tao-Ziegler Theorem 1.20 (AI web read, human confirmation pending), so R722 rests on a located theorem. R725 (polynomial-method criterion) <- R716; F365.
- Round 1686: R726 (degree-4 case of C1373, full argument) <- R686, R687, R721 (i), Tao-Ziegler Theorem 1.20 (located, human confirmation pending), C1505 (uniform degree <= 3 bound; expected from R680-R684, R693, R694, R698)
- Round 1687: R727 (s_1, s_2, s_3 tend to 0: C1505 proved up to cited theorems) <- R501, R686, R687, R698, Tao-Ziegler Theorem 1.20 (s = 1, 2); hence R726 (degree-4 case of C1373) holds up to cited theorems
- Round 1688: R728 (base in the model of R687; every fixed degree D: s_D(n) -> 0) <- R686, R687, Tao-Ziegler Theorem 1.20 (all s); R727 base now via R728 (i)
- Round 1689: R729 (admissible degree of the R728 chain; F366 architecture limit) <- R686, R728
- Round 1690: R730 (a^D loss of R686 is an artifact for p = 1/2; genuine q^D loss for q < 1 via block tensors; F366 stands) <- R686, R729
- Round 1691: R731 (exact GF(2) degree of clique detection, n <= 6) <- none; literature snippets on AC0 clique lower bounds
- Round 1692: R732 (single-step Fourier identity; degree-free bound) and F367 <- none
- Round 1693: R733 (adversarial advantage by degree; C1508) <- R732. Audit run 141 answered: non-classical large-rank interface (SPARSE-VDC, R686, R687 for non-classical P) repaired by the auditor; R726-R728 rely on that extension.
- Round 1694: R734 (exact degree-2 optimum on 6 edges = MAJ3, c_2 >= 1.5) <- R733; C1508 revised to C1508b
- Round 1695: R735 (consolidated fixed-degree theorem, proofs/FIXED_DEGREE_PLANTED_CLAUDE.md) <- R686, R687, R721, R726-R728, Tao-Ziegler Theorem 1.20, Milicevic / Moshkovitz-Zhu, Draisma-Karam
- Round 1696: R736 (symmetric functions of edges: c_D about 1.1 D^(1/2) lower-bound side of C1508b) <- R734
- Round 1697: R737 (stars, cliques, triangle counts do not beat matchings) <- R736
- Round 1698: R738 (level decomposition; first-order term via level-1 Fourier growth; F368 high levels) <- R732; CHHL level-l bound (cited)
- Round 1699: R739 (restriction form Adv = abs(E_K Delta_K); junta bound Adv <= 2 abs(J) rho) <- R732
- Round 1700: R740 (degree-1 case of C1510 proved; adversarial data D <= 3: ratio 1.5 attained by MAJ3) <- R739, R738
- Round 1701: R741 (square waves maximize the averaged influence at D = 4, 8; C1510b constant at least linear) <- R740, audit run 142; FIXED_DEGREE now cites E5 (arank <= prank, monotonicity)
- Round 1702: R742 (first-order constant Theta(D) for symmetric polynomials; general degree between 0.6 D and 8^D) <- R738, R741, audit run 142; Blasiok et al. 2107.10797 and Becker et al. 2412.10842 (cited)
- Round 1703: R743 (level-1 part = coin-problem term; level-2 part <= M_2 L_(1,2)) <- R732, R738; WRITEUP Section 25 (R739 to R743, audit run 142 corrections)
- Round 1704: R744 (symmetric level-2 weight grows like D^2) <- R742, R743; item 112 closed, item 113 opened
- Round 1705: R745 (exhaustive level-1, level-2 data N <= 6; non-symmetric MAJ3 chain beats symmetric at D = 3) <- R742, R744
- Round 1706: R746 (read-once composition lemma; first-order constant Theta(D) for all polynomials via CHLT L_(1,1) <= 4d, cited after audit run 143) <- R738, R742, R745
- Round 1707: R747 (exact clique probabilities M_l; level-wise bounds control only edge sets spanning up to about 2 log(n/k)/log(c D) vertices), F374 <- R738, R739
- Round 1708: R748 (vertex Moebius decomposition; random-F scaling 2^(-(C(n,2) - C(u,2))/2)) <- R739, R747
- Round 1709: R749 (matching-count functions: vertex blocks are forward differences; tail o(rho) for m = o(n/k)) <- R748, R741
- Round 1710: R750 (edge-count functions of stars, cliques, K_(a,b): closed-form vertex blocks; tails below 1e-2 rho) <- R748, R749
- Round 1711: R751 (adversarial search, C1500 and C1496 at d = 5, 6, 7: no violation, equality attained) <- R713, R716, R724, F364
- Round 1712: R752 (C1500 at t = 1 proved: rank-one fibres form a biorthogonal, hence independent, set) <- R716
- Round 1713: R753 (C1500 at t = d - 1: parity of invertible fibres via the swap involution on Z) <- R716, R752; WRITEUP Section 26 (R744 to R753, audit run 143)
- Round 1714: R754 (abs(Z) has no congruence beyond parity) <- R753; item 113 closed, item 114 opened
- Round 1715: R755 (polynomial-method criterion for C1500 via h(M_x z); uniform choices fail at t >= 2), F375 <- R752, F365
- Round 1716: R756 (Rado test of C1516: no violation at d = 3, 4) <- R755
- Round 1717: R757 (adversarial C1516b, C1516 at d = 5, 6: slack never negative, Rado holds on all final forms) <- R756, R751
- Round 1718: R758 (multi-count functions on disjoint matchings: mixed forward differences, tail o(rho)) <- R749
- Round 1719: R759 (star plus matching: closed-form vertex blocks, tails below 3.2e-3 rho; sparse quadratics tail at most 0.33 M^2 P_3 at n = 7) <- R750, R758
- Round 1720: R760 (sparse quadratics: vertex tail <= P_3 2^r; hill-climbed constant 0.44 for C1517) <- R759, audit run 142 lemma
- Round 1721: R761 (C1512 = CHLT Conjecture 6: literature status; N = 6 data, cubic 3.0 > 21/8) <- R743, R744, audit run 143 lemma
- Round 1722: R762 (signed level-1, level-2 sums on any edge set bounded by D and D^2/2 via V. Markov), F376 <- R743, R761
- Round 1723: R763 (c_2(D) = 2 floor(D/2)^2, V. Markov plus parity reduction) <- R762; WRITEUP Section 27 (R754 to R763)
- Round 1724: R764 (second-order planted term = E_K W_2(E(K))) <- R762, R763; item 114 closed, item 115 opened
- Round 1725: R765 (adversarial second-order data: below 0.2 rho D at n = 6, 7; cancellation across K not needed), F377 <- R764
- Round 1726: R766 (extremal families: Adv/(rho D) tends to 0.597 up to D = 64; higher orders below 2e-5 relative) <- R741, R749, R750
- Round 1727: R767 (explicit lower bound 1 + L + Q for the t = 2 span; C1519 implies C1500 at t = 2) <- R755, R752
- Round 1728: R768 (row lemma; exhaustive (def, exc) distribution at d = 3, 4; dichotomy C1519b) <- R767
- Round 1729: R769 (C1519b true for d <= 4, false for d = 5, 6; C1519 survives), F379 <- R768
- Round 1730: R770 (row-space capacity lemma: x with row space inside V form a subspace of dimension <= dim V; C1519c proved) <- R752, R768
- Round 1731: R771 (capacity corollary, image-intersection lemma), F380 (capacity alone insufficient) <- R770, R752
- Round 1732: R772 (arc graph: acyclic implies C1500 at t = 2; cycles exactly when N is singular in the data), F381 <- R755, R771
- Round 1733: R773 (cyclic forms repaired by at most two modified witnesses at d <= 4) <- R772, R755; WRITEUP Section 28 (R764 to R773)
- Round 1734: R774 (C1521 on 200 adversarial cyclic forms at d = 5: at most two modified witnesses) <- R773; item 115 closed, item 116 opened
- Round 1735: R775 (cyclic forms: shortest cycles of length 3 or 4; single repairs at rank-2 fibres on shortest cycles), F382 <- R773, R774
- Round 1736: R776 (repairing shifts: target 0 or predecessor; predecessor in the image) <- R775
- Round 1737: R777 (global kernel-indicator rules fail), F383 <- R776
- Round 1738: R778 (witness method at t = 3: d = 4 all forms repaired with <= 2 modifications; d = 5 adversarial forms repaired) <- R773, R755
- Round 1739: R779 (C1522 at d = 5, t = 2, 4 and d = 6, t = 3 on adversarial forms: at most two modifications) <- R778
- Round 1740: R780 (per-clique level-2 mass not controlled by per-clique level-1 mass), F384 <- R764, R765
- Round 1741: R781 (correction: R762 (i), (ii) and the application of R763 withdrawn; F385) <- R762, R763
- Round 1742: R782 (consistency sweep after F385; R755 degree lemma confirmed, witness method unaffected) <- R781, R755
- Round 1743: R783 (kernel-indicator symmetry; two-repair forms not repaired by two kernel indicators) <- R776, R777; WRITEUP Section 29 (R774 to R783)
- Round 1744: R784 (two-repair forms at d = 4: two disjoint 3-cycles, one modified fibre per cycle, ZP or PP targets) <- R775, R776, R783; Section 612 (item 116 summary)
- Round 1745: R785 (C1523 at d = 5, mod-3 target rule) <- R776, R783, R784; F386 (strong C1523 false)
- Round 1746: R786 (pairing lemma: row replacement in a corank-r matrix; F4^* explanation of the mod-3 rule; cycle row-sum identity in data) <- R785, R784
- Round 1747: R787 (3-cycle lemma; C1524 false on single-repair forms; corank = nu in all data) <- R786, R772; F387
- Round 1748: R788 (pendant description of the left kernel: unique S subset of P(C) per 3-cycle, spanning) <- R787, R786
- Round 1749: R789 (pendant rule S = pendants u with u + c not in R_2; 4-cycle-only forms) <- R788, R787
- Round 1750: R790 (C1525e predicate: exact d = 4, all d = 5 data, fails at d = 6) <- R789; F388
- Round 1751: R791 (pendant trees: uniform selection rule w + parent outside R_2, all tests through d = 6) <- R790, R789
- Round 1752: R792 (vertex blocks and averaged second order for sparse polynomials, n = 6, 7) <- R764, R780, R781; item 117 (d)
- Round 1753: R793 (C1518d on dense low-degree polynomials, n = 6, 7) <- R792; WRITEUP Section 30 (R784 to R793)
- Round 1754: R794 (pendant trees on 4- and 5-cycles at d = 6, corank-2 forms) <- R791; Section 622 (item 117 summary)
- Round 1755: R795 (3-cycle row-sum lemma, proof; depth-0 case of C1525t) <- R787 (i), R788, R791
- Round 1756: R796 (pendant lemma: im M_u = span(u, c), B(u, pred) = 0, u + c is a pendant at pred(c); pendant walk) <- R795, R787 (i), R789
- Round 1757: R797 (walk lemma: cosets of pendants are segments of length <= 2 with one selected; C1526 (a) proved) <- R796, R795
- Round 1758: R798 (exact formula (1_C + 1_S) N = 1_Z_odd(C); depth-1 case of C1525t reduced to Z_odd empty) <- R795, R796, R797
- Round 1759: R799 (level 2 of the pendant tree: Z_odd(C) = L2, one arc from S, im M_w = span(w, s); depth 2 closes in all data) <- R798, R796
- Round 1760: R800 (depth-2 closure data; rank-3 witnesses outside the tree; native d = 6 search finds no native singular form) <- R799
- Round 1761: R801 (C1528 false: 20988 native singular forms at d = 4; zeroing equals deletion) <- R800; F389
- Round 1762: R802 (Krawtchouk formula for Q2 of symmetric functions; C1518d up to n = 40; sparse tests at n = 8) <- R792, R793
- Round 1763: R803 (direct-sum lemma: corank N(B prime + 1) = corank N(B prime), via R752) <- R752, R801; WRITEUP Section 31 (R794 to R803)
- Round 1764: R804 (4-cycles: independent, diagonals vanish, in-degree <= 1, row sum = pendant indicator; data) <- R795; Section 632 (item 118 summary)
- Round 1765: R805 (4-cycle row-sum lemma, proof: independence, images, explicit table, in-degree <= 1, row sum = 1_P(C)) <- R804, R795
- Round 1766: R806 (row-sum lemma for independent cycles of every length >= 4; all observed cycles shortest and independent) <- R805, R795
- Round 1767: R807 (span closure; dependent cycles reduce to long spanning cycles in lower dimension; exhaustive d <= 4: C1531 for L <= 5) <- R806, R805
- Round 1768: R808 (corank <= tau by unitriangular principal minors; tau = nu = corank with disjoint cycles in all data; conditional spanning theorem) <- R772, R794, R795 to R807
- Round 1769: R809 (in-neighbour lemma u2 = u + v; union-span closure; reduction to d <= 4; C1532 for pairs of 3-cycles) <- R808, R807
- Round 1770: R810 (direct sums: corank additive, cycles of the summands; F390 uniformity false) <- R803, R752, R808
- Round 1771: R811 (C1518d for symmetric f when N >= 2 + (8 D^2 / pi^2) ln(n^3 (k+4)); periodicity plus root-of-unity decay) <- R802
- Round 1772: R812 (C1532 for cycle pairs (3,3), (3,4), (4,4), (3,5) by linear algebra over F2) <- R809, R807
- Round 1773: R813 (independence of cycle points for L <= 8 by linear algebra; row-sum lemma for all cycles of length <= 8) <- R807, R806, R795; WRITEUP Section 32 (R804 to R813)
- Round 1774: R814 (C1532 for (4,5); partial (5,5)) <- R812, R813; Section 642 (item 119 summary)
- Round 1775: R815 (C1527 (i) proved: w + s in R_2 forces a second selected pendant hitting w) <- R796, R795, R799
- Round 1776: R816 (rows of level-2 nodes; depth-2 formula (1_C + 1_S + 1_T2) N = 1_Z3 up to one open case; closure in the exact d = 6 family) <- R815, R798, R799
- Round 1777: R817 (depth 3 at d = 7; tree rule closes; open case of R816 absent in the family) <- R816, R815, R791
- Round 1778: R818 (uniform induction step for C1533 under (I_k), (N_k); closes the open case of R816 under (I_2)) <- R817, R816, R815, R809, R799, R798
- Round 1779: R819 ((N_k) from independence of E(k); pairwise independence within a level; tests on all cycle classes and planted trees to depth 4) <- R818, R809
- Round 1780: R820 (C1535 proved: C + S independent, no dependent set of three or more nodes in a level; C1533 proved at every depth) <- R819, R818, R815, R809, R807, R796
- Round 1781: R821 (pendant trees on L-cycles; beta term of R796 (ii) handled; repairs R819 (i) at k = 2 and R820 (a)) <- R820, R819, R818, R813, R807, R806, R796, R795
- Round 1782: R822 (C1536 proved for 4 <= L <= 8; pendant-tree formula for every directed cycle of length 3 to 8 at every depth) <- R821, R813, R807, R806, R805, R798, R797
- Round 1783: R823 (spanning data for C1525e; write-up Section 33) <- R822, R808
- Round 1784: R824 (corank = nu = tau in all data) <- R823, R822, R808
- Round 1785: R825 (C1537 and C1525e reduced to C1532; cycle nodes never lie in other trees) <- R824, R822, R809, R808
- Round 1786: R826 (C1532 for all cycles of length <= 8; C1537 and C1525e for forms without cycles longer than 8) <- R825, R822, R813, R809, R808, R806
- Round 1787: R827 (uniform row step; all results of R818 to R826 hold under independence of cycle points; corank-one dependent cycles excluded up to L = 12) <- R826, R825, R822, R813, R807, R806
- Round 1788: R828 (corank-two dependent cycles excluded up to L = 8, sampled to 10; certificate structure) <- R827, R813, R807
- Round 1789: R829 (chord lemma: dependent cycles with independent shorter cycles are chordless, L <= 12) <- R828, R827, R826, R809
- Round 1790: R830 (window lemma; no dependent window of <= 9 consecutive nodes; C1538 for L = 9) <- R829, R827, R813, R807
- Round 1791: R831 (C1539, C1538 proved; unconditional left-kernel theorem for t = 2: disjoint independent cycles, corank = nu = tau, pendant-tree basis) <- R830, R829, R827, R826, R825, R822, R809, R807, R806
- Round 1792: R832 (repair criterion: one row per cycle, N' invertible iff the pairing matrix with the right kernel is invertible) <- R831, R825
- Round 1793: R833 (right kernel cycle-local: restriction lemma; C1540 reduced to C1541) <- R832, R831, R807
- Round 1794: R834 (C1541 (ii) in all data; (i) false, F393) <- R833, R832
- Round 1795: R835 (C1521, C1523 at t = 2 proved: retarget one node per cycle to its predecessor) <- R834, R833, R832, R831, R826, R806, R797
- Round 1796: R836 (C1500 at t = 2 for every normal form via R835, R773, R755; t = 3 data, F394) <- R835, R773, R755, R808
- Round 1797: R837 (C1543 at d <= 4 exhaustive with corank-many modifications; d = 5 data) <- R836, R773, R755
- Round 1798: R838 (k-row modification lemma; at t = 3 condition (a) never binding, (b) per fibre) <- R837, R832
- Round 1799: R839 (row-change identities; pushforward form C1545 prime) <- R838
- Round 1800: R840 (double counting: B(sum supp v, sum supp rho) != 0 implies C1545; normal form essential, F395) <- R839
- Round 1801: R841 (C1545 when some support fibre has M_x s != 0; remaining case s = 0) <- R840, R839
- Round 1802: R842 (quadratic test; all s = 0 forms covered in the data) <- R841
- Round 1803: R843 (C1544, C1545, C1546 fail at d = 5, F396; C1543 survives) <- R842, R837
- Round 1804: R844 (F396 form stored; C1543 on corank-4 forms; C1547 supported) <- R843, R838, R839
- Round 1805: R845 (off-support lemma: an off-support change moves the right kernel; exact criterion for mixed two-row repairs) <- R844, R838, R839
