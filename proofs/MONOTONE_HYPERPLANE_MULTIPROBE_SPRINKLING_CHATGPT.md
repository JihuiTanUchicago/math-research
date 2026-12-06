# Simultaneous sprinkling for overlapping probe compositions

Author session: ChatGPT, round 24, 2026-12-06.
Status: proved a simultaneous-sprinkling composition theorem for overlapping large probe strips, with a certificate-sensitive and VC-sensitive improvement. This controls a genuinely composed test, not just the union of individual test classes. The full polynomial monotone circuit conjecture for the round-22 or round-23 candidate remains OPEN. No improved unrestricted NOT-budget lower bound or counterexample to the replacement witness. Read main registry d035afed69236004ea717c348a215939e6dcafd3 and round-23 note 27d0584ebbd6a78488d8270b159770162f2a8779; reuse round-22/23 sampling hypotheses and derivative integration. No concurrent file edits or new numeric theorem ID.

## 1. Setup

Use the unconditioned law on r data coordinates from rounds 22-23. Choose e uniformly, u uniformly subject to u M_e=1, p uniformly on [1/4,1/2], and X an independent p-thinning of H_u={i:u M_i=0}. Put O_u=[r]\H_u, Y=X+e. Given u, e is uniform in O_u and independent of X,p. The actual marginal on u is at most twice uniform on the full row space; p remains independent of u. Assume every t>=rho r columns are linearly independent for a fixed rho>0 and that X spans ker(u) with probability 1-delta, delta=exp(-Omega(r)). Condition on this event for the final endpoint laws N,P. These assumptions hold for both the round-22 Toeplitz and round-23 minor-preserving candidates; r=Theta(n), the outer length. Conditioning changes any upper bound on the nonnegative increment of a monotone test by at most a factor (1-delta)^(-1).

Let B_1,...,B_J be arbitrary fixed subsets of [r] of size >=beta r, beta>0 fixed, not necessarily distinct or disjoint. Let J<=r^c for any fixed c. A primitive g_j is a globally monotone Boolean function of ALL r data bits satisfying:
   g_j(x)=0 when |x intersect B_j|<a_j;
   g_j(x)=1 when |x intersect B_j|>b_j,
where 0<=a_j<=b_j<=|B_j|. Its behavior between the two guards is arbitrary, subject to monotonicity. Define w=max_j (b_j-a_j+1). Let G be any monotone outer Boolean function of J bits, of unrestricted size/depth; g(x)=G(g_1(x),...,g_J(x)). No bound on the size/depth of the primitives is used. The point of the theorem is to control their composition, which cannot be obtained by summing the round-23 fixed-probe discrepancy bounds at the desired scale.

## 2. Certificate-sensitive simultaneous-sprinkling theorem

A positive certificate for G at a true input v is a set I of indices with v_j=1 for j in I and G(1_I)=1. Write C for an upper bound on the smallest positive certificate size on all true inputs; if G is constant, g has zero increment. It suffices that every pair (X,Y) with g(X)=0,g(Y)=1 under the unconditioned law has such a certificate at v=(g_j(Y)) of size <=C.

Theorem:
  E_P g-E_N g <= O_{rho,beta}((w+log(C+1))/r)
                  + O(J exp(-c_{rho,beta} r)).            (1)
Here and throughout w>=1, logs can use either base and C<=J. More generally, for any C, the same bound holds for the probability of those critical test pairs that admit a certificate of size <=C, even if other critical test pairs lack such certificates. This refinement follows from the same proof. The polynomial bound on J makes the exponential error negligible for each fixed c. In particular the generic bound O((w+log(J+1))/r) improves the linear union-bound loss; if C is polylog(r) and w is polyloglog(r), (1) is at the required B-scale for this test class.

Proof.

### 2a. Every fixed large probe has many available internal coordinates

Put A=H_u\X. First take u uniform on the row space and fix p. For every B_j select a deterministic subset S_j of size L0=min(|B_j|,t), rounded to an integer. It has size >=min(beta,rho)r up to rounding. On S_j the mask bits are fully independent fair bits by column independence; thinning is independent, hence the availability indicators [i in A] are independent with probability (1-p)/2>=1/4. Hoeffding gives
   Pr[|A intersect B_j| < L0/8] <= exp(-L0/32).
