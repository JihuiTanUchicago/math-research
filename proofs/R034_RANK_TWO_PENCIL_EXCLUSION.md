# LB47. A rank-two projected lift requires the pencil <ab, ac+bd>

For distinct code rows and p>=5, in a p-product witness at pure dimension p+1 the supporting pure pencil has, in suitable linear coordinates and pencil basis, generators ab, ac+bd with a,b,c,d independent. In particular the common-divisor branch of LB46 is impossible.

## Delete the common coordinate

Suppose LB46 applies. Delete its common coordinate u. Both correction terms uG disappear. The remaining m=p-1 kernel coefficients in each row are bases of disjoint coordinate spaces A and B, because together with u they were bases before deletion. Call the remaining coordinates V. Each surviving triple has types A,B,V, and each A or B coordinate occurs exactly once per row. The third coordinates are distinct within each row; the two rows can use different subsets of V.

Change the basis of the common list of m quadratic partners contragrediently to normalize the first linear coefficient list to the coordinates a_i of A. Write the two rows as sum a_i F_i and sum_i,j M_ji b_j F_i, with M invertible and b_j the coordinates of B. Write their actual triple lists as a_i h_i d_i and g_j b_j e_j, respectively. Here h_i belongs to B, g_j to A and d_i,e_j to V. Use subscripts on F to denote its bidegree component relative to these three coordinate spaces, e.g. BV.

Comparison of ABV terms gives (F_i)_BV=h_i d_i and sum_i M_ji (F_i)_AV=g_j e_j. Let N=M inverse. In the first row the AAV component vanishes. At e_j this says (sum_i N_ij a_i) g_j=0, since the e_j are distinct. The first vector is nonzero, so over F2 it equals g_j. Hence N is the permutation matrix matching g_j to a_i. In the other row, BBV vanishes; at d_i it says (sum_j M_ji b_j) h_i=0. The inverse permutation must therefore match the same i,j by h_i=b_j. The corresponding triples share two coordinates. This contradicts the cross-row intersection bound. This adapts LB43 to punctured rows without assuming their surviving third-coordinate sets coincide.

## Remaining pencil normal form

Take independent quadratic generators C,D with exterior product CD=0. For clarity, choose a Darboux basis for C of rank 2r, with r disjoint pair monomials and extra unused coordinates. For r>=3 any non-pair monomial of D misses some whole pair of C. Its product with that pair has no other whole pair, so its coefficient must vanish. Coefficients on the r whole pairs are equal by comparing the unions of two pairs. Thus D would be proportional to C. The same reasoning for r=2 eliminates every monomial of D touching an unused coordinate (unless zero); hence if any generator has rank four then the entire pencil lives on its four-dimensional support.

If all nonzero generators have rank two, write C,D as decomposable bivectors. Vanishing of CD makes their support planes intersect, giving the excluded common factor. Otherwise use the four-dimensional support just obtained. The Pfaffian there is a scalar quadratic function whose polarization is exterior multiplication in the volume basis (expand its three complementary pair products). It restricts to a linear functional on this pencil because CD=0. It is nonzero at a rank-four member, so precisely one nonzero member has rank two. Write it as ab. For a rank-four partner D, abD=0 kills its component on the complementary two-plane. Thus D=ka b+a c+b d with c,d in a chosen complement. Its rank four requires c,d independent (its divided square is abcd). Add k ab to D to obtain the stated normal form. Conversely this pencil has zero product and ranks 2,4,4; this only verifies the pure constraint.

## Finite check

Run node punctured_cover_matching.js in the two_row experiment folder. For every LB46 pair the script deletes the common coordinate and compares the required A,B matchings in the two residual rows. The output counts that necessary condition, not full SAT calls. The analytic argument excludes all such pairs. Actual output: punctured_cover_results.json. The residual normal form and all higher pure dimensions are open. Unrestricted p7 strength remains 7 or 8.

## Auditor revision (2026-12-05, second AI audit, run 47)

No statement changed. One clarification of the section "Remaining pencil normal form", which starts from
"C D = 0" without a reason. In the adapted symplectic basis of LB46 the kernel elements k_i have no pure part, so
the pure part of the product sum, sum_i k_i f_i + e f, equals C D; the target x0 T0 + x1 T1 has no pure part.
Hence C D = 0 for the two pure components C, D of the final pair, which span the support of the projected lift.
Details and tests: audits/AUDIT_R034_RANK_TWO_PENCIL_EXCLUSION.md.
