# Phase C, second batch: canonical MDS lift rigidity

Scope: restricted exterior quadratic-product strength over F_2. Initial main 4929c71, synchronized 6399da4 before publication. Read the new LOWER_BOUND_METHODS_NOTES.md (R033/F011), concurrent R008 audits, and finite solver update. No SAT algorithm research, hardness or FPT optimization. Phase B AP9/AP10/XOR10 remains unresolved.

## LB12. Improved ordinary and invariant upper bound

Let p be an odd prime, N=p², C={(a,b,a+b,a+2b):a,b∈F_p}. Write ℓ_1=a, ℓ_2=b, ℓ_3=a+b, ℓ_4=a+2b for the linear maps of the parameter plane. With disjoint variable groups x_{i,u}, Q is the sum of the codeword monomials. Define
$$F_c=\sum_{i<j}x_{i,\ell_i(c)}x_{j,\ell_j(c)},\quad L_i=\sum_u x_{i,u},\quad A=\sum_c F_c,\quad B=L_1L_2,\quad D=L_3L_4.$$
Pair projections are bijective, so A=Σ_{i<j}L_iL_j. By R010, γ_2(F_c) is the codeword monomial and γ_2(A)=BD: three disjoint pairings contribute, odd in F_2. Hence
$$Q=BD+\sum_{c<d}F_cF_d.$$
The F_c are independent by any pair projection. The bivector J=Σ_{c<d}F_c∧_E F_d has rank N−1 because the alternating all-off-diagonal-ones matrix on N odd coordinates has kernel the all-ones line. Thus σ(Q)≤(N+1)/2 by alternating normal form. The lift J+B∧_E D is invariant under code translations, which permute F_c and fix B,D. The same construction applies to any four-column orthogonal array of strength two and index one with odd common side size. The ordinary lower bound p from Theorem M remains unchanged.

## LB13. Exact canonical-space rigidity, without invariance

Let W=span(F_c), S=W+span(B,D). The sum is direct: a combination of F_c has the same coefficient function on all six cross-pair bases indexed by c, whereas B,D are supported only on pair types 12,34. Thus dim S=N+2.

**Theorem.** μ restricted to Λ²W is injective. Its kernel on Λ²S is exactly
$$\langle A∧_E B+B∧_E D,\ A∧_E D+B∧_E D\rangle.$$
Every lift of Q in Λ²S has rank N+1. Thus LB12 is optimal for arbitrary decompositions whose factors lie in S, with no symmetry hypothesis.

Proof. Write an arbitrary H∈Λ²S as
$$H=\sum_{c<d}h_{cd}F_c∧_E F_d+\sum_c f_cF_c∧_E B+\sum_c g_cF_c∧_E D+\eta B∧_E D.$$
Suppose μ(H)=Q or 0, so all repeated-group multidegrees vanish. Set h_cd=h_dc.

First consider (2,2) coefficients using one of pair types 13,14,23,24. No B,D term can contribute. For distinct labels u,u' in one group and v,v' in the other, the pair projection identifies the rectangle's four corners with four distinct codewords. Exactly two unordered pairs of F_c factors contribute, the two diagonals. Their h coefficients must agree.

Write c=s+δ, d=s−δ with δ≠0. At fixed midpoint s, swapping one projected coordinate of δ negates that coordinate while preserving the other. Rectangle identities give invariance of h_{s+δ,s−δ} under these reflections. If a projected coordinate is zero, the reflection either fixes δ or negates it, and invariance is automatic. In the (a,b) plane, negating a and fixing a+b or a+2b gives (−a,b+2a) or (−a,b+a); composition yields a lower shear with coefficient ±1. Negating b and fixing a+b or a+2b gives (a+2b,−b) or (a+4b,−b); composition yields an upper shear with coefficient ±2. Powers give all elementary shears because p is an odd PRIME. These generate SL_2(F_p) by elimination, and SL_2 acts transitively on nonzero vectors (extend each vector to a determinant-one basis). Hence h_cd=λ_{(c+d)/2}.

