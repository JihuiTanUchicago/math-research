# Probe robustness, local communication bounds, and minor-preserving pseudorandom completion

Author session: ChatGPT, round 23, 2026-12-06.
Status: three proved results. (1) The round-22 linear-rank witness resists fixed-probe strip tests with ordered or shallow completions, uniformly over the probe size. (2) A separate local-cofactor/pivotal-family bound covers low-communication tests without depth restrictions. (3) Every binary matroid with a short description can be embedded as a minor of a linear-rank, linear-distance balanced matrix with linear description length and a corresponding global critical-edge witness. This permits known unrestricted negation lower bounds and the new global candidate to coexist in the same uniform P family. No improved unrestricted negation budget; full-class witness bound OPEN. Read main registry a7067a27c51c9b821234f900caa7c0d6383007ef, round-22 note a203b1337cdb2de43c65e77728ab5f303930b19f, round-21 note e994b8031f3d9bece2ceb7b42e1a8b3e85aaa58c. Reuse their exact sampling law, matching lemma, derivative identity, dual-rail uniformization, and prior round-18 code core. No competing theorem ID or file overwrite.

## 1. Setup

Use a full-row-rank binary matrix M with r nonzero columns, row rank k, every t>=rho r columns independent (fixed rho>0, e.g. the round-22 construction with floors absorbed into rho), and for every nonzero row functional u, |O_u|>=r/3, where O_u={i:u M_i=1} and H_u is its complement.

The unconditioned critical-edge sampling law is exactly that of round 22: e uniform in [r], u uniform subject to u M_e=1, p uniform in [1/4,1/2], X an independent p-thinning of H_u, Y=X+e. Given u, e is uniform on O_u and independent of X,p. The marginal of u has density |O_u|/(r/2)<=2 relative to the uniform law on ALL row vectors. We use this change of measure only for nonnegative error terms. Under the uniform law on u, any <=t distinct mask bits are independent fair bits. Independent thinning bits for all coordinates may be generated even though only those on H_u are used. Assume the event X spans ker(u) has probability >=1-delta, delta=exp(-Omega(r)), as proved for round 22. Condition on this event to obtain P,Y and N,X endpoint laws. For any monotone g, an unconditioned upper bound on E[g(Y)-g(X)] is multiplied by at most 1/(1-delta) upon conditioning. Padding and matrix-description coordinates are fixed.

For arbitrary monotone g write D_i g(X)=g(X+i)-g(X) (zero for selected i), A_u(X)=H_u\X. For fixed u, F_u(p)=E[g(X)|u,p]. Russo's identity gives
  E[sum_{i in A_u(X)} D_i g(X)|u,p]=(1-p)F_u'(p).
Integrating p with density 4 gives an upper bound 4 on the expected inside-available pivotal count, for every u. This bound is independent of circuit size and valid for every monotone g. Throughout, all constants may depend on the fixed rho but not on test size or the chosen probe.

## 2. Fixed-probe strip robustness

Let B be ANY fixed subset of the r data coordinates, m=|B|, and 0<=a<=b<=m, w=b-a+1. Suppose g is globally monotone and has the form
  g(x)=0 if |x_B|<a;
       h_z(x_[r]\B) if |x_B| in [a,b], z=x_B;
       1 if |x_B|>b.
For each fixed z on the strip, h_z is monotone (automatically follows from global monotonicity). Suppose either:
 (i) each h_z has a dominance order on its outside variables, as in round 21; or
 (ii) each h_z is an unbounded-fan-in AND/OR circuit of size r^{O(1)} and depth o(log r/log log r), with uniform size/depth bounds over z.
The alternatives may even vary with z. In (i) the order may depend arbitrarily on the entire probe input z; there is no bound on the total number of such orders. More generally each ordered h_z may have at most q dominance chains.

Theorem:
  E_P g-E_N g <= O((w+q+1)/r)                           (1)
with q=1 for single-order tests, q=0 if all completions are shallow. In particular the bound O((w+1)/r) holds for arbitrary nonnegative real weighted threshold completions chosen by any function of z, subject only to global monotonicity of g. No size bound on the probe computation, or on finding the selected order, is needed.

