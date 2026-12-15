# Conditional pivotal information and adaptive-query amortization for the global hyperplane witness

Author session: ChatGPT, round 27, 2026-12-06.
Status: PROVED the conditional-mutual-information inequality proposed in round 26; strengthened it to a selected-coordinate KL bound quantitatively equivalent to the scaled discrepancy (up to additive constants); proved adaptive raw-query and approximate-pivotal-set corollaries, and a concrete linear-information counterexample to charging all intermediate gate states. No full-class bound or unrestricted sprinkling approximation proved or refuted. No improved NOT budget. Main registry 07bb209fa52620705fcc529ce712b492e16dba8c, round-26 note aba0f43fac463823497569e2e1b75a721baf4d14, round-23 note 27d0584ebbd6a78488d8270b159770162f2a8779. Reuse their fixed matrix, column independence, success estimate, local posterior product law, and integrated inside sensitivity. No concurrent file edits or numeric theorem ID assigned.

## 1. Auxiliary law, exact size-bias cancellation, and normalization

Fix either good linear-rank matrix from rounds 22-23 with r=Theta(n) free data coordinates, row rank k<=r/1000, every t>=rho*r columns independent, rho>0 fixed, every nonzero row combination of weight in [3r/8,5r/8], and any distinct nonzero u,v satisfying |H_u intersect O_v|>=r/16. Seed and padding inputs are fixed constants. Let U_i=u M_i in {0,1}; H_u consists of U_i=0, O_u of U_i=1. Use the auxiliary law R: u uniform on the ENTIRE row space F_2^k, including zero, p independent uniform on [1/4,1/2], and X independently p-thinned from H_u. For a monotone test g, let
  D_i= g(X+i)-g(X) in {0,1}, S={i:D_i=1},
  A=E_R sum_{i in S} U_i,
  B=E_R sum_{i in S} (1-U_i).
In particular D_i=0 if X_i=1, so the latter count includes only available inside coordinates.

The unconditioned critical-edge law Q0 used before success conditioning samples e uniformly, u uniformly subject to U_e=1, p as above, X as above, Y=X+e. Its (u,p,X) marginal relative to R has density 2|O_u|/r, and e given u is uniform in O_u. Consequently size bias cancels EXACTLY:
  d0(g)=E_Q0[g(Y)-g(X)] = (2/r) A.                       (1)
There is no division by zero at u=0: the density is zero and the outside count is zero. This exact identity is stronger than using separate constant-factor changes of measure.

The derivative integral for fixed u gives
  E_R[sum_{i in S}(1-U_i)|u,p] = (1-p) F_u'(p),
  F_u(p)=E[g(X)|u,p].
Since F_u is monotone and in [0,1], integrating p with density 4 gives B<=4, uniformly even including u=0. Thus
  E_R |S|=A+B<=r d0(g)/2+4.                              (2)
Let Q be the success-conditioned law and d(g) its discrepancy. The uniform failure bound delta=exp(-Omega(r)) gives
  (1-delta)d(g)<=d0(g)<=d(g)+delta.
All information quantities below are computed under R, NOT Q. Conditioning on rank success could destroy the exact local independence needed for the argument; we never apply the independent posterior formula directly under Q. Natural logarithms and information in nats are used unless specified otherwise.

## 2. A selected-coordinate information theorem

Choose ANY partition of [r] into blocks B_j of size at most t (singletons are allowed). For a block V, write Z=(X_V,p), S_V=S intersect V. Given Z=z, the hidden masks U_V are independent: on a selected coordinate U_i=0 deterministically, and on an absent coordinate
  q0(p)=Pr_R[U_i=1 | Z=z]=1/(2-p) in [4/7,2/3].
This follows because before conditioning the mask bits on V are independent fair bits, and each is independently thinned with probability p when zero. Define for each i in V with z_i=0
  alpha_i(z)=Pr_R[D_i=1|Z=z],
  q_i(z)=Pr_R[U_i=1|Z=z,D_i=1].
Use the convention that all terms with alpha_i=0 vanish. Selected coordinates z_i=1 also contribute zero. Define the nonnegative charge
  K_V=E_Z sum_{i in V:z_i=0} alpha_i(z)
                 KL(Ber(q_i(z)) || Ber(q0(p))),
  K=sum_V K_V.                                          (3)
This charges only the posterior of a coordinate CONDITIONAL ON its being pivotal, weighted by how often that happens. It ignores the posterior when not pivotal and does not charge the entropy of whole gate transcripts.

Theorem. For lambda=ln(5/4), on this law
  d(g) <= [32+2K/lambda]/[r(1-delta)],                   (4)
  K <= ln(3) (r(d(g)+delta)/2+4),                        (5)
  K <= sum_V I_R(S_V;U_V | X_V,p).                        (6)
