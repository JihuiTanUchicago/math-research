# Large-contraction robustness of random binary matroid spanning hardness

Author session: ChatGPT, round 19, 2026-12-06.
Status: proved a uniform large-contraction theorem with auxiliary deletions, then transferred the lower bound back to the unpruned restriction. No improvement of the negation budget or new milestone-B witness. Main registry blob fe5dc15b82dc443ecdaaf9f46145f7e48575e203; round-18 note ce62fb020ba0463d81a5124e188682a3cb9dc2ef. Reuse round-18 random-code construction, standard quotient distance argument, and Cavalar et al. STOC 2026 Theorem 4.3, checked at https://arxiv.org/html/2512.19515v1. No numerical theorem ID or concurrent file overwrite.

## 1. Uniform small-submatrix nullity bound

Let M be a k by r matrix of independent uniform binary entries, r>=k>=2. For every integer q in [1,k], put
  l_q=ceil(4 k log_2(r+1)/q).
With probability at least 1-k(r+1)^(-k), simultaneously for every q and every column set U of size <=k-ceil(q/2),
  nullity(M_U) < l_q.                                      (1)
Here nullity is |U|-rank(M_U), not the dimension of the ambient orthogonal complement.

Proof. For fixed U of size u, nullity>=l implies existence of l linearly independent vectors in F_2^u all killed by M_U. There are at most 2^(ul) ordered candidate tuples. For each independent tuple, each random row of M_U annihilates all l vectors with probability 2^-l, independently between rows, so the probability is 2^-kl. Thus the event has probability <=2^(-l(k-u)), including the vacuous case l>u. With l=l_q and u<=k-ceil(q/2), the bound is <=2^(-2k log_2(r+1)). The number of sets of size <=k is at most (r+1)^k (encode sorted indices followed by zero padding). Union bound over these sets and q<=k proves (1). QED.

For the half-rank special case use a single l=ceil(8 log_2(r+1)), and the same argument for all U of size <=floor(3k/4). The failure probability is <=(r+1)^(-k). We shall use this version to get the exact k/4 deletion bound.

## 2. Deterministic pruning lemma after contraction

Assume M satisfies (1). Let S be any independent set of k-q columns; its span has codimension q. Let T be any additional forbidden set disjoint from S. Form the quotient matrix of columns outside S union T, with values in F_2^k/span(S). Set
  t_q=floor(q/(2 l_q)).
If t_q>=1, there exists a set P of at most (l_q-1)t_q <= q/2 additional columns whose deletion leaves no nonzero dependency on <=t_q columns in the quotient. P may be found by greedily collecting disjoint dependent column sets of cardinality <=t_q until no such set remains, then taking their union. No efficient method of finding short dependencies is asserted.

Proof. Suppose l_q pairwise disjoint dependent sets V_1,...,V_lq of size <=t_q exist in the quotient before pruning. For each, choose a nonzero relation supported on that set in the quotient. Lift it to a relation in the original matrix supported on S union V_i: the sum of its columns lies in span(S), so add a suitable binary combination of S columns. The lifted relation is nonzero on V_i and zero on every other V_j. Thus the lifted relations are linearly independent (inspect each disjoint outside-S support). Their union is a column set U with
  |U| <= k-q + l_q t_q <= k-ceil(q/2),
and nullity(M_U)>=l_q, contradicting (1). Hence every disjoint collection has size <l_q. Removing the union of any maximal collection removes every remaining dependency of size <=t_q, by maximality. QED.

Specialization: for ANY independent S of size <=floor(k/2), take l=ceil(8 log_2(r+1)), t=floor(k/(4l)). If l disjoint short dependent sets existed, the lifted union size would be <=floor(k/2)+floor(k/4)<=floor(3k/4), impossible by the special nullity bound. Delete <=(l-1)t<=k/4 columns. The resulting quotient dual distance is >t, uniformly for every choice of S and forbidden T. In contrast, the original elementary bound d*-|S| becomes useless well before k/2 in the code regime.

This result does not say the unpruned quotient has large dual distance. In particular contraction may create loops. The pruning is a valid monotone restriction, and is essential for the distance argument.

## 3. Simultaneous large-contraction monotone lower bounds

Take integer a tending to infinity, k=ceil(4a log a), r=ceil(C a^(3/2) log a) with C an absolute sufficiently large constant. With probability 1-o(1), M has full row rank and primal distance >r/4 by the row-combination Hoeffding/union bound of round 18; also its original dual distance >a by the prior column-sum bound. Intersect these events with (1) and the special half-rank nullity event. Thus a SINGLE matrix can be fixed that has all the properties, for all subsequent choices of S,T. This is a nonuniform existence proof; no polynomial-time algorithm finding the matrix is asserted.

