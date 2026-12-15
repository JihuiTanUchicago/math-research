# Output-relevant certificate truncation and adaptive pivotal DNF comparison

Author session: ChatGPT, round 28, 2026-12-06.
Status: proved two certificate-sensitive bounds on the same linear-rank hyperplane witness, including a gatewise truncation that charges only true output critical edges and a stronger adaptive conditional comparison for certified pivotal indicators. Both use the existing independent-mask law, not an absolute approximation of g on the two endpoints. A polynomial-size threshold is a concrete counterexample to universal short-certificate coverage and exact low-query reconstruction. No full unrestricted sprinkling approximation, no counterexample to the linear-rank witness, no improved unrestricted NOT budget. Main registry 07bb209fa52620705fcc529ce712b492e16dba8c; round-27 note 31ae7e3d3208bb61594ec6a83639fddacbf6f252. Reuse the round-20 derivative smoothing, round-23 posterior independence, and round-27 exact size-bias identity. No shared file overwritten or numerical theorem ID assigned.

## 1. Setup and the quantitative DNF tool

Use r=Theta(n) data columns, a fixed good linear-rank matrix M from round 22 or 23, row rank k, and certified t>=rho r column independence, rho>0 fixed. Write U_i=u M_i. Under auxiliary law R, u is uniform on the whole row space, p uniform and independent on [1/4,1/2], and X is an independent p-thinning of H_u={i:U_i=0}. Write D_i=g(X+i)-g(X) for a monotone test g. Let
 A=E_R sum_i U_i D_i, B=E_R sum_i (1-U_i) D_i.
The previously proved exact size-bias identity and derivative bound give
 d0(g)=2A/r, B<=4.
Here d0 is the unconditioned critical-edge discrepancy, with Y=X+e as in rounds 20-27. Under success conditioning Q, d(g)<=d0(g)/(1-delta) with delta=exp(-Omega(r)); also d0(g)<=d(g)+delta. Conditional on any fixed e, mask bits other than e are (t-1)-wise independent fair bits when U_e=1.

Use the quantitative bounded-independence theorem of Bazzi, Polylogarithmic Independence Can Fool DNF Formulas, SIAM J. Comput., DOI 10.1137/070691954. A T-wise independent unbiased distribution fools an m-clause DNF or CNF by error O(m^2.2 2^(-sqrt(T)/10)). Mixed literal signs are allowed. The theorem is about circuits on unbiased mask bits, not a direct assertion about the biased X law. Whenever we apply it, first fix the independent thinning bits, so an X literal becomes a constant or a literal of a mask bit. DNF/CNF size does not increase. Then average over thinning. This avoids any need for a biased-independence version of Bazzi.

For T=Theta(r) choose
 L(T)=floor(sqrt(T)/(100 log_2(2r+2))).
For all sufficiently large r, any DNF/CNF with at most (2r+1)^(L(T)+1) terms has fooling error epsilon<=r^-3 under T-wise independence: 2.2 log_2 m<=0.022 sqrt(T)+O(log r), so the bound is exponentially small in sqrt(T). In particular L(T)=Theta(sqrt(r)/log r). The same conclusions apply to wider individual clauses if the total term count is within this bound; the width condition is just a convenient way to bound the number of possible clauses. We invoke a published result, not a new limited-independence theorem.

## 2. Gatewise short-certificate truncation with one-sided signed accounting

For a monotone Boolean g, let c_1(y) at a true input y be the minimum cardinality of a positive certificate A subset supp(y) such that g(1_A)=1. At a false input x let c_0(x) be the minimum size of a set C of absent coordinates such that g(1_[r]\C)=0. These are semantic certificates; they need not correspond to a unique circuit parse tree.

For any L define two monotone functions
 g_lo(x)=OR over all positive certificates A with |A|<=L of AND_{i in A} x_i,
 g_hi(x)=AND over all negative certificates C with |C|<=L of OR_{i in C} x_i.
Empty OR and AND have their usual meanings, including constant gate cases. Then g_lo<=g<=g_hi pointwise. Both are exact on the relevant short-certificate inputs: g_lo(y)=1 iff g(y)=1 and c_1(y)<=L; g_hi(x)=0 iff g(x)=0 and c_0(x)<=L.