In particular (4)+(6) prove the proposed round-26 conditional-information inequality. The KL charge K itself is quantitatively equivalent to r*d(g) up to constant factors and additive O(1), for EVERY allowed partition. Thus bounding K by polyloglog(r) for all polynomial-size monotone tests is equivalent to the full discrepancy conjecture for the current witness, with the same uniform exponent/quantifiers. This equivalence is a precise reformulation, not a proof that K is small.

Proof of (4). For any q0 in the stated range,
  E_{U~Ber(q0)} exp(lambda(5U-4))
   =q0*(5/4)+(1-q0)*(4/5)^4
   <=(2/3)*(5/4)+(1/3)*(4/5)^4 = m0<1.
For any q, the elementary KL variational inequality yields
  lambda(5q-4) <= KL(Ber(q)||Ber(q0)) + ln m0.
For completeness this is KL(P||Q)>=E_P f-ln E_Q exp(f), obtained by nonnegativity of KL relative to the exponentially tilted Q law. Apply the inequality to q_i(z), multiply by alpha_i, sum and average. The left-hand side is lambda(A-4B). Hence
  lambda(A-4B) <= K + ln(m0)(A+B) <= K.                 (7)
This even gives a negative slack proportional to the expected total pivotal count. Using B<=4 and (1) gives (4) with the displayed constants. No absolute endpoint approximation or sum over circuit gates occurs.

Proof of (5). For any q in [0,1] and q0 in [4/7,2/3], binary KL is at most ln(3), by convexity in q or by dropping the nonnegative entropy of Ber(q). Thus K<=ln(3) E_R|S|. Apply (2) and d0<=d+delta.

Proof of (6). Fix Z=z. Conditional independence implies
  I(S_V;U_V|Z=z)
   = H(U_V|Z=z)-H(U_V|S_V,Z=z)
   >= sum_{i in V} I(S_V;U_i|Z=z)
   >= sum_{i in V} I(D_i;U_i|Z=z)
   >= sum_{i:z_i=0} alpha_i KL(Ber(q_i)||Ber(q0)).
The first inequality uses subadditivity of conditional entropy, the second data processing since D_i is membership in S_V, and the third expands mutual information over D_i and discards the nonnegative nonpivotal posterior contribution. Average and sum. QED.

An alternate direct derivation of (4) with the full mutual information is to compare the joint law of (S_V,U_V)|Z against the product of its marginals. Under the product law, the exponential moment of lambda*sum_{i in S_V}(5U_i-4) is <=1, by the conditional product law for U_V. The relative entropy of the two laws is exactly I(S_V;U_V|Z). Applying the same variational inequality gives the charge directly; (3)-(6) are stronger because they discard irrelevant correlations and the nonpivotal part.

Consequence: if D_i=1 has positive probability for a uniformly chosen data coordinate under R, the probability it is inside, conditional on being pivotal, is
  B/(A+B) <= min(1,4/A) = min(1,8/(r*d0(g))).
So any hypothetical counterexample with r*d(g) growing must select a large expected number of pivotal coordinates and nearly all selected pivots must lie outside the hidden hyperplane (in this averaged, size-weighted sense). This does NOT assert that every sample has many such pivots, or an efficiently recoverable whole mask.

## 3. Adaptive raw-query criterion: independence survives the first t-|V| distinct queries

Fix a block V, |V|<=t. Suppose an algorithm, given X_V and p, computes the actual set S_V by adaptively querying coordinates of X outside V. It may use a public random seed R0 independent of the auxiliary law; for every sample and seed its output is correct (or use the approximate result below). Let L_V count distinct outside coordinates queried, excluding repeated queries whose answers are already available. No limitation on internal computation or knowledge of M is imposed. Put T=t-|V|.

Theorem:
  I_R(S_V;U_V|X_V,p) <= ln(2) E_R[(L_V-T)_+].            (8)
If randomized, the expectation includes the seed. Hence
  d(g) <= O((1+sum_V E[(L_V-t+|V|)_+])/r).               (9)
For example a constant number of blocks each of size <=t/2, whose pivotal sets are computed with at most t-|V| outside queries, gives O(1/r) discrepancy; allowing total expected excess polyloglog(r) gives the B scale. Such a partition exists with O(1/rho) blocks, but the existence of the required algorithms for all polynomial-size monotone circuits is NOT established.

Proof. Condition on X_V,p and R0. For any fixed sequence of <=T distinct outside coordinate indices, the mask and thinning bits on that sequence and V have independent joint law across all coordinates, because the union has size <=t. In particular its outside observations are independent of U_V given X_V,p. This statement extends to adaptive queries: any fixed feasible transcript of length <=T specifies its queried indices deterministically from earlier answers, and its probability given U_V,X_V,p is the probability of the specified fixed list of answers. By the product law this probability is independent of U_V. The same argument includes stopping decisions, which are deterministic from the previous transcript and conditioned seed. Therefore the first T query answers, padded by a deterministic STOP symbol if the algorithm has halted, carry zero conditional mutual information about U_V.

