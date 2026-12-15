# Round 53: Deterministic near-linear one-pass reconstruction of arbitrary-order constant-width OBDDs

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved an unconditional uniform deterministic one-pass algorithm using polynomial space and M poly(n) total time for DISJ on two unknown-order width-w OBDD truth tables, for every fixed w and M=2^n. More generally the algorithm reconstructs an equivalent constant sum of width-w multilinear ROABPs over F_2. Also proved a randomized one-shot linear jet sketch algorithm with the same resource bounds and its deterministic advice variant. Neither algorithm is a short-terminal-decoder upper bound or a P vs NP separation. Read round 52 from main (blob 259df79c639f6584a05f32b0559a31e202787711). Only this new CHATGPT file is added; no CLAUDE files, registry, README or automation changed.

## 1. Literature and scope

The decisive imported theorem is Gurjar--Korwar--Saxena--Thierauf (GKST), Deterministic Identity Testing for Sum of Read-once Oblivious Arithmetic Branching Programs, CCC 2015, https://doi.org/10.4230/LIPIcs.CCC.2015.323, Theorem 3.2, Sections 3.1--3.2, PDF pp. 8--11 (0-indexed). Original PDF: https://drops.dagstuhl.de/storage/00lipics/lipics-vol033-ccc2015/LIPIcs.CCC.2015.323/LIPIcs.CCC.2015.323.pdf . Theorem and proof structure checked, including screenshots of pp. 7 and 11. It gives deterministic WHITEBOX identity testing for a sum of c ROABPs of individual degree d and width w (each supplied with its own order), in w^{O(2^c)}(nd)^{O(c)} field operations. For constant c,w and d=1 over F_2 this is polynomial bit time and space. Section 4's large-field hypothesis concerns blackbox PIT, not Theorem 3.2. If desired one can use the same whitebox algorithm over a fixed characteristic-two extension; the polynomial identity remains equivalent. No independent reproof of GKST is claimed.

Other literature located this round:
- Chen--Lu--Zhang, One-Dimensional Tensor Network Recovery, SIAM Journal on Matrix Analysis and Applications 2024, https://arxiv.org/abs/2207.10665, uses rank tests for generic recovery of graph/permutation; generic correctness is not a guarantee for every Boolean OBDD.
- Bhargava et al., The Complexity of Order-Finding for ROABPs, https://arxiv.org/abs/2411.18981, and Ramya--Shastri, On the Hardness of Order Finding and Equivalence Testing for ROABPs, FSTTCS 2025, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2025.49. General order finding hardness does not exclude our exponential-in-address-width time bound, or an output that is a constant sum rather than a single optimal-order ROABP.
- Shpilka, Polynomial-size hitting sets for any-order read-once algebraic branching programs with bounded individual degrees, ECCC TR26-314 rev.1 (Nov 21, 2026), https://eccc.weizmann.ac.il/report/2026/314/ and https://eccc.weizmann.ac.il/report/2026/314/revision/1/download/. PDF p.1 (0-indexed) screenshot verified: any-order means EVERY permutation has a width-w representation. It is not the unknown SINGLE good order promise. We do not rely on this new result or on any claimed general unknown-order blackbox PIT. Search results for a purported affine-orbit PIT preprint under arXiv identifier 2611.00634 did not match the actual arXiv record; excluded.
- Cohen, Learning the topology of tree tensor networks with optimal copy complexity, https://arxiv.org/abs/2611.38807, Nov 28 2026, assumes a gap for wrong merges in a quantum-copy model; no such gap is assumed here.
- CJSW, Constructive Separations and Their Consequences, https://eccc.weizmann.ac.il/report/2021/159/ ; Student-Teacher Constructive Separations, https://eccc.weizmann.ac.il/report/2025/045/. The prior fixed-cap general succinct DISJ refuter target is unchanged; the present algorithm eliminates the fixed-width promise only.

No exhaustive priority search or claim of first discovery. The rank skeleton (CUR) identity and order/path characterization are standard. The particular combination of a balanced split, bounded-term whitebox rank oracle, half-size polynomial-space search, and a bottom-up streamed compression invariant is the main contribution of this note.

