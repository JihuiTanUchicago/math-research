# LB46. Coordinate localization of a common linear divisor

Consider two distinct code rows at a prime p>=5, with a length-p decomposition whose simultaneous pure projection dimension is p+1. Suppose the two-plane supporting the projected lift consists of quadrics divisible by a common nonzero vector u. Then u is a single coordinate. More precisely the two row covers constructed below are coordinate common transversals and meet in exactly the line spanned by u.

## Adapted factors

The kernel of deletion on the symplectic support is isotropic (LB40) and has dimension p-1. Complete a basis of it to a symplectic basis. The first p-1 pairs have a kernel factor and a partner with pure component F_i. The final pair has independent pure components C=u c and D=u d spanning the support of the projected bivector. Comparing coefficients of a single row variable x_r gives
           
    T_r = sum_i l_ri F_i + u G_r,

where G_r is a sum of the two linear coefficients of the final pair times d and c respectively. Terms involving both row variables are immaterial to this necessary condition.

Put A_r=span(l_ri,u). The row cubic has linear-cover number p: a cover of dimension k gives a sum of k linear-times-quadratic terms by expansion in a basis extending the cover, hence an at-most-k product decomposition of x_r T_r, whereas Theorem M gives strength p. Thus (l_ri,u) is a basis of A_r. LB40's linear-cover equality lemma gives one line in each r-row block.

For either r, choose local line generators v_j and local complement volumes d_j in the quotient by A_r. Let z_i be the basis (l_ri,u) and H_i the paired quadrics (F_i,G_r). Writing z_i=sum_j m_ji v_j gives an invertible matrix. Comparison at A_r-degree one gives sum_i m_ji H_i mod A_r = d_j. Thus every F_i mod A_r lies in the span of local pair volumes. This argument does not require u to be an individual block generator.

## Both covers are common coordinate transversals

Modulo A_r, the other row loses its u G term. Its expression through the F_i has only block degree (2,1), while its code expression has only degree (1,1,1). By LB45's translate argument (also valid with the two rows interchanged), the other row's triples have distinct block supports. Each triple must vanish individually, forcing A_r to contain a coordinate from each of p disjoint triples. The p block lines are consequently all coordinate and A_r is a transversal for both partitions.

## Exact intersection

Let t=dim(A_0 intersect A_1), which is at least one because of u. Quotient by A_0+A_1. Each F_i now lies in the intersection of the two spans of surviving complementary coordinate pairs. These spans have disjoint monomial bases because no pair occurs in both rows. Hence all F_i vanish. On either side all surviving d_j are now spanned by the single image of G_r, so at most one pair survives. In fact exactly t survive: A_0 and A_1 each select one coordinate in every triple of that row, and its complementary pair survives precisely when the two selections agree. Thus t=1. The intersection of coordinate spaces is coordinate, proving the assertion about u. Moreover each G_r projects precisely to the surviving pair from its row.

## Computation and limits

The script enumerates common coordinate transversals and counts ordered pairs meeting in one coordinate. It tests projected cover data only. At p=7, lambda=3 there are 168 ordered pairs; realizing one requires the full coefficient equations including the mixed x0 x1 residual. The proof covers only pencils with a common divisor. The unrestricted strength interval is [7,8]. Run node common_divisor_covers.js in the two_row experiment directory.
