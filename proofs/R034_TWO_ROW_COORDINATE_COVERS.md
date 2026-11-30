# LB43. Coordinate covers are impossible in the two-row zero-pure-lift case

Work over F2 with W spanned by 3p moving variables. In each row the p triples partition these variables. Assume two triples from different rows share at most one variable, as holds for the two distinct rows of the code. Let T0,T1 denote their sums. In a minimum p-product lift of x0 T0 + x1 T1 whose pure factor span has dimension p, at least one of the two LB40 linear covers must contain a non-coordinate block line.

## Proof

The kernel of simultaneous pure projection on the symplectic factor support is Lagrangian by LB40. In a paired basis with its first half in the kernel, comparison of the two single-x coefficients gives

    T0 = sum_i a_i C_i,       T1 = sum_i b'_i C_i.

Here the C_i are the common pure partners. By LB40 the kernel coefficient maps for each row are isomorphisms onto their respective p-dimensional covers. Suppose both covers are coordinate. Choose the kernel basis to make a_i the selected coordinate in row-0 triple i. The second set of kernel coefficients b'_i is a basis of the second cover. Write its selected coordinates as b_j, indexed by row-1 triples, and write b'_i = sum_j M_ji b_j with M invertible.

Modulo the first cover, the C_i equal the complementary pairs in triples i. Indeed the component of T0 with exactly one first-cover coordinate reads off each of these pairs. Modulo the second cover the same reasoning makes sum_i M_ji C_i equal the complementary pair of triple j. Project now modulo the sum of both covers. The two families of surviving complementary pairs must span the same space by invertibility of M. They are coordinate monomials from disjoint pair sets, since distinct-row triples cannot share a pair. Hence no complementary pair survives on either side. Each row-0 complementary pair must contain a second-cover coordinate; the p pairs are disjoint and the second cover selects just p coordinates. It follows that precisely one is selected per pair, the covers are disjoint, and each meets every triple of either row exactly once.

Call the first, second and remaining coordinate sets A,B,D. Each triple has one coordinate of each color, and each color occurs bijectively within each row. Write row-0 triples as a_i h_i d_i and row-1 triples as g_j b_j e_j, where h_i belongs to B and g_j to A. Projection of C_i to the BD component is h_i d_i. Projection of sum_i M_ji C_i to AD is g_j e_j. Put N=M^{-1}. Consequently the AD component of C_i is sum_j N_ij g_j e_j.

The AAD component of T0 vanishes. Taking its coefficient at e_j yields

    (sum_i N_ij a_i) g_j = 0.

The first vector is nonzero by invertibility. In an exterior algebra two nonzero vectors have zero product exactly when proportional. Over F2 the first vector therefore equals g_j. Thus N is a permutation matrix, matching each j with the unique i for which a_i=g_j. Its inverse sends that i back to j. Independently the BBD component of T1 vanishes. At d_i it gives

    (sum_j M_ji b_j) h_i = 0.

Hence the matched j also satisfies b_j=h_i. The matched triples share both their A and B variables, a contradiction. This proof allows arbitrary C_i, including all annihilator corrections of LB42. QED.

## Finite check and scope

The accompanying JavaScript enumerates ordered coordinate cover pairs and checks the two necessary stages. It counts 48 of 4,782,969 pairs surviving the common quotient at p=7, lambda=3, and zero satisfying both matching conditions. The harmonic control p=5, lambda=3 also has zero survivors. The obstruction concerns coordinate covers at pure dimension p; harmonic upper bounds can coexist with it. General block lines can be sums of two or three coordinates. Replacing them by leading coordinates requires a separate argument about the simultaneous equations. Higher pure ranks also remain open. The unrestricted p=7 interval is [7,8].

Run node coordinate_covers.js in experiments/exterior-lb/r034_generalization/two_row/. The JSON output was captured by executing the same JavaScript function with a JSON logging sink.