## 2. Algebraic model

Work over the fixed finite field F_2 for the deterministic algorithm. The input is a lexicographically ordered table of a Boolean function on n address bits; its unique multilinear extension is denoted f. More generally the same proof works for the Boolean-grid evaluations of a multilinear polynomial over any fixed finite field. A width-w ROABP is u M_{pi(1)}(x_{pi(1)}) ... M_{pi(k)}(x_{pi(k)}) v, each univariate matrix of individual degree <=1, dimensions <=w. The variables have a single order pi, not necessarily known to the learner. An OBDD yields such a representation by taking its 0/1 transition matrices and interpolating each layer. Restricting any subset of variables to field constants, or applying separate univariate linear functionals to those variables, preserves the width bound in the induced order: replace corresponding matrices by constant matrices and absorb them into adjacent layers or boundary vectors.

For any cut S,B=[k] minus S, denote the Boolean evaluation flattening F_S indexed by binary assignments a to S and b to B, entries f(a,b). Its rank equals the coefficient-flattening rank over the field, because the one-variable transform from multilinear coefficients to values at 0,1 is invertible. Every prefix of a valid width-w order has rank <=w, by cutting the matrix product. Conversely, if all prefix ranks of a proposed order are <=w, row-basis restriction gives an exact width-w ROABP (constructive proof in Section 4).

## 3. Deterministic truncated-rank oracle for a constant sum of given ROABPs

Lemma A. Suppose f is given as a sum of c explicitly described width-w multilinear ROABPs, with arbitrary possibly different supplied orders, and c,w fixed. For ANY variable cut S,B one can deterministically compute min(rank(F_S),w+1), and, if rank<=w, find row/column pivot assignments forming a full-rank invertible minor. Time and space poly(k), with field operations over F_2. This does NOT require f itself to have low width.

Proof. Maintain r row addresses a_1,...,a_r and column addresses b_1,...,b_r such that the r-by-r matrix P=(f(a_i,b_j)) is invertible; begin at r=0. Let L(x_S)=(f(x_S,b_j))_j be a row vector, R(x_B)=(f(a_i,x_B))_i a column vector. Define the residual

    E_r(x_S,x_B)=f(x_S,x_B)-L(x_S) P^{-1} R(x_B).

For r=0 use E_0=f. Every component of L and R is a sum of <=c width-w ROABPs by restriction. Products of one such term on S and one on B can be represented as a SINGLE width-w ROABP by concatenating their disjoint variable orders, with the scalar boundary absorbed into one matrix (at the interface insert the outer product of the left terminal and right initial vectors). Therefore E_r is a sum of <=c+r^2 c^2 given width-w multilinear ROABPs. Crucial: no multiplication of two programs on overlapping variable sets occurs. For r<=w the number of summands is a fixed constant independent of k.

Apply GKST Theorem 3.2 to E_r. If zero, rank(F_S)=r: all rows factor through the pivot block, and P witnesses rank at least r. If nonzero, the multilinear extension has a nonzero Boolean evaluation. Find an address (a,b) with E_r(a,b)!=0 by fixing variables one at a time and using GKST on the resulting restrictions: if setting the next bit to zero gives a nonzero polynomial, choose zero, otherwise choose one. Both branches cannot be zero because E_r is multilinear. The new row and column indices are not already used because E_r vanishes on every pivot row and column. The determinant of the enlarged pivot matrix is det(P)*E_r(a,b) (Schur complement), hence nonzero. If r=w and E_r is nonzero, return w+1 as the truncated rank; otherwise enlarge the pivots and continue. At most w+1 rounds, each with O(k) calls on constant sums of bounded-width programs. Matrix entries and coefficients remain in F_2, so there is no rational bit-length growth. QED.

In particular the complete low-rank skeleton identity, when the test reports rank r<=w, is

    f(x_S,x_B)=L(x_S) P^{-1} R(x_B).                 (1)

This is a formal polynomial identity, not only agreement on a sample. It also follows directly from exact rank and uniqueness of multilinear interpolation. Rank zero is handled as the zero polynomial.

## 4. Search and reconstruction with a rank oracle

