# R034 generalization, step 3: minimal single-row structure and local two-row compatibility

Baseline 1fc08ad; synchronized 7cbabaa before publication. Read concurrent R034_TWO_ROW_EQUALITY_OBSTRUCTION.md, preserve its equality identity. Correction to its opening paragraph: lambda=3 is harmonic at p=5, NOT p=7. At p=7 the harmonic class is {2,4,6}; p=7 is the smallest genuine nonharmonic example for lambda=3. Owner confirms LB39. Its literal formula with w_(lambda b) requires 2h=1 and lambda*h=1, hence lambda=2 in that orientation, not arbitrary lambda. Other harmonic parameters work after relabeling. No full Q3 work.

## LB40. Equality cases have multiple pure ranks; classify the zero-pure-lift class

Let W=direct sum of p independent three-dimensional blocks W_i with volume T_i=u_i v_i w_i, T=sum T_i, x fresh. Theorem M gives sigma(xT)=p. In each block either (x u_i)(v_i w_i) or (u_i v_i+x v_i)(u_i w_i) is exactly xT_i. Choosing the second in j blocks yields pure projection dimension rho=p+j and pure lift rank 2j. Thus every rho=p,...,2p occurs, stronger than the even-step examples in the concurrent note. The rank and projection dimension are invariant under symplectic changes of factor basis of a lift and changes of W preserving the deletion map. No unique type under these operations.

For an arbitrary minimal lift of rank 2p with symplectic support S, let beta:S -> Lambda^2 W delete x. Its kernel K is isotropic: otherwise a symplectic pair in K can be completed to a basis, and its product is zero, contradicting minimality. The projected rank is consequently 2rho-2p. In particular the zero-pure-lift case is precisely rho=p. Then K is Lagrangian, so a symplectic basis gives xT=sum_i (x l_i)(C_i+x m_i). From gamma_p(T)=product_i l_i C_i nonzero, the l_i are independent. Write L=span(l_i); T belongs to L Lambda^2 W.

**Linear-cover equality lemma (all p):** if dim L=p and the sum of the p disjoint volume trivectors T maps to zero in Lambda^3(W/L), then L is a direct sum of one line in each W_i.

Proof: regard T as an alternating trilinear form on W*. A=L^perp has dimension 2p and T|_A=0. Extend scalars to an algebraic closure, which preserves all dimensions and conditions. Let r be the number of blocks W_i* with nonzero projection of A, and restrict to their direct sum. Choose a generic a in A with all these r projections nonzero (a finite union of proper subspaces does not cover A over an infinite field). The alternating bilinear form B_a(b,c)=T(a,b,c) on these 3r dimensions is a direct sum of rank-two forms on each active block, hence rank 2r and radical dimension r. A is isotropic for B_a, so dim A<=2r; thus r=p. Equality forces A to contain the radical of B_a, which is the sum of the p lines spanned by the individual block projections of a. Consequently each block projection of generic a belongs to A. These generic a span A, so every block projection preserves A. Hence A is a direct sum of its block intersections. Each intersection has dimension at most two, because T_i is a nonzero volume. Since dim A=2p, each has dimension two. Dualizing and descending the linear projection invariance to F2 gives the claimed direct sum of lines. QED.

In the zero-pure-lift case choose the generators l_i of these lines and complements of dimension two inside the blocks. Then T=sum_i l_i d_i for their respective quotient volume quadrics d_i, and comparison of the part with exactly one L variable forces C_i mod L=d_i after changing the factor basis accordingly. Thus the remaining C_i are governed by the linear equation sum_i l_i(C_i+d_i)=0; the m_i are arbitrary. This is a complete parametrization of the zero-pure-lift subclass, not of the other p pure ranks.

For two rows, if deletion of both x variables has rho=p, the same isotropic-kernel argument uses either full-height single-row slice to exclude symplectic pairs in the kernel. The two sets of linear factors l_i^(0), l_i^(1) are each independent, and share the same pure basis C_i. Their spaces L0,L1 cannot coincide. If they did, the equality lemma forces this space to be invariant under the coordinate block projections for both triple partitions. The two systems of coordinate projections commute, and their intersections are coordinate lines or zero (any pair of distinct groups identifies a codeword, so no two row triples share more than one variable). Thus the common L is a coordinate subspace selecting one variable per triple in both partitions. The common pure factor space modulo L must be both of the spans of the surviving pair monomials d_i for the two rows. These spans have disjoint monomial supports because distinct rows share no pair, contradiction. This only excludes L0=L1, not the entire rho=p case.

## LB41. Exact harmonic criterion in a non-equivariant local monomial-pair subclass

Normalize moving variable indices by dividing by their b coefficients. Put r_y=0, r_z=1, r_w=1/lambda. Row 0 has triples at common label b, row 1 has triples with labels j+r_g in group g. Two row triples share a variable in group g iff j=b-r_g.

Consider p products, each individually having its x0 coefficient exactly one row-0 triple and x1 coefficient exactly one row-1 triple, each triple used once per row. Assume each product's two pure quadratic factors are monomials (or zero) whose product vanishes individually. No equivariance or constraint on mixed linear coefficients or pure x0x1 coefficients is imposed. Each pure factor must divide one of the two triples because comparing cubic monomial coefficients forces one of them to divide each target. A shared divisor of the two triples of degree two is impossible. Thus neither is zero, they divide different triples, and their zero product requires a common variable u. Write the triples uab and ucd with a,b,c,d distinct, the pure factors (after swapping) ua and ud.