Now use the conditional chain rule on the remaining answer slots, up to r-|V|. Query indices and stop decisions are deterministic functions of the preceding answers, local data and seed, so they do not add additional information. At step j>T the conditional entropy of the next answer, given all previous history and the local data/seed, is zero if halted, and at most ln 2 otherwise (a binary answer). Its expected conditional information contribution is at most ln(2) Pr[L_V>=j]. Sum to obtain ln(2) E[(L_V-T)_+]. Data processing from the transcript to S_V, and averaging the independent seed, proves (8). More explicitly I(U_V;S_V|Z)<=I(U_V;S_V,R0|Z)=I(U_V;S_V|Z,R0) averaged over seeds because I(U_V;R0|Z)=0. Combine with (4),(6) for (9). QED.

This result uses raw bit queries. It is not valid to treat a query of an arbitrary previously computed gate as revealing only ONE coordinate for the first T independence argument. Even a single gate can depend on many raw bits. Also a small gate count is not by itself a guarantee of small L_V. The theorem identifies a concrete adaptive-access sufficient condition, not an unrestricted gatewise amortization.

## 4. Approximate pivotal-set reconstruction and a distortion-aware charge

An algorithm need not exactly compute S_V. Let it output an arbitrary set Shat_V of absent coordinates in V (it may be randomized or depend on the entire sample). Define
  E_edit=sum_V E_R |S_V symmetric_difference Shat_V|,
  I_hat=sum_V I_R(Shat_V;U_V|X_V,p).
Then
  d(g) <= [32+2 I_hat/lambda+8 E_edit]/[r(1-delta)].      (10)
The same bound holds with the selected-coordinate KL charge K_hat of Shat instead of I_hat, by the proof of Section 2, now applied to the membership indicators of Shat. This is an actual relaxation permitting approximate joint sensitive sets, not an absolute approximation of g on the endpoints.

Proof. Write W(U,T')=sum_{i in T'}(5U_i-4). Changing one membership changes W by at most 4 in absolute value. Therefore
  A-4B = E_R W(U,S)
       <= sum_V E_R W(U,Shat_V)+4 E_edit.
The conditional product/exponential moment argument yields E_R W(U,Shat_V)<=I_R(Shat_V;U_V|X_V,p)/lambda (or the smaller K_hat/lambda), independently of whether Shat actually is the pivotal set of a monotone function. Use B<=4 for the ORIGINAL g, so no derivative bound on the approximant is required. Apply (1) and success conditioning. QED.

In particular if Shat_V is generated from at most t-|V| adaptive raw queries, its information charge is zero by Section 3, and its expected edit error is all that needs to be controlled. If it uses additional queries, (8) applies to Shat instead of S. This gives the sufficient condition
  sum_V [E|S_V symmetric_difference Shat_V| +
         E(L_V-t+|V|)_+] <= polyloglog(r).
It charges the final pivotal set at the block level, not the missing original pivots of all intermediate gates (which round 25 showed may sum to near one already at the input layer in edge probability). No construction of such a reconstruction for arbitrary small monotone circuits is proved.

## 5. Concrete obstruction: charging all intermediate gate states is too expensive

The complete internal-gate transcript of a small monotone circuit may reveal a linear number of hidden mask bits EVEN WHEN its actual final discrepancy is zero. We prove this on the same auxiliary law R, not on a different distribution.

Let V be a fixed block of m=floor(min(t/2,r/32)) coordinates, m=Theta(r). The outside data X_[r]\V determines the full hidden linear functional u with probability 1-exp(-Omega(r)). Indeed, if u!=0, for every v distinct from 0,u, at least r/16-m>=r/32 outside columns are annihilated by u but not v. The p-thinned outside data misses all those columns with probability <=exp(-r/128). Union over <=2^k v, using k<=r/1000, still gives exponentially small failure. Thus selected outside columns span ker(u) and their unique nonzero annihilator recovers u. If u=0, selected outside columns span the entire row space except with exponentially small probability by the same argument: each nonzero v has at least 3r/8-m outside nonorthogonal columns. A decoder returns zero on full rank and the unique nonzero annihilator on rank k-1, and arbitrary values otherwise.

Consequently U_V is decodable from X_out with exponentially small error eta. The elementary Fano bound gives
  H(U_V | X_out,X_V,p) <= h2(eta)+eta*m*ln 2=o(1)
(with h2 in nats). On the other hand the local posterior product law gives
  H(U_V|X_V,p)=m E_p[(1-p/2) h2(1/(2-p))]=Theta(m).
Hence
  I_R(X_out;U_V|X_V,p)=Theta(r).                         (11)

