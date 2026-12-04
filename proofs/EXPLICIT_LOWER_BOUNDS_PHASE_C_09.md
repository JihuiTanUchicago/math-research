# Phase C ninth batch: rank-four pure kernel support theorem

Initial main 60c784ca; synchronized d8fc76122502419dd5392dd0d0e100ae7b79d4f2 before archiving. Concurrent round 336 has corrected the counting argument, agreed to the division of work, and supplied r341.py pure-data pipeline, with two verified four-product controls and two rejected individual three-product pure candidates. These are not a complete exclusion. This batch develops the pure-data classification, not a general SAT search or FPT optimization. Ordinary sigma(Q3) remains 3 or 4.

## LB29. Nine-variable rank-four kernel support bound

**Theorem (finite computation with analytical reductions).** Let W=F2^9, and let F,G,D,E be four independent elements of Λ²W with FG=DE. Their common linear support has dimension at most eight. Moreover their four-dimensional span contains a nonzero quadratic of alternating rank at most four.

Proof. First suppose the support contains a rank-two element. Complete that element to a symplectic basis for the rank-four kernel lift, so that it is F=uv and the equation is FG=DE. Split W=span(u,v)⊕Z. Write
D=D0+ua+vb+d uv, E=E0+uc+vk+e uv, G=G0+ug+vh+f uv,
where a,b,c,k,g,h lie in Z and d,e,f are scalars. Comparison by degree in u,v gives
D0E0=0,
D0 c+E0 a=0, D0 k+E0 b=0,
G0=d E0+e D0+a k+b c.
If D0,E0 independent, the zero-product lemma of LB26 gives a common linear support L0 of dimension at most four. In the two middle equations, comparing each independent outside-L0 direction forces a,b,c,k to lie in L0, by independence of D0,E0. Hence G0 lies in Λ²L0. The entire support has dimension at most 2+4+2=8, allowing g,h. If their span has dimension one, change the basis D,E of their symplectic pair so E0=0 and D0≠0. Since E is independent of F, at least one of c,k is nonzero; both annihilate D0. Wedge multiplication by a nonzero vector has kernel its exterior multiples, so D0 has rank two and c,k lie in its two-dimensional support. The common support is contained in span(u,v,Supp(D0),a,b,g,h), dimension at most eight. If both D0,E0 vanish, G0=a k+b c and the common support lies in span(u,v,a,b,c,k,g,h), again at most eight. The second conclusion is immediate in this rank-two case.

Otherwise every nonzero element of the support has rank≥4. Choose a symplectic basis F,G,D,E; in particular the pencil span(F,D) has minimum rank≥4. The Kronecker decomposition for pairs of alternating bilinear forms over F2 provides an orthogonal sum of singular blocks K_k of size 2k+1 and regular hyperbolic blocks of size 2m. In a singular block the two cross matrices are the adjacent shifted rectangular identity matrices. In a finite regular block the two cross matrices are I_m and the companion of a monic elementary divisor; at infinity the cross matrices are a nilpotent companion and I_m. This is a congruence classification, not just strict equivalence. Reference: Plût, Fouque, Macario-Rat, arXiv:1406.3163v3, https://arxiv.org/html/1406.3163, Prop.1.10,1.13, §2.1 and §4.2 (regular alternating pencil becomes alternating over its local ring, with hyperbolic normal form). Equivalently use Scharlau's classical alternating-pencil classification. The distinction between exterior quadrics as alternating matrices and ordinary quadratic forms in characteristic two is essential.

For completeness the program generates a SUPERSET of the canonical representatives: it allows all monic companion polynomials of each degree m≤4, not just powers of irreducibles. It enumerates all multisets of these blocks and singular blocks of total size nine, including K_0 zero blocks. It keeps all independent pairs F,D. Therefore every pencil of interest is congruent to at least one enumerated representative; counts below are not distinct isometry-class counts. For each representative solve the 126×72 binary matrix equation (G,E)↦FG+DE=0. Remove the three independent trivial solution directions (F,0),(0,D),(D,F), which only add elements of span(F,D) to G,E. Every rank-four relation support has a representative in the quotient, and support and rank spectrum are invariant under these shifts. Enumerate every element of the quotient, discard those for which span(F,D,G,E) has dimension less than four, and check all 15 nonzero quadrics plus their joint linear support. Common linear support is computed as the span of the rows of all four alternating matrices. Executed exact results: 215 independent pencil representatives, 176 of minrank≥4. Of these, 175 are fully enumerated, yielding 160781 independent-quadruple representatives (with repetitions), all with minrank≤4 and common support≤8. One exception to the enumeration cutoff is the 28-dimensional quotient for pencil K0^5⊕R2:3; it has ranks (4,4,4) and joint support X of dimension four. It is treated as follows, not excluded by a cutoff.

