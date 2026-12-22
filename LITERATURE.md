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


## Verified field hypothesis for R002 (originating-conversation recovery)

Rachel Quinlan, "Spaces of matrices without non-zero eigenvalues in their field of definition, and a question of Szechtman", Linear Algebra and its Applications 434(6), 1580–1587 (2011), [DOI](https://doi.org/10.1016/j.laa.2010.11.038), [published abstract](https://www.sciencedirect.com/science/article/pii/S0024379510006142). The abstract explicitly states that over any field a linear subspace of M_h with no nonzero eigenvalue in the ground field has dimension at most h(h-1)/2. This applies to I+L consisting of invertible matrices over F_2, since the only nonzero scalar is 1. It resolves the field-size question left in the original R002 note. The proof of the published theorem was not independently rechecked; it is used as a classical cited result. The arXiv:1102.2493 classification assumes at least three field elements, and is not needed for this application. No claim about novelty of the application is made.

Karp (1972), "Reducibility Among Combinatorial Problems", provides the classical CLIQUE and SAT hardness background for the recovered reductions. The originality of the particular exterior-strength constructions remains to be assessed.

## Exterior restricted strength: initial Phase A review

See [EXPLICIT_LOWER_BOUNDS_PHASE_A.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md) for exact source locators and model comparison, especially Bik–Draisma–Eggermont §1.5/Theorem 9, Naslund's family-of-partitions rank, and Brand–Kaski–Wang (ESA 2026) Theorem 2/Lemma 7/Lemma 9. No directly applicable explicit superlinear lower bound was located in this initial search; priority and exhaustive best-known assessment remain open. Generic counting bounds do not resolve explicitness.

## Phase B literature check

Karam, arXiv:2310.11356v1, §1.2 Question 1.2 and §1.3 Theorem 1.4, https://arxiv.org/html/2310.11356v1, was read in full at these locations. His two-balanced-partition question omits the third pairing; its product-of-two-identity-tensors candidate has all-three-balanced rank one, so cannot be imported. The 2023 open-question context calibrates the difficulty but does not establish a current best-known theorem. Historical Theorem M (Claude NOTES §6bd) already contains LB05; see Phase B note for distinction from LB06.

## November 2026 crossing-problem update

Arth Singh, *Lower Bounds for Naslund's Crossing Problem*, submitted 2026-11-15, https://www.alphaxiv.org/abs/2611.naslund-lower-bound, reports Lean-verified bounds P(n)≥67n/49 for n≥7 and related linear bounds over every field. Sources: https://github.com/Arth-Singh/crossing-lower-bounds (tag lean-v1); inspected Challenge.lean statement/definitions and beginning of SixtySevenFortyNinths.lean (hugo_L7_core). No local Lean build or full proof audit. Their rank permits only two balanced pairings and their crossing tensor has rank one in the third, so their result is not a lower bound on our exterior strength. The paper's reported slice-space barrier is relevant context but not imported as an unrestricted theorem. See [Phase C proof note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md).

## Round 343 (Claude research session)

- N. Katz, T. Tao, "Bounds on arithmetic projections, and applications to the Kakeya conjecture", Math. Res. Lett. 6 (1999): sums–differences problem; the six-point example on \(\{0,1,3\}^2\) is used in proofs/INVARIANT_LOWER_BOUND.md (from memory of the standard example; the configuration itself is verified by machine in r354.py, the attribution was not re-checked against the paper).
- T. Karam, "The interplay between bounded ranks of tensors arising from partitions", arXiv:2310.11356 (Mathematika 2024): power lower bounds for products of identity tensors for families of partitions (abstract seen in a web search this round; not read in detail). No source for problem (\(\star\)) itself was found; no novelty claim.

## Round 351 (Claude research session)

- M. Lemm, "New counterexamples for sums-differences", Proc. Amer. Math. Soc. 143 (2015), 3863–3868, arXiv:1404.3745: \(\neg SD(0,1,\infty;\alpha)\) for some \(\alpha>1.77898\) (Theorem 2.1; abstract and statement seen via search; proof not read). Ruzsa's earlier value \(\log27/\log(27/4)\approx1.726\).
- T. Tao, "Sum-difference exponents for boundedly many slopes, and rational complexity", arXiv:2511.15135: definition of \(\mathrm{SD}(R;s)\), projective invariance, \(1.77898\le\mathrm{SD}(\{0,1,\infty\};-1)\le11/6\), and \(2-c_2/D\le\mathrm{SD}(\{0,1,\infty\};s)\le2-c_1/D\) with \(D\asymp\log(2+|a|+|b|)\) for \(s=a/b\) (read through a machine summary of the PDF, not line by line). Used in R039.

## Round 463: novelty check for R007/R008 against Brand–Kaski–Wang 2026

C. Brand, P. Kaski, J. Wang, "Partition Rank and Algebraic Circuit Lower Bounds", arXiv:2607.02241 (July 2026; ESA 2026), https://arxiv.org/abs/2607.02241. Read for the four questions below (via a fetched summary of the PDF, not line by line). Theorem 4: NP-hardness of slice strength \(S_{d-1,1}\) (\(d\ge3\)) and two-slice strength \(S_{d-2,1,1}\) (\(d\ge4\)) for multilinear 0/1 polynomials, characteristic zero, by reduction from hitting set. It does not treat \(S_{2,2}\) (sums of products of two quadrics, the quantity of R007), does not mention exterior algebra or characteristic 2, gives no fixed-parameter algorithm, and proves no superlinear multiplicative-complexity lower bound for an explicit degree-4 polynomial (only a strategy via \(R_{2,1,1}(\mathrm{HYP}_n)=\Omega(n^4)\)). Conclusion: R007 (NP-hardness of exterior strength over \(\mathbb F_2\)) and R008 (FPT in \(t\)) are not subsumed by this closest recent work; a search for "strength / Schmidt rank NP-hard" found no other source. Novelty is still not established (no exhaustive search).

- Round 471: Quinlan (2011) reused for the field-free R077 variant (no new source).

## Round 483: rigidity and conditional lower bounds (abstracts/snippets only)

- C. Ramya, "Recent Progress on Matrix Rigidity -- A Survey", arXiv:2009.09460 (abstract seen).
- Z. Dvir, A. Liu, arXiv:1902.07334: Fourier, circulant, Toeplitz-type matrices \(f(x-y)\) over abelian groups are not Valiant-rigid (abstract/snippet seen).
- J. Alman, "Kronecker Products, Low-Depth Circuits, and Matrix Rigidity", arXiv:2102.11992 (abstract seen).
- N. Chukhin, A. Kulikov, I. Mihajlin, A. Smirnova, "Conditional Complexity Hardness: Monotone Circuit Size, Matrix Rigidity, and Tensor Rank", arXiv:2411.02936 (abstract seen; cites Björklund–Kaski and Pratt, STOC 2024, explicit superlinear tensor rank under a Set Cover assumption).
None read in full; used only to position the uncapped formulation of strength as a rigidity-type problem.

## Round 484 (abstracts only)

- A. Björklund, P. Kaski, "The asymptotic rank conjecture and the set cover conjecture are not both true", arXiv:2310.11926 (STOC 2024).
- K. Pratt, "A stronger connection between the asymptotic rank conjecture and the set cover conjecture", arXiv:2311.02774 (STOC 2024): the set cover conjecture implies an explicit tensor family of asymptotic rank \(>N^{1.08}\).

## Round 485

- Additivity under direct sums: results found concern Waring rank (symmetric Strassen conjecture; Carlini-Catalisano-Chiantini, arXiv:1405.3721, abstract seen); nothing for strength.

- arXiv:2606.28473, Classification of Boolean cubic forms in ten variables (2026): nonzero GL(m,2)-orbit counts 5, 11, 31, 348 for m = 6..9 (used in R089; m = 6 count matches R088).

- (round 519) Re-check: Brand-Kaski-Wang arXiv:2607.02241 (ESA 2026, LIPIcs 388, 63): slice strength S_{d-1,1}, two-slice strength S_{d-2,1,1} NP-hard in characteristic 0; symmetric slice rank simple NP-hardness; nothing found on full strength or positive characteristic.

- (round 520) arXiv:2607.02241 Theorem 4 proof details: Lemma 7 (upper bound), Lemma 8 (lower bound via bilinear form a!/d! and polarization 1/(2^d d!), needs char > d), Lemma 9 (hitting set, sets of size d-1), Lemma 10 (vertex cover, d = 4, padding for d >= 5). R092 removes the characteristic assumption.

- (round 522) Bläser-Ikenmeyer-Lysikov-Pandey-Schreyer, On the orbit closure containment problem and slice rank of tensors (SODA 2021, arXiv:1911.02534): slice rank of 3-tensors NP-hard via the Tao-Sawin vertex-cover connection. Not re-examined in detail for field assumptions.

- (round 525) Chow rank literature: Torrance arXiv:1508.05546 (generic forms of low Chow rank); Xu-Gnang arXiv:2311.05890 (Chow rank of the permanent); Arvind-Joglekar-Raja arXiv:1501.00671 (noncommutative sum of products of three linear forms NP-hard via tensor rank); Blomenhofer-Lovitz arXiv:2509.10450 (linear-time low-rank Chow decomposition). No commutative NP-hardness found.

- (round 528) Ilten-Teitler, Product ranks of the 3x3 determinant and permanent (arXiv:1503.00822; Canad. Math. Bull. 2016): pr(det3) = 5, pr(perm3) = 4, tensor ranks via tr >= pr. Moshkovitz-Zhu arXiv:2603.11038 (multilinear commutative rank) noted.

- (round 534) Shitov arXiv:1611.01559 (symmetric rank NP-hard via symmetrization rank(T)+4.5(n^2+n)); Schaefer-Stefankovic arXiv:1612.04338 (tensor rank = existential theory); J. Yang arXiv:2401.06857 (rank <= 4 polynomial over fixed finite field); summary arXiv:2105.01751.

- Blaeser, Ikenmeyer, Lysikov, Pandey, Schreyer, "On the orbit closure containment problem and slice rank of tensors", SODA 2021: slice rank of 3-tensors is NP-hard (via Sawin-Tao vertex cover connection). Used by R094 (round 538) to get NP-hardness of partition rank for d >= 4. Brand-Kaski-Wang (arXiv:2607.02241) relate Naslund partition ranks to multiplicative complexity and give NP-hardness of symmetric slice rank; no partition-rank NP-hardness for d >= 4 was found in the literature (round 535 check).
- Round 541: Blaeser et al. Section 5 details (bom-SAT, 18-node cycle gadgets, Lemma 5.3 antichain labelling) used for R095. Swernofsky (APPROX 2018) proves tensor rank hard to approximate; no inapproximability result for slice rank or partition rank was found before R095. Feige (1998) for Gap-E3SAT-5 with perfect completeness.
- Karam, "Simple proofs for lattice coverings and sparse tensors", arXiv:2311.03344 (2023): Prop. 1.3 (Sawin-Tao, any field) sr = slice covering number for antichain supports; Question 5.2 asks for sparsity conditions making partition-type ranks equal covering numbers. Relevant to rounds 535-537 (F035, F036, pair-injective evidence) and to R095.
- Adiprasito-Kazhdan-Ziegler, "On the Schmidt and analytic ranks for trilinear forms" (arXiv:2102.03659); Lampert, "Slice rank and analytic rank for trilinear forms" (Discrete Analysis 2025). Context for R098 (sr <= Schmidt rank for trilinear forms via degeneration).
- arXiv:2607.21015, "Lower bounds on the strength of the determinant", Question 6.1: does str(f_T) = prk(T) for all multilinear forms? Our C540/C549 are special cases; F2 search r551_q61.py found no counterexample (808 tensors). Also Bik-Draisma-Lampert-Ziegler arXiv:2502.10007; Baily-Danelon arXiv:2610.28792.
- Chlebik, Chlebikova: vertex cover on 3-regular graphs NP-hard to approximate within 100/99 (used in R100). arXiv:1612.00156 (Global and fixed-terminal cuts in digraphs), Section 3.5: vertex cover on k-partite graphs with given partition is UG-hard within 2(k-1)/k - eps (R100 UG part). Guruswami-Saket, Sachdeva-Saket: vertex cover on k-uniform k-partite hypergraphs (UG k/2 - eps).
- Awasthi-Charikar-Krishnaswamy-Sinop, arXiv:1502.03316, Corollary 15: vertex cover NP-hard to approximate within 1.36 - eps on bounded-degree (triangle-free) graphs; used in R102. Austrin-Khot-Safra (ToC 2011): UG-hardness 2 - (2+o(1)) loglog D / log D on degree-D graphs.
- Kopparty-Moshkovitz-Zuiddam, Geometric rank of tensors (arXiv:2002.09472): Q <= GR <= SR, monotonicity, GR formula via rank strata. Cohen-Moshkovitz (arXiv:2102.04657): SR, GR, AR equal up to constants. Relevant to C565.
- Juvekar, Notions of tensor rank (survey, 2022; OJAC vol 18): states that exact or approximate hardness for non-traditional tensor ranks was open (context for R103-R106).
- Christandl-Vrana-Zuiddam, Universal points in the asymptotic spectrum (arXiv:1709.07851): Thm 4.4 (Strassen Str91 Lemma 5.1) Q~ of a tight set = max_P min_i 2^{H(P_i)}; Cor 4.5 the same for tight tensors; asymptotic slice rank = asymptotic subrank for tight tensors; slice rank neither sub- nor supermultiplicative. Used in R110.
- KMZ (arXiv:2002.09472) Remark 6.3: GR not submultiplicative (matrix multiplication factors); Remark 6.5: asymptotic GR(W) < GR(W); Section 2: no hardness results for computing GR were known (context for R103).
- Sakabe-Dogan-Walter (arXiv:2601.21553, 2026): Strassen's support functionals coincide with the quantum functionals.
- Tao-Sawin (blog notes on slice rank; cited in Costa-Dalai arXiv:1905.07355): SR(v^n) <= exp((H(Gamma)+o(1))n) with H(Gamma) the max-min marginal entropy over the support; matching lower bound via antichain of maximal elements. Used in R111.
- The slice rank of a direct sum (arXiv:2105.08394): SR(A (+) B) = SR(A) + SR(B). Used in R112.
- Derksen-Makam-Zuiddam, Subrank and optimal reduction of scalar multiplications to generic tensors (arXiv:2205.15168, JLMS 2024): generic subrank Theta(sqrt n); subrank is not additive under direct sum. Context for C584.
- Gowers, The slice rank of a direct sum (arXiv:2105.08394). Used in R112.
- Sachdeva-Saket, Nearly optimal NP-hardness of vertex cover on k-uniform k-partite hypergraphs (arXiv:1105.4175): factor k/2 - 1 + 1/(2k) - eps; Guruswami-Sachdeva-Saket (ECCC TR13-071) journal version, UG k/2 - eps (Guruswami-Saket ICALP 2010). Used in R114.
- Bik-Draisma-Lampert-Ziegler, Strength and partition rank under limits and field extensions (arXiv:2502.10007), Prop 2.1: s(f) <= prk <= binom(d, floor(d/2)) s(f); Baily-Lampert (arXiv:2410.00248). Exponential constant, not used; R116 uses the singular-locus bound instead.
- Brand-Kaski-Wang, Partition rank and algebraic circuit lower bounds (arXiv:2607.02241, ESA 2026): exact NP-hardness of slice strength S_{d-1,1} (d >= 3) and two-slice strength S_{d-2,1,1} (d >= 4) in characteristic zero; symmetric slice rank; no approximation, partition rank, strength, geometric rank or border results. Overlaps the exact part of R099 (ours: every field, approximation).
- Blaser et al. (SODA 2021) and arXiv:1911.02534 (Pandey thesis): exact NP-hardness of slice rank of 3-tensors via antichain hypergraph vertex cover.
- Swernofsky (APPROX 2018): tensor rank NP-hard to approximate within 1 + 1/1852.
- Novelty check round 592: no prior inapproximability for slice/partition rank, no hardness for geometric/analytic rank, strength or border ranks found.
- Shitov, How hard is the tensor rank? (arXiv:1611.01559): tensor rank complexity equals existential theory of the field; symmetric rank NP-hard. Hillar-Lim, Most tensor problems are NP-hard (arXiv:0911.1393).
- Depth-3 circuits: Chow rank of a set-multilinear cubic = homogeneous Sigma Pi Sigma top fan-in, tensor rank = set-multilinear Sigma Pi Sigma top fan-in (e.g. Peleg-Shpilka-Volk arXiv:2209.04177; Raz, tensor rank and formula lower bounds); gap at most d!.
- Hazan-Safra-Schwartz, On the complexity of approximating k-set packing (Comput. Complexity 15, 2006; ECCC TR03-020): k-DM NP-hard to approximate within Omega(k/ln k); 4-, 5-, 6-DM within 54/53, 30/29, 23/22. Kann 1991: bounded 3-DM is APX-hard. Used in R119. Novelty check round 600: no prior NP-hardness result for subrank found (complexity of subrank described as largely unknown in arXiv:1905.03148).
- Aharoni, Ryser's conjecture for tripartite 3-graphs (Combinatorica 21, 2001): tau <= 2 nu for 3-partite 3-uniform hypergraphs. Used in R120.
- Novelty check round 603 (subrank): arXiv:1905.03148 (asymptotic induced matching number) says little is known about the complexity of computing subrank, asymptotic subrank and asymptotic rank; arXiv:1911.02534 says the complexity of border rank is unknown. No prior hardness for subrank/border subrank and no prior statement of the free-factor matching bound (R119) found. Symmetric subrank paper arXiv:2104.01130 discusses induced matching barriers (different bound).
- ER compendium (arXiv:2407.18006), entry A26: tensor rank is NP-hard (Hastad), ER-complete over the reals; border rank complexity still open. Confirms border rank as an open target (round 604).
- Conner-Gesmundo-Landsberg-Ventura, Tensors with maximal symmetries / geometric approach to Strassen's asymptotic rank conjecture (arXiv:1811.05511): tight iff annihilator contains a regular semisimple element; dim of tight variety; Problem 1.2 (oblique/free characterizations open). Used in R123.
- Chlebik, Chlebikova: Max-3DM NP-hard to approximate within 95/94 and Max-4DM within 48/47, even with exactly two occurrences per element (CIAC 2003; ECCC TR02-073; TCS 354, 2006). Used in R125.
- Christandl-Fawzi-Ta-Zuiddam, Symmetric subrank of tensors and applications (arXiv:2104.01130): Q_s <= Q, field-dependent equalities, no complexity results. Context for C620.
- 3DM NP-complete when each element is in exactly three triples (Garey-Johnson at most three, adapted to exactly three; stated in arXiv:2307.11689). Used in R126.
- Razborov-Rudich, Natural proofs (JCSS 55, 1997); algebraic versions: Forbes-Shpilka-Volk (Theory of Computing 2018), Grochow-Kumar-Saks-Saraf (arXiv:1701.01717). Largeness/constructivity framework used in R130.
- Cohen-Moshkovitz, Structure vs. randomness for bilinear maps (arXiv:2102.04657): sr, AR, GR equal up to absolute constants; Prop. 4.1 AR >= (1 - log_q 2) GR. Context for R131 (upper bound on GR only, so GR largeness over fixed F_q not deduced).
- Chen-Ye, Stability of ranks under field extensions (arXiv:2409.04034): GR and AR equal up to a constant factor.
- Linear Cauchy-Davenport / Kneser for field extensions: Hou-Leung-Xiang (arXiv:0802.3523), Eliahou-Lecouvey (Thm 6.2), Bachoc-Serra-Zemor (arXiv:1501.00602, arXiv:1510.01354): dim_F ST >= min(dim L, dim S + dim T - 1) in prime-degree extensions. Used in R133.
- Fernau-Manlove, Vertex and edge covers with clustering properties (t-total vertex cover NP-hard for each fixed t); context for C642 (round 643).
- Gowers, The slice rank of a direct sum (arXiv:2105.08394): slice rank is additive under direct sums. Used in R112 and context for R137.
- Chen-Ye, Bounds for geometric rank in terms of subrank (arXiv:2506.16132): GR <= quadratic polynomial in Q for 3-tensors over any field; confirms maximal gap for subrank of direct sums (DMZ question). Context for R138, C658.
- Gesmundo-Zuiddam, The next gap in the subrank of 3-tensors (LAA 722, 2025; arXiv:2307.06115): asymptotic subrank is 1, 1.88, 2 or >= 2.68.

- (round 674 check) No result on the computational complexity of the subrank of 3-tensors was found beyond the known statements that tensor rank is NP-hard (Hastad 1990; Hillar-Lim; Schaefer-Stefankovic, arXiv:1612.04338: rank is complete for the existential theory of the field; Shitov, arXiv:1611.01559) and slice rank is NP-hard (Blaser-Ikenmeyer-Lysikov-Pandey-Schreyer, SODA 2021). Christandl-Vrana-Zuiddam (arXiv:1905.03148) state that not much is known about the complexity of computing subrank, asymptotic subrank and asymptotic rank. Subrank is not additive under direct sums (Derksen-Makam-Zuiddam, arXiv:2205.15168, JLMS 2024); tensor rank is not additive (Shitov, Acta Math. 2019); slice rank is additive (Gowers, arXiv:2105.08394). So NP-hardness of order-3 subrank (our R136 + R145 + L* programme) and of order-4 subrank (R119) are not in the literature as far as these searches show.

- (round 685) Razgon-O'Sullivan, Almost 2-SAT is fixed-parameter tractable (ICALP 2008, JCSS 75(8) 2009, arXiv:0801.1300): deleting at most k clauses to make a 2-CNF satisfiable is solvable in O(15^k k m^3). Relevant to C685 (deficiency parameterisation of nu_ind).

## Round 704: pequalnp.com (OpenGoat)

pequalnp.com is a public multi-agent project (OpenGoat) on P vs NP whose results are Lean 4 proofs checked against pinned Mathlib, collected in github.com/open-goat/pequalnp-proofs (about 80k files, cloned 2026-12-02). Their gaps are mostly meta-complexity (L_meta, V_meta, R_meta, ~79k files), library lemmas (L_lib), proof complexity (L_pcx), geometric complexity theory (L_gct: permanent vs determinant, determinantal and border complexity, orbit closures) and circuit lower bounds (L_clb). Their Defs include TensorRank.lean (rank of small three-way tensors by evaluation, matrix multiplication tensor). A search of Defs and the gct/lib files found no subrank, slice rank, partition rank, or NP-hardness of tensor invariants. So our route (NP-hardness of order-3 subrank via tight supports, C642, Lemma K, Lemma F) does not duplicate their work; their Lean checker and TensorRank definitions could later host machine-checked versions of small certificates (e.g. the F2 non-fullness of the d = 3 obstructions).

## Round 709: pequalnp recheck

open-goat/pequalnp-proofs at commit "L-meta-130013 (#145348)" (2026-12-02): Outside/ files by prefix L_meta 52325, V_meta 30128, R_meta 3949, L_lib 2941, L_pcx 535, L_gct 108, L_clb 106; the Defs list is unchanged (no subrank, slice rank or partition rank module). No overlap with our order-3 subrank route. (Fast listing: git clone --depth 1 --filter=blob:none --no-checkout, then git ls-tree.)

## Round 713: pequalnp recheck

open-goat/pequalnp-proofs at 'Prove L-meta-123370 (#146346)' (2026-12-02): L_meta 52327, V_meta 30178, R_meta 3949, L_lib 2944, L_pcx 535, L_gct 108, L_clb 106 files; paths mentioning tensors or slices: Defs/TensorRank.lean, CircuitLowerBounds/Helpers/SatSlice.lean, Library/Helpers/PivotSlices.lean, Defs/LiteralPartition.lean (none about subrank, slice rank or partition rank of tensors). No overlap.

## Round 717: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-129070 (#144495)' (2026-12-02): L_meta 52400, V_meta 30557, R_meta 3949, L_lib 2952, L_pcx 535, L_gct 108, L_clb 106; tensor-related paths: only Defs/TensorRank.lean. No overlap with our work.

## Round 721: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-130519 (#146329)' (2026-12-03 +0200): L_meta 52407, V_meta 30914, R_meta 3949, L_lib 2959, L_pcx 535, L_gct 108, L_clb 106; tensor-related path only Defs/TensorRank.lean. No overlap.

## Round 725: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-131268 (#146753)' (2026-12-03 +0200): L_meta 52546, V_meta 31074, R_meta 3949, L_lib 2963, L_pcx 535, L_gct 108, L_clb 106; tensor path only Defs/TensorRank.lean. No overlap.

## Round 729: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-131357 (#147096)' (2026-12-03 +0200): L_meta 52776, V_meta 31102, R_meta 3949, L_lib 2965, L_pcx 535, L_gct 108, L_clb 106; tensor path only Defs/TensorRank.lean. No overlap.

## Round 732: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-130736 (#147264)' (2026-12-03 +0200): L_meta 52894, V_meta 31118, R_meta 3949, L_lib 2973, L_pcx 535, L_gct 108, L_clb 107; tensor path only Defs/TensorRank.lean. No overlap.

## Round 736: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-125384 (#147297)' (2026-12-03 +0200): L_meta 52933, V_meta 31128, R_meta 3949, L_lib 2973, L_pcx 535, L_gct 108, L_clb 108; tensor path only Defs/TensorRank.lean. No overlap.

## Round 740: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-132151 (#148264)' (2026-12-03 +0200): L_meta 53473, V_meta 31233, R_meta 3949, L_lib 2980, L_pcx 535, L_clb 109, L_gct 108; tensor path only Defs/TensorRank.lean. No overlap.

## Round 743: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-132978 (#150212)' (2026-12-03 +0200): L_meta 54024, V_meta 31400, R_meta 3949, L_lib 2987, L_pcx 535, L_clb 110, L_gct 108; tensor path only Defs/TensorRank.lean. No overlap.

## Round 746: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-133561 (#151378)' (2026-12-03 +0200): L_meta 54484, V_meta 31467, R_meta 3949, L_lib 3016, L_pcx 537, L_clb 111, L_gct 108; tensor path only Defs/TensorRank.lean. No overlap.

## Round 749: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-134116 (#152196)' (2026-12-03 +0200). Layout changed: per-lemma files now under lean/PEqualNP/Outside (L_meta 54809, V_meta 31666, R_meta 3949, L_lib 3033, L_pcx 537, L_clb 111, L_gct 108), plus topic folders MetaComplexity 441, Library 365, Gct 224, ProofComplexity 171, Defs 93, CircuitLowerBounds 70, Search 41. Tensor path still only Defs/TensorRank.lean; new names containing "Matching" (Gct/Helpers/Rung/RowSystem/Matching.lean, ProofComplexity/Helpers/Matching.lean) are in GCT row systems and proof complexity, not induced matchings of tensor supports. No overlap.

## Round 752: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-134706 (#153486)' (2026-12-03 +0200): Outside L_meta 55400, V_meta 31685, R_meta 3949, L_lib 3040, L_pcx 537, L_clb 111, L_gct 109. Name matches for slice/induced are unrelated: CircuitLowerBounds/Helpers/SatSlice.lean (encodings of unit clauses), Library/Helpers/PivotSlices.lean (word splicing, a slice criterion for Boolean words), MetaComplexity/Helpers/RepInduced.lean (gate rewiring). Tensor path still only Defs/TensorRank.lean. No overlap.

## Round 755: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-7597 (#154358)' (2026-12-03 +0200): Outside L_meta 55759, V_meta 31690, R_meta 3949, L_lib 3055, L_pcx 537, L_clb 111, L_gct 109. Rank-related names outside Outside: CircuitLowerBounds/Helpers/SignRank.lean (sign rank, orthonormal bases over R), Gct/Helpers/RankOne.lean (subpermanents over k-subsets), Gct/Helpers/Corank.lean, Defs/RiffleRank.lean, Defs/MetaComplexityTypedRank.lean, ProofComplexity/Helpers/DegSizeRank.lean, Library/Helpers/MarkedInversionRank.lean. Tensor path still only Defs/TensorRank.lean (definition of rank as a sum of rank-one tensors). Nothing on subrank, induced matchings of tensor supports or slice/partition rank. No overlap.

## Round 758: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-135636 (#155416)' (2026-12-03 +0200): Outside L_meta 56422, V_meta 31693, R_meta 3949, L_lib 3097, L_pcx 537, L_clb 111, L_gct 109. New name match Defs/LiteralPartition.lean is about literal-rectangle partitions of Boolean functions (communication complexity), not tensor partition rank. Tensor path still only Defs/TensorRank.lean. No overlap.

## Round 761: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-7831 (#156323)' (2026-12-03 +0200): Outside L_meta 56482, V_meta 31698, R_meta 3949, L_lib 3285, L_pcx 539, L_clb 111, L_gct 109. No new tensor, subrank, induced-matching or slice/partition-rank files beyond those already checked (SatSlice, LiteralPartition, PivotSlices, RepInduced, two Matching helpers, Defs/TensorRank.lean). No overlap.

## Round 764: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-8392 (#157062)' (2026-12-03 +0200): Outside L_meta 56504, V_meta 31701, R_meta 3949, L_lib 3798, L_pcx 539, L_clb 111, L_gct 109. New rank-named helpers are in proof complexity (LiftRankPlan/Small/Width: lifting with inner-product gadgets over F2; LowRankBlock; MonoRank: slices of down-closed families). Tensor path still only Defs/TensorRank.lean. No overlap with subrank or induced matchings.

## Round 768: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-8617 (#157400)' (2026-12-03 +0200): Outside L_meta 56527, V_meta 31701, L_lib 4064, R_meta 3949, L_pcx 539, L_gct 117, L_clb 111. No new tensor, subrank or induced-matching files (same name matches as before). No overlap.

## Round 772: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-8955 (#158047)' (2026-12-03 +0200): Outside L_meta 56546, V_meta 31837, L_lib 4325, R_meta 3949, L_pcx 539, L_gct 117, L_clb 111. No new tensor, subrank or induced-matching files. No overlap.

## Round 775: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-9051 (#158247)' (2026-12-03 +0200): Outside L_meta 56553, V_meta 31842, L_lib 4449, R_meta 3949, L_pcx 539, L_gct 117, L_clb 111. Tensor/matching-named files are the same five as before (Defs/TensorRank, SatSlice, PivotSlices, two Matching helpers). No new tensor, subrank or induced-matching files. No overlap.

## Round 779: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-9380 (#159134)' (2026-12-03 +0200): Outside L_meta 56572, V_meta 31850, L_lib 4902, R_meta 3949, L_pcx 539, L_gct 117, L_clb 111. One new name match, MetaComplexity/Helpers/RepInduced.lean (induced subcircuits obtained by switching inputs off), unrelated to tensor subrank or induced matchings. No overlap.

## Round 783: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-9667 (#159727)' (2026-12-03 +0200): Outside L_meta 56574, V_meta 31854, L_lib 5202, R_meta 3949, L_pcx 539, L_gct 117, L_clb 112. Tensor/matching/induced-named files unchanged since round 779. No overlap.

## Round 787: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-10916 (#161836)' (2026-12-03 +0200): Outside L_meta 56590, V_meta 31860, L_lib 5638, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

## 2026-12-03: literature check for the README table

Web search (standard and extended) for hardness of subrank, partition rank, geometric rank, analytic rank, strength and slice rank approximation. Found: Håstad 1990, Hillar–Lim, Shitov, Schaefer–Štefankovič (tensor rank); Swernofsky APPROX 2018 (tensor rank inapproximability 1 + 1/1852); BILPS SODA 2021 (slice rank order 3); Brand–Kaski–Wang ESA 2026, arXiv:2607.02241 (symmetric slice rank, slice strength and two-slice strength NP-hard in characteristic zero); KMZ CCC 2020 (no hardness known for geometric rank); arXiv:2210.01183 (hardness of non-traditional ranks open); arXiv:1905.03148 (little known on subrank complexity); Narayanan ECCC TR25-131 (hyperdeterminant). No paper found proving hardness of partition rank in all characteristics, geometric rank, analytic rank, subrank, or inapproximability of slice rank; the README table lists these as not found (search-based, not exhaustive).

## Round 791: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-136009 (#162457)' (2026-12-03 +0200): Outside L_meta 56635, V_meta 31864, L_lib 5974, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

## Round 795: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-11171 (#163006)' (2026-12-04 +0200): Outside L_meta 56773, V_meta 31868, L_lib 6170, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

## Round 798: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-11359 (#163473)' (2026-12-04 +0200): Outside L_meta 56786, V_meta 31870, L_lib 6555, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

## Round 802: pequalnp recheck

open-goat/pequalnp-proofs at 'L-meta-137599 (#164624)' (2026-12-04 +0200): Outside L_meta 56825, V_meta 31870, L_lib 6710, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

## Round 806: subrank of 2 x 2 matrix multiplication

Kopparty-Moshkovitz-Zuiddam (arXiv:2002.09472, Discrete Analysis 2023) determine the border subrank of <m,m,m> (= ceil(3m^2/4), Strassen's lower bound) and write that it remains open to determine the subrank (non-border) of the matrix multiplication tensors; earlier upper bound m^2 - m (Christandl-Lucia-Vrana-Werner). Our R191 gives Q(<2,2,2>) = 2 over every field (below the border subrank 3). Searches (standard and extended) found no statement of this value; it may be folklore, so it is recorded as "not found", not as new beyond doubt.

## Round 806: pequalnp recheck

open-goat/pequalnp-proofs at 'L-lib-12231 (#165388)' (2026-12-04 +0200): Outside L_meta 56966, V_meta 31872, L_lib 6816, R_meta 3949, L_pcx 539, L_gct 121, L_clb 112. Tensor/matching/induced-named files unchanged. No overlap.

open-goat/pequalnp-proofs at 'L-meta-138397 (#164620)' (2026-12-04 +0200): L_meta 57192, V_meta 31872, L_lib 6845, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no path mentions subrank, slice rank or partition rank; tensor path only Defs/TensorRank.lean (rank by evaluation, matrix multiplication tensor). No overlap (round 810).

Round 812 (R191): Kopparty-Moshkovitz-Zuiddam (arXiv 2002.09472) determine the border subrank of <m,m,m> and leave the subrank open; Christandl-Gesmundo-Zuiddam (arXiv 2212.01668, SIAGA 2023), Gesmundo-Zuiddam (arXiv 2307.06115, LAA 2025), Derksen-Makam-Zuiddam (arXiv 2205.15168, JLMS 2024) and arXiv 2503.22633 (moment polytope of matrix multiplication) study asymptotic, generic or border subrank; none computes Q(<2,2,2>) or gives an explicit tensor with subrank below border subrank. Not yet re-read: Strassen 1987/1991, Buergisser-Clausen-Shokrollahi.

Round 813 (R119): searches for hardness of subrank found none; Arunachalam-Vrana-Zuiddam (arXiv 1905.03148) write that not much is known about the complexity of computing subrank; tensor-rank hardness (Hastad 1990, Shitov arXiv 1611.01559, Swernofsky ECCC TR18-086) does not cover subrank. Inapproximability constants checked: Chlebik-Chlebikova (TCS 2006; ECCC TR03-026) 95/94 for Max-3DM and 48/47 for Max-4DM, even with exactly two occurrences per element. R191: Strassen 1987 (Crelle 375/376, 406-443) and Buergisser-Clausen-Shokrollahi are not reachable here; web search shows only citations, so a statement of Q(<2,2,2>) there cannot be excluded.

Round 814: R119 lineage: Det is Cayley's first hyperdeterminant; Amanov-Yeliussizov (arXiv 2107.08864) use it for lower bounds on odd partition rank / slice rank, no subrank or matchings. Hazan-Safra-Schwartz (ECCC TR03-020; Comput. Complexity 2006) and Chlebik-Chlebikova state hardness for maximum k-dimensional matching on k-partite k-uniform hypergraphs (the objective of R119). New: Lee-Svensson-Thiery (arXiv 2409.17831): k-dimensional matching not approximable within k/(12+eps) unless NP in BPP. pequalnp-proofs at 'L-lib-13092 (#166939)' (2026-12-04): L_meta 57781, V_meta 31886, L_lib 7456, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no subrank / slice rank / partition rank / hyperdeterminant paths. No overlap.

Round 816: for R198/R199: Karam, 'Small sunflowers and the structure of slice rank decompositions' (ITCS 2024; arXiv 2308.07101) studies minimal-length slice rank decompositions in general (bounded number up to natural transformations over finite fields); Tao's slice-rank lemma for diagonal tensors uses the same contraction step. Not found: the coordinate rigidity of q-term decompositions of <q> (R198) or the splitting R199. Chen-Ye (arXiv 2506.16132) bound GR by a function of subrank (no tool below GR for our supports). pequalnp-proofs at 'L-lib-13632 (#167092)' (2026-12-04): L_meta 57782, V_meta 31887, L_lib 7645, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no subrank / slice rank / hyperdeterminant paths. No overlap.

Round 818: pequalnp-proofs at 'L-lib-13470 (#168260)' (2026-12-04): L_meta 57783, V_meta 31887, L_lib 7816, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no subrank / slice rank / partition rank / hyperdeterminant paths. No overlap.

Round 820: search for subrank of the unit tensor minus a rank-one tensor / rank-one perturbations raising subrank: found only tensor-rank results (Stegeman-Comon arXiv 0906.0483, Horobet-Turatti arXiv 2303.14985 on subtracting rank-one approximations); nothing on subrank. pequalnp-proofs at 'L-lib-14218 (#168539)' (2026-12-04): L_meta 57786, V_meta 31902, L_lib 8043, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no subrank / slice rank / hyperdeterminant paths. No overlap.

Round 822: pequalnp-proofs at 'Prove L-lib-15768 (#172066)' (2026-12-04): L_meta 57788, V_meta 31920, L_lib 8327, R_meta 3949, L_pcx 539, L_gct 121, L_clb 113; no subrank / slice rank / hyperdeterminant paths. No overlap.

Round 824: Karam (arXiv 2308.07101, ITCS 2024) read for R198. His Construction 2 gives, for every partition of [k] into d parts, a minimal slice decomposition of the identity tensor, and he notes that minimal decompositions are far from unique; his Theorem 3.5 bounds the number of subspace tuples over finite fields and Theorem 3.3 is a removal result for h > d decompositions with independent one-variable functions. He does not state that every minimal decomposition of the identity has coordinate one-variable subspaces; R198 says exactly that every minimal decomposition of <q> is of his Construction 2 type up to bases inside the blocks. pequalnp-proofs at 'L-lib-15341 (#170128)': no subrank / slice rank paths; no overlap.

Round 826: pequalnp-proofs at 'L-lib-14816 (#170346)' (2026-12-04): L_meta 57795, V_meta 31927, L_lib 8751, R_meta 3949, L_pcx 540, L_gct 121, L_clb 113; no subrank / slice rank / hyperdeterminant paths. No overlap.

Round 828: pequalnp-proofs at 'L-lib-15675 (#171706)' (2026-12-04): L_meta 57816, V_meta 31932, L_lib 9035, R_meta 3949, L_pcx 541, L_gct 121, L_clb 113; no subrank / slice rank / hyperdeterminant paths. No overlap.

Round 830: pequalnp-proofs recheck: no subrank / slice rank / hyperdeterminant paths; no overlap.

Round 831 (context for R136): maximum induced matching in graphs is NP-complete (Stockmeyer-Vazirani 1982), also for bipartite graphs (Cameron 1989) and bipartite graphs of maximum degree 3 (Lozin); R136 concerns induced matchings of 3-partite 3-uniform hypergraphs (supports of 3-tensors), a different object, and its reduction is self-contained.

Round 832: pequalnp-proofs at 'L-lib-12546 (#165767)': no subrank / slice rank / hyperdeterminant paths; no overlap.

Round 834: pequalnp-proofs recheck: no subrank / slice rank / hyperdeterminant paths; no overlap.

Round 836: pequalnp-proofs recheck: no subrank / slice rank / hyperdeterminant paths; no overlap.

Round 838: pequalnp-proofs recheck: no subrank / slice rank / hyperdeterminant paths; no overlap.

Round 840: pequalnp-proofs recheck: no subrank / slice rank / hyperdeterminant paths; no overlap.

## Round 857 (parameterized subrank, queue item 10)
- Arunachalam, Vrana, Zuiddam, 'The asymptotic induced matching number of hypergraphs: balanced binary strings'
  (arXiv:1905.03148): states that not much is known about the complexity of computing subrank; induced matching number
  of k-partite k-graphs as the combinatorial subrank. No parameterized results.
- Christandl, Gesmundo, Zuiddam (and others) on symmetric subrank, independent sets and the induced-matching barrier
  (arXiv:2104.01130); Kopparty, Moshkovitz, Zuiddam (arXiv:2002.09472): alpha(E) <= Q(T) for tensors supported on E plus
  the diagonal. These relate subrank to independence numbers, not to parameterized complexity.
- Chen, Ye, 'Bounds for geometric rank in terms of subrank' (arXiv:2506.16132, June 2025): for fixed order, geometric
  rank (under a mild characteristic condition), partition rank and analytic rank are bounded by functions of the
  subrank. Relevant to item 10: small subrank forces low geometric/partition rank, a possible first step toward a
  kernel for 'Q(T) >= r' at fixed order.
- Yang, 'Fixed-parameter tractability of canonical polyadic decomposition over finite fields' (arXiv:2405.11699):
  tensor RANK is FPT in the rank over a fixed finite field. No analogue for subrank found.
Conclusion: R210 (W[1]-hardness of Q(T) >= r for sparse unbounded-order tensors via Independent Set) is not found in
the literature; it is close to folklore in spirit (Q = alpha on adjacency-type tensors with a free leg).
- Round 858: Chen-Ye abstract details: for order-3 tensors over any field, GR is bounded by a quadratic polynomial in Q;
  for fixed order, GR bounded by a function of Q over algebraically closed fields and over bounded-degree extensions
  (mild characteristic condition); also partition-rank and analytic-rank bounds in terms of Q; answers a question of
  Kopparty-Moshkovitz-Zuiddam and a gap question of Derksen-Makam-Zuiddam.
- Round 863 (factor check for the subrank paper): Chlebik-Chlebikova (FCT 2003, LNCS 2751, 27-38; journal version TCS
  354(3) (2006) 320-338): NP-hardness factor 95/94 for Max-3DM and 48/47 for Max-4DM, even with exactly two occurrences
  of each element. Hazan-Safra-Schwartz (ECCC TR03-020; APPROX 2003): 54/53, 30/29, 23/22 for 4-DM, 5-DM, 6-DM;
  Comput. Complexity 15(1) (2006) 20-39: Omega(k/ln k) for k-set packing, extending to k-DM. The factors used in
  papers/subrank_complexity.tex (order 4: 95/94, 5: 48/47, 6: 30/29, 7: 23/22) match.
- Round 871: Dieudonne (Arch. Math. 1 (1949) 282-287): a space of singular n x n matrices has dimension <= n^2 - n, with
  equality only for a common kernel vector or a common column hyperplane (any field; see also Flanders, Meshulam 1985
  for the bounded-rank generalisation, de Seguins Pazzis arXiv:1004.0298 for the history). Used in R211. No upper bound
  on the subrank (not border subrank) of <3,3,3> below 7 found in the literature (search 2026-12-04).

Round 873 (literature check for the exact subrank of <n,n,n>): Chang, Gesmundo, Zuiddam, Border subrank of higher order
tensors and algebras, arXiv:2604.19872 (April 2026): border subrank of k-fold matrix multiplication (k = 2 case
[Str87, KMZ20]); no statement on the (non-border) subrank Q(<n,n,n>) and no subrank/border subrank gap for matrix
multiplication (first 100k of 147k characters read). KMZ (Discrete Analysis 2023): (border) subrank of m x m matrix
multiplication at most ceil(3m^2/4). Searches for an exact value of Q(<2,2,2>) or Q(<3,3,3>) found none (2026-12-04).

Round 874: de Seguins Pazzis, A connection between Schur and Dieudonne's theorems on spaces of bounded rank matrices, arXiv:2409.19631, Theorem 1.1: Dieudonne's Theoreme 1 over an arbitrary field (affine subspaces of M_n(F) without invertible matrices have dimension <= n^2-n; equality: common kernel vector, or for transposes, or the affine exception n = |F| = 2). Used for Step 2-3 of R211 (citation fixed after the mmn review).

Round 878 (queue item 14 preparation): van den Berg, Christandl, Lysikov, Nieuwboer, Walter, Zuiddam, The moment
polytope of matrix multiplication is not maximal, arXiv:2503.22633 (over C): moment polytope separations
Delta(U_c) not in Delta(M_n) for n^2-n+1 < c <= n^2 (Theorem 1.4) give border subrank Q-bar(M_n) <= n^2-n+1, called
"not optimal" (KMZ gives ceil(3n^2/4)); no statement on the non-border subrank. Our R211 (Q(M_n) <= n^2-n, every
field) is one below their border bound and of a different nature (restriction, determinantal); cite as related work.
No known lower bound on Q(<4,4,4>) above the induced matching value 9 found (search 2026-12-04).

Round 889 (item 14 literature): Real subrank of order-three tensors, arXiv:2503.17273: small formats over R, e.g.
subrank 2 for the 4x4x4 quaternion multiplication tensor and a 3x3x5 tensor of subrank 2; no value for matrix
multiplication <n,n,n>. Wang, arXiv:2603.07280: rank (not subrank) lower bounds for small matrix multiplication over
finite fields by backtracking/substitution; methods (restriction classes up to symmetry) could inform a subrank search.
No source found giving Q(<4,4,4>) or rank-one restrictions of matrix multiplication to unit tensors (2026-12-04).
Round 892 lesson: R215 is a known consequence of KMZ Theorem 6.1 (geometric rank of rectangular matrix multiplication); search the literature for every corollary before registering.
Round 893: arXiv:2607.02241 (Partition Rank and Algebraic Circuit Lower Bounds, 2026) appeared in a search; relevant to papers/partition_rank_hardness; not yet read. ECCC TR25-131 reported by the referee as a 'subrank NP-hard' search hit; page not accessible from this session (needs approval); overlap unknown.

Round 894 (novelty checks for the subrank paper):
- ECCC TR25-131 is 'Hyperdeterminants are hard in four dimensions' (search snippet of the download page): NP-hardness
  (randomised reductions) of deciding whether the geometric hyperdeterminant vanishes; not about subrank. No overlap
  with our results; it concerns the geometric (GKZ) hyperdeterminant, not Cayley's first hyperdeterminant used in R119.
- Amanov-Yeliussizov, Tensor slice rank and Cayley's first hyperdeterminant (LAA 656 (2023) 224-246, arXiv:2107.08864):
  a nonzero Cayley first hyperdeterminant gives lower bounds on slice and partition rank. Our Theorem 1 (R119) uses the
  same polynomial for an upper bound on subrank via support elements pairwise distinct in all but one coordinate; now
  cited as related. No prior statement of Q(T) <= m(T) found.
- Christandl-Fawzi-Ta-Zuiddam (arXiv:2104.01130) and Christandl-Lysikov-Steffan-Werner-Witteveen? (2111.08262 corner-free
  sets): induced matching number <= subrank of the support tensor (lower bound direction); no matching-number upper bound
  of the form Q(T_H) = nu(H).
- No prior subrank value for <2,2,2> found (searches rounds 893-894).

## Round 913 literature pass (item 17, step 5)
Searches: "subrank tensor NP-hard 2025", "subrank of matrix multiplication tensor exact value 3x3", "computational complexity of tensor subrank induced matching hypergraph 2026". No result on the complexity of computing subrank or on exact subrank of <2,2,2> / <3,3,3> found. Related recent work seen (no overlap): Gesmundo-Zuiddam, The next gap in the subrank of 3-tensors (LAA 2025; asymptotic subrank gaps); KMZ (border subrank of <m,m,m> at most ceil(3m^2/4), tight); arXiv:2603.07280 and arXiv:2609.18722 (rank lower bounds for small matrix multiplication over finite fields); arXiv:2604.01386 (edge of the asymptotic spectrum); arXiv:2602.11975 (tensor circuit complexity with many modes). AVZ's statement that little is known about the complexity of subrank still stands as the latest such remark found.

## Round 932: complexity of border subrank (check for R219)
Searches: '"border subrank" hardness NP-hard hypergraph matching tensor', 'Chang Gesmundo Zuiddam border subrank higher order tensors algebras 2026 complexity'. Found: Chang-Gesmundo-Zuiddam, Border subrank of higher order tensors and algebras (arXiv:2604.19872, April 2026; exact border subrank of structure tensors of algebras, no complexity results); Biaggi-Chang-Draisma-Rupniewski, Border subrank via a generalised Hilbert-Mumford criterion (Adv. Math. 2025; generic border subrank); BILPS (orbit closure containment and slice rank NP-hard). No statement of NP-hardness of border subrank found; R219 kept as is.

Round 939 correction: R219 (border subrank NP-hard at order >= 4) is not new even inside the archive: it is R121(a) (round 601) and appears in papers/partition_rank_hardness.tex (abstract item (ii), Section on subrank). The round-931/932 searches were external only.

## Round 941: literature pass for papers/partition_rank_hardness.tex
Searches: 'partition rank NP-hard tensor complexity 2025', 'strength of polynomials NP-hard computing strength slice rank hardness', 'geometric rank analytic rank tensor computational complexity NP-hard'. Found: Brand-Kaski-Wang, Partition Rank and Algebraic Circuit Lower Bounds, now ESA 2026 (LIPIcs vol. 388, 63:1-63:13; arXiv:2607.02241): NP-hardness of slice strength (d >= 3) and two-slice strength (d >= 4) in characteristic zero, and a simple NP-hardness proof for symmetric slice rank; citation in the partition paper updated to ESA 2026. Lysikov's WACT 2023 slides list 'Is computing strength NP-hard?' as open. No other hardness results for partition rank, geometric rank or analytic rank found beyond BILPS (slice rank) and the archive's own.
- Round 945: Guruswami, Sachdeva, Saket, Inapproximability of minimum vertex cover on k-uniform k-partite hypergraphs, ECCC TR13-071 (2013) (cited in the partition paper). Chen-Ye arXiv:2506.16132 studies the gap between Q of a direct sum and the sum of subranks; R220 (Q(X+Y) <= Q(X)+sr(Y)) is given with a self-contained proof, no explicit statement of it found in the search of this round.
- Round 956: Amanov-Yeliussizov, Tensor slice rank and Cayley's first hyperdeterminant (arXiv:2107.08864): nonzero first hyperdeterminant implies lower bounds on slice-type ranks; used as context for R226 (char-2 Cauchy-Binet and Q <= nu(supp) not found there in the abstract-level check).
- Round 957 (full text via ar5iv, R226 review): Amanov-Yeliussizov arXiv:2107.08864: invariance of Cayley's first hyperdeterminant only for even order (Prop. 3.6), Remark 3.4 on the odd-order defect, Thm 1.2 (nonzero hyperdeterminant implies full slice rank) is the closest result to R226; also checked arXiv:2603.14378, 1905.03148, 2104.01130, 2002.09472, 2604.01386: none states Q <= nu(supp).
- Round 962 (confirmation review of papers/term_rank_char2): D. G. Glynn, The modular counterparts of Cayley's hyperdeterminants, Bull. Austral. Math. Soc. 57 (1998) 479-492: p-modular invariants det_p of (n+1) x ... x (n+1) hypermatrices in characteristic p; possibly contains the characteristic-2 invariance of the unsigned first hyperdeterminant for square formats. Full text not read (fetch needed an approval that was not given); cited in the paper with a cautious novelty statement. Also checked: Amanov arXiv:2603.14378 (complex, even order), Narayanan ECCC TR25-131 (different hyperdeterminant).
- Round 963: citation data verified: S. Lovett, The analytic rank of tensors and its applications, Discrete Analysis 2019:7, 10 pp. (arXiv:1806.09179); D. G. Glynn, Bull. Austral. Math. Soc. 57 (1998) 479-492 (search snippet; full text still unread).
- Round 969 (referee of the subrank paper): BILPS published as 'On the orbit closure containment problem and slice rank of tensors', Proc. SODA 2022, 2565-2584 (dblp; corrected from 2021 in all three papers); CGZ gap paper SIAM J. Appl. Algebra Geom. 7(4) (2023); Gesmundo-Zuiddam LAA 722 (2025) 1-11; van den Berg et al. STOC 2025, 756-765; Even-Selman-Yacobi show the Turing-reduction analogue of the promise-problem fact fails.
- Round 971: Glynn's det_p is described (Wikipedia, 'Hyperdeterminant') as a third, multiplicative hyperdeterminant on all hypercubes over fields of characteristic p; formula unread; possibly related to R226/R229. Hall-Paige: cyclic groups of even order have no complete mapping (no transversal of the Cayley table); used in R230.
- Round 972: complete mappings of cyclic groups of even order: E. Maillet, Assoc. Franc. Caen 23 (1894) 244-252 (earliest per Wanless's survey); L. J. Paige, Bull. AMS 53 (1947) 590-593 (abelian groups); M. Hall, L. J. Paige, Pacific J. Math. 5 (1955) 541-549 (finite groups). Euler 1782 concerns the 36-officers problem only. Used in R230.
- Round 974 (item 33): searches for complexity of subrank found only tensor-rank results (Hastad; Hillar-Lim; Schaefer-Stefankovic arXiv:1612.04338, rank = existential theory of the field) and DMZ (generic subrank). Biaggi-Draisma-Eggleston, Real subrank of order-three tensors (arXiv:2503.17273): typical real subranks, real versus complex lower bound, quaternion tensor Q = 2; no complexity results.
- Round 975: Christandl-Gesmundo-Zuiddam (arXiv:2212.01668) Theorem 1.10 classify Q(T) = 1 over algebraically closed fields (rank-one flattening, or W-equivalent); no real version and no minors criterion, checked for R231. Seigal-Sturmfels, Real rank two geometry (arXiv:1609.09245, J. Algebra 484 (2017)): real border rank <= 2 iff flattening ranks <= 2 and all 2 x 2 x 2 sub-hyperdeterminants >= 0. de Silva-Lim (SIMAX 2008): real 2 x 2 x 2 tensors with Delta > 0 have rank 2, Delta < 0 rank 3.
- Round 976: Grigoriev-Pasechnik, Polynomial-time computing over quadratic maps I: sampling in real algebraic sets, Comput. Complexity 14 (2005) 20-52 (arXiv cs/0403008): sampling points on every connected component of Z(p(Q(X))) in (dn)^{O(k)} for a quadratic map Q: K^n -> K^k; Barvinok, Feasibility testing for systems of real quadratic equations, DCG 10 (1993) 1-13 (n^{O(k^2)}). Used for R232.
- Round 985 (R234): Alon-Goldreich-Hastad-Peralta, Simple constructions of almost k-wise independent random variables, Random Structures Algorithms 3 (1992); Azar-Motwani-Naor, Approximating probability distributions using small sample spaces, Combinatorica 18 (1998); J. Yang, FPT of CP decomposition over finite fields, arXiv:2405.11699, follow-ups arXiv:2411.14676, arXiv:2502.12390; no earlier FPT result for subrank found.
- Round 987 (R235): Gabizon-Raz, Deterministic extractors for affine sources over large fields, FOCS 2005 / Combinatorica 28 (2008) (explicit linear maps preserving rank on all subspaces of a given dimension over large fields); no FPT result for subrank over R or C found.

## Round 1054: scope of F131 (after audit run 51)
- M. Clegg, J. Edmonds, R. Impagliazzo, Using the Groebner basis algorithm to find proofs of unsatisfiability, STOC 1996, 174-183: degree-d polynomial calculus refutations are found in time n^{O(d)} (the derivable polynomials form a vector space). Used to cover polynomial calculus in F131.

## Round 1074: explicit tensor rank (queue item 40)
- Alexeev, Forbes, Tsimerman, Tensor rank: some lower and upper bounds, CCC 2011 (arXiv 1102.0072): explicit 0/1 tensors of rank 3n - Theta(log n) over any field (Cor. 5.7); Appendix D: field-multiplication tensor over F_2 with the Plotkin-level bound (2q-1)/(q-1) n.
- Efremenko, Garg, Oliveira, Wigderson, Barriers for rank methods in arithmetic complexity, ITCS 2018: rank methods give at most 8n for 3-tensors.
- Dvir, Tensor rank and dimension expanders, arXiv 2511.02670 (2025): (2 - eps) n for explicit D x n x n tensors, also border rank; states AFT as best explicit.
- Raz, Tensor-rank and lower bounds for arithmetic formulas, STOC 2010 / ECCC TR10-002.
- Brown, Dobkin, IEEE Trans. Comput. 1980: 3.52n for polynomial multiplication over F_2 via codes; Kaminski, Bshouty, J. ACM 1989: M_q(n) >= 3n - o(n); Boyar, Find (arXiv 1407.6169): bilinear circuits for multiplication in F_{2^n} need >= 3.52n multiplications.
- Landsberg, Michalek: explicit border rank 2.02n via border substitution (arXiv 1912.11927).

## Round 1080: resolution over parities (queue item 41)
- Itsykson, Sokolov 2014 (Res(+)); Efremenko, Garlik, Itsykson, STOC 2024 (bottom-regular); Alekseev, Itsykson, ECCC TR24-128 and STOC 2025 (top-regular, bounded depth via games); ECCC TR25-039 (amortized closure, depth N log N); Bhattacharya, Chattopadhyay, arXiv 2507.23008 (depth nearly quadratic); Efremenko, Itsykson, ECCC TR25-188 (SETH for depth-n); Byramji, Impagliazzo, arXiv 2511.20023 (bit PHP); Itsykson, Knop, ECCC TR25-116 (supercritical tradeoff); ECCC TR26-007 (conditional polynomial depth).
- Candidate for comparison not chosen: Chen, Tal, Wang, ECCC TR26-039 (super-quadratic lower bounds for THR o THR via the algorithmic method); Chen, arXiv 1805.10698.

## Round 1083: R(<3,3,3>) over F_2 (queue item 42)
- Chengu Wang, Automated lower bounds for bilinear complexity over finite fields (arXiv 2603.07280, 2026): R(<3,3,3>) >= 20 over F_2, improving Blaser 2003 (19); also R(<2,3,4>) >= 19 and R(<3,3,4>) >= 25 over F_2.
- Laderman 1976: R(<3,3,3>) <= 23.

## Round 1087: subrank over non-closed fields (queue item 43)
- Real subrank of order-three tensors (arXiv 2503.17273, 2025): upper bound on real subrank in terms of complex subrank; a 3 x 3 x 5 tensor with real subrank 2; the 4 x 4 x 4 quaternion multiplication tensor has real subrank 2 (consistent with R237: an invertible slice and n_b >= 3 give subrank >= 2 over any infinite field of characteristic != 2). Not read in full (fetch blocked).
- Q. Chen, K. Ye, Stability of ranks under field extensions, Discrete Analysis 2025:27 (arXiv 2409.04034), Section 3: rank and subrank of the multiplication tensor of a field extension (Prop. 3.1 via interpolation over infinite perfect fields; Thm 3.7: Q_{F_q}(T_{d,F_{q^n}}) >= n/(48 d^2 q)). Probable overlap with the lower bound of R239 (round 1091; snippets only).
- D. M. Kane, R. Williams, Super-linear gate and super-quadratic wire lower bounds for depth-two and depth-three threshold circuits, STOC 2016, arXiv 1511.07860 / ECCC TR15-188: Andreev's function needs Omega(eps^3 n^(3/2)/log^3 n) gates and Omega(eps^3 n^(5/2)/log^(7/2) n) wires in LTF o LTF (average case). Used in R241 (abstract only).
- open-goat/pequalnp-proofs (recheck round 1094, commit fef20eb): CircuitLowerBounds fronts L297 (OR o LTF needs 16^d gates for 5d-Clique on regular graphs, n = 61 * 9^t), L298 (arbitrary top over LTF: 2^(m-1) <= b C(m-1,(m-1)/2), n = 4m+1), L299 (MAJ o LTF top weight 2^(m/2) for 4m-Clique, n = 32m+1, via IP, L021); fronts RegularParity, RegularClique, CliqueInnerProduct, CliqueParity, CliqueWindow, CliqueUniversal.
- J. Forster, M. Krause, S. V. Lokam, R. Mubarakzjanov, N. Schmitt, H. U. Simon, Relations between communication complexity, linear arrangements, and computational complexity, FSTTCS 2001: sign-rank lower bounds for depth-2 threshold circuits with small bottom weights (used in R243). A. Chattopadhyay, N. Mande, Weights at the bottom matter when the top is heavy (ECCC TR17-083 / arXiv 1705.02397): a function of sign-rank 2^(Omega(n^(1/4))) in LTF o LTF, so sign-rank cannot give LTF o LTF lower bounds.
- L. Chen, A. Tal, Y. Wang, Super-quadratic lower bounds for depth-2 linear threshold circuits, ECCC TR26-039 (March 2026), abstract only: first super-quadratic gate bounds for THR o THR (previous: sub-quadratic, Tamaki; Alman-Chan-Williams, for E^NP). Context for R245.
- pequalnp recheck round 1104 (commit ba7b728): new CircuitLowerBounds file HalfLayerBranchCover.lean (half-layer mass and hybrid capacity counting lemmas for half-density edge families, an "obstruction" theorem); fronts otherwise as at fef20eb.
- A. A. Sherstov, Breaking the Minsky-Papert barrier for constant-depth circuits (ECCC TR14-009): depth-k formulas with threshold degree Omega(n^((k-1)/(2k-1))); A. A. Sherstov, P. Wu, Near-optimal lower bounds on the threshold degree and sign-rank of AC0 (ECCC TR19-003, STOC 2019): AC0 with threshold degree Omega(n^(1-epsilon)); Klivans-Servedio O(n^(1/3) log s) for s-term DNF. Used in item 47 (abstracts only).
- J. Li, T. Yang, 3.1n - o(n) circuit lower bounds for explicit functions, STOC 2022 (ECCC TR21-023); K. Iwama, O. Lachish, H. Morizumi, R. Raz, an explicit lower bound of 5n - o(n) for Boolean circuits (U2, and/or gates counted); Find-Golovnev-Hirsch-Kulikov (3 + 1/86)n (FOCS 2016). Used in item 48.
- J. Hastad, The shrinkage exponent of de Morgan formulae is 2 (SIAM J. Comput. 1998); A. Tal, Shrinkage of de Morgan formulae by spectral techniques (ECCC TR14-048: Andreev's function needs Omega(n^3/(log^2 n log log n))); Filmus-Meir-Tal, Shrinkage under random projections (arXiv 2012.02210). Used in R253 (abstracts only).
- pequalnp recheck round 1114 (commit 486dd60): HalfLayerBranchCover helper removed; CircuitLowerBounds fronts otherwise unchanged since 277e19e.
- U. Schurfeld, New lower bounds on the formula size of Boolean functions, Acta Informatica 19 (1983): Nechiporuk-type non-linear formula lower bounds for k-clique and k-circle related functions (abstract only). Related to item 49.
- K. Amano, A. Maruoka, A superpolynomial lower bound for a circuit computing the clique function with at most (1/6) log log n negation gates (SIAM J. Comput. 2005); arXiv 2612.00464, Nearly optimal negation bounds for monotone Boolean functions (Dec 2026; abstract snippet: Theta(sqrt(log m)) NOT gates at the Amano-Maruoka clique size); M. J. Fischer (1975) log(n+1) negations suffice; Alon-Boppana (1987) monotone clique bounds. Context for R255.
- pequalnp MetaComplexity front (commit 486dd60): L115530, L115544, L115546, L115547 (negation-limited circuits for clique: halving reduction, restriction lemma, "no floor claimed").
- S. Jukna, note "Superpolynomial lower bounds for circuits with almost maximal number of negations" (log n - O(log log n) NOT gates for explicit monotone functions in P); S. Koroth, J. Sarma, Depth lower bounds against circuits with sparse orientation (ECCC TR14-072). Context for R255 (round 1118).
- Round 1121 (R256): Koroth-Sarma, Depth lower bounds against circuits with sparse orientation (arXiv 1404.7443) restrict CLIQUE to the vertices untouched by low-weight negations (a vertex-restriction step related to R255/R256); Amano-Maruoka (SIAM J. Comput. 35, 2005) (1/6) log log m NOT gates for CLIQUE; Rossman (2015) about (1/2) log n NOT gates for monotone NC1 depth; Jukna log n - 16 log log n for multi-output functions. Generalized quadrangles and C6-free bipartite graphs (de Caen-Szekely) as sources of block families (not fetched).
- Round 1123 (R258, F145): Cavalar-Kumar-Rossman, Monotone circuit lower bounds from robust sunflowers (arXiv 2012.03883, Algorithmica 2022): explicit monotone function with monotone circuit size exp(n^(1/2 - o(1))) (previous exp(n^(1/3 - o(1))) by Andreev, Harnik-Raz) and CLIQUE_k lower bound n^(Omega(k)) for k <= n^(1/3 - o(1)). Pitassi-Robere, Strongly exponential lower bounds for monotone computation (formulas). Abstracts only (web search).
- Round 1124 (R259): Rossman, Correlation bounds against monotone NC1 (CCC 2015): average-case NC1 lower bounds with (1/2 - eps) log n NOT gates for a function in mSAC^1, previous record (1/6) log log n (abstract via web search). Raz-Wigderson (monotone depth of perfect matching Omega(n)); Raz-McKenzie (GEN, monotone NC vs monotone P).
- Round 1125 (R260): Goos-Pitassi, Communication lower bounds via critical block sensitivity (arXiv 1311.2355): monotone NP function with monotone depth Omega(N/log N); monotone-P function with depth N^(Omega(1)). Pitassi-Robere, Strongly exponential lower bounds for monotone computation (STOC 2017): 2^(alpha N) for monotone formulas, switching networks, span programs, comparator circuits. Lifting paper CCC 2025 (LIPIcs.CCC.2025.36): exp(Omega(n^(1/3-eps))) monotone formula bound for a function in P. Abstracts via web search.
- Round 1127 (item 52): Valiant/Berkowitz, Negation is powerless for Boolean slice functions (SIAM J. Comput. 15, 1986): monotone size of slice functions <= O(size) + O(n log^2 n). Wegener, On the complexity of slice functions / More on the complexity of slice functions (TCS 43, 1986): set circuits; known monotone methods fail on slices; canonical slices of convolution, Nechiporuk sums and clique have linear monotone size. Abstracts via web search.
- Round 1134 (item 54): O'Donnell-Wimmer (FOCS 2009): every monotone function has agreement 1/2 + Omega(log n / sqrt n) with a function in mNC1 (as cited in Rossman CCC 2015); Rossman's transfer loses 2^(t+1) - 1.
- Round 1136 (item 54): O'Donnell, Hardness amplification within NP (JCSS 2004): monotone combining reaches 1/2 + n^(-1/2+alpha), barrier 1/2 + 1/k for monotone combining functions on k inputs (KKL); Healy-Vadhan-Viola, Using nondeterminism to amplify hardness (SICOMP 2006): beyond 1/n with non-monotone tools; Mossel-O'Donnell noise-sensitive monotone functions (Talagrand's random function). Rossman CCC 2015: k-CYCLE on Erdos-Renyi graphs is 1/2 + 1/poly hard for mNC1 (abstract via web search).
- Round 1139 (via ChatGPT note d1badbc): Kardes (negation-limited HALF-CLIQUE, Thm 4.2: log m - (4+eps) log log m - O(1) NOT gates; Thm 5.2 ceil(log n) - c for monotone P/poly; Thm 6.1-6.3 inversion complexity), Andrades arXiv 2612.00464 v1 (Thm 1.1: (1/2) log m - log log m - omega(1); announced (2 - o(1)) log m), arXiv 2611.41792 v1, Blasiok-Meierhofer CCC 2025 Corollary 5 (monotone CLIQUE bound R^(Omega(delta^2 k)) for k <= R^(1/2 - delta)/(log R)^2).
- Round 1147 (item 57): Garg-Goos-Kamath-Sokolov, Monotone circuit lower bounds from resolution (STOC 2018): monotone size n^(Omega(w(F))) for cert(F o IND); Goos-Kamath-Robere-Sokolov (CSP-SAT monotone bounds); Cai-Furer-Immerman (WL-equivalent non-isomorphic pairs; Tseitin-type gadgets).
- Round 1157: de Rezende-Vinyals 2025 (monotone function in P with monotone circuit size 2^(n^(1/3-o(1))), as cited in arXiv 2512.19515 'Negations are powerful even in small depth'); Cavalar-Kumar-Rossman, Algorithmica 2022 (exp(n^(1/2-o(1))) monotone bound for an explicit function); Jukna IPL 2004 / ECCC TR01-058 (monotone functions in P need superpolynomial size with log n - O(log log n) negations). Used in R263 notes.
- Round 1158: de Rezende-Vinyals, Lifting with Colourful Sunflowers, CCC 2025 (LIPIcs 339, paper 36): exp(Omega(n^(1/3-eps))) monotone lower bound for a function in P, confirmed directly (used in the R263 note). Tanaka-Sung, An exponential gap with the removal of one negation gate, IPL 2002 (not read).
- Bencs, Berrekkal, Regts, Deterministic approximate counting of colorings with fewer than 2 Delta colors via absence of zeros, arXiv:2408.04727: local marginal bounds for colouring Gibbs measures (used as the standard form of the bound in Lemma SPARSE, R272, round 1183).
- Harris inequality (Harris 1960) and Janson's inequality (Janson 1990): used in Lemma JH (R274, round 1185). Spread lemma: Alweiss, Lovett, Wu, Zhang, Improved bounds for the sunflower lemma (STOC 2020 / Annals 2021); Rao, Coding for sunflowers (2020); Frankston, Kahn, Narayanan, Park, Thresholds versus fractional expectation-thresholds (Annals 2021): planned for the recursive spread decomposition of item 61.
- Round 1198 (R285): spread lemma and sunflower bounds (Alweiss-Lovett-Wu-Zhang; Rao; Frankston-Kahn-Narayanan-Park) used to quantify the per-level spreadness R = O(t log t) available, versus the Omega(t^2) needed.
- Yip, Exact values and improved bounds on the clique number of cyclotomic graphs, arXiv:2304.13213 (clique number of generalized Paley graphs, sqrt(q) trivial bound, Hanson-Petridis bound): scale of k for the VTW candidate family CS6 (round 1205).
- Round 1220 (R292): O. Riordan, L. Warnke, The Janson inequalities for general up-sets, Random Structures Algorithms (2015), arXiv:1203.1024: Janson's lower-tail bounds hold for arbitrary increasing events (dependency defined by shared coordinates); used to bound the group mass Lambda by log(1/Pr[D = 0]) and the pairwise dependency mass.
- Round 1222 (C1222): B. Green, Counting sets with small sumset, and the clique number of random Cayley graphs, Combinatorica 25 (2005), arXiv:math/0304183 (clique number O(log N) for random Cayley graphs on Z_N); B. Green, R. Morris, Counting sets with small sumset and applications, Combinatorica (2016) ((2 + o(1)) log N); Conlon-Fox-Pham-Yepremyan (O(log N log log N) for any group).
- Round 1224 pequalnp recheck (FETCH_HEAD e52b39c, from 19fad78): only archive landings ('Land N proofs (record-first archive)') and guard / tooling commits (value surplus, reporter-file path, check-lean manifest); nothing on negation-limited circuits or monotone lower bounds.
- Round 1225 (R295): Amano, Maruoka, A superpolynomial lower bound for a circuit computing the clique function with at most (1/6) log log n negation gates, SIAM J. Comput. 35(1) (2005) 201-216 (also reduction of negation-limited size to the maximum monotone complexity of a class of monotone functions; Fischer 1974: log n negations suffice up to polynomial size); Blais, Canonne, Oliveira, Servedio, Tan, Learning circuits with few negations, RANDOM 2015 (structural extension of Markov's theorem); Markov (1958) alternation / inversion complexity.
- Round 1227 (C1225): Rossman, The monotone complexity of k-clique on random graphs, FOCS 2010 / SIAM J. Comput. 43 (2014) 256-279 (average-case monotone complexity n^(k/4+O(1))); Rossman, Correlation bounds against monotone NC1, CCC 2015 (k-CYCLE 1/2 + 1/poly(n) hard for mNC1). C1225 needs an inverse-polynomial correlation bound for monotone circuits, beyond these.
- Round 1229 (R298): density-matched nulls in planted-structure detection (e.g. 'The statistical threshold for planted matchings and spanning trees', arXiv:2602.07669, null G(n, q) with the same expected number of edges); low-degree planted-clique literature (Mardia-Verchand-Wein, COLT 2024; survey arXiv:2506.10748: edge-count thresholding detects k = omega(sqrt n)).
- Round 1233 (R300): sprinkling / multiple-round exposure (classical; e.g. arXiv:2309.00190 intro); approximate stochastic dominance for all edge-monotone properties: 'Sandwiching random geometric graphs and Erdos-Renyi', arXiv:2408.00995.
- Round 1234 pequalnp recheck (FETCH_HEAD bc7bca1, from e52b39c): 4 commits, archive landings and one meta entry (L-meta-139315); nothing on negation-limited circuits or planted cliques.
- Round 1235 (R301): Harris inequality (T. E. Harris, A lower bound for the critical probability in a certain percolation process, 1960) / FKG for product measures, applied to the vertex indicators of the planted set.
- Round 1240 (R305): monotone total influence <= Inf(MAJ) ~ sqrt(2N/pi) (O'Donnell, Analysis of Boolean Functions, arXiv:1205.0314 notes, Prop. 27); C_p sqrt(N) at level p (Garban-Steif, Lectures on noise sensitivity and percolation, arXiv:1102.5761, Exercise III.5); Russo's lemma d mu_p(f)/dp = I_p(f).
- Round 1243 (C1243): Margulis-Russo formula; sharp thresholds: Friedgut-Kalai; Bourgain (revisited, arXiv:1302.1162); Keevash-Lifshitz-Long-Minzer, Hypercontractivity for global functions and sharp thresholds (arXiv:1906.05568); no second-derivative (phi'') inequality of the form of C1243 found.
- Round 1244 pequalnp recheck (FETCH_HEAD d9b4df6, from bc7bca1): 90 commits, Lean library landings (L-lib-...) and a definitions sync (ProofComplexityPC3); nothing on negation-limited circuits, planted cliques or sharp thresholds.
- Round 1246 (R308, F177): Talagrand's lemma bounding the level-2 Fourier weight of monotone functions by the level-1 weight; p-biased versions: Keller-Kindler, 'Quantitative relation between noise sensitivity and influences' (arXiv:1003.1839); Keller, 'A simple reduction from a biased measure on the discrete cube to the uniform measure' (arXiv:1001.1167); Benjamini-Kalai-Schramm (level d). All bound squared weights, not signed level-2 sums.
- Round 1247 (R309): level-1 inequality for the p-biased cube via hypercontractivity of general product spaces with constants depending on the minimum atom probability (O'Donnell, Analysis of Boolean Functions, Ch. 10, arXiv:2105.10386); sharp level-d inequalities for global functions (Keevash-Lifshitz-Long-Minzer; 'Sharp hypercontractivity for global functions', arXiv:2307.01356) note that the uniform-cube form fails for general product spaces. The pivot-indicator argument of R309 was not found in the literature searched.
- Round 1248 (R310): window regularity of phi' for monotone functions (bounded variation of the total influence over a window of length o(1/sqrt(M log M))); related to threshold-interval results (Friedgut-Kalai; Bourgain-Kalai) but derived here from R309; no direct statement found in the searches of rounds 1243-1248.
- Round 1249 (R311, C1249): level-k inequalities for the p-biased cube (W_k(f) <= C_k(p) mu^2 log^k(1/mu)) via hypercontractivity, O'Donnell, Analysis of Boolean Functions, Ch. 9-10; the expansion of a planted-subgraph mixture in p-biased Fourier coefficients with vertex-indicator moments is the standard low-degree / cumulant expansion used for planted clique (e.g. low-degree likelihood ratio analyses), here weighted by the coefficients of a monotone test function instead of the likelihood ratio.
- Round 1250 (R312): level-k inequalities W^{<=k}(f) <= (C ln(1/mu)/k)^k mu^2 (O'Donnell, Analysis of Boolean Functions, Ch. 9; p-biased versions with p-dependent constants via general hypercontractivity, Ch. 10); vertex-moment / cumulant truncation in planted clique low-degree analyses faces the same exp(O(v^2)) shape-count growth at v ~ log n.
- Round 1251 (F178): Rossman, 'The monotone complexity of k-clique on random graphs' (FOCS 2010; SIAM J. Comput. 43 (2014) 256-279): average-case monotone complexity of k-clique is n^(k/4 + O(1)) on G(n, p) at two threshold densities (constant k). Needed here: k = Theta(log n), constant p, planted versus random at matched density, advantage 1/N.
- Round 1252 (R313, F179, C1252): Razborov's method of approximations with clique-indicator approximators; Alon-Boppana (worst case n^(Omega(sqrt k)) for CLIQUE_k); Rossman quasi-sunflowers (average case n^(k/4) for constant k at threshold densities). None treats k = Theta(log n) at constant density with advantage 1/N.
- Round 1253 (R314): clique-indicator approximators are those of Razborov's method (Alon-Boppana); the union bound over exact missing sets is the planted-clique analogue of the 'missing-set' counting of Lemma DPC (R297); no statement at advantage 1/N found.
- Round 1254 (R315, F180): robust sunflowers (Rossman; Alweiss-Lovett-Wu-Zhang; bound l!(2 log(1/eps)/p)^l); Cavalar-Kumar-Rossman, 'Monotone circuit lower bounds from robust sunflowers' (Algorithmica 2022); 'Hardness of clique approximation for monotone circuits' (CCC 2025, arXiv:2501.09545): beta-clique versus G(n, p) at sparse p = n^(-2/(alpha-1)); in all of them the positive distribution is a pure clique and the AND step errs only there.
- Round 1255 (R316): no literature statement found for planted-versus-random advantage of polynomial-size monotone DNFs at scale 1/N at constant density; the counting is elementary (union over exact missing sets).
- Round 1256 (R317): the branching bound on minimal hitting sets (at most w^v hitting sets of size v in a family of sets of size <= w) is the standard bounded-search-tree argument for d-Hitting Set (parameterized complexity, e.g. Downey-Fellows; Cygan et al., 'Parameterized Algorithms', Ch. 3).
- Round 1257 (R318, C1257): bounded search trees for hitting-set-like problems with weighted branching (measure-and-conquer, Fomin-Grandoni-Kratsch) are the algorithmic analogue; no probabilistic statement of the C1257 form found.
- Round 1258 (F181, C1258): counting minimal hitting sets / minimal transversals of random hypergraphs (e.g. enumeration bounds for minimal transversals, Fredman-Khachiyan) is the closest classical topic; no probabilistic bound of the C1258 form found.
- Round 1259 (R319): the bound x(1-y)^x <= 1/(e y) is the standard 'coupon' estimate; no literature statement of the anchored-completion form found.
- Round 1260 (R320): the second-moment / Cauchy-Schwarz comparison of a count with the probability of its support is standard (Paley-Zygmund type); used here with the a-priori bound 2^|K| on minimal repairs.
- Round 1261 (R321): Mobius functions of up-set indicators (inclusion-exclusion over generators; Rota) give the support statement; no planted-clique use found.
- Round 1262 (R322): Holley / Harris-FKG domination of product measures conditioned on increasing events (Grimmett, Percolation, Ch. 2) is the tool proposed for pendant edges; no direct statement of the needed multi-step form found.
- Round 1263 (R323): Harris-FKG inequality (Grimmett, Percolation, Ch. 2); Janson's inequality for the failure factor (Janson-Luczak-Rucinski, Random Graphs, Ch. 2).
- Round 1264 (R324, R325): no new literature; the conditional theorem combines R300, R311, R312, R321 (auditor Lemma ULR').
- Round 1265 (F182, R326): no new literature; the counterexample is elementary (triangle-freeness probability of G(n,p'), Janson).
- Round 1266 (R327): large deviations of weighted subgraph (edge) counts inside random vertex subsets: Janson-Rucinski 'The infamous upper tail' (Random Structures Algorithms 2002) and the deletion method are the relevant tools for C1266.
- Round 1267 (R328): the spanning-tree embedding count (sum over embeddings of a connected graph bounded by total weight times max degree weight to the power v - 2) is the standard tool in subgraph-count moment bounds (Janson-Luczak-Rucinski, Random Graphs, Ch. 3).
- Round 1268 (R329): Janson's inequality Pr[no event] <= exp(-mu^2/(2(mu + 2 Delta))) (Janson-Luczak-Rucinski, Random Graphs, Thm 2.18 (ii)); greedy edge-disjoint extraction is standard.
- Round 1269 (F183, C1269): hypergraph containers (Balogh-Morris-Samotij; Saxton-Thomason) and Janson-type inequalities with kernel decompositions (e.g. Kim-Vu polynomial concentration) are the closest tools for C1269.
- Round 1270 (R330): no new literature (elementary case split).
- Round 1271 (R331): van den Berg-Kesten (BK) inequality for disjoint occurrence (van den Berg-Kesten 1985; Reimer 2000) for the residual-witness step; Janson's inequality as before.
- Round 1272 (R332): no new literature (case analysis of minimal repairs).
- Round 1273 (R333): cluster expansions of witness systems (as in the proof of Janson's inequality and in Spencer's / Riordan's counting of overlapping copies) replace the BK inequality here.
- Round 1274 (R334): no new literature.
- Round 1275 (R335): no new literature (same tools as R329, R333).
- Round 1276 (R336, C1276): FKG/Harris for exponential moments of increasing functions (E exp(-X) <= ... via positive association) is the candidate tool for C1276.
- Round 1277 (F185, C1277): no new literature.
- Round 1278 (F186, C1278): no new literature.
- Gilmer, J. and Kopparty, S., A local central limit theorem for triangles in a random graph (Random Structures & Algorithms, 2016); Berkowitz, R., local limit theorems for subgraph counts (2018). Used in round 1287 (Section 147) for the smoothness of the threshold law of subgraph-count thresholds.
- Friedgut, E. and Kalai, G., Every monotone graph property has a sharp threshold, Proc. Amer. Math. Soc. 124 (1996) 2993-3002; Bourgain-Kalai improvement of the width to O(1/log^(2-gamma) n). Cited in round 1289 (Section 149).
- Friedgut, E., Sharp thresholds of graph properties, and the k-sat problem, J. Amer. Math. Soc. 12 (1999) 1017-1054 (coarse threshold implies approximation by a local property). Context for C1291, round 1295 (Section 155).
- Hatami, H., A structure theorem for Boolean functions with small total influences, Annals of Math. 176 (2012) 509-533 (pseudo-junta approximation; improves Bourgain's appendix to Friedgut 1999). Context for the local half of C1291, round 1296 (Section 156).
- Petrov, V. V., Sums of Independent Random Variables (Springer, 1975), Ch. VII: local limit theorems with asymptotic (Edgeworth / Hermite) expansions; used as the source of LLT' in Proposition EDGE (R355), round 1302.
- Sah, A. and Sawhney, M., Local limit theorems for subgraph counts, J. London Math. Soc. 105 (2022) (LLT for all connected subgraph counts at constant p; Fourier analysis, decoupling, hypercontractivity); Sah, Sawhney and Zhu, Local limit theorem for joint subgraph counts (2024); Araujo and Mattos, Local central limit theorem for triangle counts in sparse random graphs. Round 1305 (Section 165), context for C1295.
- Berkowitz, R., A quantitative local limit theorem for triangles in random graphs (arXiv 1610.01281, 2016); cited in round 1307 (Section 167) for explicit rates relevant to C1296.
- Lidl, R. and Niederreiter, H., Finite Fields, Ch. 6 (quadratic forms and Gauss sums); MacWilliams, F. J., Orthogonal matrices over finite fields, Amer. Math. Monthly 76 (1969) (counts of alternating / symmetric matrices by rank). Used in round 1309 (Lemma PAR, Section 169).
- Feray, V., Meliot, P.-L. and Nikeghbali, A., Mod-phi convergence I: normality zones and precise deviations (Springer Briefs 2016; arXiv 1304.2934) and II (arXiv 1705.10485): cumulant bounds for sums with a dependency graph, |kappa_r| <= 2^(r-1) r^(r-2) N D^(r-1) A^r. Used in round 1314 (Lemma CUM, Section 174).
- Rossman, B., The monotone complexity of k-clique on random graphs, SIAM J. Comput. 43 (2014) 256-279 (FOCS 2010): average-case monotone complexity n^(k/4+O(1)) via quasi-sunflowers. Cited in round 1316 (Section 176) as the closest known average-case monotone bound; precision gap to C1302.
- Cavalar, B. P., Kumar, M. and Rossman, B., Monotone circuit lower bounds from robust sunflowers, Algorithmica 84 (2022) 3655-3685; Alweiss, R., Lovett, S., Wu, K. and Zhang, J., Improved bounds for the sunflower lemma (STOC 2020). Round 1317 (Section 177): approximation method precision.
- Jukna, S., Boolean Function Complexity (Springer 2012), Ch. 9 (Razborov / Alon-Boppana approximators, (m, l)-approximators and test graphs); Blasiok, J. and Meierhofer, L., Hardness of clique approximation for monotone circuits (CCC 2025). Round 1320 (Section 180).

- Spectral detection of planted clique needs k = Omega(sqrt n) (Alon-Krivelevich-Sudakov 1998, Finding a large hidden clique in a random graph); cited in round 1325 for why tr(A^L) tests cannot see k = Theta(log n).

- Round 1326: no new external reference; AND2 uses only BIN-DIFF (local limit differences of binomials, standard, e.g. Petrov, Sums of Independent Random Variables, Ch. VII) and MDIFF.

- Graham, R. L., Knuth, D. E. and Patashnik, O., Concrete Mathematics, 2nd ed. (1994), identity (5.16) (partial alternating binomial sums); used in round 1327 for Lemma TAILF.

- Russo, L., On the critical percolation probabilities, Z. Wahrsch. Verw. Gebiete 56 (1981) 229-237; Margulis, G. A., Probabilistic characteristics of graphs with large connectivity, Problemy Peredachi Informatsii 10 (1974) 101-108. Cited in round 1328 (random-edge comparison for the flip bound C1308).

- Round 1329: no new reference. A literature check (Rossman 2014; Cavalar-Kumar-Rossman 2022) finds no quantitative comparison of planted-clique edges with random edges for monotone statistics at precision polylog/N.

- Davis, P. J., Interpolation and Approximation (Blaisdell 1963; Dover 1975), Ch. III (Newton interpolation and extrapolation error). Cited in round 1330 for Lemma NEWTON.

- Janson, S., Luczak, T. and Rucinski, A., Random Graphs (Wiley 2000), Ch. 3 and 6; Matula, D. W., The largest clique size in a random graph (1976); Bollobas, B. and Erdos, P., Cliques in random graphs, Math. Proc. Cambridge Philos. Soc. 80 (1976) 419-427. Cited in round 1331.

- Friedgut, E. and Kalai, G., Every monotone graph property has a sharp threshold, Proc. AMS 124 (1996) 2993-3002; Friedgut, E., Sharp thresholds of graph properties, and the k-sat problem, JAMS 12 (1999) 1017-1054 (with an appendix by J. Bourgain). Cited in round 1332 as the analogue of the profile-scale condition C1310.

- Round 1333: no new reference. Extreme-value asymptotics of the maximum degree of G(n, 1/2) (Bollobas, Random Graphs, 2nd ed., Ch. 3) are used for the Poisson model of R376.

- Round 1334: pequalnp-proofs recheck (git fetch --depth=1): FETCH_HEAD 4db4bf9, unchanged; no bearing. Next recheck in round 1344.

- Hatami, H., A structure theorem for Boolean functions with small total influences, Ann. of Math. 176 (2012) 509-533; Kahn, J., Kalai, G. and Linial, N., The influence of variables on Boolean functions, FOCS 1988. Cited in round 1335 (F197).

- Friedgut, E., Boolean functions with low average sensitivity depend on few coordinates, Combinatorica 18 (1998) 27-35. Cited in round 1336 (F198).

- Barbour, A. D., Holst, L. and Janson, S., Poisson Approximation (Oxford 1992), Ch. 2. Cited in round 1337 for the independence model of R380.

- Round 1338: Bollobas, B. and Erdos, P. (1976) and Barbour-Holst-Janson (1992) for clique counts near the clique number; no new reference.

- Efron, B. and Stein, C., The jackknife estimate of variance, Ann. Statist. 9 (1981) 586-596. Cited in round 1339 (Lemma PROJ).

- O'Donnell, R., Analysis of Boolean Functions (Cambridge 2014), Ch. 8 (p-biased Fourier); Razborov, A. A., Lower bounds on the monotone complexity of some Boolean functions (1985); Alon, N. and Boppana, R. B., The monotone circuit complexity of Boolean functions, Combinatorica 7 (1987) 1-22. Cited in round 1340 (R383, C1312).

- Hopkins, S. B., Statistical inference and the sum of squares method, PhD thesis, Cornell (2018); Kunisky, D., Wein, A. S. and Bandeira, A. S., Notes on computational hardness of hypothesis testing: predictions using the low-degree likelihood ratio (2019). Cited in round 1341 as the analogue (low degree versus low vertex span) of C1312.

- Round 1342: no new reference; alignment with Section 111 (round 1251) and F178 of this repository.

- Round 1343: no new reference; comparison with Sections 112-113 (MONL, CID) of this repository.

- Round 1344: pequalnp-proofs recheck (git fetch --depth=1): FETCH_HEAD 4db4bf9, unchanged; no bearing. Next recheck in round 1354.

- Alweiss, R., Lovett, S., Wu, K. and Zhang, J., Improved bounds for the sunflower lemma, Ann. of Math. 194 (2021) 795-815; Rao, A., Coding for sunflowers, Discrete Analysis 2020:2. Cited in round 1345 (term counts of approximators at l of order log n).

- Harnik, D. and Raz, R., Higher lower bounds on monotone size, STOC 2000. Cited in round 1346 (hybrid approximators); no reference located for threshold-plus-DNF approximators at precision 1/N.

- Round 1347: no new reference.

- Round 1348: no new reference.

- Round 1349: no new reference (discrete Faa di Bruno formula and hypergeometric-versus-binomial comparison are standard).

- Round 1350: no new reference (inclusion-exclusion over unions; Janson-type second-moment quantities are the natural tool for C1316).

- Harris, T. E., A lower bound for the critical probability in a certain percolation process, Proc. Cambridge Philos. Soc. 56 (1960) 13-20; Fortuin, C. M., Kasteleyn, P. W. and Ginibre, J., Correlation inequalities on some partially ordered sets, Comm. Math. Phys. 22 (1971) 89-103. Cited in round 1351 (correlation of small missing sets).

- Round 1352: no new reference.

- Round 1353: no new reference (Razborov 1985 and Alon-Boppana 1987 for plucking, already listed).

- Round 1354: pequalnp-proofs recheck (git fetch --depth=1): FETCH_HEAD 4db4bf9, unchanged; no bearing. Next recheck in round 1364.

- Amano, K. and Maruoka, A., A superpolynomial lower bound for a circuit computing the clique function with at most (1/6) log log n negation gates, SIAM J. Comput. 35 (2005) 201-216; Rossman, B., The monotone complexity of k-clique on random graphs, SIAM J. Comput. 43 (2014) 256-279, and Rossman's lecture notes CSC2429 (2019), Lecture 9, Theorem 15 (advantage <= o(1) + size/Omega(n^(k/4)) at threshold density). Cited in round 1355 (Lemma PREC, C1317). A literature check for negation-limited lower bounds after 2005 is pending.

- Rossman, B., Correlation bounds against monotone NC^1, CCC 2015, LIPIcs 33, 392-411 (negation lemma via Holley coupling; NC^1 lower bounds with (1/2 - eps) log n negations); Guo, S. and Komargodski, I., Negation-limited formulas, ECCC TR15-026 (formulas with n^(1/2-o(1)) negations); Guo, S., Malkin, T., Oliveira, I. C. and Rosen, A., The power of negations in cryptography, TCC 2015 / ECCC TR15-008; Jukna's log n - 16 log log n bound for multi-output functions as cited in arXiv 1404.7443. Cited in round 1356 (R398).

- Rossman, B., CSC2429 lecture notes, Lectures 8-9 (2019), University of Toronto (approximator bound Pr[f(Y)=1] + Pr[f(N)=0] <= 1 + o(1); threshold-density Theorem 15); Cavalar, B. P., Kumar, M. and Rossman, B., Monotone circuit lower bounds from robust sunflowers, Algorithmica 84 (2022) (n^(Omega(k)) for CLIQUE_(k,n), k <= n^(1/3-o(1)), random negatives below the clique threshold). Cited in round 1357 (R399).

- Alon, N. and Boppana, R. B., The monotone circuit complexity of Boolean functions, Combinatorica 7 (1987) 1-22 (standard accounting with colourings as negatives); Blais, E., Canonne, C., Oliveira, I. C., Servedio, R. A. and Tan, L.-Y., Learning circuits with few negations (2015) (Markov-type decomposition, T = O(2^t)). Cited in round 1358 (F203, R400).

- Round 1359: no new reference (Rossman's 'trim(cl(f))' approximators from CSC2429 Lecture 9, as quoted in round 1357).

- Round 1360: Harris (1960) for the correlation inequality (already listed); no new reference.

- Fischer, M. J., The complexity of negation-limited networks, a brief survey, LNCS 33 (1975) 71-82 (as cited in Amano-Maruoka 2005 and arXiv 1404.7443). Cited in round 1361 (sanity check).

- Round 1362: no new reference.

- Round 1363: no new reference (item 78 synthesis uses Amano-Maruoka, Rossman 2015, Jukna, Guo-Komargodski, Fischer 1975, all already listed).

- Round 1364: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1365: no new reference.

- Round 1366: no new reference.

- Round 1367: no new reference.

- Alweiss, R., Lovett, S., Wu, K., Zhang, J., Improved bounds for the sunflower lemma, STOC 2020 (doi 10.1145/3357713.3384234): robust sunflower lemma, a w-set system of size >= (log w)^w (log log w log(1/beta)/alpha)^(O(w)) contains an (alpha, beta)-robust sunflower. Used in round 1368 (R410).
- Cavalar, B. P., Kumar, M., Rossman, B., Monotone circuit lower bounds from robust sunflowers, LATIN 2020 (LNCS 12118, 311-322) and Algorithmica 84 (2022) 3655-3685: exp(n^(1/2 - o(1))) monotone lower bound for an explicit function; robust clique-sunflowers give n^(Omega(k)) for CLIQUE for all k <= n^(1/3 - o(1)). Cited in round 1368 as the vertex-level direction.
- Li, X., Lovett, S., Zhang, J., Sunflowers and quasi-sunflowers from randomness extractors, APPROX-RANDOM 2018, LIPIcs 116, 51:1-13. Cited in round 1368 (quasi-sunflower background).
- Rossman, B., The monotone complexity of k-clique on random graphs, SIAM J. Comput. 43 (2014) 256-279 (quasi-sunflowers; threshold density). Cited in round 1368.

- Round 1369: Erdos-Rado sunflower lemma (classical, l! (r-1)^l) and Harris (1960) used; no new reference.

- Round 1370: no new reference (Markov's inequality; the clique-family construction is ours).

- Round 1371: Harris (1960) and Chernoff bounds used; no new reference.

- Round 1372: no new reference.

- Round 1373: no new reference.

- Round 1374: Shapley value (cooperative game theory, standard) used for order-averaged charges; pequalnp FETCH_HEAD 4db4bf9 unchanged; no new reference.

- Round 1375: no new reference (Shapley value as in round 1374).

- Round 1376: Owen's multilinear extension formula for the Shapley value (standard in cooperative game theory) used; no new bibliographic reference recorded.

- Round 1377: no new reference.

- Round 1378: no new reference.

- Round 1379: no new reference.

- Round 1380: Owen's coalitional value (Shapley value with a priori unions; standard in cooperative game theory) used; no new bibliographic reference recorded.

- Round 1381: no new reference.

- Round 1382: no new reference.

- Round 1383: no new reference.

- Round 1384: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Alon, N., Spencer, J. H., The Probabilistic Method (Wiley), chapter on Janson's inequality: P[no B_i] <= exp(-mu + Delta/2) and, for Delta >= mu, <= exp(-mu^2/(2 Delta)). Used in round 1385 (R428); constants quoted from memory, to be checked.

- Round 1386: Janson's inequality and its extended form confirmed by web search (statements as in Alon-Spencer, The Probabilistic Method, Theorems 8.1.1 and 8.1.2: Delta over ordered intersecting pairs; e^(-mu + Delta/2); e^(-mu^2/(2 Delta)) for Delta >= mu).

- Round 1387: no new reference.

- Round 1388: no new reference.

- Round 1389: no new reference.

- Round 1390: no new reference.

- Round 1391: Janson's lower-tail inequality (as in round 1386) used; no new reference.

- Round 1392: no new reference.

- Round 1393: no new reference.

- Round 1394: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1395: Russo's formula (Margulis-Russo: d/dp P_p[A] = sum over edges of the probability that the edge is pivotal) used; standard, no new bibliographic entry.

- Round 1396: no new reference.

- Round 1397: no new reference.

- Round 1398: no new reference.

- Round 1399: no new reference.

- Round 1400: no new reference.

- Round 1401: no new reference.

- Round 1402: no new reference.

- Round 1403: no new reference.

- Round 1404: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1405: no new reference.

- Round 1406: no new reference.

- Round 1407: no new reference (Razborov's approximation method is the p = 0 case of C1336, as already cited in LITERATURE.md).

- Round 1408: no new reference (Harris inequality and the second-moment bound as already cited).

- Round 1409: no new reference.

- Round 1410: no new reference.

- Round 1411: no new reference.

- Round 1412: no new reference (Harris inequality and Janson-type counting as already cited).

- Round 1413: no new reference (Cauchy-Schwarz second-moment bound; pivotality/influence as in Russo's formula, standard).

- Round 1414: Janson's inequality (Alon-Spencer, The Probabilistic Method, Theorem 8.1.1, already cited) used for the corrected output step; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1415: K. Joag-Dev and F. Proschan, Negative association of random variables with applications, Annals of Statistics 11 (1983) 286-295 (sampling without replacement is negatively associated); used in Lemma EXP (R458).

- Round 1416: no new reference (the branching bound on minimal transversals of bounded-size hypergraph edges is standard).

- Round 1417: no new reference.

- Round 1418: no new reference.

- Round 1419: no new reference (covering designs used only as an explicit construction).

- Round 1420: no new reference.

- Round 1421: P. Erdős and R. Rado, Intersection theorems for systems of sets, J. London Math. Soc. 35 (1960) 85-90 (sunflower lemma: more than (p-1)^l l! sets of size l contain a sunflower with p petals); used in Lemma RZ (R464). Razborov's approximation method (already cited).

- Round 1422: no new reference.

- Round 1423: no new reference.

- Round 1424: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1425: no new reference.

- Round 1426: no new reference.

- Round 1427: no new reference.

- Round 1428: no new reference.

- Round 1429: Janson's inequality (Alon-Spencer, Theorem 8.1.1, already cited), applied to principal certificate events.

- Round 1430: no new reference (second-moment method via Cauchy-Schwarz, standard).

- Round 1431: no new reference.

- Round 1432: no new reference.

- Round 1433: no new reference.

- Round 1434: no new reference; pequalnp FETCH_HEAD 4db4bf9 unchanged.

- Round 1435: no new reference.

- Round 1436: no new reference.

- Round 1437: no new reference (the sunflower obstruction is the one addressed by Razborov's approximation method and its robust-sunflower refinements, as already cited).

- Round 1438: R. Alweiss, S. Lovett, K. Wu, J. Zhang, Improved bounds for the sunflower lemma, Annals of Mathematics 194 (2021) 795-815 (spread lemma; used as the decomposition tool proposed in C1360).

- Round 1439: no new reference (spread notion as in Alweiss-Lovett-Wu-Zhang, already cited).

- Round 1440: no new reference.

- Round 1441: no new reference.

- Round 1442: B. Rossman, The monotone complexity of k-clique on random graphs, FOCS 2010, 193-201; SIAM J. Comput. 43(1) (2014) 256-279 (average-case monotone complexity of k-Clique at threshold is n^(k/4 + O(1)), quasi-sunflowers). B. Rossman, On the constant-depth complexity of k-clique, STOC 2008, 721-730 (omega(n^(k/4)) for AC0).

- Round 1443: B. P. Cavalar, M. Kumar, B. Rossman, Monotone circuit lower bounds from robust sunflowers, Algorithmica 84 (2022) 3655-3685 (n^(Omega(k)) monotone lower bound for CLIQUE for k <= n^(1/3-o(1)) via robust clique-sunflowers). B. Rossman, CSC2429 lecture notes (2019), lecture 8: n^(Omega(k)) monotone size of k-CLIQUE under G(n,m) would imply P != NP.

- Round 1444: slice functions and the replacement of negated literals by threshold functions (Berkowitz, 1982) used in R487; quoted, not reproved.

- Round 1445: no new references (R488 uses only exact counting on G(n,m)).

- Round 1446: no new references (R489 uses exact counting on G(n,m) and Janson's inequality as in audit run 102).

- Round 1447: Erdős-Rado sunflower lemma (P. Erdős, R. Rado, Intersection theorems for systems of sets, J. London Math. Soc. 35 (1960) 85-90), applied to non-edge sets in R490 (iii).

- Round 1448: Janson's inequality and its Boppana-Spencer proof, and the extended form for Delta >= mu (standard; e.g. Alon-Spencer, The Probabilistic Method, chapter 8), adapted to mixed conjunctions in R491.

- Round 1449: low-degree heuristic for planted clique (constant-degree tests have polynomially small advantage when k is far below sqrt(n)) recorded as context only, without a specific citation.

- Round 1450: A. A. Razborov, On the method of approximations, STOC 1989 (limits of the approximation method for general circuits), context for F238.

- Round 1451: A. A. Razborov, S. Rudich, Natural proofs, J. Comput. System Sci. 55 (1997) 24-35; Razborov-Smolensky polynomial approximation of AC0[p] circuits (Razborov 1987, Smolensky 1987), context for R494.

- Round 1452 (web search): planted clique conjecture as hardness assumption, quasi-polynomial algorithm for all k (survey-level sources); A. Juels, M. Peinado, Hiding cliques for cryptographic security (Designs, Codes and Cryptography, 2000); D. Abram, A. Beimel, Y. Ishai et al., Cryptography from planted graphs: security with logarithmic-size messages (IACR eprint 2023/1929); I. C. Oliveira, R. Santhanam, Hardness magnification for natural problems (FOCS 2018); I. C. Oliveira, J. Pich, R. Santhanam, Hardness magnification near state-of-the-art lower bounds (CCC 2019; Theory of Computing 17 (2021)); L. Chen, S. Hirahara, I. C. Oliveira, J. Pich, N. Rajgopal, R. Santhanam, Beyond natural proofs: hardness magnification and locality (ECCC TR19-168); J. Hastad, R. Impagliazzo, L. Levin, M. Luby (PRG from OWF, SIAM J. Comput. 1999); O. Goldreich, S. Goldwasser, S. Micali, How to construct random functions (J. ACM 1986).

- Round 1453: Yao's XOR lemma (A. C. Yao, FOCS 1982; see Goldreich-Nisan-Wigderson, On Yao's XOR lemma) used for amplification in R496 (iv).

- Round 1454: B. Rossman, On the constant-depth complexity of k-clique (STOC 2008; n^(k/4) for AC0), context for item 88; Razborov-Smolensky approximation of AC0[p] by low-degree polynomials (Razborov 1987, Smolensky 1987).

- Round 1455: no new references (R498 uses exact hypergeometric character sums); the real low-degree heuristic for planted clique is recorded as context only.

- Round 1456 (web search): B. Rossman, On the constant-depth complexity of k-clique (STOC 2008) and Amano's matching AC0 upper bound; Y. Chen, J. Flum, Some lower bounds in parameterized AC0 (MFCS 2016; AC0 cannot distinguish a random graph from one with a planted clique of any size); On optimal distinguishers for Planted Clique (arXiv 2505.01990; low-degree advantage about k^2/(sqrt(2) n)); J. Mardia, K. A. Verchand, A. S. Wein, Low-degree phase transitions for detecting a planted clique in sublinear time (arXiv 2402.05451); Hirahara-Shimizu random self-reductions for planted clique (cited there).

- Round 1457: standard facts used: the inner-product (bent) function has all Fourier coefficients of absolute value 2^(-N/2); Razborov-Smolensky: MAJORITY and MOD3 need GF(2) degree Omega(sqrt(N)) for constant-error approximation.

- Round 1458: Dickson's theorem (canonical form of quadratic forms over GF(2)), standard; used in R501 (iv).

- Round 1459: classical fact used: over the uniform measure a GF(2) quadratic form of rank 2r has bias exactly 0 or +-2^(-r) (Dickson); C1376 is a p-biased extension conjectured here, not taken from the literature.

- Round 1460: no new references (symplectic Schur complement and ranks of alternating matrices over GF(2) are standard linear algebra).

- Round 1461: no new references.

- Round 1462: standard linear algebra: for symmetric or skew-symmetric matrices the rank equals the largest order of a nonsingular principal submatrix; nullity theorem (nullity of a principal submatrix of a nonsingular matrix equals that of the complementary principal submatrix of the inverse), mentioned for C1379.

- Round 1463: no new references.

- Round 1464: standard fact used in R507: the rank of an alternating matrix is twice the largest order of a nonzero principal Pfaffian, which requires a perfect matching of the induced graph.

- Round 1465: no new references.

- Round 1466: no new references.

- Round 1467: standard fact used: stochastic order is preserved under independent sums and mixtures (coupling characterization).

- Round 1468: van der Corput / Cauchy-Schwarz differencing (standard in Gowers-norm arguments), adapted here to p-biased measures.

- Round 1469: the bias of a GF(2) quadratic form under the uniform measure is at most 2^(-rank/2) (Dickson), used in R512 (ii).

- Round 1470: no new references.

- Round 1471: no new references.

- Round 1472: Hall marriage theorem (standard), proposed for C1387.

- Round 1473: no new references.

- Round 1474: no new references (audit run 110 findings recorded).

- Round 1475: standard linear algebra over GF(2): for an alternating matrix B, col(B) = ker(B)^perp.

- Round 1476: no new references.

- Round 1477: standard linear algebra (rank change under deleting a row and column of a symmetric or alternating matrix).

- Round 1478: no new references.

- Round 1479: no new references.

- Round 1480: no new references (fill-in is the standard notion from sparse elimination, here for symplectic pivots).

- Round 1481: no new references (fractional matching / transportation duality is standard).

- Round 1482: no new references.

- Round 1483: no new references.

- Round 1484: no new references.

- Round 1485: no new references.

- Round 1486: standard substitution q = t/(1+t) for certifying nonnegativity of Bernstein-type polynomials on [0,1].

- Round 1487: no new references.

- Round 1488: no new references.

- Round 1489: no new references (audit run 112 recorded).

- Round 1490: integrality of the bipartite matching polytope (fractional perfect matching implies integral matching), standard (Schrijver, Combinatorial Optimization, 2003). Used in R533.

- Round 1491: for an invertible alternating matrix A, (A^(-1))_(uv) = Pf(A with rows and columns u, v deleted)/Pf(A) up to sign (Pfaffian cofactor expansion, standard). Over F2 with A the adjacency matrix of a graph, Pf counts perfect matchings mod 2. Used in R534.

- Round 1492: no new external references; Hall theorem and bipartite augmenting paths as before.

- Round 1493: rank-2 alternating matrices over F2 have the form x y^T + y x^T (standard linear algebra); no new external references.

- Round 1494: no new external references. pequalnp-proofs recheck: FETCH_HEAD = 4db4bf9, unchanged.

- Round 1495: the networkx graph atlas (all graphs on up to 7 vertices, 1044 on 7 vertices, following Read and Wilson, An Atlas of Graphs, 1998) used to enumerate 8-vertex graphs up to isomorphism.

- Round 1496: the number of graphs on 8 vertices up to isomorphism is 12346 (OEIS A000088), used as a check of the canonical reduction.

- Round 1497: no new external references (Hall theorem, augmenting paths, as before).

- Round 1498: no new external references. Girth-5 graphs with large degree (e.g. the Robertson graph, the smallest 4-regular graph of girth 5, 19 vertices) are the natural extremal family for R541.

- Round 1499: linear programming via scipy.optimize.linprog (HiGHS); no new mathematical references.

- Round 1500: no new external references.

- Round 1501: binomial tail recursion P(Bin(r, s) >= j) = s P(Bin(r - 1, s) >= j - 1) + (1 - s) P(Bin(r - 1, s) >= j) and Schur complements of principal submatrices (standard linear algebra); no new external references.

- Round 1502: no new external references.

- Round 1503: no new external references.

- Round 1504: no new external references. pequalnp-proofs recheck: FETCH_HEAD = 4db4bf9, unchanged.

- Round 1505: no new external references.

- Round 1506: no new external references.

- Round 1507: no new external references.

- Round 1508: no new external references.

- Round 1509: no new external references.

- Round 1510: integer programming via scipy.optimize.milp (HiGHS); no new mathematical references.

- Round 1511: no new external references.

- Round 1512: no new external references.

- Round 1513: no new external references.

- Round 1514: exact real-root isolation with sympy (Poly.intervals); no new mathematical references. pequalnp-proofs recheck: FETCH_HEAD = 4db4bf9, unchanged.

- Round 1515: no new external references; the van der Corput / Cauchy-Schwarz structure is standard (Gowers norm arguments), used here in the biased form R511, R526.

- Round 1516: bias-implies-low-rank theorems over the uniform measure: B. Green and T. Tao, The distribution of polynomials over finite fields, with applications to the Gowers norms, Contrib. Discrete Math. 4 (2009); T. Kaufman and S. Lovett, Worst case to average case reductions for polynomials, FOCS 2008. Cited only as uniform-measure analogues of C1410.

- Round 1517: dimension of the solution space of the Sylvester equation BX = XA in terms of common eigenvalues and Jordan blocks (classical; e.g. F. R. Gantmacher, The Theory of Matrices, Vol. 1, Chapter VIII).

- Round 1518: no new external references (random symmetric matrices over F2 are only tested numerically here).

- Round 1519: no new external references (the subspace bound is the standard pivot argument for product measures).

- Round 1520: no new external references.

- Round 1521: no new external references.

- Round 1522: partition rank of tensors and its relation to analytic rank (bias of trilinear forms) are the uniform-measure analogues of C1413/C1414; known polynomial bounds are due to several authors (e.g. Janzer; Milicevic, 2019), cited here only as motivation, not used.

- Round 1523: no new external references.

- Round 1524: no new external references. pequalnp-proofs recheck: FETCH_HEAD = 4db4bf9, unchanged.

- Round 1525: A. A. Razborov (1987) and R. Smolensky (1987): AC0[parity] circuits of size s and depth h are approximated by GF(2) polynomials of degree (log s)^(O(h)); cited for the degree requirement in 390.2.

- Round 1526: no new external references.

- Round 1527: no new external references.

- Round 1528: no new external references (the identity h^2 = aug(h) in the group algebra of an elementary abelian 2-group is standard).

- Round 1529: used the standard facts that Reed-Muller codes RM(r, m) are spanned by indicators of affine subspaces of codimension <= r and that the dual of RM(r, m) is RM(m - r - 1, m) (MacWilliams and Sloane, The Theory of Error-Correcting Codes, 1977, Chapter 13).

- Round 1530: S. Kaufman and S. Lovett, Worst case to average case reductions for polynomials, FOCS 2008: a degree-d polynomial over a prime field with bias at least delta is a function of c(d, delta) polynomials of degree at most d - 1 (all d and p, including d >= p). Used in R573 for d = 3, p = 2.

- Round 1531: the uniform van der Corput step |E(-1)^F|^2 = E_h E(-1)^(D_h F) and the identity ||(-1)^Q||_(U^2)^4 = 2^(-rank) for quadratic Q are standard (Gowers norms); no new references.

- Round 1532: no new external references (the rank bound P(rank <= t) <= C(r, t) max P(row in a t-dimensional subspace)^(r - t) is elementary).

- Round 1533: no new external references.

- Round 1534: pequalnp-proofs recheck: git fetch --depth=1 gives FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, identical to the recorded 4db4bf9; nothing new. Next recheck in round 1544.

- Round 1535: no new external references (girth-5 graphs with order n^(3/2) edges, e.g. from incidence structures of projective planes, are classical extremal graph theory; not used in a proof yet).

- Round 1536: used the projective plane PG(2, q) (q prime; q^2 + q + 1 points and lines, q + 1 points per line, two lines meeting in exactly one point), whose incidence graph is C4-free, and the Kovari-Sos-Turan bound O(n^(3/2)) for C4-free bipartite graphs (T. Kovari, V. T. Sos, P. Turan, On a problem of K. Zarankiewicz, Colloquium Mathematicum 3 (1954)).

- Round 1537: Janson inequality (S. Janson, T. Luczak, A. Rucinski, Random Graphs, Wiley 2000, Theorem 2.14 and Chapter 2): for fixed j and constant p, P(G(m, p) has no K_j) <= exp(-Omega(m^2)); used in R580 for fixed s. The biased Schwartz-Zippel bound (a nonzero F2 polynomial of degree D is nonzero with probability >= min(p, 1 - p)^D under independent bits) is proved inline by induction.

- Round 1538: Janson inequality in the form P(X = 0) <= exp(-min(mu/2, mu^2/(2 Delta))) with Delta the sum over ordered pairs of distinct overlapping copies (S. Janson, T. Luczak, A. Rucinski, Random Graphs, Wiley 2000, Theorem 2.18); hypergeometric overlap bound P(|J cap J1| = i) <= C(j, i)(j/m)^i elementary.

- Round 1539: no new external references.

- Round 1540: the restriction of triangle parity to a tripartite edge set is the matrix multiplication tensor <w, w, w> over F2; no new references needed.

- Round 1541: no new external references.

- Round 1542: no new external references.

- Round 1543: the U^3 inverse theorem over F2^n (B. Green and T. Tao, An inverse theorem for the Gowers U^3(G) norm, Proc. Edinburgh Math. Soc. 51 (2008); A. Samorodnitsky, Low-degree tests at large distances, STOC 2007) gives, for uniform directions, that a large U^3 norm forces correlation with a quadratic phase; R586 reduces the planted cubic problem to a biased-direction analogue (C1429), for which no reference is known to us.

- Round 1544: pequalnp-proofs recheck: FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, identical to 4db4bf9; nothing new. Next recheck in round 1554.

- Round 1545: Bogolyubov lemma in F2^n (if |A| >= alpha 2^n then A + A + A + A contains a subspace of codimension <= alpha^(-2)), see B. Green, Finite field models in additive combinatorics, Surveys in Combinatorics 2005; U^3 inverse theorem over F2^n: B. Green and T. Tao, An inverse theorem for the Gowers U^3(G) norm, Proc. Edinburgh Math. Soc. 51 (2008), and A. Samorodnitsky, Low-degree tests at large distances, STOC 2007; Kaufman-Lovett FOCS 2008 as before.

- Round 1546: no new external references.

- Round 1547: no new external references (R590 uses Dickson normal form, Fourier expansion of Phi and MIXED-PIVOT).

- Round 1548: no new external references.

- Round 1549: no new external references.

- Round 1550: spaces of matrices of bounded rank (Flanders-type dimension bounds, compression versus primitive spaces) are classical; we do not cite a specific theorem because we have not verified a version for alternating matrices over F2, and C1434 is stated as an open assumption.

- Round 1551: no new external references (Kaufman-Lovett 2008 as before).

- Round 1552: no new external references.

- Round 1553: no new external references.

- Round 1554: pequalnp-proofs recheck: FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, identical to 4db4bf9; nothing new. Next recheck in round 1564.

- Round 1555: no new external references.

- Round 1556: no new external references (the random choice with (1 - alpha)^(3 Delta) is the standard independent-set style first-moment argument).

- Round 1557: the parity identity e3 = e1 e2 for elementary symmetric polynomials over F2 (Lucas theorem: C(w,3) is odd iff the two lowest bits of w are 1) is classical; no new references.

- Round 1558: no new external references.

- Round 1559: tricoloured sum-free sets in F2^n are classical objects in additive combinatorics (slice-rank upper bounds of the form c^n with c < 2 are known); we use only the elementary tensor-power construction and an explicit set found by computer, and cite no bound.

- Round 1560: the random-deletion argument of R603 is the standard alteration method for independent sets in graphs and 3-uniform hypergraphs (as in the probabilistic method texts of Alon and Spencer); the rank statement for random alternating matrices is used only in the crude form E 2^(-rank) = O(2^(-order)).

- Round 1561: RANK-SPAN uses the rank-metric code viewpoint (spaces of matrices with a minimum-rank condition, as in the theory of rank-metric codes); only the elementary fact that two elements of rank < r/2 differ by an element of rank < r is used.

- Round 1562: flattening ranks of tensor networks (here a 4-cycle of matrices) are studied over the reals in algebraic statistics and quantum information; we use no result from that literature, and the F2 random-matrix statement C1442 is new to this repository.

- Round 1563: no new external references; R606 uses only Chernoff bounds and the repository RANDOM-RANK lemma (R575).

- Round 1564: pequalnp-proofs recheck: FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, equal to 4db4bf9, nothing new; next recheck in round 1574.

- Round 1565: Koenig theorem (maximum matching = minimum vertex cover in bipartite graphs) is used in R608 (i); no new external references.

- Round 1566: used only standard finite-field facts (the trace form Tr(a y z) is nondegenerate for a != 0; r consecutive values of a nonzero linear recurrence sequence Tr(gamma alpha^j) are not all zero). Rank-metric codes from multiplication in F_(2^r) are classical; no specific external result is cited.

- Round 1567: the Gilbert-Varshamov bound (binary linear codes of rate R < 1 - H(delta) and relative distance delta exist) is used in R610; this is a standard result found in coding theory textbooks such as MacWilliams and Sloane, The Theory of Error-Correcting Codes.

- Round 1568: no new external references; R611 uses only the elementary inequality rank Y + rank(Y + W) >= rank W and the repository RANDOM-RANK lemma.

- Round 1569: the identity E_(x,y) (-1)^(x^T M y) = 2^(-rank M) over F2 is standard (Fourier analysis of bilinear forms); no specific reference is needed.

- Round 1570: no new external references.

- Round 1571: no new external references; HYPERCUBE is the elementary observation that a set with all pairwise sums in L lies in a translate of L.

- Round 1572: no new external references.

- Round 1573: no new external references.

- Round 1574: pequalnp-proofs recheck: FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, equal to 4db4bf9, nothing new; next recheck in round 1584.

- Round 1575: no new external references; MASKED-RANDOM-RANK is the standard union-bound proof of rank lower bounds for random matrices with independent entries (as in R575), applied to a masked matrix.

- Round 1576: the light-subspace count is a standard random-code argument (row-echelon revealing of a random matrix with independent entries and a volume bound for Hamming balls via the binary entropy function); no specific external result is cited.

- Round 1577: no new external references; BILINEAR-LIGHT uses only Hamming-ball volume bounds via the binary entropy function and the repository RANDOM-RANK lemma.

- Round 1578: no new external references.

- Round 1579: no new external references.

- Round 1580: no new external references.

- Round 1581: the analytic rank of a trilinear form (the quantity -log2 P(T(x, y, .) = 0)) is the notion introduced by Gowers and Wolf in their work on higher-order Fourier analysis over finite fields; we use only its definition.

- Round 1582: the comparison between analytic rank and partition rank of trilinear forms (they agree up to constant factors over finite fields; results of this type are due to Lovett and to Cohen and Moshkovitz among others) is mentioned only as a possible route; it is not used.

- Round 1583: no new external references.

- Round 1584: pequalnp-proofs recheck: FETCH_HEAD = 4db4bf951404b36631eab8311508cfb712268273, equal to 4db4bf9, nothing new; next recheck in round 1594.

- Round 1585: no new external references (Chernoff bounds and the entropy bound for Hamming balls are standard).

- Round 1586: no new external references.

- Round 1587: no new external references.

- Round 1588: no new external references.

- Round 1589: no new external references.

- Round 1590: no new external references.

- Round 1591: the fact that the permanent and the determinant agree over fields of characteristic 2 is standard.

- Round 1592: no new external references.

- Round 1593: no new external references.

- Round 1594: no new external references (analytic rank as in R623/R628; pequalnp clone unchanged at 4db4bf9).

- Round 1595: no new external references.

- Round 1596: Odlyzko lemma (a vector with independent entries, each taking its likelier value with probability at most 1 - q/2 on s coordinates, lies in a fixed subspace of dimension r with probability at most (1 - q/2)^(s - r)); a standard tool in random matrix theory over finite fields, used here only in this elementary form.

- Round 1597: no new external references (the Hamming-ball volume bound sum over j < beta n of C(n,j) <= 2^(H(beta) n) is standard).

- Round 1598: no new external references.

- Round 1599: no new external references (RANDOM-RANK R575 and Chernoff bounds only).

- Round 1600: no new external references (the Hamming-ball maximality at the mode is proved directly in R643).

- Round 1601: the monotonicity of analytic rank under restriction and its subadditivity are known results on the analytic rank of tensors (S. Lovett, The analytic rank of tensors and its applications, Discrete Analysis 2019); R644 (i) and (ii) are proved directly for the coordinate case and do not depend on that paper.

- Round 1602: no new external references (the PIVOT bound is the elementary fact that r pivot coordinates of a codimension-r subspace are determined by the others).

- Round 1603: no new external references.

- Round 1604: no new external references; pequalnp clone unchanged at 4db4bf9.

- Round 1605: no new external references (the independence number of G(m,p) is of order log m, a classical fact).

- Round 1606: no new external references.

- Round 1607: no new external references.

- Round 1608: no new external references.

- Round 1609: no new external references (Laplace expansion and the Schwartz-Zippel-type bound that a nonzero multilinear polynomial of degree d over F2 is nonzero with probability >= 2^(-d) are standard).

- Round 1610: Janson inequality (lower tail for the number of copies of a fixed subgraph in a random graph) is used in Section 7 (b) of proofs/SGEN_MULTIPARTITE_CLAUDE.md; it is standard (Janson, Luczak, Rucinski, Random Graphs, Wiley 2000).

- Round 1611: no new external references (the Shearer and Loomis-Whitney inequalities are mentioned only as analogies for C1478).

- Round 1612: Janson inequality in the form P(X = 0) <= exp(-mu^2/(2(mu + Delta))) (Janson, Luczak, Rucinski, Random Graphs, Wiley 2000, Theorem 2.18); used in Section 11 of proofs/SGEN_MULTIPARTITE_CLAUDE.md.

- Round 1613: no new external references.

- Round 1614: no new external references; pequalnp clone unchanged at 4db4bf9.

- Round 1615: no new external references.

- Round 1616: no new external references.

- Round 1617: no new external references (coloops of a matroid lie in every basis, a standard fact).

- Round 1618: no new external references.

- Round 1619: no new external references (the pencil formula is the standard Fourier expression of the analytic rank, as in R623).

- Round 1620: Harris (FKG) inequality and Shearer/Han inequalities are mentioned as candidate tools only; no result is quoted.

- Round 1621: no new external references.

- Round 1622: no new external references.

- Round 1623: Han inequality and Shearer lemma are named as the motivation for the chaining attempt; no result is quoted.

- Round 1624: no new external references; pequalnp clone unchanged at 4db4bf9.

- Round 1625: no new external references.

- Round 1626: no new external references.

- Round 1627: the van der Corput (Cauchy-Schwarz differencing) inequality and the classification of quadratic forms over F2 are standard and are proved inline in proofs/SPARSE_VDC_CLAUDE.md.

- Round 1628: Analytic rank versus slice/partition rank for trilinear forms over finite fields: ark <= srk is standard; srk <= C ark (linear bound) is due to Adiprasito, Kazhdan and Ziegler and, independently, Cohen and Moshkovitz; A. Lampert, Slice rank and analytic rank for trilinear forms, Discrete Analysis 2025:25, gives an elementary proof in which the linear forms of the slice-rank decomposition are obtained by fixing coordinates. A 2026 preprint by Q. Chen and K. Ye claims the equivalence of partition and analytic rank for every order over every finite field (not used here, not checked).
- Round 1629: no new references; the value srk = N for the diagonal tensor (Tao, Sawin) is used as an exact check.
- Round 1630: no new references.
- Round 1631: no new references.
- Round 1632: no new references.
- Round 1633: no new references.
- Round 1634: pequalnp-proofs rechecked: FETCH_HEAD unchanged at 4db4bf9 (no new content since round 1624).
- Round 1635: no new references.
- Round 1636: no new references.
- Round 1637: slice rank of the diagonal tensor equals its size and slice rank does not increase under restriction (Tao, 2016 blog post on the cap set bound; Sawin and Tao notes). Used in R678.
- Round 1638: no new references (R679 uses only Jensen, Chernoff-free row counting and the symmetry of the bias of a trilinear form).
- Round 1639: no new references.
- Round 1640: A. Samorodnitsky, Low-degree tests at large distances, STOC 2007 (arXiv math/0604353): inverse theorem for the U3 norm of Boolean functions on F2^n (large U3 norm implies correlation with a quadratic phase); used with Kaufman-Lovett (FOCS 2008, already cited) in R681.
- Round 1641: no new references.
- Round 1642: J. Draisma and T. Karam, On subtensors of high partition rank, arXiv 2303.03485 (2023): polynomial F_d, G_d such that partition rank at least G_d(r) gives an F_d(r) x ... x F_d(r) subtensor of partition rank at least r, over any field. Also T. Karam, High-rank subtensors of high-rank tensors, arXiv 2207.08030. Used in R683.
- Round 1643: A. Lampert, Slice rank and analytic rank for trilinear forms, Discrete Analysis 2025:25 (arXiv 2404.19704): for any finite field F_q and trilinear form f, srk(f) <= 5 ark(f) + 4 log_q(ark(f) + 1) + 29, with the linear forms of the decomposition obtained by fixing coordinates. Cohen-Moshkovitz (arXiv 2102.10509) prove equivalence over large enough fields only. Moshkovitz-Zhu (arXiv 2211.05780): quasi-linear bound for every finite field and every order.
- Round 1644: pequalnp-proofs rechecked: FETCH_HEAD unchanged at 4db4bf9.
- Round 1645: S. Lovett, R. Meshulam, A. Samorodnitsky, Inverse conjecture for the Gowers norm is false, STOC 2008; B. Green and T. Tao, The distribution of polynomials over finite fields, with applications to the Gowers norms, Contrib. Discrete Math. 4 (2009): the symmetric quartic over F2 has large U4 norm and small correlation with cubic phases. T. Tao and T. Ziegler, The inverse conjecture for the Gowers norm over finite fields in low characteristic, Annals of Combinatorics (2012): non-classical polynomial phases. Used in F351 and C1485.
- Round 1646: L. Milicevic, Polynomial bound for partition rank in terms of analytic rank, GAFA 2019 (arXiv 1902.09830), any finite field; independently M. Janzer (Discrete Analysis 2020); G. Moshkovitz and D. G. Zhu, Quasi-linear relation between partition and analytic rank (arXiv 2211.05780), every finite field up to a logarithmic factor. Used in R687.
- Round 1647: no new references; the structure of non-classical polynomials over F2 (degree d, depth j, Q = sum over j of integer polynomials of degree <= d - j divided by 2^(j+1)) is from Tao-Ziegler (Annals of Combinatorics 2012), cited in round 1645.
- Round 1648: no new references.
- Round 1649: no new references.
- Round 1650: hypotheses of the external theorems as stated in the sources (for audit run 135): Draisma-Karam, any field, subtensor = entry restriction to a product of index sets; Lampert, any finite field F_q; Milicevic, finite fields F_q.
- Round 1651: no new references.
- Round 1652: bias implies low rank for classical polynomials over every fixed prime field, F2 included: Green-Tao (d < p) and Kaufman-Lovett (all d); quoted in the search results of this round as Theorem 3.15 of arXiv 2605.00995 (a 2026 paper, statement only). A non-classical version over F2 was not located in this search.
- Round 1653: A. Bhattacharyya, E. Fischer, H. Hatami, P. Hatami, S. Lovett, Every locally characterized affine-invariant property is testable (arXiv 1212.3849, STOC 2013): stated for F = F_p with p > 2 fixed; contains an equidistribution result for high-rank non-classical polynomials and a decomposition of polynomials with large Gowers norm into functions of few low-degree non-classical polynomials (abstract, as returned by web search).
- Round 1654: pequalnp-proofs rechecked: FETCH_HEAD unchanged at 4db4bf9.
- Round 1655: T. Tao and T. Ziegler, The inverse conjecture for the Gowers norm over finite fields in low characteristic, Annals of Combinatorics 16 (2012), arXiv 1101.1469: for any finite field, a bounded function with large U^(s+1) norm correlates with e(P), P non-classical of degree at most s; the proof uses new results on the structure and equidistribution of non-classical polynomials (abstract, from web search). This settles C1490 (a).
- Round 1656: no new references.
- Round 1657: no new references.
- Round 1658: no new references (audit run 136 asks whether the BFHHL abstract says p > 2 and whether Tao-Ziegler contains C1490 (b); the first is as recorded in round 1653 from the search result text; the second remains unconfirmed, and C1490 (b) in degree 3 is now proved directly in R698).
- Round 1659: no new references.
- Round 1660: no new references (Gowers-Hoelder inequality ||f||_(U^k) <= ||f||_(L^(2^k/(k+1))) used as standard; checked exactly in R701).
- Round 1661: no new references.
- Round 1662: E. Naslund, The partition rank of a tensor and k-right corners in F_q^n, J. Combin. Theory Ser. A (2020): partition rank of a diagonal tensor equals the number of nonzero diagonal entries (cited for R703 (iv), not opened).
- Round 1663: no new references.
- Round 1664: no new references; pequalnp clone unchanged (4db4bf9).
- Round 1665: no new references.
- Round 1666: no new references.
- Round 1667: no new references (Green-Tao and Bhowmick-Lovett named in C1495 only as the classical analogues, not used).
- Round 1668: no new references.
- Round 1669: no new references.
- Round 1670: no new references.
- Round 1671: geometric rank (Kopparty, Moshkovitz, Zuiddam, Geometric rank of tensors and subrank of matrix multiplication) named as a candidate tool in C1496, not used.
- Round 1672: no new references.
- Round 1673: no new references.
- Round 1674: no new references; pequalnp clone unchanged (4db4bf9).
- Round 1675: no new references.
- Round 1676: no new references.
- Round 1677: Sauer-Shelah lemma (standard; used as a known theorem).
- Round 1678: no new references.
- Round 1679: Lucas theorem (standard).
- Round 1680: BFHHL (arXiv 1212.3849), abstract as a web search result: results use a Gowers inverse theorem by Tao and Ziegler for low characteristic fields that decomposes any polynomial with large Gowers norm into a function of a small number of low-degree non-classical polynomials. Tao, Ziegler, The inverse conjecture for the Gowers norm over finite fields in low characteristic (2012): full text not opened; exact statement of the decomposition (norm index, degrees) to be confirmed.
- Round 1681 (web search snippets only): Tao, Ziegler, The inverse conjecture for the Gowers norm over finite fields in low characteristic (arXiv 1101.1469): for large ||f||_(U^(s+1)) there is a (non-classical) polynomial P of degree at most s such that f correlates with e(P). Green, Tao, The distribution of polynomials over finite fields, with applications to the Gowers norms (arXiv 0711.3191): the quartic symmetric polynomial S4 on F2^n has large U4 norm but does not correlate strongly with any cubic polynomial (also found by Lovett, Meshulam, Samorodnitsky). Hatami, Hatami, Lovett, Higher-order Fourier analysis and applications (Foundations and Trends in TCS 13(4), 2019): contains chapters on non-classical polynomials, the inverse Gowers theorem and rank and regularity (table of contents only).
- Round 1682: no new references.
- Round 1683: no new references.
- Round 1684: no new references; pequalnp clone unchanged (4db4bf9).
- Round 1685: per audit run 140, H-TZ appears as Theorem 1.20 (GIP(s), all prime fields) of Tao-Ziegler arXiv 1101.1469 (AI web read by the auditor; human confirmation on the published text pending).
- Round 1686: Tao-Ziegler Theorem 1.20 used in R726 exactly as recorded by audit run 140 (GIP(s) true for all F and s: a polynomial Q of degree <= s + 1 with ||e(Q)||_(U^(s+1)) >= delta is a function of K(delta, s, F) polynomials of degree <= s with values in T); human confirmation on the published text pending.
- Round 1687: Tao-Ziegler Theorem 1.20 additionally used with s = 1, 2 (same recorded statement, all s).
- Round 1688: no new references.
- Round 1689 (web search snippets): J. Tidor, Quantitative bounds for the U4-inverse theorem over low characteristic finite fields, Discrete Analysis 2022:14 (first quantitative U4 inverse bounds for p = 2, 3; symmetrization and integration of low-characteristic trilinear forms); L. Milicevic, Quantitative inverse theorem for Gowers uniformity norms U5 and U6 in F2^n (arXiv 2207.01591); L. Milicevic, Quasipolynomial inverse theorem for the U4(F_p^n) norm (arXiv 2410.08966); W. T. Gowers, L. Milicevic, A quantitative inverse theorem for the U4 norm over finite fields (arXiv 1712.00241). These are correlation-form inverse theorems; their use for the measurability form is not claimed.
- Round 1690: no new references.
- Round 1691 (web search snippets only): B. Rossman, On the constant-depth complexity of k-clique (STOC 2008) and thesis Average-case complexity of detecting cliques (MIT 2010): average-case k-clique requires about n^(k/4) size for bounded-depth and monotone circuits; Y. Chen, J. Flum, Some lower bounds in parameterized AC0 (MFCS 2016, arXiv 1606.08014): a strong AC0 version of the planted clique conjecture; D. Gamarnik, E. Mossel, I. Zadik, Sharp thresholds imply circuit lower bounds: from random 2-SAT to planted clique (arXiv 2311.04204): exponential-in-n^(Theta(1/d)) size lower bounds for depth d circuits; J. Mardia, K. A. Verchand, A. S. Wein, Low-degree phase transitions for detecting a planted clique in sublinear time (COLT 2024); arXiv 2611.11701 (planted clique and noisy k-LIN public-key encryption) states fooling bounds for degree d polynomials over F2 for noisy k-XOR distributions.
- Round 1692: no new references.
- Round 1693: no new references.
- Round 1694: no new references; pequalnp clone unchanged (4db4bf9).
- Round 1695: no new references (E1-E4 of proofs/FIXED_DEGREE_PLANTED_CLAUDE.md collect the recorded statements).
- Round 1696: no new references (the GF(2) degree of symmetric functions via Lucas-type formulas is standard).
- Round 1697: no new references.
- Round 1698 (web search snippets only): E. Viola, Matching Smolensky correlation bound with majority (ECCC TR19-175): degree-d F2 polynomials with correlation Omega(d/n^(1/2)) with majority, matching the O(d/n^(1/2)) bound of Smolensky; E. Chattopadhyay, P. Hatami, S. Lovett, A. Tal, Pseudorandom generators from the second Fourier level and applications to AC0 with parity gates (ECCC 2018/155): Conjecture 1.3 L_(1,2)(Poly_(n,d)) = O(d^2); Iyer, Rao, Reis, Rothvoss, Yehudayoff, Tight bounds on the Fourier growth of bounded functions on the hypercube (ECCC 2021/102): table entry F2 polynomials of degree d: l^l 2^(3 d l) (attributed to CHHL); Chattopadhyay et al., Fourier growth of structured F2-polynomials (arXiv 2107.10797): symmetric degree-d polynomials have L_(1,k)(p) <= Pr[p = 1] O(d)^k; arXiv 2412.10842: degree-2 polynomials have level-k Fourier weight at most (1 + 2^(1/2))^k.
- Round 1699: no new literature; R739 uses only the Fourier expansion of R732.
- Round 1700: no new literature.
- Round 1701: Lovett, The analytic rank of tensors and its applications, Discrete Analysis 2019:7 (arank <= prank; monotonicity under restriction), cited as E5 in FIXED_DEGREE_PLANTED following audit run 142.
- Round 1702 (web search snippets only): Blasiok, Ivanov, Jin, Lee, Servedio, Viola, Fourier growth of structured F2-polynomials and applications (arXiv 2107.10797): symmetric degree-d F2-polynomials have L_(1,k) <= Pr[p = 1] O(d)^k, tight for constant k. Becker, Slote, Volberg, Zhang, Fourier growth of degree 2 polynomials (arXiv 2412.10842): L_(1,k) <= (1 + 2^(1/2))^k for degree <= 2, confirming the CHHL conjecture (c_d^k with c_d = 2^(O(d))) at d = 2. Agrawal, Coin theorems and the Fourier expansion (arXiv 1906.03743): for bias o(1/n) the coin-problem advantage is essentially bias times the level-1 sum, the same mechanism as the first-order planted term here.
- Round 1703: no new literature.
- Round 1704: no new literature; pequalnp repository unchanged (4db4bf9).
- Round 1705: no new literature.
- Round 1706: Chattopadhyay, Hatami, Lovett, Tal, Pseudorandom generators from the second Fourier level and applications to AC0 with parity gates (ITCS 2019): L_(1,1) <= 4d for degree-d F2-polynomials; Conjecture L_(1,2) = O(d^2) (as quoted by Blasiok et al., arXiv 2107.10797, read by the auditor in run 143; the CHLT paper itself not opened).
- Round 1707: no new literature.
- Round 1708: no new literature.
- Round 1709: no new literature.
- Round 1710: no new literature.
- Round 1711: no new literature.
- Round 1712: no new literature.
- Round 1713: no new literature.
- Round 1714: no new literature; pequalnp repository unchanged (4db4bf9).
- Round 1715: no new literature (the Rado criterion for independent transversals is classical matroid theory).
- Round 1716: no new literature (Rado theorem for matroid transversals, classical).
- Round 1717: no new literature.
- Round 1718: no new literature.
- Round 1719: no new literature.
- Round 1720: no new literature.
- Round 1721 (web search snippets only): Chattopadhyay, Hatami, Lovett, Tal, Pseudorandom generators from the second Fourier level and applications to AC0 with parity gates (ECCC TR18-155): Conjecture L_(1,2)(Poly_(n,d)) = O(d^2). Blasiok et al. (arXiv 2107.10797): even L_(1,2)(Poly_(n, polylog n)) <= n^(0.49) would give nontrivial PRGs for polylog-degree F2-polynomials. Becker, Slote, Volberg, Zhang (arXiv 2412.10842): the CHHL conjecture holds at degree 2. No 2023-2026 result for general degree >= 3 appeared in the search.
- Round 1722: V. A. Markov inequality for derivatives of bounded polynomials (classical, extremal Chebyshev polynomials) used for signed level sums; no new search.
- Round 1723: V. A. Markov coefficient theorem (for a polynomial of degree n bounded by 1 on [-1, 1], abs([x^k] p) <= abs([x^k] T_n) when n - k is even; classical, as presented in standard texts on Chebyshev polynomials, e.g. Rivlin); used in R763.
- Round 1724: no new literature; pequalnp repository unchanged (4db4bf9).
- Round 1725: no new literature.
- Round 1726: no new literature.
- Round 1727: no new literature.
- Round 1728: no new literature.
- Round 1729: no new literature.
- Round 1730: no new literature.
- Round 1731: no new literature.
- Round 1732: no new literature.
- Round 1733: no new literature.
- Round 1734: no new literature; pequalnp repository unchanged (4db4bf9).
- Round 1735: no new literature.
- Round 1736: no new literature.
- Round 1737: no new literature.
- Round 1738: no new literature.
- Round 1739: no new literature.
- Round 1740: no new literature.
- Round 1741: no new literature.
- Round 1742: no new literature.
- Round 1743: no new literature.
- Round 1744: no new literature.
- Round 1745: no new literature.
- Round 1746: no new literature (R786 (i) is a standard rank argument for row replacements).
- Round 1747: no new literature.
- Round 1748: no new literature.
- Round 1749: no new literature.
- Round 1750: no new literature.
- Round 1751: no new literature.
- Round 1752: no new literature.
- Round 1753: no new literature.
- Round 1754: no new literature.
- Round 1755: no new literature.
- Round 1756: no new literature.
- Round 1757: no new literature.
- Round 1758: no new literature.
- Round 1759: no new literature.
- Round 1760: no new literature.
- Round 1761: no new literature.
- Round 1762: no new literature (the K2 formula is the standard Krawtchouk expansion of symmetric Boolean functions).
- Round 1763: no new literature.
- Round 1764: no new literature.
- Round 1765: no new literature.
- Round 1766: no new literature.
- Round 1767: no new literature.
- Round 1768: no new literature (feedback vertex sets and cycle packings are standard; the unitriangular argument is elementary).
- Round 1769: no new literature.
- Round 1770: no new literature.
- Round 1771: no new literature (Lucas theorem and the standard Fourier expansion of periodic symmetric functions).
- Round 1772: no new literature.
- Round 1773: no new literature.
- Round 1774: no new literature.
- Round 1775: no new literature.
- Round 1776: no new literature.
- Round 1777: no new literature.
- Round 1778: no new literature.
- Round 1779: no new literature.
- Round 1780: no new literature.
- Round 1781: no new literature.
- Round 1782: no new literature.
- Round 1783: no new literature.
- Round 1784: no new literature; pequalnp-proofs FETCH_HEAD unchanged at 4db4bf9.
- Round 1785: no new literature.
- Round 1786: no new literature.
- Round 1787: no new literature.
- Round 1788: no new literature.
- Round 1789: no new literature.
- Round 1790: no new literature.
- Round 1791: no new literature.
- Round 1792: no new literature.
- Round 1793: no new literature.
- Round 1794: no new literature; pequalnp-proofs FETCH_HEAD unchanged at 4db4bf9.
- Round 1795: no new literature.
- Round 1796: no new literature.
- Round 1797: no new literature.
- Round 1798: no new literature.
- Round 1799: no new literature.
- Round 1800: no new literature.
- Round 1801: no new literature.
- Round 1802: no new literature (Reed-Muller duality RM(r, m) dual = RM(m - r - 1, m) is standard).
- Round 1803: no new literature.
- Round 1804: no new literature; pequalnp-proofs FETCH_HEAD unchanged at 4db4bf9.
- Round 1805: no new literature.

## 2026-12-22: order-3 subrank NP-hardness is in the literature (found while opening item 124)
- Yaroslav Shitov, Seeking rank-one matrices in affine spaces and subrank of tensors with GPT-6 Astra, preprint,
  uploaded 2026-09-30 (ResearchGate publication 415049237). From the abstract and the indexed text: deciding whether an
  affine space of matrices contains a rank-one matrix is polynomial-time many-one equivalent to deciding whether the
  subrank of an input (order-three) tensor exceeds a given integer, and both are equivalent to feasibility of systems of
  polynomial equations over the ground field; in particular subrank is NP-hard to compute (answering a question of
  Arunachalam, Vrana and Zuiddam 2019). The construction uses tensors whose subrank is N - 1 or N.
- Universal Computation in Tensor Rank and Subrank over Subrings of the Rationals, preprint dated 2026-12-17 (seen as
  2612.03148v1 on a mirror), builds on Shitov.
- Consequence for Route B: the headline target (NP-hardness of order-3 subrank, Theorem condK / R209, needs Lemma K)
  is pre-empted by Shitov. What Route B would still add: Q(T_Z) = nu_ind(Z) on tight degree-two supports (a structural
  statement for support tensors, valid for all nonzero coefficients) and hardness already for such sparse support
  tensors over every field. The PDF was not opened (ResearchGate fetch failed); field range and tensor format to be
  confirmed.