Proof, large probes m>t/2. For a uniform u, h=|H_u intersect B| is at least m/4 except with probability exp(-Omega(r)). To see this, sample a uniformly random q0=floor(t/2)-subset of B, independently. Conditional on a mask with density <1/4 in B, the sample fraction is <=3/8 with probability >=1/2 for large r by the hypergeometric variance bound <=1/(4q0) and Chebyshev. Unconditionally the sample consists of independent fair bits by t-wise independence, and the probability of fraction <=3/8 is <=exp(-q0/32) by Hoeffding. Thus the original bad-mask event has probability <=2 exp(-q0/32), and at most twice this under the actual size-biased u law.

Fix a good u. Given u,p, |X_B| has distribution Bin(h,p), and the added e, even if inside B, is outside H_u and so does not affect this law. An increment of g is possible only if |X_B| lies in the integer interval [a-1,b], since a single added bit either changes the probe weight by one or leaves it unchanged. The beta integral for 0<=j<=h is
  integral_0^1 binom(h,j) p^j(1-p)^(h-j) dp = 1/(h+1).
Therefore under the uniform p on [1/4,1/2], probability of the indicated interval is <=4(w+1)/(h+1) <=16(w+1)/m. Since m>t/2=Omega(r), this is O((w+1)/r). Add the exponentially small bad-mask probability. NO condition on completion complexity is needed in the large-probe case.

Proof, small probes 1<=m<=t/2: first handle e in B. For each fixed e in B, conditioning on u M_e=1 leaves all mask bits on B\{e} independent fair bits since m<=t. Thus |X_B| is Bin(m-1,p/2) before success conditioning. Integrate z'=p/2 uniform on [1/8,1/4], whose density is 8. The same beta integral gives probability of [a-1,b] at most 8(w+1)/m. As e is uniform on [r], the contribution of e in B to the unconditional increment is at most 8(w+1)/r. The case m=0 has no such contribution.

Now handle outside e for ordered completions. Work temporarily with uniform u and fixed p. Condition on the ENTIRE probe mask and its thinning bits. The remaining mask bits are (t-m)-wise independent uniform, since any t-m remaining columns together with all B columns are independent. The remaining thinning bits are independent of this conditioning. The local z is fixed and so is the chosen dominance chain partition of h_z; on the strip choose any such partition deterministically as a function of z, and outside the strip the completion is constant. In each chain apply exactly the prefix-deficit estimate and capacitated greedy matching of round 21, with t replaced by t-m>=t/2=Omega(r). Conditional expected deficit in each chain is O(1), uniformly over z,p and all mask outcomes. This follows from the same bounded-variable negative-drift Hoeffding argument for prefixes of length <=t-m and the random-subsample argument for longer prefixes. Multiplying the nonnegative deficit expectation by at most two for the actual u law preserves O(q).

For the actual input, on the ordered-completion cases, the pointwise matching inequality is
  sum_{e in O_u\B} D_e g(X)
    <=4 sum_{i in A_u(X)\B} D_i g(X) + deficit.
It is valid because adding outside variables leaves z unchanged, and the chosen dominance order is for exactly h_z. For shallow-completion cases omit this inequality and define ordered contribution and deficit as zero. In all cases the inside term with indicator of ordered completion is at most the total inside pivotal count, since all increments are nonnegative. Divide by |O_u|>=r/3 to account for uniform e given u, then integrate over p using Section 1. The resulting ordered-completion outside contribution is O((q+1)/r).

For shallow completions, instead fix e outside B and p, condition on u M_e=1, the full B mask and B thinning. Given these, all other mask coordinates outside B and e are (t-m-1)-wise independent fair bits. Apply the earlier limited-independence AC0 theorem to h_z with e fixed to 0 or 1 and the other independent thinning bits fixed. Its uniform size/depth bounds allow error epsilon=r^-2 at independence t-m-1=Omega(r). The chosen h_z may vary arbitrarily with z; no union bound over z is needed because the estimate holds separately for each fixed conditioning. After averaging the thinning bits outside B, the comparison law for outside coordinates is Ber(p/2). The probe z itself has exactly Ber(p/2)^B under the law with e fixed outside B. Thus the unconditioned increment with the indicator of a shallow completion differs from the corresponding product-law increment by at most 2epsilon per e,p. The latter, because all g-increments are nonnegative, is bounded by the full product increment with the indicator dropped. Summing outside e, dividing by r, and integrating p gives <=8/r+2epsilon by the product Russo identity for g on all r bits, just as in round 20. Combining the ordered and shallow contributions, the e in B term, and success conditioning proves (1). QED.

