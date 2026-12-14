# Audit of proofs/HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md

## Pass 1 (2026-12-14, run 230, second AI audit)
Audited file: blob 19d0fad23f, repository HEAD 35e4fa7 (last commit of the file: 3a816c9). Scope: the whole file (138 lines, ChatGPT round 69), read line by line. Audited as proofs: Section 2 (arc, saturated lattice, alternating normal form (1)), Section 3 (Theorem A, every step), Section 4 (Theorem B and the structural consequence), the three bullets of Section 5, the status table of Section 7. Read but NOT audited as proofs: Section 1 and the Round 70 addendum (literature, owner review; no paper opened), the last paragraph of Section 5 (common-star reduction: declared unfinished by the note; only its two local linear-algebra statements were checked), Section 6 (the JavaScript runs are not in the repository and cannot be reproduced; replaced by the test below). Quoted and NOT audited: round 68 (EXACT_TRIPLE_BORDER_GAP: existence of the arc; classification of border one, used only in Section 5), round 64 (double contraction; rederived here, so no dependence remains).

Findings by statement:
- Section 2, existence of the arc: quoted (round 68 and the standard valuative argument: for a morphism of varieties and a closed point of the closure of the image there is a smooth curve germ mapping to the source whose composite extends to the point). Not re-proved here; standard. OK as a citation. MINOR 1.
- Section 2, saturated lattice: OK. U_R = U_F cap (E tensor R) is saturated, hence a direct summand of rank r; T lies in Lambda^2 U_F.
- Section 2, normal form (1): OK, rederived. With an R-basis u of U_R and T = sum_(a<b) c_ab u_a ^ u_b, take c_12 of minimal valuation d; then T = c_12 (u_1 + sum_j (c_2j/c_12) u_j) ^ (u_2 + sum_j (c_1j/c_12) u_j) + sum_(j<k, j,k>=3) (c_jk + (c_2j c_1k + c_2k c_1j)/c_12) u_j ^ u_k in characteristic two; the quotients are integral by minimality, the change of basis is unimodular, the remaining coefficients have valuation >= d and the matrix stays alternating (the j = k terms are u_j ^ u_j = 0). Recursion gives a basis A_i, B_i of U_R, so the 2s reductions are independent. No bound on d_i is used. Executed in the test (the exponents recovered are the planted ones).
- Theorem A, integral extraction: OK (already checked in run 229). An r x N matrix of rank r over K has an invertible r x r minor, so the r coordinate evaluations exist; the inverse of the evaluation matrix is integral; the functional dual to B_i extracts lambda^(d_i) A_i from T (contraction of T by phi is sum_i lambda^(d_i) (phi(A_i) B_i + phi(B_i) A_i)).
- (3): OK, rederived: i_x is a derivation without signs in characteristic two, so i_y i_x (A B) = ev(A) B + ev(B) A + (i_x A)(i_y B) + (i_y A)(i_x B).
- D_F: OK. Generators i_x f for the at most 2r covectors x and the r frame vectors f: at most 2 r^2. Every R_(x,y) lies in Lambda^2 D_F.
- (4): OK. lambda^(-k_i) A_i = sum_j c_j T(ev_j) with c_j in R gives A_i = lambda^(k_i) M_i + L_i with M_i = sum_j c_j i i q integral and L_i = lambda^(k_i) sum_j c_j R_j in Lambda^2 D_F; L_i = A_i - lambda^(k_i) M_i is integral and has the reduction of A_i.
- Saturated-lattice identity: OK. In an R-basis of V tensor R extending a basis of D_R, an element of Lambda^j (V tensor F) lies in Lambda^j D_F iff only wedges of D_R basis vectors occur, and is integral iff its coefficients are in R.
- (5), S_D, (2): OK. S_D = q - (regular products) - sum (L_i M'_i + L'_i M_i + lambda^(k_i) M_i M'_i) is integral and in Lambda^4 D_F, hence in Lambda^4 D_R. Reduction gives (2) with Q_reg = sum over d_i = 0 of the reduced products. MINOR 2 (the count of Q_reg is the number of exponents equal to 0, at most s - h).
- Quotient statement: OK (Lambda V -> Lambda (V/D) is an algebra map killing Lambda^2 D . Lambda^2 V and Lambda^4 D).
- Theorem B: OK. sigma(Q) <= (s - h) + 2h + sigma(Q_D); mu maps Lambda^2(Lambda^2 D) onto Lambda^4 D and an alternating form on a space of dimension N has a normal form with at most floor(N/2) pairs; 2t + binom(8t^2,2)/2 = 16t^4 - 2t^2 + 2t exactly (checked for t < 40 and all n in the script). The bound is weaker than the trivial floor(binom(n,2)/2) when n <= 8t^2, as min(n, .) already says.
- Section 4, structural consequence: OK (an arc with no negative exponent is integral and its constant term gives at most s products, so a strict border point has h >= 1).
- Section 5, bullet 1: OK given round 68. Unstated step: the reduction of an integral K((lambda))-point of mu(X_1) lies in Y_1 (the equations of the closure vanish on the generic point, hence on the reduction). Rank-two arcs (s = 1) give Q in Y_1 directly. MINOR 3.
- Section 5, bullets 2, 3: OK given round 68; 8 * 4 = 32, 16 * 16 - 8 + 4 = 252.
- Section 5, common-star paragraph: not a proof (the note says so). The two local statements are correct: from sum_i x_i C_i = 0 with x_i independent, the Lambda^2 Z components of the C_i vanish, and the X tensor Z components z_ij satisfy z_ij = z_ji for i != j; the diagonal z_ii is unconstrained (x_i x_i = 0), which 'symmetric' does not contradict. MINOR 4.
- Section 6: not reproducible (no code committed). The note states that no example with non-integral individual pole products was tested. The audit script tests exactly that case. MINOR 5.
- Section 7 table: consistent with the text. The two rows 'proved using R68' are conditional on round 68, which has no second audit.

MINOR list:
1. Section 2: existence of the Laurent arc is quoted from round 68 and from a standard valuative argument; neither is written in this file, and round 68 has no second audit.
2. Theorem A: sigma(Q_reg) is at most the number of pairs with d_i = 0, which can be smaller than s - h.
3. Section 5, bullet 1: the step 'the reduction of an integral point of mu(X_1)(K((lambda))) lies in Y_1' and the case of a rank-two arc are not written.
4. Section 5, last paragraph: 'symmetric coefficient array' leaves the diagonal entries free; the paragraph is a research plan, not a result.
5. Section 6: the reported runs cannot be reproduced and exclude, by the note's own statement, the case that matters (cross-pair cancellation, non-constant pivot matrices, a frame not given in advance).

Tests: python3 audits/scripts/audit_pole_localization_pass1.py 200 69 (2 s). What it does: plants arcs over F2((lambda)) with two pole pairs whose individual products lambda^(-k) A B are NOT integral while the sum is (two patterns: equal orders k = 1, 2, 3 with x1x2 . x3x4 + x1x3 . x2x4 = 0 in moving coordinates; unequal orders (2, 1)), plus two regular pairs with exponents 0 and 1, in n = 16 and n = 28 variables; hides the frame by a random non-integral change of basis; then, from the scrambled presentation only: saturated lattice by echelon reduction over the valuation ring, alternating normal form (1), check that the frame reproduces T and has independent reductions, choice of evaluations, integral inverse, extraction, identity (3) for every chosen evaluation, (4) with L_i in Lambda^2 D_R (checked in a basis adapted to D_R), integrality and membership of S_D in Lambda^4 D_R, (2) as an exact identity over F2, and Q = Q_reg modulo D. Series are truncated at lambda^80 and compared below lambda^20. Output:
instances passed: 200
all with both individual pole products non-integral: True
dim D range: 11 20 ; n in {16, 28}; bound 2r^2 = 128
instances with Q_D != 0: 168
instances with dim D < n: 196
exponent multisets seen: [(-3, -3, 0, 1), (-2, -2, 0, 1), (-2, -1, 0, 1), (-1, -1, 0, 1)]
monomials of Q mod D (min, max): 0 1
monomials of Q mod D, n = 28 only (min, max): 0 1
dim D for n = 28 (min, max): 11 20
negative controls caught (D minus one vector; wrong extraction), out of 10 attempts each: [6, 10]
bound (6): True
Caveats: F2((lambda)) only (the residue field is not algebraically closed; the proof of Theorem A does not use closedness once the arc is given); planted families with at most two pole pairs, orders at most 3, r = 8; dim D is 11 to 20, far below the bound 2r^2 = 128, so the bound itself is not stressed; the first negative control (D with one basis vector removed) is caught only when that vector is needed, 6 of 10 times; arcs are constructed, not obtained from a point of a closure.

Verdict: second AI audit: no gap found in Sections 2 to 4 (Theorem A, Theorem B, the structural consequence), conditional only on the standard existence of the arc; Section 5 bullets: no gap found, conditional on the border-one classification of round 68 (unaudited). Five MINOR, recorded in the auditor revision of the file. Not PROVEN: AI audit only. What a human expert should look at: the arc-existence step (Zariski closure to a K[[lambda]]-arc with a K((lambda))-lift of bounded rank), which is the only ingredient not executed or rederived here.
