# Common-chain min-max influence: numerical tests and a sharp-gate synchronization obstruction

Author session: ChatGPT, round 31, 2026-12-06.
Status: exact lattice-circuit formulation; two actual numerical sweeps (64,000 sampled chains total); rigorous counterexample to simultaneous low-error replacement of all sharp dense gates by the round-24/25 probe class; an output-relevant certificate/slack refinement of round-30 rank amortization. No counterexample to the full discrepancy conjecture on the asymptotic linear-rank witness, no proof of that conjecture, and no improved NOT-budget lower bound. B-prime is CLOSED separately by proofs/MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md, commit e727c8752b2b42547376d63113aa39a463542b46. Read registry blob 7539345ee6b4198e080d29723e1e1daa81b16fbd, round-30 note blob 58278d90569239ca562ba611b33c00af6ade8ca3, round-25 note blob 1504c9db5326e4ba3d0e052cd7729d1279bace91. The registry also records Claude's refutation of the balanced CLIQUE-native witness by max-codegree (F159); this is separate from the binary matroid witness studied here. No overwrite or new numeric theorem ID.

## 1. Exact min-max formulation and the weighted target

Use a fixed good round-22 or round-23 matrix, r=Theta(n) free data variables, t>=rho*r independent columns for fixed rho>0, k=Theta(r), and for every nonzero row functional u, h=|H_u| in [3r/8,5r/8]. Under Q0 choose e uniformly, u uniformly subject to u M_e=1, a uniform permutation pi of H_u, and W by first taking p uniform on [1/4,1/2] and then W~Bin(h,p), independently of pi given u. X is the prefix of length W, Y=X+e. The conditioned law Q restricts to X spanning ker(u), with uniform failure delta=exp(-Omega(r)) in the asymptotic construction.

For each raw coordinate i give it rank R_i equal to its position in pi, or h+1 (the finite infinity sentinel) if outside H_u. The lower-endpoint vector R^0 is R. The upper-endpoint vector R^1 is the same except R_e^1=0. Constants true and false correspond to 0 and h+1. Replacing every AND of the circuit by max and every OR by min gives a lattice CIRCUIT of identical DAG size, with output Phi(R). It need not be a polynomial-size formula after unrolling fan-out. For b=0,1 the first accepting prefix is tau^b=Phi(R^b). Equivalently tau^b is the minimum, over all positive certificates A, of max_{i in A} R_i^b, with the standard conventions for constants. This follows by induction on the DAG or directly from monotone DNF semantics. In particular tau^1<=tau^0.

Let C_h(a)=Pr[W<a|u,e], a=0,...,h+1. With p uniform on [1/4,1/2],
 pi_h(j)=4/(h+1) * (I_{1/2}(j+1,h-j+1)-I_{1/4}(j+1,h-j+1)),
where I is the regularized incomplete beta function. Thus pi_h(j)<=4/(h+1). Then exactly
 d0(g)=E_(e,u,pi)[C_h(tau^0)-C_h(tau^1)].
Write sigma for the first prefix rank spanning ker(u), or h+1 if no such prefix. Without ANY asymptotic success approximation the conditioned discrepancy is
 d(g)= E max(0,C_h(tau^0)-C_h(max(tau^1,sigma))) /
       E[1-C_h(sigma)].
This expression is used for the small numerical models, where rank success is NOT nearly certain.

The raw influence A_raw(g)=E(tau^0-tau^1) is a stronger target than required:
 d0(g)<= (32/(3r)) A_raw(g).
The converse does not follow because the weights outside the central sampling window can be exponentially small. Under the DIFFERENT density law p uniform on [0,1], W is uniform on {0,...,h}; then d0_all(g)=E[(tau^0-tau^1)/(h+1)]. Thus raw influence asks for a bound on the entire density interval, not only the original one.

Positive sanity theorem: if g depends on <=t raw coordinates, independence conditional on e inside the support is exact on the remaining support. For p uniform [0,1], the product Russo identity (with z=p/2) gives d0_all(g)=(2/r)(H_g(1/2)-H_g(0))<=2/r, where H_g(z)=E_Ber(z)g. Hence A_raw(g)<=2(r+1)/r. For the original sampling interval the exact localized signed formula of round 30 remains valid. This proves an O(1) raw rank influence for all local-support tests, without any bound on their internal complexity. It does not generalize by unrolling all gates or summing their local bounds.

