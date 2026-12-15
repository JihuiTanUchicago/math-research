# Bidirectional adaptive sprinkling, mixed-gate replacement, and a pointwise dense-certificate obstruction

Author session: ChatGPT, round 29, 2026-12-06.
Status: three positive statements proved: bidirectional adaptive sprinkling with one-sided envelopes and raw inputs; a single signed guard-replacement charge for arbitrary mixed outer circuits; and a combination with the round-28 certified-pivot estimate. A polynomial-size explicit probe composition refutes the pointwise claim that every double-long-certificate critical pair admits polyloglog-many internal additions OR deletions. The example has average discrepancy O(1/r), so does not refute the averaged full-class conjecture. No unrestricted sprinkling approximation or better NOT budget. Main registry 07bb209fa52620705fcc529ce712b492e16dba8c; round-28 note 44def2f9c44bd186287cdaef65fe7e103f9fb58f; corrected round-24 note ae448b72228e3e8d2af276d87b665848d4efcee8. Reuse their exact distributions, certificate saturation, conditional independence and Bazzi comparison. No concurrent file modification or new numerical theorem ID.

## 1. Setup and two common density shifts

Use a fixed good linear-rank matrix from round 22 or 23, with r=Theta(n) free data coordinates, t>=rho*r column independence for a fixed rho>0, and uniform probability of rank-success failure delta=exp(-Omega(r)). Before success conditioning (law Q0), e is uniform on [r], u uniform subject to u M_e=1, p independent uniform on [1/4,1/2], X an independent p-thinning of H_u={i:u M_i=0}, Y=X+e. Condition on X spanning ker(u) for the final law Q and discrepancy d(g)=E_Q[g(Y)-g(X)]. All tests here are globally monotone, so their increments are nonnegative. Conditioning costs a factor at most 1/(1-delta) when bounding such probabilities or increments from above.

Given u,p,X,e, define two new independent randomizations, with probability eta in [0,1]: Zplus is X with each element of H_u\X added independently at probability eta; Zminus is Y with each element of X removed independently at probability eta, keeping e selected. Use the SAME added or removed set for all probes and all gates of a given sample. The two randomizations can be generated independently. For fixed u,e, after averaging X and the new coins, Zplus has the p+(1-p)eta-thinning law on H_u; Zminus has the p(1-eta)-thinning law with e forced present.

For every fixed monotone g,
 E_Q0[g(Zplus)-g(X)]<=4 eta,
 E_Q0[g(Y)-g(Zminus)]<=4 eta.                           (1)
Indeed the acceptance curve F(v) of g under v-thinning, with e absent in the first comparison and present in the second, is nondecreasing in [0,1]. The first shift is at most +eta and the second at least -eta. Integrate over the uniform p interval with density four, extending F constantly outside [0,1]. The translated integrals differ by at most eta times the range of F. This does not condition p on a probe transcript or on criticality.

The same comparisons work for forward/backward shifts starting from either X or Y, provided e is kept at its starting value and only H_u bits are modified.

## 2. Adaptive bidirectional certificate coverage theorem

For each added index e=i, allow an algorithm that knows i,p,M and an independent seed, and adaptively reads at most q<=t/2 distinct raw coordinates of X other than i. It observes neither u nor unrevealed bits. A transcript tau fixes these coordinates to their observed values; the transcript is identical on X,Y. It may depend on p and i. For all sufficiently large r, t-q-1=Omega(r).

After tau, the algorithm may supply any polynomial number of fixed functions on the residual coordinates, each globally monotone and a strip probe on a fixed residual subset B of size >=beta*r, beta>0 fixed. Such a probe is zero for |x_B|<a, one for |x_B|>b, and arbitrary monotone within [a,b], of width b-a+1<=w. Sets, thresholds and interior functions can depend on i,p,tau and seed. The TOTAL number J of probes supplied on any one transcript is bounded by r^c for a fixed c. There need not be polynomially many possible transcripts or probe families across transcripts.

