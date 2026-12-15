# Common-sprinkling amortization: separator contexts and two failed hybrid invariants

Author session: ChatGPT, round 26, 2026-12-06.
Status: a new restricted positive theorem for monotone circuits of small input-weighted separator number (in particular small undirected circuit treewidth), and two concrete obstructions to common-sprinkling hybrid strategies. The requested unrestricted scalar approximation lemma is OPEN, not refuted. No improved unrestricted NOT-budget lower bound. Read main registry 07bb209fa52620705fcc529ce712b492e16dba8c, round-25 note 1504c9db5326e4ba3d0e052cd7729d1279bace91, and round-23 local cofactor theorem 27d0584ebbd6a78488d8270b159770162f2a8779. Reuse their distribution, exact signed hybrid identity and local cofactor lemma. The round-24 certificate-saturation clarification is already on main at fe530dc153e6c110fb0c5e9e4c03d286d9a249df. No concurrent file modifications or numeric theorem ID assigned.

## 1. Setup

Use the same critical-edge distribution as rounds 22-25, with r=Theta(n) free data inputs, t>=rho r column independence for a fixed rho>0, and exponentially small failure delta of X spanning ker(u), uniformly in e,u,p. Before conditioning, e is uniform, u uniform subject to u(M_e)=1, p uniform on [1/4,1/2], X a p-thinning of H_u, Y=X+e. Put d(h)=E[h(Y)-h(X)] after success conditioning, d0 for the unconditioned analogue. For any bounded [0,1] function of the pair, the two expectations differ by O(delta). All estimates below use this same distribution, not an unrelated product-distribution counterexample.

The round-23 cofactor theorem states: for any partition of the r input indices into blocks B_j of size <=t, if K_j is the number of distinct restricted functions on B_j obtained by fixing all other inputs, then
  d(h) <= O((1+sum_j log(K_j+1))/r).                        (1)
The proof compares actual inside/outside pivotal sets conditional on the local input and integrates the inside derivative only ONCE for the final output. It therefore avoids a separate derivative charge for every gate. We use (1) as a proved prior result, including its application to any monotone Boolean h, regardless of depth.

## 2. Exact context compression through a circuit separator

Take a fan-in-two AND/OR DAG for h, with one vertex per distinct input variable (all uses of the same input wire emanate from that vertex), and constants as needed. Use its underlying undirected graph. In particular the graph of a formula with repeated variable occurrences is NOT automatically a tree under this definition. This distinction is essential.

Let S be a vertex separator of b vertices such that every connected component after deleting S contains at most t input vertices. We prove
  d(h) <= O_rho( (1+b) 2^b / r )                           (2)
when t>=rho r, with the upper bound truncated at one if necessary. More generally, without treating rho as fixed, a valid bound is
  O((1+(1+r/t)(2b+1)2^b+b)/r).
The hypothesis concerns input weight, not gate count, and neither depth nor the number of internal gates appears.

### 2a. Form a partition of the data inputs

Group the components of the graph minus S into disjoint unions V_1,...,V_l, each containing at most t input vertices. Ignore components with no inputs (they may be left on the outside of each group). A sequential next-fit packing by their positive input counts uses l<=2r/t+1 bins: the weights of any two consecutive closed bins sum to >t, because the first item in the next bin did not fit in the preceding one. Each individual item has weight <=t. Include each input vertex lying in S as a singleton block. Include unused inputs as isolated vertices in the graph if needed, so this is a partition of every data input. Let B_j be the inputs in V_j.

### 2b. Count exact local cofactors by recording boundary truth tables, not endpoint errors

Fix one group V, with input set B, and fix an arbitrary outside input assignment x_out. Temporarily cut the outputs of ALL vertices of S and supply formal independent boundary bits z in {0,1}^b in their place. Any gate outside V union S can now be evaluated as a Boolean function of z alone: there is no edge directly connecting V with a different component outside S. Inputs outside B are fixed, including any original separator input when evaluating its actual value. Conversely every gate inside V can be evaluated as a Boolean function of the free local input x_B and z; its computation and truth table are independent of x_out.