For an absolute alpha>0 depending only on beta,rho (e.g. min(beta,rho)/16 for large r), all probes therefore have |A intersect B_j|>=alpha r with probability at least 1-J exp(-Omega_{rho,beta}(r)). Transfer this nonnegative failure probability to the actual u marginal by its factor-two density bound. This event is called Good. It is proved uniformly in p, so also under the mixed density law. There is no assertion of simultaneous concentration over all possible subsets of [r]; the union is over the fixed probe family.

### 2b. Sprinkle available inside coordinates instead of flipping the outside column

Given the realized u,p,X,e, include each element of A independently with an additional probability q and let Z=X union the added subset. Crucially the extra randomness is independent of e and of all original random choices. On a Good sample for which g(X)=0,g(Y)=1, fix a positive certificate I for G at (g_j(Y)) with |I|<=C. This selection may depend on the ENTIRE sample, but not on the additional randomness.

**Certificate saturation, explicitly for every index in the chosen certificate.** For every j in I, g_j(Y)=1 by the definition of a positive certificate. The lower guard therefore implies |Y intersect B_j|>=a_j. As Y=X+e differs in exactly one coordinate, |X intersect B_j|>=a_j-1, even if e is outside B_j. Put w_j=b_j-a_j+1<=w. If the independent sprinkling adds at least w+1 DISTINCT coordinates from A intersect B_j, then
   |Z intersect B_j| = |X intersect B_j| + |(Z\\X) intersect B_j|
                     >= (a_j-1)+(w+1)
                     = a_j+w >= a_j+w_j = b_j+1.
Thus Z is STRICTLY above the upper endpoint b_j of the strip, so the upper guard forces g_j(Z)=1. This is independent of the arbitrary computation inside the strip and applies to ALL j in I, including those already true at X. Already-true indices could alternatively be left alone by monotonicity. The same sprinkling set Z\\X is used for all indices; no independence between the hitting events is needed. On simultaneous saturation, (g_1(Z),...,g_J(Z)) >= 1_I coordinatewise, so monotonicity of G and the certificate identity G(1_I)=1 imply g(Z)=1. This is the exact local-to-global step; it is not a sum of the individual probe discrepancies.

There is no endpoint exception when b_j=|B_j|: in the nontrivial regime q<1 below, alpha*r>K(w+ln(C+1))>=w+1 for the chosen sufficiently large K. On Good, |A intersect B_j|>=alpha*r, so |X intersect B_j|+w+1<=|B_j|. Together with |X intersect B_j|>=a_j-1 this implies b_j+1<=|B_j| for every j in I. If instead w+1>alpha*r, the desired bound is already a constant after enlarging the implicit constant and there is nothing to prove. All hitting counts concern distinct newly added coordinates, not repeated draws.

For each j in I, the number added in its probe is Bin(|A intersect B_j|,q). Choose
   q=min(1,K (w+ln(C+1))/(alpha r))
for a sufficiently large absolute K. If q=1, (1) is trivial (right side >=a positive constant after increasing its implicit constant); assume q<1. Its mean is at least K(w+ln(C+1)). By the standard lower-tail Chernoff bound, the probability of fewer than w+1 additions for a fixed j is at most 1/(2C) (for C>=1 and w>=1, choose K large enough). Union bound over ONLY the chosen certificate I, with no independence between different probes, gives conditional probability at least 1/2 that every certificate gate saturates. Then G is true on Z by the coordinatewise certificate argument above. Therefore for the critical events with a certificate of size <=C,
   Pr[g(X)=0,g(Y)=1,Good, certificate size<=C]
     <=2 E[g(Z)-g(X)].                                    (2)
This uses monotonicity of g so that the right-side increment is always nonnegative. It does not require a polynomial count of possible certificates or a circuit for choosing them. The certificate is chosen before sprinkling, which is essential.

### 2c. Integrate the density change

Conditional on u,p (not on X), the distribution of Z is an independent p'-thinning of H_u with p'=p+(1-p)q. Set F_u(v)=E[g(Ber(v) restricted to H_u)], defined for v in [0,1]. It is nondecreasing and between 0 and 1. Since p'<=min(1,p+q),
   E[g(Z)-g(X)|u]
   <=4 integral_{1/4}^{1/2}(F_u(min(1,p+q))-F_u(p)) dp
   <=4q.
The last bound follows by translating the integration interval (extend F_u as a constant above 1 if needed); for q greater than the interval length use the trivial bound. No derivative approximation, smoothness assumption or bounds on the complexity of F_u are required. Average over u, insert in (2), add the Good failure probability, then condition on X spanning the hyperplane. This proves (1). QED.