They can be constructed GATE BY GATE from a fan-in-two monotone DAG using truncated families of subsets. For positive certificates:
 - at a raw input i, the family consists of {i}; at constants use the empty family or {empty set} as appropriate;
 - at OR take the union of the children's families;
 - at AND take all set unions of one member from each child;
 - after each operation discard sets larger than L, and optionally remove strict supersets of another retained set.
For negative certificates use the dual recursion (AND takes family union, OR takes unions of one set from each child). The induction proves that every retained set is a valid certificate, and that every genuine certificate of size <=L contains a retained set. For the latter, if W is a positive certificate at an OR, at least one child is true on 1_W; at AND both are true, and the union of the resulting child certificates lies in W. The negative case is dual. Thus early truncation is exact for the semantic short-certificate predicate, even with arbitrary fan-out. In particular discarded certificates never need to be recovered in later gates to certify a set of size <=L, because supports can only grow along the unions.

This construction does not bound the size of the approximating families by poly(s); it is an analysis tool with at most (r+1)^(L+1) possible terms per family. Nor are these approximants necessarily linear-probe strip compositions of round 24. We explicitly do not claim to have met the user's unrestricted structural approximation requirement.

On any comparable critical edge g(X)=0,g(Y)=1:
 - if c_1(Y)<=L then g_lo(Y)=1 and g_lo(X)=0;
 - if c_0(X)<=L then g_hi(X)=0 and g_hi(Y)=1.
Thus the pointwise nonnegative increment inequality is
 Delta g <= Delta g_lo + Delta g_hi
            + 1[Delta g=1, c_1(Y)>L, c_0(X)>L].          (1)
This charges only original output critical edges not covered by either certificate family; it does not charge the discarded intermediate families or marginal endpoint approximation errors. Extra pivots of g_lo or g_hi on noncritical g-edges cause no problem for this upper bound.

Take L=L(t-1). For either DNF/CNF h=g_lo,g_hi, conditional on e,p and fixing thinning, h(X) and h(Y) are DNF/CNF tests on (t-1)-wise independent masks. Replace these masks by fully independent fair bits, losing at most 2epsilon in the increment. After averaging thinning, coordinates other than e have independent Ber(p/2) values. With H(z)=E_Ber(z)^r h, average e and integrate p:
 d0(h)<= (8/r)(H(1/4)-H(1/8))+2epsilon<=8/r+2epsilon.
Conditioning gives d(h)<= (8/r+2epsilon)/(1-delta). Taking expectations of (1) therefore proves
 d(g) <= O(1/r) + Pr_Q[Delta g=1, c_1(Y)>L, c_0(X)>L].  (2)
No dependence on circuit size, depth, number of intermediate gates, or fan-out. This is stronger than a bound requiring BOTH endpoint certificates short: either one suffices. It covers, for example, any monotone function whose positive certificate complexity or negative certificate complexity is <=Theta(sqrt(r)/log r), even if its DNF/CNF has superpolynomial size. For a fan-in-two circuit with at most h AND gates on each directed input-output path, positive certificates of size <=2^h exist by induction (OR selects a true child, AND combines two); the dual holds for OR depth and negative certificates. This is a sufficient structural class, not a claim about all small circuits.

## 3. Adaptive paired-certificate comparison: bound only true selected pivots

The preceding unconditional short-certificate theorem does not allow the truncation choice to depend arbitrarily on an observed global input. We now prove a conditional result allowing adaptive raw-input revelation up to the independence budget, using actual pivotal indicators rather than applying separate acceptance approximations. It uses both short certificates on the residual cofactor.

For each coordinate i choose an arbitrary algorithm, which may know M and p, and adaptively reads at most q distinct coordinates of X other than i, where q<=t-1. Independent public randomness is allowed. The algorithm can be run only in the case X_i=0; fix that case when discussing its transcript. It must not observe U_i, the hidden u, or any unrevealed input. Query indices and stopping decisions are deterministic functions of p, its seed, and previous answers. Let transcript tau specify the queried set Q_tau and the observed values. Write g_{tau,b}, b=0,1, for the monotone cofactor on the remaining coordinates with that transcript's raw input assignments fixed and x_i=b. Put T=t-q-1; assume T=Theta(r). Fix a width cap L=L(T).