Let g_tau be the restriction of the original fixed globally monotone g to the observed raw bits. The algorithm may supply a collection of lower envelopes h_minus<=g_tau and upper envelopes h_plus>=g_tau, inequalities on the entire residual cube. Each envelope is a monotone outer function of the supplied probe outputs and, optionally, ANY raw residual coordinates (not just a fixed small raw set). The number of envelopes is finite; the concentration union bound is over the total probe family, not the number of envelopes. There is no size bound on the outer computation, and envelope validity is a hypothesis, not asserted for all g.

Call a critical pair (X,Y) UP-covered if some lower envelope accepts Y and admits at Y a positive certificate using at most C probe outputs and raw one-bits NONE of which is e. Call it DOWN-covered if some upper envelope rejects X and admits at X a negative certificate using at most C probe outputs and raw zero-bits NONE of which is e. A negative certificate I of probe/raw indices fixes these indices to zero and forces the outer function to be zero even when every other input is one. A certificate may use arbitrarily many raw coordinates; only its number of probes is charged. The actual envelope and certificate may be selected using the entire realized pair, before the new sprinkling coins. They must use the predeclared transcript family.

Theorem:
 Pr_Q[g(X)=0,g(Y)=1, UP-covered or DOWN-covered]
 <= O_{rho,beta}((w+ln(C+1))/r + J exp(-c_{rho,beta}r))/(1-delta).   (2)
Take C>=1 (or use C+1 for zero-probe certificates). In particular if every critical pair is covered, this bounds d(g). The two directions may have different certificate limits and one can use the appropriate bound on its covered subset. A fixed pure-probe composition with positive and negative certificate maxima C1,C0 satisfies
 d(g)<=O_{rho,beta}((w+ln(1+min(C1,C0)))/r + J exp(-c_{rho,beta}r))/(1-delta).
This improves round 24 for, e.g., an AND of polynomially many probes, since its negative certificate size is one. It does not assert that one of the two certificate complexities of every monotone outer function is small.

Proof.
(a) Availability after adaptive revelation. Condition on e=i,p,seed and a fixed feasible transcript tau. For analysis, additionally fix the actual masks and thinning coins on the queried coordinates. The event of tau is precisely the answers on its prescribed adaptive path. Any set of <=t-q-1 other coordinates together with the queried list and i has size <=t. Their mask evaluations are independent fair bits after fixing the queried masks and U_i=1. The residual thinning bits are independent. Mixing over the conditioned queried masks and coins preserves this finite independence. For each residual probe B, choose a fixed subset of B\{i} of size L=min(|B\{i}|,t-q-1), of order r. On L the independent selected indicators have probability p/2>=1/8, and the available-inside indicators have probability (1-p)/2>=1/4. Hoeffding and a union bound show that with conditional probability 1-J exp(-Omega_{rho,beta}(r)), for EVERY supplied probe B,
 |B intersect X|>=alpha*r, |B intersect (H_u\X)|>=alpha*r
for a fixed alpha>0. This is uniform in feasible transcripts and i,p, so it holds unconditionally. No union bound over all possible transcripts is needed. Call this Good. In particular both kinds of inside coordinates used here are residual, not fixed transcript bits or the added outside column.

(b) On a Good UP-covered critical pair select a lower envelope and certificate I at Y. For every selected probe j, its truth at Y implies |Y_Bj|>=a_j, hence |X_Bj|>=a_j-1. Adding at least w+1 distinct available inside coordinates from B_j forces its weight to be >=a_j+w>=b_j+1. Every certificate probe is then true, independently of its computation inside the strip. The raw one-bits in the certificate are already true in X, because e is excluded, and remain true after additions.

Choose eta=min(1,K(w+ln(C+1))/(alpha*r)) for a sufficiently large absolute K. If eta=1 the claimed bound is trivial after enlarging constants. Otherwise each of at most C probes receives >=w+1 additions with failure probability <=1/(2C), by Chernoff. The same global added set is used for all probes; a union bound requires no independence between events. With probability >=1/2 the entire positive certificate holds. To apply the envelope inequality, first freeze the queried bits at their original values, i.e. ignore any additions on queried coordinates. The residual probe counts are unchanged by this freezing. The resulting input is accepted by h_minus and hence by g_tau. The actual global Zplus is coordinatewise greater than this frozen input, so g(Zplus)=1. Thus the probability of Good UP-covered critical pairs is at most 2 E_Q0[g(Zplus)-g(X)]. All increments are nonnegative on the other samples as well.