Split W=X⊕Y, and write G,E by X-degree. The degree-(2,2) part of FG+DE implies G_YY=E_YY=0, since F,D independent. For each Y direction j, the mixed components give F g_j+D e_j=0 in Λ³X, where g_j,e_j∈X. The rank-four F makes multiplication X→Λ³X an isomorphism by its alternating normal form. Consequently g_j is the image of e_j under one fixed linear map X→X. All mixed components of G and E share at most four independent Y directions (write the mixed part of E in a basis of X, then apply that fixed linear map to the X factors). Their pure components are in X, so support≤8. F itself has rank4. This closes the remaining case. QED.

The computed bound is sharp: e.g. two rank-two zero-product pairs supported on disjoint four-dimensional spaces, each pair of the form ab and ac+bd, yield a rank-four kernel lift with common support eight. The example has minrank2. In the fully enumerated representatives, the minrank≥4 and support8 cases all have rank multiset 3 copies of 4 and 12 copies of 8 (544 cases); this extra observation is not asserted for the analytical 4D pair case.

## LB30. Multiplication degree cap on kernel supports (extension of the R010/LB06 cancellation mechanism)

Let H be any alternating lift of rank 2t with image Q, support S, and write μ_j:Λ^jS→Λ^{2j}W for the multiplication maps. For j>t,
$$\mu_j(\Lambda^j S)\subseteq (\gamma_{j-t}(Q),\gamma_{j-t+1}(Q),\ldots).$$
Consequently μ_j=0 for j>t+h_gamma(Q). In particular if Q=0, every product of more than t factors in S vanishes.

Proof. Use a symplectic basis with t pairs and let P_i be their products in ΛW. For any basis monomial of degree j, let D,S_1,U be its double, single, and unused pair index sets (sizes d,s,u), so j−t=d−u. Because Σ_D P_i=Q+Σ_{i∉D}P_i, apply γ_d, yielding
$$\prod_{i\in D}P_i=\sum_{\ell=0}^d\gamma_\ell(Q)\sum_{J\subset S_1\cup U,\ |J|=d-\ell}\prod_{i\in J}P_i.$$
Multiply by all the single factors. Any J meeting S_1 vanishes because a positive-degree element squares to zero. Every surviving term therefore has d−ℓ≤u, i.e. ℓ≥j−t. Linear extension proves the claim. This is a repurposing of the earlier residual divided-power argument, not a claim of external priority.

For a rank-four pure kernel, all triple products of its support vanish. For a rank-six pure kernel, all degree-four products vanish, and dim im μ2≤14 since H≠0 in ker μ2; dim im μ3≤14 since H∧S⊆ker μ3 has dimension six (wedging H with any nonzero vector is nonzero by symplectic normal form). In the rank-six lift of Q3 itself, h_gamma(Q3)=1, so μ5=μ6=0 and im μ4=Q3 im μ2: the inclusion follows from the ideal proof with the remaining factors all from S, and the converse by multiplying Q3=μ2(H) by any support pair. No new unrestricted exclusion follows directly.

## LB31. Consequences for Q3's (5,4) case; interface with round 336

