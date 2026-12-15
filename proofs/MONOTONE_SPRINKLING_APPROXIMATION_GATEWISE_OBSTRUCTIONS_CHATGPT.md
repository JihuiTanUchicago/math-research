# Sprinkling approximation: fixed-coordinate strengthening and gatewise signed-error obstructions

Author session: ChatGPT, round 25, 2026-12-06.
Requested by Todd: approximate every size-s monotone circuit by poly(s) linear-size narrow probes of width polyloglog(n), combined by a monotone outer function with positive certificate complexity polylog(n), preserving its P-minus-N increment to within polyloglog(n)/n; work gate by gate and do not separately approximate the two endpoint distributions. Provide concrete failed gate structures if the induction fails.

Status: the requested unrestricted scalar approximation lemma is OPEN, and is NOT refuted in this note. Two natural gatewise invariants are rigorously refuted, including on the actual round-22/23 distribution. A fixed-added-coordinate strengthening of the round-24 sprinkling theorem and an exact signed contextual hybrid identity are proved. No stronger unrestricted NOT-budget lower bound. Main registry 07bb209fa52620705fcc529ce712b492e16dba8c; round-24 source 59b63e972cc12612043445cf9ccab03ebfda720b, now updated at user request to ae448b72228e3e8d2af276d87b665848d4efcee8 (commit fe530dc153e6c110fb0c5e9e4c03d286d9a249df) with explicit simultaneous strict upper-guard saturation for every positive-certificate index. Reuse the round-24 theorem rather than reprove its general unconditional version.

## 1. Precise scalar target and quantifiers

Let r=Theta(n) denote the number of free data coordinates, with all seed/description/padding bits fixed as in rounds 22-24. For any monotone h put
  d(h)=E[h(Y)-h(X)].
Here expectations are under the SUCCESS-CONDITIONED law, unless subscript 0 is used for the unconditioned law. Since Y=X+e is comparable, d(h) is a probability of a test-critical edge. Let A(J,w,C,beta) consist of monotone compositions of at most J fixed probe strips, each on a set B_j of size >=beta r for a fixed beta>0, width <=w, and an outer monotone function with maximum positive certificate size <=C. The primitive may depend on all data bits in its strip, as in round 24. If a more restrictive approximation scheme requires efficient primitives, all upper bounds and impossibility statements below for A remain valid.

The requested lemma asks, for every fixed c and every size-s<=n^c monotone circuit g, for a member gtilde of A with J<=poly(s), w<=polyloglog(n), C<=polylog(n), and
  d(g)<=d(gtilde)+polyloglog(n)/n.
To imply milestone B the exponent of polyloglog(n) must be fixed independent of c (constants may depend on c); the lower bound beta on probe density must be fixed independent of n. Round 24 implies d(gtilde)=polyloglog(n)/n for these parameters. Therefore the scalar lemma as stated is already equivalent to the B-scale full-class discrepancy conjecture for THIS witness, with the corresponding uniform exponent and eventual quantifiers: the forward implication uses round 24, and the reverse uses the constant-zero outer function (one arbitrary admissible probe, ignored). A constructive local induction would supply new substance, but mere existential scalar comparison is not a weaker intermediate result. In particular, a counterexample to a proposed local induction is not a counterexample to the existential scalar lemma.

## 2. Fixed-added-coordinate sprinkling theorem

Theorem. Under the hypotheses of rounds 22-24 (linear independence of every t>=rho r columns, fixed rho>0, and success probability at least 1-delta with delta=exp(-Omega(r)) uniformly in e,u,p), for EVERY admissible added coordinate i,
  E[h(Y)-h(X) | e=i]
    <= K_{rho,beta} (w+ln(C+1))/r
            + O(J exp(-c_{rho,beta} r))                   (1)
for every h in A(J,w,C,beta). This is uniform in i, and in particular in the nonuniform choices of the fixed probes and their functions. It is valid for arbitrary polynomial J and does not require h to have small size. It also holds for the certificate-sensitive subset of edges of round 24. The stated beta and rho are absolute fixed constants for the Toeplitz candidates. If h is constant its discrepancy is zero.