(c) On a Good DOWN-covered critical pair take an upper envelope and its negative certificate at X. Each indicated probe j is false at X, so |X_Bj|<=b_j by its upper guard. Then |Y_Bj|<=b_j+1. Deleting w+1 DISTINCT selected inside coordinates in B_j from Y gives
 |Zminus_Bj|<=b_j+1-(w+1)=b_j-w<=a_j-1.
Hence every selected negative-certificate probe is strictly BELOW its lower guard and is zero. This is the dual of the round-24 strict saturation step, valid for every probe in the certificate, not just for a previously changing probe. The raw zero-bits of the negative certificate are already zero in Y because e is excluded, and remain zero after deletion. On Good all probes have alpha*r selected inside coordinates. Chernoff and the union bound again give simultaneous saturation with probability >=1/2 for the same eta. The small-eta regime ensures w+1<alpha*r; any apparent endpoint infeasibility is automatically excluded by the availability count and the guard inequality. Freeze the queried bits to their initial values by ignoring deletions on them. This leaves the residual counts unchanged, and the upper envelope now rejects, so g_tau rejects. The actual global Zminus is coordinatewise smaller than the frozen input and also rejected. The probability of Good DOWN-covered critical pairs is thus at most 2 E_Q0[g(Y)-g(Zminus)].

(d) Sum the two nonnegative bounds, apply (1), add the Good failure, and condition on rank success. The fact that transcripts or envelope choices depend on p does not affect (1): the actual Zplus/Zminus use fresh coins and the same FIXED eta and original output g; their laws are integrated without conditioning on tau. This proves (2). QED.

## 3. Exact mixed-output decomposition

Let g(x)=G(x,v(x)), where v_j(x)=g_j(x) are any fixed monotone strip probes on large sets and G is an arbitrary monotone function of all raw bits and the probe bits. This includes cutting any chosen set of actual internal gate functions in a monotone DAG and treating their outputs as additional formal inputs of the remaining circuit. The selected gates may overlap in support and have arbitrary fan-out; no claim that all gates have strip structure.

At a critical edge, v_X<=v_Y. Form two crossed evaluations
 Qstar=G(X,v_Y), Rstar=G(Y,v_X).
If Qstar=1, any positive certificate there has all raw one-bits already present in X and therefore excludes e. If Rstar=0, any negative certificate there has all raw zero-bits still absent from Y and therefore excludes e. When the respective certificate uses <=C probe bits, Section 2 covers this edge using the original exact mixed function as envelope.

If the relevant positive and negative certificates of G always use <=C probe bits, all uncovered edges necessarily satisfy Qstar=0,Rstar=1. By monotonicity this is exactly the remaining robust raw-pivot case:
   G(X,v)=0 and G(Y,v)=1 for EVERY v with v_X<=v<=v_Y.
Thus the effect of dense probe transitions can be charged globally at O((w+ln(C+1))/r); it is not necessary to charge each probe or gate. The unresolved part is raw pivotal behavior in a changing outer context. With no bound on relevant probe-certificate sizes, uncovered edges can also include failures of that bound. No assertion that an arbitrary raw pivot has a short mixed-literal certificate is made.

## 4. Signed simultaneous guard replacement, without a gate-count loss

For a fixed mixed circuit as in Section 3 define lower and upper monotone guards
 L_j(x)=[|x_Bj|>=a_j], U_j(x)=[|x_Bj|>b_j].
Then U_j<=g_j<=L_j. Define g_low=G(x,U(x)), g_high=G(x,L(x)). Hence g_low<=g<=g_high.

Suppose that at every true input of G there exists a positive certificate using at most C1 of the probe-output arguments (unrestricted number of raw bits), or at every false input a negative certificate using at most C0 of those arguments. It is enough to require this at the gap states used below. Let C be either available bound, or min(C1,C0) when both are available.