For each non-input separator gate v, record the truth table on z for each predecessor outside V union S, evaluated in the cut circuit. There are at most two such predecessors per separator gate, because fan-in is two. For a predecessor in S the corresponding formal boundary bit is already known; for a predecessor in V its local evaluation is already known. For each input vertex of S record its fixed outside bit, regarded as a constant truth table. These cases use at most 2b tables in total (one for an input vertex, at most two for a gate). If the final output lies outside V union S, record its cut-circuit truth table on z as one additional table. If the output lies in S or V its value is already accounted for. All tables have at most 2^b entries.

These tables, plus the fixed circuit structure and the free x_B, determine the EXACT cofactor. To see this, reconstruct the actual separator values in their topological order in the original DAG. A predecessor evaluated in the cut circuit can depend only on separator bits belonging to earlier vertices in that order: any dependency on a later separator vertex would give a directed path contradicting the topological order. Thus all required earlier z values are already determined, whether the predecessor is inside or outside V. Evaluate each separator gate and finally the output. This handles arbitrary fan-out and paths that re-enter a component via another separator gate; no independence between boundary signals is assumed in the actual circuit. Independence of the formal bits is only a device to enumerate possible table entries.

Hence at most
  K_B <= 2^((2b+1) 2^b)
different cofactors are possible as x_out varies. This is a nonuniform counting bound; the tables can be constructed by evaluating the cut DAG on every boundary assignment. It does not presume small circuit depth or a small one-way protocol with only b bits, which would in general be unjustified. For each singleton input block in S, monotonicity gives at most three cofactors (constant zero, constant one, identity).

### 2c. Charge all contexts through the global pivotal integral

Apply (1) to this partition and its cofactor counts. There are O(1+r/t) ordinary blocks and at most b separator singleton blocks. Since log_2(K_B+1)<=(2b+1)2^b+1, obtain (2) and its nonconstant-rho version. QED.

This is a genuine global context-amortization bound for the stated structure. It does not charge every gate in the DAG and it does not approximate absolute endpoint acceptance probabilities. It instead retains exact boundary behavior and charges the local family of possible final-output pivotal sets. It is not a decomposition of the entire circuit into the required narrow probe primitives, nor an assertion that an arbitrary small circuit has a small separator.

## 3. Treewidth corollary, arbitrary depth

Suppose the underlying undirected circuit graph has treewidth kappa. Then
  d(h) <= 2^{O_rho(kappa+1)}/r.                            (3)
In particular the requested scalar sprinkling approximation holds for kappa=O(log log log r) with fixed constant, as the right side is polyloglog(r)/r. For constant treewidth it is O(1/r). This covers all read-once monotone formulas, with no balance or depth assumption. It also covers DAGs with arbitrary fan-out if the graph with one vertex per variable satisfies the treewidth hypothesis.

Proof of the separator bound used here. In a tree decomposition of width kappa, assign each graph input vertex of positive weight to one arbitrary bag containing it; all other vertex weights are zero. Give each bag the sum of the assigned weights. A weighted tree has a centroid bag whose deletion leaves each tree component with at most half the total weight. Delete the graph vertices of this bag (<=kappa+1). Every remaining graph component corresponds to bags on a single side of the deleted tree node, by the connectedness and edge-cover axioms of a tree decomposition. Its input weight is at most half the old total (weights of deleted graph vertices only reduce it). This is the standard weighted balanced-separator theorem, with this direct proof sufficient here.

Apply it recursively to any remaining graph component containing >t inputs; induced subgraphs retain treewidth <=kappa. At any recursion depth at most r/t components need splitting, and after at most ceil(log_2(r/t))+1 levels all have <=t inputs. The union S of chosen bags has size
  b <= (kappa+1) ceil(r/t) (ceil(log_2(r/t))+1)
     = O_rho(kappa+1).
Use (2), absorbing the factor 1+b into the exponential. QED.

A scalar approximant for this subclass is immediate: take one constant-width full-data probe and ignore its output with a constant-zero outer function. This has one probe, positive certificate complexity vacuously bounded (or use any nonconstant single full-data threshold, which has nonnegative d and certificate size one), so (3) proves the desired scalar inequality for this subclass. This trivial final approximant is legitimate because the requested inequality is one-sided in the scalar d; the substantive result is (3), NOT an implementation of a lossless gate-by-gate approximation. If size s counts only internal gates and is zero for a projection, use J<=poly(s+1) or handle that case separately.

The exponent in the polyloglog bound depends on the fixed treewidth coefficient and rho. The statement does not establish the uniform all-polynomial-size quantifiers required by milestone B. A small circuit can have large treewidth, and even a depth-two circuit on an expander can fail the small-interface hypothesis (round 23). Shallow tests may already be covered by previous results for different reasons.

