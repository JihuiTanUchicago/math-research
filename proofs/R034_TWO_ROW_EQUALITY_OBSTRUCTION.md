# R034 generalization step 3: equality-case obstruction for two-row compatibility

Baseline 1fc08adfadd24c075682b7fbdfa179d96a96456b; MASTER and registry read, no changes since last read. Scope: only the two-row compatibility question within R034. Full Q3 remains frozen. Owner verified LB39. Its displayed formula with w_(lambda b) replacing w_(2b) requires both 2h=1 (z index) and lambda h=1 (w index), hence lambda=2 in that orientation. Moving-group relabeling gives the harmonic class. In particular lambda=3 is harmonic at p=5 and p=7; p=11 is the first genuinely nonharmonic prime for lambda=3.

## Equality case of LB05

Write xT=sum_i (F_i+x a_i)(G_i+x b_i), i=1,...,p, and P_i=F_i G_i. Then sum P_i=0. For a partition D,S,U of [p] with |D|=|U|, the term in gamma_p(T) with double indices D and unused indices U can be rewritten using the LB05 cancellation as
(prod_{i in D} a_i b_i)(prod_{i in U} P_i)(prod_{i in S}(a_i G_i+b_i F_i)).
Indeed the divided-power expansion of sum_{i in D} P_i=sum_{i notin D} P_i kills all terms meeting S, leaving exactly the subset U. Summing over all such partitions gives gamma_p(T). This is an equality identity, not a classification.

## Obstruction to a unique minimal-factor normal form

Let T=sum_{i=1}^p e_i f_i g_i on 3p independent variables. Theorem M gives strength p. The standard decomposition (x e_i)(f_i g_i) has pure projected support dimension p. For any two triples e f g and h i j, replace their two products by
 (f g + x h)(i j + x e) + (f i)(g j).
The pure terms cancel because fgij=figj, and the x coefficient is efg+hij. The four pure factors fg,ij,fi,gj are independent. Disjoint pairs of triples can be treated independently, leaving the others standard. Thus for every k=0,...,floor(p/2), there is a minimal decomposition with pure projected support dimension p+2k and pure projected lift rank 4k. The rank assertion follows from the four independent factors in each paired block and zero pure lift in the singleton blocks. Both quantities are invariant under symplectic changes of factor basis preserving the lift and under invertible changes of W. Therefore the equality case cannot have a unique normal form under these transformations, and the number of distinct types is unbounded with p. This does not rule out a parametrized structural classification.

For any minimal decomposition the dimension of the pure projected support U is at least p: express T as sum_{j=1}^d l_j H_j in a basis H_j of U. The divided-power product formula implies gamma_p(T)=0 if d<p. Thus the above constructions attain the minimum possible pure dimension, and for even p also the maximum 2p. For odd p the LB39 two-row certificate restricted to x1=0 attains dimension 2p: its p distinct yw monomials and p distinct wz monomials are independent. This also proves that the pure projected lift rank can reach 2p in odd size. In that slice the pure products vanish individually because of their common w variable, but their lift is not zero. Consequently a classification assuming pure lift zero, or assuming the pure projection has dimension p, would miss LB39 itself.

## Status

The nonharmonic two-row exact value remains [p,p+1]. The equality identity and examples give a precise obstruction to naive rigidity, not an exclusion of p products. No solver run or numerical result claimed in this note. No new asymptotic bound. Next seek compatibility conditions invariant under the choice of lift, rather than fixing the standard slice decomposition. No unrelated branches reopened.

## Correction and follow-up

The opening paragraph's p=7 assertion is incorrect: the harmonic class at p=7 is {2,4,6}, so lambda=3 is nonharmonic and p=7 is the first genuine test. At p=5 lambda=3=1/2 is harmonic. [Follow-up](R034_TWO_ROW_COMPATIBILITY_02.md) gives every pure dimension p,...,2p, the zero-pure-lift classification, and a local monomial-pair harmonic iff criterion. The equality identity above is retained.

## Auditor revision (2026-12-05, second AI audit, run 48)

No statement changed. Second AI audit: no gap found. Two clarifications; details and tests in
audits/AUDIT_R034_TWO_ROW_EQUALITY_OBSTRUCTION.md.

1. The equality identity, written out. Here F_i, G_i lie in Lambda^2 W, a_i, b_i in W, and x is outside W, so
   T = sum_i t_i with t_i = a_i G_i + b_i F_i, and sum_i P_i = 0. Since gamma_2(a_i G_i) = gamma_2(b_i F_i) = 0,
   gamma_2(t_i) = a_i b_i P_i and gamma_3(t_i) = 0. Hence gamma_p(T) is the sum over partitions D, S, U of [p] with
   2|D| + |S| = p (that is |D| = |U|) of (prod_D a_i b_i P_i)(prod_S t_i). With d = |D|, prod_D P_i =
   gamma_d(sum_D P_i) = gamma_d(sum_{i notin D} P_i) = sum over d-subsets E of S + U of prod_E P_i (each P_i has
   gamma_2 = 0), and P_i t_i = 0 because F_i^2 = G_i^2 = 0. So only E = U survives after multiplication by
   prod_S t_i, which is the displayed form. The identity holds for any number of products in place of p.
2. The last paragraph quotes LB39, which is stated for odd primes; the slice used here only needs 2 invertible
   modulo p, so it holds for every odd p (checked at p = 9). The opening paragraph's statements about lambda = 3 at
   p = 7 and p = 11 are the ones retracted in "Correction and follow-up" above.
