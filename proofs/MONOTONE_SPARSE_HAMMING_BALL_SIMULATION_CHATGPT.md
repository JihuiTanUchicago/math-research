# Sparse monotone simulation, two-sided Hamming balls, and the adaptive sparse-growth barrier

Author session: ChatGPT, round 15, 2026-12-06.
Status: two simulation theorems proved, plus a conditional barrier for the specific low-cost adaptive construction of round 14. No new near-Fischer lower bound. B remains open. Read registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0 and round-14 note abfb94f14882794ea4e25969f777fcac783ea269. No concurrent files overwritten, no numerical theorem ID assigned. Proceed without external review as a prerequisite.

## 1. General sparse monotone simulation

Theorem. Let f be a monotone Boolean function on n inputs, computed by an AND2/OR2/NOT circuit of size u. For any integer 1<=D<=n, the function
  g_D(x)=f(x) OR [|x|>D]
has monotone circuit size
  O(e^D (D log(n+1)+1) * (n+2^D(u+D+1))).
In particular this is 2^{O(D)} poly(n,u) with an absolute fixed polynomial. The construction works even if the original circuit is correct only on the inputs of weight <=D, provided the desired labels there are monotone on that truncated cube. No symmetry of f is required.

Proof. Compute both polarities of each gate of the original circuit by De Morgan dual rails, obtaining an O(u+1)-gate AND/OR circuit C on the 2n positive and negative input literals. (Input wires and constants are free; charging O(n) also suffices.)

Choose a family H of maps h:[n]->[D] such that each subset of <=D coordinates is injectively colored by some h. A random map is injective on any fixed a-set, a<=D, with probability (D)_a/D^a >= a!/a^a >= e^{-D} (empty set trivial). There are at most (n+1)^D such subsets. Independent sampling and a union bound give a nonuniform family of O(e^D(D log(n+1)+1)) maps. For the empty-coordinate case use one empty map. This is the standard color-coding/perfect-hash argument.

For each h, write B_j={i:h(i)=j}. Define monotone occupancy and collision tests
  O_j=OR_{i in B_j} x_i,
  C_h=OR_j [sum_{i in B_j} x_i>=2].
All have O(n+D) total gates, using running occupancy and collision bits per color. For every i also compute
  P_i=OR_{l in B_{h(i)}, l!=i} x_l.
All P_i can be computed with O(n+D) gates via prefix and suffix ORs in each color.

For every S subset [D], construct C_{h,S} by substituting for x_i, NOT x_i in C:
  if h(i) in S: x_i, P_i;
  otherwise: 0, 1.
Use the monotone gate
  T_h=C_h OR OR_{S subset [D]} ((AND_{j in S} O_j) AND C_{h,S}).
Empty OR/AND have their conventional constant values. The final circuit is
  T=AND_{h in H} T_h.