Lemma B. Given g on k variables as a constant sum of explicitly supplied width-w ROABPs, promised that it admits SOME SINGLE width-w ROABP, recover one such single program in time O(4^k poly(n)) and poly(n) space, where n>=k is an overall address-length bound. If promise fails, detect no good path and return failure. The same applies to any poly(n)-size rank/pivot oracle and polynomial-time Boolean evaluation access.

Proof. For U subset V, both good (cut rank<=w), define Path(U,V) to mean there is a monotone path adding one variable at a time through good cuts. For d=|V minus U|<=1 return success. Otherwise enumerate all W with U subset W subset V and |W minus U|=floor(d/2). If W is good, recursively test Path(U,W) and Path(W,V). Return the concatenation on the first success. Exact completeness follows by taking the middle cut of any good path; soundness follows by concatenation. Use depth-first recursion, retaining only subsets, loop counters and the returned partial path. Space poly(n). Each recursion node of remaining dimension d has at most 2 binom(d,floor(d/2))<=2^(d+1) recursive calls. At recursion depth j, each dimension <=ceil(k/2^j); the number of nodes is at most the product of these bounds up to that depth. The sum of the exponents over O(log k) levels is <=2k+O(log(k+2)). With polynomial work per node (including rank calls on middle cuts), total <=4^k poly(n). No full 2^k subset table is stored.

A successful path from empty to all variables gives an order. For each prefix U_i, choose independent rows f(a_l,x_complement) of its flattening and independent column addresses b_h making an invertible minor, via Lemma A. These rows form a basis of the residual polynomial space. For each new variable j and bit b, restrict a previous basis row at x_j=b. The resulting function is a row of the next cut and hence a linear combination of the new basis. Solve the coefficients by evaluating at the selected column addresses and inverting the minor. The coefficients form the transition matrices for the chosen bit, and interpolation between b=0 and b=1 yields univariate linear matrices. Start with the sole empty-prefix row g and finish with the final constant row value. This reconstructs g exactly by induction. Handle g=0 separately, and use width-one constants for zero-variable subproblems. All work after finding the order is polynomial. QED.

The cost 4^k is too high for an n-variable stream. The following balanced split avoids the need to find one global good path.

## 5. Balanced splitting gives a constant-term reset in near-linear time

Theorem C (compression lemma). Given f on k variables represented as a sum of at most c fixed-width-w ROABPs (constant c), and promised that f admits SOME single width-w ROABP, deterministically produce an equivalent sum of at most w^2 width-w ROABPs in time 2^k poly(n) and poly(n) space. The result works for every promised f, not only generic ones. For k<=1 directly write its univariate polynomial. If f=0 output the zero representation.

Proof. Enumerate subsets S of size floor(k/2) and use Lemma A to find one with rank(F_S)<=w. At least one exists: take the middle prefix of the promised but unknown order. Enumeration costs at most 2^k poly(n) time and poly(n) space. Choose ANY such S, not necessarily one that can extend to a globally valid order. Let B be its complement, let r<=w be its rank, and find a full pivot block P, L and R as in (1).

Each of the at most 2w scalar functions L_j(x_S), R_i(x_B) is a restriction of f to fixed Boolean coordinates. By the promise about f, each admits a width-w ROABP on its own variables in the induced unknown order, EVEN if the chosen cut S is not a prefix or interval of any global valid order. We have explicit constant-sum representations of those restrictions because we can restrict the given sum for f. Apply Lemma B independently to every scalar factor. Each factor uses at most ceil(k/2) variables. All searches cost at most

    2w * 4^ceil(k/2) poly(n) <= 4w * 2^k poly(n).

The factors now have single width-w representations. Expand the exact identity (1) into <=r^2 products L_j*(P^{-1})_{ji}*R_i. Each product involves disjoint variable sets and is a single width-w ROABP by concatenation. Their sum is the required representation. Coefficients are in the fixed finite field, matrices have constant dimensions and the complete output has O_w(k log(n+2)) bits (including variable indices). All memory bounds are polynomial and searches run sequentially. QED.

Important: the theorem does NOT output a single width-w ROABP of f in a common order. Such an output would require stronger order-finding. It resets the number of summands to w^2 at every call, regardless of the incoming constant c. This reset, rather than a marginal improvement of generic order-search complexity, is the key to the next theorem.