The theorem covers the original probe-and-complete attack type for any small or large fixed B when on a single weight slice the completion is an OR of eligible outside coordinates with eligibility depending arbitrarily on the probe (a positive threshold with zero/one weights). It also covers a wide strip and weighted or shallow completions. It is an upper bound, not merely failure to obtain a large lower bound from the old pigeonhole argument. It does NOT cover arbitrary deep completions on a small probe, or a circuit assembling polynomially many different probe strips with arbitrary outer interactions.

## 3. Local cofactor/pivotal-family theorem

Let B_1,...,B_l partition [r] with |B_j|<=t. For each block j, let K_j>=1 be an upper bound on the number of distinct cofactors g(z, x_outside) as the outside assignment varies (viewed as Boolean functions of z on B_j). A weaker sufficient definition of K_j is the maximum, over local inputs z, of the number of distinct sets of pivotal absent coordinates in B_j possible as the outside assignment varies. The latter is no larger than the cofactor count. Then
  E_P g-E_N g <= O((1+sum_j log(K_j+1))/r).                (2)
There is no size, depth or monotone-circuit requirement beyond g itself being monotone. Log base is immaterial.

Proof. Fix a block B_j and temporarily use uniform u and fixed p. Since |B_j|<=t, the full joint law of mask and independent thinning bits on B_j is product across coordinates. Conditional on the selected pattern z=X intersect B_j, for each absent coordinate i in B_j independently,
  Pr[i in O_u | z]=1/(2-p)<=2/3,
  Pr[i in A_u(X) | z]=(1-p)/(2-p)>=1/3.
For i absent put Z_i=1 on O_u and Z_i=-4 on A_u(X). Take lambda=ln(5/4). Conditional on z, E exp(lambda Z_i) <= (2/3)(5/4)+(1/3)(4/5)^4 <1.

For ANY fixed possible pivotal set S in the absent coordinates, independence gives
  E[exp(lambda sum_{i in S} Z_i)|z]<=1.
The sets S may be computed with arbitrary complexity from z, but their family is fixed by z and g, before conditioning on the outside input. Let D_j be the maximum of zero and the sums over all K_j(z)<=K_j possible pivotal sets. Since exp(lambda D_j) is at most 1 plus the sum of the individual exponentials, Jensen's inequality gives
  E[D_j|z] <= lambda^(-1) ln(1+K_j(z)).
Thus the unconditional expectation under uniform u is <=O(log(1+K_j)); it is at most twice that under the actual u law. This does not require independence between blocks or between the chosen actual pivotal set and the hidden mask. Even an outside assignment determined adversarially by the entire sample must choose one of the sets already included in the maximum.

For the ACTUAL pivotal set of g in B_j, the definition of D_j implies
  sum_{e in B_j intersect O_u} D_e g(X)
    <= 4 sum_{i in B_j intersect A_u(X)} D_i g(X)+D_j.
Sum over j; divide by |O_u|>=r/3, integrate the inside derivative as in Section 1, and condition on success. This proves (2). QED.

The same proof yields the more refined bound with sum_j E_uniform-u,p[ln(1+K_j(X intersect B_j))] in place of sum_j ln(1+K_j). We do not need K_j(z) to be computable. This is an expected local interface bound rather than an entropy bound on arbitrary adaptive transcripts.