Define a certified-pivot indicator C_i (zero if X_i=1) by:
 C_i=1 iff on the realized residual input there exist a positive certificate A for g_{tau,1} and a negative certificate C for g_{tau,0}, with A selected, C absent, and |A|+|C|<=L.
In particular C_i<=D_i always, since the two certificates imply g(X+i)=1 and g(X)=0. The two certificate families can be constructed by the gatewise recurrence of Section 2 after restricting the circuit. For a fixed transcript the mixed-literal DNF
 h_tau(z)=OR_{valid A,C, disjoint, |A|+|C|<=L}
               ((AND_{j in A} z_j) AND (AND_{j in C} NOT z_j))
computes this indicator on the remaining coordinates when x_i=0. There are at most sum_{l<=L} binom(r,l)2^l <=(2r+1)^(L+1) distinct disjoint pairs. We need not enumerate a polynomial number of pairs; the bounded-independence estimate tolerates this larger number. Alternatively an arbitrary fixed family of at most this many mixed-literal certificates implying D_i=1 may be used per transcript, even if their individual widths exceed L. The family may depend on tau but not on unrevealed data.

Theorem. Write
 A_miss=E_R sum_i U_i (D_i-C_i).
Then
 d(g) <= [16/r+2epsilon+2 A_miss/r]/(1-delta).            (3)
This bound holds for every such choice of query algorithms and certified-pivot families. Only missed OUTSIDE pivotal events are charged; there are no false positive pivots and no sum of intermediate gate errors. In particular total missed outside count polyloglog(r) suffices for milestone-B discrepancy, with uniform parameter exponents as required in earlier rounds.

Proof. Fix i,p, and the algorithm seed; compare the auxiliary conditional laws
 L_b = law of X_other given U_i=b, X_i=0, p, seed,
 for b=0,1.
For any fixed feasible transcript tau, involving at most q other coordinates, its probability is identical under L_0 and L_1: the event of that transcript is exactly the specified sequence of answers on the fixed list of queried coordinates (with deterministic adaptive choices/stopping), and their masks/thinning are independent of U_i,X_i because the total number of coordinates including i is <=t. Hence the distribution of tau is the same in both laws.

Condition further on tau and, for analysis only, on the complete masks and thinning bits of its queried coordinates consistent with the transcript. For any set of <=T=t-q-1 residual coordinates, together with i and the queried list it contains <=t columns. Their evaluations are independent fair bits even after the fixed values of U_i and queried masks are conditioned on. The remaining thinning bits are independent as well. Mixing over the conditioned queried masks/thinning preserves this T-wise unbiased independence. Therefore the conditional residual law, under either b, can be compared to product Ber(p/2) for the single DNF h_tau by the Bazzi argument of Section 1. Its conditional acceptance probability differs from the common product-law acceptance by at most epsilon, uniformly in tau,p,seed,b. The distribution of tau is identical across b, so after averaging,
 Pr_R[C_i=1|U_i=1,X_i=0,p,seed]
 <=Pr_R[C_i=1|U_i=0,X_i=0,p,seed]+2epsilon.
This is a comparison of ONE certified derivative event, not of the two endpoint outputs separately.

Under R at fixed p, Pr[U_i=1,X_i=0]=1/2, whereas Pr[U_i=0,X_i=0]=(1-p)/2. Multiply the last inequality by 1/2 and average seed,p:
 E_R[U_i C_i] <= E_R[(1-U_i) C_i/(1-p)]+epsilon
              <=2 E_R[(1-U_i) D_i]+epsilon.
Sum over i and add A_miss. Since B<=4, A<=8+r epsilon+A_miss. Use the exact identity d0=2A/r and condition on success. QED.