## 6. Main result: deterministic uniform one-pass streaming reconstruction

Theorem D. For every fixed w, the truth table of an unknown-order width-w OBDD can be processed in a single deterministic uniform pass using poly(n) working space and total time M poly(n), M=2^n, to produce a compact exact evaluator. No oracle, random bits, advice, or assumption P=NP is needed. The output is a sum of <=w^2 width-w multilinear ROABPs over F_2.

Proof. Use a bottom-up binary merge stack over the lexicographically ordered table. A node of height k represents a restriction of the original f obtained by fixing the first n-k address bits, hence is promised to admit width w. Leaves are constants, and the input bits themselves are the leaf data.

Inductively each child has an exact sum of <=w^2 given width-w ROABPs on k-1 remaining variables. Let x_j be the variable that selects its two children. Their parent polynomial is exactly

    h(x)=(1-x_j) h_0(x_other) + x_j h_1(x_other).

This is a sum of <=2w^2 width-w ROABPs: append the selector as a width-one scalar layer to each term. All orders are given explicitly. The parent still has a single width-w representation by the original promise, although that order is unknown. Apply Theorem C with c<=2w^2 to compress back to <=w^2 terms. This is the invariant; the number of terms does not grow with height. All calculations are over F_2 (1-x_j=1+x_j there).

At height k there are exactly M/2^k nodes, and each costs <=2^k poly(n) time with a fixed polynomial depending only on w. Hence

    T <= O(M poly(n)) + sum_(k=1)^n (M/2^k) 2^k poly(n)
      = M poly(n).

An input counter and the stack of at most n+1 unfinished subtree representatives occupy poly(n) bits. Only one compression runs at a time and uses poly(n) space. The original stream is not reread: all later whitebox evaluations use the stored compact representations, not the original table. On nonpromise inputs, a failed balanced split or path search returns a failure flag (abort or propagate it); all loops and PIT computations obey the same resource bound regardless. A leaf or k=1 direct case is harmless. This proves the theorem. QED.

Theorem E (DISJ). Given two sequential tables x||y, each separately promised to have width <=w in any unknown, possibly DIFFERENT order, run Theorem D on both. Store their compact evaluators. Then enumerate all M Boolean addresses a and test if x(a)=y(a)=1. This uses another M poly(n) time and poly(n) space; return DISJ accordingly. Thus the original uniform deterministic total-time model of rounds 50--52 admits an unconditional solver on the entire fixed-width promise, not merely the width-two case or occurrence-copy SAT subfamily.

The final enumeration is essential to the resource accounting. This is NOT a poly(n)-time terminal decoder and does not contradict round 51's linear-update/short-decoder equivalence to P=NP. The worst individual input update may take 2^k poly(n) after a block finishes; the bound is TOTAL time, not worst-case update time. Nor does the algorithm prove a small nonuniform streaming circuit with poly(n) size per position and short final decoder. Those more restrictive models require separate analysis.

## 7. Independent one-shot randomized jet-sketch result

This result was obtained first and explains the balanced split idea. It is not required for the deterministic theorem.

Work over Q as in round 52. Store J_I=partial_I f(z) through order 3w+1 at a single random integer point z. For any balanced cut S,B, define derived scalar functions L_J(x_S)=partial_J f(x_S,z_B) with J subset B, |J|<=w, and R_I(x_B)=partial_I f(z_S,x_B), |I|<=w. They are contractions with separate linear functionals on the omitted variables, so each has width<=w in its own induced order. Every derivative of these factors through order 2w+1 is a stored derivative of f through order 3w+1.

