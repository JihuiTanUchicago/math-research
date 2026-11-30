# LB45. Complete exclusion of zero pure lift for two code rows

For two distinct rows of the four-group code (a,b,a+b,a+lambda b) over an odd prime index field, with lambda distinct from 0 and 1, any p-product decomposition over F2 has pure projection dimension at least p+1 after deletion of both row variables. The argument for p>=5 is analytic. For p=3 the last combinatorial step uses the attached 343-case exhaustion.

## Block multidegrees

Assume pure dimension p. Use LB40's Lagrangian kernel and take common pure partners C_i and bases for the row coefficients, so T0=sum l_i C_i and T1=sum b_i C_i. By its cover lemma the kernel basis can be chosen to make each l_i span a line in a different first-row triple space W_i. Put A=direct sum of these lines. Choose a complement U_i to each line inside W_i and let d_i be its volume bivector. The first row equals sum l_i d_i, since each local volume is nonzero over F2. Comparing the terms with exactly one A variable in T0 gives C_i modulo A equal to d_i, without any assumption on the coordinates of the lines.

In W/A=direct sum of U_i, T1 consequently equals sum (b_i mod A)d_i. The summand in which the linear factor comes from U_i vanishes by dimension two. All other terms have degree two in one block and degree one in another. On the other hand each second-row triple meets three distinct first blocks; its projection has degree one in each of these blocks or vanishes. The direct decomposition of the exterior algebra by block multidegree therefore gives T1 mod A=0.

## Distinct block supports force coordinate lines

If the unordered block triples of the second row are all different, each second-row monomial must vanish separately modulo A. Its three projected vectors belong to three different direct summands. Their exterior product is identified with their simple tensor, which is nonzero if all three vectors are nonzero. Hence at least one coordinate of each second triple belongs to A. The p second triples have disjoint coordinates. A block line contains at most one coordinate vector, so killing p triples requires every one of the p block lines to be coordinate. This contradicts LB44.

For first and second row indices a and a+delta, label the first blocks by the y index. The second triple indexed by b uses the first blocks b, b+delta and b+delta/lambda. These are three distinct labels. The unordered supports are all translates of a three-element set. If a nonzero translation stabilized that set, its orbit from any element would contain all p indices, impossible for p>3. This proves the assertion for every prime p>=5.

At p=3 the only parameter is 2. The three supports coincide. The script computes the actual projected tensor, adding contributions in a shared tensor basis whenever supports coincide. Among all 7^3 choices precisely six give zero; all six are coordinate covers. LB44 excludes them. Row shifts and scaling all indices normalize any two distinct rows to 0 and 1, with moving indices shifted first to make the first row 0. This finite check suffices for p=3.

Finally the kernel of simultaneous deletion on the 2p-dimensional factor support is isotropic by LB40, hence has dimension at most p. Thus dimensions below p were already impossible. In the equality-length problem the remaining pure ranks are 2rho-2p >= 2. This is a restriction on minimum-length witnesses and does not determine whether a length-p witness exists at p=7, lambda=3. Neither ETH preprint is needed here.

## Reproduction

Run node block_quotient.js in experiments/exterior-lb/r034_generalization/two_row/. For each block, map the three coordinate vectors to F2^2 by eliminating a pivot of the chosen line. Encode each simple tensor in eight bits in increasing block order and XOR by unordered support. The reported zero count tests vanishing of the projected second cubic only; LB44 supplies the subsequent exclusion. Actual output: block_quotient_results.json.