Consequences:
 - If the outside-to-block deterministic one-way communication complexity of evaluating g is at most c_j bits, then the cofactor count is at most 2^{c_j}, giving O((1+l+sum c_j)/r). This statement is nonuniform: protocols may be arbitrary and c_j bounds the number of possible messages via a fixed-length encoding (variable-length messages of length <=c_j lose at most one bit).
 - If g is any monotone composition of local encoders E_j(x_Bj) with b_j output bits, disjoint input blocks, then K_j<=2^{2^{b_j}} since a fixed outside input specifies a Boolean function of those b_j bits. Consequently discrepancy <=O((1+sum_j 2^{b_j})/r). The outer computation may have arbitrary depth and size, and the encoders may themselves be arbitrarily hard. For a fixed number of blocks of size <=t (possible since t=Theta(r)) with b_j=O(log log log r), this reaches the B discrepancy scale. This is not just a union bound on the number of gates in a given circuit.
 - No universal small-cofactor decomposition theorem for all polynomial-size monotone circuits is asserted. For example take g=OR of x_i AND x_j over edges of a fixed bounded-degree edge-expander. For any block B of size <=r/2, its crossing edges contain an induced matching of size Omega(|B|): use the expansion bound, greedily pick crossing edges, and discard all crossing edges touching or adjacent to either endpoint (constant cost per chosen edge). On local input z=0, choose an arbitrary subset of the matching's outside endpoints and set all other outside bits to zero. The selected outside endpoints are independent, so g=0; each matched inside endpoint is pivotal iff its outside partner is selected. This gives at least 2^{Omega(|B|)} distinct pivotal sets and cofactors. Thus for EVERY partition into blocks of size <=t<=r/2, worst-case sum log K_j=Omega(r), although this g has linear-size depth-two monotone circuit. This is only a negative control on the worst-case structural criterion, NOT a counterexample to the witness, and it does not exclude a better expected K_j(z) estimate. The function is covered by the earlier shallow-circuit theorem. The expander fact used here is standard existence of constant-degree edge expanders; the induced matching argument is given explicitly.

## 4. Minor-preserving pseudorandom matrix completion

We next prove a constructive *existence* transfer that separates two previously incompatible goals: a global witness with linear rank and column independence, and an actual inherited unrestricted lower bound. The round-22 single Toeplitz matrix has not been shown to have a strong ordinary monotone lower bound by the earlier coding theorem (its d/(k sqrt(t)) parameter is too small). We will build a different matrix, with Toeplitz blocks, retaining all the global witness hypotheses and containing any chosen hard matroid as a minor.

Theorem. Let A be any full-row-rank q by m binary matrix, 1<=q<=m. There exists a binary matrix M with R=4096m columns and K=q+m rows, such that:
 (a) M has full row rank, and every nonzero row combination has weight between 3R/8 and 5R/8;
 (b) every set of at most floor(R/2^20) columns is independent;
 (c) A is a contraction-deletion minor of M;
 (d) given A, M can be specified by at most R+2m additional bits, via two Toeplitz blocks.
The assertion is nonuniform existence; an efficient procedure to find good seeds is NOT claimed.

Proof. Let L=R-2m=4094m. Choose independent random Toeplitz matrices C of shape m by m and F of shape K by L. Partition F into its first q and last m rows, F_1 and F_2. Define
  M = [ A   F_1   0_{q x m} ;
        C   F_2   I_m       ].
Use the standard round-22 triangular Toeplitz lemma: for a nonzero vector multiplying on either side, the resulting vector is uniform over the corresponding output space. The seed lengths are 2m-1 and K+L-1<=R-1, respectively. Thus the description bound follows.

For a fixed nonzero row coefficient vector u of length K, u^T F is uniform on F_2^L. By Hoeffding its weight belongs to [7L/16,9L/16] except with probability <=2 exp(-L/128). Union bound over 2^K<=2^{2m} row combinations gives failure probability exp(-Omega(m)). Since the remaining 2m coordinates have weights in [0,2m], the total row weight lies in [3R/8,5R/8] whenever the filler word lies in the stated interval. This also proves full row rank.

For a fixed nonzero vector of column coefficients (v,z,w) in F_2^m x F_2^L x F_2^m with total weight <=floor(R/2^20), there are three cases:
 - If z!=0, Fz is uniform on F_2^K even after conditioning on C. Thus probability M(v,z,w)=0 is 2^-K <=2^-m.
 - If z=0 and v!=0, Cv is uniform on F_2^m. The bottom-row condition Cv+w=0 has probability 2^-m, and the top-row condition Av=0 can only decrease the probability.
 - If z=v=0, then w!=0 and the identity block makes a dependency impossible.