Write full factors as
 A=ua+x0 alpha+x1 alpha'+s x0x1,
 B=ud+x0 beta+x1 beta'+t x0x1.
Comparing x0 and x1 coefficients gives modulo u:
 d alpha+a(beta+b)=0,
 d(alpha'+c)+a beta'=0.
The degree-two monomial equations imply alpha,beta+b,alpha'+c,beta' lie in span(u,a,d) (with matching off-diagonal coefficients). For example after quotient by u, any coefficient outside span(a,d) in alpha or beta+b creates a monomial involving exactly one of a,d that cannot cancel. Hence the x0x1 coefficient alpha beta'+alpha' beta+s ud+t ua has coefficient ONE at bc, since only alpha' includes c and only beta includes b. Every residual pair is either a pair in one of the original triples (a code pair) or a cross-row pair linking noncentral variables of the two triples.

For a nonharmonic parameter, all such cross-row pairs can be attributed uniquely to their row-0 index and center g, and never equal a code pair. Proof: if a cross-row pair is between different groups h,k, g is the third group. In normalized labels, k minus h has value r_k-r_g or -(r_h-r_g), distinct from each other unless r_h+r_k=2r_g. Both differ from the row-0 and row-1 code offsets 0 and r_k-r_h, because slopes are pairwise distinct. Each offset fixes the row-0 endpoint and hence b. If the pair is within one group h, its unordered displacement is ±(r_h-r_g). The two possible centers yield distinct sign classes unless h is a midpoint of the two other slopes. For a fixed center and nonzero displacement, the unordered pair fixes b because 2 is invertible mod p. Thus every off-code pair created by a local product is unique to its row-0 triple and center. In particular its forced bc term cannot be canceled by any other product. Contradiction. The midpoint condition on {0,1,1/lambda} is equivalent to lambda in {2,-1,1/2}. For the harmonic case LB39 (up to relabeling) gives exactly such a local product decomposition. Therefore this local subclass admits a p-product zero-correction decomposition if and only if the parameter is harmonic. QED.

This proof allows arbitrary mixed terms, and even non-equivariant matching of row triples, but does not allow general multi-monomial pure factors, cancellations between nonzero pure products, or cancellation between several terms of either row coefficient. It cannot decide unrestricted sigma.

Independent finite corroboration: local_pair.py searches the narrower explicit choice alpha=d,beta=b,alpha'=c,beta'=a,s=t=0, with all row-center choices and both endpoint-pairing types, via meet-in-the-middle on (used row1 triples,residual pair parity). For p=5,7,11,13 harmonic lambda2 witnesses found and multiplied back. For lambda3 p5 witness verified (harmonic); p7,11,13 no matching in this narrower model. See actual outputs. Analytic proof above covers all mixed coefficient choices in its stated local subclass, independent of the search.

## Status and next priority

At p5 lambda3=1/2, an affine group relabeling of LB39 (swap z,w, scale y indices by 2) gives exactly 5 products, explicitly verified. Thus the proposed solver test at p5 cannot distinguish nonharmonic behavior. p7 lambda3 is the first actual nonharmonic target with interval [7,8]. Neither it nor the general interval [p,p+1] has been closed. A future compatibility argument must allow nonzero pure products canceling across products or multi-monomial pure factors. LB40 does not remove the other pure ranks. No claim of ordinary nonharmonic lower bound p+1, no frozen branches reopened.

Reproduction: experiments/exterior-lb/r034_generalization/two_row/check.py and local_pair.py, actual output in results.txt and local_pair_results.txt. Both run locally, all found decompositions multiplied back.

## Auditor revision (2026-12-05, second AI audit, run 46)

No statement changed. One clarification of LB40, paragraph "For two rows" (sentence "the same isotropic-kernel
argument uses either full-height single-row slice"), because LB43 to LB47 rest on it. The one-row argument cannot be
repeated literally: two elements x0 a + x1 b + s x0 x1 and x0 a' + x1 b' + s' x0 x1 of the two-row kernel have product
x0 x1 (a b' + a' b), which need not vanish. The complete argument: let s be the substitution x1 = 0. The image s(omega)
of the lift is a lift of x0 T0, whose strength is p, so s is injective on the support S and s(S) is symplectic for
s(omega). By the one-row statement the kernel K' of "delete x0" on s(S) is isotropic. Deleting both variables is
"delete x0" after s, hence K = s^{-1}(K') is isotropic for omega, dim K <= p and rho >= p. For rho = p take a basis
k_i = x0 a_i + x1 b_i + s_i x0 x1 of K and partners C_i + x0 m_i + x1 m'_i + t_i x0 x1; the coefficients of x0 and x1
give T0 = sum a_i C_i and T1 = sum b_i C_i with the same C_i, and (a_i), (b_i) are independent by the slices x1 = 0 and
x0 = 0. Details and tests: audits/AUDIT_R034_TWO_ROW_COMPATIBILITY_02.md.