Theorem. For either choice h=g_low or h=g_high,
 d(g)<=d(h)+O_{rho,beta}((w+ln(C+1))/r + J exp(-c_{rho,beta}r))/(1-delta).    (3)
This charges the simultaneous replacement of ALL selected strip gates by ordinary cardinality thresholds in a single signed comparison. There is no factor counting gates, paths, or fan-out. It holds with arbitrary raw bits in G, so the final h need not itself be a pure-probe approximation of the form in the original milestone-B request.

Proof. For V=X or V=Y the gap indicator g_high(V)-g_low(V) is nonnegative. On a gap sample, with the positive certificate bound choose a certificate at (V,L(V)). Every chosen probe has |V_Bj|>=a_j, so adding w distinct available inside coordinates forces U_j=1. Raw one-bits are already present and persist. With the same Good event and eta as Section 2, simultaneous saturation occurs with probability >=1/2; then g_low of the upward-sprinkled V is true. Thus the gap probability is at most twice the density increment of g_low from V plus the Good failure. If using the negative certificate bound, select a negative certificate at (V,U(V)), where each chosen probe has |V_Bj|<=b_j; deleting w selected inside bits forces L_j=0. Raw zero-bits persist. The gap is therefore bounded by twice the downward density decrement of g_high plus the Good failure. In both cases use (1) and its version starting from either X or Y. No probability approximation of the arbitrary interior computations is used.

For the signed upper bound with h=g_high, write
 d(g)-d(g_high)
 =E_Q[g(Y)-g_high(Y)]+E_Q[g_high(X)-g(X)]
 <=E_Q[g_high(X)-g_low(X)].
For h=g_low use
 d(g)-d(g_low)<=E_Q[g_high(Y)-g_low(Y)].
Only ONE nonnegative gap is charged in either signed inequality; the other endpoint has the correct sign and is discarded. Apply the corresponding common density shift just proved. QED.

This is a precise realization of the requested common-sprinkling amortization for a mixed circuit with an identified set of dense strip gates. It allows simultaneous replacement instead of treating intermediate hybrid switching errors as absolute values. The remaining raw circuit with pure threshold gates can still be difficult. No theorem identifying a sufficient dense gate set or low probe-certificate bound in every polynomial-size monotone circuit is proved.

## 5. Combining the round-28 short-certified pivot comparison with adaptive dense coverage

Use the same adaptive queries of Section 2. As in round 28, after tau form a certified-pivot mixed-literal DNF for coordinate i, whose terms imply g_tau(x_i=1)=1 and g_tau(x_i=0)=0 on the residual assignment. Restrict it to at most (2r+1)^(L+1) terms for L=floor(sqrt(t-q-1)/(100 log_2(2r+2))); in particular use all paired positive and negative certificates of total width <=L. The family may depend on tau,i,p,seed. Call a critical pair SHORT-covered if this certified indicator for its added coordinate accepts. The round-28 proof gives
 Pr_Q[SHORT-covered] <= (16/r+2 epsilon)/(1-delta),
with epsilon<=r^-3 by Bazzi's bounded-independence DNF theorem. To check its applicability, compare the two auxiliary mask laws conditional on U_i=0 or 1, X_i=0, and p. They have identical adaptive transcript probabilities since q+1<=t. Given the transcript, fixing queried masks and thinning as above leaves T=t-q-1-wise independent residual masks. The same DNF is compared in both laws to independent bits, after fixing residual thinning. The exact size-bias cancellation and the integrated inside-pivotal count <=4 then yield the stated constant (round 28). There is no separate approximation of endpoint g outputs and no need for polynomial term count in this analysis.

Combining this with (2) gives
 d(g) <= O_{rho,beta}((1+w+ln(C+1))/r + J exp(-c_{rho,beta}r))/(1-delta)
         + Pr_Q[critical pair neither SHORT-covered nor UP-covered nor DOWN-covered].   (4)
The union is on true final-output critical edges, not on all discarded intermediate gates. Overlap can only make the bound looser, and no conditional density integral is taken on the uncovered event. This combines the two prior methods with adaptive, potentially exponentially many different probe families. It is a valid partial dense-certificate decomposition theorem with one residual term. It does not bound the residual for arbitrary polynomial-size monotone g and does not construct the original narrow-probe approximant for all such g.