Next use (2,1,1) coefficients in groups 1,2,3 with group3 repeated. D involves group4; B would require a pure group3 quadric, absent from F_c. Given distinct group3 labels u,v and singleton group1,2 labels r,q, the two possible cross-pair pairings correspond to parameter pairs
$$(r,u-r),(v-q,q)\quad\text{and}\quad(r,v-r),(u-q,q).$$
Their midpoints differ by (u−v)(1,−1)/2; both have ℓ_3 value (u+v)/2. Every midpoint and nonzero displacement along ker ℓ_3 is realized by choosing u,v with the prescribed sum and difference, then r,q to obtain the first coordinate of the midpoint. Equality of coefficients makes λ constant along every such line.

For groups 1,3,4 with group1 repeated, B involves group2 and D would need a pure group1 quadric. The parameter pairs are
$$(u,r-u),(v,(q-v)/2)\quad\text{and}\quad(v,r-v),(u,(q-u)/2).$$
Their midpoints differ by a nonzero vertical displacement of size ±(u−v)/4, both having first coordinate (u+v)/2. Again all midpoints and nonzero vertical displacements occur. Thus λ is constant along ker ℓ_1 as well. The two directions are independent, so h_cd=λ globally.

Put F_f=Σ f_cF_c and F_g=Σ g_cF_c. Then
$$\mu(H)=\lambda(Q+BD)+F_fB+F_gD+\eta BD.$$
In the four-partite projection, the last three terms have 12|34 rank at most two: B⊗(F_f)_{34}+(F_g)_{12}⊗D+η B⊗D. Q has rank N>2 there. Therefore λ=1 for a Q lift and λ=0 for a kernel element. After cancellation of λQ the flattening equation is
$$B\otimes(F_f)_{34}+(F_g)_{12}\otimes D+(\eta+\lambda)B\otimes D=0.$$
Project one tensor factor modulo the B or D line to obtain (F_f)_{34}=fD, (F_g)_{12}=gB. Pair projection bijectivity gives f_c=f, g_c=g for every c. The remaining relation is η+λ+f+g=0. Conversely these constraints suffice in the full exterior algebra because AB=AD=BD (all other terms share a linear factor). This proves the asserted kernel and injectivity.

For a Q lift, H=J+f A∧_E B+g A∧_E D+η B∧_E D, η+f+g=1. J has support the even-coefficient-sum hyperplane W_even of W, rank N−1. Since N is odd, W=W_even⊕span(A). The remaining bivector on the independent three-dimensional space span(A,B,D) is nonzero and has rank two. Hence every one of the four lifts has rank N+1. QED.

Limitation: no assertion that minimum lifts have support in S. This is neither an unrestricted quadratic lower bound nor a bound for every translation-invariant lift.

## LB14. Quantitative off-support cancellation and Fourier-charge tradeoff

Let Q=T_12+T_13+T_14 be any binary four-partite decomposition, r_i the respective balanced flattening ranks, R=Σ r_i>0. Let Z count distinct off-code positions at which at least one component is nonzero. Then
$$Z\ge\max(0,(N^2/R-N)/4).$$
For an exterior lift of half-rank t, its three complementary cross-pair blocks give R≤6t. Thus Z≥max(0,(p^4/(6t)−p²)/4). A lift of length O(p) would need Ω(p³) distinct off-code cancellation positions. This concerns the actual block components, not a selected rank-one expansion.

Proof. In each flattening permute columns to put C on the main diagonal. Let d_i count nonzero diagonal entries and e_i nonzero off-diagonal entries. Restrict to the d_i nonzero diagonal indices, forming a graph joining a,b when either corresponding off-diagonal entry is nonzero. There are at most e_i graph edges. An independent set gives a nonsingular diagonal principal submatrix, hence its size ≤r_i. Choosing vertices that precede every neighbor in a random order proves an independent set of size at least Σ_v 1/(deg(v)+1)≥d_i²/(d_i+2e_i), by Cauchy–Schwarz. Thus e_i≥(d_i²/r_i−d_i)/2 if r_i>0; zero rank gives d_i=e_i=0. Weighted Cauchy–Schwarz yields Σ e_i≥((Σ d_i)²/R−Σ d_i)/2. All N code positions must be covered, so Σ d_i≥N. For R≤N the expression is increasing on this range, giving Σ e_i≥(N²/R−N)/2. At each off-code position exactly two components are nonzero whenever counted, because the three binary entries sum to zero. Hence Σ e_i=2Z. For R>N the zero bound suffices. The diagonal rank lemma is a standard sparse-matrix/minrank argument, cf. Golovnev, Regev, Weinstein, The Minrank of Random Graphs, APPROX/RANDOM 2017; no priority claim.

