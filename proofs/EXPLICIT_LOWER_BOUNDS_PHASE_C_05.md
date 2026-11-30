# Phase C fifth batch: exact exclusions around the rank-eight Q3 witness

Baseline 0d79f1e5028195b46af90acfc69af8ff002e8bcc; synchronized b8edd3c2528d102a6c95c1972fbf08471357b85c before archive. Read concurrent round 333 audit, orbit encoding and UNKNOWN results. Only exterior lower-bound research. No SAT algorithm line, no hardness/FPT optimization, no deadline. The ordinary interval 3 <= sigma(Q3) <= 4 is NOT closed by this batch.

## Setting and exact finite certificates

E=Λ²V, V=F_2^12; Q=Q3=Σ_{a,b in F_3} x_a y_b z_{a+b} w_{a+2b}. The known R034 rank-eight lift H*=Σ_{i=0}^3 f_{2i}∧_E f_{2i+1} has support U=span(f_0,...,f_7) of dimension eight. The eight binary masks on lexicographically ordered coordinate pairs in x,y,z,w group order are
13918220, 818701580, 35184506306580, 9077567999967512, 2199291691032, 2305843558969770508, 9126805516, 576460769483818004.
The prior round independently verified this witness.

Define μ_j:Λ^jU→Λ^{2j}V by ordinary exterior multiplication of its j quadratic factors, and M=im μ_2. These maps exist since every positive-degree exterior element squares to zero in characteristic two.

Complete binary elimination yields:
j=2: rank 28, kernel dimension 0;
j=3: rank 56, kernel dimension 0;
j=4: rank 69, kernel dimension 1;
j=5: rank 28, kernel dimension 28;
j=6: rank 0, kernel dimension 28.
The unique nonzero element of ker μ_4 has support dimension eight. By LB10, γ₂(Q)=0, and R010 implies μ_4(γ₂(H*))=γ₂(Q). Thus ker μ_4=span(γ₂(H*)).

For EVERY subspace L⊆U of dimension d=1,2,3, complete linear elimination found
$$M\cap (L E)=\mu_2(L\wedge_E U). \tag{1}$$
Here LE is the degree-four ideal component Σ_{a∈L}aE. The measured intersection dimensions were 7,13,18, respectively, for all 255,10795,97155 subspaces. The RHS is contained in the LHS and, by injectivity of μ_2, has dimension binom(8,2)−binom(8−d,2), proving equality from these exact measurements. Each subspace was enumerated once by choosing the lexicographically smallest nonzero binary vector, then the smallest vector outside the previous span, etc. The resulting counts agree with Gaussian binomial coefficients. For the one-dimensional cases the full annihilator dimension in E was one in 254 cases and five in one case. No claim about random subspaces in the full E is made.

## LB19. No improvement by one arbitrary outside direction

For any E_1∉U let H'=H_0+A∧_E E_1 be a lift of Q in Λ²(U+span(E_1)), with H_0∈Λ²U and A∈U. Then μ_2(H_0+H*)=AE_1. By (1) at d=1, AE_1=AB for B∈U (the case A=0 is immediate). Injectivity gives H'=H*+A∧_E(E_1+B). In the basis of U extended by E_1+B, the U principal block is H*, so rank H'≥8. The same argument applies when E_1∈U by injectivity. Thus the exact minimum half-rank in every such extension is four.

More generally let S=U+span(E_1,...,E_k), with the E_i independent modulo U, k≤3. If the image of a lift H' in Λ²(S/U) is zero, write H'=H_0+Σ A_i∧_E E_i. Put L=span(A_i)⊆U. By (1) and injectivity H_0+H*=Σ A_i∧_E B_i for some B_i∈U (a spanning list A_i generates L∧U). Absorb B_i into E_i. Again H* is a principal block and rank H'≥8. This addresses joint mixed terms, not separate reshuffled rectangle ranks.

## LB20. A one-product rigidity property of M, and no improvement by two arbitrary directions

Claim: if K∈Λ²U and μ_2(K) is a nonzero single product of any two quadratics in E, then rank K=2.

Proof. R010 gives μ_4(γ₂(K))=γ₂(μ_2(K))=0. If rank K≥4, its alternating normal form K=Σ_{i=1}^r a_i∧b_i with r≥2 gives γ₂(K)=Σ_{i<j}a_i∧b_i∧a_j∧b_j, nonzero and with support exactly Supp(K). For instance every coordinate covector on that support has nonzero contraction, since for any nonzero covector use a symplectic basis with its contraction of K equal to a_1 and observe that a_1 wedged with the sum of the other r−1 pairs is nonzero. Therefore γ₂(K)=γ₂(H*) by the one-dimensional binary kernel, and rank K=8.

The divided square determines a nondegenerate bivector K on U uniquely over F_2 in this dimension. For nonzero x∈U*, let v=ι_x K. Then ι_x γ₂(K)=v∧K. Its linear wedge annihilator in U is precisely span(v): in a symplectic basis with v=a_1, modulo span(v) the remaining quadratic bivector has rank six; if a nonzero vector w in the quotient satisfied w∧Kbar=0 then Kbar would be a multiple of w (extend w to a basis), of rank at most two. Contradiction. The annihilator thus recovers the line of v from γ₂(K), and over F_2 its unique nonzero vector. Recover all contractions, hence K=H*. But μ_2(H*)=Q has strength at least three by LB09. This proves the claim; μ_2(K)=0 only when K=0 by injectivity.