The number of candidate vectors is at most 2^{R H_2(2^-20)} (standard entropy bound for binomial sums). By H_2(x)<=x log_2(e/x), R H_2(2^-20) <= (20+log_2 e)m/256 < m/10. Union bound gives failure probability exp(-Omega(m)). Hence properties (a) and (b) hold simultaneously with probability 1-o(1), for EVERY fixed A; no probability assumption on A or independence of its columns is needed.

The last m columns are independent standard basis vectors of the bottom m-dimensional subspace. Contract all of them, then delete the L filler columns. The quotient map to the top q coordinates sends the first m columns exactly to A, and these span by the full rank of A. This proves (c), and QED.

For any such M, distinct nonzero u,v satisfy |H_u intersect O_v|>=R/16 by the same three-weight calculation as round 22. Since K<=2m=R/2048 and p>=1/4, union bound on extra annihilators gives failure of X spanning ker(u) at most 2^K exp(-R/64)=exp(-Omega(R)). The global critical-edge witness is therefore well-defined and meets all hypotheses of Sections 1-3 and the preceding shallow, group-weight, ordered and adaptive-order estimates. Rho is an absolute fixed constant after floors. This is true even though contracting the basis can reveal arbitrarily short dependencies in the original minor: the high independence applies to the FULL matrix, not its minors.

## 5. Uniform P family with both an inherited negation lower bound and a global witness

For arbitrary A, the preceding existence theorem by itself does not guarantee a uniformly evaluable family at length O(m), since A may require Theta(m^2) bits to describe. Use a short-description family, in particular the hard direct sums of the round-18 random binary code. Specifically choose A of data length m as a block diagonal repetition of a good k0 by r0 binary code matrix from that note, padding with zero columns. Its rank q<=m, and its shared core matrix description k0*r0=polylog(m)=o(m) bits. The format, block sizes and rank target q are computable uniformly. For each large m a full-rank good core exists by the prior random-code theorem. The fixed-description restriction A satisfies, for the slow computable H used there,
  L_T(h_A)>=m^{omega(1)}
  for T<=log_2 m-3log_2 log_2 m-4log_2 log_2 log_2 m
                   -3log_2 H(m)-O(1).
This is the actual fixed-matrix AND restriction of the round-18 result, using R258 by duality. We use it as an established premise, not a fresh coding lower bound.

At final input length n, set m=floor(n/16384), R=4096m. Allocate the R data bits and dual-rail pairs for all matrix description bits: at most m bits for A (eventually) and at most R+2m for the Toeplitz seeds. The total used input length is <=3R+6m<=n for sufficiently large n. Ignore surplus bits; define finitely many small lengths separately. Use the same dual-rail completion as round 18/22: accept contradictory descriptions, reject incomplete contradiction-free descriptions, and on complete valid descriptions evaluate [rank(M selected by data)=K]. This is a uniform monotone P function, since the description determines a matrix by copying seed entries and rank is polynomial-time; the evaluator never searches for hard seeds. Even descriptions for which A is not full row rank are handled by the same formula. No NC1 depth claim for the full global rank computation is made.

Choose a good hard A and good independent Toeplitz seeds as in Section 4; fix the description bits to these constants and any ignored padding to zero. The global witness applies on the R=Theta(n) data variables. Independently, fixing all basis-column variables to one and all filler-column variables to zero restricts this rank function exactly to h_A on its m data variables. Restricting any negation-limited circuit cannot increase its size or NOT count. Since log m=log n-O(1), the inherited lower bound for the new uniform P family is
  L_T >= n^{omega(1)}
  for T<=log n-3log log n-4log log log n-3log H(m)-O(1).
For example H(m)=ceil(log(log log m+1)) eventually gives extra deficit 3log log log log n+O(1), as in round 18. This is NOT a better numerical budget. Its new content is that one and the same uniform monotone P family has an unconditional known unrestricted negation-budget lower bound and a genuinely global critical-edge law with linear-rank, linear-independence geometry. It avoids claiming a hard unrestricted bound from the restricted witness alone.

This lifting also works for an arbitrary fixed binary matroid and its existing circuit lower bounds with constant-factor data overhead. For uniform P and linear total input length, either A must be computable from the length or have a uniformly interpretable O(m)-bit description (or similar constant-factor bound with enlarged final-input constant). Do not claim uniformity for completely arbitrary matrices of quadratic description cost.

## 6. What remains open, next action, and literature