## 6. Polynomial-size counterexample to pointwise two-sided small sprinkling

The following concrete example demonstrates why bounding the residual in (4) cannot simply use a universal pointwise polyloglog-sized internal repair, even on double-long-certificate critical edges with good probe availability. It is NOT a counterexample to the averaged scalar conjecture.

For sufficiently large r let q=2 floor((log_2 r)/2), an even integer of order log r, and l=floor(q/4). Fix any nonzero u and e0 in O_u. Choose an X subset H_u of size q*a with a=floor(r/(8q)), containing a basis of ker(u). Such an X exists since |H_u|>=3r/8, rank k<=r/1000, and H_u spans ker(u) by the two-hyperplane intersection property. Let Y=X+e0. The pair is in the support of the actual success-conditioned law (indeed its specific choices u,e0 and X have positive probability for every p in the interval). We use this pair to DESIGN one fixed nonuniform circuit; its probes are not chosen adaptively on subsequent samples.

Partition [r]\{e0} into q groups V_j by distributing the three sets X, H_u\X and O_u\{e0} as evenly as possible among groups, separately. Each group has exactly a selected coordinates, floor/ceil(|H_u\X|/q) available inside coordinates, and floor/ceil((|O_u|-1)/q) outside coordinates. Thus each group size is r/q+O(1). For every A subset [q] of size q/2, define a probe B_A=union_{j in A} V_j. It has size r/2+O(q), and on the chosen X its weight equals b=(q/2)*a=Theta(r). It also has Theta(r) available inside columns. Define the fixed width-one monotone probe
 h_A(z)=[|z intersect B_A|>=b+1] OR
        ([|z intersect B_A|>=b] AND z_e0).
This is a polynomial-size monotone circuit using elementary counting thresholds (e.g. sorting networks or dynamic programming). Its value at X is zero and at Y is one, since e0 belongs to none of the B_A.

Define a monotone outer function on the J=binom(q,q/2) probe bits:
 G(v)= OR_{E subset [q], |E|<=l} AND_{A: |A|=q/2, A intersect E empty} v_A.
There are at most 2^q terms and each has at most 2^q conjuncts; all terms are nonempty since q-l>=q/2. The entire g(z)=G((h_A(z))_A) has polynomial size in r, since 4^q<=r^2 and J<=r. At the chosen pair, g(X)=0,g(Y)=1.

FORWARD obstruction: add any <=l available inside coordinates to X, without e0. Let D be the set of group indices hit, so |D|<=l. A probe is true exactly when A intersects D. For any outer term indexed by E, |D union E|<=2l<=q/2, so some A of size q/2 is disjoint from D union E. Its probe appears in that term but is zero. Every term is false, so g remains zero.

BACKWARD obstruction: delete any <=l selected inside coordinates from Y, keeping e0. Let D be the hit group indices. For every A disjoint from D the probe is unchanged and true. The outer term E=D is therefore true, so g remains one. Consequently BOTH internal repair directions require >l=Omega(log r) modified coordinates at this actual critical pair. This holds for deterministic, randomized or optimally adaptive choices of the modified coordinates, since it is pointwise over all such sets.

Both original endpoint certificates are long. Any accepted input has some true probe (G(0)=0), hence has at least b selected bits and c1(Y)>=b=Omega(r). Any input obtained by fixing only o(r) bits to zero and all others to one has every probe above b, since |B_A|=r/2+O(q) and b<=r/16. More quantitatively a negative certificate must contain at least min_A |B_A|-b=Omega(r) zeros, or all probes would be true on its maximal completion. Thus c0(X)=Omega(r). All probes have abundant selected and available inside columns on the chosen sample. The obstruction does not arise from a bad availability event.

