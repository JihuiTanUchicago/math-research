# R034 generalization, step 3: code parameters and row-subform strength

Started at 7c59890, synchronized e4b0a55 before publication. Scope per owner: do not enlarge pure-factor search; Q3 decision frozen. Read concurrent R035 update (round 341), whose exhaustive p=5 cross-type sparse search also reports at most three rows, but does not cover arbitrary seeds. No inference of an unrestricted upper or lower bound from its finite search.

## 1. Exact coverage for the existing pure template

Let p be odd, λ≠0,1, τ_b act on y,z,w labels by (b,b,λb), and Tr=sum_b τ_b. Normalize the existing LB34 incidence pattern by the code's translations and scaling of labels:
F=y0 z0, G=y0 z1+z0 w_t. Here t ranges over F_p (one offset in the existing template, not a new pure-support search). Allow arbitrary mixed linear coefficients in both orbit factors and corrections of x-degree >=2. The pure product FG=0. Row a is available precisely if its cubic T_a lies in Tr(WF+WG), as in R035.

**Exact statement.** The covered labels are {0}, plus 1 iff t=1, plus -1 iff t=λ-1. Thus the maximum is 3 iff λ=2 and otherwise 2.

Proof: write the coefficient multiplying G as u and the coefficient multiplying F as v. Look at the orbit of y0 z1 w_j arising from the w_j coefficient of u. The same coefficient creates z0 w_t w_j for j≠t. Distinct j≠t give distinct orbits, because the lone z label fixes the translate. No term from F can contribute there. Hence all such coefficients vanish. Row 1 is possible precisely for j=t=1. For the y_j coefficients of u, the repeated-y component of uG has y_j y0 z1. For j≠0, its orbit can be canceled by vF only if the y pair contains 1: anchor z at 1, and the y0 in F is then y1. Hence j=1 is the only possibly nonzero coefficient with j≠0. Its four-partite term y1 z0 w_t gives row -1 iff t=λ-1. The j=0 term can only contribute to row 0. Terms of u or v involving z cannot produce a four-partite cubic. Terms vF involving w contribute only to row 0. This proves necessity, since different four-partite orbits have disjoint supports. Sufficiency follows from Tr(w0 F)=T0, Tr(w1 G)=T1 if t=1, and Tr(y1 G+y_{-1} F)=T_{-1} if t=λ-1 (the repeated-y terms cancel). QED.

Relabeling the three moving groups and their indices sends λ to its anharmonic orbit {λ,1/λ,1−λ,1/(1−λ),λ/(λ−1),(λ−1)/λ}. Indeed the three slopes A_i/B_i of the moving coordinates A_i a+B_i b are {0,1,1/λ}; changing their order sends λ to the ratio of two differences of these slopes. This preserves the row axis up to affine scaling. Thus the maximum for this template up to such relabeling is three exactly for the harmonic class {2,-1,1/2}, otherwise two. This is NOT an upper bound on row coverage for arbitrary pure seeds.

Executed all offsets at p=11,13 for λ=2,3,4 by complete linear elimination of the cubic image. The image rank is 6p−4 in every case. Results:
p=11: harmonic {2,6,10}; other class {3,4,5,7,8,9} (λ=3 and 4 are isomorphic).
p=13: harmonic {2,7,12}; λ=3 class {3,5,6,8,9,11}; λ=4 class {4,10}.
For λ=2 at t=1 the rows are {-1,0,1}, otherwise {0}. For λ=3,4 at t=1 rows are {0,1}, at t=λ−1 rows are {-1,0}, otherwise {0}.

## 2. Explicit bounds and simplification of the harmonic gadget

For any λ≠0,1 and adjacent rows r,r+1, use
A_b=y_b z_{r+b}+x_{r+1}w_{r+1+λb},
B_b=y_b z_{r+1+b}+z_{r+b}w_{r+1+λb}+x_r w_{r+λb}.
Their orbit sum is the two-row target plus x_r x_{r+1} J, J=sum_d w_d w_{d+1}. All pairs of adjacent rows share J. Therefore σ(Q_p^(λ))≤p(p+1)/2+1. LB12's (p²+1)/2 applies to all these codes (every pair projection bijective), and is smaller. Both leading coefficients are 1/2. Actual verified two-row tiling counts at p=11,13 are 67,92; independently verified LB12 counts 61,85. For λ=2 retain LB34 counts 49,71 with coefficient 1/3.

A simpler harmonic three-row gadget is obtained directly from the above three row solutions. For middle row c, set
A_b=y_b z_{c+b}+x_{c-1}y_{b+1}+x_{c+1}w_{c+1+2b},
B_b=y_b z_{c+1+b}+z_{c+b}w_{c+1+2b}+x_{c-1}y_{b-1}+x_c w_{c+2b}.
Then the three-row target is the orbit sum plus
x_{c-1}x_c Y_{c-2}+x_{c-1}x_{c+1}Y_{c+3}+x_c x_{c+1}J,
where Y_h=sum_b y_b w_{2b+h}. Proof by the cubic row calculation above and expansion of mixed-mixed products. At p=5 the two Y labels differ by 5 and are equal. The three rows need at most p+2=7 products; add the two-row gadget sharing J for all five rows, giving σ(Q5)≤12 (improves LB34=13). These witnesses were multiplied back exactly. At p=7 the three-row bound is 10; for six rows LB34's grouped corrections give 18.