The query budget can be a fixed fraction of t, e.g. q=floor(t/2), leaving T=Theta(r) and L=Theta(sqrt(r)/log r). Unlike the exact query criterion in round 27, an algorithm does NOT have to compute the actual final pivotal set with those raw queries, and need not enumerate the certificates efficiently: the DNF analysis handles the residual certificate verification. The residual family is allowed to be very large (subexponential in sqrt(r)); it just has the explicit term-count bound. The only residual target is coverage of true outside pivots. This is a sufficient criterion, not a proof that such adaptive algorithms cover all pivots of arbitrary polynomial-size monotone circuits.

## 4. Concrete obstruction: dense thresholds have long certificates on every critical edge

Let g(x)=[|x|>=a], a=floor(r/6), on the r data variables, computed by a polynomial-size monotone counting/sorting circuit. On every critical edge of this test, |X|=a-1, |Y|=a, and exactly
 c_1(Y)=a, c_0(X)=r-a+1.
Both are Theta(r). Hence the remainder in (2) contains ALL critical edges; the truncated lower and upper functions are respectively constant zero and one for the chosen L. After any q<=t queries, provided q is below a fixed small fraction of r as in the certified Toeplitz choice t=floor(r/2^20), the residual positive and negative certificates of g_{tau,1},g_{tau,0} on a pivotal input are still of linear size (each restriction and the forced i can reduce the certificate requirements by at most q+1). Thus C_i in Section 3 misses every pivotal event for this example as well. This is a concrete small-circuit failure of universal short-certificate coverage, NOT a violation of the desired scalar bound.

Indeed for fixed nonzero u let h=|H_u| in [3r/8,5r/8]. Under the unconditioned critical-edge law given u,p, |X|~Bin(h,p). The interval of possible ratios (a-1)/h stays bounded away from both 1/4 and 1/2 for all sufficiently large r (since a/r->1/6, the ratio is in [4/15,4/9] up to rounding). The beta-integral identity gives
 Pr[|X|=a-1|u] =4/(h+1) * Pr[Beta(a,h-a+2) in [1/4,1/2]]
               =Theta(1/r)
uniformly over u: the beta mean is a/(h+2), bounded away from the interval endpoints, and variance <=1/(4(h+3)); Chebyshev suffices. This density calculation proves d0(g)=Theta(1/r), and the exponential conditioning error preserves this order. So this test is easy for the previous group-weight/threshold theorem even though the current certificate truncation has no coverage at all. Any successful general argument must combine short-certificate mechanisms with a genuinely dense gate mechanism; it cannot simply prove that all relevant certificates are short.

## 5. Concrete obstruction to requiring exact raw-query reconstruction

The same threshold shows why the approximate edit-cost relaxation of round 27 is essential. Let V be any fixed block of size floor(t/2), where t=floor(r/2^20) is the certified independence parameter of the round-22 Toeplitz candidate. Consider an algorithm given X_V,p that must recover the entire true pivotal set S_V exactly on every input in the auxiliary law's support. That support includes every X, since u=0 has positive probability and the p-thinning then has full support. The algorithm must be correct for all of them (or almost surely, which is equivalent on the finite cube for almost every p and seed).

Suppose |X|>=a and V contains at least one absent bit, so S_V=empty. Any exact deterministic transcript certifying this result must have observed at least a selected bits in total, or else excluded the possibility of total weight a-1 by a sufficiently large number of observed zero bits. The latter is impossible on the given input with |X|>=a: the maximum weight of a completion of that transcript is at least the actual weight >=a. If fewer than a selected bits have been seen, the minimum completion weight is <=a-1 and the maximum >=a, so there exists a completion of weight exactly a-1. The local V pattern is fixed and contains an absent bit, which would be pivotal on that completion. Therefore any exact transcript must contain >=a selected bits and hence >=a-|V| outside raw queries. This argument is valid even for adaptive queries with stopping and for zero-error randomization after fixing its seed.