Proof. Condition on e=i BEFORE conditioning on rank success. The hidden row functional u is uniform on the affine hyperplane u M_i=1; p is still independently uniform on [1/4,1/2]. For every set of at most t-1 other columns, the mask bits are independent fair bits, by independence of these columns together with i. The independent thinning is unchanged. For each fixed probe B_j choose a fixed subset S_j of B_j\{i} of size min(|B_j\{i}|,t-1), which is Omega_{rho,beta}(r). The available inside indicators on S_j, conditional on p,e=i, are independent Bernoulli((1-p)/2) bits. Hoeffding and the union bound over the J probes give a Good event of probability >=1-J exp(-Omega_{rho,beta}(r)), on which |A intersect B_j|>=alpha r for all j, with A=H_u\X and a fixed alpha>0. No size bias of u is needed in this proof; the conditional affine law supplies the independence directly.

Use exactly round 24's sprinkling with q=min(1,K(w+ln(C+1))/(alpha r)). On a Good h-critical pair with a positive certificate I of size <=C, for every j in I the lower guard gives |X intersect B_j|>=a_j-1. If the sprinkled set contributes at least w+1 distinct coordinates from A intersect B_j then its weight in that probe is >=a_j+w>=b_j+1. Every such certificate gate is strictly above its upper guard and true. Chernoff and the union bound over the certificate imply simultaneous saturation with probability >=1/2. When q=1 the bound is trivial after enlarging constants; in the nontrivial regime w+1<alpha r and the saturation argument also rules out infeasible upper-guard endpoints. Monotonicity and G(1_I)=1 imply h(Z)=1. Thus conditional on e=i,
  Pr_0[h(X)=0,h(Y)=1,Good] <= 2 E_0[h(Z)-h(X) | e=i].
For each fixed u with u M_i=1, the sprinkling changes the p-thinning law to p+(1-p)q. Integrating the same monotone acceptance curve over independent uniform p bounds the RHS expectation by 4q before the factor two. This part is valid conditional on e=i because p remains uniform; we do not condition on a particular X or probe transcript in the density integration.