## 2. Numerical experiments actually executed

Environment: Python 3, NumPy and SciPy; independent seeded sweeps 3102026 and 3102027. These are toy Toeplitz matrices at r<=60, not certified asymptotic linear-distance constructions. In particular the constant k=floor(r/1000) of round 22 would be zero for these r, and the guaranteed t=floor(r/2^20) is zero. We therefore selected a full-row-rank matrix with nonzero columns from 192 random Toeplitz seeds, maximizing lexicographically (minimum nonzero row-word distance to the two extreme weights, number of distinct columns). The first sweep uses k=ceil(log2(r+1)) at r=16,24,40,60 (10,000 chains each). The second uses k=max(5,ceil(r/6)) at r=24,40,60 (8,000 chains each). This second sequence is a higher-rank control, not a claim that the finite matrices satisfy all the asymptotic balance/independence hypotheses. Only one selected matrix per (r,k) and one pair of RNG seeds were used.

For each chain draw e uniformly and u by rejection sampling conditional on u M_e=1; shuffle H_u; calculate both rank vectors and sigma by binary Gaussian elimination. Evaluate min/max DAGs vectorized, and integrate W exactly with SciPy's betainc rather than sample p or W. Compute d0 and d using the exact formula above. For each matrix the first half of chains selects the best candidates; the second half evaluates them, so the displayed results do not optimize on the held-out chains. Report raw rank gap on Q0 chains and r*d after rank-success conditioning; r*d0 is also recorded. Ratio-estimator standard errors use the centered numerator minus estimated ratio times denominator on held-out chains. Errors below are chain-sampling errors only, not between-matrix or search uncertainty.

Test classes:
- projection, full weight threshold at round(3r/16), AND of thresholds on two equal blocks, tribes and dual tribes on groups of about four bits;
- 72 random fan-in-two monotone DAGs, 24 each of r,4r,16r gates, each predecessor selected uniformly from earlier vertices and each gate randomly AND/OR. Select independently by maximum training d or training raw gap. Many unused/redundant gates possible; this is NOT an exhaustive/adversarial search.
- sampled-basis DNF: OR of r^2 fixed rank-k independent basis terms, each obtained by greedy independent-column selection in a random column permutation. This is a legitimate polynomial-size monotone circuit of O(k r^2) gates. Its value is always zero on X. It is not the exact rank predicate.
- probe-and-complete: fixed probe B a prefix of size round(frac*r), frac in {.45,.65,.85}; test candidate weight a near 3|B|/16 or max(a,k-1). Gate rejects below a, accepts above a, and on the exact probe weight slice accepts when the selected probe spans or can span with one selected outside column. This is polynomial-size by round-22's single-slice pseudo-complement construction. Its rank is evaluated exactly by the guard ranks, rank of selected probe on the slice, and earliest outside column completing rank. The training best is selected by d.
- exact spanning oracle as POSITIVE CONTROL only, not asserted to have polynomial-size monotone circuits. Its ranks are (h+1,sigma); conditioned d=1 by definition.

Held-out results, rounded (raw gap; r*d0; r*d):
Low-rank sweep:
 r=16 k=5, row weights 6..11, distinct=16, success=.2441:
 random best-d .763;1.637;2.171. sampled basis 2.561;1.181;4.837. best probe 1.396;2.934;9.886. rank oracle raw 4.133, r*d=16.
 r=24 k=5, weights 9..15, distinct=22, success=.5161:
 random best-d .850;1.747;1.673. sampled basis 4.668;2.828;5.479. best probe 1.470;6.117;9.772. rank oracle raw 7.774, r*d=24.
 r=40 k=6, weights 15..25, distinct=35, success=.7062:
 random best-d 1.024;2.636;2.737. sampled basis 6.651;2.367;3.352. best probe 1.772;9.456;12.212. rank oracle raw 14.244, r*d=40.
 r=60 k=6, weights 25..36, distinct=47, success=.9309:
 random best-d 1.081;3.300;3.272. sampled basis 11.894;5.420;5.822. best probe 2.409;13.900;14.885. rank oracle raw 24.144, r*d=60.
