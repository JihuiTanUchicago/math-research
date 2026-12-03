# R034 checkpoint: a common parity on two 819-dimensional pure fibers

Let U have basis y_j,z_j,w_j for j modulo 7. Work in the exterior algebra over F2 with two additional row variables x_0,x_1. The target is the sum of x_r y_b z_(r+b) w_(r+3b) over r=0,1 and b modulo 7. Split each quadratic factor into its part P on U, its one-row-variable part M, and the scalar bit d times x_0 x_1. Write L=M+d x_0 x_1. The calibrated mixed parts, in product b, are
M_A=x_0 z_(b+1-h)+x_1 y_(b-h), M_B=x_0 z_b+x_1 y_b, with h=1/3 mod 7. Fixing these M's is a restriction. Each of the fourteen P's ranges over all 210 pure edges independently.

## Affine restrictions and certificates

For a specified scalar mask, the row-containing coefficients give the linear system
sum_b (P_A L_B + L_A P_B) = target + sum_b L_A L_B.
Pure output is R=sum_b P_A P_B, required to vanish. Rotation by one sends y,z indices forward one and w indices forward three, rotating the seven product pairs while preserving the target and the specified M's. Consequently linear consistency and nullity are constant along each mask orbit. uf_masks.py partitions all 16384 masks into 2344 such orbits, solves a representative of each and weights by its actual orbit size. See uf-masks.log. All 8192 even-weight masks have inconsistent row equations. All 8192 odd-weight masks have affine dimension 819.

Consider the mask that sets exactly the seven A bits and the mask that sets exactly the seven B bits. Write Y,Z,W for the sums of the seven corresponding dual basis vectors. With lowercase letters below denoting individual dual vectors, set
f = y_0 wedge W wedge (Y wedge w_6 + Z wedge w_1).
Expanding the first summand gives 6*6 quartets and expanding the second gives 7*6, with disjoint supports. On either entire affine fiber, f(R)=1.

Here is the finite certificate argument. Echelon reduction expresses each pure coefficient as an affine polynomial in 819 bits. For each quartet q and each of its six ordered edge/complement choices, multiply the matching left and right polynomials for every product b and sum modulo two. Reduce t_i squared to t_i. This gives precisely R_q, since only disjoint edges contribute. Sparse elimination of these polynomial rows, tracking each row addition, produces the constant polynomial 1 from the same 78 quartets for each mask (uf_parity.py and uf-cert1/2.json). For independent verification uf_check.py constructs the linear equations from output coordinates, uses the opposite pivot order, and sums the certificate quartets directly. For the coefficient matrix of affine products indexed by 0 (constant) and 1 through 819, the constant is C_00, the linear coefficient is C_ii+C_0i+C_i0, and the off-diagonal coefficient is C_ij+C_ji. The checker verifies constant 1 and zero nonconstant coefficients in both cases. uf_factor.py checks equality with the displayed exterior expression. As a true solution requires R=0, both calibrated fibers are inconsistent.

For a single A or B bit at b=0 the old parity has respectively 12 or 6 nonconstant terms in the independent coordinates. Repeating the same certificate construction yields supports 97 and 58 and independently verified constant 1. Rotation covers all fourteen singleton masks. In total these certificates account for sixteen odd masks. Linear feasibility alone leaves the pure equations unresolved for the other 8176 odd masks in this census. No condition fixing M or d is imposed on the unrestricted frontier by these calculations.

## Application to unrestricted solving

Every true assignment, even with arbitrary mixed parts, satisfies f(R)=0 because the target has zero pure part. The same holds for each of the seven translated functionals. Direct elimination on their quartet supports gives rank seven. This is independence as functionals on quartic coordinates, not a probability estimate on attainable residuals. For each support form the edge-pair matrix K with entry one precisely for disjoint edges whose union is selected. The parity on a product is a^T K b. Row reduction factors the rank-ten K into ten rank-one matrices, hence ten products of linear forms suffice per factor pair. Summing the seven pairs gives the exact solver assertion at either right-hand side. uf_pair_check.py compares the emitted Boolean assertion with direct multiplication in 28 tests. Zero target parity is supported by projected_dual.py. resume.py records exact seeds for replay.

The 59 archived rank-ten prefilter candidates in leaf-10-02-180.jsonl all violate at least one translate. In the subsequent one-equation measurement one new candidate passed that equation and failed another translate. With all seven asserted on rank fourteen one recorded candidate passed all seven and failed the joint mixed-image test. The logs and frontier record budgets, outcomes and coverage. These observations demonstrate filtering on recorded candidates only. New joint separators are verified directly by uf_joint_check.py. The harmonic positive template control with the exact parity yields the LB39 decomposition, independently verified at rank fourteen. The matched negative template control concerns only the template. No unrestricted leaf closure follows from either control. Next compare the seven equations on a long rank-ten continuation and measure candidate yield and terminal decisions separately.

## Reproduction

Run from this directory with the existing solver dependencies. Certificate extraction and verification:

    python uf_parity.py
    python -c 'from uf_parity import run; run(1,True); run(2,True)'
    python uf_check.py
    python uf_masks.py
    python uf_factor.py
    python uf_translate.py
    python uf_pair_check.py
    python uf_joint_check.py
    python audit_frontier.py

From copies of the respective preceding frontier snapshots, resume the measurements with:

    python resume.py --checkpoint jm10.log --seconds 180
    python resume.py --checkpoint leaf-10-02-180.log --exact-seed uf-exact.json --seconds 150
    python resume.py --checkpoint leaf-14-33333333333333-135.log --exact-seed uf-seven.json --seconds 160

Archived independent checkers verify the saved records without reproducing solver timing. This checkpoint adds no rank-exclusion theorem. External mathematical audit is open.