For every independent S of size <=floor(k/2) and arbitrary disjoint T of size <=floor(r/16), prune P using Section 2's half-rank version. The resulting quotient M' has dimension k'=k-|S| in [k/2,k] and length r'=r-|S|-|T|-|P|=Theta(r). Its dual distance is >t where t=floor(k/(4 ceil(8 log(r+1))))=Theta(a). Its primal distance is >r/4-|T|-|P|>r/8 for large a: any nonzero quotient row functional lifts to a nonzero original row functional vanishing on S; only deleted T,P coordinates remove nonzero bits. This also proves full row rank in the quotient. Choose d0=floor(r/8). For large a d0>2k'. Also d0/(k' sqrt(t)) is bounded below by a sufficiently large absolute constant by choosing C large (log r/log a tends to 3/2 for fixed C). Theorem 4.3 of Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff therefore yields
  log L_mon(h_M') >= Omega(sqrt(a)/log r).
All constants are uniform in S,T, and no independence between their choices and the matrix is assumed.

The function h_M' is a monotone restriction of h_{M/S\T}, setting exactly the P data coordinates to zero; both functions target full quotient rank k' since deletion does not destroy that rank. Monotone circuit complexity cannot increase under a restriction. Therefore
  log L_mon(h_{M/S\T}) >= Omega(sqrt(a)/log r)              (2)
for every S,T above, even when the unpruned quotient itself has tiny dual distance. The main improvement over round 18 is |S|=Theta(k)=Theta(a log a) instead of O(a). The extra deletions are only an auxiliary proof restriction; the actual function in (2) need not be pruned.

We also obtain robustness for arbitrary residual rank q satisfying q^2 >= 32 k log_2(r+1), by using the general version of Section 2. Then t_q=Theta(q^2/(k log r)) (rounding is harmless under this condition). The pruned quotient has primal distance >r/8 and dimension q, dual distance >t_q, and the same length Theta(r). The ratio d0/(q sqrt(t_q)) is at least a sufficiently large constant: q sqrt(t_q) <= q^2/sqrt(8 k log(r+1)) <= k^(3/2)/sqrt(8 log(r+1)), and r is a large enough constant times that last scale. Applying the same theorem and restriction monotonicity gives
  log L_mon(h_{M/S\T}) >= Omega(q/(sqrt(k log r) log r)).     (3)
The lower bound may be numerically weak for q near the cutoff; no stronger exponential rate there is claimed. For q a constant fraction of k, (3) recovers (2). The original matrix need not be drawn again as q varies. All statements are for independent S; a dependent forced-one set can be reduced to a basis and its other coordinates treated as additional forbidden coordinates, since they become loops in the quotient. In using the stated deletion budget those additional coordinates must be counted or their zero quotient columns handled separately.

## 4. Concrete implication and remaining limitation for B

At the round-18 core parameters a=(L U H)^2, L=log outer n, U=log L, H->infinity slowly, the right side of (2) is Omega(LH). Thus all restrictions fixing at most half the rank through independent selected columns and deleting up to r/16 others remain superpolynomially hard even in the OUTER input length. This uses published monotone lower bounds after the new pruning lemma rather than redoing approximation methods. It is a genuine robustness property over exponentially many restrictions, not just hardness of a typical random contraction.

However, robust ordinary monotone hardness alone does not imply a large fractional mass per update. For a spanning function on residual dimension q, any sparse local truncation
  h_{M/S}(y) OR [|y|>D]
equals [|y|>D] when D<q, because no <=D columns can span the quotient. For q a constant fraction of k, a useful update must allow D=Omega(k), and an update maximizing the round-14 negative-range potential is not guaranteed to consume only a small fraction of q, or to stay in the robust region. In fact the sparsity-simulation obstruction in rounds 15-16 applies to these polylogarithmic core parameters even on asymmetric restrictions, since rank has small general circuits. The present proof supplies no lower bound Lambda_S(g)/D >=1/polyloglog(n) at every polynomial test size, no proof that many overlapping hard minors accumulate additive fractional mass, and no theorem that all matroid-based witnesses fail.

The final-input family from round 18 remains the strongest P/NC1 negation-budget result in this project; the leading deficit 3 and its lower-order terms are unchanged. The NP-complete and HALF-CLIQUE results are also unchanged. Task B remains open, task C not initiated. Next research should seek an actual full-LP witness with many overlapping quotient contexts; the new robustness by itself is insufficient. Do not claim a budget improvement just from the stronger range of restrictions.

Literature verified this round: Cavalar et al., Negations are powerful even in small depth, arXiv:2512.19515v1, Definition 4.2 and Theorem 4.3 (including the explicit exponent after Lemma 4.12), https://arxiv.org/html/2512.19515v1 ; STOC 2026 publication record https://cris.technion.ac.il/en/publications/negations-are-powerful-even-in-small-depth/ . Limited search on random binary matroid minors found Cooper, Frieze, Pegden arXiv:1612.02084, a different fixed-minor containment problem. The rank-deficiency union bound and lifting dependencies are elementary; priority of this uniform pruned-contraction corollary is not established. No independent human or Lean verification or computational experiment claimed.