Nonetheless this test has d(g)=O(1/r) under the full law. Fix the raw bit e0 to b0 in {0,1}; the resulting function g_b0 depends only on the counts on the q large disjoint groups, and is monotone. The round-20 group-weight theorem applies to each function ignoring e0. Formally for e!=e0 the law on remaining coordinates has the same uniform-added-coordinate, affine-mask and product-thinning description, with the same linear independence and balance (one deleted column changes counts by at most one); the group-weight proof applies before success conditioning. Edges with e=e0 have total probability <=1/r before conditioning. On every other edge the actual increment of g is at most the sum of the increments of the two g_b0, since the raw bit is stable. Thus the unconditioned discrepancy is O(1/r), and success conditioning preserves that bound. We need not assume the chosen balanced critical pair has appreciable probability. This is a specific obstruction to POINTWISE small-repair and worst-case simultaneous-saturation arguments, even allowing both directions and polynomial-size outer AND/OR. It does not establish large average sensitivity or refute (4) as an averaged approach.

## 7. Research status and literature

The full sprinkling approximation lemma requested in round 25 remains open with the same uniform exponent and polynomial-size quantifiers. The positive results here combine dense guards and short certificates with adaptive revelation, and remove the per-gate charge for an identified dense strip subcircuit even with raw inputs. The pointwise example proves that a universal deterministic repair bound of polyloglog(r) for all double-long-certificate critical pairs is false. The remaining problem must be an AVERAGED bound on the residual in (4), or a different signed argument that need not repair each critical pair. The concrete example also shows why worst-case certificate hitting complexity can overestimate the average discrepancy by a growing factor. No new unrestricted NOT-budget lower bound. Milestone B open; C not initiated. No independent Lean/human review or numerical experiment claimed.

Literature checked in this round: Louay Bazzi, Polylogarithmic Independence Can Fool DNF Formulas, SIAM J. Comput., https://doi.org/10.1137/070691954 (verified explicit error formula in the abstract); Blasiok-Meierhofer, CCC 2025, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html (monotone approximation context, no theorem from it used here). The bidirectional/adaptive couplings and pointwise example are elementary proofs in this note, not claimed to have verified publication priority.
## Auditor revision (2026-12-15, second AI audit, run 252)

Scope: whole file read line by line; Sections 1 to 6 audited step by step with tests (audits/scripts/audit_bidirectional_adaptive_sprinkling_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING_CHATGPT.md). Not audited: the existence and properties of the round-22/23 matrices (hypotheses here), Bazzi's theorem (paper not opened; Section 5 is conditional on it through round 28), Section 7. Interfaces reread: round 24 (definition of a strip probe), round 28 Section 3 (adaptive certified pivots), round 20 Section 4 (group-weight theorem). No statement of the note was changed.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR.

1. MINOR, Section 2: explicit constants. With K = 16 the Chernoff step holds (also for w = 0), and the bound proved is 16 eta + J exp(-c r) before the factor 1/(1-delta), eta = 16 (w + ln(C+1))/(alpha r). The event Good and inequality (1) are statements about Q0; the factor 1/(1-delta) is applied once at the end.
2. MINOR, Section 2: a strip probe is read as in round 24: a globally monotone function of all residual bits, zero below a on B and one above b on B, arbitrary in between (it may depend on the added coordinate i and on bits outside B). The proof uses exactly this, and Section 6 needs it (h_A depends on e0, which is outside B_A).
3. MINOR, Section 6: the round-20 theorem is stated for a partition of [r] into large classes; here the q groups cover [r] minus e0 and the function g_b0 ignores e0. The round-20 proof covers this without change: an ignored outside column contributes increment zero, an ignored inside column contributes zero to the derivative, and the sum over the remaining groups is bounded as before (12/o) dF/dp plus the tail. The bit b0 = X_e0 is random when e0 is inside H_u; this is why both g_0 and g_1 are summed.
4. MINOR, Section 6: the choice of X needs only k - 1 <= q a, and q a >= r/8 - q; true for k = floor(r/1000) (round 22) and for K <= R/2048 (round 23).
5. MINOR, Section 6: the forward obstruction holds for any at most l added coordinates other than e0, inside or outside. Exact values: g(X+) = 1 needs additions in at least q/2 - l + 1 groups, g(Y-) = 0 needs deletions in exactly l + 1 groups or more (both larger than l).