For fixed normalized t=1, the full mixed coefficient fibers each have size 16 in the tested cases. Exhaustive 16² search for rows 0,1 gives nonzero correction for every choice, even allowing the two pure-x coefficients in the orbit seed (test modulo Tr(F),Tr(G)); one product suffices. For λ=2, exhaustive 16³ search for -1,0,1 with no pure-x terms in the seed and corrections restricted to Λ²X times Λ²W gives exact minimum correction count 2 at p=5, 3 at p=7,11,13, by rank of the residual flattening. No assertion about arbitrary correction factorizations or changing pure seeds.

## 3. Lower bounds for k consecutive rows (original λ=2)

Let R_k=sum_{a=0}^{k-1} x_a T_a, 1≤k≤p. For every row, quotienting out the other x variables gives x_a times p disjoint cubic triples. Theorem M implies σ(R_k)≥p; for k=1 equality via p monomial products. This remains true for every λ≠0,1 and every nonempty row set. It is not additive in k.

Exact divided-power heights by parity of disjoint monomial matchings (dynamic programming grouped by x, and separately by y for the projected cubics):
p=5, k=1..5: hγ(R_k)=1,2,3,3,3. p=7, k=1..6: 1,2,3,4,5,5. For p=5,7 these heights are the same for λ=2,3,4. The full x-line projection maximum cubic height is p for every k (coordinate slices attain it and the cubics have only 3p variables). In particular this family of Theorem M tests cannot improve p.

For LB06, the intrinsic variable dimension is 3p+k. For k≥2 there is no common linear wedge factor of R_k: decompose a putative wedge annihilator v into four group components; multidegrees are disjoint. In each group, comparison at fixed labels of the other three groups forces v_g wedged with each participating coordinate variable to vanish, since each other-label triple uniquely determines the omitted one. At least two coordinate variables participate in each group, hence all v_g=0. Thus in any splitting R_k=Q0+zT with z a basis vector in the intrinsic space, Q0≠0 and hγ(Q0)≥1. LB06's numerical bound hγ(T)−hγ(Q0)≤floor((3p+k−1)/3)−1≤p for k≤6. For general k≤p it is O(p), not a quadratic bound. This is a bound on this specific numerical method, not all ideal-membership consequences of LB06.

Generalized LB22: for any single product P, γ_j(Q−P)=γ_j(Q)+Pγ_{j−1}(Q) since P²=0 and γ_l(P)=0 for l≥2. If Q has a rank-2t lift, take a symplectic pair in its support and P=AB. Necessarily Pγ_{t−1}(Q)=γ_t(Q). Furthermore if γ_{t−1}(Q)=0, then γ_{t−2}(Q)P equals the product of the other t−1 symplectic pairs, since γ_{t−1}(Q−P) is exactly that product. It is annihilated by every C in the support, by either expression. Linearity in B extends from symplectic pairs to all pairs as in LB22. Hence γ_{t−2}(Q)ABC=0 for all A,B,C in the support. At t=3 this recovers LB22. For the p=5,7 row tests and t=p, the first identity has both sides zero since h≤p−2. The second gives a nontrivial necessary trilinear constraint when h=p−2 (p=5,k=3,4,5; p=7,k=5,6), but has not yielded an exclusion. The condition alone admits arbitrarily chosen 2p-dimensional subspaces of the quadrics divisible by a common vector; one must additionally require Q in their multiplication image. No stronger numerical lower bound is established by this identity in this batch.

Verified best upper bounds among the explicit constructions tested:
p=5 k=1..5: 5,6,7,11,12.
p=7 k=1..6: 7,8,10,15,17,18.
All lower bounds p. Only k=1 exact ordinary strength; no claimed exact values for k>=2. At p=5 k=6 is undefined for distinct rows. A fixed range k≤6 cannot establish a uniform ck p lower for unbounded k (p≥kp/6 is tautological in that range).

## 4. Decision

Retain Q_p as a candidate for now; use λ=3 as a nonharmonic comparison, not a proven better candidate. λ=3 and 4 at p=11 are equivalent; at p=13 they differ but all tested lower methods have identical numerical bounds. The harmonic template gives quadratic leading coefficient 1/3; the nonharmonic variants give 1/2, but no unrestricted maximum number of rows and no asymptotic lower bound. Do not equate the template obstruction with a general constant k cap or assume different code parameters improve actual strength. No continuation of frozen Q3 or expansion to new pure-support models. 