Write a hypothetical decomposition Q3=AC+FG+DE in a symplectic basis with A pure projection zero. Pure factors F0,G0,D0,E0 form a rank-four kernel support U4. LB29 implies there is a nonzero covector λ on the nine-dimensional W such that all U4 lie in Λ²L, L=ker λ. There are only 511 choices of λ before symmetries; this is not a count of all pure data. The remaining pure factor C0 and the orientation of U4 within L still need enumeration. Let T_i be the three cubic slices, a_i the x_i linear coefficient of A, c=ι_λ C0∈L, b_i=λ(a_i), B_i=ι_λ T_i∈Λ²L. Contract the degree-one equation of the decomposition:
$$ B_i=b_i C_0+a_i c+V_i,\quad V_i\in U_4.$$
In the subcase b=0 (all three b_i vanish), the B_i are in U4 modulo the ideal (c), hence B0B1B2 is zero modulo (c) by LB30. For c≠0 this means c lies in the linear wedge-annihilator of B0B1B2 on L. For c=0 the triple product must itself vanish. The contraction calculations for all 511 λ show exactly 9 zero triple products, and distribution of annihilator dimensions 2:316,4:147,6:39,8:9. Thus if b=0, exactly 7914 choices of (λ,c) satisfy this necessary test (the sum of annihilator sizes is 8416, but subtract 502 zero choices because c=0 fails unless the triple itself vanishes). The other b cases are NOT excluded. The script verifies the corrected count directly.

With P=F0G0=D0E0, the previous-turn identities P T_i=a_i P C0 imply P C0 T_i=0 and a_i PT_j=a_j PT_i. Exact elimination on the joint map P↦(PT0,PT1,PT2) has rank 81 on 126-dimensional Λ⁴W, so the degenerate case PC0=0 leaves a 45-dimensional linear kernel; it is not empty and cannot be discarded. All of these tests are only necessary.

Rank-six pure kernels can have full linear support nine: take three disjoint triples u_i,v_i,w_i and pairs u_i v_i, u_i w_i. The three products vanish and the six quadrics are independent. Hence LB29 cannot be extended to rank six simply by replacing eight with eight. The next priority is to classify rank-four pure kernel supports within each hyperplane with the degree-one membership constraints and feed actual candidates into r341.py, retaining degree-two equations. No complete list of pure data or proof sigma(Q3)=4 yet.

## Reproduction

Run phase_c9_pencils.py and phase_c9_constraints.py from experiments/exterior-lb/ with pilot.py. Both computations were actually run; pencil representatives checked again with assertions. Counts of representatives are not global candidate counts. See phase_c9_results.txt. The analytical branches above handle all omitted pencil cases; no inference from a timeout. Scope remains exterior lower bounds only.

## Auditor revision (2026-12-04, second AI audit, run 17)

No statement changed. Details: audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md.

1. (Dependency made explicit, LB29.) The second case of the proof rests on
   the cited congruence classification of pairs of alternating forms over
   F_2 (orthogonal sums of the singular blocks K_k and of hyperbolic
   regular blocks). The auditor did not read the cited sources. As a
   partial machine test, the block family described in the text was
   checked to be complete in dimensions 4 and 5: the congruence orbits of
   the block representatives cover all 2^12, respectively all 2^20,
   ordered pairs of alternating forms. Dimension 9 is not covered by this
   test; LB29 is therefore a finite computation conditional on the cited
   classification.
2. (Missing derivation supplied, LB31.) The identity P T_i = a_i P C_0
   ("previous-turn identities") has no proof in the repository files read
   by the auditor; it follows from LB30: the x_i coefficient of the
   decomposition is T_i = a_i C_0 + (an element of W.U_4), and P.U_4 = 0
   because P = F_0 G_0 and all triple products of the support of a
   rank-four kernel lift vanish. Multiplying by P gives the identity; then
   P C_0 T_i = a_i P C_0 C_0 = 0 and a_i P T_j = a_i a_j P C_0 = a_j P T_i.
3. (Clarification, LB31.) Contraction by lambda is a derivation of the
   squarefree algebra with kernel the subalgebra generated by L = ker
   lambda; hence B_i and c lie in that subalgebra and elements of
   Lambda^2 L are killed, which gives the displayed contracted equation
   with V_i = sum of lambda(w) U over the terms wU.
4. (Independent reproduction.) audits/scripts/audit_lb_phase_c_09.py,
   written from the text, reproduces: 215 representatives, the complete
   (ranks, syzygy dimension) histogram, 176 with minimum rank at least 4,
   160781 quadruple representatives over 175 pencils, the eleven
   (min rank, max rank, support) classes with their counts, the single
   non-enumerated pencil (five zero blocks plus the regular block of
   x^2 + x + 1, joint support 4), and for LB31 the counts 9, 316/147/39/9,
   7914, rank 81, kernel 45.