## 4. A negative control for reducing the interface truth-table bound to O(b)

Let b>=2, let m=binom(b,floor(b/2)), and index local input bits x_A and outside input bits y_A by all middle-size subsets A of [b]. Form b monotone encoder bits E_j=OR_{A contains j} x_A. Compute
  h(x,y)=OR_A ( y_A AND AND_{j in A} E_j ).
This is a monotone circuit of size poly(m,b), with arbitrary outside y choosing an outer function. Removing the b encoder OUTPUT vertices separates the entire x-side from the y-side; the graph may be built with separate binary OR trees for encoders and separate AND trees for each term. This claim only concerns separation of the two input classes, not the global input-weight condition of Section 2 for this particular separator.

On local input x=0, the output is zero (A nonempty). For a unit flip of x_A, the encoder vector has ones exactly on A. Since all indexed sets have the same cardinality, the output after the flip equals y_A. Thus all 2^m possible local pivotal sets occur as y varies, and the local cofactor count is at least 2^m. In particular
  log_2 K >= binom(b,floor(b/2)) = 2^{Omega(b)}.
This refutes any universal O(b) bound on worst-case log K based solely on the number of separator interface output bits, even without feedback through the interface. It does NOT show that (3)'s exponential dependence is necessary for actual discrepancy under the Toeplitz law; the local input x=0 could be rare, and an expected cofactor argument could improve it. This is a specific structural counterexample, not a counterexample to the full sprinkling approximation.

## 5. A common density-shift amortization criterion, and why directed probe envelopes fail

A natural way to make the signed contextual hybrid sums amortize is to enforce monotonicity of the replacements as functions, not only of the original circuit. Suppose each replacement changes a gate function to a pointwise larger function of the raw inputs. Let h_0,...,h_L be the resulting final-output functions at successive hybrids. They form a pointwise nondecreasing sequence, since every downstream context is monotone. For any comparable pair,
  Delta h_{j-1}-Delta h_j
     = (h_j(X)-h_{j-1}(X))-(h_j(Y)-h_{j-1}(Y)).
Thus the sum of the positive parts of these pointwise signed losses is <=h_L(X)-h_0(X). If, under a common sprinkling X->Z inside H_u of probability q, one also has h_L(X)<=h_0(Z) (or this fails with probability <=epsilon), the expected sum of positive losses is at most O(q+epsilon), using the same density integral as round 24. For the conditioned law divide the unconditioned nonnegative upper bound by 1-delta, or add O(delta). This is a sufficient global amortization condition, with no factor L. For pointwise decreasing replacements the analogous telescoping bound uses the decrease at Y; no claim about sprinkling X controlling that Y-side decrease is made.

Unfortunately a pointwise upward-envelope implementation on the raw input gates cannot give the desired narrow-probe approximants. The following more general lemma proves a strong obstruction.

Lemma. Fix beta,rho>0, J polynomial, w=o(r), and a composition h of J globally monotone probe strips of width <=w, on fixed sets B_j of size >=beta r, with arbitrary monotone outer function. There exists a fixed gamma>0 depending only on beta,rho such that:
 (a) If h accepts SOME input v of weight <=gamma r, then h(X)=h(Y)=1 except with probability J exp(-Omega_{beta,rho}(r)).
 (b) If h rejects SOME input v with <=gamma r zero coordinates, then h(X)=h(Y)=0 except with the same kind of probability.
Here take r sufficiently large so w<=gamma r, and absorb success conditioning into constants. Neither conclusion requires any certificate-size bound.

Proof of typical probe weights. For each B_j choose a fixed subset of size L_j=min(|B_j|,t), at least min(beta,rho)r up to rounding. Under uniform u and fixed p, the selected bits on that subset are independent Ber(p/2) with p/2 in [1/8,1/4]. Hence with probability 1-exp(-Omega(r)), |X intersect B_j|>=L_j/16 and |B_j\X|>=L_j/2, by Hoeffding on the selected subset. Transfer to the actual size-biased u law (factor <=2), union over J, and allow a difference of at most one for Y=X+e. For example gamma=min(beta,rho)/256 is sufficiently small to ensure simultaneously at both endpoints
  |X intersect B_j|>2gamma r, |B_j\X|>2gamma r