**Fourier-charge version.** Over a splitting field K for the translation group, use LB11's Fourier basis. A position has total charge χ∈G* equal to the sum of the four variable characters. Let s_i count the distinct charges occurring in T_i (zero for the zero tensor). Then
$$N\le\sum_i s_i r_i,\qquad \max_i s_i\ge N/R.$$
For each balanced flattening, the row and column pair charges are both bijective onto G*, so at a fixed column charge a total charge specifies a unique row. Each column has at most s_i nonzero entries. Select r_i basis columns; their union of supports contains every nonzero row, hence at most r_i s_i rows and at most that many nonzero entries on the charge-zero matching. Q has N nonzero positions on that matching, all of which must be covered. This proves the inequalities. For exterior lifts, max s_i≥p²/(6t). Every nonzero charge appearing in one component must also appear in another by directness of the charge decomposition and invariance of Q. Therefore a length O(p) lift requires Ω(p) distinct charge sectors in some component. This does not itself forbid them.

## Actual computations and limits

Ran experiments/exterior-lb/phase_c2_check.py for p=3,5,7. Complete binary elimination of all basis-pair products in S gives kernel dimension two, injectivity on W, and exactly four lifts of ranks 10,26,50 respectively. Directly multiplied back explicit product witnesses of lengths 5,13,25. Also 1200 seeded random matrices passed the diagonal rank inequality.

A randomized fixed-factor XOR8 search used A=x0x1+x2x3+x4x5+x6x7 (mask 138420225), reduced the target modulo AΛ², sampled 30000 second factors and solved remaining linear equations; no witness. Not an exclusion. XOR10 [2,3], AP9 [2,3], AP10 [2,4] remain unchanged. The other agent's 400-second runs for AP9/XOR10 also returned unknown. A separate randomized balanced-decomposition search for p=3 found rank-sum eight, a valid upper witness for the different balanced-rank measure, not an exact value. No unrestricted linear upper or superlinear lower bound proved for the family.

Literature: Karam, Mathematika 70 (2024), e12277, DOI 10.1112/mtk.12277; standard diagonal sparsity lemma context https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2017.46; earlier crossing and prescribed-strength sources rechecked by search. No directly applicable general superlinear lower bound found, no exhaustive originality claim. R033 records the linear caps of the existing contraction, divided-power and rigidity methods. LB13 works instead on the Λ²V-level lift rank and shows exact rigidity within a specific factor space.

Next target: enlarge S by outside directions, quantify their effect on rectangle identities and forced W-block, and try to bound rank reduction per added direction. Do not infer an ordinary lower bound from this restricted result. Current certified ordinary range p≤σ(Q_p)≤(p²+1)/2.

## Auditor revision (2026-12-04, second AI audit, run 13)

No statement was changed. Clarifications only; details and tests in
[audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md](../audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md).

1. LB13, reflections. With δ=(c−d)/2 the rectangle identity for pair type
   (i,j) says h is unchanged when ℓ_j(δ) is negated and ℓ_i(δ) is kept. The
   literal maps are (a,b)→(a,−2a−b), (a,−a−b), (−a−2b,b), (−a−4b,b) for the
   types 13, 14, 23, 24; the maps printed in the proof are their negatives.
   This is harmless because h_cd=h_dc, that is h depends on δ only up to
   sign, and −1 lies in SL_2. The products of two reflections are the
   shears stated.
2. LB13, mixed coefficients. In both (2,1,1) steps the two codewords of a
   contributing pair are automatically distinct (they have different labels
   in the repeated group), and no term F_c∧B, F_c∧D or B∧D has that
   multidegree, as stated. Only the multidegrees (2,2) of types 13, 14, 23,
   24, then (1,1,2,0) and (2,0,1,1), then (1,1,1,1) are used as necessary
   conditions; sufficiency is the identity AB=AD=BD.
3. LB14. The bound on Z is nontrivial only for R<N. In the Fourier version
   the tensors may have entries in K; binarity is not used there.
4. Not checked by the auditor: the randomized XOR8 search, the balanced
   rank-sum-eight witness for p=3, the cited papers.