Finally the success event X spans ker(u) has probability >=1-delta uniformly conditional on e=i (round 22's two-hyperplane balance and union bound, also valid for round 23). All increments are nonnegative, so conditioning changes the upper bound by at most (1-delta)^(-1). This proves (1). QED.

Important: this does not apply to h that is allowed to depend on the realized e through a different input representation that is not a single fixed monotone function; the statement is for every fixed h. It does allow choosing a separate fixed h_i to approximate each input gate x_i, and the bound holds uniformly for each such h_i.

## 3. Actual-distribution obstruction to preserving input pivotal events

For the input variable a_i(x)=x_i, on every sampled pair
  Delta a_i := a_i(Y)-a_i(X) = 1[e=i].
This remains exact after success conditioning. Because the unconditioned e is uniform and success holds with probability 1-delta conditional on each e, its conditioned marginal is in [(1-delta)/r, 1/(r(1-delta))] for every i.

Let h_i be ANY approximant in A with the desired parameters, possibly a different probe family and outer function for every i. Define
  ell_i = E[(Delta a_i-Delta h_i)_+]
         = Pr[e=i and Delta h_i=0].
By (1), for J polynomial, w=polyloglog(r), C=polylog(r), uniformly in i,
  Pr[Delta h_i=1 | e=i] <= epsilon_r
with epsilon_r=O((w+ln(C+1))/r)+exp(-Omega(r))=o(1).
Consequently
  ell_i >= (1-delta)(1-epsilon_r)/r.                       (2)
More strongly the missed-pivot events in (2) are pairwise disjoint across different i, hence
  sum_{i=1}^r ell_i
    =Pr[the approximant for the unique added input bit fails to change]
    >= 1-epsilon_r.                                      (3)
All these statements hold even for unbounded-size primitive computations in their strips and unbounded outer size, as long as the width, probe density, number, and certificate conditions hold. The same proof applies if the h_i are randomized independently of the sampled pair and every realization satisfies those parameters, by averaging (1). There is no requirement to exactly preserve the gate's marginal labels.

This rigorously rules out a natural edgewise-loss gate-by-gate method: replace each raw input by an admissible composition, then account only for lost original pivotal events and propagate using a union bound. The loss is already near one across the input layer, not polyloglog(r)/r. Even a single input has irreducible missed-pivot mass Omega(1/r), which rules out allocating o(1/r) positive-only error to each input. The error here is on the endpoint DIFFERENCE, not the sum of the two absolute endpoint errors. The conclusion concerns that proof invariant, not the requested existential scalar inequality: h_i may have many newly created pivots at other e values, and those gains can compensate for lost pivots in d(h_i). The scalar lemma allows exactly such redistribution.

A separate exact-representation obstruction (no distributions needed): for fixed beta>0 and w=o(r), no nonconstant composition of the stated narrow linear-size probes can equal x_i on the entire cube. If it accepts the singleton input {i}, take any positive certificate I at that input. Every probe in I has a_j<=1, and thus b_j<=w. For large r the input [r]\{i} has at least |B_j|-1>w selected coordinates in every such probe, so all certificate outputs are true there. Hence the composition accepts [r]\{i}, contradicting x_i=0. This argument does not need a bound on C or J. It does not assert impossibility of approximating x_i's scalar discrepancy.

## 4. Scalar signed error alone is not compositional

Write d_0 for the unconditioned increment. For two distinct coordinates i,j the actual Toeplitz law satisfies
  d_0(x_i)=d_0(x_j)=1/r.
Conditional on e=i and p, the j-th hidden-mask bit is fair by pairwise column independence, so Pr[X_j=1 | e=i,p]=p/2. Its average over p uniform on [1/4,1/2] is 3/16. By considering separately e=i and e=j (all other e contribute zero),
  d_0(x_i AND x_j)= (2/r)(3/16)=3/(8r),
  d_0(x_i OR x_j) = (2/r)(13/16)=13/(8r).

For AND, let the gate be z AND x_i, initially z=x_i, and replace only the indicated argument z by x_j. The child scalar signed discrepancy is exactly preserved, but the parent discrepancy decreases by 5/(8r).
For OR, let the gate be z OR x_j, initially z=x_i, and replace z by x_j. Again the child scalar signed discrepancy is unchanged, but the parent discrepancy decreases by 5/(8r). These are concrete two-input monotone gates on the actual law. A common success conditioning changes any increment probability by at most O(delta); thus the child discrepancy difference is O(delta) and the parent loss is 5/(8r)+O(delta), still Omega(1/r). In particular no gatewise loss bound that depends only on the scalar child discrepancy difference and vanishes (or is Lipschitz with a polynomial factor) as it goes to zero is valid.

These examples test the proposed *error accounting rule*, not the existence of approximants in A. The child replacements are projections, which need not belong to A. They show why algebraic scalar estimates alone cannot establish AND/OR closure. There is also a counterexample even with child endpoint increments equal pointwise: replacing constant one by constant zero in z AND x_i gives the same zero child increment on every edge, but changes the parent from x_i to zero, of discrepancy 1/r+O(delta). Replacing constant zero by one in z OR x_i gives the analogous loss. A well-designed algorithm would of course preserve constants; the point is that the metric has discarded stable gate states and does not imply correctness under contexts.

To see how scalar cancellation can completely fail on a general comparable-edge law, take X=0 and Y a uniformly random singleton in r variables, and g=OR_{i=1}^r x_i. Replacing all leaves by x_1 preserves each individual scalar discrepancy exactly, while the OR output discrepancy drops from 1 to 1/r. This example is NOT the Toeplitz law and must not be used to claim a counterexample to the current witness. It illustrates why one must exploit actual joint distributions and contexts instead of a distribution-independent subadditivity rule. Equation (3), in contrast, is specific to the current witness and the proposed class.

## 5. Exact contextual signed hybrid identity: a valid replacement accounting rule

Let a,b be monotone gate functions. Let Q(x,z) be any monotone downstream context in its Boolean gate-output argument z and the raw input x. This includes arbitrary fan-out of the replaced gate: substitute the same z for every use of that gate in the suffix circuit. Define monotone cofactors Q_0(x)=Q(x,0), Q_1(x)=Q(x,1), Q_0<=Q_1, and let I(x)=Q_1(x)-Q_0(x) in {0,1}. The context identity is
  Q(x,z)=Q_0(x)+I(x) z.
Note that I is not generally monotone.

For the actual comparable pair put I_X=I(X), I_Y=I(Y) and Delta a=a(Y)-a(X), etc. The loss at the final output after replacing a by b is EXACTLY
  d(Q(x,a(x)))-d(Q(x,b(x)))
   = E[ I_Y (a(Y)-b(Y)) - I_X (a(X)-b(X)) ]                (4)
   = E[ I_Y (Delta a-Delta b)
          +(I_Y-I_X)(a(X)-b(X)) ].
Equivalently, partition into the four context states:
  loss = E[1_{I_X=I_Y=1}(Delta a-Delta b)]
       + E[1_{I_X=0,I_Y=1}(a(Y)-b(Y))]
       + E[1_{I_X=1,I_Y=0}(b(X)-a(X))].                   (5)
The I_X=I_Y=0 contribution is zero. This is an equality for signed differences; it does not demand independent small absolute approximation errors on both endpoints. The first term retains cancellation but only in the downstream context where the gate is relevant. The other two terms arise only when that context changes along the sampled edge; stable values of the gate can matter there even when the gate's own Delta is zero.

Because Q_0 and Q_1 are monotone, on I_X=0,I_Y=1 the cofactor Q_1 must have increased, and on I_X=1,I_Y=0 the cofactor Q_0 must have increased. Therefore
  Pr[I_X!=I_Y] <= d(Q_0)+d(Q_1).
In particular (4)-(5) yield the valid upper bound
  loss <= E[1_{I_X=I_Y=1}(Delta a-Delta b)]
             + d(Q_0)+d(Q_1).                            (6)
The bound can be very loose; dropping the stable-state signs can lose a factor s across s hybrids. The right way to use (5) is to seek cancellation or a joint bound on its switching terms, not to assert that (6) with ordinary per-gate scalar estimates solves the problem.

At individual AND/OR gates there are also exact product rules:
  Delta(a AND c)=c(Y) Delta a + a(X) Delta c,
  Delta(a OR c)=(1-c(Y)) Delta a + (1-a(X)) Delta c.
These show directly why even jointly coupling the two child increments is insufficient unless one accounts for the appropriate stable states of the other children. The three possible monotone pair states are 00,01,11; the AND and OR tables act on the whole states, not solely on the bit Delta distinguishing 01 from the other two.

For a sequence of gate replacements, take Q_v to be the ACTUAL downstream context at the corresponding hybrid. Apply (5) and sum the exact signed losses: the left-hand side telescopes to d(original output)-d(final output), with no fan-out multiplicative loss. Therefore a sufficient gatewise theorem is a total bound polyloglog(r)/r on the sums of the three signed terms in (5), or on upper bounds that preserve their relevant cancellation. It is not sufficient to show each standalone d(a_v)-d(b_v) is small. Conversely the switching terms need not be bounded separately by uniform endpoint error; a global amortization or a controlled transfer of pivotal mass between added coordinates might handle them. No such bound for general polynomial-size monotone circuits or construction of the required final approximant is proved here.

## 6. Common-strip exact homomorphism and why it loses too much

For an interval [a,b] in total Hamming weight, let S_{a,b}(h) be zero below a, h on the interval, and one above b, using the same guards as earlier. For two monotone functions and either AND or OR,
  S_{a,b}(h1 op h2)=S_{a,b}(h1) op S_{a,b}(h2).
This follows pointwise: on the interval both sides use the original functions, and off the interval both arguments become the same constant. Thus fixing a single common interval makes the leaf-to-output AND/OR gate induction exact on that interval, with no local composition errors. All resulting gate functions can be fused into one probe on [r] (arbitrary computation inside the interval); the final outer certificate complexity is at most one. This illustrates a constructive shared-guard approach, not a new complexity lower bound.

However this common-interval method has a quantitative problem: it does not preserve total signed sensitivity. For width w and integer starts a=1-w,...,r, the exact prior strip identity gives
  sum_a S_{a,a+w-1}(h)(x)=|x|+w h(x).
Indeed at weight j, exactly j intervals are strictly below j and exactly w contain j. On every sample |Y|-|X|=1. Consequently
  (1/(r+w)) sum_a d(S_{a,a+w-1}(h))
     = (1+w d(h))/(r+w).
The formal intervals extending below zero or above r can be clipped, with constant or threshold edge cases. This is an identity for the same conditioned law; it is not a bound on the best nonuniform choice of interval. A uniformly random common strip retains only a w/(r+w) multiple of the original discrepancy plus 1/(r+w). If d(h) were large, simply sharing a narrow global guard would fail to prove the required scalar preservation. This is a re-use of the round-3 strip identity and does not itself refute any small-circuit conjecture.

## 7. Next exact proof target, limits, and literature

The unrestricted sprinkling approximation lemma is neither proved nor refuted. What IS ruled out is:
- a gatewise invariant requiring preservation of original input pivotal edges at small total positive-only error;
- a context-blind gatewise induction using only individual scalar signed discrepancies (even pointwise equal child increments without stable-state information are insufficient);
- uniform common-strip selection as a generally lossless signed approximation.

The remaining route must allow redistribution of pivotal mass and control the actual downstream-switch terms in (5), or use a global certificate/sprinkling argument that avoids such per-gate replacements. The identity (5) is the precise algebraic accounting rule to test. The user explicitly requested not to separately approximate both endpoints; (5) respects this goal but shows that in switching contexts some stable-state information is unavoidable for a local induction. A possible sufficient theorem would charge the switching terms to a common density shift only once globally, rather than once per gate; that is not established. The counterexamples do NOT prove that no different gatewise method can work, or that the scalar target itself is false. No stronger unrestricted NOT-budget lower bound, no full Toeplitz counterexample. B remains open; C not initiated.

Literature checked in this round: Cavalar-Kumar-Rossman, Monotone Circuit Lower Bounds from Robust Sunflowers, Algorithmica 2022, https://doi.org/10.1007/s00453-022-01000-3 (the classical gate-by-gate approximation framework, https://pmc.ncbi.nlm.nih.gov/articles/PMC9705498/); Blasiok-Meierhofer CCC 2025, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html (robust clique sunflower approximation). Those approaches typically control specific endpoint-direction errors under their test distributions; they do not supply the requested signed context theorem for this law. Equations (4)-(5) are elementary Boolean cofactor/telescoping identities, not claimed as new algebra. The fixed-e strengthening and its use to prove the simultaneous input-layer missed-pivot obstruction are self-contained corollaries of the existing sprinkling and independence properties. Academic priority not exhaustively checked. No numerical experiment or independent Lean/human verification claimed.

## Auditor revision (2026-12-15, second AI audit, run 250)

Scope: whole file read line by line; Sections 1 to 6 audited step by step with exact tests (audits/scripts/audit_sprinkling_gatewise_obstructions_pass1.py; details in audits/AUDIT_MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md). Not audited: the properties of the round-22/23 matrices, the round-24 theorem beyond its interface (audited separately in run 78), milestone B, Section 7, the literature. No statement of the note was changed.

Verdict: second AI audit: no gap found; (1) is conditional on the matrix hypotheses. No GAP, no ERROR, four MINOR.

1. MINOR, Section 2: the proof uses Pr[success | e=i] >= 1-delta for every i (the uniform form stated in the theorem; round 24 needed only the average). Explicit bound: [8q + J exp(-c r)]/(1-delta), q = K(w+ln(C+1))/(alpha r).
2. MINOR, Section 3: epsilon_r = O((w+ln(C+1))/r) + J exp(-Omega(r)); the factor J is omitted in the text.
3. MINOR, Section 6: clipping an interval to [0,r] does not change S_{a,b}(h) as a function on the cube, so the sum identity over the r+w starts has no edge cases.
4. MINOR, Section 3: the exact-representation obstruction needs beta r > w+1 and also covers a constant-one outer function.