and the analogous inequalities for Y. Floors and the one added coordinate are absorbed for large r.

For (a) take any positive certificate I of the outer function on the probe vector at v. For each j in I, the lower guard implies a_j<=|v intersect B_j|<=gamma r, and b_j<=a_j+w-1<=2gamma r. On the typical event the probe weights at BOTH X,Y strictly exceed b_j, so every certificate gate is true and h accepts both endpoints. This uses exactly the round-24 certificate saturation logic.

For (b), let v be the specified near-full rejected input. For ANY true endpoint candidate z on the typical event, if g_j(z)=1 then a_j<=|z intersect B_j|<|B_j|-2gamma r. Thus b_j<|B_j|-gamma r<=|v intersect B_j|, and the upper guard forces g_j(v)=1. Consequently the probe vector at z is coordinatewise <= that at v, and outer monotonicity implies h(z)<=h(v)=0, a contradiction. Hence both endpoints are rejected. QED.

In particular, every admissible pointwise majorant of x_i accepts the singleton {i} and is almost always one on both endpoints. Every admissible pointwise minorant rejects [r]\{i} and is almost always zero. For a majorant h, on the unconditioned sample
  E[h(X)-x_i(X)] >= 13/16-o(1).
To justify the constant, conditional on e!=i the mask on i is a fair bit by column independence, so E[x_i(X)]=(1-1/r)E[p/2]=(1-1/r)*3/16; conditioning on success changes this by O(delta). For q=o(1), a common independent inside sprinkling increases x_i(X) by at most q in expectation. Thus the required sandwich h(X)<=x_i(Z) cannot hold with failure o(1); its failure probability is bounded below by 13/16-o(1). A minorant likewise has endpoint error of constant size, but we do NOT assume both endpoint errors must individually be small for the original scalar lemma.

This rules out the specified pointwise-majorant-plus-small-common-shift implementation already at a single input. It also shows that no nonconstant narrow-probe composition can have BOTH a sufficiently sparse true input and a sufficiently co-sparse false input: conclusions (a),(b) would contradict each other for polynomial J and large r. These are limitations of the structural class as pointwise approximants, not refutations of scalar discrepancy approximation, which permits complete redistribution of pivotal mass.

## 6. Concrete hybrid with linear positive switching cost and exact signed cancellation

We now give an actual-distribution counterexample to another attempted amortization rule: bounding the sum of POSITIVE (or absolute) contextual switching losses by the common density budget using only monotonicity and equal standalone child discrepancies. This cannot hold for arbitrary schedules of mixed-direction replacements.

Choose distinct i,j and L>=2. Build
  h=OR_{l=1}^L (a_l AND b_l)
with separate gate copies a_l=x_i, b_l=x_j (implement each as a redundant two-input monotone gate if an explicit gate vertex is required). Starting from this circuit, for l=1,...,L first replace the indicated b_l by x_i, then replace a_l by x_j. Every other pair at each of these stages computes x_i AND x_j, whether already processed or not. Therefore the FINAL OUTPUT at successive stages alternates
  x_i AND x_j, x_i, x_i AND x_j, x_i, ... , x_i AND x_j.
Each child replacement preserves its standalone scalar discrepancy exactly in the unconditioned law: d0(x_i)=d0(x_j)=1/r. Under success conditioning their difference is at most O(delta).

From round 25, d0(x_i AND x_j)=3/(8r). The output discrepancy change (old minus new) in each pair of hybrid steps is
  -5/(8r), +5/(8r).
Thus their total signed sum is zero, but the sum of positive losses is exactly 5L/(8r), and under conditioning is L(5/(8r)+O(delta)).

In fact all nonzero losses here are the CONTEXT SWITCHING terms of round-25 Eq. (5), not its stable-I=1 term. For either replacement within a pair the downstream Boolean function of its indicated gate output z is
  Q(x,z)=x_i AND (x_j OR z).
Its relevance indicator is I=x_i(1-x_j). If I_X=I_Y=1 then both x_i and x_j are stable along this unit edge (the starting and ending states have x_i=1,x_j=0), so both child increments are zero. The only contributions occur on I switches. For b_l:x_j->x_i, on e=i with X_j=0 the switch is 0->1 and gives a signed loss -1, of probability 13/(16r); on e=j with X_i=1 the switch is 1->0 and gives +1, of probability 3/(16r). Thus the expected switching loss is -5/(8r). For a_l:x_i->x_j the signs are reversed. This calculation is exact before rank conditioning and changes by O(delta) per step thereafter. The replacements can be ordered as stated because the 2L indicated gates are mutually independent except for their raw input wires; the graph is a legitimate acyclic monotone circuit.