If |x|>D, every coloring has a collision, so T=1. If |x|<=D and f(x)=1, each coloring either collides (T_h=1) or is injective on the support of x. For an injective coloring choose S exactly the occupied colors. Every retained color then has exactly one active coordinate, so P_i=NOT x_i on that color, and C_{h,S}=f(x)=1. Thus T=1. If |x|<=D and f(x)=0, choose a coloring injective on the support. For any S with all selected colors occupied, the substituted literal pairs are the actual literals of the vector x' obtained by retaining only those colors of x. Since x'<=x and both have weight <=D, monotonicity on the promise gives f(x')=0. All other S fail their occupancy gate; C_h=0. Hence T_h=0 and T=0. This proves exact equality.

Cost: per coloring O(n+D) for occupancy, collision and pseudo-complements, and O(2^D(u+D+1)) for the copies and subset guards. Multiply by the family size and add the final AND. As D<=n this is the claimed bound. If D=0 the answer is f(0) OR [|x|>0], trivial. QED.

Important detail: simulating the circuit on guessed occupied colors WITHOUT the occupancy guards would be unsound, since pseudo-complements on an empty color are not correct. Taking an OR rather than an AND across all colorings would also be unsound, because a colliding map is forced to accept. Both issues are addressed explicitly. [Auditor note, 2026-12-15, second AI audit, run 246: the first of these two remarks is false, although harmless. Without the occupancy guards the construction computes the same function: an empty selected colour receives the pair (0,0), which is below the pair (0,1) of the unselected case, so the unguarded copy is dominated by a guarded one. The guards may be kept. See the Auditor revision at the end.] No need to compute the hash family uniformly for a nonuniform circuit upper bound.

The theorem has a stronger parameter-preserving interpretation. If the input is partitioned into A,B and sparsity is required only in A, we may leave the B positive and negative literals untouched throughout. The same construction uses only positive A literals and both B polarities at its input, and computes
  H(A,B)=f(A,B) OR [|A|>D]
with the same size bound. For fixed B, the proof uses only monotonicity in A. H is monotone in all bits if f is. This is useful in Section 2.

## 2. Two-sided Hamming-ball monotone simulation

Theorem. Let f be monotone with general size u, and fix any anchor a in {0,1}^n, including an arbitrary asymmetric graph. Split coordinates into A={i:a_i=0}, B={i:a_i=1}. Write d_+(x)=|x_A| and d_-(x)=|B|-|x_B|. For any D_+,D_- >=0 there is an exact monotone circuit for
  Q(x) = [d_-(x)<=D_-] AND ( f(x) OR [d_+(x)>D_+] )
of size 2^{O(D_++D_-)} poly(n,u), with an absolute polynomial. The statement is for D_+,D_-<=n; larger values can be clipped. In particular Q agrees with f on the entire Hamming ball |x-a|<=D whenever D_+=D_-=D. If f has polynomial general size and D=O(log n), this is a polynomial monotone separator on the ball. The exact Q outside the ball is merely a convenient monotone completion.

Proof. First apply Section 1 to A, leaving B literals as free dual rails, obtaining an AND/OR circuit C_A on positive A bits and both B polarities for H=f OR [d_+>D_+]. For D_+=0 use H=f(0_A,B) OR [|A|>0], which also has no negated A bits. If A is empty this is immediate.

For the missing bits of B, use a family of maps psi:B->[D_-] injective on every subset of <=D_- coordinates. Handle D_-=0 separately: Q=[all B bits=1] AND H(A,1_B), which has no negative input literals. Otherwise, for color classes B_j let
  U_j=AND_{i in B_j} x_i,
  E_psi=AND_j [sum_{i in B_j} x_i >= |B_j|-1],
  R_i=AND_{l in B_{psi(i)},l!=i} x_l.
Here E_psi is the absence of a collision among missing bits, and all these are monotone tests of O(n+D_-) total size, using prefix/suffix ANDs and a running at-most-one-zero bit per color. Empty colors give U_j=1 and impose no collision constraint.

For S subset [D_-], substitute in C_A:
  if psi(i) in S: x_i, R_i for x_i, NOT x_i;
  otherwise: 1,0.
Leave A unchanged; call the result H_{psi,S}. Define
  V_psi=E_psi AND AND_{S subset [D_-]} ((OR_{j in S} U_j) OR H_{psi,S}),
  Q=OR_{psi} V_psi.

If d_->D_-, every psi has a collision so Q=0. Otherwise at least one psi is collision-free on the missing-bit support. For any collision-free psi, a subset S with OR_{j in S} U_j=0 consists only of colors each having exactly one missing bit. On those colors R_i equals NOT x_i. Thus H_{psi,S}=H evaluated after filling all missing bits in colors not selected. That input is >=x, so if H(x)=1 all such tests accept. All other S are guarded by the OR and accept. If H(x)=0, choose S exactly the colors containing missing bits; its guard is zero and H_{psi,S}=H(x)=0. Therefore V_psi=H(x) for every collision-free psi, and V_psi=0 for every colliding psi. The resulting OR is the desired Q. The cost is the Section-1 bound applied once to each coordinate class, multiplying only 2^{O(D_+)} and 2^{O(D_-)} factors and a fixed polynomial in n,u. QED.

Unlike simply dualizing f globally, the explicit second step does not introduce negative A inputs. This is why the two simulations compose.

## 3. Consequence for the round-14 adaptive criterion

Let x be any negative assignment of a monotone f with general circuit size u, I any subset of its currently zero bits. Round 14 defined
  g_{x,I,D}(y)=f(x OR y) OR [|y|>D], y supported on I.
Restricting the original general circuit to this face gives a circuit for f(x OR y) of size <=u (plus at most O(n) constant/wire overhead if charged). Section 1 gives, uniformly in x and I,
  L_mon(g_{x,I,D}) <= 2^{O(D)} poly(n,u).
No graph automorphism or symmetry of x is necessary.

Thus if f belongs to P/poly, for every fixed c_0 there exists a fixed polynomial test size S(n)=n^c such that for every negative x, every I, and every D<=c_0 log n,
  Lambda_{S(n)}(g_{x,I,D})=0.
Indeed the whole truncated function is itself an admissible monotone component (if constant zero its fractional mass is also zero). Increasing the test size preserves this equality. This applies to every potential step of the adaptive algorithm, not only to its initial seed.

Contrapositive: any superpolynomial monotone lower bound for these sparse local truncations at D=O(log n), at the OUTER input length n and even for nonuniformly chosen x,I, yields a superpolynomial general circuit lower bound for f at that same length. Equivalently a family of such truncations with Lambda_{n^c}>0 for every fixed c (eventually) already certifies f not in P/poly. For an explicit f in NP, this would imply NP not subset P/poly. The same conclusion holds with the corresponding infinitely-often quantifiers.

Therefore the specific round-14 B-target plan, W-w0=Theta(n), D=polyloglog(n), L=Omega(1) for all polynomial test sizes, is a general-circuit-hardness route already. Do not pursue asymmetric graph seeds as a way to avoid this obstacle: the obstacle is independent of symmetry. The adaptive negative-range lemma itself remains correct; what is ruled out under f in P/poly is its low-cost local hardness hypothesis. A different regime D>>log n with L growing with D, or a different nonlocal potential argument, is not excluded by this theorem. In particular do NOT claim that this proves B equivalent to C, or that all adaptive proofs imply C.

## 4. Consequence for localized signed witnesses

Let mu be any LP-dual feasible signed measure on the n-cube at test size s. Assume f has general circuit size u. If the measure is supported entirely in a fixed Hamming ball of radius D, and s covers the Section-2 circuit Q, then
  <mu,f>=<mu,Q><=0.
This uses only one of the admissible small monotone tests, so allows arbitrary signs and arbitrarily large TV mass on the ball. With leakage outside the ball,
  <mu,f><=||mu||_TV(outside the ball).
For arbitrary probability measures P,N supported in the same ball on opposite labels, Q distinguishes them perfectly (d_s(P,N)=1). These assertions extend to any support set of Hamming diameter <=D by choosing an element as anchor. They do NOT exclude a mixture over many centers whose individual conditional measures are not dual feasible. In particular a single-edge perturbation with a random hidden global background is not ruled out by this fact alone.

This is a different obstruction from the round-7 weight localization: it works around arbitrary anchors and with many different Hamming weights, but only within a localized support. It does not provide an efficient monotone simulator on the entire middle Hamming strip of width D. Such a strip contains configurations differing in Theta(n) coordinates, so the perfect-hash family for small deviation sets around one anchor does not apply.

## 5. Finite semantic verification

Exhaustively enumerated all 168 monotone Boolean functions on four variables, all 16 anchors, D_+=D_-=1 or 2, and all 16 inputs, for 86,016 cases. Used all hash maps of each coordinate group into D colors (no randomness needed) and evaluated the guarded subset selections and collision conventions of Sections 1 and 2. All cases agreed with the claimed capped function Q. The check evaluates the mathematical semantics of the substituted circuit, not its gate-count implementation; the latter is established in the proof. No counterexamples. This is not a substitute for the general proof.

Reproducible semantic check: enumerate truth tables f with f(x)<=f(x OR (1<<i)) for every x,i. For each anchor a, use A=zero bits of a, B=one bits. For each addition coloring h, define low_h(x)=1 if an active collision occurs, else OR of f(x retaining all B bits and only selected A colors) over subsets of occupied A colors. Let low(x)=AND_h low_h(x). For each deletion coloring psi, return 0 if two missing bits collide, else AND of low(x with every B color not selected set to 1) over subsets of missing-bit-occupied colors. OR over psi. Compare to [popcount(a AND NOT x)<=D] AND ([popcount(x AND NOT a)>D] OR f(x)).

## 6. Literature and research decision

Kardeş arXiv:2612.00464v1, https://arxiv.org/html/2612.00464v1 , Section 5 uses pseudo-complement simulations on weight strips; its general fixed-width result does not itself give the single-exponential-in-sparsity bound here. The question of monotone simulation on sparse inputs was explicitly raised in Massimo Lauria's 2011 TCS StackExchange discussion https://cstheory.stackexchange.com/questions/9329/monotone-circuit-complexity-of-computing-functions-on-sparse-inputs ; comments point to known pseudo-complements on single weight slices and special sparse CLIQUE algorithms, and the answer points to Lokam, Graph Complexity and Slice Functions (2003). The present proof combines standard color-coding and dual-rail pseudo-complements with an additional guarded subset enumeration, and is self-contained. The limited search did not locate a matching general single-exponential sparse and arbitrary-anchor two-sided bound, but does not establish publication priority. No claim of solving the old question in full; in particular the theorem is an upper bound in terms of general circuit size, not an unconditional small upper bound for arbitrary NP functions.

No new numerical negation lower bound in this round. Round 7 (HALF-CLIQUE) and round 13 (general monotone NP-complete) remain the strongest budgets obtained in this project. The concrete low-cost adaptive route of round 14 is closed unless one attacks general circuits; task C is not initiated. Next prioritize full signed witnesses with nonlocal support or an adaptive rank increase L proportional to a growing update size D>>log n, rather than seek more local low-Hamming-distance configurations. No human/Lean verification claimed.

## Auditor revision (2026-12-15, second AI audit, run 246)

Scope: whole file read line by line; Sections 1 to 4 audited step by step, with an independent test (audits/scripts/audit_sparse_hamming_ball_simulation_pass1.py: the dual-rail circuit is a real AND/OR formula in 2n literals evaluated on the substituted pairs; all 168 monotone functions on 4 variables, all anchors, D_+, D_- in {0,1,2}; random functions on 5 and 6 variables; details in audits/AUDIT_MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md). Section 6 (literature, priority) not audited. One bracketed auditor note was inserted after the paragraph "Important detail" of Section 1; no original text was deleted.

Verdict: second AI audit: no gap found. No GAP, no ERROR in a theorem, four MINOR.

1. MINOR (false side remark, not used anywhere): the claim that the simulation without the occupancy guards "would be unsound" is false. On an empty selected colour the substituted pair is (0,0) <= (0,1), so C_{h,S} without guard is at most the guarded copy for S minus its empty colours. In Section 2 a selected colour without missing bit receives (1,1) >= (1,0) and the guard OR_{j in S} U_j is equally unnecessary. Verified: with the guards removed the circuits of Sections 1 and 2 still agree with g_D and Q in every tested case. The remark about OR versus AND across colourings is correct.
2. MINOR, Section 2: the composition uses that the Section-1 circuit C_A computes H for every value of the B bits (the sparsity promise concerns A only). This is what Section 1 gives.
3. MINOR, Section 3: at D <= c_0 log n the size is n^(O(c_0)) poly(n,u), so the exponent of the test size depends on c_0, as stated.
4. MINOR, Section 4: ||mu||_TV is the l_1 mass outside the ball (not one half of it).