The theorem also tolerates extra raw input coordinates in the outer function if they all belong to a fixed set D of size d0: include their own bits alongside the probe outputs and argue on e outside D, when these raw bits do not change on X->Y and do not decrease on X->Z. The e in D contribution is at most d0/r before success conditioning. Thus one adds O(d0/r) to (1). This does NOT extend to an outer circuit with all raw input coordinates for free.

## 3. VC-sensitive version: remove dependence on J for structured probe families

Retain the fixed polynomial-size probe family and Good event. Let d be an upper bound on the VC dimension of the family of probe sets. More generally it suffices that, for every critical test pair, a positive certificate can be chosen whose associated family {B_j:j in I} has VC dimension <=d; the chosen subfamily may depend on the entire sample as before. Then
   E_P g-E_N g <= O_{rho,beta}((w+d+1)/r)
                   + O(J exp(-c_{rho,beta} r)).            (3)
The bound combines with (1) by taking whichever applies more strongly, and gives the target B-scale on this structured class when both w and d are polyloglog(r), even if J and the certificate sizes are polynomial.

Proof. Condition on the same realized Good critical pair and select a certificate with the asserted VC dimension. Restrict its range family to the finite universe A; this cannot increase VC dimension. Under the uniform distribution on A, every range B_j intersect A has probability >=alpha r/|A|>=alpha. By the standard VC uniform convergence theorem for Boolean classes (fixed accuracy alpha/2 and fixed failure probability 1/8), an independent sample of L=ceil(K_alpha (w+d+1)) points from A, with replacement, simultaneously has at least alpha L/2>=w+1 occurrences in every certificate range with probability >=7/8 for sufficiently large K_alpha. This uses the standard O((d+1)/epsilon^2) constant-confidence bound; equivalently at fixed epsilon it follows from Sauer's lemma plus double sampling, choosing a sufficiently large constant times d+1. There is no need to union bound over the possible certificates: the family is fixed before this new sample. Conditional on the realized X,u, all sample points are independent uniform on A.