This example shows that one must retain the signed cancellation among switching terms across hybrids. It is not a proof that an algorithm cannot choose a better replacement order or avoid redundant gate copies, and the replacement functions in this example are projections, NOT required admissible narrow-probe compositions. Therefore it refutes an unconditional algebraic positive-charge amortization rule, not the existence of the user's desired approximants or a specially constructed hybrid scheme.

## 7. Status and next exact target

The unrestricted sprinkling approximation lemma is still OPEN. Round 25 already noted that its bare scalar existential statement is equivalent, through round 24, to the full B-scale discrepancy bound for this witness (with the relevant uniform quantifiers). The positive theorem (2)-(3) proves it for a structural subclass and supplies a concrete global amortization method using exact separator contexts. It is not a construction for arbitrary polynomial circuits. The directed-envelope obstruction in Section 5 applies even to admissible probe compositions on the actual witness. The mixed-direction hybrid in Section 6 establishes why independent positive charging of contextual switching terms can lose Theta(s/r) even when total signed loss is zero. Neither example disproves the unrestricted scalar lemma.

Next promising target is the EXPECTED local pivotal-family bound from round 23, strengthened by information costs instead of worst-case cofactor counts, and coupled to actual gate context/certificate structure. A new theorem would need to bound the selected pivotal set's information about the hidden mask on blocks after conditioning on local data, not simply its worst-case entropy or the size of the circuit. No universal bound of this kind has been proved here. The treewidth result is a partial theorem, not a reason to abandon unrestricted B or a new unrestricted NOT lower bound. Rounds 7,13,18 remain best numerical budgets in their families. Task C not initiated.

Literature: the standard weighted treewidth separator theorem is used, with its short proof given above. Search located Space-Efficient Vertex Separators for Treewidth, Algorithmica (2022), https://doi.org/10.1007/s00453-022-00967-3, and Induced subgraphs and tree decompositions V, https://doi.org/10.1002/jgt.23055, for the usual balanced-separator terminology. No PDF analysis was needed. The cofactor truth-table argument, its application to the existing hyperplane witness, and the envelope and signed-switch examples are proved in this note. No claim of exhaustive priority. No computational experiment, Lean formalization or independent human verification claimed.
## Auditor revision (2026-12-15, second AI audit, run 253)

Scope: whole file read line by line; Sections 1 to 6 audited step by step with tests (audits/scripts/audit_common_amortization_separator_pass1.py; details in audits/AUDIT_MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR_CHATGPT.md). Not audited: the scalar-approximant paragraph of Section 3 against the exact statement of round 25 (read only), round-25 Eq. (5) (the numbers of Section 6 were recomputed directly), Section 7. Interface: bound (1) is theorem (2) of round 23, audited in the same run. No statement of the note was changed.

Verdict: second AI audit: no gap found; conditional only on the matrix hypotheses and on round 23, theorem (2). No GAP, no ERROR, five MINOR.

1. MINOR, Section 2b: when a recorded table is read during the reconstruction, the boundary bits of later separator vertices are not yet known; any completion gives the same value, because the cut-circuit value of a predecessor of a separator gate depends only on boundary bits of its ancestors. A constant vertex in S needs no table.
2. MINOR, Section 2c: explicit form of the sum: sum_j log_2(K_j + 1) <= (2r/t + 1)((2b+1) 2^b + 1) + 2b.
3. MINOR, Section 3: the components of the graph minus the union S of all chosen bags are contained in the components produced by the recursion, hence have at most t inputs; fewer than r/t components exceed t at each level.
4. MINOR, Section 5, Lemma: (b) is a direct argument (the probe vector at z is below the one at v, so h(z) <= h(v) = 0); the lemma needs w <= gamma r, and strips in the sense of round 24.
5. MINOR, Sections 5 and 6: the values (1 - 1/r) 3/16, 1/r, 3/(8r), 13/(16r), 3/(16r), 5/(8r) need only pairwise independence of columns (t >= 2) and L >= 2; they were recomputed exactly on a toy matrix, without round 25.