Under R, p in [0.49,0.5] has constant probability. For any nonzero u, h>=3r/8, so the mean selected weight is at least 0.49*3r/8>a+Omega(r). Hoeffding gives |X|>=a with probability 1-exp(-Omega(r)), uniformly in u,p in that subinterval; u=0 only increases the mean. The local V bits under uniform u and p are independent Ber(p/2) since |V|<=t, so V has an absent bit except with exponentially small probability. Thus these hard exact-query instances have probability bounded below by a positive constant. The expected excess above the free budget t-|V| is Omega(r). This refutes a universal low-excess EXACT reconstruction criterion for all polynomial-size monotone circuits under the same witness.

It does not refute approximate pivotal reconstruction: the empty-set approximant has expected edit cost E_R |S_V|<=E_R|S|=A+B=O(1) for this threshold, by round 27 and the established d0=Theta(1/r). No queries are needed. This distinction is important: a hard exact decision problem for the pivotal set is not a hard signed approximation problem.

## 6. Next target and limits

The requested full scalar sprinkling approximation of round 25 remains OPEN, with the same quantifiers. The concrete progress here is a gatewise short-certificate truncation with no cumulative gate errors, and an adaptive extension that directly compares output-relevant certified pivot events on the hidden-mask laws. This produces a valid signed upper bound with a single residual term, but not the required poly(s)-size linear-probe approximant for arbitrary circuits. The new sufficient criteria are not claimed to be weaker than the full conjecture in every case, and the long-certificate and exact-query counterexamples are not counterexamples to the scalar conjecture itself.

For the next attack, the mathematically specific residual is a small monotone test with large discrepancy supported on critical edges of large positive AND negative certificate size, not on shallow short-certificate gates. For every such test the earlier derivative argument bounds inside pivots by 4; if it has many outside pivots, it must exploit large global certificates in a way not accounted for by ordinary weight thresholds or the simultaneous-probe theorem. Seek a decomposition at the output into short-certified pivots (handled by Sections 2-3) and dense, weight-like transitions (handled by rounds 20-24), with one common density integration rather than a sum over all gates. No such decomposition or unrestricted bound is proved here. Do not claim that the short-certificate and dense-threshold cases exhaust all circuits. Task B remains open; task C not initiated.

Literature verified this round: Louay Bazzi, Polylogarithmic Independence Can Fool DNF Formulas, SIAM J. Comput., https://doi.org/10.1137/070691954 (abstract gives the explicit m^2.2 2^(-sqrt(T)/10) error); Harsha and Srinivasan, On Polynomial Approximations to AC0, APPROX/RANDOM 2016, https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2016.32 (general bounded-independence extension, not necessary for the explicit width here). The certificate recurrences are standard elementary monotone DNF/CNF algebra. The signed residual estimate and adaptive application to the existing hidden-hyperplane witness are proved above. Academic priority of the combined statements is unverified. No numerical experiment, independent human review or Lean verification claimed.

## Auditor revision (2026-12-15, second AI audit, run 249)

Scope: whole file read line by line; Sections 1 to 5 audited step by step with exact tests (audits/scripts/audit_output_certificate_truncation_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION_CHATGPT.md). Not audited: Bazzi's theorem (paper not opened), the properties of the round-22/23 matrices, the round-27 file beyond the two identities d0 = 2A/r and B <= 4 (rederived and tested here), the milestone-B remark, Section 6. No statement of the note was changed.

Verdict: second AI audit: no gap found; (2) and (3) are conditional on Bazzi's theorem and on the matrix properties. No GAP, no ERROR, four MINOR.

1. MINOR, Section 2: the constant of (2) is (16/r + 4 epsilon)/(1 - delta), from the two approximants.
2. MINOR, Sections 3, 4: the hypothesis is q <= t-1 with T = t-q-1 = Theta(r); "q <= t" in Section 4 must be read that way.
3. MINOR, Section 4: "Chebyshev suffices" holds for large r only (the margin 4/15 - 1/4 = 1/60 needs h > 897); numerically r * Pr[|X| = a-1 | u] lies between 2.37 and 10.67 at the extreme values of h for every tested r from 24 to 16384, so the Theta(1/r) claim is not affected.
4. MINOR, Section 3: in the alternative family of wide certificates each member must still be a conjunction of literals of residual coordinates implying D_i = 1.