Now let H' be a Q lift in an extension S of U by two directions. If its quotient bivector vanishes, LB19's mixed-term argument applies. Otherwise, its quotient block is E_1∧E_2 with coefficient one. Writing the mixed terms as E_1∧A+E_2∧B, we can complete the exterior square to obtain H'=H_0'+(E_1+B)∧(E_2+A), H_0'∈Λ²U. The summands have disjoint supports, so rank H'=rank H_0'+2. If rank H'≤6, rank H_0'≤4. But μ_2(H*+H_0')=(E_1+B)(E_2+A) is zero or a single product. Injectivity and the claim imply rank(H*+H_0')≤2. Hence rank H*≤4+2=6, contradiction. Exact minimum half-rank is four in every two-direction extension.

## LB21. Every hypothetical rank-six lift has support intersection with U of dimension at most two

We additionally exclude ALL three-direction extensions. Any lift H' of rank less than eight would have rank six by LB09; write U'=Supp(H') with dim U'=6. If dim(U∩U')≥4, then U+U' extends U by at most two directions, already excluded by LB20.

Suppose J=U∩U' has dimension three, and let ω' be the inverse symplectic form of H' on U'. If J is isotropic, it is Lagrangian in U', so completing its basis to a symplectic basis gives Q∈JE. Equation (1) at d=3 and injectivity would imply H*∈J∧U, of rank at most six, contradiction. The direct enumeration independently checked Q∉JE for all 97155 such J.

Otherwise ω'|_J has rank two. Let C span its radical; take A,B in J forming a basis modulo C, automatically ω'(A,B)=1 over F_2. Complete to a symplectic basis of U', obtaining H'=A∧B+C∧D+F∧G. Consequently
$$Q+AB=CD+FG. \tag{2}$$
We exhaustively exclude (2) for every three-dimensional J⊆U and every nonzero possible radical C∈J, without restricting D,F,G to U or any other smaller space.

First, γ₂(Q)=0 and γ₂(AB)=γ₂(CD)=γ₂(FG)=0 imply
$$QAB=CDFG\in CΛ^6 V,\qquad QABC=0.$$
The last expression depends only on the subspace J, not its ordered basis (determinant one over F_2). It is evaluated by a linear map on Λ³U, given by multiplication of three factors by Q. Its rank is 28. Of ALL 97155 J, exactly 13 have QABC=0. For each of these J, test the seven nonzero choices C for QAB∈CΛ⁶V by exact elimination. This condition is independent of the basis A,B modulo C, since changing representatives only adds multiples of C. Exactly 43 (J,C) pairs survive, spanning 13 distinct J.

Next put P=Q+AB and work modulo C. Equation (2) is equivalent to relative one-product feasibility P≡FG modulo C E. Necessary: FP∈CΛ⁴V, since F²=0. Compute the entire linear space K_C(P)={F∈E:FP∈CΛ⁴V} by eliminating the image of multiplication by C in degree six. It contains C. In 42 of the 43 cases this space has dimension one (only span C); in one case dimension four. In every case P is nonzero modulo C E. For completeness, enumerate all nonzero classes of K_C(P)/span(C), and solve the linear system FG≡P mod C E for arbitrary G∈E. There are zero classes in the first 42 cases and seven in the last. All fail. This proves all 43 cases impossible. The finite computation used binary bitmask elimination, not an UNSAT solver or random sampling. No assumptions on the symplectic form of J inherited from H* were needed.

Thus dim(U∩U')≤2 for any rank-six lift of Q. Equivalently the exact restricted half-rank remains four after adding ANY three arbitrary quadratic directions to U. A three-product witness would require at least four directions outside U.

**Corollary (kernel rank distance).** If H*+K is a rank-six Q lift with K∈ker μ, then rank K≥10. Indeed H*+K=H', hence K=H*+H'. The direct sum bivector on U⊕U' has rank 14, and pushing it to U+U' is quotienting by a space of dimension dim(U∩U')≤2. Each removed dimension reduces rank by at most two (delete one row and column in adapted coordinates). Hence rank K≥14−4=10. This strictly strengthens LB18's single-rank-two correction obstruction. It does not exclude kernel corrections of rank ten or larger.

## Executed experiments and remaining obstacle

See experiments/exterior-lb/phase_c5_*.py and phase_c5_results.txt. Actual runs: 255 lines, 10795 planes, 97155 three-dimensional subspaces; exact higher multiplication ranks; 97155 necessary triple products, 13 zero cases, 43 surviving degree-eight ideal checks, all 43 relative one-product cases excluded. All counted classes are exhaustive, not sampled. The local reproduction scripts import the already archived pilot.py. The new solver encoding used the existing Z3 ctypes interface from phase_b_solver.py. Three independent t=3 runs (25s timeout each) returned UNKNOWN: full coordinates transformed by an invertible groupwise change of basis (25 terms), restricted bipartite quadratics (36 allowed pair monomials), and unrestricted model augmented by 12 exact slice-injectivity conditions. Each slice retains one variable in a group, projecting Q to a common-factor disjoint-triple form of strength three by Theorem M. Thus any six factors must remain independent in that quotient. The added constraints are necessary and do not discard rank-six lifts. The restricted bipartite run is not an unrestricted decision. No exclusion from timeout.

The ordinary sigma(Q3) remains 3 or 4. The result is a finite local separation from the specific R034 witness, not a superlinear lower bound, not a proof of global minimality, and not a claim of a high-rank obstruction for general p. It gives a concrete reason why small kernel-move searches cannot compress this witness: a successful direct correction must have rank at least ten. Prior LB17 exceptional natural-space cases remain unresolved. The next relevant test is whether rank-six lifts intersecting U in dimensions 0,1,2 can be excluded without treating the intersection condition as sufficient. A general linear construction for Q_p also remains open. No duplicate of round 333's Q5/orbit timeouts is claimed as new information.