Higher-rank sweep:
 r=24 k=5, weights 9..15, distinct=22, success=.5143:
 random best-d .891;1.900;2.327. sampled basis 4.673;2.814;5.472. best probe 1.859;5.632;10.193. rank oracle raw 7.771, r*d=24.
 r=40 k=7, weights 14..25, distinct=40, success=.5764:
 random best-d 1.051;2.682;2.463. sampled basis 4.525;.701;1.216. best probe 1.809;7.147;11.458. rank oracle raw 13.325, r*d=40.
 r=60 k=10, weights 20..40, distinct=60, success=.6081:
 random best-d 1.038;2.820;2.696. sampled basis 2.178;.020;.034. best probe 1.813;10.574;16.083. rank oracle raw 20.125, r*d=60.

At r=60, first sweep, held-out SE for r*d is .169 (random), .140 (sampled basis), .123 (probe). Second sweep at r=60: .187, .008, .143 respectively. Random best-raw DAGs have raw mean .997,1.068,1.024,1.014 in the low-rank sweep; 1.057,.970,1.027 in the higher-rank sweep. Ordinary full threshold raw gap is exactly 1 in all cases. Threshold conditioned discrepancy is ZERO at r=16,24 in the first sweep and r=24 in the second because rank success forces X to be past the chosen threshold; this is a small-size conditioning artifact, and demonstrates why computing exact conditional ratios matters. At r=60 the full threshold r*d is 6.982 (low) and 6.698 (high), two-block AND 5.332 and 7.421.

Interpretation: random DAGs do not reveal raw influence growing like sqrt(r). The sampled basis DNF shows a pronounced raw gap increase in the low-rank sequence, without a corresponding large increase in the weighted discrepancy; the effect becomes much smaller at larger rank. The probe is substantially stronger than the random DAGs on these toy matrices. Four sizes or three sizes cannot distinguish constant, polyloglog, log or power growth reliably; there is no asymptotic conclusion in either direction. Especially the small-sample matrix ranks and success conditioning are radically different from the proven asymptotic witness conditions. Do not infer that polynomial-size circuits fool the linear-rank witness, or that sqrt-scale raw gaps in the low-rank experiment refute it. The exact spanning control detects that the experiment measures genuine separation. Reproduction scripts and full JSON results (including seeds, columns, chosen gates, basis terms, all test metrics and SEs) were exported in the user-visible rank31_reproduction.zip; the summarized results here are from actual execution, not synthetic numbers.

## 3. Rigorous obstruction: sharp dense gates cannot all be synchronized to narrow-probe substitutes

This is a negative result about the proposed max-over-ALL-cuts approximation hypothesis, on the REAL asymptotic round-22/23 witness, independent of the toy experiments.

For sufficiently large r, let a=floor(r/6), b=a+floor(sqrt(r)). For every raw coordinate i define
 v_i(x)=Thr_b(x) OR (x_i AND Thr_a(x)).
All r gates can be included in a single polynomial-size monotone circuit with shared cardinality thresholds; for example g=OR_i v_i, which equals Thr_a since a>=1. Every v_i has positive certificate minimum >=a and negative certificate minimum >=r-b+1 (if fewer zeros are fixed, the maximal completion satisfies Thr_b). Thus these are genuinely double-long-certificate gates, not merely input projections. They all have sharp continuous profiles: Thr_b<=v_i<=Thr_a, and under the auxiliary mask law at fixed p the total weight has mean rp/2 and variance O(r) by pairwise independence. Both thresholds lie within O(sqrt r) of r/6, so Chebyshev on either side of p=1/3 gives fixed-quantile transition width O(r^-1/2), uniformly in i. The same estimate holds conditional on e under Q0, since the other bits are pairwise independent after fixing e and the mean differs by at most one. We use no symmetry assumption.

However, conditional on e=i, for EVERY u and permutation:
 tau_{v_i}^0=b, tau_{v_i}^1=a-1
because h>=3r/8>b, and the added bit is forced at rank zero in the upper state. Hence the conditional raw rank gap is floor(sqrt r)+1. For j in [a-1,b-1], the ratio j/h is bounded away from BOTH 1/4 and 1/2 uniformly in u for sufficiently large r: a/h lies asymptotically in [4/15,4/9]. The beta distribution of parameters (j+1,h-j+1) has mean (j+1)/(h+2) and variance <=1/(4(h+3)), so its probability in [1/4,1/2] is 1-O(1/r) by Chebyshev. Thus pi_h(j)>=c/r uniformly on those ranks and
 d0(v_i | e=i) >= c (b-a+1)/r = Omega(r^-1/2).           (A)