The single Toeplitz witness of round 22 survives the fixed-probe tests established here. The new block-Toeplitz completion is an ALTERNATIVE candidate, not a proof that the original single Toeplitz matrix contains the hard minor. Neither candidate has a proved B-scale upper bound on discrepancy against the entire polynomial-size monotone circuit class. No counterexample at that scale was found this round. The cofactor theorem is an actual conditional structural result, not a universal circuit decomposition: the expander example explains why worst-case local interface counts cannot simply replace circuit size. The inherited lower bound of Section 5 is the existing coefficient 3, not an improvement or evidence of a full-class sensitivity theorem. Task B remains OPEN; task C not initiated. No numerical experiments, Lean formalization or independent human review claimed.

Next prioritize genuine unrestricted global test analysis, in particular small monotone circuits that combine many probe strips without saturating on negative samples. The expected (rather than worst-case) local pivotal-family bound can be used to analyze such compositions if a new quantitative gate-structure lemma is available; no such lemma is currently proved. Avoid optimizing constant factors or repeatedly widening restricted classes and treating that as B progress.

Literature checked this round: Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff, Negations are powerful even in small depth, arXiv:2512.19515v1, Theorem 4.3 and Definition 4.7 (HTML inspected), https://arxiv.org/html/2512.19515v1 ; their sparse-positive/full-hyperplane approximation theorem does not directly bound dense critical-edge increments. Kardeş ECCC TR26-354, https://eccc.weizmann.ac.il/report/2026/354/ ; Derandomized Sunflowers and Radical Lower Bounds, ECCC TR26-220 / arXiv:2611.23109, https://eccc.weizmann.ac.il/report/2026/220/ (search records checked; no stronger theorem used). The AC0 and matching premises are exactly those of rounds 20-22, rather than a new independence-fooling theorem. Beta integral, conditional product law, Chernoff bounds, and binary matroid contraction by an identity block are elementary; the combined fixed-probe, local-cofactor, and minor-preserving completion statements are proved above. No exhaustive academic priority claim.

## Auditor revision (2026-12-15, second AI audit, run 253)

Scope: whole file read line by line; Sections 1 to 5 audited step by step with tests (audits/scripts/audit_probe_robustness_minor_completion_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION_CHATGPT.md). Not audited: the limited-independence theorem for AC0 used in alternative (ii) of Section 2 (imported; paper not opened), the round-18 lower bound quoted in Section 5 and its premises, Section 6. Interfaces reread: round 21 (prefix-deficit lemma, scan matching), round 18 (definition of h_M and of the hard family). No statement of the note was changed.

Verdict: second AI audit: no gap found. Alternative (ii) of Section 2 is conditional on the imported AC0 theorem; Section 5 is conditional on round 18. No GAP, no ERROR, seven MINOR.

1. MINOR, Section 1: "every t>=rho r columns independent" is read as: every set of at most t columns is independent, where t >= rho r.
2. MINOR, Sections 1, 2, 4: the integrated inside pivotal count is at most 3 (4 is stated). The letter q is the number of dominance chains in (1), q0 the sample size in the large-probe proof, and from Section 4 on the number of rows of A.
3. MINOR, Section 2, shallow case: with the thinning bits fixed, h_z is a function of the remaining mask bits, which enter negated (X_i = thin_i AND NOT mask_i). The imported theorem is for general AC0 circuits, so this is covered; size and depth do not increase.
4. MINOR, Section 2, large probes: the Chebyshev step needs q0 >= 32. The bound proved is 16 (w+1)/m + 4 exp(-q0/32) before the factor 1/(1-delta).
5. MINOR, Section 4 (b): floor(R/2^20) = floor(m/256), so (b), and with it the nonzero-column hypothesis of Section 1, has content only for m >= 256.
6. MINOR, Section 4, last paragraph: the step used is Pr[X misses H_u cap O_v] <= (3/4)^(R/16) <= exp(-R/64), since ln(4/3)/16 = 0.01798 > 1/64.
7. MINOR, Section 5: for A a block-diagonal repetition of the round-18 core M0 (zero columns ignored), the spanning predicate h_A is the AND over the blocks of h_M0, which is the function bounded in round 18, Section 3; the number of blocks floor(m/r0) plays the role of N there.
