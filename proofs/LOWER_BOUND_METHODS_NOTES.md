# Lower-bound methods for sigma: what each can give at most

Claude research session, round 330. Purpose: for the objective "explicit
quartic family with \(\sigma(Q_n)=\omega(n)\)", record for each technique
available in the archive the largest bound it can possibly certify, with
proof. All statements PENDING AUDIT. Notation as in
EXPLICIT_LOWER_BOUNDS_PHASE_A.md; \(V=\mathbb F_2^n\), \(E=\Lambda^2V\).

Summary: every method below is capped at a linear bound, and for the same
reason: it measures something by the rank of an element of
\(\Lambda^2V\) (at most \(n\)) or by a quantity bounded by the slice rank
(at most \(n\)).

| Method | Certifies at most | Reason |
|---|---|---|
| M0 divided powers (R010) | \(n/4\) | degree |
| M1 partition rank / analytic rank of the 4-linear form | \(n/6\) | slice rank \(\le n\) |
| M2 contraction criterion (from R001) | \(n/4\) | bivector rank \(\le n\) |
| M3 rigid high-rank decompositions (R004, R028) | \(n/8\) | bivector rank \(\le n\) |
| counting (LB02) | \(\Theta(n^2)\), not explicit | |

## M1. Partition rank and bias

Let \(T_Q(x_1,\dots,x_4)\) be the alternating 4-linear form of \(Q\). For
a product, \(T_{AB}=\sum A(x_i,x_j)B(x_k,x_l)\) over the six ordered
splittings of \(\{1,2,3,4\}\) into two pairs, so the partition rank
satisfies \(\operatorname{PR}(T_Q)\le6\,\sigma(Q)\) (same count as LB03).

**Barrier.** \(\operatorname{PR}(T)\le n\) for every 4-linear form on
\((\mathbb F_2^n)^4\) (expand along the first argument). Hence no lower
bound on \(\sigma\) obtained through \(\operatorname{PR}(T_Q)\), or through
any quantity bounded above by it, exceeds \(n/6\). This includes the bias
(analytic rank): \(\operatorname{AR}\le\operatorname{PR}\)
(Kazhdan–Ziegler; Lovett, "The analytic rank of tensors and its
applications", Discrete Analysis 2019), and directly
\(\operatorname{bias}(T)\ge\Pr[x_1=0]=2^{-n}\).

Only partition ranks restricted to balanced splittings (\(R_{2,2}\) of
LB03) escape this cap, and for those no lower-bound method beyond
flattenings is available here; LB03 shows the flattenings give constants.

## M2. Contraction criterion

For \(\varphi\in\Lambda^2V^*\) let \(Q(\varphi)\in E\) be the contraction
(linear in \(\varphi\); \(Q(x\wedge y)=\iota_y\iota_xQ\)).

**Proposition M2.** If \(\sigma(Q)\le t\), then every subspace
\(\Phi\subseteq\Lambda^2V^*\) with \(\dim\Phi\ge2t+1\) contains a nonzero
\(\varphi\) with \(\operatorname{rank}Q(\varphi)\le2t\operatorname{rank}\varphi\).

*Proof.* Let \(Q=\sum_{j\le t}F_jG_j\). By the double contraction formula
(R001), for decomposable \(\varphi=x\wedge y\),
\(Q(\varphi)=L(\varphi)+R(x,y)\) with
\(L(\varphi)=\sum_j(\varphi(F_j)G_j+\varphi(G_j)F_j)\), linear in
\(\varphi\in E^*=\Lambda^2V^*\), and \(\operatorname{rank}R(x,y)\le4t\).
A \(\varphi\) of rank \(2m\) is a sum of \(m\) decomposable elements, so
\(\operatorname{rank}(Q(\varphi)+L(\varphi))\le4tm\). The linear map \(L\)
has image in the span of the \(F_j,G_j\), of dimension at most \(2t\), so
it has a nonzero kernel element in \(\Phi\). \(\square\)

**Barrier.** The criterion refutes \(\sigma(Q)\le t\) only if some
\(\varphi\) has \(\operatorname{rank}Q(\varphi)>2t\operatorname{rank}\varphi\ge4t\);
as \(\operatorname{rank}Q(\varphi)\le n\), only for \(t<n/4\).

## M3. Rigid decompositions

R004: if \(Q=\sum_{i\le s}P_iR_i\) and every nonzero combination of the
\(P_i,R_i\) has rank \(>8s\), then every lift of rank \(\le2s\) is this
one; with independence, \(\sigma(Q)=s\). **Barrier:** needs \(8s<n\). The
relative constructions built on it (R006, R007, R028, R029, HARD02) certify
budgets \(t\) with \(n\ge ct\) or much larger (\(n=\Theta(t^{3/2})\) in
R007, \(n=\Theta(t^2)\) in HARD02), so they are sublinear in \(n\).

## What is not capped

\(\sigma(Q)=\tfrac12\min\{\operatorname{rank}(T_0+K):K\in\ker\mu\}\) for any
lift \(T_0\): a minimum-rank problem for alternating matrices of size
\(\binom n2\) over an affine space. Ranks there go up to \(\binom n2\), so
this formulation has no built-in linear cap, and the counting bound LB02
lives here. A superlinear explicit bound means showing that an explicit
\(T_0\) stays of rank \(\omega(n)\) on the whole coset \(T_0+\ker\mu\).
That is a rigidity-type statement (rank of an explicit matrix remains
high after adding any element of a fixed large linear space). By LB01 it
would give a superlinear lower bound on the multiplicative complexity of
an explicit polynomial of degree four; as far as this session knows no
such bound is known for explicit polynomials of constant degree.

## Consequence for the program

A candidate family is not the bottleneck; a method is. Any proposed
technique should first be tested against the caps above: if its
certificate is a statement about ranks of elements of \(\Lambda^2V\) or
about slice-type ranks of \(T_Q\), it cannot pass \(n/4\).

## Addendum (round 331): residual divided powers

The owner's LB05/LB06 (EXPLICIT_LOWER_BOUNDS_PHASE_B.md; LB05 is the
historical Theorem M) use divided powers of the cubic \(T\) in
\(Q=Q_0+zT\). Cap: \(\lfloor(n-1)/3\rfloor\) (degree \(3j\le n-1\)).
Attained: \(\sigma(z\sum_{i\le m}a_ib_ic_i)=m=(n-1)/3\). So the table
above gets a row "M0' residual divided powers: at most \((n-1)/3\)", and
the best explicit constant in the archive is \(1/3\).