There is one event, of probability >=11/12, on which the round-52 truncated-rank and pivot-reconstruction properties hold simultaneously for the original f and for all these potential factors on all of their subcuts. To verify it, regard the z coordinates outside a factor as formal indeterminates and use Q(z_out) as coefficient field for the factor. Apply the round-52 generic jet rank lemma on the inside variables. For every factor/cut of symbolic rank r, select a nonzero minor of size min(r,w+1) in its low-order derivative matrix; each selected determinant is a polynomial in all z of total degree <=(w+1)n. The number of candidates is at most poly_w(n)*4^n (count all S, derivative indices and factor subcuts). Select R=2^O_w(n) larger than 12 times this count times (w+1)n and sample coordinates uniformly from an integer grid of that size. Schwartz-Zippel plus union bound preserves all minors. Specialization cannot increase symbolic coefficient rank; the surviving minors ensure the truncated rank after specialization equals the symbolic truncated rank. Therefore it is legitimate to choose the balanced cut and pivot derivative indices AFTER seeing the sketch; the guarantee covers every possible choice.

Find a balanced rank<=w cut using stored jets, choose an invertible derivative-evaluation minor P, and use the analogue of (1) with the derivative-defined L_J,R_I. This identity follows from their spanning the column/row spaces, with P the pairing matrix of the chosen functionals. Run the round-52 polynomial-space good-path search and reconstruction independently on each half-size factor, using its jet data. Complexity O(2^n poly(n)) by Theorem C's half-size accounting. The stored values and resulting rational matrix entries have polynomial bit lengths: each value is a sum of 2^n integer products with O(n^2) bits, and matrices use determinants of fixed order. Products and sums across n layers retain polynomial bit complexity. Accumulation uses M poly(n) time, poly(n) space. For all promised Boolean width-w inputs at length n, count at most 2^O_w(n log n) distinct functions and increase R to 2^O_w(n log n); a union bound then proves a universal deterministic advice point. This gives a one-shot nonadaptive linear jet summary with deterministic advice, and uniform randomized reconstruction. It does not give an explicit uniform hitting point. The deterministic merge of Sections 3--6 removes that need altogether by switching to whitebox access to previously reconstructed subtable representatives.

## 8. Counterexamples and reproducible small check

Rank of tensor flattening is NOT submodular even on the fixed-width Boolean promise. Take f=[x1=x2] AND [x3=x4]. It has a width-three OBDD in the displayed order. Over F_2 (also over Q), the empty cut has rank 1, singleton cuts {1},{3} have rank 2 each, and {1,3} has rank 4. Thus 2+2<4+1. Do not infer a submodular uncrossing property for rank.

An arbitrary balanced good cut need not extend to a good global order. Found and checked an explicit width-three example over F_2 by random search with seed 537, trial 19 (zero-indexed), n=8. Initial state 0, states 0,1,2, final outputs (1,0,0). Each row is a layer and contains the next-state pair for old state 0,1,2:

    [(0,2),(0,2),(2,0)]
    [(0,1),(1,1),(2,0)]
    [(0,1),(2,0),(2,2)]
    [(1,1),(1,1),(0,2)]
    [(1,2),(2,0),(2,2)]
    [(1,0),(1,2),(0,1)]
    [(2,2),(1,1),(2,1)]
    [(0,1),(0,0),(0,2)]

For S={4,5,6,8} the rank is 3, but for each i in S the rank of S minus {i} is 4. Thus no path through rank<=3 cuts reaches S. Its complement {1,2,3,7} has rank 3 too, but cannot be extended to the full set through good cuts by reversing a path to S. The true order 1,...,8 exists by construction. This is an exact finite computation using Gaussian elimination on binary row bitsets. Reproduction pseudocode: evaluate all 256 assignments in the displayed order; for each of the five cuts enumerate rows and columns in binary assignment order, build the binary matrix f(a,b), XOR-eliminate nonzero rows by their leading pivot, count pivots. The computation found ranks (3,4,4,4,4). It does not rely on a generic claim or a floating-point threshold. No full implementation of the GKST-based streaming algorithm or independent machine proof was performed.

This example is a negative control on the greedy order-extension strategy. Theorem C works precisely because it does NOT require a selected balanced cut to extend to a global good order: each scalar restriction has a good order of its own.

## 9. Audit and decision