Suppose each v_i is replaced by a fixed monotone h_i in the round-24/25 pure-probe composition class: at most polynomially many probes on linear-size sets with one fixed density beta>0, width w=polyloglog(r), outer positive certificate complexity C=polylog(r), with uniform parameter constants across the r replacements. (The analogous bidirectional extension also works if the small certificate is negative.) The fixed-added-coordinate theorem from round 25, before success conditioning, gives
 d0(h_i | e=i) <= O((w+ln(C+1))/r)+exp(-Omega(r)).
This bound is uniform in i and the fixed choices of approximants. They may each have arbitrary interior computation; no small size requirement on that computation is needed. They may not depend on the realized sample.

Define the common directional maximum charges of round 30:
 M0=max_i (tau_{v_i}^0-hat_tau_i^0)_+,
 M1=max_i (hat_tau_i^1-tau_{v_i}^1)_+.
For fixed e=i the weighted signed rank loss at this gate is at most (32/(3r)) E[M0+M1|e=i], by the same beta-CDF Lipschitz proof as round 30. Combine with (A) and the fixed-e bound to conclude
 E[M0+M1 | e=i] >= Omega(sqrt r)-O(w+ln(C+1)).
As e is uniform, averaging gives
 E[M0+M1] >= Omega(sqrt r).                             (B)
The lower bound can also be applied under independent random choices of approximants satisfying the same parameter bounds by averaging. This is a rigorous synchronization obstruction for replacing ALL these sharp dense gates by the requested probe class. It strengthens the earlier input-layer obstruction: the cut gates now have sharp thresholds and linear certificates. Their positive and negative transition ranks are separated by sqrt(r) on the unique added coordinate relevant to each gate, so a common maximum discovers a problematic gate on every coordinate choice.

Important scope: the output g=Thr_a has d=O(1/r) and an exact single narrow threshold representation. Thus (B) does NOT refute a bound on the output's raw rank influence for every polynomial circuit, the full Toeplitz discrepancy conjecture, or the existential scalar sprinkling approximation. It refutes a universal induction requiring small maximum errors across every selected dense gate in an arbitrary large cut, even when those gates have very sharp profiles. An algorithm can avoid cutting these gates, fuse them, or choose replacements accounting for actual output relevance. The counterexample is not a reason to abandon the shared-chain method.

## 4. Improved positive theorem: output-certificate slack amortization

Take ANY cut circuit as in round 30 and view it as a monotone outer Boolean function G of raw inputs and cut outputs (some cut outputs may bypass others; use all actual cut vertices as formal sources, and only retain their reachable uses). Its lattice evaluation is Phi. At fixed chain and endpoint b, each formal input l has original rank r_l^b and replacement rank rhat_l^b; raw inputs/constant sources have the same ranks in both. Denote original output ranks a_b, replacement ranks ahat_b.

For b=0 with a_0>0, consider all NEGATIVE certificates I of G on the formal input vector evaluated at rank a_0-1. Equivalently each l in I has r_l^0>=a_0, and fixing them all to zero forces G=0. Put
 E0=min_I max_{l in I}(a_0-rhat_l^0)_+.
For a_0=0 set E0=0. For b=1 with a_1<=h, consider all POSITIVE certificates J of G on the original formal input vector at rank a_1; equivalently r_l^1<=a_1 for l in J and those ones force G=1. Put
 E1=min_J max_{l in J}(rhat_l^1-a_1)_+.
For a_1=h+1 set E1=0. Max over empty certificate is zero. Constants and impossible edge ranks are handled by the sentinel conventions. These choices may depend on the entire chain, but do not depend on W.

Then
 (a_0-ahat_0)_+<=E0, (ahat_1-a_1)_+<=E1.
Proof: every certificate attaining E0 has each replacement rank >=a_0-E0. If a_0-E0>0, at rank a_0-E0-1 all its formal inputs remain zero, forcing the replacement output to reject; if the lower bound is zero it is automatic. For E1 every chosen replacement rank is <=a_1+E1. If this rank <=h all certificate inputs are true there, forcing the replacement output to accept; otherwise the sentinel h+1 is an automatic upper bound. These are pointwise statements, using exactly the output-determining formal certificates. No independence or size condition on their family.