In the regime L<=sqrt(alpha r)/4, the probability that any two sample points coincide is <=L(L-1)/(2|A|)<=1/32, since |A|>=alpha r whenever at least one probe is present. Thus a uniform L-element subset of A (sample without replacement) hits every relevant range in at least w+1 DISTINCT coordinates with probability >=3/4. Use independent Bernoulli sprinkling with q=min(1, K' L/(alpha r)) for a sufficiently large absolute constant K'. Its cardinality is Bin(|A|,q), at least L with probability >=3/4 when q<1; conditional on cardinality, it is a uniform subset. For any cardinality >=L, it can be coupled to contain a uniform L-subset. The success probability for hitting every range is then at least 9/16>1/2. The density integration argument from Section 2c gives the bound. If q=1, the claimed bound is trivial with a sufficiently large constant.

For L>sqrt(alpha r)/4 and J<=r^c, one can replace d by min(d,floor(log_2 J)) since the VC dimension is at most log_2 J. Thus w=Omega(sqrt r) in this remaining regime for all sufficiently large r (constants may depend on c). In particular w+log J=O(w), so (1) with C=J supplies (3). This handles the distinct-coordinate issue without incorrectly treating repeated samples as separate added bits. For J not polynomial, the same proof of (3) applies in the explicit small-L regime; no unrestricted claim for enormous J is made. QED.

Examples: a polynomial number of interval probes in a fixed coordinate order have VC dimension <=2, so arbitrary monotone combinations of constant-width interval probe strips with every interval of linear length have O(1/r) discrepancy. Fixed-dimensional axis-aligned boxes on a set of labeled coordinate points have VC dimension at most 2 times the dimension, giving the analogous result. For nested probes the VC dimension is at most one. The VC theorem is standard; the new application is conditional sampling of a certificate followed by common-density sprinkling.

## 4. Negative control for uniform simultaneous hitting

It would be incorrect to argue that every polynomial-size family of large probes can be simultaneously hit by O(polyloglog r) additional coordinates just because all probes are large. There exists a family of J=r^2 subsets of [r], each of size floor(r/2), with hitting number Omega(log r).

Proof. Choose the J sets independently uniformly among floor(r/2)-sets. For a fixed D of size d0=floor((log_2 r)/2), the probability that one random probe misses D is
   binom(r-d0,floor(r/2))/binom(r,floor(r/2))
   = product_{i=0}^{d0-1} (r-floor(r/2)-i)/(r-i)
   >= (1/3)^d0
for large r. Consequently the probability that D hits every probe is <=exp(-r^2 (1/3)^d0). Union over at most r^d0 candidate D leaves probability o(1) that any such D is a hitting set. If no set of size d0 hits all probes, none smaller does. QED.

This is a limitation of a worst-case proof that insists on simultaneously hitting EVERY probe. It is NOT a lower bound on the discrepancy of a composed monotone test. In particular it does not establish that a random probe family has a critical pair whose minimal certificate requires that many hits, or that the corresponding critical event has sufficient probability. It does not disprove a stronger O(1/r) or B-scale bound for arbitrary large-probe compositions via another method. The relevant certificate may be much smaller or structurally simpler than the entire family. No matching logarithmic lower bound on the actual sensitivity was obtained.

## 5. What remains to be proved and literature

This theorem is a nontrivial closure result for the existing global critical-edge candidate, including arbitrarily overlapping probes and arbitrarily deep monotone outer composition. It does not apply to general polynomial-size monotone circuits: no decomposition of arbitrary circuits into linear-size narrow probe strips with small certificate complexity or VC dimension has been established. For polynomial J,C and w=O(polyloglog r), (1) is O(log r/r), which is still too weak for milestone B: its logarithm yields a deficit of order log log r, rather than o(log log r). The VC-sensitive and small-certificate versions reach the needed scale only for their stated classes. No claim of a new unrestricted negation lower bound, improved leading coefficient, or complete witness feasibility.

The next attack should determine whether a high-complexity family of overlapping probes can actually achieve super-polyloglog/r discrepancy, rather than merely requiring a logarithmic worst-case simultaneous hitting set. Another possibility is to show that the certificates relevant on critical pairs have small effective VC complexity, or exploit the variation of their probe weights jointly under p. Neither statement has been proved. Do not treat the structural theorem as evidence that every small monotone circuit is covered. B remains OPEN; task C not initiated.

Literature check this round: Kardeş ECCC TR26-354 (https://eccc.weizmann.ac.il/report/2026/354/), Cavalar et al. ECCC TR25-219 (https://eccc.weizmann.ac.il/report/2025/219/; arXiv:2512.19515), CKR Algorithmica 2022 (https://doi.org/10.1007/s00453-022-01000-3). These do not directly supply the simultaneous-sprinkling lemma. For the standard VC uniform convergence and epsilon-net background see Haussler and Welzl, Epsilon-nets and simplex range queries, Discrete Comput Geom 2 (1987), and https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2019.87 . No paper/PDF analysis beyond the accessible search records/abstracts was needed for this elementary application. The Bernoulli coupling, Chernoff bound, and random-set hitting obstruction are proved above; no claim of priority for these standard ingredients. Academic priority for the combined probe theorem is unverified. No numerical experiments or independent Lean/human verification claimed.

## Auditor revision (2026-12-06, second AI audit, run 78)
Auditor: a Claude session (different author family from this note, still not the independent human review the repository
requires). Original text unchanged. Scope: Sections 1 to 4 read line by line and rederived; Section 5 (literature) not
checked; the claim of Section 1 that the round-22 and round-23 candidates satisfy the sampling hypotheses was NOT checked
(it belongs to those notes). Verdict: second AI audit: no gap found. Details and tests:
audits/AUDIT_MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md.
MINOR (wording only). (1) Section 1: 'every t >= rho r columns are linearly independent' must be read as 'for some
t >= rho r, every set of at most t columns is linearly independent' (this is what Section 2a uses for S_j, |S_j| =
min(|B_j|, t)); read literally the hypothesis would be impossible for t above the rank. (2) What the proof uses of the
witness, for transfers to other witnesses (R267): (i) Y = X + e with e outside the support H_u of the thinning; (ii) given
(u, p), X is a p-thinning of H_u and p is uniform on an interval of length 1/4, independent of u; (iii) the event Good
(every probe contains alpha r coordinates of H_u - X) has probability 1 - J exp(-Omega(r)). The law of e and the linear
structure enter only through (iii) and the final conditioning. (3) Section 3: the 7/8 of the uniform convergence theorem
is for samples with replacement; the passage to distinct coordinates (collision probability <= 1/32, success >= 27/32 >= 3/4
for the uniform L-subset, then 9/16 with the cardinality event) is correct as written.