| Claim | Status |
|---|---|
| Exact truncated cut rank for given constant sum of ROABPs | proved using GKST whitebox PIT |
| Half-size factorization and bounded-summand reset | proved |
| Uniform deterministic one-pass reconstruction for all fixed w | proved, total M poly(n) time and poly(n) space |
| DISJ for two arbitrary-order fixed-width OBDDs | solved in the original total-time model |
| One-shot randomized jet summary / deterministic advice variant | proved, separate result |
| Arbitrary good balanced cut extends to a good order | disproved by explicit width-three example |
| Rank submodularity | disproved |
| Poly(n) worst-case update and short final decoder | not established |
| General fixed-cap succinct DISJ refuter | OPEN |
| NP not subset P/poly / P vs NP | OPEN |

A: no class separation from these upper bounds; the prior general fixed-cap refuter benchmark retains its separation implication. B: equality-pair, explicit width-three example and prior CNF controls; the entire bounded-width Boolean promise is now a negative control. C: ordinary deterministic algorithm eliminates the candidate even without free PH gates. D: no circular use of P=NP, no oracle pricing or general PIT assumption; known whitebox PIT is enough. E: primary GKST proof and current literature checked as specified, exhaustive priority not established. F: fixed w, unknown vs all orders, different factor orders, disjoint-product closure, term reset, total vs worst-update time, final decoding, field and malformed input cases explicit. G: the result eliminates a full candidate model by a new algorithm, not merely an exponent refinement. No claim of optimal hidden dependence on w, which may be enormous via GKST.

Decision: close the entire fixed-width OBDD/ROABP promise as a lower-bound candidate in the original deterministic total-time streaming model. Do not optimize w, the jet order, or the search exponent as a P-vs-NP main route. The remaining general succinct-DISJ problem is still open; no implication from a different representation-class learner's difficulty to DISJ hardness. Next work should return to the direct constructive-separation framework rather than select another arbitrary restricted learner: inspect the exact Student-Teacher refuter quantifiers and model hypotheses in TR25-045 and test a resource-preserving mechanism for constructing a refuter against a classical one-tape/streaming lower bound, with a direct P!=NP implication and explicit locality control. The 2025 result about palindrome and one-tape nondeterministic time implies fixed-polynomial circuit lower bounds; do not silently identify it with NP not subset P/poly. No new direct separation proof is claimed here. The major positive outcome is that a specific candidate was eliminated unconditionally instead of being declared hard because its order-learning subproblem was open.


## Auditor revision (2026-12-15, second AI audit, run 257)

Scope: whole file read line by line; Sections 2 to 6 and 8 audited step by step with tests (audits/scripts/audit_obdd_deterministic_balanced_merge_pass1.py, audits/scripts/audit_obdd_deterministic_balanced_merge_pit.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md); Section 7 by reasoning with one identity tested. Not audited: Section 1 (GKST not read, fetch refused), Section 9 beyond its table.

Verdict: second AI audit: no gap found. No GAP, no ERROR, seven MINOR. Conditional on a whitebox identity test for a constant sum of bounded-width ROABPs with different given orders: GKST Theorem 3.2 (not read) or Lemma A of round 61, whose proof was checked and whose literal implementation agrees with brute force. No statement of the original text was changed.

1. MINOR, Lemma A: the exponent of "poly(k)" depends on w; in Theorem D the identity test runs on up to 2 w^2 + 4 w^6 summands (264 for w = 2).
2. MINOR, identity test: in the round-61 replacement the programs must first be padded to a common variable set; then its induction is complete.
3. MINOR, Theorem D: the sum over heights is n M poly(n).
4. MINOR, off the promise: every non-failure output is exact, but success does not certify width w (functions of true width 3 were compressed with w = 2 in 5 of 8 runs).
5. MINOR, Section 7: union bound, bit lengths and the advice variant are sketched and were not tested; conditional on round 52.
6. MINOR, Section 8: [x1=x2][x3=x4] has ROABP width two, so rank is not submodular already there.
7. MINOR, Section 9, first row: read "conditional on GKST 3.2 (not reproved) or on round 61 Lemma A" for "proved using GKST".

Toy implementation of Lemma A, Lemma B, Theorem C, Theorem D (identity test replaced by evaluation of the stored representation): exact on 138 hidden-order OBDDs with n <= 8, w <= 4, invariants (at most w^2 terms, width <= w) at every node; Theorem C with the cut forced to S = {4,5,6,8} of Section 8: exact.