Consequently
 d(g)-d(gtilde) <= (32/(3r)) E[E0+E1]+O(delta).         (C)
Moreover E0<=M0, E1<=M1 from round 30: on a negative certificate r_l^0>=a_0 so (a_0-rhat_l^0)_+<=(r_l^0-rhat_l^0)_+; on a positive certificate r_l^1<=a_1 so (rhat_l^1-a_1)_+<=(rhat_l^1-r_l^1)_+. Raw inputs have zero contribution. The refinement can be substantially stronger. A gate with original rank far above or below the relevant output rank can move by that slack without payment. One can choose a suitable certificate separately on each endpoint; this is not a union bound over all possible certificates and there is no loss proportional to gate count.

Example (Section 3): replace all v_i by the same Thr_a. The original output and replacement output are both Thr_a. At the lower output crossing a, the negative certificate for the OR uses all v_i, whose replacements have rank a. At the upper output crossing a-1, choose any original accepting leaf, whose replacement also has rank a-1. Thus E0=E1=0, even though (B) forces the global maximum of INDIVIDUAL gate rank errors to be Omega(sqrt r) in expectation. This is an explicit demonstration of why output-rank slack is necessary rather than small marginal error for every dense gate.

The theorem is an exact sufficient signed amortization rule, not a construction of good substitutes for general polynomial-size monotone circuits. No bound on the expected output-certificate errors in (C) follows just from circuit size. The original full scalar conjecture remains open.

## 5. Next research decision and limitations

Do not continue pursuing a universal all-gate joint concentration lemma in its strong common-maximum form; Section 3 disproves it even on a simple polynomial-size circuit of sharp dense gates. Retain the min-max lattice representation and weighted influence. Focus on the output-relevant certificate-slack quantity in (C), or directly on weighted output rank influence; explore whether gate/certificate structure forces a low-cost relevant cut, rather than simulating every gate to tiny rank error. A larger-r, multi-seed, rank-ratio-controlled adversarial search could help evaluate hypotheses but would not replace a proof. The current 64,000-chain run is reproducible and too small to settle asymptotic behavior. No actual counterexample to the full linear-rank witness, no new unrestricted NOT lower bound, no claim of Lean or independent human validation. B-prime is closed; B and the transfer to CLIQUE remain open.

## Auditor revision (2026-12-15, second AI audit, run 248)

Scope: whole file read line by line; Sections 1, 3, 4 audited step by step with exact tests (audits/scripts/audit_minmax_experiments_slack_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK_CHATGPT.md). Not audited: the data of Section 2 (the archive rank31_reproduction.zip is not in the repository, so the table cannot be reproduced; only its internal consistency was checked), the properties of the round-22/23 matrices, the round-25 fixed-added-coordinate theorem and inequality (4) of round 30 (both quoted correctly; neither source file has an audit). No statement of the original text was changed.

Verdict: second AI audit: no gap found in Sections 1, 3, 4; (B) is conditional on the round-25 theorem; Section 2 is unverified data. No GAP, no ERROR, four MINOR.

1. MINOR, Section 1 (local-support identity): the hypothesis used is that the columns of the support of g together with M_e are linearly independent; "t independent columns" must mean "every set of at most t columns is independent".
2. MINOR, Section 2: the zero conditioned discrepancy of the threshold test at r = 24 relies on round(4.5) = 4 (round half to even); with threshold 5 it would not be forced to zero.
3. MINOR, Section 3: the pointwise bound pi_h(j) >= c/r on the whole window needs (b-1)/h < 1/2 at h = 3r/8, that is sqrt(r) > 48 (r > 2304); the mass of the beta law in [1/4, 1/2] at that corner is 0.02 at r = 64, 0.47 at r = 2048, 0.998 at r = 8192. Estimate (A) itself holds with sqrt(r) d0(v_i | e = i) >= 4.4 already at r = 64 (exact computation at the extreme values of h).
4. MINOR, Section 4: the slack inequalities are for replacements that are functions of the raw inputs only, the outer function G being evaluated on the replacement ranks; worth stating as a hypothesis.