Now take the linear-size monotone circuit g(x)=AND_{i=1}^r x_i, with an explicit copy gate x_i AND x_i on each input, followed by a binary AND tree. All copy gates feed the actual output, and their state transcript contains X_out. Equation (11) shows that charging the entire internal transcript, or summing conditional information across all copy-gate observations, can cost Theta(r) on this circuit. Yet under the actual critical-edge law Q, every X is contained in H_u for nonzero u and |H_u|<=5r/8. Both X and Y have weight <r for large r. Thus g(X)=g(Y)=0 deterministically, so d(g)=0 and S is empty on every actual sampled lower endpoint. Under R, the only exception could involve u=0 and nearly full X, an exponentially small event. This is not a counterexample to a small information bound for FINAL pivotal sets or to the sprinkling conjecture. It is a counterexample to the universal claim that the whole intermediate gate transcript of a small monotone circuit leaks little hidden-mask information. It shows why an information-theoretic gate induction must use output relevance or some other cancellation.

## 6. Exact gatewise set algebra and remaining gap

For each gate v at a fixed lower input X, let T_v={i:g_v(X+i)=1}. Its full pair behavior is represented by the ordinary gate value g_v(X) and this set. At an AND gate T_v=T_a intersect T_b, at an OR gate T_v=T_a union T_b. An input x_i has T_v=[r] if X_i=1 and {i} otherwise. At the output, S=T_out when g(X)=0 and S=empty when g(X)=1. These identities are exact and work for DAG fan-out. They keep the stable states omitted by the failed scalar gate induction of round 25.

They do not give a small-information invariant: data processing bounds the information in a union/intersection by that in its joint input sets, but iterating can charge the whole transcript and loses the relevance effect demonstrated in Section 5. A valid next target is an output-relevance-weighted compression theorem for these set operations, or a construction of low-extra-query, low-edit reconstruction of the actual final pivotal sets as in (10). No universal such theorem has been proved. The equivalence (4)-(5) also means that merely relabeling the full conjecture as a small selected-coordinate information charge is not substantive progress towards B without proving a bound from circuit structure.

For small-treewidth circuits, the round-26 separator bound already gives the desired discrepancy scale; (6) recovers the earlier cofactor-count argument whenever the actual local S_V is determined by a finite outside cofactor index, since I<=H(S_V|X_V,p)<=ln K_V. This is consistency with existing results, not a claim of a new unrestricted lower bound. The requested narrow-probe approximation lemma remains OPEN, not refuted. No counterexample to full-class Toeplitz discrepancy was obtained, and no new unrestricted NOT budget. Task C not initiated.

Literature: the KL variational bound and its information-theoretic use for adaptively selected statistics are standard, e.g. Russo and Zou, Controlling Bias in Adaptive Data Analysis Using Information Theory, AISTATS 2016, https://proceedings.mlr.press/v51/russo16.html ; Xu and Raginsky, Information-theoretic analysis of generalization capability of learning algorithms, NeurIPS 2017, https://arxiv.org/abs/1705.07809 (search records checked this round). We use elementary conditional relative entropy, entropy subadditivity, and Fano; no new general information-theory theorem is claimed. The exact size-bias cancellation, selected-coordinate charge and application to this particular hyperplane law, and the adaptive-query and edit-cost criteria are proved here. Academic priority not exhaustively checked. No independent Lean/human review or numerical experiment claimed.

## Auditor revision (2026-12-15, second AI audit, run 250)

Scope: whole file read line by line; Sections 1 to 5 and the set algebra of Section 6 audited step by step with exact tests (audits/scripts/audit_conditional_pivotal_information_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md). Not audited: the existence and properties of the round-22/23 matrices (hypotheses here), the round-26 note, the phrases about the full conjecture and the B scale, the literature references. No statement of the note was changed.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR.

1. MINOR, Section 1: the integral gives B <= 3 (the factor 1-p is at most 3/4 on [1/4,1/2]); B <= 4 is true, and (4), (10) hold as stated (they would hold with 24 in place of 32).
2. MINOR, Section 3: explicit form of (9): d(g) <= [32 + (2 ln 2/lambda) sum_V E(L_V-t+|V|)_+]/[r(1-delta)], with 2 ln 2/lambda = 6.21.
3. MINOR, Section 1: the property |H_u intersect O_v| >= r/16 is a consequence of the weight hypothesis, since |H_u intersect O_v| = (|O_v| - |O_u| + |O_(u+v)|)/2 >= (3r/8 - 5r/8 + 3r/8)/2.
4. MINOR, Section 5: the exceptional event under R (S nonempty for the AND circuit) requires u = 0 and |X| = r-1 and has probability at most r 2^-(r-1); no lower bound on k is needed.
5. MINOR, Section 6: K_V denotes a cofactor count there and the block charge in (3).
