# Double covers of quartic exterior forms over F2: research notes

Status: working notes, 2026-11-27. Nothing here has been peer reviewed. Proofs marked [C] were
taken from the shared ChatGPT session and checked only by experiment; proofs marked [N] were
worked out in this session. None of this bears on P vs NP: every positive result is a
fixed-parameter algorithm for a special structure, and the hardness results point the other way.

## 0. Setting

V is an N-dimensional vector space over F2, X = V* its dual. In characteristic 2 the exterior
algebra Lambda(V) is commutative with v^2 = 0. For an even-degree element Q, E(Q) is the
divided-power exponential; in any basis E(Q) = product over the monomials m of Q of (1 + m).
E(Q) does not depend on the basis (lift to Z, where gamma_j(Q) = Q^j/j!, and reduce mod 2).

Problem EVAL: given Omega in Lambda^2(V) and Q in Lambda^4(V), compute
Z(Omega, Q) = coefficient of the top monomial in E(Omega) E(Q).
Combinatorially: the parity of the number of partitions of the variable set into chosen
2-monomials of Omega and 4-monomials of Q. With Q = 0 this is a Pfaffian (polynomial time).

Filtration: for a subspace U of V, F^b_U(d) = Lambda^b(U) ^ Lambda^(d-b)(V): in a basis adapted
to U every monomial has at least b factors from U.

Cover parameter: b2(Q) = min { dim U : Q in F^2_U(4) }.
Slice parameter for a 3-form T: sigma(T) = min { dim U : T in F^1_U(3) }.

Contraction criterion [C]: Q in F^b_U(d) iff every (d-b+1)-fold contraction of Q by functionals
from the annihilator W = U^perp vanishes. For (d,b) = (4,2): Q(W, W, W, X) = 0.

## 1. Evaluation given a cover [C], verified

Theorem 1. Given U of dimension k with Q in F^2_U(4), Z(Omega, Q) is computable in
O*(2^k) time.

Method. Take a basis x_1..x_k of U, extend by y_1..y_m. Every monomial of Omega + Q has at most
two y's, so over the coefficient ring R = F2[x]/(x_i^2) the system is quadratic in y:
A(x) + sum c_i(x) y_i + sum B_ij(x) y_i y_j. The y-top coefficient is a Pfaffian (= hafnian in
char 2) of the 2m x 2m matrix [[B, C],[C, J+I]], C = diag(c_i). Finally extract the x-top
coefficient of E(A) * Pf.

Implementation used here (pipe.py): compute in F2[x] without the relations, extract the
multilinear top coefficient by inclusion-exclusion over the 2^k subsets p (substitute x_i -> t
for i in p, else 0, read the coefficient of t^k), and compute each Pfaffian in F2[t] as
sqrt(det) at points of GF(256) followed by interpolation.

Evidence: 230/230 agreement with brute-force DP for N = 8..16, k = 2..4 (116 nonzero), and
12/12 consistency between planted and independently found covers for N = 20..24.

## 2. Deterministic exact search for a cover [N]

Theorem 2. There is a deterministic algorithm that decides b2(Q) <= k and outputs a cover,
in time 2^O(k^2) poly(N). (The ChatGPT session had a one-sided-error randomized version.)

Residual lemma [C]. Let P be a subspace of the unknown cover U*, V = P + V' a complement, and
U' = U* ∩ V' (so U* = P + U'). Writing a tensor T in F^b_{U*}(d) by number j of P-factors,
T = sum_J p_J (x) T_J, each coefficient T_J in Lambda^(d-|J|)(V') must lie in
F^(b-|J|)_{U'}(d-|J|). Coefficients with |J| >= b impose nothing.

Algorithm. State: P (inside U*), and a set of global tasks (T, d, b), each asserting
T in F^b_{U*}(d). Start with P = 0 and the single task (Q, 4, 2).
1. Compute all residual tasks relative to P. If none is nonzero with b >= 1, return P.
2. If dim P = k, fail. Otherwise take a residual task (T, d, b) with d - b minimal.
3. Branch A: assume T in Lambda^d(U'). Add Supp(T) to P (forced when d = b).
4. Branch B (only if d > b): let K_T = Supp(T)^perp in V'*. Take a subspace D of V'* with
   D ∩ K_T = 0 and dim D = min(k - dim P + 1, dim Supp(T)). For each nonzero delta in D add the
   task (i_delta T, d-1, b) and recurse.

Correctness.
- Soundness: the returned P is verified directly against Q.
- Completeness: suppose U* exists with P inside it, and let W' = U'^perp in V'*.
  If Supp(T) is inside U', branch A is valid. Otherwise W' is not inside K_T, so W' + K_T
  strictly contains K_T; it has codimension at most dim U' <= k - dim P, so it meets D
  nontrivially (by dimension when dim D = k - dim P + 1, and because D is a full complement of
  K_T otherwise). Pick delta = alpha + kappa in D with alpha in W', kappa in K_T. Then
  i_delta T = i_alpha T, which is nonzero (delta is not in K_T) and lies in F^b_{U'}(d-1)
  because contracting by an element of U'^perp never removes a U'-factor. So the new task is
  valid and nonzero.
- Progress: a branch-B step lowers d - b by one for the task chosen next; since d - b <= 2
  throughout, after at most two B-steps a task with d = b appears and branch A is forced,
  which adds at least one new dimension to P (a nonzero tensor on V' has nonzero support).
- Cost: at most (1 + 2^(k+1))^2 branches per extraction and at most k extractions.

Evidence (dc.py): exact agreement with brute force over all subspaces on 149/149 tensors at
N = 6 and 60/60 at N = 7; 40/40 hidden planted covers found at N = 10..14.

## 3. Flattening lower bound [N]

Let M_Q : Lambda^2(X) -> Lambda^2(V), alpha ^ beta |-> i_beta i_alpha Q.

Theorem 3. b2(Q) >= rank(M_Q) / (N - 1).

Proof. Let U be a cover of dimension k, V = U + V', Q = Q2 + Q3 + Q4 by number of U-factors,
Q2 = sum_{a<b} u_a u_b B_ab with B_ab in Lambda^2(V'). Every double contraction of Q lies in
Lambda^2(U) + U ^ V' + span{B_ab}, of dimension at most C(k,2) + k(N-k) + C(k,2) = k(N-1). QED

Consequences. A random quartic has rank(M_Q) close to C(N,2), hence b2 >= about N/2: the
double-cover method only helps structured inputs.
The bound is not a constant-factor approximation: for t disjoint monomials rank(M) = 6t,
N = 4t, so the bound is 2, while b2 = 2t by Theorem 4.
Evidence (lb.py): never violated in 240 exact comparisons; tight in 228.

## 4. Additivity [N]

Theorem 4. If Q1, Q2 live on V1, V2 with V = V1 + V2 direct, then
b2(Q1 + Q2) = b2(Q1) + b2(Q2).

Proof. (<=) Take the sum of covers. (>=) Let W = U^perp for a cover U of Q1 + Q2, and W_i the
projection of W to X_i. For w, w', w'' in W, (Q1+Q2)(w,w',w'',.) = Q1(w_1,w'_1,w''_1,.) +
Q2(w_2,w'_2,w''_2,.) and the two summands lie in V1 and V2, so each vanishes. Hence W_i is a
valid annihilator for Q_i and codim W_i >= b2(Q_i). Since W is inside W_1 + W_2,
codim W >= codim W_1 + codim W_2. QED

Evidence: 40/40 hidden direct sums (search fails at budget a+b-1, succeeds at a+b).
Corollary: an instance that splits into blocks can be searched block by block.

## 5. NP-completeness [N]

For a graph G = ([n], E) let T_G = sum over edges e = {i,j} of a_e x_i x_j, a 3-form on n + |E|
variables, and Q_G = p ^ T_G with one more variable p.

Theorem 5. (a) sigma(T_G) = VC(G). (b) If E is nonempty, b2(Q_G) = VC(G) + 1.
Hence deciding b2(Q) <= k is NP-complete (membership: guess U, verify by linear algebra).

Notation. Write w in X as (xi, alpha), xi in F2^n, alpha in F2^E. Then
T_G(w, w', w'') = sum_e perm of the 3x3 matrix with rows (alpha_e, xi_i, xi_j).
For a pure vector w = (0, alpha): T_G(w, w', w'') = B_alpha(xi', xi''), where
B_alpha = sum_e alpha_e (x_i ^ x_j).
For a subspace W let Y = projection of W to the xi-coordinates and A = {alpha : (0,alpha) in W};
dim W = dim Y + dim A, so codim W = r + c with r = codim Y, c = codim A.
Order the edges by decreasing i + j (ties arbitrary). Put Y and A in reduced row echelon form
with leading entries at the smallest index: Y has basis y^v (v in pivot set S, non-pivots R,
|R| = r) with y^v supported on {v} and non-pivots larger than v; A has basis alpha^e (e in
pivot set F, non-pivots C, |C| = c) with alpha^e supported on {e} and non-pivot edges later
than e, i.e. of sum at most that of e.

Proof of (a). (<=) U = span of x_v over a vertex cover. (>=) Let W have codimension k with
T_G(W,W,W) = 0; in particular B_alpha(Y,Y) = 0 for all alpha in A. Suppose a pivot edge
e = {u,v} has both endpoints in S. In B_{alpha^e}(y^u, y^v) = sum over e' = {i,j} of
alpha^e_{e'} (y^u_i y^v_j + y^u_j y^v_i), a nonzero term needs e' = e or e' later than e
(so i + j <= u + v), and {i,j} matched to indices >= u and >= v respectively (so
i + j >= u + v with equality only for e' = e). Only e' = e survives and contributes 1,
a contradiction. So every edge is a non-pivot edge or has an endpoint in R, and R together
with one endpoint of each edge in C is a vertex cover of size at most r + c = k. QED

Proof of (b). (<=) U = span of p and x_v over a vertex cover. (>=) Let W in X' = X + <pi>
(pi dual to p) have codimension k with Q_G(W,W,W,X') = 0. Note
Q_G(w1,w2,w3,w4) = sum_i p(w_i) T_G(others).
Case 1: W inside X = ker p. Then T_G(w1,w2,w3) = Q_G(w1,w2,w3,pi) = 0, so codim_X W >= VC(G)
by (a) and k = codim_X W + 1.
Case 2: otherwise W0 = W ∩ X has codim_X W0 = k, and with w* in W, p(w*) = 1, we get
T_G(w2,w3,x) = Q_G(w*,w2,w3,x) = 0 for all w2,w3 in W0, x in X. Two consequences:
(i) B_alpha(y, xi) = 0 for all alpha in A, y in Y and ALL xi in F2^n;
(ii) y_i y'_j + y_j y'_i = 0 for every edge {i,j} and all y, y' in Y.
From (i): if a pivot edge e = {u,v} had a pivot endpoint u, then
B_{alpha^e}(y^u, e_v) = sum over e' = {v,i} of alpha^e_{e'} y^u_i; the term e' = e gives 1,
and any other needs i < u (e' later than e) and i > u (support of y^u), impossible.
So every pivot edge has both endpoints in R. If F is nonempty, pick u on an edge of F:
R minus {u} still covers F, so VC(G) <= (r - 1) + c = k - 1. If F is empty then c = |E|,
and (ii) forces Y to be a proper subspace, so r >= 1 and k >= 1 + |E| >= 1 + VC(G). QED

Evidence (r3.py): on 67 graphs with 3..5 vertices, the exact search (after a random basis
change) returned sigma = VC(G) and b2 = VC(G) + 1 in every case.

Corollary 6 (conditional). The reduction is polynomial and maps parameter k to k + 1.
Vertex Cover has no 2^o(k) poly(n) algorithm under ETH (standard; citation to be added), so
deciding b2 <= k has no 2^o(k) poly(N) algorithm under ETH. Open: close the gap between
2^Omega(k) and the 2^O(k^2) of Theorem 2.

Related work caveat. Brand, Kaski and Wang (ESA 2026) prove NP-hardness of slice strength and
two-slice strength for multilinear polynomials in characteristic zero, the latter by a
reduction from vertex cover. Theorem 5 is the alternating, characteristic-2 analogue for a
different parameter; the idea of reducing from vertex cover is not new.

## 6. Results from the ChatGPT session not re-proved here [C]

- s(Q) (strength as a sum of products of 2-forms) equals half the minimum rank over an affine
  space of alternating matrices; exact formula rank(B)/2 for "paired" tensors.
- The graded-power height h(Q) satisfies h <= s, with a family having h = 1, s = Theta(t).
- Evaluation is parity-W[1]-hard parameterized by h (or by a single cover).
- b2(Q) = 2 iff dim Ann(Q) >= 2; coordinate covers can be arbitrarily worse than linear ones.
Strength itself is a known notion (Green-Tao; Ananyan-Hochster; Bik-Draisma-Eggermont for
alternating tensors).

## 6a. Round 5 additions [N]

Stress test of Theorem 5: 14 further graphs with 5..6 vertices and 5..7 edges (N up to 14),
all with sigma = VC(G) and b2 = VC(G) + 1. Total 81 graphs, 0 failures.

Theorem 7 (cover plus exceptions). Let Q = Q' + Q'' where b2(Q') <= k and Q'' consists of t
monomials in the input coordinates, the split being given. Then Z(Omega, Q) is computable in
O*(2^t) cover-evaluations, i.e. 2^t * 2^O(k^2) poly(N) including the searches.
Proof. E(Q) = E(Q') * product over the t monomials m of (1 + m). Expanding gives one term per
set S of pairwise disjoint exceptional monomials; its top coefficient is Z of the system
obtained by deleting the variables of S. Deleting coordinates projects a cover of Q' onto a
cover of the restricted Q', so each term is an instance of Theorem 1. QED
Evidence (r5b.py): 60/60 agreement with brute force, N = 10..12, k = 2..3, t = 2..4.
This class is strictly larger than bounded b2 (one extra monomial on fresh variables raises
b2 by 2 by Theorem 4, but costs only a factor 2 here). Finding the best split is open.

Observation on the k^2 exponent. A single residual 2-form task B of rank 2*rho requires
U ∩ Supp(B) to contain a subspace whose annihilator is isotropic; the minimal choices are the
Lagrangian subspaces of a 2*rho-dimensional symplectic space, and there are
prod_{i=1..rho} (2^i + 1) = 2^Theta(rho^2) of them. So any search that enumerates local
solutions task by task needs 2^Omega(k^2) steps in the worst case; a 2^O(k) algorithm would
have to choose among them without enumeration. This is an obstacle for the method, not a
lower bound for the problem.

## 6b. Round 6: the cover problem is a known problem in disguise

Reframing. Q in F^2_U(4) iff W = U^perp satisfies Q(W,W,W,X) = 0, i.e. W is a totally
isotropic subspace of the alternating trilinear MAP phi_Q : X^3 -> V. Hence
b2(Q) = N - alpha(phi_Q), where alpha is the maximum totally-isotropic dimension.
Likewise sigma(T) = N - alpha(T) for the 3-form T, and the residual 2-form tasks are the
maximum isotropic space problem for alternating matrix spaces.

Prior art found (not yet read in full):
- Bei, Chen, Guan, Qiao, Sun, "From independent sets and vertex colorings to isotropic spaces
  and isotropic decompositions" (ITCS 2020 / SIAM J. Comput. 2021): maximum independent set
  reduces to the maximum isotropic space problem for alternating matrix spaces.
- Qiao and coauthors on Turan/Ramsey problems and isotropy indices for alternating
  multilinear maps, where totally isotropic spaces are treated as the analogue of
  independent sets.
- Blaser, Ikenmeyer, Lysikov, Pandey, Schreyer: slice rank of 3-tensors is NP-hard, via the
  Sawin-Tao link between slice rank and hypergraph vertex cover.
- "The planted tensor problem over finite fields: algorithms and cryptography"
  (arXiv 2609.31256): algorithms for planted totally-isotropic spaces of alternating
  bilinear maps over finite fields.

Consequences for novelty. Theorem 5(a) is at best a variant of known results (independent
set <-> isotropic space; vertex cover = n - independent set) and should be presented as
such. The parameter b2 is not new as an object; what may still be new is (i) the link from
isotropic spaces of phi_Q to parity evaluation of quartic Grassmann sums (Theorem 1),
(ii) the fixed-parameter algorithm by codimension (Theorem 2), (iii) Theorems 3, 4, 7 in
this form. All of (i) to (iii) still need checking against the papers above.

Recognition of the Theorem 7 class: only the trivial N^(4t) enumeration of exceptional
monomials is known to me; no fixed-parameter recognition found this round.

## 6c. Round 7: what the isotropic-space papers contain, and a 2-approximation

Read (first 100k characters of each): Bei-Chen-Guan-Qiao-Sun (arXiv 1904.03950) and the
planted tensor paper (arXiv 2609.31256). Found there: NP-hardness of maximum isotropic space
via independent set; enumeration of all isotropic spaces in q^(n^2/6 + O(n)); polynomial-time
recovery when the isotropic dimension exceeds n/2 through shrunk subspaces and
non-commutative rank; alpha(A) = n - ncrk(B) for bipartite spaces. NOT found there: any
algorithm parameterized by codimension, any direct-sum additivity statement, anything on
trilinear maps. So Theorems 2 and 4 are not anticipated by these two papers (other papers
unchecked), while Theorem 5(a) is a variant of their NP-hardness.

Theorem 8 (2-approximation in the bilinear case) [N, possibly folklore].
Let A be a space of alternating n x n matrices, ncrk(A) = min over subspaces W of
n - dim W + dim A(W), and k(A) = n - alpha(A) the least codimension of a totally isotropic
subspace. Then ncrk(A)/2 <= k(A) <= ncrk(A).
Proof. If W is isotropic of codimension k then A(W) lies in the annihilator of W, of
dimension k, so ncrk <= n - (n-k) + k = 2k. Conversely let W' attain ncrk and put
W'' = { w in W' : w^T A w' = 0 for all A in A, w' in W' }. W'' is isotropic and
dim W'' >= dim W' - dim A(W') = n - ncrk. QED
Since ncrk is computable in deterministic polynomial time over any field (Ivanyos, Qiao,
Subrahmanyam; Garg, Gurvits, Oliveira, Wigderson; citations to be added), k(A) has a
polynomial-time 2-approximation, and the proof is constructive given a maximally shrunk
subspace. For 3-forms this approximates sigma_2(T) = min dim U with T in Lambda^2(U) ^ V,
taking A = { i_x T }.
Evidence (r7.py): brute force over all subspaces of F2^6 on 297 random spaces of 1..4 forms:
no violation; observed (ncrk, k) pairs (2,1), (4,2), (5,3), (6,3), (6,4).
Open: the same for the trilinear map phi_Q, i.e. for b2 itself.

## 6d. Round 8: a shrinkage sandwich for b2 itself [N]

For a subspace W' of X let S2(W') = span{ Q(w, w', . , x) : w, w' in W', x in X } (a subspace
of V), and nu(Q) = min over W' of codim W' + dim S2(W').

Theorem 9. nu(Q)/2 <= b2(Q) <= nu(Q).
Proof. If W is totally isotropic of codimension k then every Q(w,w',.,x) vanishes on W, so
S2(W) lies in U = W^perp and nu <= 2k. Conversely, given W' put W'' = W' ∩ S2(W')^perp.
For w1,w2,w3 in W'' and any x, Q(w1,w2,w3,x) is the pairing of Q(w1,w2,.,x) in S2(W') with
w3 in S2(W')^perp, hence 0. So W'' is totally isotropic of codimension at most
codim W' + dim S2(W'). QED
Evidence (r8.py): brute force over all subspaces of F2^6 on 68 tensors, no violation;
observed (nu, b2) pairs (3,2), (4,2), (5,3).
Caveat. Unlike ncrk in Theorem 8, nu is quadratic in W' and no polynomial-time algorithm for
it is known to me, so Theorem 9 is a structural statement, not yet an approximation
algorithm. Open: compute or approximate nu; alternating minimization (fix one argument,
optimize the other by an ncrk computation) is the obvious heuristic.

Literature check for Theorem 8: one search found the ingredients (shrunk subspaces, radical
spaces rad_A(S)) in the Qiao-group papers but no statement of the sandwich. Treat as
folklore until checked with an expert.

## 6e. Round 9: negative result on the obvious heuristic

Alternating minimization for the two-sided shrinkage objective
codim W1 + codim W2 + dim span{Q(w1,w2,.,x)}, started from W1 = X, with each half-step solved
exactly by brute force over all subspaces of F2^6 (r9.py). The isotropic space it returns
(W1 ∩ W2 ∩ S^perp) was always valid but far from optimal: on 59 tensors with b2 in {2,3} it
returned codimension 4 in 15 cases and the trivial codimension 6 in 44. So the heuristic
from the trivial start is useless at this size; N = 6 is also too small for an
approximation ratio to mean much. A fair test needs N around 20 or more and a real
non-commutative-rank routine, which is not implemented here. NP-hardness of nu: not attempted.

## 6f. Round 10: the method is not specific to quartics [N]

Theorem 10 (general degree). Let P = P_2 + P_4 + ... + P_2r with P_d in Lambda^d(V), and let
Z(P) be the top coefficient of the product of E(P_d). Suppose U of dimension k satisfies
P_d in F^(d-2)_U(d) for every d (in an adapted basis each monomial has at most two factors
outside U). Then (a) given U, Z(P) is computable in O*(2^k) time; (b) such a U of dimension
at most k can be found deterministically in 2^O(k^2) poly(N) time.
Proof. (a) is the argument of Theorem 1 verbatim: over R = F2[x]/(x_i^2) the system is
quadratic in the remaining variables, whatever the x-degree of the coefficients. (b) is the
search of Theorem 2 started from the tasks (P_d, d, d-2); every task has d - b = 2, so the
analysis (at most two contraction steps per extraction) is unchanged. QED
Combinatorially: parity of perfect matchings of a hypergraph that becomes a graph after a
HIDDEN linear change of variables removes k directions.
Evidence (r10.py): systems with quadratic + quartic + sextic parts, structure hidden by a
random basis change, cover found by the search, value compared with brute force:
74/74 agreement (50 with a sextic part), N = 10..12, k = 3..5.

Remark (tightness, conditional, unverified). Every instance on N variables has a cover of
dimension at most N - 2, so an O*(2^o(k)) evaluation algorithm would count exact covers by
4-sets modulo 2 in 2^o(N) time. I expect this to contradict the parity version of ETH via a
linear-size parsimonious reduction from 3-SAT, but I have not checked that such a reduction
is in the literature. If so, the 2^k in Theorem 1 is optimal up to the constant in the
exponent.

## 6g. Round 11: scale test and literature for the evaluation idea

Fast evaluator (r11.py, numpy determinants over GF(256)): agrees with brute force 25/25 at
N = 10..14, then runs where brute force is out of reach, with a planted cover given:
N = 30, k = 4: 1.7 s; N = 40, k = 4: 2.5 s; N = 50, k = 5: 8 s; N = 60, k = 5: 14 s;
N = 60, k = 6: 27 s (1,100 to 2,600 quartic terms). In all 5 large cases the value computed
through a different valid cover of dimension k + 1 was identical. Five cases is a
consistency check, not a proof of correctness at scale.

Literature (two searches). Related but different: Curticapean and Dell, "Modular counting of
subgraphs" (parity of k-matchings via determinants; patterns a few vertices away from
matchings); Curticapean and Xia on perfect matchings in apex graphs; Cygan et al.,
"On problems as hard as CNF-SAT" (parity versions of set cover / set partitioning under
SETH). Nothing found that evaluates hypergraph perfect-matching parity through a hidden
linear modulator to graphs. The tightness remark in 6f is still unverified: the closest
statement found is for parity Set Cover under SETH, not for 4-uniform exact cover under ETH.

## 6h. Round 12: polynomial-time cover recovery when the flattening bound is (nearly) tight [N]

Refinement of Theorem 3. M_Q is symmetric with zero diagonal over F2, so its rank is even;
hence rank(M_Q) <= k(N-1) rounded down to an even number.

Theorem 11 (kernel recovery). Let Q in F^2_U(4), dim U = k, W = U^perp, and define the
deficiency e = k(N-1) - rank(M_Q) >= 0. Let K = ker M_Q inside Lambda^2(X) and
K_W = K ∩ Lambda^2(W).
(a) K_W has codimension at most e in K, and codimension at most C(k,2) in Lambda^2(W).
(b) If e = 0 and C(k,2) < N - k - 1, then K is inside Lambda^2(W), the support of K is
    exactly W, and U = Supp(K)^perp. So U is the unique cover of dimension k and is found
    by one kernel computation on a C(N,2) x C(N,2) matrix.
(c) In general, t random elements of K all lie in K_W with probability at least 2^(-te);
    when they do and their joint support is W, U is recovered and verified. This gives a
    randomized 2^O(e) poly(N) algorithm (one-sided: any output is verified).
Proof. M_Q maps Lambda^2(W) into Lambda^2(U), of dimension C(k,2), so
dim K_W >= C(N-k,2) - C(k,2) = C(N,2) - k(N-1) = dim K - e. That is (a). For (b): e = 0
gives K = K_W. A subspace of codimension C(k,2) in Lambda^2(W) cannot sit inside
Lambda^2(W0) for a hyperplane W0 of W, since that has codimension N - k - 1 > C(k,2).
(c) is immediate from (a). QED

Evidence.
- r12b.py, dense random basis change, N = 12..16, k = 2..5: recovered in 68/68 instances
  with e <= 3; e = 4 recovered in 10/18 within 4,000 tries (expected: about 2^12 needed).
- r12c.py, full pipeline (kernel recovery, then fast evaluation) with NO cover given:
  N = 30..60, k = 3..5, 2,600 to 50,000 quartic terms, deficiency 1 or 2. Recovered
  subspace equal to the planted one in 7/7; search 0.1 to 1.0 s, evaluation 0.7 to 16 s.
  At N = 60 the whole computation takes about 17 s.

Scope. This solves the generic planted regime. It does not help when e is large: sparse or
structured Q, in particular the NP-hard graph instances of Theorem 5. The exact search of
Theorem 2 remains the only general method. Compare the planted-isotropic-space literature,
where recovery is polynomial above dimension n/2 by shrunk subspaces; Theorem 11 is the
analogous statement for the trilinear map phi_Q, via the flattening instead of ncrk.

## 6i. Round 13: cheaper recovery at larger deficiency [N]

Improvement to Theorem 11(c). Sample single kernel elements instead of triples. An element
of K_W has support inside W, so its support has codimension at least k; a kernel element
outside K_W typically has near-full support. Keep an element only if its support has
codimension at least kmin = ceil(rank/(N-1)) (the flattening lower bound), accumulate the
supports of kept elements, and verify once the accumulated codimension drops to the budget;
restart after 60 consecutive rejections. Each sample is good with probability at least
2^(-e), so the expected cost is about 2^e samples instead of 2^(3e). This is a heuristic
argument: a polluting element (outside K_W but with deficient support) forces a restart,
and I have not bounded how often that happens.
Evidence (r13.py), same 70 instances for both methods, N = 14..18, k = 3..5, budget 6,000:
  e <= 3: both recover 62/62; total samples 7,195 (triples) vs 474 (singles).
  e = 4..7: triples 2/5, singles 5/5 (336 to 2,797 samples).
  e >= 9: neither recovers (0/3).
So the practical reach moved from e <= 3 to e <= 7.

## 6j. Round 14: what the deficiency is [N]

Write Q = Q2 + Q3 + Q4 by number of U-factors and Q2 = sum_{a<b} u_a u_b B_ab with B_ab
alternating (N-k) x (N-k) matrices. Define the k(N-k) x k(N-k) symmetric block matrix
H_Q = sum_{a<b} (E_ab + E_ba) (x) B_ab (block (a,b) is B_ab, diagonal blocks are zero).

Theorem 12. If the B_ab are linearly independent, then e = k(N-1) - rank(M_Q) = corank(H_Q).
In particular e does not depend on Q3 or Q4, e has the parity of k(N-k), and for k = 2,
e = 2 corank(B_12).
Proof. In the decomposition Lambda^2(X) = Lambda^2(W) + W^W' + Lambda^2(W'), M_Q has block
form [[0,0,G],[0,H,C],[G^T,C^T,D]], where the columns of G are the B_ab. If G has full
column rank C(k,2), elimination gives rank(M_Q) = 2 C(k,2) + rank(H), and
k(N-1) - 2 C(k,2) = k(N-k). H has zero diagonal and is symmetric, so its rank is even. QED
Evidence (r14.py): 102/102 instances with independent B_ab, N = 10..16, k = 2..5, three
densities, structure hidden by a random basis change. When the B_ab are dependent the
formula fails (a guessed correction term 2(C(k,2) - g) was right in only 8 of 16 cases, so
no formula is claimed there).

Meaning. Kernel recovery (Theorem 11) is cheap exactly when the "two-in, two-out" part of Q
is nondegenerate as the block matrix H_Q. Dense random Q2 gives e in {0,1,2}. Sparse Q2 has
many zero rows in H_Q (pairs (u_a, y_i) that occur in no monomial), each adding to e; the
graph instances of Theorem 5 are of this kind, consistent with their hardness.

Remark (degree 6, untested). For P6 in F^4_U(6) the flattening Lambda^2(X) -> Lambda^4(V)
maps Lambda^2(W) into Lambda^4(U), so the same kernel-support recovery should apply when
the remaining blocks are injective; a dimension count suggests this needs k >= 4.

## 6k. Rounds 15-16

Round 15: PAPER.md written (theorems renumbered 1..10); proofs of the search, the
NP-completeness theorem and kernel recovery re-read line by line, no gap found.
Round 16: (a) degree-6 kernel recovery works as predicted (k = 5: 22/22; k = 4: 6/18, the
failures being degenerate B). (b) Prior art for the evaluation mechanism: Bjorklund,
"Exact Covers via Determinants" (STACS 2010) already combines determinants with
inclusion-exclusion over a vertex subset to get O*(2^(n(k-2)/k)) for exact cover by k-sets.
The evaluation theorem is therefore a parameterized, basis-free form of a known technique.
(c) No parity-ETH lower bound for exact cover by 4-sets found; tightness remark unverified.

## 6l. Round 17

Read Bjorklund 2010 in full (summary in PAPER.md, Section 2): randomized decision only, no
parameterized, parity or derandomized statement. Coordinate vs linear modulator sizes on
hidden planted instances (r17.py): 10 vs 3, 13 vs 4, 12 vs 4, 12 vs 4, 15 vs 5 for
N = 20..40; all recovered by the kernel method and evaluated consistently with the planted
cover (5/5).

## 6m. Round 18

Two negative observations added to PAPER.md Section 2: linear modulators give parity only
(random edge weights break the cancellations), and there is no linear analogue of
Bjorklund's random split. Packaging: grassmann.py (solve = kernel recovery, fallback exact
search, fast evaluation; self-test 40/40 vs brute force, 39 by kernel, 1 by exact search)
and README.md mapping every table row to a script.

## 6n. Round 19

Hidden direct-sum decomposition through the centroid, then per-block exact search
(r19.py): works when blocks are nondegenerate (centroid dimension = number of blocks);
solved hidden sums with total cover up to 9 at N = 24, verified by brute force. Fails on
degenerate blocks (huge centroid) and is limited by the 2^k evaluation beyond k about 10.
Details in PAPER.md Section 6.

## 6o. Round 20

Batched evaluator r20.py: 6x faster (k = 12, N = 32 in 32 s). Hidden block sums with total
cover 12 solved end to end in about a minute (2/2, consistent with planted cover).
Degenerate blocks still break the centroid step.

## 6p. Round 21

r21.py: recursive Fitting-idempotent splitting of the centroid fixes the degenerate-block
failure; 14/14 hidden block sums solved (10 vs brute force, 4 vs planted cover); one cover
found was smaller than the planted one (11 vs 12). grassmann.solve now tries kernel
recovery, then block decomposition, then exact search, and uses the batched evaluator.

## 6q. Round 22

Monte Carlo of corank(H_Q) for random B_ab (r22.py): matches the random alternating-matrix
law; at most 6 in 7,200 trials, <= 3 in about 97% for k >= 3. PAPER.md abstract and
experiments table refreshed with rounds 19 to 22. The combined recursive solver (agenda
item 1) was not attempted this round.

## 6r. Round 23

Combined solver r23.py (centroid split, then kernel recovery per block, then exact search):
5/5 hidden sums of dense blocks, N up to 42, planted subspace recovered exactly.
Bug found and fixed: recover2 with a generous dimension budget returns valid but
non-minimal covers; call it with increasing budgets. grassmann.find_cover patched the same
way. EMAIL_DRAFT.md written for the user (nothing sent).

## 6s. Round 24

User pointed to github.com/brilliant-hq/pequalnp-proofs (and its pull requests). Cloned and
read: Lean 4 project, 21,629 files, about 1.68M lines; Outside/ holds 20,264 submitted lemma
files (15,302 L_meta, 3,723 R_meta, 535 L_lib, 227 L_pcx, 71 L_gct, 52 L_clb, ~350 V_meta);
255 open and 102 closed pull requests, one lemma file each. It explicitly does not claim
P vs NP is settled. Relevant to us: GCT helpers use Hessian-rank and isotropic-subspace
dimension bounds (BlockIsotropic.lean, Corank.lean, MignonRessayre.lean, Sigma4Space.lean).
Lean toolchain is not installed here and cannot be installed (no network), so nothing can be
checked against it from this session.
Also this round: minimality certificate corollary (58/60 covers certified).

## 6t. Round 25: the repo's GCT program and what transfers

What it does (from the docstrings of lean/PEqualNP/Gct/L*.lean; I read statements, not
proofs, and ran nothing):
- Subspace reduction (L-gct-035, border version L-gct-069): if every linear subspace L with
  perm_m vanishing on y + L has dimension at most k, then every (border) determinantal
  expression of perm_m has size at least m^2 - k.
- Ceiling (L-gct-044): every zero lies on a zero space of dimension at least 2m - 2, so the
  method cannot exceed about m^2 - 2m.
- Current assembled bound (L-gct-070): border determinantal size n of perm_m satisfies
  3n >= 2m^2 - 10m + 11, i.e. about 0.667 m^2, above the m^2/2 of Mignon-Ressayre
  (L-gct-009). I have not checked this against the literature.
- Level spaces: subspaces L with perm_n(J + t) = n! on L. Known in the repo: an example of
  dimension 2n - 3 for every n (L-gct-080); upper bound 3 for n = 3 (L-gct-094); 3 x q
  bound q + 1 (L-gct-156); a bound G on level spaces gives size
  >= (n+1)^2 + 1 - G - 2(n+1) (L-gct-077). The frontier files (Outside/L_gct_27x..303)
  are 4-row cases. Tools: Kneser's theorem for codes (Mirandola-Zemor), a sharp "Fermat
  lemma" (power sums p_2..p_k vanish on W implies k dim W <= M), Rado's theorem.

Transfer from us to them: none found. A level space is a common zero subspace of the forms
e_d(t) = sum of d x d sub-permanents, d = 1..n, i.e. a single-cover (F^1) condition, while
our flattening bound is for the double-cover (F^2) condition. The analogous flattening bound
for F^1 gives codimension >= rank(Cat_{a,d-a})/(2 C(N+a-2,a-1)), which is at most about
N/(2a) + O(1): never better than the quadratic-form bound N/2. This is the known rank
barrier at m^2/2 that their subspace method exists to get around.
Transfer from them to us: the mirror-image principle (they need NO large zero subspace for a
lower bound; we need a large isotropic subspace for an algorithm), and the Kneser-for-codes
technique for diagonal-type forms, which could give lower bounds for b2 beyond additivity.
Possible contribution to them: numerical evidence on G(4), the largest level space of
perm_4 at J (is it 5 = 2n - 3?), by search over a finite field. Not done yet.

## 6u. Round 26: level-space experiment (negative)

Checked the repo first: for n = 4 the row-centred level-space problem is already settled
there (Outside/L_gct_217: dimension at most 5; Outside/L_gct_197: a witness of dimension 5;
Outside/L_gct_276 excludes a doubly centred witness of dimension 4). So n = 4 needs no
experiment; the frontier is n = 5.
Tool r26.py (F_7, greedy extension: solve the first-order linear conditions, then test
candidates exactly on a grid, random restarts). Results: n = 2 general: 1 (known 1);
n = 3 general: 3 (known 3, found in 2 of 40 restarts); n = 3 row-centred: 2;
n = 4 row-centred: 2, although 5 is known to exist; n = 5 row-centred: 1.
Conclusion: random greedy chains get stuck in small maximal level spaces and miss the rare
large ones, so this search gives no evidence about n = 5. A useful computation would need
an algebraic method (equations of the Fano scheme), not sampling. Line dropped.

## 6v. Round 27 items (done early on a stale heartbeat)

Kneser for codes as a lower-bound tool for b2: does not apply. In the repo it enters through
power sums: p_3 vanishing on W polarizes to <x*y, z> = 0, a statement about the
coordinatewise product W*W. For a quartic exterior form with disjoint monomials
Q = sum_i a_i b_i c_i d_i the cover condition Q(W,W,W,X) = 0 splits block by block into
"the projection of W to block i has dimension at most 2" (the 4x4 determinant of block i
must vanish on any three vectors of W), which gives codim W >= 2t directly, i.e. additivity
again; no product-of-codes structure appears. When monomials share variables the blocks
overlap and neither argument applies. Conclusion by argument, no experiment: no transfer.

Rank law for k >= 3: H_Q is NOT a uniform alternating matrix with zero diagonal blocks,
because its off-diagonal blocks B_ab are themselves alternating (and block (b,a) equals
block (a,b)). So the classical counts (MacWilliams; MacWilliams-Sloane) do not apply
directly and I have no proof. Recorded in PAPER.md as a conjecture supported by 7,200
Monte Carlo trials: corank(H_Q) follows the corank law of a uniform alternating matrix of
size k(N-k) in the limit.

## 6w. Round 28

New recovery method for large deficiency (r28.py, PAPER Theorem 6'): evaluation vectors x
with L_x = U + <x>; cost 2^(dim J) instead of 2^e. Recovers instances with e up to 21 that
sampling cannot; fails when junk is generic (dim J large). First version was too slow
(accepted every candidate and verified all pairs); fixed by keeping only the candidates of
maximal dimension. Integrated into grassmann.find_cover.

## 6x. Round 29: review of the pasted ChatGPT round (claimed 2^O(r^5) poly(n) algorithm for strength)

Claim reviewed: deciding whether Q = sum_{i<=r} A_i B_i (A_i, B_i 2-forms over F2) is
fixed-parameter tractable in r, time 2^O(r^5) poly(n). I saw only this one round; the
earlier rounds it cites were not available (Chrome not connected).

Verified here:
(1) Symplectic standard decomposition is legitimate in characteristic 2: x^2 = 0 for every
    2-form x, so the product map S^2(P) -> Lambda^4 factors through Lambda^2(P) and Q depends
    only on the symplectic space (P, omega), not on the hyperbolic basis. A Witt
    decomposition of P relative to H then gives the three blocks (a + b + c = r).
(2) dim Supp(H) <= 16 r^2: H has a basis of at most 2r elements of rank at most 8r.
(3) The new compression lemma (Sections 3 to 5 of the paste): the ideal
    I_R = sum_j R_j ^ Lambda^2(V) is graded with respect to V = D + X; the X-support X0 of
    the class of T is contained in pr_X(D_H); projecting the low-rank factors to D + X0
    keeps T + sum L'_i M'_i in I_R. Checked algebraically line by line, and numerically
    (r29.py): 60/60 random instances, identity holds and X0 inside pr_X(D_H).
(4) The identity behind evaluation by strength: E(A B) = 1 + A B over F2 (since
    (AB)^j/j! = j! gamma_j(A) gamma_j(B)), so Z(Omega, Q) is a sum of 2^s Pfaffian-type
    terms. r29b.py: E(AB) = 1 + AB in 60/60; Z by the 2^s expansion equals brute force 60/60.

NOT verified (the theorem rests on these):
(a) the "global candidate space" R_S(Q): computable in 2^O(r^2) poly(n), of dimension
    O(r^4), and containing H^{perp_omega} for some valid decomposition. This is the crux:
    it is what lets unknown high-rank factors be enumerated. I have not seen its definition
    or proof.
(b) the budgeted "cubic elimination" step used to reject inputs with no short decomposition.
(c) why the rank threshold is 8r.
So: the new lemma is correct; the main theorem is conditional on (a) to (c).

Consequence if it holds: evaluation would be fixed-parameter tractable in the strength s,
a class that contains bounded b2 (s <= C(b2, 2), while s = 1 allows b2 unbounded), and
would supersede the b2-based evaluation results of PAPER.md. It still gives parity only and
has no bearing on P vs NP, as the pasted text itself says.

## 6y. Round 30

User instruction: assume the ChatGPT recognition theorem is correct and continue.
Implemented evaluation by strength (r30.py, PAPER Section 6A): 4^s Pfaffian polynomials;
40/40 vs brute force; N = 60, s = 5 in 7.7 s; works where every cover has dimension >= N/2.
Everything about finding the decomposition is assumed, not verified.

## 6z. Round 31

Generic-case recovery of strength decompositions (r31.py; PAPER Theorem 12): low rank of
i_beta i_alpha Q detects T_alpha; linear equations then give P; symplectic reduction gives
the pairs. End to end with Theorem 11: N = 40, s = 4 in about 30 s, no decomposition given.
Works when N >= about 8s, fails below. Independent of the assumed ChatGPT theorem.

## 6aa. Round 32

- Structural claim behind Theorem 6' verified numerically (r32.py): on 58 planted instances
  with independent B_ab, every element of ker M_Q has zero Lambda^2(W') component (58/58).
- grassmann.solve_strength added (recover a strength decomposition, evaluate with 4^s
  Pfaffians); 4/4 vs brute force at N = 16, s = 2.
- Literature for strength recovery (one search): nothing found for sums of products of two
  2-forms over F2. Neighbours: fixed-parameter worst-case tensor decomposition
  (Bhargava-Shringi, deterministic 2^(k^O(1)) poly(n,d) for tensor rank k), and power-sum
  decomposition of random quadratics (Bafna, Hsieh, Kothari, Xu). The first has the same
  shape as the assumed ChatGPT theorem (2^poly(r) poly(n) for a rank-type parameter), which
  makes that theorem plausible in kind, not verified.

## 6ab. Round 33

Novelty of the assumed strength theorem (user question). Closest prior art:
Bhattacharyya, "Polynomial decompositions in polynomial time" (ESA 2014): for a prime field
with p > d and any fixed (k, Delta, Gamma), decides in poly(n) time whether a degree-d
polynomial is a fixed function Gamma of k polynomials of bounded degrees, and finds the
decomposition. Taking Gamma = sum of r products gives "strength <= r" for ordinary
polynomials in high characteristic, by higher-order Fourier analysis (regularity), with no
explicit dependence on r. Not covered there: characteristic 2 with degree 4 (p > d fails),
exterior forms, and an explicit 2^poly(r) bound. Also related: Bhargava-Shringi (tensor rank,
2^(k^O(1)) poly), reconstruction of depth-4 circuits with bounded top fan-in.

Attempt to remove N >= 8s from Theorem 12 (r33.py): grow T_alpha by linear consistency
(T_alpha is totally isotropic for the 3-form i_alpha Q) instead of a rank threshold.
Result: 0/17. The consistency constraints are too weak for the first few members, so false
members are accepted before they can be detected. Restriction stays.

## 6ac. Round 34

Mixed class (cover part plus s products), PAPER Theorem 13, r34.py: 30/30 vs brute force.
By adjoining one auxiliary variable per factor, strength evaluation becomes a special case
of cover evaluation (cost 5^s instead of 4^s). Abstract updated with the strength pipeline.

## 6ad. Round 35

Diagnosed the small-N failures of strength recovery by measuring rank histograms with the
planted factors (dbg35.py): contractions have rank at most N - 2, false hits have rank
N - 2 - 2j with probability about 2^(-C(2j,2)). Added an isotropy-consistency filter
(r35.py). Range improved from N >= 8s to N >= 4s + 6 (13/13 there, 0/8 below).
First version of the filter stopped collecting too early (counted false hits toward the
dimension target); fixed by re-collecting until the filtered set spans.

## 6ae. Round 36

Generic recognition of the mixed class (r36.py; PAPER Theorem 14): find W by the rank test
with threshold 4s + k and a dimension test rejecting alpha outside W; restricted strength
recovery; linear lifting. 11/11 for k >= 3 (N up to 26, s up to 2). k = 2 is degenerate
(Q_cov is a single product). Two earlier versions failed (contamination by wrong alpha).
Not done: scale test of r34 at N = 30; novelty search for Theorem 12.

## 6af. Round 37

grassmann.solve_any (cover, then strength and mixed in order of cost): 12/12 on a mixed bag
of hidden instances at N = 18..24, each identified as the right kind (r37.py); slowest
42 s (mixed, k = 3, s = 2, N = 24, after the cheaper structures were tried and rejected).
Added an early exit to strength recovery when no low-rank locus exists.
Literature: the rank-of-differential test is the principle of differential / MinRank
attacks in multivariate cryptography (Kipnis-Shamir; Fouque-Granboulan-Stern; Beullens);
cited in PAPER.md. Not done: scale test of the mixed pipeline at N = 36..40.

## 6ag. Rounds 38-39

Round 38: PAPER2.md, clean second draft (theorems renumbered 1..12, status labels).
Round 39: (a) k = 2 mixed case solved as "strength with one low-rank factor" (r39b.py):
the rank test loses the partner B0 of the decomposable factor; recover it by a linear
system. 11/11 at N = 16..24 (plain strength recovery: 0/8, r39.py part A). (b) Mixed
pipeline at scale, nothing given: N = 30, k = 4, s = 1: 7 s; N = 36, k = 4, s = 1: 7 s;
N = 30, k = 4, s = 2: 13 s; planted U recovered in all three. (c) ⊕ETH is a standard
hypothesis (Curticapean-Xia define it); the reduction needed for the tightness remark was
not found.

## 6ah. Round 40

Reconstructed the candidate-space lemma of the assumed theorem. C_r(Q) = forms vanishing on
all pairs whose double contraction has rank <= 4r. Proved: H^{perp_omega} inside C_r(Q)
(identity omega(L,F) = F(alpha,beta)). Tested (r40.py, r40b.py): Phat = P for N >= 6 in 480
cases, so C_r(Q) inside P; excess only at N = 4, 5. Unproved: Phat = P in general.
Regression of r37.py after adding the low-rank step: 10 of 12 finished correctly within
280 s, the two slowest mixed cases did not finish (slowdown caused by trying the low-rank
variant early); plan reordered so cheap pure-strength attempts come first.

## 6ai. Round 41: review of the pasted "mixed strength is NP-complete" round

Setting: R_G = a * sum_e u_i u_j x_e (this is our p ^ T_G), decompositions sum A_l B_l with
A_l, B_l in U (x) Y, Y = <a, x_e>. Checked by hand:
- coefficient of y y' is F_y J F_y'^T + F_y' J F_y^T (F_y = n x 2r matrix of y-coefficients),
  so T_e = L J F_e^T + F_e J L^T and F_e J F_e'^T symmetric. Correct.
- max-rank lemma (A_v(K) inside W cap W^perp over the algebraic closure): both halves
  correct; the pencil argument needs an infinite field, hence the scalar extension, and all
  later statements are dimension counts, which survive extension. Correct.
- D = LJ(N), Psi(K) inside D ^ U, image of P_G in Lambda^2(U/D) of dim <= s, dim D + s <= 2r.
  Correct.
- near-independent set, K_n bound n - O(sqrt n), blow-up with M = 4n^3, ceiling formula,
  reduction size O(n^8) variables, NP membership. Correct as far as I can check.
Numerical check r41.py: 40 random relation-satisfying spaces (graph start, random maximal
extension), GF(256) generic u0: lemma and bound dim F <= s + (n-1) eta hold 40/40.
Verdict: I found no error. Status [checked by hand + tested], not independently reviewed.
Meaning: a HARDNESS result for a restricted strength notion. It does not transfer to
ordinary strength (factors in Lambda^2(U+Y)) and says nothing toward P = NP.

## 6aj. Round 42: ordinary strength is strictly below mixed strength; parity-P hardness of Z

(a) Triangle counterexample (r42.py, r42b.py, exhaustive over F2). For G = triangle,
R_G = (u2 u3 + u1 a)(u2 x12 + a x23 + u3 x13), so ordinary strength is 1. Exhaustive search:
924 quadrics A admit a cofactor, none of them with both factors in U (x) Y. So s_mix = 2 = vc
and s = 1. Two disjoint edges, P4, C4: not strength 1 (exact, via annihilator A R = 0).
(b) General product shape: (a l + P)(a X + S) = a(l S + P X) + P S, with P S = 0 when
P = u_j u_k and S in the ideal (u_j, u_k). One product covers a star or a triangle.
So s(R_G) <= min number of stars and triangles partitioning E(G). K_4: 2 < vc = 3.
(c) Slice bound [proved, given exterior slice rank of T_G = vc]. Apply d/da to
a T_G = sum A_i B_i and set a = 0: T_G = sum l_i B_i + m_i A_i. Hence vc/2 <= s(R_G) <= vc,
and the triangle shows the factor 2 is attained.
Consequence: the mixed NP-completeness does not transfer by "the loss is sublinear";
the loss can be a factor 2, and factor-2 gaps for vertex cover are not known NP-hard.
(d) Parity-P hardness of evaluation [proof sketch, uses the standard fact that parity
X3C is parity-P complete under parsimonious reductions; to verify]. Given triples T on
3q points, add a new point y_t per triple (one more dummy if |T| - q is odd), let
Q = sum_t y_t * t and Omega = complete graph on the y points. Edges cannot touch the old
points, so Z(Omega,Q) = #X3C * (number of perfect matchings of a complete graph on the
unused y) = #X3C * (2m-1)!!, which is odd times #X3C. So Z = parity of exact covers.
A polynomial algorithm for Z on all inputs gives parity-P = P, hence NP in RP.

## 6ak. Round 43: the parameters on the hard instances; exact strengths

(a) Hard instances Q_T = sum_t y_t * t (from X3C, 3q points). Coordinate covers: choose
points S and triple-variables Y'; need every triple to have >= 2 points in S, or to be in Y'
with >= 1 point in S. r43.py: exact b2 equals this coordinate optimum in 8/8 small cases.
Lower bound: restricting to q pairwise disjoint triples (set other y_t = 0) and using
additivity over disjoint supports, b2(Q_T) >= 2 * (max packing). So on EVERY yes-instance
b2 >= 2q = 2n/3, and cover-based evaluation costs at least 2^(2n/3) there.
For strength no unconditional lower bound yet; under parity-ETH any constructive
decomposition must have s = Omega(n) on hard instances, otherwise 4^s is subexponential.
Reading: both parameters are forced linear on the hard instances. The algorithm route
through these parameters cannot give polynomial time; it can only compete on the base of
the exponent.
(b) Exact ordinary strengths from vc/2 <= s and the star-or-triangle construction:
s(K_4) = 2 (vc = 3); t disjoint triangles: s = t = vc/2 exactly. Small exact values
(edge 1, P3 1, triangle 1, 2K2 2, P4 2, C4 2, K4 2) all equal tau(G) := min number of
stars and triangles partitioning E(G).
Conjecture C: s(R_G) = tau(G). On triangle-free graphs tau = vc, and vertex cover is
NP-hard on triangle-free graphs, so Conjecture C would make ORDINARY strength NP-hard.

## 6al. Round 44: Theorem D, an unconditional strength lower bound

Write E(Q) = sum_j gamma_j(Q), gamma_j = degree 4j part (sum of products of j monomials
with disjoint supports). Let d(Q) = max j with gamma_j(Q) != 0.
Theorem D [proved]. s(Q) >= d(Q).
Proof. E(Q1 + Q2) = E(Q1) E(Q2) (a shared monomial contributes (1+m)^2 = 1). For a monomial
a = xy and a quadric B: E(aB) = prod_j (1 + a b_j) = 1 + aB since a^2 = 0. Then
E(AB) = prod_i (1 + a_i B) = 1 + AB since B^2 = 0. So E(sum_{i<=s} A_i B_i) =
prod (1 + A_i B_i) has degree at most 4s. QED
Corollaries. (1) q disjoint quartic monomials have strength exactly q. (2) For the hard
instances Q_T, gamma_q(Q_T) = sum over exact covers C of x_all * prod_{t in C} y_t, distinct
monomials for distinct covers, so gamma_q != 0 iff an exact cover EXISTS (not only parity).
Hence s(Q_T) >= q = n/3 on every yes-instance, unconditionally, and 4^s >= 2^(2n/3), the
same exponent as the cover bound of round 43. (3) Contrapositive: a decomposition of Q_T
with fewer than q products is a certificate that no exact cover exists. Strength
decompositions act as refutations; how short they can be on no-instances is a proof
complexity question (open).
Test r44.py: 15 random sums of products, no violation. The recovery heuristics
(decompose3, decompose_lowrank) fail on padded R_G even for the triangle and K_4, where
decompositions exist, so they say nothing about C_5. Conjecture C lower bound: no progress.

## 6am. Round 45: strength refutations are sound but incomplete

For Q_T: d(Q_T) = nu(T), the matching number of the triple system (the y tags prevent
cancellation). So Theorem D reads s(Q_T) >= nu(T).
Theorem E [proved, given exterior slice rank of T_G = vc(G)]. For each point i let G_i be
its link graph (edge jk for each triple ijk). Then s(Q_T) >= vc(G_i)/2.
Proof: d/dx_i of sum A B is sum (dA) B + A (dB), a slice decomposition of the link cubic
T_{G_i} with 2s terms. QED. So s(Q_T) >= max(nu(T), max_i vc(G_i)/2).
Incompleteness. T = all triples through one point, n = 3q, q >= 2: nu = 1, no exact cover,
but the link is K_{n-1}, so s >= (3q-2)/2 >= q. The certificate "s < q" does not exist for
this no-instance. Strength refutations are not a complete proof system; no NP vs coNP
leverage from Theorem D as it stands.
Cover analogue: b2(Q_T) >= 2 nu(T), so b2 < 2q also refutes; equally incomplete (two
cliques of sizes not divisible by 3 have b2 about n - 2).
Exact small values (r45.py): two triples sharing a pair: s = 1; all 4 triples on 4 points:
s = 1; two triples sharing one point: s = 2 > nu = 1; triples 123,145,246: s >= 2 > nu = 1.
External: several outlets report that OpenAI and Anthropic posted claimed refutations of
ETH in late October 2026 (deterministic 2^o(n) 3-SAT, with counting). Not verified here.
If correct, the parity-ETH remark of 6ak is void, and on sparse instances such an
algorithm would asymptotically beat every 2^(cn) evaluation we have.
C_5 exact test: not attempted this round.

## 6an. Round 46: the ETH refutation, primary source read

Source: github.com/anthropics/formal-math, folder eth (README, paper.pdf pages 1-6 read;
Lean not built here). Claim: deterministic counting of satisfying assignments of k-CNF in
2^O(min{k^2 n loglog n / sqrt(log n), k m / sqrt(log m)}), Lean statement in
MainResults.lean, axioms only the three standard ones per the README. The paper says the
result does not bear on P vs NP directly and is purely asymptotic (no gain over 2^n
unless n > 10^10000 for m = 5n). Same repo has a vp-vnp folder (not read).
Technique: write the count as a sum of products on a graph (a closed tensor network with
arbitrary integer node weights), recurse by merging nodes into K classes; the gain comes
from rewriting a crossing of two edges as a signed sum of terms that have low rank by rows
or by columns (SWAP = I - 2 singlet per bit; Hurwitz eight-square identity), and
contracting different terms in different orders. No matrix multiplication, no Pfaffians.
Relation to us: (1) same spirit as E(AB) = 1 + AB and the cover trick: expand a hard gadget
into few terms each of which is cheap; their measure is (row rank)(column rank) per term.
(2) Their sum (2) allows arbitrary node weights, so the exact COUNT of partitions into
edges and 4-sets is such a sum when every point lies in boundedly many sets: for sparse Q
that gives 2^o(M), asymptotically better than our 2^(cN) parity algorithms, and it counts.
(3) For dense Q (M up to N^4) their bound is useless and ours (2^k, 4^s) still applies.
Consequence: on sparse hard instances the algorithm side is no longer ours to win
asymptotically. What stays ours: the structural theorems (D, E, cover/strength sandwich,
recognition, hardness) and the dense regime.

## 6ao. Round 47: Lemma F and the cut-rank evaluation (transfer from the ETH paper)

Lemma F [proved]. For any P, R with zero constant term, E(PR) = 1 + PR. Hence
E(sum_{j<=r} P_j R_j) = prod_j (1 + P_j R_j) = sum_{J} prod_{j in J} P_j R_j.
Proof. For a monomial p, E(pR) = prod_j (1 + p r_j) = 1 + pR since p^2 = 0; then
E(PR) = prod_i (1 + p_i R) = 1 + PR since R^2 = 0 in characteristic 2. QED
(Generalises E(AB) = 1 + AB from quadrics to all degrees, e.g. linear times cubic.)
Theorem G [proved, tested r47.py 12/12]. Split V = V_a + V_b, F = Omega + Q = F_a + F_b + C
with C the crossing part. Let rho be the F2-rank of the coefficient matrix of C
(rows: monomials on V_a, columns: monomials on V_b); C = sum_{j<=rho} P_j R_j. Then
  Z = sum_{J subset [rho]} top_a(E(F_a) P_J) * top_b(E(F_b) R_J).
So rho is the exact analogue of "bits on an edge" in the ETH paper's equation (4), it is
computable in polynomial time for a given cut, and for Q = 0 it is the cut-rank of the
graph (rank-width). Cost with brute-force halves: about 2^(rho + N/2).
Why it does not rescue the dense regime: for generic dense Q the matrix has rank of order
N^3, far above N/2. On sparse expanding instances rho is linear in the number of crossing
sets; that is exactly where the ETH paper's crossing rewrite is needed, and it applies
because their node weights are arbitrary integers (lift our 0/1 values, reduce mod 2).
New parameter: rank-width of (Omega, Q). Open: a tree dynamic program with 2^O(rho) states.

## 6ap. Review of the pasted "Bogolyubov" round (r48.py)

- Lemma 1 (Bogolyubov over F2^r, W inside 4S, codim <= 2/alpha^2): standard, proof correct.
- "Common elimination" tau(W) <= 2 Rmax(W) (W a space of alternating forms, tau = least
  dim D with W inside D ^ V): not shown in the paste; I proved it. Let F in W have maximal
  rank rho, K = ker F. For G in W with h = rank(G|K): Schur complement on the H block gives
  rank(F+G) >= 2h + rho - rank G, so 2h <= rank G <= rho. Hence Rmax(W|K) <= rho/2 and
  tau(W) <= rho + tau(W|K) <= 2 rho by induction. Valid over every field, no pencil
  argument needed. Brute force: 0 violations in 19944 pairs.
- Main Theorem 1 (low-rank density <= sqrt(2/(r-8R)) under condition (E)) and Main
  Theorem 2 (subspace of dim ~ (1/2) log r with min rank > r/16): follow correctly.
- Main Theorem 3 (rank of the product map >= (1/2) r log r) uses the "high-rank injection
  theorem" from a round I have not seen: [assumed]. Its k = 1 case checks out: for a
  quadric of rank >= 6 the kernel of multiplication on quadrics is spanned by F itself.
- Remark: Theorem 1 does not need Fourier analysis for its qualitative content; (E) plus
  common elimination already says every bounded-rank subspace of B has dim <= 8R.
Relevance: a structural lower bound on products of an optimal factor space, conditional on
(E). No link to P vs NP beyond that.

## 6aq. Round 48: Theorem H, evaluation by rank-width of (Omega, Q)

For a variable subset A let Pspace(A) be the span of the A-parts of crossing monomials
contracted against the outside (the row space of the cut matrix), rho(A) its dimension,
P_1..P_rho a basis, and phi_A(J) = top_A(E(F_A) prod_{j in J} P_j).
Theorem H [proved; tested r48b.py 14/14 against brute force]. For A = A1 + A2:
(i) every P_j of A and the part C_12 of F crossing only A1|A2 is a polynomial of degree at
most 1 in each of the two child bases (bilinear plus linear terms): contract the crossing
sum of the child cut against functionals on the other parts;
(ii) E(C_12) is the image of the formal product prod(1 + p_i q_l) (Lemma F);
(iii) hence phi_A(J) = sum over formal monomials p_I q_L of prod_{j in J} P_j * E(C_12)
of phi_A1(I) phi_A2(L). Leaves are single variables, Z = phi_V(empty).
Cost 2^O(rho) poly(N) for a binary tree whose cuts all have rank at most rho.
Comparison (examples): q disjoint quartic monomials have cover number 2q and strength q
(Theorem D) but cut rank at most 2 on the natural tree; conversely Q = 0 with Omega a graph
of large rank-width has cover number 0 and unbounded cut rank. So rank-width is
incomparable with cover number and strength: a third tractable class.
Note E(Q) is basis independent (Lemma F: E of a product of linear forms is 1 + product),
so cut rank can also be taken with respect to any basis of V. Open: the basis-free version
(splits V = A + B into subspaces) and a single parameter dominating all three.
Status tags: results from ChatGPT rounds not seen here are now tagged [given] per the user.

## 6ar. Round 49: where the hardness sits; cut-rank wall; review of the derandomization round

Pasted ChatGPT round (deterministic rank certificates by conditional expectations,
deterministic compression to O(r^2) dimensions given the factor space): steps checked by
hand (3/8 success probability, 13/16 potential drop, affine bilinear probabilities,
4m bound); tau preservation [given]. Tooling for the strength machinery only.

Theorem J [proved given parity-X3C hardness on instances with point degrees <= 3; tested
r49.py 60/60]. Z(Omega, Q) is parity-P hard even when Q is a sum of pairwise DISJOINT
quartic monomials. Construction: one monomial y_t c_{i,t} c_{j,t} c_{k,t} per triple on
private copies; per point of degree d, d-1 auxiliary vertices joined to the copies by a
bipartite graph whose d x (d-1) matrix has all maximal minors 1 over F2 ([[1],[1]] or
[[1,0],[0,1],[1,1]]); complete graph on the y variables (plus a dummy for parity).
Consequences. (1) All hardness sits in the interaction of Omega with Q; Q alone is trivial.
(2) No parameter of Q alone that stays bounded on disjoint monomials can give tractable
evaluation for arbitrary Omega unless parity-P = P. Cover number and strength are Q-only
parameters and are, as they must be, unbounded there (2q and q). Rank-width of Q alone is
bounded there (<= 2), so Theorem H must charge for Omega: the hoped unification "Omega for
free plus rank-width of Q" is impossible.
Theorem I [proved, coordinate cuts]. For Q_T with every point in at most d triples, a cut
crossed by c monomials has rank >= c/(2d): each crossing monomial has its private y_t on
one side, giving a line of the cut matrix with a single 1; lines with y on side A are
independent as soon as their B-parts differ, and at most d triples share a B-part. So if
every cut with both sides >= N/3 is crossed by >= eps N monomials, every tree has a cut of
rank >= eps N/(2d). Theorem H hits the same linear wall on expanding instances.
Wick form (to verify next): for invertible Omega with inverse Theta,
Z = pf(Omega) * sum over sets S of pairwise disjoint monomials of pf(Theta restricted to
the union of S). For blocks of size 2 this sum is a single Pfaffian; for blocks of size 4
it is parity-P hard by Theorem J. That is the cleanest statement of the core problem.

## 6as. Review of the pasted "low-rank hardness" round

- MQ -> affine alternating rank <= 2: construction checked. With ab-coefficient 1 a rank-2
  form is uniquely (a + alpha)(b + beta); linear constraints kill the a p_i, b q_j, p p, q q
  coordinates, so z_ij = x_i y_j, and x = y makes every quadratic equation linear in the
  coordinates. Correct. (MinRank hardness is classical, Buss-Frandsen-Shallit; novelty of
  this variant not searched.)
- Span of rank <= 2 elements is NP-hard to compute (via the functional l = ab-coefficient):
  correct. No conflict with the [given] FPT theorem: enumeration over the 2^r elements of
  the space is FPT in r; only poly(r) algorithms are excluded.
- Under (E): rank-2 elements have pairwise disjoint supports; no 4-term relation (annihilator
  of a 3-dim C in Lambda^2 of a 4-space contains a decomposable by Chevalley-Warning, so
  tau(C) <= 2); hence a Sidon set. Correct. Linear independence: open, as the paste says.

## 6at. Review of the pasted "bounded-rank generated spaces" round

Checked by hand, all correct: m(C) >= m(C') + dim C' after killing Supp(F) (the
Lambda^2 D (x) Lambda^2 X component of FG is F (x) pi(G)); with (E) as a cumulative budget,
m(H_R) >= h^2/(2R) - h/2; degree d version m_d >= binom(ceil(h/R), d); faithful subalgebra
(A_1...A_t != 0, hence Lambda L -> Lambda V injective). The r^(7/5) balance uses the [given]
injection theorem.
Link to Theorem D: for Q = sum_{i<=s} A_i B_i, gamma_s(Q) = prod_i A_i B_i. So if the
product of all 2s factors is nonzero, d(Q) = s and the decomposition is OPTIMAL: an
optimality certificate checkable in one multiplication.

## 6au. Review of the pasted "filtration chain" round

Checked: K_i = {T in M : Omega_i T = 0} is increasing, F_i B lies in K_i, multiplication by
Omega_{i-1} maps F_i B onto Omega_i B with kernel F_i B cap K_{i-1}, so
dim K_i/K_{i-1} >= dim(Omega_i B) >= r - 2i^2 - i; sum = kr - k(k+1)(4k+5)/6; with
k ~ sqrt(r/2) this is (sqrt2/3) r^(3/2). Arithmetic and the independence argument of
section 9 are correct. Inputs taken as [given]: the annihilator bound (1) and a nonzero
product of length ~ sqrt(r/2). The degree-d block bound (7) not checked in detail.

## 6av. Round 50: Wick form verified; a wrong shortcut caught

Wick form [proved by Jacobi's complementary minor identity; tested r50.py 40/40]. For
invertible Omega with inverse Theta,
  Z(Omega,Q) = det(Omega) * sum over families S of pairwise disjoint monomials of Q of
               det(Theta restricted to the union of S)      (over F2, pf = det).
Equivalently Z = pf(Omega) * <E(Q), E(Theta)> (coefficientwise pairing). Duality: covering
all variables by Omega-edges and Q-blocks equals pf(Omega) times matching only the block
variables with propagator Omega^-1. The pairing is again a Z of standard form on doubled
variables: Omega' = Theta(x') + sum x_i x'_i.
Negative: I tried 1 + AB = E(A+B) + E(A) + E(B) to get 3^s instead of 4^s Pfaffians. False
(E(A) is not 1 + A for a quadric A); the test failed 14/30. The 4^s count stands: the
socle of F2[t,u]/(t^2,u^2) lies in every nonzero ideal, so no smaller quotient ring works.
Heartbeat interval changed to 5 minutes at the user's request.

## 6aw. Review of the pasted "full-rank contraction" round

Checked by hand: normal form F_w = v w + G(w); v-component of products
delta(w^z) = w G(z) + z G(w); modulo D (D inside W) only zbar Gbar(w) survives for w in D;
leading-monomial lemma dim(UC) >= q(h-2)/3; K_D = {w in D : F_w in D ^ V}; for rank >= 4,
Pr(w in K_D | w in D) <= 8 * 2^(k-r) via Gaussian binomials (k = r/3); so E|K_D| < 2 and
some D has q_D = k, giving m >= (2/27) r^2 - O(r) in the full-rank contraction case.
Improvement on the paste: the rank-2 contribution does NOT need the exponential density
theorem. The Sidon bound from the earlier round (verified, N_2 <= about sqrt2 * 2^(r/2))
gives N_2 * 2^(k-r) = O(2^(-r/6)), which is all that is used. So the full-rank case rests
only on verified steps.
Still [given]: the low contraction rank case (s <= r/4, bound 3r^2/32) from an unseen
round, needed for the universal r^2/62.

## 6ax. Round 51: the dual instance

Lemma K [proved from the Wick form; tested r51.py]. Let S = supp Q, Omega invertible,
Theta_S the S-block of Omega^-1. On doubled variables x_i, x'_i (i in S) put
F' = Q(x) + Theta_S(x') + sum_i x_i x'_i. Then Z(Omega,Q) = det(Omega) * Z(F').
So Z is computable in poly(N) + 2^O(rho') where rho' is the rank-width (Theorem H) of F',
an instance on 2|S| variables; all variables outside supp Q are eliminated by one matrix
inversion (a Schur complement).
Family: Theta with S-block of bandwidth 2 and random elsewhere, Q consecutive disjoint
4-blocks. Dual max cut rank 3, 5, 5 for |S| = 8, 12, 12, while the primal max cut rank on
the natural tree is 7, 7, 10 and grows with |R|; Z agrees with brute force where brute
force is feasible (2 of 2).
Evaluation parameter now: min(primal rank-width, dual rank-width), plus cover number and
strength. Hard instances (Theorem J) stay hard: their duals are instances of the same kind.

## 6ay. Round 52: the optimality certificate on planted decompositions

For Q = sum_{i<=s} A_i B_i, gamma_s(Q) = prod_i A_i B_i (degree 4s). If it is nonzero then
d(Q) = s and, by Theorem D, s(Q) = s: the decomposition is optimal.
r52.py, random quadrics: N = 10, 12 (s = 2), N = 14, 16 (s = 3): fires 163/163. At the
boundary N = 4s (the product is a single top coefficient) it fires about half the time
(96/200, 20/40, 3/6). So a generic planted decomposition with N > 4s is provably optimal;
strength of a generic sum of s products is exactly s there.
gamma_j(Q) is defined from Q alone; "s(Q) >= j" is certified in time about M^j (M the
number of monomials) by exhibiting a nonzero coefficient of gamma_j. Deciding gamma_q != 0
in general is NP-hard (exact cover).
ChatGPT's faithful-subalgebra theorem gives a nonzero product of about h/R factors, but
not of matched pairs A_i B_i, and gamma_j is a SUM over j-subsets of pairs, so it yields
no lower bound on d(Q) by itself. Only full faithfulness (all 2s factors) does.

## 6az. Review of the pasted "half-support elimination" round (cubics, lambda = slice number)

Checked by hand, correct: (1) half-support safe elimination: for A = i_x T of rank 2p with
Darboux basis, D = <a_1..a_p, b_1> has dim p+1 and lambda(T mod D) <= lambda(T) - 1
(if x does not kill an optimal U, project along a direction of U off ker x; if it does,
A lies in (U cap S) ^ S so dim(U cap S) >= p and D meets U). (2) Counterexample
T = sum u_i(a_i b_i + w v_i): D = <v_i> kills i_w T but lambda does not drop; the lower
bound lambda(sum u_i a_i b_i) = p is our Lemma F / Theorem D argument in degree 3.
(3) Cost k(k+3)/2 arithmetic. The bound lambda(T) <= 2 s(aT) is the d/da slice bound of
round 42. [given]: the small-bias search for a low-rank contraction.

## 6ba. Round 54: classification of s(aT) = 1

Setup: aT = AB, A = a l + A', B = a m + B' (primes free of a) iff T = l B' + m A' and
A'B' = 0.
Annihilators of a quadric A' in degree 2 (reduction to the support S by bidegree, then the
normal-form computations of r48.py): rank >= 6: only A' itself (computed for ranks 6..14);
rank 4: the 5-dimensional space of quadrics in Lambda^2(S) with zero pairing against A';
rank 2 (A' = xy): the quadrics x p + y q.
Lemma L [proved, with the rank >= 6 annihilator verified by computation up to rank 14].
s(aT) = 1 iff either T has slice rank <= 1, or T = l B' + m A' with A', B' in Lambda^2(S)
for one subspace S of dimension <= 4 and A'B' = 0. In the second case T lives on at most
6 variables.
Check against the exact values of r42.py: edge and P3 (slice rank 1) yes; triangle yes
(S = <u2,u3,x12,x13>, A' = u2 u3, B' = u2 x12 + u3 x13, l = u1, m = x23); P4 and C4 no
(supports of dimension 7 and 8); 2K2 no: T = e1e2e3 + e4e5e6 forces L = <l,m> = <p0,r0>
with one vector from each triple (the double contractions by L-perp must land in L), and
then A'B' = e2e3e5e6 mod L, nonzero. All six agree.
Reading: one product covers a star or a 6-variable "triangle-like" piece, as Conjecture C
predicts. For s >= 2 the obstruction is the syzygy sum A'_i B'_i = 0.

## 6bb. Review of the pasted "Moore truncation kernel" round

Checked by hand, correct: bounded-support elimination is preserved by the Moore map with
t = k + s (injective on K (x) W for dim W <= t, exterior powers of injections are
injective); representative sets of size binom(k+s, d); polynomial kernel for common
elimination tau(P) <= k of ANY alternating matrix space (reject rank > 2k, then s = 2k,
t = 3k, at most binom(3k,2) matrices on at most 9k^3 - 3k^2 dimensions; restriction to the
common support is safe); residual-rank preservation and the kernel for the deficiency
problem with bounded supports. Theorem 4 is immediate. tau(P) <= k contains vertex cover
(P spanned by u_i u_j over edges), so a polynomial kernel is the right kind of result;
technique is the representative-sets method (known genre, novelty not searched).
No transfer to quartics: as the paste notes, degree >= 3 has unbounded supports, so no
kernel for our cover number b2(Q) follows.

## 6bc. Round 55: syzygy identities for decompositions of aT

Write A_i = a l_i + A'_i, B_i = a m_i + B'_i, X_i = l_i B'_i + m_i A'_i (cubic),
W_i = A'_i B'_i (quartic), Y_i = l_i m_i W_i. Then T = sum X_i, sum W_i = 0.
(1) [proved] E(aT) = 1 + aT (Lemma F), so every elementary symmetric e_j(A_i B_i), j >= 2,
vanishes. For s = 2: W_1 = W_2 = W and T W = 0.
(2) [proved] E(T) = prod_i (1 + X_i + Y_i), hence
gamma_p(T) = sum over disjoint I, J with |I| + 2|J| = p of prod_{i in I} X_i prod_{j in J} Y_j.
Corollary: s(aT) >= d(T)/2 always; and if all W_i = 0 (each product is by itself a star or
a triangle-like piece of Lemma L) then gamma_p(T) = e_p(X) and s >= d(T).
So for a perfect matching p K_2 (d = vc = p), any decomposition of a T with fewer than p
products must use a genuine syzygy (some W_i != 0). For 3K_2 with s = 2 the case W = 0 is
excluded; the case W != 0 (W a quartic with two factorisations, T W = 0, and
gamma_3(T) = W (X_1 l_2 m_2 + X_2 l_1 m_1) equal to the top monomial) is OPEN.
(3) Example of a genuine syzygy in use: pqrs = (pq)(rs) = (pr)(qs) gives
a (l1 rs + m1 pq + l2 qs + m2 pr) = (a l1 + pq)(a m1 + rs) + (a l2 + pr)(a m2 + qs),
i.e. the 4-cycle tensor with 2 products. No gain (vc(C_4) = 2), but it is a third kind of
piece besides stars and triangles: a 4-cycle covered by a product pair. Conjecture C as
stated (stars and triangles only) should be read as "stars, triangles, and pieces that do
not beat vertex cover on triangle-free graphs"; the triangle-free lower bound s >= vc is
still the target.

## 6bd. Round 56: Theorem M, s(aT) >= d(T)

Theorem M [proved]. For every cubic T and a fresh variable a, s(aT) >= d(T).
Proof. Take aT = sum_{i<=s} A_i B_i and the notation of 6bc. Facts: X_i W_i = 0 (squares
vanish), W_i^2 = 0, and prod_i (1 + t W_i) = 1 for a formal t (set a = 0 in
E(aT) = 1 + aT and separate degrees). Since (1 + tW_i)^-1 = 1 + tW_i, for disjoint I, J
with K the remaining indices:
  X_I prod_{j in J}(1 + tW_j) = X_I prod_{i not in J}(1 + tW_i) = X_I prod_{k in K}(1 + tW_k),
the factors with i in I being absorbed by X_i W_i = 0. Comparing coefficients of t^|J|:
X_I W_J = 0 whenever |J| > |K|, i.e. |I| + 2|J| > s. Every term of gamma_p(T) in the
formula of 6bc is a multiple of some X_I W_J with |I| + 2|J| = p, so gamma_p(T) = 0 for
p > s. QED
Corollaries. (1) s(a T_{3K_2}) = 3; in general s(R_{pK_2}) = p.
(2) For graph tensors d(T_G) = nu(G) (matching number), so
        nu(G) <= s(R_G) <= vc(G)
for ORDINARY strength, improving vc/2 (nu >= vc/2). ChatGPT had this sandwich only for
mixed strength.
(3) Bipartite G: nu = vc (Konig), so s(R_G) = vc(G) exactly.
(4) Still open: triangle-free non-bipartite, first case C_5 (nu = 2, vc = 3).
Exact values now known: edge 1, P3 1, triangle 1, 2K2 2, P4 2, C4 2, K4 2, pK2 p, all
bipartite graphs.

## 6be. Round 57: Theorem M tested; C_5 partially analysed; a new suspicion

(a) r57.py: on 30 constructed decompositions with sum W_i = 0 (4-cycle pairs, triangle
pieces, refactorisation triples, combinations with random overlapping linear forms) the
degree of E(T) never exceeded 3s. Informative cases: 4-cycle pair and two triangle pieces
give degree exactly 6 where 9 was possible.
(b) C_5 with s = 2, case W = 0 (two Lemma L pieces). Star + triangle-like piece is
impossible: T mod l must live on <= 6 variables, but removing one linear form from T_{C5}
leaves support >= 7. Two triangle-like pieces need subspaces V_1, V_2 of dim <= 6 with
T in Lambda^3 V_1 + Lambda^3 V_2; for coordinate subspaces this is impossible by counting
along the cycle (arcs carry an odd number of variables). General subspaces and the case
W != 0: OPEN. So s(R_{C5}) in {2, 3} is not decided.
(c) Observation: every exact value known so far equals the MATCHING NUMBER nu(G):
edge 1, P3 1, triangle 1, 2K2 2, P4 2, C4 2, K4 2, bipartite graphs (nu = vc).
Competing conjectures for C_5 (nu = 2, vc = 3, stars-and-triangles number 3):
  C  : s = 3 (then triangle-free blow-ups give NP-hardness of ordinary strength);
  C' : s(R_G) = nu(G) for all G (then ordinary strength of graph tensors is in P and this
       family carries no hardness). The triangle (factor-critical, s = nu = 1) is the
       template; Tutte-Berge suggests (c-1)/2 products for a factor-critical component.
Deciding C_5 separates them.

## 6bf. Round 58: graded reformulation and search for C_5 (half done)

Review of pasted ChatGPT round (dual formula for the deficiency optimum, contraction
structure, 2^O(k) gap algorithm k vs 4k^2+5k): steps checked by hand, correct; the
factor-4 "rectangular compression" is [given].

Graded ansatz. Take A_i quadrics in y = (u_1..u_n, a) and B_i = sum_e x_e lambda_{i,e} with
lambda linear in y. Then sum A_i B_i = a T_G iff for every edge ij the cubic a u_i u_j lies
in A_1 Y + ... + A_s Y. So define sigma_gr(G) = least number of quadrics in the exterior
algebra on (u, a) whose ideal contains a u_i u_j for all edges; s(R_G) <= sigma_gr(G) <= vc(G)
(quadrics a u_i for a cover). Triangle: the single quadric a u1 + u2 u3 (4 solutions).
This is a problem on n + 1 variables only; the edge variables are gone.
Search for C_5 with two quadrics A_i = a l_i + A'_i (r58b.py): 94 of the 186 choices of
(l_1, l_2) finished, 98.6 million pairs tested, none works. Remaining 92 cases next round.
A negative result will only show sigma_gr(C_5) = 3, not s(R_{C5}) = 3: optimal
decompositions need not be graded.

## 6bg. Round 59: graded verdict for C_5; three more pasted rounds reviewed

Graded search finished (r58b.py + r59.py): all 186 choices of the a-parts (l_1, l_2), about
195 million pairs of quadrics A_i = a l_i + A'_i in the 6 variables (u, a): no pair has an
ideal containing the five cubics a u_i u_{i+1}. So sigma_gr(C_5) = 3 = vc [exhaustive].
Not yet a bound on s(R_{C5}): grading by x-degree shows a general decomposition gives
quadrics A0_i, B0_i (x-free parts) with sum A0_i B0_i = 0 and, for each edge,
a u_i u_j in the ideal generated by all A0_i and B0_i. So the remaining case for s = 2 is:
four quadrics in (u, a) with A0_1 B0_1 = A0_2 B0_2 whose ideal contains the five targets
(this is a NECESSARY condition; the graded case is B0 = 0).
Pasted ChatGPT rounds reviewed this hour:
- affine high-rank certificates, c(p,k) = (k+1)^2, sqrt(c) syndrome bound, S(n) <= 0.204 n^2
  [checked given the r(r-1) nonsingular-affine bound];
- three-group universal factor space, S(n) <= n^2/6, lower bound 0.0918 n^2 for universal
  spaces [checked];
- four groups with three colours, 7/48 n^2 [checked; 12-variable example verified by
  r59chk.py: 15 quadrics generate all 495 dimensions];
- six-group dimension obstructions (d >= 4), general framework lower bound
  a - sqrt(a^2 - 2b) [arithmetic checked; the 5/36 construction it refers to is [given];
  the unique-same-colour projection condition not checked in detail].
Worst-case strength: 0.046 n^2 <= S(n) <= 0.139 n^2 ([given] for 5/36, 0.146 verified).

## 6bh. Pasted ChatGPT round with a computational certificate: reproduced

Claim: 12 mixed "seed" quadrics for 6 groups x 3 colours pass five block rank tests, which
by an index-multiset argument gives universal factor spaces for all n and
S(n) <= u(n) <= (13/108) n^2 + O(n) (0.1204 n^2).
I ran the pasted script unchanged in logic (ext/gpt_fiveblock.py, standard library only):
all five blocks have full row rank, 1215, 4860, 7290, 14580, 29160, in 15 s. Reproduced.
The amplification argument (products preserve the multiset of inner indices, so the
residual map splits into blocks whose type is one of the five partitions of 4) reads
correctly. Status: [checked + reproduced]. Worst-case strength now
0.046 n^2 <= S(n) <= 0.1204 n^2.

## 6bi. Round 60: the W = 0 case for the 5-cycle is excluded (exact formulation)

Exact setting (a-formulation, 10 a-free variables): s(a T_{C5}) = 2 iff T = X_1 + X_2 with
X_i = l_i B'_i + m_i A'_i and A'_1 B'_1 = A'_2 B'_2 = W. Case W = 0: each X_i is a Lemma L
piece (slice rank <= 1, or triangle-like on a subspace V_i of dim <= 6).
- two stars: impossible, lambda(T_{C5}) = 3;
- star + triangle-like: T mod l would live on <= 6 dimensions; computed for all 1023
  linear forms l: the support of T_{C5} mod l has dimension >= 7 (r60b.py) [exhaustive];
- two triangle-like pieces: Xi_i = ann(V_i) would be two subspaces of V*, each of
  dim >= 4, with trivial intersection and T(xi, eta, .) = 0 across them. Exhaustive DFS over
  subspaces Xi_1 with pruning (r60.py; 198794 subspaces visited, complete in 3 s): none
  exists. Positive control (a triangle piece plus a star) is found by the same code.
So any 2-product decomposition of a T_{C5} needs a genuine cancellation W != 0. OPEN.
Pasted ChatGPT round (10 groups, 5 seed factors, S(n) <= n^2/10): its verification script
reproduced here (ext/gpt_ten.py): blocks 210, 840, 1260, 2520, 5040 all full rank.
[checked + reproduced]. Its 17-group candidate (0.0952) is unfinished by its own account.
Worst-case strength: 0.046 n^2 <= S(n) <= 0.100 n^2.
Reporting format from now on (user request): Proven / In progress / Next / Impact.

## 6bj. Pasted ChatGPT round: one block suffices; 17 groups, 19 seeds: reproduced

Reduction lemma [checked]: the largest block Psi_1111 is equivariant for
H = <(12),(34)>, a 2-group acting freely on the index arrangements (domain and target are
permutation modules), its H-coinvariants are Psi_22 (the four variables stay distinct
because they lie in four different groups), coinvariants are right exact and the
augmentation ideal of F2[H] is nilpotent, so Psi_22 onto implies Psi_1111 onto; the other
blocks are coinvariants of Psi_1111. Standard Nakayama argument, correct.
Certificate reproduced here (ext/gpt_seventeen.py): g = 17, 19 seeds, block (0,0,1,1) has
full rank 14280/14280 (6 s); base block 2380/2380.
Hence S(n) <= u(n) <= (55/578) n^2 + O(n) = 0.09516 n^2 [checked + reproduced].
Universal factor spaces: 0.09175 <= u(n)/n^2 <= 0.09516. The 18, 19 group runs not rerun.

## 6bk. Round 61: multiple factorisations are generic in small dimension; a sharper reduction

r61.py, 6 variables: EVERY nonzero quartic has thousands of factor spaces <A,B>
(18816, 6016, 4096 for dual rank 2, 4, 6), with members of all ranks. The expectation
"only pqrs = (pq)(rs) = (pr)(qs)" was wrong; classifying W will not settle C_5.
Sharper reduction [proved]. In T = l1 B1 + m1 A1 + l2 B2 + m2 A2 with the four linear forms
independent, put Lsp = <l1,m1,l2,m2> and Vbar = V/Lsp. The component of T in
Lsp (x) Lambda^2(Vbar) is canonical, so the quadrics A_i, B_i are FORCED modulo Lsp: there
is a linear map C: Lsp* -> Lambda^2(Vbar) depending only on T and Lsp. The cancellation
condition modulo Lsp says: the induced map Lambda^2(Lsp*) -> Lambda^4(Vbar),
lambda ^ mu -> C(lambda) C(mu), kills a NONDEGENERATE alternating form omega (the one whose
Darboux basis is the pairing (l1,m1),(l2,m2)). Necessary condition, finite to check:
enumerate the subspaces Lsp with T mod Lsp = 0 (equivalently T * a b c d = 0, which is
linear in the last vector) and test whether ker contains a rank-4 element.
Plan: 3-dim killers via T*a*b*c = 0 over the 174251 two-dim spaces <a,b>, then Lsp = killer
plus one more vector, then 4-dim killers containing no 3-dim killer.

## 6bl. Round 62: killers of T_{C5} classified; the mod-Lsp test does NOT exclude cancellation

(1) r62.py, complete over all 174251 two-dim spaces: T_{C5} has exactly 30 three-dim
killers L3 (T mod L3 = 0), all of the form <u_i, u_j> + <w> with i, j non-adjacent and w a
nonzero vector of <u_k, u_l, x_kl> for the remaining edge kl (5 * 7 = 35, minus 5 double
counts). No 2-dim killer (lambda = 3).
(2) r62b.py: 3740 four-dim Lsp = L3 + <z>. The forced-quadric kernel always has dimension
>= 3, and for 940 of them it contains a NONDEGENERATE omega. Example
Lsp = <u1, u2, u5, x34>, pairing (u1,u2), (u5,x34): forced A1 = x23 u3, B1 = 0,
B2 = x45 u4, A2 = u3 u4 modulo Lsp, and C(u1)C(u2) = 0 = C(u5)C(x34).
So the necessary condition modulo Lsp is satisfiable; it does not rule out s = 2.
Lifting attempt by hand for this Lsp: with A1 = x23u3 + x12u1, B2 = x45u4 + x51u1,
A2 = u3u4, B1 = 0 the linear equation holds exactly and the defect is
W_1 + W_2 = u1 u3 u4 x51; the Koszul trades (9 free linear forms) have not yet been
searched systematically. The 5-cycle is therefore genuinely undecided; a targeted search
for an exact 2-product decomposition on the 940 candidates is the next step.

## 6bm. Round 63: first exact search on a candidate; pasted round on supports

r63.py: candidate Lsp = <u1,u2,u5,x34>, pairing (u1,u2),(u5,x34). 3.6 million choices of
(A1, A2) = forced part plus trades b*phi (phi zero, a variable, or a sparse sum), each
followed by an exact linear solve for (B1, B2): no decomposition. Coverage: 8769 x 8769
single-variable trade combinations sampled at random (about 4 percent) plus sparse sums.
Not a proof.
Next and more promising: the DEPENDENT case m1 = m2 = w (Lsp = L3 = <u1,u3,w>). Then
T = u1 B1 + u3 B2 + w (A1 + A2), only A1 + A2 is forced, A1 is a FREE quadric, and the
identity reads A1 (B1 + B2) = (A1 + A2) B2: linear in A1 for fixed trades (6 linear forms),
so 11^6 single-variable trade choices can be covered exhaustively.
Pasted ChatGPT round: Omega_k = sum over all triples of x_i x_j x_l y_ijl (this is our hard
family Q_T with T = all triples). Support k + binom(k,3) and middle catalecticant rank
k(k-1): both checked; so support is not O(catalecticant rank), first exceeded at k = 8
(64 > 56). Strength <= binom(k,2) - floor(k^2/4) by Mantel: correct (same idea as the
pair-cover bound of 6am). Our lower bounds on this family: Theorem D gives floor(k/3),
Theorem E gives (k-2)/2; upper bound about k^2/4. The true order (linear or quadratic in
k) is open.

## 6bn. Round 64: dependent case, two runs

(a) r64.py: l1 = u1, l2 = u3, m1 = m2 = w for the five classes of w; all 11^6 = 1771561
single-variable trade choices for each w, exact linear solve for the free quadric A1:
no decomposition (8.86 million exact trials, complete within that trade class).
(b) r64b.py: exact test modulo L3 for EVERY dependent configuration: 30 killers L3, all
4-tuples (l1,m1,l2,m2) of vectors of L3 (zero allowed) spanning L3: 75600 configurations.
Modulo L3 the quadrics are forced up to kappa*F (F a free quadric), and the identity is
linear in F. Result: 73800 configurations are EXCLUDED rigorously (for all trades);
1800 pass, of which 480 have one form equal to zero (one product is then "slice times a
free factor") and 1320 have four nonzero forms.
Hand attempt on a passing one, (0, u2, u2+u3, u5): A1 = x12u1 + x23u3 + x34u4,
B2 = x34u4, A2 = x45u4 + x51u1 solves the linear part exactly and
A2 B2 = x51 u1 x34 u4, while A1 * (x51 u1) = that + x23 u3 x51 u1: off by one monomial again.
Status: cancellation case still open; the surviving configurations are listed in
r64_dep_pass.json and r62_bad.json.

## 6bo. Round 65: second-order test on the 4-dim candidates

Coordinates r_1..r_4 (RREF basis of Lsp) plus 6 free variables; unknown quadrics Q_j with
sum r_j Q_j = T and sum_{i<j} w_ij Q_i Q_j = 0 (only the alternating form w matters, by the
symplectic invariance of sum A_i B_i). Grading by r-degree, Q_j = C_j + Q_j^1 + Q_j^2.
r65.py: of the 5360 pairs (Lsp, nondegenerate w) passing first order, 255 pass the
second-order linear system (L2: sum r_j Q_j^1 = T^(2); I1: sum w_ij (C_i Q_j^1 + Q_i^1 C_j) = 0).
5105 pairs are excluded rigorously. Survivors include Lsp = <u1,u2,u3,u4> (four vertex
variables; there all C_i C_j vanish).
r65b.py: degree-1 solution spaces of the survivors have dimension 18 (160 cases), 22 (80),
35 (15). Third order with Q^2 = 0 (then only I2: sum w_ij Q_i^1 Q_j^1 = 0 remains):
3000 random points per survivor, no solution. Exhaustive enumeration (Gray code with
precomputed bilinear tables) is the next step; Q^2 != 0 after that.
Pasted ChatGPT round (mixed flattening): counterexample T_k = sum x_i x_j z_0 z_ij with
mixed rank 2k and support 1 + binom(k,2) [checked]; support <= c d / 2 [checked]; counting
bound 2^O(n r^1.5 + r^3.5) [arithmetic checked, core theorem given].

## 6bp. Round 66: third-order enumeration (Q^2 = 0), partial

r66.py, Gray-code enumeration of I2 on the degree-1 solution spaces of the 255 second-order
survivors: all 160 cases of dimension 18 exhausted, 40 of the 80 cases of dimension 22
exhausted, 209.7 million points, no zero. Not yet covered: 40 cases of dimension 22, the 15
cases of dimension 35, all cases with Q^2 != 0, and second order for the 1800 dependent
configurations.
Pasted ChatGPT round (localisation of linear syzygies): a relation sum F_i v_i = 0 forces
the combined factors G_j into W ^ V (W = span of the v_i), hence rank <= 2k; all such
relations live in U_low (x) S with dim S <= 2k^2. Both proofs checked by hand (bidegree
components), correct. Requires the factor space as input, as the paste says.

## 6bq. Round 67: independent forms inside a 3-dim killer extension: EXCLUDED

Symmetry: the 255 second-order survivors involve 85 subspaces Lsp in 9 orbits of the
dihedral group of C_5. One representative per orbit, all its forms w (27 pairs).
Method: interaction graph of the quadratic identity I2 on the degree-1 solution space;
enumerate a vertex cover (6 to 23 variables) by Gray code and solve linearly for the rest.
r67.py (Q^2 = 0): no zero, all 27 complete, including the 35-dimensional four-vertex case.
r67b.py: the same with the degree-2 parts Q_j^2 added as free LINEAR unknowns in I2
(their contribution is sum w_ij (C_i Q_j^2 + Q_i^2 C_j)), ignoring I3, I4, L3: still no
zero, all 27 complete (97 s). This is a necessary condition for the full problem, so:
THEOREM (computer-assisted). a T_{C5} has no decomposition (a l1 + A1)(a m1 + B1) +
(a l2 + A2)(a m2 + B2) with l1, m1, l2, m2 linearly independent and spanning a subspace that
contains a 3-dimensional killer of T_{C5}.
Chain of exhaustive steps: 30 killers (r62) -> 3740 Lsp -> 5360 (Lsp, w) pass order one
(r62b, r65) -> 255 pass order two (r65) -> 0 pass the degree-2 identity (r67b).
Remaining for s(R_{C5}) = 3: (B) dependent forms (span exactly a 3-dim killer; 1800
first-order survivors in r64_dep_pass.json); (C) 4-dim killers containing no 3-dim killer.

## 6br. Round 68: exotic killers exist but are excluded; independent case CLOSED

r68.py (complete, 6347715 three-dim subspaces, 67 s): T_{C5} has 7290 four-dim killers;
3740 contain one of the 30 three-dim killers, 3550 are exotic (example
<u1+u3, u5, u4+x12+x23, u2+x34>).
r68b.py: for the exotic ones 2360 pairs (Lsp, nondegenerate w) pass order one and NONE
passes order two. Together with 6bq:
THEOREM (computer-assisted). a T_{C5} has no 2-product decomposition whose four linear
forms l1, m1, l2, m2 are linearly independent.
Remaining: dependent forms (span = a 3-dim killer L3). Reduction by Sp(4, F2) acting on
(A1,B1,A2,B2): the dependency kappa can be moved to e_1, so WLOG l1 = 0. The classes are
then: a killer L3, a 2-dim subspace M = <l2, m2> of L3, and m1 any vector outside M
(30 * 7 = 210 classes, 21 up to the dihedral symmetry). Problem per class:
T = m1 A1 + l2 B2 + m2 A2 and A2 B2 = A1 B1 with B1 a free quadric ("A1 divides A2 B2").

## 6bs. Round 69: THEOREM s(R_{C5}) = 3 (computer-assisted)

Dependent case (r69.py): 210 classes (killer L3, functional alpha), A1 = alpha.Q,
A1 B1 + B2 A2 = 0 with B1 free. 205 classes fail at order zero (alpha.C does not divide the
forced product), the other 5 fail at order one (all 32 degree-0 solutions enumerated, linear
system in the degree-1 parts unsolvable). Cross-check: r64b found 1800 of 75600 raw tuples
passing order zero, and 5 classes times 360 = 1800.
Positive controls: tensors built from pqrs = (pq)(rs) = (pr)(qs) with independent forms
(r69ctl.py) and with dependent forms (r69ctl2.py) pass every stage of the same code, and
the enumeration finds the zero.
THEOREM (computer-assisted, over F2). s(R_{C5}) = 3. Hence nu(C5) = 2 < s = vc(C5) = 3.
Chain of the proof:
 1. s <= 3 (vertex cover); s >= 2 (Theorem M). Suppose a T = (a l1 + A1)(a m1 + B1) +
    (a l2 + A2)(a m2 + B2). Then T = sum l_i B_i + m_i A_i and A1 B1 = A2 B2 (exact).
 2. Lsp = <l1,m1,l2,m2> kills T. T has no 2-dim killer and exactly 30 three-dim killers
    (r62, complete). So dim Lsp is 3 or 4.
 3. dim 4: Lsp is one of the 7290 four-dim killers (r68, complete). In RREF coordinates
    sum r_j Q_j = T and sum w_ij Q_i Q_j = 0 for a nondegenerate alternating w.
    Order one + order two leave 255 pairs, all inside killers containing a 3-dim killer
    (r62b, r65, r68b); these fall into 9 dihedral orbits, and for the 27 representative
    pairs the degree-2 identity has no solution even with the degree-2 parts free
    (r67b, exhaustive via vertex cover of the interaction graph).
 4. dim 3: Sp(4,F2) normal form l1 = 0, 210 classes, none survives order one (r69).
Assumptions and limits: field F2; correctness of the scripts (two positive controls, one
implementation, no independent re-implementation); the orbit reduction uses the dihedral
symmetry of T_{C5}; exhaustive runs are deterministic and take under 10 minutes in total.
Consequences: "strength = matching number" (conjecture C') is FALSE. The lower bound
s >= vc holds on the smallest triangle-free non-bipartite graph. Exact values now:
all bipartite graphs, triangle 1, K4 2, C5 3.

## 6bt. Round 70: independent recount; shape of the forced quadrics

(1) r70.py, different method and data structures (multiplication T*a*b*c = 0 with
polynomials as integers over graded monomial indices, no substitution code): again exactly
30 three-dim killers, the identical list, and no 2-dim killer (174251 pairs). All 7290
four-dim killers re-checked by multiplication (0 failures). Completeness of the 4-dim list
spot-checked: 3000 random 3-dim spaces, 248 killer extensions met, all in the list.
(2) r70b.py: for a killer L3 = <u1, u3, w> the forced quadrics are the STAR quadrics modulo
L3: for u1: u2 x12 + u5 x51; for u3: u2 x23 + u4 x34 (or u2 x23 when u4 is in L3); for the
third vector: u4 u5 (w involves x45) or u5 x45 / u4 x45 (w a vertex form). Each x_e occurs
in exactly one forced quadric. In the dependent case A1 = alpha.S must divide the product
of the other two; this fails at order zero except for the vertex-cover killers with
alpha = S_3 + S_4 (the two stars that share no neighbour... here u2 x23 + u5 x45, which
divides S_1 S_3 = u2 x23 u5 x51 with quotient u5 x51); those 5 classes die at order one.
Pasted ChatGPT round (deterministic 2^O(t^4) poly(n) strength algorithm): local steps
checked (lifting-kernel localisation, asymmetric projection, derandomised projection
family); foundation (rank-distance representative recovery) unseen, and other pasted
rounds list general FPT as unsolved; no end-to-end test. Logged as [given].
Suggested test for it: run on a T_{C5} with t = 2 (must fail) and t = 3 (must succeed).

## 6bu. Round 71: minimal killers of T_G and rule S

For an edge e = vw put P_e = <u_v, u_w, x_e>.
Lemma S [proved]. If a subspace L meets every P_e in a nonzero vector, then T_G mod L = 0.
(x_e u_v u_w is the top form of P_e and dies modulo any nonzero vector of P_e.)
Data (r71.py, r71b.py; all killers of dimension lambda = vc by exhaustive enumeration):
graph  : killers of dim vc : subspaces of dim vc satisfying rule S
edge 7:7, P3 1:1, P4 13:13, C4 2:2, K_{1,3} 1:1, 2K2 49:49, P5 1:1, K_{2,3} 1:1,
C5 30:30, C6 2:2 (enumeration partial, 150 s), diamond 1:1, triangle 35:19.
So on every triangle-free graph tested the minimal killers are EXACTLY the subspaces given
by rule S. The triangle has 16 extra ones, e.g. <u1+u2, x23+x13> (identify two vertices,
then the two remaining edges merge).
My first guess (replace each cover vertex independently) over-counted: after replacing one
vertex, edges it shared with another cover vertex lose a cover.
Conjecture K. For triangle-free G, every killer of dimension vc(G) satisfies rule S.
(False for non-minimal killers: C5 has 3550 exotic 4-dim killers.)

## 6bv. Round 72: THEOREM K (minimal killers of triangle-free graphs), with proof

Setting: T = sum_e x_e q_e, q_e = u_v u_w, V = U + X, L a subspace with T mod L = 0.
Step 1 (any graph). Put M = L cap U (dim a) and let Xi be the projection of L to X
(dim b = dim L - a); L has a basis of M together with vectors xi_j + mu_j (xi_j a basis of
Xi, mu_j in U). Choose a complement X' of Xi. Then V/L = Ubar + X' with xi_j -> mu_j-bar,
and T-bar splits into a part in X' (x) Lambda^2(Ubar) and a part in Lambda^3(Ubar):
 (i)  every functional phi on X vanishing on Xi has sum_e phi(x_e) qbar_e = 0, hence
      r(M) := dim span{qbar_e} <= b;
 (ii) sum_j mu_j-bar ^ (sum_e c_ej qbar_e) = 0, where x_e = x'_e + sum_j c_ej xi_j.
So dim L >= a + r(M), and lambda(T_G) = min_M (dim M + r(M)).
Step 2 (equality analysis, any graph). Let I be a set of vertices whose images form a
basis of Ubar, J the other a vertices. Edges inside I have distinct basis monomials, so
e(G[I]) <= r. Then vc <= |J| + vc(G[I]) <= a + e(G[I]) <= a + r. If dim L = vc all are
equalities: G[I] is a matching with exactly r edges (for EVERY such I), all qbar_e lie in
the span of the r matching monomials, and C = J + (one endpoint of each matching edge) is
a MINIMUM vertex cover for every choice of endpoints.
Step 3 (triangle-free). Fix I. Each s in J needs a neighbour outside C minus s for every
choice of endpoints. If all I-neighbours of s were matched vertices, then, s being adjacent
to at most one end of each matching edge (no triangle), we could choose those ends and s
would be redundant. So s has a neighbour z in I that is isolated in G[I]. The quadric
ubar_s ^ b_z lies in the span of the matching monomials and its plane contains b_z, which
is in no matching plane, so it is zero: ubar_s is 0 or b_z.
Consequences: every vertex image is 0 or a basis vector; a surviving edge has image
b_x b_y equal to a matching monomial with x, y matched, hence not isolated, so the edge IS
the matching edge: the surviving quadrics are independent, Xi = span{x_e : e in E'}, and
(ii) reads sum_{e in E'} mu_e-bar ^ b_v b_w = 0 over pairwise disjoint pairs, which forces
mu_e-bar in <b_v, b_w> (a 3-set cannot contain two disjoint pairs).
THEOREM K [proved]. Let G be triangle-free and L a killer of T_G with dim L = vc(G). Then
L meets every P_e = <u_v, u_w, x_e> (rule S). Explicitly: M = L cap U is spanned by vectors
u_s and u_s + u_z (s, z adjacent), the surviving edges form a matching E' on a vertex set
I, and L = M + span{x_e + c u_v + c' u_w : e in E'} modulo M.
Agrees with all the data of 6bu; the triangle fails exactly at Step 3.
Use: in a decomposition of a T_G with s products the span of the 2s linear forms is a
killer of dimension between vc and 2s. Theorem K describes it only when its dimension is
exactly vc. For C5 that was the dependent case (5 percent of the work); the non-minimal
killers (dimension vc + 1 up to 2s) still need a structure theorem.

## 6bw. Round 73: a strategic caveat (the fractional barrier), and what one product can do

(1) What a single product without cancellation can cover on a triangle-free graph.
By Lemma L a piece is a star l B' (any degree) or l B' + m A' with A' B' = 0. With l = u_v
and B' the star quadric S_v = sum_{w ~ v} x_vw u_w (rank 2 deg v): if deg v >= 3 the only
annihilators are 0 and S_v; if deg v = 2 the annihilator is the 5-dim space spanned by
u_w u_w', x_vw x_vw', u_w x_vw', u_w' x_vw, u_w x_vw + u_w' x_vw', and m A' is an edge
monomial only for A' = u_w u_w', m = x_ww', i.e. when w ~ w' (a triangle). So on
triangle-free graphs a single product never covers more than a star unless it takes part
in a genuine cancellation with other products. [proved, from Lemma L]
(2) The fractional barrier. Theorem M on the blow-up G^(M) gives
s(R_{G^(M)}) >= nu(G^(M)), and nu(G^(M)) / M tends to the fractional matching number
nu*(G) = tau*(G) (fractional vertex cover), which is computable by linear programming.
Upper bound: M vc(G). So s(R_{G^(M)}) / M lies between tau*(G) and tau(G) = vc(G), and
NP-hardness through blow-ups needs the upper end, beyond the fractional value.
(3) What the 5-cycle theorem does and does not show. For C5: nu = 2, tau* = 2.5, tau = 3,
s = 3. This refutes s = nu, but it does NOT separate "s = vc" from "s = ceil(tau*)":
both give 3. A graph that separates them needs tau > ceil(tau*): the smallest triangle-free
examples are two disjoint 5-cycles (tau* = 5, tau = 6) and the blow-up C5^(2)
(tau* = 5, tau = 6), with 20 and 30 a-free variables. Both are far beyond the exhaustive
method used for C5 (10 variables).
So the honest status of the hardness route: Theorem K and the C5 theorem are consistent
with s = vc on triangle-free graphs, but the first decisive test is the additivity
question s(R_{2 C5}) = 6 or 5, and it needs a proof technique, not a search.
Assigned task (order zero for vc = 3 in general): not done; deprioritised in view of (3).

## 7. Open questions

1. Single-exponential search: 2^O(k) poly(N), or a 2^Omega(k^2) conditional lower bound.
2. A polynomial-time lower bound for b2 that is additive on hidden direct sums.
3. Is EVAL fixed-parameter tractable in other coordinate-free parameters weaker than b2?
4. Full novelty check of Theorems 2 to 5.

## 6bx. Round 74: disjoint unions (r74.py)

Question: is strength additive over disjoint unions, and do killers of T1 + T2 split?

1. Exhaustive (r74.py). Minimal killers split in both test cases: 2K2 (49 of 49, dim 2), K2+P3 (7 of 7, dim 2).
   Killers one dimension above minimal do NOT split in general: 2K2 has 707 killers of dim 3, only 539 split.
   Witness: L = <u1+u2, v1+v2, x1+x2>. Mod L the two copies are identified and T = 2 u v x = 0 (char 2).
   Call this the DIAGONAL killer. K2+P3 dim 3: 847 of 847 split (no isomorphic pieces to identify).
2. Consequence: any additivity proof that goes "restrict the killer to each component" is dead at dim lambda+1.
   The char 2 diagonal is a genuine new mechanism for unions of isomorphic pieces, exactly the 2C5 case.
   Diagonal for 2C5 costs dim 10 (all variables of one copy), far above 6, so it does not by itself give s(2C5)=5,
   but partial diagonals (identify part, cover the rest) are not ruled out.
3. What is proved: nu(G) <= s(R_G) <= vc(G) and both ends are additive, so additivity holds whenever s = nu
   on each piece (all bipartite pieces). No proof for adding one disjoint edge to a non-bipartite piece.
4. New smallest decisive instance: C5 + K2 (13 variables). nu = 3, vc = 4, so s in {3, 4}.
   s = 4 supports additivity and s = vc. s = 3 kills additivity AND kills "s = vc on triangle-free graphs" at once.
   Much smaller than 2C5 (20 variables). Exhaustive killer enumeration in 13 variables at dim up to 6 is not feasible;
   needs the structured route: Theorem K analogue for dim vc - 1 = 3 killers (none can exist by lambda = 4?), then
   dims 4, 5, 6 by orbit reduction under the C5 dihedral group times GL of the edge block.
5. 2C5 exhaustive: not feasible, stated plainly.

## 6by. Round 75: C5 + K2, killer level (r75.py, r75_partial.json)

T = T1 + xuv, T1 = T_{C5}. A 3-term decomposition of aT needs a killer K = Lsp, dim K <= 6.
Lemma (hand, uses GL-invariance of the char 2 exterior algebra and "support of a decomposable trivector"):
 either (A) x,u,v are dependent mod K, and then K kills T1 and xuv separately,
 or (B) K = <x+al, u+be, v+ga> + K1 with K1 = K cap V1, dim K1 <= 3, and T1 = al be ga mod K1 (nonzero decomposable).
Enumeration of case B over all killers of T1 (30 of dim 3, 7290 of dim 4):
 dim K1 = 2: 5 subspaces (one dihedral orbit): K1 = <u_i, u_j> deleting two nonadjacent vertices, T1 mod K1 = one edge monomial.
 dim K1 = 3: 4285 subspaces (of 79875 inside 4-dim killers; 30 are killers themselves).
 The 168 choices of (al,be,ga) for fixed K1 are one orbit under GL3 acting on <x,u,v> (det = 1 over F2 fixes xuv).
So there is NO killer-level obstruction to s = 3. Canonical non-split killer of dim 5:
 K* = <u1, u4, x+u2, u+u3, v+x23>   (mod K*: T1 -> u2 u3 x23 and xuv -> u2 u3 x23, they cancel).
Note lambda(T) = 4 still (split killers), but K* is a genuinely new 5-dim killer not containing any killer of T1.
Status: s(C5+K2) in {3,4} undecided. Decisive next step: order-by-order (syzygy) test for Lsp containing K*
(one orbit, dim 5, plus one extra form) and for case A; 13 variables.
Hand proof attempt via x-coefficient split: substitution can kill both forms of one pair but leaves an a-free
product A1 B1 in the syzygy; no reduction of the term count. Not proved.

## 6bz. Round 76: syzygy tests for Lsp = K* + f (r76.py, r76b.py)

Coordinates: p = x+u2, q = u+u3, r = v+x23, so T = T_C5 + (p+u2)(q+u3)(r+x23), K* = <u1,u4,p,q,r>.
Hand remark: the ansatz "two triangle-identity terms on u1 and u4 plus one more product" cannot work:
 the remainder W = xuv + u2u3x23 + u0(u2 Z1 + u3 Z2) specialises (u0 = 0) to a 2K2 tensor, so s(aW) >= 2 for all Z1, Z2.
First order (Lsp-degree 0 syzygy) is LINEAR in the dual alternating form pi: sum_{j<k} pi_jk C_j C_k = 0,
 C_j = forced quadrics. For the 255 extra forms f in V/K*: 55 admit a nondegenerate pi; 16832 pairs (f, pi) in total.
Order one (linear system for A^1, B^1: T^(2) equation plus degree-1 syzygy, 252 unknowns): 15488 fail, 1344 PASS.
 (r76_pass1.json).  For comparison, on C5 alone with 2 terms the analogous count died at order two (0 of 2360).
Not yet done: order two (quadratic in the order-one freedom), orders three and four; the degenerate case dim Lsp = 5;
 the 4285 class (dim K1 = 3); case A.  So s(C5+K2) is still in {3,4}, but K* is alive after two filters.

## 6ca. Round 77: structure of the 1344 order-one survivors (r77.py)

1. All 1344 survivors have f in <u2, u3, x23> (7 forms). For each of them Lsp = K* + f kills T_C5 and xuv
   SEPARATELY (mod Lsp: u2 u3 x23 = 0). So the pure gluing killer K* never survives on its own: every survivor is
   Type A in disguise. Example f = u2: Lsp = <u1, u2, u4, x, u+u3, v+x23> contains the vertex cover {u1,u2,u4} and x.
   The gluing forms q = u+u3, r = v+x23 are still essential: they make uv = u3 x23 mod Lsp, which is what lets
   order zero pass (plain Lsp = <u1,u2,u4,x> fails at order zero for every pairing: checked by hand).
2. Order-one solution spaces: dimension 50 (960 candidates) or 58 (384).
3. Forced quadrics for f = u2 in basis (u1, u4, p, u2, q, r): c(u1) = u0 x01, c(u4) = u3 x34 + u0 x40, c(p) = u3 x23,
   c(u2) = c(q) = c(r) = 0. The three products c c' are independent, so <u1,u4,p> must be paired with N = <u2,q,r>.
   Consequences (hand): A_i^0 = 0; A^1 for the u4-pair is 0; A^1 for the u1-pair lies in Lsp (x) <u0,x01>;
   A^1 for the p-pair lies in Lsp (x) <u3,x23>.
4. Exact identity found: a(p uv + q u2 v) = (a p + u2 v)(a q + u v)   (since v^2 = 0), and
   xuv + u2u3x23 = p uv + q u2 v + r u2 u3.  So T = [u1 S1 + u4 S4 + r u2 u3] + one product, S1 = u0x01 + u2x12, S4 = u3x34 + u0x40.
   s = 3 iff the bracket can be absorbed with 2 products after Koszul exchanges. Hand attempts with pairs
   (u1,u2),(u4,r) and (u1,r),(u4,u2) fail: the monomial r u2 u3 is unreachable at order one. Pairing (p,u2),(u1,.),(u4,.)
   passes order one and gets stuck at order two in the simplest gauge (obstruction q r u3 x23); general gauge not exhausted.
5. Not done: order two by machine. Linearisation is useless (1275 unknown products vs 315 equations).
   Right tool: the syzygy is bilinear in (A-side, B-side) and the A-side order-one freedom is at most 24 dims.

## 6cb. Round 78: K* + f is dead at order two (r78.py, r78b.py, r78d.py, r78e.py, r78f.py, r78g.py)

Result: for all 1344 order-one survivors (f, pi) with Lsp = K* + f, the JOINT linear system
 {degree-2 syzygy, T^(3) = sum lm_a D_a^2} in (A^2, B^2, tau), with the order-one freedom split as sigma (A-side) and tau (B-only),
 reduces to 0 = 1 after eliminating A^2, B^2 and all tau, sigma*tau terms, identically in sigma. So no 3-term decomposition
 of a(T_C5 + xuv) has Lsp = K* + f, dim 6.  Counts: 7 values of f x 192 forms, all dead (9 s).
Details:
 - Degree-2 syzygy alone is solvable (256 of 65536 sigma per pairing for f = u2), and T^(3) alone is solvable;
   they are incompatible together (r78d: 6144 of 6144). Mechanism: A^2 is forced by the degree-2 syzygy
   (c1, c4, c_p independent), and then the m1 m2 m3 coefficient of T^(3) cannot be met.
 - Correction of 6ca item 3: pi is a form on Lsp itself, so the Lagrangian is U = <u1,u4,p> (the forms with nonzero
   forced quadric), not N. Forms: l = (u1,u4,p), m_j = g(n)_j + sum t_ji l_i with t strictly upper triangular (8 classes),
   24 x 8 = 192 = the r76 count for f = u2. All 192 dead in the adapted basis AND in the generic r77 basis (two codes agree).
 - No positive control yet for the order-two code (a tensor with a known 6-form 3-term decomposition must pass). TODO next.
Remaining for s(C5+K2) = 3: (i) Lsp = K* exactly (dim 5, degenerate pairing), (ii) type B with dim K1 = 3 (4285 subspaces,
 Lsp = <x+al,u+be,v+ga> + K1), (iii) type A not containing K*: Lsp kills T_C5 and xuv separately.

## 6cc. Round 79: positive control passes; type B with dim K1 = 3 is dead (r79.py, r79b.py, r79_state.json)

1. Positive control for run2 (joint order-two test): 7 planted 3-term decompositions on 6 coordinate forms in 13 variables
   (shared-factor pairs, C4 identity across pairs, slice pairs). None is killed: 2 enumerated with thousands of
   solutions (29120 of 41984, 21952 of 32768), 5 stop at "too big" without hitting 0 = 1. No false kill. Round 78 stands.
2. General pipeline (r79b.py): any 6-dim Lsp given by a basis -> coordinates -> first order (linear in pi) -> order one -> joint order two.
   Sanity: K* + u2 in ORIGINAL variables x,u,v reproduces (1344 first-order forms, 192 order-one, 0 alive).
3. Type B, dim K1 = 3: all 4285 killers Lsp = K1 + <x+al, u+be, v+ga>: 64800 first-order forms, 0 pass order one. Dead.
4. Lemma (hand): for type A, K1 = Lsp cap V1 is itself a killer of T_C5 (V1/K1 injects into V/Lsp), so dim K1 in {3,4,5}
   and Lsp = K1 + <w_i + de_i>, w_i independent in <x,u,v>, 1 <= j <= 6 - dim K1.
Status of s(C5+K2) = 3, by shape of Lsp:
   type B dim 6: dead (this round).  K* + f: dead (round 78; these are type A with K1 = <u1,u4,f>).
   OPEN: type A in general: (K1 dim 3, j = 3): 30 killers x 14606 GL3-orbits of (de_1,de_2,de_3) mod K1: feasible (about 60k pipelines after dihedral reduction);
         (K1 dim 4, j = 2) and (K1 dim 5, j = 1): large; degenerate pairings (dim Lsp < 6, includes Lsp = K*): pipeline not written.

## 6cd. Round 80: type A with K1 a 3-dim killer, j = 3: dead (r80.py, r80_state.json)

Correction to the plan: x,u,v must be dependent mod Lsp, so the map <x,u,v> -> V1/K1 has rank <= 2 (rank 3 gives xuv = d1 d2 d3 != 0,
 not a killer). Orbits under GL3 = image subspaces of dim 0,1,2 in the 7-dim quotient: 1 + 127 + 2667 = 2795 per K1.
The 30 killers of dim 3 fall into 5 dihedral orbits (sizes 5,10,5,5,5). Total 5 x 2795 = 13975 Lsp, all 6-dimensional.
Counts: 2255 Lsp admit a nondegenerate first-order form; 1,226,176 forms (f, pi) in total; 24,576 pass order one (133 Lsp);
 0 survive the joint order-two test (all reduce to 0 = 1; none even reaches enumeration).
So: NO 3-term decomposition of a(T_C5 + xuv) has a 6-dim Lsp whose V1-part is a 3-dim killer. Together with 6cc:
 every 6-dim Lsp with dim(Lsp cap V1) = 3 is excluded (type A and type B).
Still open for s(C5+K2) = 3:
 (a) dim Lsp = 6, K1 of dim 4 (7290 killers) with j = 2;  (b) dim Lsp = 6, K1 of dim 5 with j = 1;
 (c) degenerate pairings, dim Lsp <= 5 (includes Lsp = K*).

## 6ce. Round 81: case (a) in progress (r81.py, r81p.py, r81_reps.json, r81_state.json, r81_state_0.json, r81_state_1.json)

Case (a): Lsp = K1 + <x+d, u>, K1 a 4-dim killer of T_C5 (7290 -> 828 dihedral orbit representatives), d in V1/K1 (64 values).
Total 828 x 64 = 52992 Lsp. Two processes (even / odd representatives), state saved after every representative.
Progress: representatives 0..81 all; even ones up to 474; odd ones up to 181: 327 of 828 (39 percent).
Counts so far: 20928 Lsp, 7341 with a first-order form, 2,112,448 forms, 38,640 pass order one, 0 survive joint order two.
One odd chunk was lost to a timeout (a slow representative); fixed by saving per representative.
Remaining: 61 percent of (a); (b) K1 of dim 5 with x in Lsp; (c) degenerate pairings (dim Lsp <= 5), WLOG m3 = 0.

## 6cf. Round 82: case (a) 98.5 percent done; FIRST CANDIDATES NOT KILLED at order two

Case (a) coverage: reps 0..81, all odd reps, even reps except 782, 786, ..., 826 (12 reps left; stream C state r81_q_C.json).
Totals so far (r81_state.json, r81_state_0/1.json, r81_q_A/B/C/D.json): about 52,200 Lsp, about 5.07 million first-order forms,
 about 103,500 order-one passes. All die at the joint order-two 0 = 1 test EXCEPT:
 rep 682: K1 = <u0,u1,u2,u3> (four consecutive vertices), Lsp = K1 + <x+d, u>, for 12 values of d:
   d in {x01, x23, x01+x34, x23+x40, x12+x34, x12+x40} and the same plus u4.  16 to 64 forms pi each.
 For these, run2 returns 'too big' (A-side freedom 45 or 57 dims in the generic basis): NOT refuted, NOT confirmed.
Hand analysis for d = x01 (x' = x + x01):
 forced quadrics: c(u3) = u4 x34, c(u0) = u4 x40, c(u) = x01 v, others 0. c(u0) c(u3) = 0, so u0 may pair with u3:
 EXACT: a(u0 u4 x40 + u3 u4 x34) = (a u0 + u4 x34)(a u3 + u4 x40).
 Remaining: u0u1x01 + u1u2x12 + u2u3x23 + xuv must be 2 products on forms {u1,u2,x',u} after Koszul exchanges.
 Naive choice (u1,u),(u2,x') with B = u0x01, A = x01 v, B' = u3x23 + u1x12, A' = uv gives AB = 0 and A'B' = uv(u3x23 + u1x12) != 0.
 Not resolved by hand. This is the first live route to s(C5+K2) = 3.
Case (c) formulation (thinking only): degenerate decomposition with m3 = 0 is equivalent to a nondegenerate one for T + z A3 with a
 new variable z paired with l3 and A3 a free quadric; data = (rank-4 alternating pi on the 5-dim Lsp with radical l3, covector nu with nu(l3) = 1);
 order zero: sum pi_jk C_j C_k + A3^0 (sum nu_j C_j) = 0, linear in (pi, A3^0) for fixed nu.

## 6cg. Round 83: case (a) enumeration complete; the live class is down to 16 forms per d, still undecided (r83.py, r83b.py, r83c.py)

1. Case (a) finished: all 828 representatives x 64 d (52,992 Lsp). Everything dies at the joint order-two 0 = 1 test except
   rep 682 (K1 = <u0,u1,u2,u3>) with the 12 values of d listed in 6cf. No new survivors in the last 12 representatives.
2. The 0 = 1 relaxation depends on which side of each pair is called "A". Running BOTH orientations on d = x01:
   of 112 order-one survivors, 96 die (0 = 1 in the swapped orientation), 16 survive both. So 16 forms pi remain for d = x01.
3. For these 16 the order-one freedom is 72-dimensional and no symplectic basis (400 random Sp(6,2) changes each) brings the
   smaller side below 45 dims (other side 27). Plain enumeration is impossible; the linearised test does not refute.
4. One survivor is exactly the hand pairing (u0,u3), (u1,u), (u2,x'), x' = x + x01. Best hand solution so far (Q[f] = quadric multiplying form f):
   Q[u0] = u4 x40, Q[u3] = u4 x34 + u2 x23, Q[u1] = u0 x, Q[u] = x v, Q[u2] = u1 x12, Q[x'] = u0 u1.
   It satisfies T = sum f Q[f] exactly, and Q[u1]Q[u] = 0, Q[u2]Q[x'] = 0, but Q[u0]Q[u3] = u2 u4 x23 x40 != 0.
   Moving u2u3x23 to Q[u2] instead trades the defect for u0 u1 u3 x23. A single monomial of defect; none of the 15 Koszul
   exchanges I tried by hand removes it. So: one monomial away from s = 3, and not proved impossible.
5. Tool needed: exact solver for a bilinear system (45 x 27 unknowns after order one, plus second-order parts), e.g. DFS on the
   27-side with linear consistency pruning, validated on planted instances.

## 6ch. Round 84: the pairing (u0,u3),(u1,u),(u2,x'): no multigraded solution; general case still open (r84.py, r84b.py, r84c.py)

Setup (explicit coordinates, independent code): forms u0,u3,u1,u,u2,x' (x' = x + x01), unknown quadrics Q[f],
 (L) T = sum f Q[f], (S) Q[u0]Q[u3] + Q[u1]Q[u] + Q[u2]Q[x'] = 0.
1. Method A (alternating exact linear solves with greedy maximal consistent subsystems, 260k steps): never gets below defect 1.
   BUT its planted controls failed (0 of 3 recovered), so this search has no evidential weight. Recorded as a failed tool.
2. Gradings. The lattice of Z-gradings g with T homogeneous, g(x') = g(x01), and equal pair sums has rank 5.
   Multigraded ansatz (each Q[f] homogeneous of the right multidegree): only 14 possible coefficients in total:
   Q[u0] in <u1x01, u1x', u4x40>, Q[u3] in <u2x23, u4x34>, Q[u1] in <u0x01, u0x', u2x12>, Q[u] in <x01v, x'v>,
   Q[u2] in <u1x12, u3x23>, Q[x'] in <u0u1, uv>.
   Exhaustive: 64 assignments satisfy (L); NONE satisfies (S); minimum defect is one monomial
   (u2u4x23x40, or u0u1u3x23, or u0 x01 x' v depending on the choice).  So: no multigraded 3-term decomposition for this pairing.
3. Rigorous consequences (hand): write a solution as Q = sum_gamma Q_gamma by multidegree. Q_0 is one of the 64; Q_gamma (gamma != 0)
   are syzygies, all entries in the ideal of the forms, so <Q_gamma, Q_-gamma> has Lsp-degree >= 2. Hence
   (i) the Lsp-degree <= 1 part of defect(Q_0) must vanish (kills the choices with defect u2u4x23x40);
   (ii) for the choice with defect u0 x01 x' v, every way of writing that single monomial as one product of opposite-weight
        Koszul pieces violates the degree-1 constraint (entries of Q[u0], Q[u3] must lie in F(x)<u4,x34,x40>-type spaces). Sums with
        cancellation are not excluded by hand.
   Not a proof: non-graded solutions with several weight components remain possible.
4. Next tool: weight-supported exact search: Q = Q_0 + sum over a few nonzero weights, equations (S)_delta split by weight; small exact systems.

## 6ci. Round 85: weight-supported exact search, pairing (u0,u3),(u1,u),(u2,x') (r85.py, r85b.py)

Grading lattice rank 5. Coefficients (f, m) fall into 161 offsets; 114 nonzero offsets carry syzygies; 35 opposite pairs {gamma, -gamma}
 both carry syzygies (dims 1 to 9).
(5) Rigorous span test: defect(Q_0) must lie in span{<A,B> + <B,A> : A in Syz_gamma, B in Syz_-gamma, gamma != 0} (dimension 9).
    8 of the 64 graded parts pass; the other 56 are rigorously excluded as graded parts of any solution.
(3) Exact search, support {0, +gamma, -gamma}: all 35 pairs x 64 graded parts: no solution.
(3') Exact search, support = graded part + up to three opposite pairs (only minimal supports whose span contains the defect,
    at most 18 bits each): 24,663,990 assignments for the 8 surviving graded parts: no solution. Supports with 19 to 26 bits skipped.
Status: this pairing has no solution with weight support of size <= 3 pairs (within the minimal-support restriction). Not a proof.
The full system for this pairing is a sparse quadratic system over F2 (about 200 syzygy coordinates, 715 quartic equations,
 block structure by weight). Needed: a real ANF/DPLL solver with linear propagation, validated on a satisfiable planted instance
 and on a known-unsatisfiable one (K* + u2).

## 6cj. Round 86: home-built SAT solver; the live class is UNSAT; case (a) closed (sat/cdcl.c, r86.py, r86b.py, r86c.py)

1. sat/cdcl.c: compact CDCL (two watched literals, 1UIP learning, VSIDS heap, phase saving, Luby restarts). Tests: pigeonhole 5/4, 7/6, 8/7
   UNSAT; 200 random 3-SAT instances on 12 variables agree with brute force (SAT models verified, UNSAT matches).
2. Exact encoding (r86.py) for fixed coordinate forms and pairing: 468 coefficient variables, (L) as XOR constraints, (S) with one AND
   variable per product (12,870) and chunked XORs: 18,343 variables, 84,786 clauses.
   Control A (planted satisfiable, same forms): SAT, model verified by direct multiplication.
   Control B (K* + u2 family, pairs (u1,q),(u4,r),(p,u2)): UNSAT, agreeing with the independent 0 = 1 refutation of round 78.
3. TARGET pairing (u0,u3),(u1,u),(u2,x'), x' = x + x01: UNSAT, already by unit propagation (0 conflicts).
   Soundness probe: deleting the single equation of the monomial u2 u4 x23 x40 makes the instance SAT (model has exactly that defect);
   forcing the hand near-miss gives SAT without that equation and UNSAT with it. So the refutation is a short forced chain.
   Start of the chain by hand: (L) forces Q[u0] to contain u4x40 and all non-form pairs elsewhere to vanish; the u2u4x23x40 equation
   then reads coeff(Q[u3], u2x23) = 0, hence coeff(Q[u2], u3x23) = 1, and the chain continues to a contradiction.
4. All 448 forms of the live class (rep 682, 12 values of d, every pi that survived order two): UNSAT (76 s total).
CONCLUSION: case (a) is closed. No 3-term decomposition of a(T_C5 + xuv) has a 6-dim Lsp with dim(Lsp cap V1) in {3,4}
 (computer-assisted: order tests + SAT; UNSAT answers are not proof-logged).
Remaining: (b) dim(Lsp cap V1) = 5 with x in Lsp; (c) degenerate pairings (dim Lsp <= 5).
New option: a DIRECT SAT encoding with the forms unknown (6 x 13 form bits, products form x coefficient): about 19k AND variables.
 Controls available: C5 with 2 terms (UNSAT by our theorem), C5 with 3 terms (SAT), 2K2 with 1 term (UNSAT), triangle with 1 term (SAT).

## 6ck. Round 87: direct SAT encoding (forms unknown): works on tiny cases, times out on C5 (r87.py, r87b.py)

Direct encoding of "a T = sum of s products of quadrics" with unknown forms l_i, m_i and quadrics A_i, B_i:
  triangle, s = 1: SAT, model verified by multiplication (68 conflicts)        [correct: strength 1]
  2K2, s = 1: UNSAT (61,647 conflicts, 3.8 s)                                  [correct: nu = 2]
  C4, s = 2: SAT verified; C4, s = 1: UNSAT (89,016 conflicts, 5.6 s)          [correct]
  C5, s = 3: TIMEOUT at 60 s (a solution exists; the solver does not find it)
  C5, s = 2: TIMEOUT at 200 s (681,984 conflicts)                              [no independent confirmation yet]
Semi-direct (Lsp fixed as a coordinate subspace, pairing unknown): K* + u2 and K* alone both TIMEOUT at 130 s.
Diagnosis: the pairing freedom (Sp(6,2) symmetry, 1.45 million elements) is what kills CDCL; with the pairing fixed the same
 instances are refuted by unit propagation. The solver also has no clause deletion or minimisation.
Consequence: keep the two-stage method: enumerate (Lsp, pairing data) with the linear first-order filter, then fixed-pairing SAT.
Plan for case (c), dim Lsp = 5 (WLOG m3 = 0): data = (rank-4 alternating pi on Lsp, covector nu with nu(radical) = 1);
 order zero: sum pi_jk C_j C_k + A3^0 (sum nu_j C_j) = 0 is linear in (pi, A3^0) for each of the 31 nu.
 5-dim killers of T_C5 + xuv by the type lemma: K* orbit (1 rep); K1 (4-dim killer) + x: 828 reps; K1 (3-dim killer) + <x+d, u>: 5 x 128.

## 6cl. Round 88: case (c) with dim Lsp = 5 is closed (r88.py, r88c.py, r88d.py, r88e.py, sat/cdcl2.c)

Degenerate shape (WLOG m3 = 0 by Sp(6,2) transitivity on nonzero vectors):
  a T = (a l1 + A1)(a m1 + B1) + (a l2 + A2)(a m2 + B2) + (a l3 + A3) B3.
Data: rank-4 alternating pi on Lsp with radical rho = l3, covector nu (nu(rho) = 1, ker nu = <l1,m1,l2,m2>).
Gauge lemma (hand): P3 += P1, Q1 += Q3 and P3 += Q1, P1 += Q3 preserve the sum and m3 = 0 and shift l3 by l1 or m1;
 so for fixed nu the radical may be taken to be one fixed vector outside ker nu (16-fold reduction).
Order zero: sum pi_jk C_j C_k + A3^0 (nu . C) = 0, linear in (pi, A3^0).
sat/cdcl2.c: the CNF encoder moved into C (about 10 ms per instance instead of 300 ms); agrees with the Python encoder on 40 of 40.
Controls: planted degenerate instance SAT and verified with the a variable; off-ideal perturbation UNSAT; a planted instance with the
 pairing hidden by a random GL5 change is recovered through the whole pipeline (order zero -> basis -> SAT -> verified).
5-dim killers of T_C5 + xuv by the type lemma: K* (1 rep), K1(4-dim) + x (828 reps), K1(3-dim) + <x+d, u> (5 x 128): 1469 Lsp.
Result: 33,084 (pi, nu) candidates pass order zero; 33,083 UNSAT within 10 s; the last one (K1 = <u0, u1+u2, u1+u3, u1+u4>, + x)
 UNSAT after 50 s of search. No SAT.  K* alone has no order-zero candidate at all.
So: no 3-term decomposition of a(T_C5 + xuv) whose forms span exactly 5 dimensions.
Remaining for s(C5+K2) = 3: (b) six independent forms with dim(Lsp cap V1) = 5 and x in Lsp; (c') forms spanning <= 4 dimensions
 (Lsp = 3-dim killer + x, 5 reps; kernel isotropic m2 = m3 = 0 or hyperbolic l3 = m3 = 0).

## 6cm. ChatGPT summary pasted 2026-11-28 (all [given], unseen rounds assumed correct per user)

Paper I: double-contraction rank lemma O(s^{3/2}) tight; global uniqueness above min rank 8t; unified forcing theorem with corollary
 "strength is exactly additive under direct sum with a high-rank block"; NP-completeness of sigma via 3-SAT with t <= 86 m, factors
 unrestricted; FPT 2^{O(t^4)} poly(n); obstruction dimension d(t) <= 2^{O(t^2 log t)}.
Sister paper: divided-power lower bound; sigma(gamma_2(A)) = floor(rank A / 4); low-rank counting; syzygy bound 2k; near-saturated hardness.
Paper II: 2 versus 3 dichotomy for alternating matrix spaces.
Relevance to this log:
 (1) sigma there is exactly our ordinary strength. If the NP-completeness holds, the blow-up route through graph tensors is no longer
     needed for the hardness headline; C5 + K2 now matters only for the structure question (is s additive / is s = vc on triangle-free graphs).
 (2) Their additivity corollary needs a HIGH-RANK block. xuv is the lowest-rank block possible, so our case is the opposite regime and
     is not covered. A counterexample at C5 + K2 would be consistent with their theorem.
 (3) Their own item "obstruction dimension 8 <= d(1) <= 13" and our Lemma L (s = 1 characterisation) should be compared.
 (4) Suggested cross-test stands: run their FPT on a T_C5 for t = 2 (must fail) and t = 3 (must succeed).

## 6cm-2. ChatGPT round pasted 2026-11-28: deterministic common-core extraction (checked by hand); d(1) update [given]

Claim: for U = <F_1..F_k> in Lambda^2 V over a field of characteristic 2, rho(U)/2 <= c(U) <= rho(U) (rho = generic rank,
 c = min dim S with U in S ^ V), and a core with dim S <= rho(U) is found in deterministic O(k n^3 rho) field operations over the
 ORIGINAL field by iterating: pick any nonzero A in U, add im A to S, project to V / im A.
Key lemma: rho(U mod im A) <= rho(U) - rank A.  Proof checked: block form A = diag(J,0), generic B = [[P,R],[R^T,C]],
 rank(A + xB) = a + rank(xC - x^2 R^T (J + xP)^{-1} R); divide by x; the matrix C - x R^T (J+xP)^{-1} R is regular at x = 0
 because J is invertible, and specialisation does not raise rank. Correct. Same Schur-complement mechanism as my tau <= 2 Rmax proof.
Lower bound c >= rho/2: every element of S ^ V has rank <= 2 dim S. Correct. Tightness example <ab, ac> correct.
Limits (stated by ChatGPT, agreed): needs the error space as input; does not give FPT for decomposition.
Not run numerically here (generic rank needs an extension field); the proof is short and I verified each step.
[given] user reports ChatGPT now has 8 <= d(1) <= 10 for the single-product obstruction dimension (previously <= 13).

## 6cn. Round 89: forms spanning 4 dimensions: 311 of 315 structures dead; case (b) reduced by a lemma (r89.py, r89b.py, r89d.py)

4-dim killers of T_C5 + xuv: only K1 (3-dim killer of T_C5) + x (type lemma), 5 dihedral reps.
Kernel of the 6-tuple of forms is 2-dimensional; two Sp(6,2) orbits:
 ISOTROPIC (m2 = m3 = 0): a T = (a l1 + A1)(a m1 + B1) + (a l2 + A2) B2 + (a l3 + A3) B3.
   Gauge (hand): l2, l3 may be replaced by any basis of any complement of H = <l1,m1>; only H matters: 35 structures per Lsp.
   SAT (cdcl2, slots [l1,m1,l2,-,l3,-]): 175 of 175 UNSAT, each under 2 s. Planted control SAT and verified.
 HYPERBOLIC (l3 = m3 = 0): a T = two full pairs on a basis of Lsp + an a-free product A3 B3; 28 symplectic forms per Lsp.
   SAT with the free product is too hard for my solver (all 28 of the first reps time out at 2 s, direct "G = XY" SAT also slow).
   Exact order-zero test instead: G = A1^0 B1^0 + A2^0 B2^0 must equal X Y for quadrics X, Y in the 9 remaining variables;
   if G = XY then X G = 0, so X lies in the degree-2 annihilator of G (dimension 1 to 17): enumerate X, solve Y linearly.
   Controls: a true product passes, two disjoint quartic monomials fail.  Result: 136 of 140 fail; 4 survive (rep 3, annihilator dim 14).
Open in (c'): those 4 hyperbolic structures on one killer class.
Lemma for case (b) (hand): if Lsp = K1 + x with x in Lsp, six independent forms, then c(x) = uv and no other forced quadric involves u, v.
 First order sum pi_jk C_j C_k = 0 splits into the uv part and the rest, so sum_k pi(x,k) C_k = 0: the hyperplane K1' = ker pi(x, .) of K1
 kills T_C5 (the remaining single form cannot carry Lsp-degree 2). Hence K1 = K1' + y with K1' one of the 7290 4-dim killers:
 case (b) = 828 reps x 63 choices of y = 52,164 Lsp, the same size as case (a) (about 25 minutes of compute).

## 6co. Round 90: case (b) put in normal form and started (r90.py, r90b.py, r90c.py, r90d.py)

The pipeline route for case (b) is too slow (about 0.9 s per Lsp, 28,099 distinct 5-dim K1 up to the dihedral group: 7 hours).
Normal form (hand): let z be the partner of x. H = perp of <x,z> lies in ker pi(x,.) = K1' + <x>, so H is the graph of a functional on K1';
 the symplectic shear w -> w + pi(w,x) h + pi(w,h) x (h in H) removes the functional. So WLOG:
   pairs (l1,m1),(l2,m2) = a symplectic basis of the 4-dim killer K1' of T_C5 (28 structures), third pair (x, z), z in V1 \ K1'.
 Order zero: G_w = A1^0 B1^0 + A2^0 B2^0 in Lambda^4(V1/K1') must vanish modulo z, i.e. z G_w = 0.
 Count (r90c.py): 828 reps x 28 = 23,184 structures; allowed z mod K1': none for 1792, 3 for 8808, 15 for 11600, all 63 for 984 (G_w = 0);
 with the 16 lifts of z: 4,198,656 candidates.
 Test per candidate (r90d.py): exact coordinates -> order zero (always passes by construction: 0 failures, a consistency check)
 -> order-one linear test -> fixed-pairing SAT (cdcl2).
Progress (two streams, even/odd reps): about 100 + 20 of 828 reps; about 330,000 candidates: roughly 88 percent die at order one,
 the rest are UNSAT; 0 SAT, 0 timeouts.  Estimated remaining: about 2 hours of wall time (8 rounds at three double chunks each).
JOB 2 (4 hyperbolic survivors on K1 = <u1,u2,u4> + x): hand analysis of the pairing (u1,u4),(u2,u4+x): order zero factorises as
 G = (uv + u3x34)(u0x01 + u3x23); the natural completion leaves one monomial of defect (u0u2x12x40 or u1u3x12x34). Not decided.

## 6cp. Round 91: case (c') closed; case (b) at about one third (r91.py, r91b.py, r91c.py)

JOB 2: the 4 hyperbolic survivors on Lsp = <u1,u2,u4,x>: for each, G has exactly 216 quadrics X with XY = G solvable.
 SAT with A3^0 = X fixed (slots [l1,m1,l2,m2,-,-], Python encoder with unit clauses, 20 s limit): 4 x 216 = 864 instances, ALL UNSAT (111 s).
 Hence no 3-term decomposition whose forms span exactly 4 dimensions: case (c') closed (isotropic 175/175 UNSAT, hyperbolic 136 by the
 product test + 4 by SAT).
JOB 1: r91b.py = faster front end for case (b) (coordinates for (K1', w) once, z by one substitution); agrees with r90d.py on reps 0, 3, 4.
 Bottleneck is the SAT stage (about 10 percent of candidates, 10 to 17 ms each).
 State: even reps to about 310, odd reps to 163 of 828; about 1.2 million of 4.2 million candidates; 0 SAT, 0 UNK.
Literature note [external, searched 2026-11-28]: Brand, Kaski, Wang (ESA 2026, arXiv 2607.02241) prove NP-hardness of slice strength
 S_{d-1,1} (d >= 3) and two-slice strength S_{d-2,1,1} (d >= 4) in characteristic zero: both types contain linear factors.
 Bik, Draisma, Lampert, Ziegler (arXiv 2502.10007): strength vs border strength, field extensions.

## 6cq. Round 92: case (b) at 50 percent (r92.py, sat/cdcl3.c)

sat/cdcl3.c adds a batch mode (-b: many instances in one file, fork per instance); r92.py batches the SAT calls per representative.
 Validated on rep 2: identical counts to r91b (5184 candidates, 3680 order-one deaths, 1504 UNSAT). Gain only 1.35x: the cost is the
 encoding itself (about 13 ms per instance), not process start.
State: even reps to 544, odd reps to 281 of 828 (412 of 828 = 50 percent); 2,104,320 candidates:
 1,862,560 die at order one, 241,760 UNSAT, 0 SAT, 0 UNK, 0 order-zero failures (consistency check).
Plan: O continues with step 4 from 281; new stream P = start 283 step 4; E continues step 2 from 544.

## 6cr. Round 93: case (b) finished.  THEOREM (computer-assisted): s(R_{C5+K2}) = 4.

Case (b) totals (streams E, O, P, F2, F3; an overlapping run of stream F was discarded and redone as F2, F3):
 4,198,656 candidates = exactly the count predicted by r90c.py; 0 order-zero failures; 3,752,576 die at order one;
 446,080 UNSAT by SAT; 0 SAT; 0 UNK.
THEOREM. Let T = T_{C5} + xuv (13 variables) over F2. Then a T is not a sum of 3 products of quadrics; since vc = 4 gives 4, s(R_{C5+K2}) = 4
 = s(R_{C5}) + s(R_{K2}).  In particular nu = 3 < s = vc = 4, and strength is additive for this disjoint union.
Case tree (r = dimension of the span Lsp of the six linear forms; Lsp is a killer; K1 = Lsp cap V1):
 r <= 3: impossible, lambda(T) = 4.
 r = 4: Lsp = K1 + x, K1 a 3-dim killer (5 reps). Isotropic kernel: 175 structures UNSAT. Hyperbolic kernel: 136 of 140 fail the exact
        product test at order zero, the other 4 UNSAT for all 216 factorisations each.                                  [6cn, 6cp]
 r = 5: WLOG m3 = 0; 1469 Lsp (K*, K1(4)+x, K1(3)+<x+d,u>); 33,084 (pi, nu) pass order zero; all UNSAT.                [6cl]
 r = 6, type B (x,u,v independent mod Lsp): K1 of dim 3, 4285 Lsp, 64,800 first-order forms, none passes order one.     [6cc]
 r = 6, type A, dim K1 = 3: 13,975 Lsp, 1,226,176 forms, 24,576 pass order one, all die at joint order two.            [6cd]
 r = 6, type A, dim K1 = 4: 52,992 Lsp, about 5.07 M forms, all die at order two except 448 forms, which are UNSAT.     [6ce-6cj]
 r = 6, type A, dim K1 = 5 (x in Lsp): normal form, 4,198,656 candidates, all die at order one or are UNSAT.           [6co-6cr]
Trust assumptions:
 (1) the C5 killer lists (30 of dim 3, 7290 of dim 4) from the C5 theorem (two independent counts there);
 (2) hand lemmas: type dichotomy A/B; K1 is a killer in type A; GL3 normalisations; Sp(6,2) orbit facts for degenerate kernels;
     gauge reductions (radical shift in r = 5, complement freedom in r = 4 isotropic); 4-dim killer lemma and shear normal form for dim K1 = 5;
 (3) linear order tests (first order, order one, joint order two with both orientations), validated by planted positive controls;
 (4) my own CDCL solver (sat/cdcl.c, cdcl2.c, cdcl3.c): tested on pigeonhole and 200 random 3-SAT instances, agrees with the independent
     0 = 1 refutations on the K* + u2 family, every SAT answer in controls verified by multiplication; UNSAT answers are NOT proof-logged.
 Not independently re-implemented. A second implementation of the r = 6 enumeration or DRAT logging would upgrade the status.

## 6cs. Round 94: general "disjoint edge costs 1" lemma: not proved; context from the literature (r94.py)

Hand attempt. From a(T1 + xuv) = sum_{i<=s} P_i Q_i: third-derivative and coefficient-of-uv identities give
 x = sum(p_i m_i + q_i l_i) and "u-linear and v-linear parts of all quadrics lie in Lsp", plus A3^0 = 0 for the partner of x in the
 normal form. None of these removes a term: every specialisation that kills xuv (x = 0, u = 0, v = 0, u = a) leaves s products.
 The step that would be needed is "a degenerate product (A)(a z + B) with A in the ideal of the forms can be absorbed into the other
 s - 1 products"; this is false in general (it is exactly how C5 itself gets 3 terms from a 2-pair skeleton). No general lemma.
 What the C5 + K2 proof really used is finiteness (killer lists of C5), not a structural shortening argument.
Direct SAT sanity checks: triangle + K2: s = 1 UNSAT (80,103 conflicts), s = 2 SAT verified.  C4 + K2: s = 2 and s = 3 both time out
 (direct encoding too hard at 11 variables); both values are known anyway from nu = vc = 3.
Literature context [external, searched 2026-11-28]:
 - Gowers, "The slice rank of a direct sum" (arXiv 2105.08394): slice rank IS additive under direct sums.
 - arXiv 2107.08864 (section 7): tensor rank additivity (Strassen) was disproved by Shitov; Gowers asks about partition rank and guesses
   it is NOT additive; odd partition rank conjectured additive.
 - Rupniewski (arXiv 2209.11040): additivity proved for specific small tensors by case analysis: same genre as our C5 + K2 theorem.
 So additivity of quadric-pair strength (a partition-rank type quantity) under direct sums is an open-type question in general;
 our result is one exact data point (additive) in characteristic 2; it does not settle the general question.
Recommendation for the next block of work: novelty/literature check of the main claims (I can do this with search), then exact d(1)
 once the definition is supplied.

## 6ct. Round 95: novelty check part 1 -> NOVELTY.md
Six claims searched (five queries). No prior hardness result found for quadric-pair strength; closest is Brand-Kaski-Wang (slice types).
Real prior-art risk on the FPT claim: ECCC TR14-018 (deterministic poly(n) structured decompositions over F_p for degree < p).
S_4 exact value and the parity problem: nothing specific found. Part 2 pending (Ivanyos-Qiao, hyperpfaffians, graph tensors, syzygies).

## 6cu. Round 96: novelty check part 2 (appended to NOVELTY.md)
Bhattacharyya ECCC TR14-018: poly(n) for fixed (k, Delta, Gamma) over F_p, REQUIRES p > d; arbitrary Gamma covers "sum of k products".
 So strength <= k for fixed k is in P in high characteristic; F2 quartics are outside. FPT claim must be framed as the p <= d regime.
Bei-Chen-Guan-Qiao-Sun (ITCS 2020): max independent set reduces to max isotropic space of alternating matrix spaces: Paper II's
 dichotomy is at risk until that paper is read for bounded numbers of generators.
Hyperpfaffians (Barvinok, Luque-Thibon): our top-coefficient formulation is classical as an identity.

## 6cv. Round 97: independent confirmation of s(C5) = 3; claim 7 of the novelty check settled (r97.py, sat/cdcl4.c)

JOB B. New pipeline (fixed coordinate forms + SAT, cdcl4 = cdcl3 plus slot value -2 "quadric forced to zero"), 10 variables, 2 terms:
 controls: planted rank-4 and rank-3 instances SAT and verified with the a variable.
 rank 3 (forms span a 3-dim killer, WLOG m2 = 0): 5 dihedral reps x 168 ordered bases = 840 instances, all UNSAT (3 s).
 rank 4 (forms a basis of a 4-dim killer): 828 dihedral reps x 28 symplectic structures = 23,184 instances, all UNSAT (68 s).
 rank <= 2 impossible (no killer of dimension < 3).
 So a T_{C5} has no 2-term decomposition: s(C5) = 3 now rests on two methods (order-by-order tests of rounds 62-70, and SAT).
 Shared input: the killer lists (30 of dim 3, 7290 of dim 4), themselves counted twice in rounds 62-70.
JOB A. Bei, Chen, Guan, Qiao, Sun (arXiv 1904.03950), first 100k characters read through a summariser:
 NP-hardness of maximum isotropic space and isotropic 3-decomposition is proved only for matrix spaces whose dimension grows with the
 graph; no hardness for constant dimension; a single matrix or a pair always has an isotropic 2-decomposition; constant-dimensional
 spaces are listed as something the authors want to understand. Verdict for ChatGPT's "2 generators in P, 3 NP-complete": not contained
 in that paper; it addresses a gap the paper points at. Must cite it.

## 6cw. Round 98: machine check of sigma(gamma_2(A)) = floor(rank A / 4) [given] on ranks 4 to 12 (r98.py)

A = p_1 + ... + p_r, p_i = x_{2i-1} x_{2i}; gamma_2(A) = sum_{i<j} p_i p_j. Direct SAT "Q = sum of t products of quadrics":
 rank 4:  t = 1 SAT.                                   formula 1
 rank 6:  t = 1 SAT:  (p2 + p3)(p1 + p2 + x3x5)        formula 1
 rank 8:  t = 1 UNSAT (135,777 conflicts), t = 2 SAT   formula 2
 rank 10: t = 1 UNSAT (122,959 conflicts), t = 2 SAT   formula 2
          found: (p3 + p4 + x7x9)(p2 + p3) + (p2+p3+p4+p5)(p1+p2+p3+p4 + x7x9)
 rank 12: t = 3 SAT; t = 2 TIMEOUT at 150 s (the lower bound 3 follows from gamma_3 != 0 and Theorem D, proved by hand earlier).
 h_gamma computed on all instances equals floor(r/2). Every SAT decomposition verified by multiplication.
No contradiction with the [given] formula; ranks 4 to 10 fully confirmed by machine, rank 12 confirmed modulo Theorem D.

## 6cx. Round 99: killer lists re-derived from scratch; ONE MISSED KILLER FOUND AND REPAIRED; THEOREMS.md written

sat/killers.c enumerates every subspace of F2^10 in reduced echelon form and tests T * k_1 ... k_d = 0 with 1024-bit bitsets (3.3 s for dim 4).
 dim 2: 0 of 174,251; dim 3: 30 of 6,347,715 (identical to r62 list); dim 4: 7291 of 53,743,987.
 The old list (r68) had 7290: it MISSED K0 = <u0+u1, u0+u2, u0+u3, u0+u4> (all vertex variables identified; dihedral-invariant; exotic).
Repair (all cases involving 4-dim killers re-run for K0):
 C5, 2 terms, Lsp = K0: 28 structures UNSAT (r99a.py)                      -> Theorem A stands.
 C5 + K2: r = 5, K0 + x: 448 candidates UNSAT; case (a) K1 = K0: 64 Lsp, 82,432 first-order forms, none passes order one;
 type B with K1 inside K0: 15 Lsp, 800 forms, none passes order one; case (b) K1' = K0: 28,224 candidates, 26,880 die at order one,
 1,344 UNSAT (r99b.py, r99c.py)                                             -> Theorem B stands.
Corrected statement: 7291 killers of dim 4 (3740 contain a 3-dim killer, 3551 exotic).
THEOREMS.md: self-contained statement, lemmas, case tree, scripts, controls, trust assumptions.

## 6cy. Round 100: second-method checks of the enumerated inputs (sat/killers2.c, r100.py)

1. Gluing killers re-derived by enumerating ALL subspaces of F2^10 and testing "T1 mod K1 nonzero with a 3-dim linear annihilator":
   dim 2: 5 of 174,251; dim 3: 4285 of 6,347,715. Both sets IDENTICAL to r75_partial.json.
   (So the 15 subspaces inside K0 were already in the 4285; the extra run in round 99 was a duplicate, harmless. THEOREMS.md corrected.)
2. Dihedral orbits of the 7291 four-dimensional killers: 829 orbits, sizes 1 (K0), 198 x 5, 630 x 10; sum 7291.
   The 828 stored representatives cover exactly 7290; the only uncovered killer is K0, handled in round 99.
3. No killer of T_C5 + xuv of dimension 2 among all 11,180,715 subspaces of F2^13 (8.6 s). Dimension 3 has 3.27e9 subspaces
   (I had the wrong count, 97.7 million, in the plan): about 40 minutes of C time, stopped after 10; not completed.
   The claim lambda = 4 therefore rests on lemma B1 (hand) plus the dimension-2 check.
4. SAT stage spot check with a different encoder: 50 random order-one survivors of case (b) re-solved with the Python encoder
   and sat/cdcl: 50 of 50 UNSAT (planned 200; sampling was slowed by the other job).
No disagreement found in this round.

## 6cz. Round 101: lambda(T_C5 + xuv) >= 4 by machine; SAT spot check completed (sat/killers3.c, r101.py, r101b.py)

1. All 3,269,560,515 three-dimensional subspaces of F2^13 enumerated in 29 parallel parts (first-row pivot and residue split;
   per-part counts in r101_parts.json; total equals the Gaussian binomial [13,3]_2 exactly): 0 killers of T_C5 + xuv.
   With the dimension-2 check (11,180,715 subspaces, 0 killers) this makes "no killer of dimension <= 3" a machine fact,
   independent of the hand type lemma. (Dimension 1 and 0 are trivial.)
2. SAT spot check with the Python encoder and sat/cdcl on random order-one survivors of case (b): 130 more, all UNSAT.
   Total 180 of 180 agree with the C encoder.
Hardening stops here. Remaining unverified-by-second-method component: the order-test code used in the six-form cases
 (validated by planted controls only).

## 6da. Round 102: smallest quartics that are not a single product of quadrics (my proxy, not ChatGPT's d(1)) (r102.py)

n <= 6: every quartic is a product A*B. Proof: Lambda^4(V) = Lambda^2(V*) (x) det for dim V = 6 (n < 6 embeds), GL6-orbits = rank 2, 4, 6 of
 the dual alternating form; representatives x3x4x5x6, x5x6(x1x2 + x3x4), gamma_2(p1+p2+p3) = (p2+p3)(p1+p2+x3x5): all products.
n = 7: non-products exist. Certified by direct SAT (t = 1 UNSAT):
   x1x2x3x4 + x4x5x6x7                (two monomials sharing one variable; 21 s)
   x1x2x3x7 + x4x5x6x7
   x1x2x3x4 + x1x2x5x6 + x3x4x5x6 + x1x3x5x7
   the complement (dual) of the Fano-type 3-form 123+145+167+246+257+347+356
 while x1x2x3x4 + x3x4x5x6 + x1x5x6x7 IS a product (explicit factors found).
 Random quartics in 7 variables: 12 products, 7 non-products out of 19.
So the smallest witnesses of sigma >= 2 live on exactly 7 variables. Note x4(x1x2x3 + x5x6x7) has mixed strength 1 (a slice) but
quadric-pair strength 2, and its divided-power height is 1: neither the divided-power bound nor slices detect it.
Relation to ChatGPT's [given] 8 <= d(1) <= 10: unknown without the definition; if d(1) is "the least d such that every non-product
has a non-product restriction to at most d variables", then 7-variable non-products give d(1) >= 7, consistent with their lower bound 8.

## 6db. Round 103: classification of 7-variable quartics by "single product or not" -> SEVEN.md (r103.py, r103b.py)
12 bins of the contraction-rank invariant on 3-forms of F2^7 (incl. zero); dual quartics: 7 nonzero bins are products, 4 are not
(sigma = 2): signatures (0,0,63,64) [generic, 41 percent of all quartics], (0,7,56,64), (1,0,126,0), (1,28,98,0) [123 + 456].
3 representatives per bin, constant answers. Completeness of the bin list not proved.

## 6dc. Round 104: the 7-variable classification is complete and exact (sat/stab7.c, r104b.py, r104c.py; SEVEN.md updated)
Stabiliser orders by exhaustive backtracking; two small orbits by BFS: 11811 (decomposable) and 1,763,776.
Orbit sizes of the 11 representatives + 1 sum to exactly 2^35, so the 12 bins are exactly the GL7(F2)-orbits of 3-forms on F2^7.
Generic orbit: stabiliser order 12096 = |G2(2)|, size 13,545,799,680 (39.4 percent), NOT a product.
Non-products in total: 13,850,428,992 quartics = 40.31 percent, in 4 orbits; all have sigma = 2.
Mechanism separating products from non-products: not found yet.

## 6dd. Round 105: image of the product map on 7-variable orbits (r105.py; SEVEN.md updated)
9000 random products A*B by rank pair hit exactly the 7 product orbits (and zero), never the 4 non-product orbits: independent confirmation
of the SAT classification. Linear-annihilator count and Ann_2 dimension do not separate products from non-products. Mechanism open.

## 6de. Round 106: minimal non-products exist on 8 variables (sat/min8.c, r106.py; SEVEN.md updated)
gamma_2 of rank 8 has 0 non-product hyperplane restrictions out of 255 and is itself a non-product: a minimal obstruction on 8 variables.
A hill-climbing search (odd number of complementary monomial pairs forces height 2) found a second one in 7 restarts.
D >= 8 under my definition; consistent with ChatGPT's lower bound. For n >= 9 minimal non-products need gamma_2 = 0.

## 6df. Round 107: 9-variable search (sat/min9.c, r107.py, r107b.py; SEVEN.md updated)
53 quartics on 9 variables with gamma_2 = 0 and all codimension-2 restrictions products; 48 products, 4 undecided, 1 non-product Q*
which turns out to live on 8 variables (x3 absent): a minimal non-product on 8 variables with divided-power height 1.
No genuine 9-variable minimal non-product yet. The search objective must force all 9 variables to be essential and use an 8-variable
product oracle (SAT) for hyperplane restrictions.

## 6dg. Round 108: 9 variables, nondegenerate candidates (sat/min9b.c, r108.py, r108b.py, r108c.py; SEVEN.md updated)
11 nondegenerate candidates: 9 products, 2 certified non-products, both with a non-product hyperplane restriction. No 9-variable minimal
non-product. D >= 8 stands; D = 8 is consistent with everything seen but the sample is small.

## 6dh. Round 109: 9-variable search closed (r109.py, r109_table.json; SEVEN.md summary written)
19 nondegenerate candidates in total: 16 products, 3 non-products none minimal. D >= 8, no example at 9, no proof of D = 8.

## 6di. Round 110: at least 7 kinds of minimal non-products on 8 variables (sat/min8b.c, r110.py; SEVEN.md updated)
Fingerprints by hyperplane-restriction orbit types: 2 kinds of height 2 (gamma_2 of rank 8 is homogeneous: all 255 restrictions in one
orbit), 5 kinds of height 1 (one is a slice x*C). Lower bound on the number of orbits; completeness unknown.

## 6dj. Round 111: x8 * C is a product iff C has a-strength 1; Lemma L confirmed on all 11 cubic orbits in 7 variables (r111.py)
Products: 123; 123+145; 7(13+24+56); triangle tensor 136+357+267. All other 7 orbits: not a product.
Orbit (0,7,56,64), C = 123+245+156+357: x8*C is a minimal non-product on 8 variables.

## 6dk. Round 112: exact a-strength of all 11 cubic orbits on 7 variables (r112.py; SEVEN.md updated)
s = 1 for 4 orbits, s = 2 for 7 orbits; none has s = 3. Generic orbit: lambda = 3, s = 2. Explicit 2-term decompositions recorded by SAT.

## 6dl. Round 113: cubics on 8 variables (r113.py, r113b.py, r113c.py, sat/kgen.c; SEVEN.md updated)
Direct SAT at 9 variables with t = 2 is too weak (timeouts on trivially decomposable forms). Two-stage method (killers + fixed forms) decides
instantly: 124 of 124 random 8-variable cubics have s <= 2; slice rank never exceeds 3 in 8387 samples. 3 K2 on 9 variables has s = 3.
Open refinement: is there a 9-variable cubic with s = 3 that is not explained by the matching/divided-power bound?

## 6dm (round 114) 9-variable cubics: is there s = 3 beyond the matching bound d(T)?
Scripts r114.py, r114b.py (decide() of r113b.py with NVc = 9). Throughput is the finding: one cubic costs 15 to 130 s.
- 123+456+789: d = 3, lambda = 3, 343 killers of dim 3, 23079 of dim 4; 99,624 fixed-form instances on the first 1500 killers all UNSAT (consistent with s = 3 from Theorem M, not a full certificate).
- Path P5 tensor: d = 2, lambda = 2, s <= 2 by slices.
- 6 random cubics: (lambda 3, d 2): 2, both s <= 2 (rank-4 SAT). (lambda 3, d 3): 4, s >= 3 by Theorem M, SAT stage capped (300 of 3215 to 10631 killers, all UNSAT).
- No cubic with d <= 2 and s >= 3 found. Sample (2 relevant cases) is far too small to say anything.
- Fix for next round: skip every cubic with d = 3 (Theorem M decides it), sample only d <= 2, and order 4-dim killers so that SAT hits come early.

## 6dn (round 115) 9-variable cubics with d <= 2
r115.py, log r115.log. 203 cubics with d <= 2 decided, all s <= 2: lambda 1: 2; lambda 2: 162 (slices); lambda 3: 39 (37 rank-3 SAT, 2 rank-4 SAT). No undecided, no s >= 3.
Flaw: generator mode 0 (all monomials meet a fixed pair) forces lambda <= 2 trivially, so only the 39 lambda-3 cases carry weight. No cubic with d <= 2 and lambda >= 4 appeared; the run ended inside one long case (unknown type).
Sharper question: does d(C) <= 2 force slice rank lambda <= 3 on 9 variables? If lambda = 4 with d <= 2 exists, that is where s = 3 could hide.

## 6do (round 116) d <= 2 does NOT bound slice rank on 9 variables
r116.py. dT is the divided-power invariant: prod(1+m) = sum_k T^(k), d = max k with T^(k) != 0; T^(3) is the parity of the number of partitions of the 9 variables into 3 monomials of C, so d <= 2 holds for exactly half of all cubics.
3691 random cubics (density 0.3 to 0.5): d = 3: 1884; d <= 2 with a 3-dim killer (lambda <= 3): 738; d <= 2 with NO killer of dim <= 3 (lambda >= 4): 1069.
So the conjecture "d <= 2 implies lambda <= 3" is false; about 29% of all 9-variable cubics have d <= 2 and lambda >= 4.
Strength of these: UNDECIDED. decide() timed out (45 s) on all 4 tried. This is the generic case, so the question is now: is the generic 9-variable cubic with T^(3) = 0 of a-strength 2 or 3?

## 6dp (round 117) one generic 9-variable cubic with d <= 2, lambda = 4
r117.py, cubic in r117_C.json (24 monomials, seed 116 first hit). 4-dim killers: 3247 (kgen 0.1 s; dimension count predicts [9,4]_2/2^10 = 3232, so lambda = 4 is generic and "lambda >= 5" was a wrong hope). No killer of dim <= 3.
Reason for the reduction: a C = sum of 2 pairs gives C = l1 B1 + m1 A1 + l2 B2 + m2 A2, so <l1,m1,l2,m2> is a killer of dim <= 4; dim 4 means the tuple is a basis, 28 classes mod Sp(4,2).
Rank-4 fixed-form SAT on 680 of 3247 killers (shuffle seed 1, 28 structures each): 19032 UNSAT, 8 UNKNOWN (5 s cap), 0 SAT. Remaining 2567 killers plus the 8 unknowns to do. Not yet a certificate.

## 6dq (round 118) certificate for r117_C.json, continued
r118.py (resumable, state r118_state.json). Killers 680..1239 done: 15671 UNSAT, 9 UNKNOWN (5 s cap), 0 SAT. Total 1240 of 3247 killers: 34703 UNSAT, 17 UNKNOWN (8 old unlocated + 9 located), 0 SAT. Remaining 2007 killers, about 4 rounds.

## 6dr (round 119) certificate continued
r117_C.json: 1760 of 3247 killers done. 49255 UNSAT, 25 UNKNOWN (8 old unlocated + 17 located), 0 SAT. Remaining 1487 killers, about 3 rounds.

## 6ds (round 120) certificate continued
r117_C.json: 2360 of 3247 killers done. 66049 UNSAT, 31 UNKNOWN (8 old unlocated + 23 located), 0 SAT. Remaining 887 killers, about 2 rounds.

## 6dt (round 121) certificate continued
r117_C.json: 2960 of 3247 killers done. 82841 UNSAT, 39 UNKNOWN (8 old unlocated + 31 located), 0 SAT. Remaining 287 killers, 1 round.

## 6du (round 122) first pass complete
r117_C.json: all 3247 killers done. 90877 UNSAT at 5 s, 0 SAT, 39 UNKNOWN (31 located, 8 unlocated in killers 0..679).
r122.py (30 s cap, state r122_state.json): 19 of the 31 located unknowns rerun, all UNSAT (5 to 16 s each). 12 located + 8 unlocated remain.
Still needed before claiming s = 3: those 20, and an independent re-derivation of the killer list.

## 6dv (round 123) unknowns
r122.py: all 31 located unknowns UNSAT at 30 s cap. r123.py (rerun of killers 0..679 at 30 s cap, state r123_state.json): killers 0..319 done, 8960 UNSAT, nothing else. 320..679 remain (contains whatever is left of the 8 old unknowns). Then: positive control at lambda 4, independent killer enumeration.

## 6dw (round 124) early batch clean; control not built yet
r123.py: killers 0..679 rerun at 30 s cap: 19040 UNSAT, nothing else. So for r117_C.json every one of 3247 x 28 = 90916 instances is UNSAT (first pass 90877 + 31 reruns + the 8 old unknowns covered by the rerun), no unknowns left.
Control (r124.py): planted C' = x1 B1 + x2 A1 + x3 B2 + x4 A2 with quadrics in x5..x9 and A1B1 + A2B2 = 0: no instance without a 3-dim killer found in 100 s (loop never exited). Likely this restricted family always has slice rank <= 3. Control carried over: let the quadrics use all 9 variables, or perturb by GL and use SAT-found decompositions.
Weaker existing control: round 115 had two cubics solved by the rank-4 stage on 9 variables (lambda 3).

## 6dx (round 125) positive control at slice rank 4: PASS
r125.py, r125b.py, control in r125_control.json. Planted a C' = sum of 2 pairs with l,m = x1..x4, quadrics on all 9 variables, (B1,B2) from the nullspace of the linear system A1 B1 + A2 B2 = 0. Families: generic A1,A2 (nullspace dim 3, only trivial syzygies, lambda <= 3 always, 924 samples); A_i = p1 q + p2 q' (dim 16+, lambda <= 3 in 918 samples); A_i = p1 q + p2 q' + p3 q'' : 1 hit with no 3-dim killer in 916 samples.
Identity a*C' = sum of 2 pairs verified by multiplying out. After a random GL9 map: 30 monomials, no 3-dim killer, 3803 killers of dim 4.
Pipeline: kgen lists the planted killer (index 1734); on it 1 of 28 structures SAT, 27 UNSAT (as it should be). In shuffled order, first 280 killers: 144 SAT, 7693 UNSAT, 3 UNKNOWN. So a decomposable lambda-4 cubic shows SAT on about 2% of instances, and the test cubic r117_C.json showed 0 in 90916.
Consequences: (a) "s <= 2 forces lambda <= 3 on 9 variables" is false; (b) lambda-4 cubics with s = 2 are rare among planted ones (1 in 916) and special.
Remaining: independent enumeration of the 3247 killers of r117_C.json.

## 6dy (round 126) killer list re-derived; THEOREM C written
sat/kind.c (independent RREF enumeration + substitution test) agrees with sat/kgen on r117_C.json (0, 0, 0, 3247 killers in dims 1..4) and on the control (0, 0, 0, 3803): symmetric difference 0 in all 8 comparisons. Note [9,2]_2 = 43435 (the 10795 in the round prompt was wrong). Theorem C added to THEOREMS.md: explicit 9-variable cubic with d = 2 and s >= 3.

## 6dz (round 127) search for a separating invariant
r127.py. For Theorem C cubic, the control (s = 2) and 10 random cubics of the class (d <= 2, lambda = 4):
- not separating: divided-power profile (C^(3) = 0 for all, C^(2) has 35 to 51 terms), derivative span (9 for all), rank of C*E_k for k = 1, 2, 4, 5 (9, 36, 36, 9 for all), killer counts (k4 2347 to 3803, k5 201075 to 209139; control 3803 / 209139, rand6 3547 / 209139).
- CANDIDATE: rank of multiplication C: E_3 -> E_6 (84 x 84). Theorem C cubic 80, eight random cubics 80, two random cubics 78, control 74. Equivalently dim Ann_3(C) = 4 (generic), 6, and 10 for the control.
Hypothesis H: s(aC) <= 2 forces dim Ann_3(C) >= some bound b with 4 < b <= 10. Untested: one control only. Killer counts k4 take few values (3247 three times, 3279 twice), k5 = 207123 five times: these look like they are functions of a finer invariant.

## 6ea (round 128) Hypothesis H: s <= 2 implies dim Ann_3(C) >= 6
Theory (hand): from aC = P1Q1 + P2Q2 (P_i = a l_i + A_i, Q_i = a m_i + B_i) one gets forced QUARTIC annihilators of C: A1A2, A1B2, B1A2, B1B2 (since aC * P1P2 = 0 etc.), but I found no forced cubic annihilator by direct manipulation. Ann_4 has dim 90 for all cubics tested, so it does not separate. So H has no proof sketch yet.
Structure: the pairing (q, q') -> top coefficient of q q' C on E_3 is symmetric with zero diagonal (q^2 = 0), hence alternating, so rank(C: E_3 -> E_6) is even and dim Ann_3 is even; C itself is in Ann_3.
Experiment (r128.py): 600 planted cubics with a 2-pair decomposition (families gen / low / low3, derivative span 9): dim Ann_3 distribution
 gen: lambda 2: 16 to 26; lambda 3: 12, 18.  low: lambda 3: 6 (9 times), 8 (60), 10 to 22; lambda 2: 16 to 26.  low3: lambda 3: 8 to 24; lambda 2: 16 to 28.
 Minimum over all 600: 6. Never 4.
300 random cubics (density 0.5): dim Ann_3 = 4: 205, 6: 74, 8: 13, 10: 5, 12: 2, 16: 1.
So empirically: s <= 2 implies dim Ann_3 >= 6, while 68% of random cubics have dim Ann_3 = 4. Caveat: planted families use coordinate forms and special syzygies; not a uniform sample of s <= 2 cubics.

## 6eb (round 129) H tested on non-planted cubics; no formula yet
r129.py. (1) 16 sparse random cubics (6 to 14 monomials, derivative span 9, lambda 3) with s <= 2 found by SAT (rank-3 stage): dim Ann_3 = 10 to 28, never 4. Consistent with H but weak: sparse cubics have large annihilators regardless. (17 more were undecided because the rank-4 stage was switched off.)
(3) 40 planted examples (family low): none of the hand candidates (C1 = l1B1 + m1A1, l1A1 + m1B1, l1A1 + l2A2, l1B2 + l2B1, l1A2 + l2A1, m1B2 + m2B1, l1B2 + m2A1, m1A2 + l2B1, l1m1l2, l1l2m2) kills C in general (each at most 1 of 40). Image of Ann_3 modulo ideal(l,m) has dim 2 to 6 with no fixed value. So the extra annihilators are not given by an obvious formula.
Unexplained and probably the key: a GENERIC cubic on 9 variables already has dim Ann_3 = 4, i.e. three annihilating cubics beyond C itself. Understanding these (equivariant constructions from C?) should come before attacking H.
Naming fix: my ann3 clashed with an older ann3 in the r79b chain; renamed ANN3 in r128.py.

## 6ec (round 130) Ann_3 = 4 is a 9-variable accident; new candidate: the Lie stabiliser
r130.py. Generic dim Ann_3 by number of variables n (random cubics): n = 6: 19; 7: 28; 8: 28; 9: 4 (sometimes 6, 8, 10); n = 10, 11, 12: 1 (only C itself). So the value 4 is special to n = 9, where C: E_3 -> E_6 is square and the pairing is alternating. As a scalable obstruction Ann_3 is doubtful.
Identity: for A in gl_n acting by derivations, C * (A.C) = A.(C^(2)); the identity matrix gives C*C = 0. So Ann_3 ∩ (gl_n . C) = {A.C : A.C^(2) = 0}.
Tangent space gl_9.C: Theorem C cubic: dim 81 (trivial Lie stabiliser), Ann_3 ∩ tangent = <C>, Ann_3 + tangent = E_3. Control (s = 2): dim 75 (6-dim Lie stabiliser) and all of its 10-dim Ann_3 lies inside the tangent space.
New hypothesis H2: s(aC) <= 2 forces a nontrivial Lie stabiliser (dim gl_n.C < n^2). This is defined for every n and has a counting heuristic behind it (the set of s <= 2 cubics is a union of orbits and is small). The three extra generic annihilators at n = 9 remain unidentified (not in the tangent space).

## 6ed (round 131) H2 tested: planted s <= 2 cubics always have Lie stabiliser dim >= 2
r131.py, n = 9, 450 planted cubics with a 2-pair decomposition (derivative span 9): stabiliser dim (81 - rank of gl_9.C)
 gen: 10 to 26 (mostly 18, 20).  low: 2 (3 times), 4 (3), 6, 7 (34), 8 to 26.  low3: 6 to 28.
 Minimum 2; never 0 or 1.
300 random cubics: stabiliser dim 0: 142 (47%), 1: 63, 2: 20, 3: 11, 4: 49, 5 to 13: 15.
So the candidate certificate is: stabiliser dim <= 1 implies s >= 3 (covers 68% of random cubics if true; Theorem C cubic has 0). Still empirical, same status H had; planted families are not a uniform sample.
Counting remark: slice rank <= 3 cubics form a family of dimension about 64 + 18 = 82 < 84, slice rank 4 is generic (74 + 20 > 84); s <= 2 with lambda = 4 is a proper subfamily (planted hit rate 1 in 916). A dimension count gives 'most cubics have s >= 3' but no explicit certificate. Nullity of the (S) system: generic (A1,A2) 3 (trivial syzygies only), low families 16 to 23.
Step (3) (n = 10) skipped for time.

## 6ee (round 132) mechanism behind the stabilisers: family-specific, H2 is in doubt
r132.py. Five planted cubics (family low) with stabiliser dim 2: in 3 of 5 the basis contains idempotent matrices of rank 6 (the others have rank 9 non-idempotent basis vectors; sums not examined).
Lemma (easy, proved): an idempotent derivation A (projection onto V1 along V0) kills C iff every monomial of C has even V1-degree, i.e. C lies in L2(V1) (x) V0 + L3(V0). With dim V0 = 3 this gives C = y1 Q1 + y2 Q2 + y3 Q3 + c y1y2y3: slice rank <= 3. So in these examples the stabiliser just reflects a 3-dim killer (they are lambda = 3 cubics), not the 2-pair decomposition.
Control (lambda = 4, s = 2), 6-dim stabiliser: two rank-1 nilpotent derivations x1 -> f, x3 -> f and x1 -> f', x3 -> f' (same two rows), which means f (d1 + d3) C = 0 and f' (d1 + d3) C = 0, so (d1 + d3) C is a multiple of f f': the derivative of C along one direction is a product of two linear forms (a rank-2 quadric). Plus three rank-4 nilpotents and one rank-5 idempotent. This is a special feature of the planted syzygy family (low-rank quadrics), not visibly a consequence of s = 2.
Assessment: H2 (and H) are probably artifacts of how I plant decompositions: all my nontrivial syzygies A1B1 = A2B2 come from quadrics sharing linear factors. Evidence for H2 downgraded. The right object to study is the syzygy variety {A1B1 = A2B2} itself: its components determine what s <= 2 cubics look like. Known components: trivial ((B1,B2) in span of (A1,0),(0,A2),(A2,A1)): slice rank 2; four-forms component A1 = ab, B1 = cd, A2 = ac, B2 = bd: slice rank 2. ChatGPT's Paper II '2 vs 3 dichotomy' [given] presumably contains exactly this classification; I have not seen it.

## 6ef (round 133) the syzygy A1B1 = A2B2 on 9 variables by rank type
r133.py, about 330,000 sampled pairs (A1, A2) built from products of random linear forms with shared forms. excess = nullity of (B1,B2) -> A1B1 + A2B2, minus dim(Ann_2(A1) x Ann_2(A2)), minus 1 for (A2,A1) when A1A2 != 0. Type = (rank A1, rank A2, rank A1+A2) as alternating forms.
- Excess is 0 for every sampled pair whose pencil is 'generic' in the weak sense seen: (2,2,4), (2,4,6), (2,6,8), (2,8,6), (2,8,8), (4,4,8), (4,6,8), (4,8,6).
- Excess is always positive when the pencil rank drops low: (2,2,2): 6; (2,4,2): 10; (2,6,4): 4; (4,4,2): 12 or 21; (4,4,4): 4, 5, 8, 20; (4,6,2): 14; (4,6,4), (4,8,4), (6,8,4), (8,8,4): 4 or more; (6,6,2): 14, 18; (6,6,4): 4 to 12.
- Mixed types: (2,4,4): 2 or 11; (2,6,6): 0 or 4; (4,4,6): 0 or 4; (4,6,6): 0, 2, 5, 8; (6,6,6): 0, 1, 5, 8, 12; (4,8,8): 0 or 5.
- Exotic syzygies at high rank exist but are rare: (6,6,8): excess 1 in 939 of 17003; (6,8,8): 351 of 15670; (8,8,6): 7 of 601; (8,8,8): 11 of 2711.
Reading: nontrivial syzygies are governed by shared linear structure between A1 and A2 (low pencil rank), with a thin extra family of excess 1 even at ranks (8,8,8). No clean closed statement yet. The (8,8,8) excess-1 pairs are the first planted material that is not low-rank, so they give a fair test of H2.

## 6eg (round 134) fair test of H2 on exotic high-rank syzygies; Lemma O (orbit dimension)
r134.py: 99 cubics with a 2-pair decomposition built from exotic syzygies of types (6,6,8) and (6,8,8) (no (8,8,8) hit in the time), with coordinate and with random forms l,m. All have lambda <= 3, Lie stabiliser dim 10 to 26, dim Ann_3 12 to 28. No counterexample to H2 or H; these cubics are even more symmetric than the earlier planted ones.
Lemma O (orbit-dimension obstruction; proof is standard, to be written carefully): work over the algebraic closure k of F2; GL_n acts on E_3 = cubics in k[x]/(x_i^2) (the ideal of squares of linear forms is invariant in char 2). Let S_t be the closure of the set of cubics with a-strength <= t; it is GL_n-stable. For C in S_t the orbit has dimension <= dim S_t, and dim Lie(Stab_C) >= dim Stab_C = n^2 - dim orbit >= n^2 - dim S_t. The Lie algebra of the stabiliser scheme is {A in gl_n : A.C = 0} with A acting by derivations, which is exactly the linear system solved in r131.py, and its dimension does not change under field extension. Hence:
   dim{A : A.C = 0} < n^2 - dim S_t  implies  s(aC) > t   (over F2 as well, since a decomposition over F2 is one over k).
For n = 9, t = 2: Theorem C cubic has stabiliser dim 0, so s >= 3 would follow from dim S_2 <= 80. All 1150 or so cubics with s <= 2 seen so far have stabiliser dim >= 2, consistent with dim S_2 <= 79. Missing: a rigorous upper bound on dim S_2 (needs the components of the syzygy variety A1B1 = A2B2; sampled local dimensions are lower bounds only).
Why this matters: the same statement holds for every n and t; if dim S_t grows like O(f(t) n) or anything below n^2, then any cubic with small Lie stabiliser has large strength, checkable by one linear system.

## 6eh (round 135) dimensions of S_1 and S_2 at n = 9 via tangent spaces; Lemma O checked numerically
r135.py. Tangent dim = rank of the differential of (l,m,A,B) -> C on the Zariski tangent space of the constraint (dA B + A dB summed = 0); at a general point of a component this bounds the dimension of that component's image from above.
t = 1 (A = pq, B = pr + qr'): tangent dim 37 (109 of 120), stabiliser dim 45. Lemma O needs stab >= 81 - 37 = 44. OK.
t = 2:
- slice-rank-2 component (A_i = 0): tangent 63, stabiliser 18 in most samples: 81 - 63 = 18 exactly. Formula for general n: dim = C(n,3) - C(n-2,3) + 2(n-2) = n(n-2), so stabiliser >= 2n.
- gen family: mostly (63, 18) again (only trivial syzygies), rare points up to tangent 73 with stabiliser 10 to 12.
- low / low3 families: tangent 48 to 80 (the top values are in the truncated part of the output; the point with tangent 80 was not inspected), stabilisers 17 to 46 in the visible part.
- In every visible sample stabiliser >= 81 - tangent, as Lemma O requires.
Maximum tangent dim seen: 80, so the best current guess is dim S_2 = 79 or 80 on n = 9 (observed minimum stabiliser 2 suggests 79). If dim S_2 <= 80 then stabiliser 0 implies s >= 3, which re-proves Theorem C by one linear system. 47% of random cubics have stabiliser 0.
Scaling warning: Lemma O is only useful while dim S_t < n^2. At n = 9, t = 2 it is borderline (79 or 80 against 81). The slice-rank-2 component has dim n(n-2) < n^2 for all n, but components carrying 3-dim killers plausibly have dim about (3/2) n^2 for large n, where Lemma O says nothing. So this tool is probably limited to t <= 2 or to small n unless refined (e.g. stabiliser inside a parabolic, or orbit dimension under a smaller group).

## 6ei (round 136) top component of S_2 at n = 9
r136.py, 327 planted points (low / low3). Tangent dim histogram at the top: 76: 19, 77: 14, 78: 30, 79: 0, 80: 11. Lemma O inequality stab >= 81 - tangent: 0 violations.
The 11 points with tangent 80: all lambda = 3, rank A1 = rank A2 = rank(A1 + A2) = 4, stabiliser 2 (7 points) or 4 (4 points). 80 is typical for this type (11 hits), not an isolated jump. Stabiliser 2 means orbit dim 79, so 79 <= dim(top sampled component) <= 80.
Shape: rank-3 structure, C = l1 B1 + m1 A1 + l2 B2 with A1 B1 = A2 B2 for some quadric A2, i.e. A1 B1 lies in B2 * E_2. Slice-rank-3 cubics form an 82-dim family; modulo K = <l1,m1,l2> the condition says the 6-variable quartic A1 B1 lies in the image of multiplication by B2 (15 -> 15, not surjective since B2*B2 = 0), which is at least one condition; the numeric value 80 says two.
Status: 'stabiliser dim 0 implies s >= 3 on n = 9' is now a precise conjecture. Missing step: prove dim S_2 <= 80, i.e. that no component of the image of {A1B1 = A2B2} has dimension 81 or more; the sampled families are not known to hit every component (the lambda = 4 component is hit only by the control, orbit dim 75).
Cheap decisive check: fraction of random slice-rank-3 cubics (C = y1 Q1 + y2 Q2 + y3 Q3, generic) with s <= 2. Point-count heuristic: 2^(dim - 82), so about 1/4 if dim 80, about 1/2 if dim 81 (in which case Lemma O is vacuous here).

## 6ej (round 137) generic slice-rank-3 cubics: about 30% have s <= 2
r137.py: C uniform in the ideal of <x1,x2,x3> (no 2-dim killer), 13 cubics decided or partly decided in 200 s.
- s <= 2 (SAT at the rank-3 stage): 4, with stabiliser dims 10, 8, 2, 7.
- rank-3 stage UNSAT on every 3-dim killer and first 150 four-dim killers UNSAT ('undecided', very likely s >= 3): 8, with stabiliser dims 1, 3, 4, 4, 4, 4, 5, 5.
- timeout: 1 (stabiliser 9).
Fraction with s <= 2: 4 of 12, about 1/3 (95% interval roughly 10% to 65%). Compatible with the point-count prediction 1/4 for dim 80, not with 'nearly all'. No s <= 2 cubic with stabiliser 0, so no evidence of an 81-dim component.
Side facts: generic slice-rank-3 cubics have stabiliser >= 1 (so orbit dim <= 80 inside an 82-dim family), and the stabiliser does not separate s = 2 from s >= 3 inside slice rank 3 (2 vs 1, 3, 4, 5): Lemma O is a one-way test only.

## 6ek (round 138) consolidation
Lemma O with full proof and Conjecture O9 written into THEOREMS.md; eps-substitution check of the Lie algebra identification passes (r138.py). STATUS.md section 9 added.

## 6el (round 139) Lemma O on graph tensors: uninformative, as expected
r139.py. T_G = sum over edges x_e u_v u_w, n = |E| + |V|. Lie stabiliser dim (diagonal part in brackets), orbit dim, and the dimension n(n-2) of the slice-rank-2 family:
 C5: n 10, stab 20 (5), orbit 80, n(n-2) = 80.   C7: n 14, stab 28 (7), orbit 168, 168.   2C5: n 20, stab 40 (10), orbit 360, 360.
 C5+K2: n 13, stab 28 (7), orbit 141, 143.   K33: n 15, stab 54 (6), orbit 171, 195.   Petersen: n 25, stab 70 (10), orbit 555, 575.
For cycles (and 2C5) the stabiliser is exactly 2n, so the orbit dimension equals the dimension of the slice-rank-2 family, although T_C5 has slice rank 3. In every case orbit dim <= n(n-2) <= dim S_2(n), so Lemma O cannot even show s > 2 for any of these, let alone s = 3 or 4. Structured tensors are too symmetric for an orbit-dimension argument. Lemma O stays a tool for generic cubics only.
Curiosity (unexplained): stab = 2n exactly for cycles; only a quarter of it is diagonal.
Decision: leave the stabiliser line. Next: data for the disjoint-edge lemma on small graphs (does s(R_{G+K2}) = s(R_G) + 1 hold for every graph G with at most 4 edges?), using the two-stage SAT method.

## 6em (round 140) small graphs; new formulation: star-triangle cover number
r140.py. Bounds valid for every graph: nu(G) <= s(R_G) (Theorem M, matching number) and s(R_G) <= stc(G), where stc(G) = minimum number of stars and triangles partitioning the edge set (a star at v is one slice u_v * (sum x_e u_w); a triangle has s = 1 by the computation below; decompositions add over edge-disjoint unions). On triangle-free graphs stc = vc.
Computed: K3: lambda 2, s = 1 (SAT on a 2-dim killer), so the triangle costs 1 although vc = 2. K3 + K2: s = 2 (SAT rank 3; lower bound nu = 2): the disjoint edge costs exactly 1 here. paw, C4, P4, 2K2: s = 2 = vc = nu (strength 1 UNSAT on every 2-dim killer).
For bipartite G, nu = vc (Konig), so s = vc and the disjoint-edge statement are automatic. The statement only has content when nu < stc: C5 (2 < 3, s = 3, Theorem A), C5 + K2 (3 < 4, s = 4, Theorem B). Next smallest cases: house graph (C5 plus a chord: nu = 2, stc = 3, n = 11), K5 (nu = 2, stc = 3, n = 15), C7 (3 < 4, n = 14).
Conjecture STC: s(R_G) = stc(G) for every graph G. It contains 's = vc on triangle-free graphs' and predicts s(K4) = 2, s(house) = 3, s(K5) = 3.
Tool warning: sat/kgen returned no killers for K2 (n = 3) and P3 (n = 5), where <x_e> resp. <u_center> are killers of dim 1; kgen seems unreliable for very small n. Results above for n >= 6 agree with hand counts (lambda = vc). To re-check with sat/kind before relying on small-n output.

## 6en (round 141) tool fix; house graph started
- sat/kgen is WRONG for n = 3 and n = 5 (returns no killers for K2 and P3; sat/kind finds 7 and 1 of dim 1). It agrees with sat/kind at n = 6 (K3: 35 killers of dim 2) and at n = 9 (round 126). From now on killers come from sat/kind2 / kind3 (kind generalised to n <= 12, with a partition option `kind3 n k M r masks`), kgen only as cross-check for n >= 6.
- House graph (C5 plus chord, n = 11, T in r141_house.txt): no killer of dim 1 or 2, 19 killers of dim 3 (file r141_k3.txt), so lambda = 3 = vc. Dim 4 needs 3.2e9 subspaces ([11,4]_2), not the 5.4e7 I wrote in the prompt; split in 64 parts.
- K3 explicit decomposition and the rank-3 SAT on the 19 killers: not done this round.

## 6eo (round 142) house graph: killers complete, SAT started
- Rank-3 structures on all 19 three-dim killers: 3192 instances, all UNSAT.
- Dim-4 killers: all 64 parts done (sat/kind3), subspace counts sum to 866,251,507 = [11,4]_2 exactly (the 3.2e9 in 6en was a miscalculation); 7155 killers (r141_k4.txt).
- Rank-4 fixed-form SAT (r142.py, shuffle seed 1, state r142_state.json): 240 of 7155 killers, 6720 UNSAT, 0 unknown, 0 SAT. About 30 s per 240 killers, so about 15 minutes of compute left; two workers next round.
Not yet done: second derivation of the 7155 list (kgen at n = 11 as cross-check), positive control at n = 11.

## 6ep (round 143) house graph certificate continued
r143.py (two workers, states r143_state_0/1.json): 99 of 179 batches of 40 killers done. 110,880 instances UNSAT (6720 from r142 + 51520 + 52640), 0 unknown, 0 SAT. 80 batches left, one more round.

## 6eq (round 144) house graph: first pass complete, control passes
- Rank-4 SAT on all 7155 four-dim killers x 28 classes = 200,340 instances: all UNSAT, no unknowns (6720 + 97300 + 96320). With the 3192 rank-3 instances UNSAT and no killer of dim <= 2: a T_house is not a sum of 2 quadric pairs, so s(R_house) >= 3; three stars give s <= 3. Hence s(R_house) = 3 = stc > nu = 2, pending the second derivation of the killer list.
- Positive control for the rank-4 stage at this size: two disjoint triangles 2K3 (n = 12, s = 2): on 40 product killers (2-dim killer of each triangle), 23 of 1120 instances SAT. r144.py.
Remaining: second derivation of the 7155 killers; then Theorem D.

## 6er (round 145) Theorem D written
Killer list of the house tensor re-derived: sat/kgen 11 4 gives the same 7155 subspaces (symmetric difference 0); all 7174 listed subspaces pass the product criterion. Theorem D (s(R_house) = 3) and Conjecture STC are in THEOREMS.md.

## 6es (round 146) Level-3 theorem for STC; Theorem D was redundant; triangle formula still missing
1. Monotonicity: deleting an edge e is the substitution x_e = 0, so s(R_{G-e}) <= s(R_G); same for deleting vertices. Hence s(R_G) >= s(R_H) for every subgraph H.
   Consequence I overlooked: the house contains C5, so s(house) >= 3 follows from Theorem A at once. Theorem D (rounds 141 to 145) was unnecessary as mathematics; it stands as an independent end-to-end check of the pipeline at n = 11.
2. Graph lemma (brute force, r146.py, r146b.py): among graphs on 5 vertices the unique edge-minimal graph with stc >= 3 is C5 (33 isomorphism types, 8 with stc = 3). Exhaustive check on 5 and 6 labelled vertices: every graph with nu <= 2 and stc >= 3 contains a C5 (218 and 1308 = 6 x 218 graphs, 0 exceptions). Structural reason (Tutte-Berge): a graph with nu = 2 either has stc <= 2 or its non-isolated part lives on 5 vertices. (The Tutte-Berge case analysis is sketched, not written out; the brute force covers up to 6 vertices.)
3. THEOREM E (conditional on two inputs): for every graph G, min(s(R_G), 3) = min(stc(G), 3). In words: s <= 1 iff G is a star or a triangle; s <= 2 iff the edges split into two stars/triangles; otherwise s >= 3. In particular s = stc whenever stc <= 3 (K5, Petersen-free statements etc.).
   Proof: nu >= 3 gives s >= 3 (Theorem M). nu <= 2 and stc >= 3 gives a C5 subgraph, so s >= s(C5) = 3 (Theorem A, monotonicity). nu = 2 gives s >= 2. nu = 1 means star or triangle. Upper bounds from stc.
   Inputs: Theorem A (computer-assisted), Theorem M [given], and s(triangle) = 1.
4. OPEN ITEM, priority: the explicit triangle decomposition. Brute force over the kernel of (A,B) -> lB + mA found NO solution of AB = 0 on the killers <u1,u2> and <u1+u2,u1+u3> (all three bases of the latter). Round 140's SAT reported strength 1 on some 2-dim killer of T_K3; that claim is unverified until a decomposition is printed and multiplied out. If it is wrong, the triangle costs 2, stc must be replaced by vc, and Conjecture STC becomes 's = vc for all graphs', contradicted by nothing so far except that K3 would then have s = 2 = vc. Everything about lower bounds is unaffected.

## 6et (round 147) triangle settled: s(R_K3) = 1 with an explicit formula; Theorem E written
a T_K3 = (a u1 + u2 u3)(a x2 + x1 u2 + x3 u3), checked by hand and by machine. r147.py (pure Python, no SAT): 28 of 35 two-dim killers carry a decomposition (768 parameter solutions each), 7 carry none. Round 140's SAT answer was right; round 146 happened to try two of the 7 barren killers.
Theorem E (s and stc agree up to 3 for all graphs) is in THEOREMS.md; remaining gap: the Tutte-Berge case analysis in the graph lemma is only sketched (exhaustive up to 6 vertices).

## 6eu (round 148) level 4 set up
Lemma G3 written out with the Tutte-Berge case analysis (THEOREMS.md). Level 4: sat/lvl4.c enumerates all labelled graphs on 7 vertices; the minimal graphs with stc >= 4 are C5 + K2, C7, the triangular prism and the 5-wheel W5 (n = 13, 14, 15, 16 variables). None of the three new ones follows from Theorems A, B, E, M and monotonicity (none contains C5 + K2; all have nu = 3).
Feasibility: s >= 4 needs killers up to dim 6 (Lsp of a 3-pair decomposition); brute force is out of reach at n >= 14 ([14,5]_2 is about 1e13). Theorem B needed hand lemmas B1 to B6. Each new case is a 10+ round project unless a structural lemma does them together.
Structural candidates: (i) W5 = C5 plus a dominating vertex: 'cone lemma' s(R_{G + apex}) = s(R_G) + 1? (ii) prism and C7 need a different idea. (iii) A general 'private variable' lemma: every x_e occurs in one monomial only; killers and decompositions of T = sum x_e q_e might be forced into a normal form (generalising B1).

## 6ev (round 149) symmetries of T_G and the normal-form hypothesis N'
Explicit symmetries of T_G (substitutions fixing T_G), all verified by substitution (r149.py):
 (a) x-shifts: x_e -> x_e + u_v for v in e (2 per edge);
 (b) domination shears: if w is a neighbour of v and N(v) minus w is contained in N(w): u_v -> u_v + u_w together with x_{wy} -> x_{wy} + x_{vy} for every other neighbour y of v;
 (b') the same for non-adjacent v, w with N(v) contained in N(w) (twin shear; seen by hand for C4, not yet in the script);
 (c) graph automorphisms.
K3: the group generated by (a), (b), (c) has exactly two orbits on the 35 two-dim killers of T_K3: one of size 28 = the orbit of the three coordinate killers <x_e, u_opposite vertex>, and one of size 7. The 28 are exactly the killers that carry a strength-1 decomposition (round 147) and the 7 are exactly the barren ones. So for the triangle every minimal decomposition lives on a symmetry image of a monomial killer.
Hypothesis N': for every graph G, every decomposition of a T_G with s(R_G) pairs is equivalent, under Stab(T_G) and the Sp action on the tuple, to a monomial one (forms are variables: stars u_v and triangle blocks (u_v, x_opposite edge)). N' implies Conjecture STC. Proving N' is the real problem; the killer lemmas B1 to B6 for C5 + K2 are special cases of this kind of normal form.
Cone lemma: false as stated (cone over K2 is K3, cost 1 not 2); not pursued.
C4, C5, P4: generator lists verified; orbit comparison with the killer lists not done yet.

## 6ew (round 150) killer-level normal form on nine graphs
r150.py: generators = x-shifts, domination/twin shears (adjacent or not), automorphisms; each verified to fix T_G by substitution. Killers of dimension d from sat/kind3; orbits by BFS.
 K3 (d 2): 35 killers, orbits 28 + 7.  2K2 (d 2): 49, orbits 24 + 16 + 9.  P4 (d 2): 13, orbits 8 + 4 + 1.  C4 (d 2): 2, one orbit.  paw (d 2): 7, orbits 4 + 3.  diamond (d 2): 1.
 K3 + K2 (d 3): 245 killers, orbits 112 + 84 + 28 + 21.  K4 (d 3): 155, orbits 140 + 15.  C5 (d 3): 30, orbits 20 + 5 + 5.
Every orbit contains a killer spanned by variables, with ONE exception: C5, orbit of size 5, representative <u1, u3, u0 + u4>. This is not a new phenomenon: a monomial x_e u_v u_w is killed by x_e, u_v, u_w and also by u_v + u_w (x_e u_v u_w = (u_v + u_w) x_e u_v), an 'edge contraction'. So the right notion of monomial killer is: spanned by forms each of which is a variable or u_v + u_w for an edge vw.
Result: on all nine graphs every killer of dimension vc(G) is a Stab(T_G)-image of a monomial killer in that sense. Killers are not monomial-wise in general (K3: <x01 + x12 + x02, u0 + u1 + u2> kills by cancellation), the symmetry group is what makes them so.
Not tested: killers of dimension between vc and 2s (needed for strength, e.g. the 7291 four-dim killers of C5), and whether decompositions (not just killers) are monomial up to symmetry beyond K3.

## 6ex (round 151) a new symmetry family (path shears); 4-dim killers of C5 need a better test
r151.py. Lie stabiliser of T_C5 has dim 20; x-shift derivations (10) and diagonal gradings (5) span 15. The 5 extra elements are, one per vertex w with neighbours v, y:  x_{vw} -> u_y together with x_{wy} -> u_v.
They integrate (N^2 = 0) to group elements, valid in ANY graph for any path v - w - y:
 (d) path shear: x_{vw} -> x_{vw} + u_y, x_{wy} -> x_{wy} + u_v   (check: x_{vw} u_v u_w picks up u_y u_v u_w, x_{wy} u_w u_y picks up u_v u_w u_y, the two cancel).
So the conjectural generating set of Stab(T_G) is: (a) x-shifts, (b) domination and twin shears, (c) automorphisms, (d) path shears. For C5 the Lie algebra is then fully accounted for (10 + 5 + 5 = 20).
4-dim killers of C5: 7291, in 123 orbits under (a) + (c) only. 21 orbits contain a monomial killer, 102 do not, but the test was too crude: a 4-dim killer that contains a 3-dim killer plus an arbitrary fourth form is trivially explained (all six printed representatives are of this kind). Correct test for next round: restrict to 4-dim killers containing NO 3-dim killer ('primitive' killers), add the path shears, then ask whether every primitive killer is a symmetry image of a monomial one.

## 6ey (round 152) primitive 4-dim killers of C5: 33 orbits; the right normal form is 'split', not 'monomial'
r152.py, group generated by x-shifts (10), path shears (5), dihedral automorphisms (10), all verified to fix T_C5.
Dim 3: 30 killers, orbits 20 + 5 + 5 (path shears do not merge the contraction orbit).
Dim 4: 7291 killers, 3551 primitive (no 3-dim sub-killer), in 33 orbits (sizes 1, 5, 5, 20 x 15, 40 x 5, 80 x 2, 160 x 4, 320 x 3, 1280). Only 9 orbits contain a monomial killer (forms x_e + a u_v + b u_w, u_v, u_v + u_w). 24 do not.
So the monomial version of N' is FALSE for non-minimal killers. Example: <u0, u4, u1 + u2 + u3, x12 + x23 + u2>: modulo u0, u4 only x12 u1u2 + x23 u2u3 survives; modulo u1 + u2 + u3 one has u2u3 = u1u2, so T = (x12 + x23) u1u2, killed by x12 + x23 (+ u2 by an x-shift). The mechanism: a linear relation among vertex variables makes two edge quadrics equal, and one x-form kills both.
New hypothesis S (split normal form): every killer of T_G is, up to Stab(T_G), of the form K_U + K_X with K_U inside span(u) and K_X inside span(x). For split killers there is an exact formula: T mod K_U = sum_e x_e (u_v u_w mod K_U), and the x-forms needed are exactly rank{u_v u_w mod K_U : e in E} many. So
   lambda_split(G, K_U) = dim K_U + dim span{ u_v ^ u_w in L2(U / K_U) : vw in E }.
All 33 printed representatives look split after x-shifts. If S holds, killers of graph tensors are classified by linear algebra on the vertex space alone (subspaces K_U of F2^V and the span of the edge 2-forms in the quotient), which is what a hand proof of Theorems A and B and of level 4 needs.

## 6ez (round 153) Splitting Lemma proved; slice rank of T_G is a linear-algebra minimum over the vertex space
See THEOREMS.md 'Splitting Lemma and Theorem S'. No symmetry is needed: for any killer K, (K ∩ U) + pi_X(K) is again a killer of the same dimension. Hence lambda(T_G) = min_K [dim K + rank{u_v ^ u_w mod K}]. Checked on 8292 killers (0 violations). lambda = vc on all 5-vertex graphs.
Next: prove Conjecture L (lambda = vc) by hand; then the same splitting idea for DECOMPOSITIONS (pairs), which is what strength needs: in a T = sum (a l_i + A_i)(a m_i + B_i) the forms l_i, m_i span a killer; can the forms be split (each l_i, m_i in X or in U) without increasing the number of pairs?

## 6fa (round 154) Conjecture L proved: lambda(T_G) = vc(G)
Three-line proof via Theorem S (THEOREMS.md, Theorem L): pick vertices B whose images form a basis of the quotient; edges inside B give independent bivectors; V minus B has size dim K. No brute force needed; random check passes.
Consequence: cubic slice rank in E is NP-hard on graph tensors. For strength this gives only s >= vc/2, which Theorem M already beats; the pair version of the Splitting Lemma is the open problem.

## 6fb (round 155) pair version of splitting: no proof yet; holds on the triangle
Theory attempt: scaling x -> s x turns a t-pair decomposition of a T into a family over F2[s] with a s T = sum P_i(s) Q_i(s); comparing coefficients of s gives a T = sum_i (P_i^(0) Q_i^(1) + P_i^(1) Q_i^(0)) and 0 = sum P_i^(0) Q_i^(0). That is a decomposition into graded pieces but with up to 2t products, so the plain grading argument doubles the count and does not prove P. A proof needs to use (S) = 0 in degree 0 to recombine; not found.
Data (r155.py, exhaustive on K3, t = 1): the 28 decomposable killers are exactly the 2-dim killers not contained in U; the 7 barren ones are exactly the seven 2-dim subspaces of U. For every decomposable killer K the split killer K' = (K ∩ U) + pi_X(K) is again decomposable (7 already split, 21 not split, 0 failures). So statement P holds for the triangle, and strength 1 for K3 requires an edge form in the killer.
Next data points: t = 2 on 2K2 (n = 6) and P4 (n = 7): compute the set of killers of dim 3 and 4 that carry a 2-pair decomposition (fixed-form SAT over all killers) and test whether K' is decomposable whenever K is.

## 6fc (round 156) novelty check for Theorem L
Known: Sawin-Tao antichain lemma (slice rank = slice cover number of the support); NP-hardness of 3-tensor slice rank (Blaser et al., SODA 2021) via that lemma; simple NP-hardness for symmetric slice rank noted by Brand-Kaski-Wang (ESA 2026). Theorem L is the analogue in our char-2 one-variable-set algebra: an easy analogue, no novelty claim. See NOVELTY.md part 4. Part (B) (pair splitting data on 2K2) not done this round.

## 6fd (round 157) SAT pipeline cross-checked on K3; t = 2 data not finished
r157.py. Cross-check: the fixed-form SAT with slots [l, m, -2, -2, -2, -2] over all 6 ordered bases reproduces the exhaustive Python result for the triangle exactly: 28 of 35 two-dim killers decomposable (7 split, 21 mixed), 0 failures of P. This validates the strength-1 slot convention used in round 140.
The 2K2 and P4 runs did not finish: with 168 ordered bases per 3-dim killer the instance count is too large. Fix for next round: use the SL2 symmetry of the pair (l1, m1): only the 2-dim subspace <l1, m1> matters, so 7 subspaces x 4 choices of l2 = 28 structures per 3-dim killer instead of 168.

## 6fe (round 158) t = 2 data on 2K2 and P4: P holds but the test is uninformative there
r158.py. Reduction to 28 structures per 3-dim killer (SL2 on the pair: (P,Q) -> (P+Q,Q) keeps PQ because Q^2 = 0) validated against the 168-list on 30 killers (30 of 30 agree).
2K2: dim 3: 707 killers, all 707 decomposable; dim 4: 651, all decomposable. P4: dim 3: 1011, all decomposable; dim 4: 6051, all decomposable. No unknowns, 0 failures of P.
Why this says little: for these graphs s = lambda = 2, every killer of dim >= 2 contains... carries slice-type decompositions, so there are no barren killers and P cannot fail. P has content only where barren killers exist, i.e. where s < lambda or where the killer has the minimal dimension 2s > ... : the triangle (7 barren of 35), and at t = 2: K3 + K2 (s = 2, lambda = 3) and K4 (s = 2, lambda = 3).
Next: K3 + K2 (n = 9, 245 killers of dim 3) and K4 (n = 10, 155 killers of dim 3) with the 28-structure list; record barren versus decomposable and test P; then dim 4 if feasible.

## 6ff (round 159) informative test of P at t = 2: no failures
r159.py. K3 + K2 (dim 3): 196 decomposable, 49 barren, 0 failures of P among 168 mixed decomposable killers. K4 (dim 3): 140 decomposable, 15 barren (the killers inside U), 0 failures among 105 mixed (2 SAT instances unknown). Barren killers of K3 + K2: the 21 inside U and 28 with a one-dimensional x-part (presumably the x-form of the disjoint edge, which cannot serve the triangle; to confirm). K3 + K2 has 17283 killers of dim 4 (not run). Conjecture P written into THEOREMS.md.

## 6fg (round 160) a concrete recipe for pair splitting at t = 1, verified on the triangle; proof gap isolated
Setting t = 1: a T = (a l + A)(a m + B), K = <l, m>, after an SL2 move l in U and m = mu + nu with mu in X nonzero, nu in U.
Step 1 (proved): let g be the automorphism of E fixing U and sending the x-coordinate mu to mu + nu (so g(m) = mu). T is linear in x, so g(T) = T + nu Q with Q = dT/d mu a quadric in U. Applying g: a (T + nu Q) = (a l + A')(a mu + B') with A' = g(A), B' = g(B): a decomposition with SPLIT forms of the perturbed tensor T + nu Q, where the perturbation has x-degree 0.
Step 2 (proved): take x-degree components. Degree 1 of (L): T = l B'_1 + mu A'_0. So (l, mu, A'_0, B'_1) satisfies (L) for T itself on the split killer K' = <l, mu>.
Step 3 (GAP): need (S): A'_0 B'_1 = 0. The degree-1 part of A'B' = 0 only gives A'_0 B'_1 = A'_1 B'_0. Known side relations: nu Q = l B'_0, A'_0 B'_0 = 0, l B'_2 = mu A'_1, mu A'_2 = 0, and l A'_0 B'_1 = A'_0 T.
Data (r160.py): on 5920 normalised solutions for the triangle (all 28 decomposable killers, both choices of m), (L) and (S) hold for (l, mu, A'_0, B'_1) in every case, including the 5080 with nu != 0. So the recipe produces the split decomposition every time on K3; the vanishing A'_1 B'_0 = 0 is not yet explained.
For t >= 2 the same g straightens all mixed forms at once (g(T) = T + C with C a cubic in U), but then the split killer K' need not have a symplectic basis of PURE forms, so the grading step needs an extra argument. Two sub-problems: (i) prove A'_1 B'_0 = 0 at t = 1 or find a counterexample on stars; (ii) the pure-basis issue at t = 2.

## 6fh (round 161) structure of one-pair decompositions with split forms; t = 1 gap not closed by a mechanism
Hand computation, setting a (T + C) = (a l + A)(a mu + B), l in U, mu in X, C of x-degree 0, x-coordinates with mu = x_1.
From (L2) mu A_1 = l B_2 and (L3) mu A_2 = 0 (comparing coefficients of x_1 x_i):
   A_1 = mu a_1 + l xi,   B_2 = mu xi,   A_2 = mu rho      (a_1 in U; xi, rho in X without x_1).
From (L1): with B_1 = sum x_i beta_i (beta_i in U): dT/dx_1 = Q_1 = A_0 + l beta_1 and dT/dx_j = Q_j = l beta_j for j >= 2. So
   T = mu Q_1 + l B*,   B* = sum_{j>=2} x_j beta_j :
modulo l the tensor has a single x-direction mu, and the canonical candidate for a split decomposition is (l, mu, A* = Q_1, B* ). The gauge A_0 -> A_0 + l beta_1, B_1 -> B_1 + mu beta_1 kills the x_1-coefficient of the product automatically; what remains is the condition Q_1 beta_j = 0 for j >= 2, i.e. Q_1 B* = 0 (up to the remaining gauge B* -> B* + l p, A* -> A* + mu r).
(S1) gives A_0 beta_1 = a_1 B_0 and A_0 beta_j = b_j C; (S2) gives b_j Q_1 + a_1 beta_j + rho_j B_0 = 0 and l (b_j beta_i + b_i beta_j) = 0. I could not derive Q_1 beta_j = 0 from these in general.
Triangle: l = u1, mu = x2 (edge 23): Q_1 = u2 u3, B* = x1 u2 + x3 u3, Q_1 B* = 0: this is exactly the formula of round 147.
Assessment: at t = 1 Conjecture P can be closed by classification (s = 1 means star or triangle), so the missing identity is not needed there; the mechanism matters for t >= 2, where a second obstacle appears: a split killer need not have a symplectic basis of pure forms. That obstacle should be tested directly on the K3 + K2 data before more algebra.

## 6fi (round 162) pure-forms version PP holds on K3 + K2 and K4 (dim 3)
r162.py. For each split 3-dim killer, SAT with all 28 structures versus only structures whose pair-span has a pure basis and whose third form is pure (pure = inside U or inside X; basis passed as U-part then X-part, assuming structure index bit j refers to the j-th basis vector, which is the convention of the F28 lists).
 K3 + K2: split killers 56: decomposable 28 (7 with U-dim 1, 21 with U-dim 2), all 28 have a pure decomposition; barren 28 (7 with U-dim 2 and x-dim 1; 21 inside U).
 K4: split killers 50: decomposable 35 (U-dim 2, x-dim 1), all 35 have a pure decomposition; barren 15 (inside U).
So on these graphs: decomposable killer -> split killer decomposable (P, round 159) -> pure decomposition exists (PP). Chain: every minimal decomposition can be replaced by one with pure forms.
Reduction of the conjecture: STC is equivalent to PP together with
   Lemma Q (to prove): a decomposition of a T_G with t pairs all of whose forms are pure has t >= stc(G).
Shape of pure decompositions by x-degree: T = sum over U-forms l of l * (x-linear quadric) + sum over X-forms mu of mu * (u-quadric); modulo the U-forms the X-forms must carry the surviving edge bivectors (Theorem S). A pair (U-form, X-form) is the triangle block. The difficulty in Lemma Q is that (S) is one equation for the SUM of the A_i B_i, so cross-cancellation between pairs is allowed; for a single pair A B = 0 with A = u_v u_w forces B into ideal(u_v, u_w), which is the triangle. Whether cross-cancellation can beat stc at t >= 3 is exactly the open question (first test cases: W5, prism, C7 with stc = 4).

## 6fj (round 163) cheap level-4 probe with coordinate forms: no counterexample so far
cdcl4 spec semantics (read from the source): slots (2i, 2i+1) form pair i; a slot holds a VARIABLE index (or -1 no form, -2 quadric zero); (L) sum_slots x_slot * Quad_slot = T; (S) sum_i Quad_{2i} Quad_{2i+1} = 0. Works for any n (tested to 16), no coordinatise needed when the forms are variables.
r163.py: search for 3-pair decompositions whose forms are variables (u_v or x_e): all sets of 6 variables covering every monomial, all 15 pairings into 3 pairs, tl 3.
 Controls: K3 + K2 (4 variables in 3 pairs): SAT at once; C5 (4 variables, 3 pairs): SAT at once; C5 + K2 (s = 4): 420 of 661 sets, 6300 instances, all UNSAT (as it must be).
 W5 (n = 16): 300 of 682 covering sets, 4500 instances, all UNSAT. 382 sets left.
Restricted search: forms are single variables only (no u_v + u_w, no general pure forms), so UNSAT proves nothing; a SAT would refute Conjecture STC. To do: finish W5, then prism (n = 15) and C7 (n = 14); then widen the form class (contractions u_v + u_w; general K_U from Theorem S).

## 6fk (round 164) level-4 probe continued (variable forms only)
r164.py (args: graph, seconds, start index, parity).
 W5: sets 300..681 of 682: worker 1 (odd batches) complete: 3000 UNSAT; worker 0 (even batches) reached index 620: 2385 UNSAT, 15 UNKNOWN (one covering set timed out at 3 s on all 15 pairings; not identified), even batches 32 and 34 (sets 640..659, 680..681) not run. Total W5 so far: 9885 UNSAT, 15 unknown, 0 SAT; 22 sets + the unknown set left.
 Prism (n = 15, 642 covering sets): worker 0 to index 500 (3900 UNSAT), worker 1 to index 560 (4200 UNSAT); 0 SAT; about 100 sets left.
 C7 not started.

## 6fl (round 165) variable-form probe nearly complete, no SAT
 W5: sets 640..681 done (330 UNSAT). All 682 covering sets now tried once: 10215 UNSAT, 15 UNKNOWN (one set at 3 s), 0 SAT.
 Prism: odd batches complete (600 more UNSAT); even batches from index 520 (62 sets) did not report (worker hit the outer timeout, probably slow instances): pending.
 C7 (n = 14, 679 covering sets): 620 sets tried, 9300 UNSAT, 0 SAT; 59 sets left.
Wider class (split killers with contractions via Theorem S, change of variables): not started.

## 6fm (round 166) variable-form probe: C7 complete; wider class built and validated on C5; W5 not yet run
- C7: all 679 covering sets done: 10185 instances UNSAT (9300 + 300 + 585), 0 SAT, 0 unknown. Correction to 6fl: the prism even batches 520..579 did report (585 UNSAT, 15 UNKNOWN); prism leftovers: even batches from 580 (about 40 sets) and one unknown set; W5: one unknown set.
- Wider class, r166.py: for every subspace K_U of F2^V compute the forced x-part K_X (span of the column forms of the edge-bivector matrix mod K_U, Theorem S), change variables so that the forms are variables, check T lies in their ideal, then try all pairings. Killers with both parts spanned by variables are skipped (done before).
  Control C5, 2 pairs (dim <= 4): 221 non-variable split killers, 663 instances, ALL UNSAT, as Theorem A requires.
  Control C5, 3 pairs (dim <= 6): first 106 killers all SAT (1001 SAT instances).
  So the transform and the search behave correctly on a case with known answers on both sides.
- W5: the subspace generator (combinations of vectors) is too slow for F2^6; the run was killed before producing output. Fix: enumerate subspaces by reduced echelon form.

## 6fn (round 167) wider probe on W5 started: 34 percent, no SAT
r167.py (RREF subspace enumerator: 374 and 2825 subspaces for 5 and 6 vertices; C5 2-pair control unchanged: 221 killers, 663 UNSAT).
W5: 2098 non-variable split killers of dim <= 6, by (dim K_U, r): (2,4): 30, (3,2): 125, (3,3): 1250, (4,0): 5, (4,1): 631, (5,0): 57. Cached in r167_W5_cands.json.
3-pair search, 15 pairings each, tl 3, two workers: indices 0..719 done (worker 0 through 712, worker 1 through 719): 10755 instances UNSAT, 0 unknown, 0 SAT. Resume: worker 0 from 714, worker 1 from 721.

## 6fo (round 168) wider W5 probe: 85 percent, no SAT
Indices up to 1783 of 2098 done (worker 0 through 1780, worker 1 through 1783): 15990 more UNSAT. Total 26745 UNSAT, 0 unknown, 0 SAT. Resume: worker 0 from 1782, worker 1 from 1785.

## 6fp (round 169) wider W5 probe essentially complete; prism candidates cached
W5 (2098 candidates): worker 1 complete through 2097; worker 0 through 2010 and then 2012.. (see r167_w0.log; if its last line is missing the tail 2012..2096 must be rerun). Totals so far: 26745 + 1689 + 2240 + 105 = 30779 UNSAT, 16 UNKNOWN (at 3 s; in the range 1782..2083), 0 SAT.
Prism: 2113 non-variable split killers of dim <= 6: (2,4): 45, (3,2): 150, (3,3): 1225, (4,0): 6, (4,1): 630, (5,0): 57; cached in r169_prism_cands.json; r169.py takes the graph name (args: name, 'cands' | worker, seconds, start).
What these probes do NOT cover: (a) split killers whose x-part is larger than the forced minimum; (b) the main gap: only the 15 pairings of ONE adapted basis are tried per killer, whereas a 6-dim space has 13888 symplectic classes of bases; pure-form arrangements from other bases of K_U and K_X (GL(K_U) x GL(K_X) changes of basis before pairing) are not tried, except what the SL2 freedom inside a pair gives for free; (c) non-split decompositions (Conjecture P would reduce them to split ones). Sampling plan for (b): random basis changes inside K_U and inside K_X, 20 per killer on a sample.

## 6fq (round 170) W5 wider probe final; random pure bases start
- W5 wider class final: 2098 killers x 15 pairings = 31470 instances... counted results: 31424 UNSAT, 16 UNKNOWN (3 s cap, not yet rerun), 0 SAT (the last worker finished after 6fp was written).
- Random pure bases (r170.py): bases of K_U and of K_X replaced by random invertible recombinations before pairing.
  Controls on C5: 2 pairs, three seeds: 221 killers each, 663 instances each, all UNSAT (1989 total), as Theorem A demands. 3 pairs: SAT persists on the first killers.
  W5, seed 1, every 4th candidate up to index about 1570 (about 393 killers): 5880 instances, all UNSAT, 0 SAT.
- Pending: the 16 + 15 unknown instances; prism in the wider class (2113 candidates cached); more seeds.

## 6fr (round 171) consolidation
STATUS.md section 10 (rounds 139 to 170) and HANDOFF.md (summary and six questions for ChatGPT) written. No new mathematics.

## 6fs (round 172) COUNTEREXAMPLE: s(R_prism) = 3, Conjecture STC is false
Prism wider-class probe (r169.py): candidates 0..1486, 22243 UNSAT, 32 SAT. One SAT instance (candidate 144, pairing (9,2),(10,0),(11,1)) re-solved with cdcl4 -q, model decoded, mapped back to original coordinates and multiplied out: a T_prism equals the sum of 3 pairs (r172.py; Theorem F in THEOREMS.md). So s(R_prism) = 3 = nu < stc = 4.

## 6ft (round 173) Theorem F re-verified independently; the mechanism is a fold onto a triangle
- r173v.py: fresh script, own parser and multiplication on sets of frozensets of variable names, identity typed from THEOREMS.md: a T_prism = sum of the 3 pairs: True; (L) True; (S) True. The three products A_i B_i have 1, 6 and 7 monomials and cancel only in the sum.
- Mechanism: K_U = <u1 + u2, u0 + u3, u1 + u5> identifies {1, 2, 5} and {0, 3}; the quotient has three vertex classes w0 = {0,3}, w1 = {1,2,5}, w4 = {4}; edges 12, 03, 25 die, the other six fold onto the triangle w0 w1 w4 with multiplicities (01, 02, 35 -> w0w1; 34 -> w0w4; 45, 14 -> w1w4). So T mod K_U is a triangle tensor in the edge sums y_a = x01 + x02 + x35, y_b = x34, y_c = x45 + x14. The three identification forms occupy the l-slots of three pairs and the three y's ride in the m-slots: cost max(3, 3) = 3 instead of 3 + 1.
- The symmetric fold K_U = <u0+u3, u1+u4, u2+u5> (contract the matching; quotient = doubled triangle, also d = 3, r = 3) is candidate 128 and is UNSAT on all 15 pairings of its adapted basis: so not every (d, r) = (3, 3) split killer works, or it needs another basis.
- General shape suggested: for a split killer with dim K_U = d and forced x-part of dim r, the trivial cost is d + r pairs... no: d slices plus the cost of the quotient tensor; with cross-cancellation the x-forms can share pairs with the U-forms, giving as little as max(d, r). When this is possible is the new question. For C5 no (2, 2) killer works (Theorem A); for the prism some (3, 3) killers do.
- Status of small graphs with nu < stc: C5: s = 3 > nu = 2. C5 + K2: 4 > 3. Prism: s = 3 = nu. W5 (nu 3): 3 or 4, all 1250 (3,3)-type and other candidates UNSAT in the adapted-basis class. C7 (nu 3): 3 or 4, wider class not run.
HANDOFF.md updated (question v and the STC line).

## 6fu (round 174) prism: which split killers work? No clean separating feature
r174.py: 1221 of the 1225 prism candidates of type (dim K_U, r) = (3, 3), 15 pairings each: 32 SAT killers, 1189 UNSAT.
Features (is K_U a vertex partition 'fold'; number of dead edges; dead edges a matching; multiplicities of live image pairs; zero vertices):
- Only 3 of the 32 SAT killers are folds (classes like {0,3}, {1,2,5}, {4}: 3 dead edges, multiplicities 1, 2, 3); the other 29 are NOT vertex partitions: K_U contains relations such as u_a + u_b + u_c, with 0, 1 or 2 dead edges.
- No SAT killer has a zero vertex (no u_v in K_U): 0 of 32, versus 591 of 1189 UNSAT ones. So working killers use identifications only, never a vertex variable.
- Folds of the same feature class split both ways: (fold, 3 dead, multiplicities 1,2,3): 3 SAT and 21 UNSAT. So the killer's coarse shape does not decide; the adapted basis and pairing matter.
Conclusion: decomposability depends on the choice of basis inside K_U and K_X, which the 15-pairing probe samples at one point only. The W5 result (all UNSAT on adapted bases, plus 393 killers on one random basis) is therefore weak. Calibration needed: on the prism, what fraction of (3,3) killers become SAT under random bases? If random bases find many more, W5 needs a much larger random-basis campaign restricted to killers without zero vertices.

## 6fv (round 175) calibration on the prism; W5 looks genuinely different
r175.py (random pure bases, type (3,3) killers, 15 pairings).
Prism calibration:
- Basis sensitivity: of the 32 killers that are SAT on the adapted basis, only 2 stay SAT on one random basis (6 percent).
- Random basis on every 3rd (3,3) killer: 307 killers, 5 SAT (1.6 percent), including killers that were UNSAT on the adapted basis (indices 264, 426, 513). Adapted basis rate was 32/1221 = 2.6 percent.
 So for the prism a single (killer, basis) trial succeeds about 2 percent of the time; decomposable killers are far more numerous than any one basis shows.
W5, type (3,3) (1250 killers): adapted basis 1250 trials, random seed 1 about 234, random seed 2: 334: about 1820 trials, 0 SAT. At the prism's rate one would expect about 36 hits; the chance of seeing none is below 1e-10 if W5 behaved like the prism. So W5 has no decomposition of the prism kind at a comparable density; s(R_W5) = 4 is now the likely value (my estimate 80 percent), not proved.
Open: C7 in the same class (29212 subspaces of F2^7: needs sampling), and what distinguishes the prism (two triangles joined by a matching; nu = 3 = |V|/2, perfect matching) from W5 (nu = 3 = |V|/2 as well).

## 6fw (round 176) C7 in the wider class (adapted bases): no SAT
r176.py / r176b.py. All subspaces K_U of F2^7 of dim 2, 3, 4 that contain no vertex variable, with forced x-part of dim r and d + r <= 6: 476 killers: (3,3): 56, (4,2): 420 (no (2,4) or smaller). 15 pairings each on the adapted basis: 7140 instances, all UNSAT, 0 unknown.
Not done: random bases on these 476 (the calibration says one basis sees only a few percent of decomposable killers; with 56 + 420 killers a prism-like rate of 2 percent would give about 10 expected hits on the adapted basis, and none was seen, so C7 also looks different from the prism, but this is thinner than the W5 evidence); killers containing vertex variables (excluded on the strength of the prism data only).
Current table (nu, s, stc): C5 (2, 3, 3); C5 + K2 (3, 4, 4); prism (3, 3, 4); W5 (3, probably 4, 4); C7 (3, probably 4, 4).

## 6fx (round 177) which 6-vertex graphs are undecided at level 4
r177.py (after fixing a bug: star covers must be OR-ed, not summed). Graphs on 6 vertices with stc >= 4 fall into 13 invariant classes: W5 itself; 7 classes containing both W5 and the prism; 5 classes containing the prism but no W5:
 the prism (9 edges, 3-regular, 2 triangles);
 prism + 1 edge (10 edges, degrees 3,3,3,3,4,4, 4 triangles): [(0,1),(0,3),(0,4),(0,5),(1,2),(1,4),(1,5),(2,3),(2,5),(3,4)];
 two 11-edge graphs (degrees 3,3,4,4,4,4, 6 triangles): [(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,5),(3,4)] and [(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)];
 the octahedron K_{2,2,2} (12 edges, 4-regular, 8 triangles).
By monotonicity s >= 3 for all; s = 3 for the prism; the other four have s in {3, 4}; everything containing W5 has s >= s(W5), probably 4.
Fractional vertex cover does not separate prism from W5 (both 3 = |V|/2). Sharp test for next round: the octahedron and the three intermediate graphs. If the octahedron has s = 3, then on 6 vertices 's <= 3 iff W5-free' becomes the natural conjecture (given W5 = 4), i.e. the level-4 obstruction list would be {C5 + K2, C7, W5} with the prism removed.

## 6fy (round 178) octahedron: no 3-pair decomposition found (78 percent of the class)
r178.py. Octahedron K_{2,2,2} (n = 18): split killers with dim K_U = 3, no vertex variable, d + r <= 6: 670 ((3,3): 667, (3,2): 3). Adapted basis, 15 pairings, tl 5: candidates 0..523 processed, 7815 instances, all UNSAT, no unknown. 147 candidates left; prism + edge and the 11-edge graphs not run.
At the prism's hit rate (2.6 percent of killers on the adapted basis) about 14 hits were expected; none seen. So the octahedron probably has s = 4, and then 'W5-free implies s <= 3' is false on 6 vertices: the prism would be an isolated cheap case rather than the start of a pattern. To settle the boundary: prism + 1 edge (the smallest proper supergraph).
Note: the octahedron has three split killers of type (3,2) (total dimension 5); they did not give decompositions either.

## 6fz (round 179) prism + edge has s = 3 (Theorem F'); sanity check passes
r178.py: sanity on the prism: hit at candidate 24 after 4 s, verified. Prism + 1 edge (H10): hits at candidates 33 and 34 after 8 s on both workers, both verified by independent multiplication: s(R_H10) = 3. So the prism is not edge-maximal, and the octahedron's negative result (523 of 670 candidates, adapted basis only) is not conclusive: hits can be rare. Remaining 6-vertex graphs with stc = 4 and no W5: the two 11-edge graphs and the octahedron.

## 6ga (round 180) h11a has s = 3 (Theorem F''); h11b no hit yet
r178.py: h11a (octahedron minus one edge): hits at candidates 96 and 139, both verified: s = 3. h11b: 351 of 670 candidates, 5250 instances, no hit. Containment chain: prism < H10 < h11a < octahedron, H10 < h11b, h11b not in the octahedron. HANDOFF.md question (v) updated.

## 6gb (round 181) octahedron and h11b: complete adapted-basis lists, no hit
r178.py with start index. Octahedron: all 670 candidates (dim K_U = 3, no vertex variable) x 15 pairings: 10005 instances UNSAT. h11b: all 670: 10020 instances UNSAT. No unknowns.
Hit positions on the graphs that do decompose (same script, same class): prism at candidate 24, H10 at 33 and 34, h11a at 96 and 139; overall adapted-basis rate on the prism about 5 percent of vertex-variable-free killers. With even a 1 percent rate one expects about 7 hits in 670; seeing none has probability about 0.1 percent. So octahedron and h11b are probably 4 (estimate 80 percent each), pending random bases.
Provisional boundary on 6 vertices (stc = 4, no W5): s = 3 for prism, H10, h11a; s probably 4 for h11b (= H10 + an edge) and the octahedron (= h11a + an edge).
Step (2) of the plan (fixing the vertex forms of the h11a solution inside the octahedron) not done.

## 6gc (round 182) the structure of the three identities, and a hand-derived necessary condition N
Reading of the h11a identity (checked by hand): K_U = <u0+u4, u1+u2+u3, u0+u2+u5>; quotient W = <w0, w2, w3> with images 0 -> w0, 1 -> w2+w3, 2 -> w2, 3 -> w3, 4 -> w0, 5 -> w0+w2. Edge bivectors: 02, 05, 25 -> w0w2; 03, 34 -> w0w3; 12, 13, 23 -> w2w3; 14 -> w0w2 + w0w3; 15 -> all three; 04 dead. The three column forms are exactly y1 = x03+x14+x15+x34 (w0w3), y2 = x12+x13+x15+x23 (w2w3), y3 = x02+x05+x14+x15+x25 (w0w2), and A_i is a lift of the i-th coordinate bivector. So modulo K_U the tensor is a triangle tensor sum_i y_i beta_i on the 3-dim quotient, and pair i couples the kernel form l_i with (y_i, beta_i).
Graded shape: pairs (a l_i + A_i)(a y_i + B_i), l_i in U spanning K_U (dim 3), y_i in X, A_i of x-degree 0 lifting beta_i, B_i of x-degree 1.
Condition N (necessary for a decomposition of this graded shape; derived by reducing (S) modulo K_U, which lands in L3(W) = F2): write u_v = alpha_v . l + gamma_v . w in a basis (l1,l2,l3,w1,w2,w3). There must be an invertible 3x3 matrix g (the matching of kernel forms with coordinate bivectors) and m in F2^3 (the freedom in the lifts) with
   alpha_v^T g gamma_w + alpha_w^T g gamma_v = m . (gamma_v x gamma_w)   for every edge vw,
and the cross products gamma_v x gamma_w must span F2^3. This is a linear system in (g, m): 12 unknowns, one equation per edge.
Exhaustive over all 3-dim K_U of F2^6 (r182.py), number of K_U satisfying N:
 prism 768 (505 without vertex variables); H10 377 (238); h11a 228 (137); octahedron 135 (73); C6 915;
 W5: 0;  h11b: 0;  K33: 0.
Consequences:
- W5 and h11b have NO 3-pair decomposition of the graded (U-form, X-form) shape. This is a proof (hand derivation + exhaustive linear algebra, no SAT) for that shape, and matches the SAT results. It does not exclude other shapes (pairs with two U-forms, non-graded quadrics, non-split).
- The octahedron satisfies N on 135 subspaces, yet SAT on adapted bases found nothing: either N is not sufficient, or the right matching g was never tried (the probe only tries permutation matchings of one basis). Next: for each K_U with N, build the instance with the matching g given by the solution and run SAT.
Caveat on N: it uses only the part of (S) modulo K_U and assumes the graded shape; the x-degree-1 part of (S) for a general decomposition has the extra term A^(1) B^(0).

## 6gd (round 183) Condition N used constructively
r183.py: with the matching prescribed by N's solutions, SAT finds decompositions on 174 of 321 prism N-subspaces and 48 of 228 for h11a, so N plus its matching is sufficient about half the time; on the octahedron all 135 N-subspaces fail (177 instances UNSAT, every invertible solution g, four transposition/inverse conventions). Propositions N1, N2 and Condition N are in THEOREMS.md. Octahedron: no decomposition of the (3,3) graded shape; likely s = 4.

## 6ge (round 184) case list for graded pure 3-pair decompositions (6 vertices)
Graded pure: every form in U or in X; the quadric multiplying a U-form has x-degree 1, the one multiplying an X-form has x-degree 0. Then (S) splits by x-degree into three independent conditions:
   degree 1: sum over UX pairs of A_i B_i = 0;   degree 2: sum over UU pairs = 0;   degree 0: sum over XX pairs = 0.
(A pair with a single form is a slice; its free quadric can be set to 0.) Caveat: for a pure but non-graded decomposition the graded parts satisfy (L) but (S) only up to cross terms A^(1) B^(0), so 'graded' is an extra hypothesis, as in Condition N.
Patterns for 3 pairs, with (d, r') = (number of U-forms, number of X-forms):
 P1  UX UX UX   (3,3): shape G33. Settled by Condition N: W5, h11b, K33 none (proof); octahedron none (177 SAT instances).
 P2  UX UX UU   (4,2): the two UX pairs need A1B1 = A2B2, the UU pair needs AB = 0 with x-linear quadrics.
 P3  UX UX XX   (2,4): needs a K_U of dim 2 with forced x-part <= 4; XX pair needs AB = 0 for u-quadrics.
 P4  UX UX + U  (3,2), UX UX + X (2,3), UX UX (2,2).
 P5  UX + two of {UU, XX, U, X}: the single UX pair must satisfy A B = 0 alone (a triangle block), e.g. UX UU UU (5,1), UX UU XX (3,3), UX UU U (4,1), UX U U (3,1), UX XX XX (1,5) ...
 P6  no UX pair: UU UU UU (6,0), UU UU XX (4,2), UU UU U (5,0), UU XX XX (2,4), U U U (3,0), ...
Constraints from Theorem L: d + r(K_U) >= vc = 4 with r' >= r(K_U); so (3,0), (2,2), (3,1)-type patterns with d + r' < 4 are impossible for graphs with vc = 4.
Coverage so far for W5: P1 proved empty. For P2 to P6 only the probes apply: variable forms (all 6-variable covering sets x 15 pairings) and the adapted-basis probe on all split killers with minimal x-part (2098 killers x 15 pairings), all UNSAT. Within a pattern the residual freedom is the choice of the lines/planes inside K_U and K_X (e.g. P2: a plane D in K_U for the UU pair, two vectors l1, l2 completing it, a basis of K_X: about 10^4 choices per K_U), which the probes sample at one point each.
Reduction mod K_U gives nothing for P2 (quotient of dim 2 has L3 = 0), so a different necessary condition is needed there: candidate: the UU pair alone must satisfy A B = 0 with A, B x-linear and l B + m A = the part of T supported on ... (a 'double star with cancellation': for a pair of vertex variables u_v, u_w this forces the two stars to be compatible; classify solutions of A B = 0 for x-linear quadrics: A = sum x_e a_e, B = sum x_e b_e, a_e, b_e in U: A B = sum_{e<f} x_e x_f (a_e b_f + a_f b_e) = 0 iff a_e b_f = a_f b_e for all e != f.)
Open list for 'W5 has no graded pure 3-pair decomposition': patterns P2 to P6 beyond the sampled bases.

## 6gf (round 185) Lemma UU
Hand proof in THEOREMS.md: a graded pair of two U-forms with A B = 0 is either a single slice (by a form in <l, m>) or of 'plane type' (all coefficient vectors in one 2-dim space P; contribution inside <l, m> ^ P). With vertex variables a UU pair gains nothing over stars. So in patterns P2, P5, P6 a UU pair of variable forms can be replaced by a slice or covers only edges among at most 4 vertex-type forms; the savings at level 4 come from UX pairs (shape G33) or from non-variable U-forms. Not done: the brute-force sanity check on 4 vertices; the application to W5's patterns P5, P6 as a complete argument (needs the plane type handled for general forms l, m, P).

## 6gg (round 186) Lemma UU machine-checked; level-4 table written
r186.py: no exception to Lemma UU in exhaustive (2 edges; 3 edges in the slice regime) and random tests. THEOREMS.md now has the level-4 status table. Step (3) (second-order condition N2: reduce (S) modulo K_U^2) not started; derivation plan: in coordinates (l, w) write A_k = beta_k + sum_j l_j a_kj + (terms in l^2), B_k = sum_e x_e (b_{k,e} + sum_j l_j b'_{k,e,j}), expand sum A_k B_k and collect the part linear in the l_j: this gives, for each edge e and each kernel direction j, an equation in L3-type coefficients mixing a_kj, b_{k,e}, b'_{k,e,j}; the b's are tied to T by (L) at first order in l.

## 6gh (round 187) convention check for Condition N: inconclusive this round
r187.py (full scan of all 168 matchings h in GL3 per subspace). Prism: first 28 N-subspaces and first 24 non-N subspaces in enumeration order: 8736 instances, no SAT at all. Octahedron: 6 + 6 subspaces, 2016 instances, no SAT. A quick rerun of r183 confirms that the first 17 N-subspaces of the prism have no decomposition under the prescribed matchings either (hits start later in the enumeration; overall 174 of 321). So the scan did not reach any subspace with a known hit and says nothing yet about whether hits can occur outside the prescribed set {g, g^T, g^-1, g^-T}.
Useful by-product: for 24 prism subspaces where N FAILS, none of the 168 matchings gives a decomposition (4032 instances), consistent with N being necessary even for non-graded quadrics with these forms.
To do: scan all 168 matchings on prism subspaces with known hits (collect them from r183) and on a sample of non-N subspaces of h11a; cross-check UNSAT instances with a second encoder.

## 6gi (round 188) convention check done: every working matching is g^{-1} with g solving N
r188.py, prism, two workers: 120 subspaces with known decompositions, full scan of 168 matchings each: 232 SAT, all equal to the inverse of a solution of Condition N, 0 outside. So the constructive rule is: forms L = g^{-1} . l paired with the column forms. Proposition N2 (octahedron) restated with this in THEOREMS.md. N holds on 479 prism subspaces processed, of which 120 decompose (25 percent in this enumeration range).

## 6gj (round 189) C7: shape G33 excluded on all vertex-variable-free (3,3) killers by a full matching scan
Instead of deriving the 4-dim analogue of Condition N, r189.py scans all 168 matchings directly (substituting L = h . l inside the transformed tensor): C7 has 56 split killers with dim K_U = 3, forced x-part of dim 3 and no vertex variable in K_U; 56 x 168 = 9408 instances, all UNSAT, none unknown. Since fixing the column-form basis and letting L range over all bases of K_U covers every invertible pairing, this excludes all decompositions sum_k (a L_k + A_k)(a y_k + B_k) on those 56 killers (computer-assisted). Not yet covered: (3,3) killers of C7 that contain a vertex variable. A positive control of the same script on the prism is in r189p.py (see the round report).

## 6gk (round 190) C7 and shape G33: killers containing a vertex variable
- r190.py: dim-3 subspaces K_U of F2^7 containing a unit vector, by forced x-rank r: r=1: 7, r=2: 105, r=3: 861, r=4: 1904, r=5: 1064.
- r190s.py / r190t.py: all 861 killers of type (3,3) x 168 matchings = 144,648 instances, ALL UNSAT (tl 3, no unknowns, no hits).
  With 6gj (56 killers, 9408 instances): 917 killers, 154,056 instances UNSAT.
- GAP FOUND (my own audit): shape G33 only needs span(y_k) to CONTAIN the forced x-part. Killers with K_U of dim 3 and forced
  x-rank r < 3 (112 of them, all with a vertex variable; none without, by r176) are not yet covered: the y_k can be completed
  by free x-forms (31 completions for r=2, 651 for r=1). Raw count 105*31*168 + 7*651*168 = 1.31M instances; dihedral
  symmetry (order 14) cuts this to about 95k. So Proposition N3 is NOT yet closed.
- AUDIT ITEM: check whether Condition N / Propositions N1, N2 (W5, h11b, K33, octahedron) treated the r < 3 completions.
  Condition N was derived for y_k arbitrary in X? Re-read the derivation before trusting N1 as stated.

## 6gl (round 191) C7: Proposition N3 closed; audit of N1/N2
- AUDIT RESULT: Condition N (THEOREMS.md) explicitly requires "the vectors gamma_v x gamma_w span F2^3", i.e. forced x-rank r = 3,
  and is for graded quadrics. So N1 (W5, h11b, K33) and N2 (octahedron) cover ONLY r = 3. The r < 3 completions are uncovered there.
- Gauge remark (why fixing the y-basis loses nothing): (P, Q) -> (M P, M^{-T} Q) preserves sum_k P_k Q_k, so any basis of
  Y = span(y_k) can be normalised; scanning the 168 matchings on the U side is complete for a given (K_U, Y).
- r191.py: C7, K_U of dim 3 with forced rank r < 3: 112 (r=2: 105, r=1: 7; all contain a vertex variable). Pairs (K_U, Y), Y a 3-dim
  x-space containing the forced part: 7812; modulo the dihedral group (order 14): 593 representatives (250 with r=2, 343 with r=1).
- r191s.py: 593 x 168 = 99,624 instances, ALL UNSAT, no unknowns.
- PROPOSITION N3 is now complete: 154,056 + 99,624 = 253,680 instances UNSAT.
- Size of the same gap on 6 vertices (no symmetry reduction): prism 168 K_U (r=2: 162, r=1: 6), 85,344 pairs (K_U, Y);
  W5 140 K_U (135, 5), 251,600 pairs. Times 168 matchings this is 14M and 42M instances: too many for brute force.
  Needs a lemma (if y_3 is free then A_3 lies in the ideal of K_U; expect the pair to degenerate) or automorphisms plus
  restriction of Y. No positive control exists yet for the completion code path (shared code with candidates(), assertion passes).
- octahedron (background count, round 191): 45 K_U with r = 2, none with r = 1; 46,035 pairs (K_U, Y) before symmetry (group order 48: about 1000 reps, 170k instances: feasible).

## 6gm (round 192) LEMMA Y: the free x-form in shape G33 is determined; prism has rank-2 decompositions
Setting: graded G33, K_U = <L_1,L_2,L_3>, W = U/K_U (dim 3 on 6 vertices), forced x-part F of rank r, T mod K_U = sum_k y_k Abar_k.
Derivation: (L) in degree (x, l, w) gives Bbar_j = sum_e x_e (coefficient of L_j in the l-w part of q_e) + sum_k y_k c_kj with free
c_kj in W (lifts A_k^(lw) = sum_j L_j c_kj). (S) modulo K_U lands in Lambda^3 W = F2 per x-coordinate:
   sum_e n_e x_e + sum_k m_k y_k = 0,   n_e = sum_k Abar_k ^ (coefficient of L_k in the l-w part of q_e),  m_k free scalars.
LEMMA Y (graded G33, hand proof): the linear form n = sum_e n_e x_e (a function of K_U and the matching) must lie in Y = span(y_k).
 r = 3: n in F: this is Condition N. Code check r192.py val: prism 768, W5 0, octahedron 135: identical to r182's counts.
 r = 2: Y = F + <n> is DETERMINED when n is outside F (one instance per (K_U, matching) instead of 31..127 completions).
 r = 1: Y = F + <n> + one free form.
Scan (free quadrics, Y as dictated by Lemma Y, tl 3), r = 2:
 prism: 162 K_U, 26928 (K_U, h) with n outside F, 288 with n in F. Scanned 19000: 1006 SAT, 17994 UNSAT.
   So the prism has G33 decompositions with forced rank 2 (first hit: K_U = <u0, u1, u3+u5>). NEW positive control for this path,
   and the completion case is NOT empty in general. Hits saved in r192_prism_hits.json (not yet decoded/verified independently).
 octahedron: 45 K_U, 7560 instances (n never in F): scanned 4500, all UNSAT. Resume at index 4500.
 W5: 135 K_U, 22440 instances with n outside F (240 with n in F): scanned 9500, all UNSAT. Resume at index 9500.
Caveat: Lemma Y is proved for graded quadrics only; the scans use free quadrics but only the Y that the graded lemma allows.
Resume: python3 r192.py <graph> r2 <budget> <start index>.

## 6gn (round 193) rank-2 scans finished for octahedron and W5; one prism rank-2 identity verified
- BUG CAUGHT: first parallel run shared the temp file sat/c_r192.q between the two processes (results unreliable, discarded).
  Fixed (tag includes graph name and pid) and rerun. Rounds 190, 191 used per-worker tags and are not affected; round 192 ran sequentially.
- octahedron, forced rank 2: all 7560 instances (45 K_U x 168 matchings, Y = F + <n>) UNSAT. No K_U of rank 1 exists, n never in F.
  So with N2 (rank 3): octahedron has no GRADED decomposition of shape G33 at all (free-quadric scans restricted to the Y allowed by Lemma Y).
- W5, forced rank 2, n outside F: all 22440 instances UNSAT. Still open for W5: 240 pairs (K_U, h) with n in F (Y free, 255 completions each)
  and rank 1 (5 K_U).
- r193.py: first prism rank-2 hit (K_U = <u0, u1, u3+u5>, h = 114, n = 22) solved again, model decoded, (L) and (S) multiplied out
  independently: both hold. In adapted coordinates (L_k basis of K_U, w_k complement, y_k basis of Y, z other x-coordinates):
   (a L0 + L0w0 + w0w1)(a y0 + z6L0 + z7L1 + z6w1 + (y1+y2+z4+z5)w2)
   (a L1 + L1w0 + L0w2 + w1w2)(a y1 + z7L0 + (y1+y2+z4+z5)w0 + z7w1 + z8w2)
   (a L2 + L1w0)(a y2 + z3L1 + z4w0 + z8w2)
  Graded, and A_3 = L1 w0 lies in the ideal of K_U exactly as Lemma Y's derivation predicts (Abar_3 = 0).
  Not yet mapped back to original graph variables.

## 6go (round 194) W5, forced rank 2, case n in F: closed by brute force
- No second necessary condition found in 10 minutes (the isometries of sum P_k Q_k that could remove y_3 mix U-forms into the y side).
- r192.py mode r2F: 240 pairs (K_U, h) with n in F, 255 completions Y = F + <z> each: 61,200 instances, ALL UNSAT, no unknowns
  (two workers, per-process temp tags, indices 0..239 all covered).
- W5 status for graded G33: rank 3 excluded (N1, proof), rank 2 excluded (22,440 + 61,200 instances). OPEN: rank 1.
- Rank 1 for W5: 5 subspaces K_U; they are <u_hub, u_i, u_j> with i, j non-adjacent rim vertices (three stars covering 9 of 10 edges,
  one rim edge left). Under Lemma Y: Y = F + <n> + one free form: up to 5 x 168 x 255 = 214,200 instances: not scanned (over budget).
  Idea for a proof instead: this is "three stars plus one leftover edge in 3 pairs"; compare with Lemma UU / Theorem E techniques.
- h11b, K33 rank < 3: not started.

## 6gp (round 195) W5 rank 1 closed: PROPOSITION N1'
- Orbit: the 5 rank-1 subspaces are <u_hub, u_i, u_j> for the 5 non-adjacent rim pairs; the rim rotations permute them transitively: one representative suffices.
- Representative K_U = <u0, u2, u5>, alive edge (3,4), F = <x_34>, Abar_1 = u3 u4, W = <u1, u3, u4>.
  Hand computation of Lemma Y's form: n = lam(u0) x_01 + lam(u2) x_12 + lam(u5) x_15, lam the functional on K_U dual to L_1
  (only edges at the third quotient vertex 1 contribute). n is never 0 and never in F. Code agrees: 7 values, 24 matchings each.
- Scan: 168 matchings x 255 completions Y = <x_34, n, z>: 42,840 instances, ALL UNSAT, no unknowns.
- PROPOSITION N1' (rank 3 by proof, ranks 2 and 1 computer-assisted): W5 has no graded decomposition of shape G33.
  Instance totals: rank 2: 83,640; rank 1: 42,840.

## 6gq (round 196) structure of the prism's rank-2 decompositions
- Hits file covers the first 19000 of 26928 instances (about 113 of 162 K_U). 101 distinct K_U carry hits (2 to 16 matchings each):
  the rank-2 mechanism is ABUNDANT on the prism, not exceptional. 15 types up to the prism group (order 12), e.g.
  <u0,u4,u2+u5>, <u0,u1,u3+u5>, <u0,u3,u2+u4>, <u0,u5,u1+u3>, <u0,u4,u1+u2>, <u0,u2+u4,u3+u5>, <u0+u1,u0+u3,u0+u5>, ...
- r196.py: a hit on K_U = <u0, u4, u2+u5> decoded, mapped back to ORIGINAL variables (inverting the u and x coordinate changes and
  the matching h) and verified by direct multiplication: (L) = T_prism and (S) = 0 both hold. THEOREM F-bis (explicit, verified):
   pair 1: (a(u2+u5) + u1u2) (a x12 + x03u1 + x14u1 + x25u2 + x03u3 + x02u4 + x02u5)
   pair 2: (a(u0+u2+u5) + u1u2+u1u4+u3u4+u1u5+u3u5) (a x35 + x03u1 + x34u3 + x35u3 + x03u3 + x02u4 + x45u4 + u3u4 + x02u5 + x45u5)
   pair 3: (a(u0+u2+u4+u5) + u1u2+u1u4+u1u5) (a(x01+x35+x03+x14) + x01u1 + x03u1 + x02u2 + x34u3 + x35u3 + x02u4 + x45u4 + u3u4 + x02u5 + x45u5)
  (saved in r196_prism_rank2.json; not graded: B_2, B_3 contain u3u4).
- Reading of the killer: stars at 0 and 4 (non-adjacent, one on each triangle) remove 6 edges; left is the path 1-2-5-3; the form
  u2+u5 contracts the rung 2-5 and the path becomes a star at the contracted vertex: T mod K_U = z (x12 u1 + x35 u3). The path alone
  needs 2 pairs (nu = 2), so the saving is a COUPLING between the path and the two stars, not a block on the path.
  Feature that may matter: both path ends 1 and 3 are adjacent to both star centres 0 and 4 (0-1-4-3 is a 4-cycle).
- Naive rule "two stars + an edge whose contraction leaves a star => s <= 3" is FALSE: C5 + K2 has that configuration
  (remove one K2 end and one cycle vertex, left P4) and s = 4 by Theorem B. So an adjacency condition between the path ends and the
  star centres is needed. No rule stated yet; no new graph tested this round.

## 6gr (round 197) planned ablation dropped (uninformative); full classification of prism rank-2 killers instead
- "Can this test fail?": deleting an edge e from the prism and asking whether K_U = <u0,u4,u2+u5> still decomposes cannot fail in a
  meaningful way: setting x_e = 0 in Theorem F-bis gives a decomposition of the subgraph with the same L_k. So the ablation was not run.
- Instead the prism rank-2 scan was completed: 26928 instances, 1314 SAT, 25614 UNSAT (hits in r192_prism_hits.json, merged).
- 138 of the 162 rank-2 subspaces K_U carry a decomposition; 18 orbits under the prism group, 15 with hits, 3 without:
   no hits: <u0,u1,u3> (12), <u0,u1,u3+u4> (6), <u0,u1,u3+u4+u5> (6): all contain two ADJACENT vertex variables of one triangle
   together with a form supported on their two rung partners (3, 4) or the whole other triangle.
   hits: e.g. <u0,u1,u3+u5> (4 matchings each), <u0,u4,u2+u5> (5), <u0,u3,u2+u4> (12), <u0,u2+u4,u3+u5> (16), <u0+u1,u2+u3,u2+u4> (16).
- Contrast: W5 0 of 135 rank-2 K_U, octahedron 0 of 45. So the discriminator is at graph level: on the prism the mechanism is
  generic (85 percent of rank-2 killers), elsewhere absent. No Conjecture R2 stated: I have no rule that I would bet on.
- 288 prism pairs (K_U, h) with n in F (Y free) remain unscanned (irrelevant for existence).

## 6gs (round 198) rank-2 mechanism versus s on the level-4 graphs
Predictions made before running: h11a has hits (70 percent), h11b none (75 percent). Both confirmed.
- h11a: K_U by forced rank {1: 2, 2: 84, 3: 1309}; 14064 instances (n outside F), 96 SAT on 24 of 84 K_U; 48 pairs with n in F not scanned.
- h11b: same rank profile {1: 2, 2: 84, 3: 1309}; 14112 instances, ALL UNSAT; n never in F. Rank 1 (2 K_U) not scanned.
 graph        s    rank-3 K_U satisfying N    rank-2 K_U with a decomposition
 prism        3    768 of 1227                138 of 162
 h11a         3    228 of 1309                24 of 84
 H10          3    377                        not scanned
 octahedron   4?   135 of 1350 (none works)   0 of 45
 W5           4?   0 of 1255                  0 of 135   (rank 1: 0 of 5)
 h11b         4?   0 of 1309                  0 of 84    (rank 1: open, 2 K_U)
Reading: on 5 graphs, 'some rank-2 killer decomposes' coincides with s = 3. h11a and h11b have identical rank profiles and differ
only in the outcome, so the profile (counts of killers by forced rank) is NOT the invariant.

## 6gt (round 199) containments; h11b rank 1 started
- Subgraph containments (brute force over injections): h11a contains prism, H10; h11b contains prism, H10, K33; octahedron contains
  h11a, prism, H10 but NOT h11b; W5 contains none of the others (only C5). No '4?' graph contains C5 + K2 (7 vertices), so
  monotonicity proves NO new s = 4. It gives only s >= 3 for h11b and octahedron (from the prism).
- h11a = octahedron minus an edge (complement K2 + K2... precisely P4 + K2); h11b = K6 minus two disjoint paths P3 (complement 2 P3).
  Same degree sequence [3,3,4,4,4,4]; h11b contains K33, h11a does not.
- h11b rank 1: the two K_U are <u0,u1,u2> and <u3,u4,u5> (three vertex variables each), swapped by an automorphism (group order 8):
  one suffices. Scan of <u0,u1,u2>: 168 matchings x 511 completions = 85,848 instances; matchings 0..49 done: 25,550 UNSAT, 0 hits.
  Resume: python3 r192.py h11b r1 520 50 2 w (w = 0, 1).

## 6gu (round 200) h11b rank 1 continued; milestone
- h11b rank 1, K_U = <u0,u1,u2>: matchings 0..101 done: 52,122 instances UNSAT, 0 hits. Resume: python3 r192.py h11b r1 530 102 2 w.
- Milestone summary written to STATUS.md section 11.

## 6gv (round 201) h11b rank 1 closed (PROPOSITION N1''); hand analysis of XX pairs
- h11b rank 1, K_U = <u0,u1,u2>: all 168 matchings x 511 completions = 85,848 instances UNSAT, 0 hits. The other K_U <u3,u4,u5> is its
  image under an automorphism. PROPOSITION N1'': h11b has no graded G33 decomposition (rank 3: Condition N, proof; rank 2: 14,112; rank 1: 85,848).
- XX pairs (hand analysis, graded): a pair (a y + A)(a y' + B) with y, y' in X has A, B of x-degree 0, i.e. A, B in Lambda^2 U.
  Grading of (S) by x-degree separates pair types: degree 0 collects only XX pairs, degree 1 only UX pairs, degree 2 only UU pairs.
  So with exactly one XX pair: A B = 0 in Lambda^4 U. Classification (hand): up to swapping A and B either
   (i) A = l m decomposable and B in the ideal (l, m): B = l c + m d; contribution y B + y' A = l (y c + y' m) + m (y d): lies in the
       ideal of the two U-forms l, m; for vertex variables: y = x_e, y' = x_f with e, f sharing a vertex: two adjacent edges, no better than a star;
   (ii) A of rank 4 on a 4-dim L4 and B in Lambda^2(L4) with A ^ B = 0 (if B involved a vector outside L4, c ^ A = 0 would force c = 0).
       Example A = u1u2 + u3u4, B = u1u3 + u2u4 (or B = A, since A ^ A = 0 in characteristic 2).
  In both cases the pair is 'two x-slices for the price of one' whose bivectors live on at most 4 dims of U (case ii) or in a
  2-generated ideal (case i). For a graph tensor each x_e carries ONE bivector u_v u_w, so in case (ii) with y = x_e the pair produces
  unwanted terms (x_e times a second bivector) that other pairs must cancel.
  NOT proved: that an XX pair can always be traded for a UX pair or two stars inside a 3-pair decomposition. With two or three XX pairs
  only the SUM of A_i B_i must vanish, which is weaker. Lemma UU's dichotomy transfers in the single-pair case only.

## 6gw (round 202) GRADING LEMMA and the pattern table for graded pure 3-pair decompositions
Setting: T of bidegree (1 in x, 2 in u); graded pure pairs. Types and degrees of their quadrics:
  UX: (a l + A)(a y + B), A in Lambda^2 U, B in X(x)U;   UU: A, B in X(x)U;   XX: A, B in Lambda^2 U;
  slices: (a l) B (U-slice), (a y) A (X-slice), no contribution to (S).
GRADING LEMMA (hand, immediate): A_i B_i has x-degree 0 for XX, 1 for UX, 2 for UU. So (S) splits into three independent equations,
 one per type. Consequence: a graded pure decomposition is a SUM OF INDEPENDENT GROUPS: T = T_UU + T_UX + T_XX + slices, each group a
 valid decomposition of its own contribution. A type that occurs once is a STANDALONE pair with A B = 0.
Standalone pairs (hand classification):
  U-slice: f ^ (sum_e x_e c_e).            X-slice: y A.
  UX: A ^ b_e = 0 for all e, so A = p q and all b_e in <p, q> (or A = 0, or B = 0): contribution l ^ (sum_e x_e b_e) + y p q
      (the triangle block and its generalisations; lies in the ideal (l, y)).
  UU: Lemma UU: slice type (worth ONE slice) or plane type (bivectors in <l, m> ^ P, P a plane).
  XX: Lemma XX: type (i) A = l m, B in (l, m); type (ii) both on one 4-dim L4.
Pattern table for 3 pairs (slices can replace any pair):
  pattern            group structure                         status for W5 / octahedron / h11b / C7
  UX UX UX           one coupled group (G33)                 EXCLUDED (graded; C7 also non-graded) rounds 189 to 201
  UU + UX UX         standalone UU + coupled pair of UX      OPEN: needs the 2-pair analogue of Condition N / Lemma Y ('G22')
  XX + UX UX         standalone XX + G22                     OPEN (same G22 analysis)
  slice + UX UX      slice + G22                             OPEN (same G22 analysis; contains 'star + two coupled blocks')
  UX + UU UU         standalone UX block + coupled UU pair   OPEN
  UX + XX XX         standalone UX block + coupled XX pair   OPEN
  UU UU UU, XX XX XX one coupled group                       OPEN
  UU + UX + XX, and all-standalone patterns                  OPEN in general; with variable forms these give stars, triangles, P3: cost stc = 4, excluded
Form counting gives NO restriction on 6 vertices: any K_U of dim 4 has a 2-dim quotient, so forced rank <= 1 and (4,1), (5,0) killers
 always exist. (No script needed.) So nothing was excluded by counting.
Honest outcome: no pattern excluded by hand this round (my 40 percent prediction failed). Gain: the problem is now a finite list in
 which every open pattern contains either G22 (two coupled UX pairs) or a coupled UU/XX group plus STANDALONE pieces of known type.
Key reduction for next rounds: 'standalone + G22' means T = C + T' with C in the ideal of at most 2 forms of known shape and T' a
 2-pair coupled UX decomposition with K_U' of dim 2: on 6 vertices the quotient W has dim 4, Abar_k in Lambda^2 W, and (S) mod K_U'
 lands in X (x) Lambda^3 W (dim 4 per x-coordinate): a much STRONGER necessary condition than Condition N (1 equation per edge).

## 6gx (round 203) SLICE LEMMA (no graded hypothesis); Lemma Y2 stated; killer count modulo a form
- SLICE LEMMA (hand proof). Let stc(G) = 4. Then no 3-pair decomposition of a T_G contains a pair with a single form equal to a
  vertex variable u_v or an edge variable x_e (a 'variable slice').
  Proof. Substituting u_v = 0 (resp. x_e = 0) is a ring homomorphism; it kills that pair's a-part... precisely the pair (a u_v + A) B
  becomes A' B', and a pair with no form can be dropped after absorbing (its contribution to (L) is zero, to (S) is A'B'; set A' = 0):
  CAVEAT: this absorption needs (S) to still hold, see below. With the usual normal form (a slice has A = 0) the pair vanishes and
  a T_{G-v} (resp. a T_{G-e}) has a 2-pair decomposition, so s <= 2, so by Theorem E stc(G-v) <= 2 (resp. stc(G-e) <= 2). But
  stc(G) <= stc(G-v) + 1 and stc(G) <= stc(G-e) + 1 (add a star), so stc(G) <= 3. Contradiction.
  CAVEAT to check next round: the statement 'a pair with a single form may be taken with A = 0' (NOTES 6ge) is used; re-verify its proof.
  Holds for W5, octahedron, h11b, C7, with NO graded or purity hypothesis on the other two pairs.
- Not covered: slices by a non-variable form f (sum of vertex variables) or y (sum of edge variables): T_G mod f is not a graph tensor.
  r203.py: lambda(T_G mod f) over all 63 forms f, by Theorem S: W5 {3: 61, 4: 2}; octahedron {3: 36, 4: 27}; h11b {3: 47, 4: 16};
  prism {3: 62, 4: 1}. Always <= 4, so killer counting does NOT exclude 'general slice + 2 pairs' (2 pairs allow killer dim 4).
- LEMMA Y2 (hand, graded; statement, same derivation as Lemma Y). T' = sum_e x_e q'_e has a decomposition by two coupled UX pairs
  with K = <L_1, L_2>, W = U/K, only if: (1) T' mod K = y_1 Abar_1 + y_2 Abar_2 (forced x-rank of K at most 2, Abar_k in Lambda^2 W);
  (2) for every x-coordinate z outside Y: Abar_1 ^ beta_{z,1} + Abar_2 ^ beta_{z,2} = 0 in Lambda^3 W, beta_{z,j} = coefficient of L_j
  in the l-w part of q'_z; (3) for z = y_k the same expression lies in Abar_1 ^ W + Abar_2 ^ W. On 6 vertices dim W = 4, so (2) is 4
  scalar equations per edge. NOT yet coded or tested (the planned controls were negative controls only and the Slice Lemma made
  the vertex-variable case rigorous without them).
- Pattern table update: every pattern containing a VARIABLE slice is excluded for stc = 4 graphs (pending the caveat).

## 6gy (round 204) Slice Lemma corrected; NEW GAP found and mostly closed: degenerate Y
- The normal-form claim 'a single-form pair can be taken with A = 0' is NOT justified: in (a l + A)(B) the product A B enters (S).
  After u_v = 0 the pair becomes a formless product A'B' and the identity is 2 pairs PLUS a free product, which Theorem E does not cover.
  SLICE LEMMA (corrected, hand proof): if stc(G) = 4, no 3-pair decomposition contains a TRUE slice (a u_v) B or (a x_e) A
  (single form a vertex or edge variable AND zero partner quadric). Then the substitution kills the pair and the earlier argument is valid.
- In graded terms a single-form pair (a l + A) B is a degenerate UX pair (y = 0, A in Lambda^2 U) or a degenerate UU pair (m = 0):
  it belongs to the UX or UU group of the Grading Lemma. CONSEQUENCE (gap in rounds 190 to 201): the G33 scans required
  span(y_k) of dim exactly 3. Decompositions with dependent y_k (gauge them to (y_1, y_2, 0) or (y_1, 0, 0)) were not covered when
  the forced rank is < 3. Lemma Y still applies: n must lie in Y.
- r192.py mode deg (Y of dim < 3, missing y replaced by slot -1 = no form, free quadric), Lemma-Y-guided:
   W5: rank 2 with n in F: 240; rank 1 with Y = <F, n>: 840: 1080 instances UNSAT.
   h11b: rank 1: 336 UNSAT (rank 2: n never in F, excluded by Lemma Y). octahedron: nothing to scan (n never in F, no rank 1).
   prism: 1296 UNSAT, h11a: 384 UNSAT (so the degenerate shape has NO positive control; slot -1 was exercised with SAT results in earlier rounds).
  So N1', N1'', N2' (graded) now include degenerate Y.
- C7 (claim N3 is for free quadrics, so no Lemma Y guidance): r204c.py, Y = F with single-form pairs: rank 2: 17,640; rank 1: 1,176:
  18,816 instances UNSAT. STILL OPEN for N3: rank 1 with dim Y = 2 (Y = F + <z>, third pair single-form): 7 K_U (one orbit under
  rotations) x 63 x 168 = 74,088, or 10,584 for one representative.

## 6gz (round 205) N3 complete; AUDIT TABLE for the G33 exclusions
- C7, rank 1, dim Y = 2: the 7 rank-1 K_U are <u_i, u_j, u_k> (three pairwise non-adjacent... covers leaving one edge), one orbit under
  rotations; representative <u0,u2,u4>, 63 classes z, 168 matchings, slots [L1,y1,L2,y2,L3,-1]: 10,584 instances UNSAT.
  Gauge: (P,Q) -> (M P, M^{-T} Q) brings any dependent triple (y_k) to (y_1,y_2,0) or (y_1,0,0); all 168 bases of K_U are scanned,
  so fixing the single-form pair(s) in the last slot(s) loses nothing.
AUDIT TABLE. Shape: three pairs (a L_k + A_k)(a y_k + B_k), L_k independent in U (dim K_U = 3), y_k in X possibly dependent or zero.
Cell (r, d): r = forced x-rank of K_U, d = dim span(y_k), r <= d <= 3. r = 0 impossible (vc = 4).
 C7 (free quadrics, exhaustive over Y):
  (3,3) 154,056   (2,3) and (1,3) 99,624 (orbit reps)   (2,2) 17,640   (1,1) 1,176   (1,2) 10,584 (one orbit rep)   ALL UNSAT. Complete.
 W5 (graded; Lemma Y: n in Y):
  (3,3) proof (Condition N)   (2,3) n outside F: 22,440; n in F: 61,200   (2,2) needs n in F: 240   (1,3) 42,840 (n never in F)
  (1,2) 840   (1,1) needs n in F: never.   Complete.
 h11b (graded): (3,3) proof   (2,3) 14,112 (n never in F)   (2,2) impossible by Lemma Y   (1,3) 85,848 (one of 2 K_U, automorphism)
  (1,2) 336   (1,1) impossible.   Complete.
 octahedron (graded): (3,3) 177 (N-subspaces, all solutions g)   (2,3) 7,560 (n never in F)   (2,2) impossible   rank 1 absent.   Complete.
NOT in this table (outside shape G33, recorded as open cells):
  (U-deg) dependent L_k (dim K_U <= 2, some pairs of the form (A_k)(a y_k + B_k), i.e. X-single-form pairs);
  (non-graded) for the 6-vertex graphs only the Y allowed by the graded Lemma Y was tried;
  (trust) own solver, no proof logs; degenerate-Y path has no positive control.

## 6ha (round 206) U-degenerate cell closed
Shape: three UX-type pairs with DEPENDENT L_k, gauged to (L_1, L_2, 0) or (L_1, 0, 0): then T lies in the ideal (K_U, Y), so the
forced x-rank r(K_U) <= dim Y <= 3. Counts of K_U by forced rank (linear algebra, Theorem S):
 graph   dim 0     dim 1 (min r)   dim 2: r distribution                      K_U with dim <= 2 and r <= 3
 C7      r = 7     5               {3: 14, 4: 98, 5: 525, 6: 987, 7: 1043}    14: <u_i, u_j>, i, j non-adjacent
 W5      r = 10    5               {3: 5, 4: 35, 5: 231, 6: 380}              5: <u_hub, u_i>
 octa    r = 12    8               {4: 3, 5: 99, 6: 549}                      0   EMPTY by linear algebra
 h11b    r = 11    7               {4: 23, 5: 150, 6: 478}                    0   EMPTY by linear algebra
r206.py, slots [L1, y1, L2, y2, -1, y3], Y = F (the 3 surviving edge variables), all 6 bases of K_U x all 168 bases of Y, free quadrics:
 W5: 5 x 1008 = 5040 UNSAT.   C7: 14 x 1008 = 14112 UNSAT.
So for C7, W5, octahedron, h11b: NO decomposition by three pairs each of the form (a L + A)(a y + B) with L in U or zero and y in X
or zero ('generalised G33', forms may be dependent or missing), within the hypotheses of the audit table (C7: free quadrics,
exhaustive; 6-vertex graphs: graded for dim K_U = 3, free quadrics and exhaustive for dim K_U <= 2).

## 6hb (round 207) pattern UU + UX + UX on C7: scanner, positive control, first coverage
- Arrangement count (hand): for fixed K_U (dim 4) and Y = F (dim 2) with the y-basis fixed by the GL2 gauge of the two UX pairs:
  ordered independent (L_1, L_2) in K_U (210) x complements M = <l, m> of <L_1, L_2> (16), basis of M irrelevant (SL2 gauge of a pair)
  = 3360 arrangements. Shears L_j -> L_j + l are NOT gauges that keep the forms pure (they move m by y_j).
- r207.py. POSITIVE CONTROL: G = K3 + K3 + P3 (two triangle blocks plus a UU pair on the path), K_U = <u0, u3, u6, u8>: exactly 1 of
  3360 arrangements SAT, 3359 UNSAT: the scanner finds the known decomposition and the arrangement list has no redundancy there.
- C7: K_U of dim 4 by forced rank: {2: 2947, 1: 287, 0: 14}; orbit representatives under the dihedral group: 267 (rank 2: 239, rank 1: 26, rank 0: 2).
- Scan (free quadrics, Y = F, rank 2): representatives 0..23 done: 24 x 3360 = 80,640 instances UNSAT, 0 hits.
  Remaining 215 representatives = 722,400 instances = about 9 rounds at the current speed: TOO SLOW. Rank 1 and 0 (Y larger than F) not started.
- Pruning idea (graded, hand): the UU pair is standalone (Grading Lemma) and lies in the ideal (l, m), so it does not touch the
  coefficients of L_j ^ w; hence Lemma Y's form n = sum_z (Abar_1 ^ beta_{z,1} + Abar_2 ^ beta_{z,2}) z, computed modulo K_U with only
  the two UX pairs, must lie in Y. Expected survival rate about 4/128 per arrangement: 803k -> about 25k instances.
  Resume point for the unguided scan: python3 r207.py scan w 480 24.

## 6hc (round 208) Lemma Y pruning for UU + UX + UX; C7 rank 2 closed (graded-guided)
- LEMMA Y for this pattern (hand, graded): the UU pair is standalone and lies in the ideal (l, m), so it contributes nothing to the
  L_j ^ w coefficients; (S) in x-degree 1 involves only the two UX pairs. Modulo K_U: for each x-coordinate z outside Y,
  Theta_z = Abar_1 ^ beta_{z,1} + Abar_2 ^ beta_{z,2} = 0 in Lambda^3 W, and for z = y_k, Theta_z lies in Abar_1 ^ W + Abar_2 ^ W.
- r208.py passes(): general implementation (any dim W). VALIDATION on the control K3 + K3 + P3: 16 of 3360 arrangements pass,
  and the unique SAT arrangement is among them.
- C7, K_U of dim 4 with forced rank 2, Y = F: 239 orbit representatives x 3360 = 803,040 arrangements; 49,568 pass (6.2 percent);
  all 49,568 instances UNSAT (free quadrics). Consistent with the 24 representatives scanned exhaustively in round 207 (80,640 UNSAT).
- So: C7 has no graded decomposition UU + UX + UX with four independent U-forms and Y = F of rank 2.
  OPEN for this pattern on C7: forced rank 1 (26 reps; Y = F + <n> determined by the lemma unless n in F), rank 0 (2 reps: the vertex
  covers; Y = any 2-dim space containing n), and degenerate versions (dependent forms, single-form pairs).

## 6hd (round 209) UU + UX + UX on C7, forced rank 1 (partly) and rank 0 (analysis only)
- Rank 1 (26 orbit representatives, 87,360 arrangements): Lemma Y gives n = sum_x (Abar_1 ^ beta_{x,1}) x modulo F.
  n outside F for 73,696 arrangements: Y = <f, n> forced: 73,696 instances, ALL UNSAT (free quadrics).
  n in F for 13,664 arrangements: Y = <f, z> with z free (63 classes): 860,832 instances: NOT scanned. Needs a second-order condition.
- Rank 0 (2 representatives: K_U spanned by a vertex cover of 4 vertex variables): Abar_1 = Abar_2 = 0, Lemma Y is empty, Y is any
  2-dim subspace of X: about 18M instances: not scanned.
  Second-order condition (hand sketch, graded, NOT yet verified by code): write A_k = sum_j N_j c_kj modulo K_U^2 (c_kj in W).
  (S) in x-degree 1 modulo the square of the ideal of K_U gives, for each j = 0..3:
      sum_{k=1,2} c_kj ^ Bbar_k = 0 in X (x) Lambda^2 W,   Bbar_k = beta_k + sum_i y_i c_ik   (k = 1, 2),
  where beta_{z,k} is the coefficient of N_k ^ w in q_z. For a vertex cover, beta_{e,k} = lam_k(v_e) u_{w_e} for the 6 cover/non-cover
  edges (lam_k the dual functionals of L_1, L_2). So with d_j(v) = sum_k lam_k(v) c_kj: d_j(v_e) ^ u_{w_e} must vanish for all
  x-coordinates outside Y (after the correction terms on Y). This should prune rank 0 and the 'n in F' cases; to be coded.
- Status of pattern UU + UX + UX on C7 (graded-guided): rank 2 closed; rank 1 closed except 13,664 arrangements with free Y; rank 0 open.

## 6he (round 210) STRATEGY REVIEW: routes to 's(C7) = 4' as a theorem
Route C (specialisation; an image with known s = 4 would prove it, since substitutions can only lower s): DEAD, by hand.
  C7 with u_0 = u_2: the edges 01, 12 become parallel (one edge after an x-change) and the rest is a 5-cycle through the merged vertex:
  C5 plus a pendant edge, stc = 3. C7 with u_0 = u_3: a triangle and a 4-cycle sharing a vertex, stc = 3 (star at the shared vertex,
  edge 12, star at 5). Every one-step identification has 6 vertices and at most 7 edges; the 6-vertex graphs with stc = 4 are the prism
  (9 edges) and W5 (10): impossible. For W5, octahedron, h11b the images have 5 vertices, where stc <= 3 always. Nothing to gain.
Route B (direct exhaustive proof as for Theorem B): NOT AVAILABLE. Theorem B's proof rests on the splitting T = T1 + xuv with x, u, v
  disjoint from T1 (type dichotomy B1, normalisations B2 to B5), which cut the killer enumeration to the 10-variable C5 part. C7 is
  connected with no private triple. A raw enumeration needs all killers of dim <= 6 in F2^14 (each 4-dim killer has about 10^5
  6-dim superspaces) times about 10^4 symplectic arrangement classes: more than 10^10 instances.
Route A (pattern by pattern, graded pure): G33 closed; UU + UX + UX: rank 2 closed, rank 1 has 860k instances left, rank 0 has 18M;
  five more patterns, each with a cell where the first-order lemma is empty. Realistic: 20+ rounds, P(complete) about 40 percent,
  and the result would still assume PURE forms (Conjecture PP), SPLIT killers (Conjecture P) and GRADED quadrics. P(unconditional
  theorem s(C7) = 4 within 30 rounds) under 5 percent.
What a level-4 theorem would buy for the main programme (STATUS sections 1 to 4: parity counting Z(Omega, Q), strength as a 4^s
  parameter, hardness of computing strength): little. The useful facts are already in hand: stc is NOT the strength (prism), the
  strength of graph tensors is not a simple cover parameter, and Lemma Y / Grading Lemma describe how cancellations couple pairs.
RECOMMENDATION: PARK the level-4 lower bounds here (status is fully recorded in the audit table 6gz, 6ha, 6hc, 6hd). Return to the
  main line. Candidate next questions, to be chosen next round after re-reading STATUS.md sections 5 to 10:
  (1) Does the prism phenomenon scale: a family G_k with stc(G_k) - s(G_k) growing (e.g. disjoint unions or products of prisms)? If
      s(k prisms) = 3k while stc = 4k, strength is at most 3/4 of stc on a family: a quantitative gap theorem, cheap to test for k = 2
      only via upper bounds (3k is immediate by additivity of upper bounds; the content is whether it can drop BELOW 3k: cancellation
      across components, cf. Theorem B's type dichotomy which says no for a K2 component).
  (2) The [given] NP-completeness of strength: does the reduction survive on graph tensors, where s can beat stc?
  (3) Blocked on the user: d(1), the 3-SAT reduction text, Paper II.

## 6hf (round 211) main line re-ranked (STATUS section 12); first step on ADDITIVITY
- What is known: nu and vc are additive, so additivity holds when s = nu or s = vc on both parts; Theorem B: C5 + K2 additive (4).
  Killers of T1 + T2 need not split by component (NOTES line 1474 ff.), so 'restrict the killer' proofs fail. In the literature
  slice rank is additive (Gowers), tensor rank is not (Shitov), partition rank is open: our s is partition-rank-like.
- Plan (hand sketch, to be proved next round). G = G1 + G2, U = U1 + U2, X = X1 + X2, T = T1 + T2. Refine the grading by component.
  Assume every form is pure (in U or X), every quadric graded, and every form COMPONENT-PURE (in U1, U2, X1 or X2).
  For a UX pair with L in U1 and y in X2 ('crossed'): (L) needs L B in X1 (x) Lambda^2 U1-type terms and y A in X2 (x) Lambda^2 U2,
  so A lives on component 2 and B on component 1. In (S), products A_k B_k of crossed pairs lie in
  Lambda^2 U2 (x) (X1 (x) U1), and multiplication of polynomials in disjoint variable sets is injective on the tensor product. So
  sum over crossed pairs of A_k (x) B_k = 0 as a TENSOR, and by the gauge (P, Q) -> (M P, M^{-T} Q) (which keeps purity) each crossed
  pair can be brought to A_k = 0 or B_k = 0, i.e. to a true slice living in ONE component. If this works for every crossed type
  (UX, UU, XX and their multi-degrees), a component-pure graded decomposition splits into decompositions of T1 and T2, giving
  additivity in that class: s_cp(G1 + G2) = s_cp(G1) + s_cp(G2).
- What it would NOT cover: forms mixing components (u_a + u_b' with a in G1, b' in G2): exactly where a non-additive trick must live.
  Test of that loophole later: 2 K3-type small cases, where s is known (K3 + K3: nu = 2 = s).

## 6hg (round 212) LEMMA ADD: additivity when every quadric is supported on one component (hand proof, all steps checked)
Definition check: E = F2[a, x, u] / (squares), so a^2 = 0; a C = sum (a f_k + A_k)(a g_k + B_k) is equivalent to
(L) C = sum f_k B_k + g_k A_k and (S) sum A_k B_k = 0, quadrics free of a.
Setting: variables split as V = V1 + V2 (disjoint), E' = E1 (x) E2 (multiplication is injective on the tensor product: squarefree
monomials factor uniquely), T = T1 + T2 with T_i in E_i. No assumption on the forms f_k, g_k (they may mix components or be zero).
HYPOTHESIS (H): each quadric A_k, B_k is a polynomial in the variables of ONE component (or zero).
LEMMA ADD. Under (H), t >= s(T1) + s(T2).
Proof. Call a pair with both quadrics nonzero 'same-component i' if both live on V_i, 'crossed' otherwise; orient crossed pairs
(swap P and Q) so that A_k is on V2 and B_k on V1. Grade E' by (degree in V1, degree in V2). In (S), same-component products have
bidegree (4,0) or (0,4) and crossed products (2,2), so (S) splits into three identities: (S1) over same-component-1 pairs,
(S2) over same-component-2 pairs, and sum over crossed pairs of A_k (x) B_k = 0 in E2 (x) E1.
Tensor fact: choose M in GL_r (r = number of crossed pairs) with (M A)_k independent for k <= rho and zero for k > rho; since
sum (M A)_k (x) (M^{-T} B)_k = sum A_k (x) B_k = 0, (M^{-T} B)_k = 0 for k <= rho. The gauge P -> M P, Q -> M^{-T} Q on the crossed
pairs keeps sum P_k Q_k and keeps (H). After it every crossed pair has A = 0 or B = 0, so it equals a g A (A on V2) or a f B (B on V1):
a true slice whose quadric lives on one component (using a^2 = 0). Pairs with a zero quadric from the start are of the same kind.
Now apply pi_1 (set the variables of V2 to zero; a ring homomorphism): a T1 = sum of pi_1 of the pairs. Same-component-1 pairs stay
pairs (a pi_1 f + A)(a pi_1 g + B) and satisfy (S1); slices with quadric on V1 stay slices a pi_1(f) B; same-component-2 pairs become
(a pi_1 f)(a pi_1 g) = 0; slices with quadric on V2 vanish. So T1 has a decomposition with t1 = #(same-1 pairs) + #(V1-slices) pairs,
and symmetrically T2 with t2 = #(same-2) + #(V2-slices). t1 + t2 <= t. QED.
Remarks. (1) The lower bound is by the UNRESTRICTED strengths s(T_i). (2) Works for any T1, T2 on disjoint variables, not only
graph tensors, and for any number of components by induction (hypothesis: each quadric on one component).
(3) What is NOT covered: quadrics with a mixed part (monomials v1 v2 with v_i in V_i) or of the form A' + A'' with parts on both
components. A non-additive example, if any, must use those. (4) Theorem B (C5 + K2) is consistent.
COROLLARY (conditional). In the class (H): s_H(2 C5) = 6, s_H(k prisms) = 3k (upper bound 3k by Theorem F), s_H(G1 + G2) = s(G1) + s(G2)
whenever optimal decompositions of the parts are used (they satisfy (H) trivially).

## 6hh (round 213) LEMMA ADD2: additivity whenever no quadric has a mixed monomial (hand proof)
Symplectic formulation of a decomposition. H = F2^{2t} with basis e_1..e_t (P-slots), e'_1..e'_t (Q-slots), b the symplectic form
pairing e_k with e'_k. Write phi = sum_s e_s (x) form_s in H (x) V and Psi = sum_s e_s (x) quadric_s in H (x) E^(2). Then
   (L): C = b~(phi, Psi)        (S): sum_{i<j} b(w_i, w_j) a_i a_j = 0  for Psi = sum_i w_i (x) a_i   (squares vanish in E),
so only b matters (gauge group Sp(2t, 2)), and s(C) = least t for which such (phi, Psi) exist.
Setting: T = T1 + T2 on disjoint variables, and every quadric is A' + A'' with A' on V1, A'' on V2 (NO mixed monomials v1 v2).
Split Psi = Psi1 + Psi2, phi = phi1 + phi2 by component; let W_i, F_i in H be the supports of Psi_i, phi_i.
By bidegree and injectivity of E1 (x) E2 -> E:
   (S) degree (2,2): b~(Psi1, Psi2) = 0, i.e. W1 is orthogonal to W2;      (L) degree (2,1): b~(phi2, Psi1) = 0, i.e. F2 orthogonal to W1;
   (L) degree (1,2): F1 orthogonal to W2;      (L) degree (3,0): T1 = b~(phi1, Psi1);  (0,3): T2 = b~(phi2, Psi2);
   (S) degrees (4,0), (0,4): (S) holds for Psi1 alone and for Psi2 alone.
Let r1 = dim(W1 cap W1^perp).
 Bound for T1: (W1, b|W1) embeds in a symplectic space H1 of dim W1 + r1 (add a dual of the radical). Psi1 lies in W1 (x) E1 and satisfies
   (S) there; the map w -> b(phi1, w) from W1 to V1 is represented by some phi* in H1 (x) V1 (nondegeneracy). So s(T1) <= (dim W1 + r1)/2.
 Bound for T2: phi2 and Psi2 are supported in W1^perp (by the two orthogonality relations). The radical of W1^perp is W1 cap W1^perp.
   In the symplectic quotient W1^perp / rad, of dimension 2t - dim W1 - r1, the images still satisfy (L) for T2 and (S). So
   s(T2) <= t - (dim W1 + r1)/2.
Adding: s(T1) + s(T2) <= t.  QED.
LEMMA ADD2. If a(T1 + T2) = sum of t pairs and no quadric contains a monomial v1 v2 with v_i in V_i, then t >= s(T1) + s(T2).
 (Forms arbitrary. Contains Lemma ADD.) By induction: any number of components, provided each quadric is a sum of
 component-supported parts.
Remaining loophole for non-additivity: mixed monomials in the quadrics (a part Psi12 in H (x) V1 (x) V2).

## 6hi (round 214) Lemma ADD2 re-verified; the mixed-monomial case: equations and a first test
- Re-verification (adversarial pass, all steps redone): (S) expands to sum_i q(w_i) a_i^2 + sum_{i<j} b(w_i, w_j) a_i a_j and a_i^2 = 0,
  so only b matters; (L) = sum b(h_j, w_i) v_j a_i; orthogonality relations follow from independence of products across disjoint
  variable sets; envelope step: the functionals w -> b(h_j, w) on W1 are represented in the nondegenerate envelope; quotient step:
  rad(W1^perp) = W1^perp cap W1, the quotient is symplectic of dimension 2t - dim W1 - r1 (even), and phi2, Psi2 are supported in W1^perp.
  No gap found. LEMMA ADD2 stands.
- General case, Psi = Psi1 + Psi2 + Psi12 (Psi12 in H (x) V1 (x) V2). Bidegree components:
   (L): (3,0) T1 = b~(phi1, Psi1);  (2,1) 0 = b~(phi2, Psi1) + b~(phi1, Psi12);  (1,2) 0 = b~(phi1, Psi2) + b~(phi2, Psi12);  (0,3) T2 = b~(phi2, Psi2).
   (S): (4,0) S(Psi1) = 0;  (3,1) b~(Psi1, Psi12) = 0;  (2,2) b~(Psi1, Psi2) + S(Psi12) = 0;  (1,3) b~(Psi2, Psi12) = 0;  (0,4) S(Psi2) = 0.
  Obstacle to repeating the proof: in (3,1) the products a_i (v' v'') live in E1^(3) (x) V2 and multiplication E1^(2) (x) V1 -> E1^(3)
  is not injective, so (3,1) does not give orthogonality of supports; and (2,2) lets S(Psi12) compensate a non-orthogonality of W1, W2.
  No proof and no counterexample mechanism found by hand this round.
- Test that could fail (r163 search, free quadrics, so mixed monomials allowed): C5 + K3 (n = 16, s(C5) + s(K3) = 4, nu = 3):
  all 560 six-variable covering sets x 15 pairings = 8400 instances with 3 pairs: ALL UNSAT. No non-additive decomposition with
  variable forms. (Not a proof: non-variable forms untested.)

## 6hj (round 215) mixed monomials: a concrete candidate MECHANISM for non-additivity, and why its simplest forms do not gain
4-graded setting (X1, U1, X2, U2), T_i in X_i (x) Lambda^2 U_i, quadrics multi-homogeneous. Mixed quadrics never contribute to (L) in
the degrees of T. But (S) in degree (1,1,1,1) contains BOTH crossed pure products (X1 U1)(X2 U2) and mixed products
(X1 U2)(U1 X2), (X1 X2)(U1 U2). This is the exact place where Lemma ADD2's orthogonality fails.
MECHANISM ('double duty'). Take r crossed pairs (a f_k + P_k)(a g_k + Q_k), f_k in U1, Q_k in X1 (x) U1, g_k in U2, P_k in X2 (x) U2.
 Each serves BOTH components: (L) gets f_k Q_k (for T1) and g_k P_k (for T2). Their (S) defect is Omega = sum_k Q_k (x) P_k, a
 4-tensor in X1 (x) U1 (x) X2 (x) U2 of flattening rank r in (X1 U1 | X2 U2). Cancel it with FORMLESS mixed pairs (M_j)(M_j'):
 Omega = sum_{j<=r'} M_j M_j' with M_j in X1 (x) U2, M_j' in U1 (x) X2 (or N_j in X1 (x) X2, N_j' in U1 (x) U2).
 Result: a (T1 + T2) with r + r' pairs, T1 = sum_k f_k Q_k, T2 = sum_k g_k P_k. Verified by hand: (L) and (S) hold (characteristic 2).
 This is a valid family of decompositions outside the hypothesis of Lemma ADD2.
 GAIN iff s(T1) + s(T2) > r + r'. Since s(T_i) <= r, a gain needs r' < r: the 4-tensor Omega must have smaller rank in the mixed
 flattening than in the component flattening, while T1 and T2 stay hard.
NO GAIN when r' = 1 (hand proof): Omega = M (x) M' with rank M = rho, rank M' = rho'; then r = rho rho', Q_ij = x_i u_j,
 T1 = sum_{ij} f_ij x_i u_j has s(T1) <= min(rho, rho') (slices by the rho x-forms or the rho' u-forms), same for T2, and
 2 min(rho, rho') <= rho rho' + 1. Same computation for the (X1 X2 | U1 U2) flattening.
 Also no gain for r' = 2 on 2-dim supports (the rank of K1 + K2 for Kronecker-type 4 x 4 matrices over F2 is 0, 2 or 4, never 3).
General bound in the mechanism: T1 = sum_j Theta(x^T M_j, M_j'^T u) with Theta a matrix of U1-forms, so
 s(T1) <= r' min(dim U2-support, dim X2-support): the mixed rank r' also bounds the strengths. Whether this always closes the gap
 (i.e. s(T1) + s(T2) <= r + r' for every Omega) is OPEN: it is a clean question about 4-tensors and their three flattening ranks.
Not covered: decompositions that mix this mechanism with same-component pairs, or non-graded quadrics.

## 6hk (round 216) double-duty mechanism on 2 C5: mixed ranks are far too large; no general proof
- No general proof of 'no gain' found. The symplectic support bound cannot give it: in the mechanism W1 (the Q-slots) and W2 (the
  P-slots) are dual isotropic spaces of dim r, so dim W1 + r1 + dim W2 + r2 = 4r > 2(r + r') exactly when r > r'. A proof must use the
  tensors themselves.
- Observation: a formless product of mixed quadrics of one type is a rank-one term of the corresponding flattening, so for a single
  mixed type r' is an ordinary MATRIX RANK of a 25 x 25 flattening of Omega (computable).
- r216.py: T1 = T2 = T_C5, all 10 star decompositions (5 covers x 2 edge assignments) on component 1, 2 representatives on component 2,
  all 168 dual pairings c in GL3: Omega_c = sum c_kl Q_k (x) P_l. Ranks (X1U2|U1X2, X1X2|U1U2) range over (8,6) .. (13,9):
  minimum 8 for the first mixed type and 6 for the second. A gain on 2 C5 (5 pairs) needs r' <= 2. So the mechanism built on
  star decompositions does not come close (single mixed type; a mixture of the two types with r' <= 2 is not excluded by this
  computation but would need Omega = M (x) M' + N (x) N').
- 'Mechanism plus ordinary pairs' gains only if the mechanism part gains, so the case r' = 1 (no gain, proved) kills the simplest
  hybrid: 2 crossed pairs + 1 mixed pair + 2 stars = 5 pairs for 2 C5 would need a {2,1}-product Omega, which forces the two
  crossed pieces to share a u-factor and an x-factor (they cover at most what one star covers).
- Status of ADDITIVITY: proved without mixed monomials (ADD2); with mixed monomials the only mechanism found so far does not gain
  in any case examined. 2 C5 in {5, 6} remains open.

## 6hl (round 217) direct test on 2 C5 with 5 pairs: solver generalised; partial result
- sat/cdclN.c = cdcl4 with the number of slots as a compile-time parameter NS (binaries cdcl6, cdcl8, cdcl10). Validation (r217.py,
  forms = vertex variables of a cover, all matchings, free quadrics, 20 s): C5 with 3 pairs: 4 SAT; C5 + K2 with 3 pairs: 8 UNSAT,
  1 unknown; with 4 pairs: 8 SAT, 2 unknown; with 5 pairs (cdcl10): 9 SAT of the first 10. The generalised solver behaves correctly.
- 2 C5 (n = 20), covers {0,2,3} and {0',2',3'}, 5 pairs, all 75 placements of the six cover variables (matchings with at least one
  two-form pair, padded with formless pairs), free quadrics (mixed monomials allowed), 11 s each (r217b.py):
   0 SAT; 15 UNSAT (exactly the 15 placements with ONE two-form pair and four single-form pairs); 60 UNKNOWN (two or three two-form
   pairs, i.e. with one or two formless pairs: the double-duty shapes): timeouts.
- So: 'one shared pair' is excluded for these covers; the shapes with formless pairs are undecided at this time limit.

## 6hm (round 218) 2 C5, 5 pairs, cover-variable forms: all shapes with ONE formless pair excluded so far; two formless pairs open
- Symmetry group of the two covers: order 8; the 60 undecided placements fall into 16 representatives, by type (same-component
  two-form pairs, crossed two-form pairs): (2,0) x3, (1,1) x4, (0,2) x4, (2,1) x3, (0,3) x2.
- Hand pruning attempt: none. Formless pairs are legitimate pairs of the definition, so killing component 2 leaves component 1 with
  up to 5 pairs and Theorem A (s(C5) = 3) gives no contradiction.
- Runs at 120 s (free quadrics): UNSAT for 9 of the 11 representatives with two two-form pairs and one formless pair:
  all four (0,2), all four (1,1), one (2,0). Not yet run: two (2,0) representatives.
  UNKNOWN at 120 s: all five representatives with THREE two-form pairs and TWO formless pairs ((0,3) x2, (2,1) x3) (four tried, one not run).
- So far: 0 SAT. The undecided core is exactly 'three pairs each carrying two cover variables + two formless products'.
- Plan: encode the 4-GRADED version of these 5 shapes directly as CNF (quadric monomials restricted by multidegree: far fewer
  variables), which should decide them quickly; the free-quadric version stays open.

## 6hn (round 219) 2 C5 with 5 pairs: the 4-graded class is closed for cover-variable forms
- r219.py: direct CNF encoder for graded instances (per-slot monomial classes by labels X1, U1, X2, U2), solved in the CNF mode of cdcl4.
  Validation: toy K2 + K2 in 2 pairs by double duty (crossed pair + one formless mixed pair): SAT; same without the mixed pair: UNSAT.
- The 5 undecided shapes of 6hm (three two-form pairs + two formless pairs), each formless pair of one of 7 types
  ((X1U1, X2U2), (X1U2, U1X2), (X1X2, U1U2), (X1U1, X1U1), (X1X1, U1U1) and the two component-2 analogues), all 28 unordered choices:
  140 instances, ALL UNSAT (each in under 0.1 s).
- r219b.py, full graded scan: forms = the six cover variables ({0,2,3} and {0',2',3'}), every placement into pairs, formed slots with
  quadric class X_c U_c, the free quadric of a single-form pair in {zero, U_c U_c, X_c U_c}, formless pairs of the 7 types:
   6 pairs (sanity): 4105 SAT, 17729 UNSAT (the encoder is not vacuous).
   5 pairs: 4470 instances, ALL UNSAT.
- Combined with 6hl, 6hm (free quadrics: 24 placements UNSAT, 51 undecided): no 5-pair decomposition of 2 C5 with cover-variable
  forms and graded quadrics of the listed classes. Limits: one cover pair up to symmetry was FIXED ({0,2,3} is one of 5 covers,
  all equivalent under rotation, so this is without loss for variable forms); non-variable forms and other quadric classes
  (e.g. a mixed free quadric in a single-form pair) are not covered.

## 6ho (round 220) 2 C5, 5 pairs, graded: edge-variable forms and 7 or 8 forms: all UNSAT
Variable killers of dim 3 for C5: 5 vertex covers and 5 mixed ones <u_a, u_b, x_e> (a, b non-adjacent, e the surviving edge).
r220.py (graded classes: form in U_c -> quadric X_c U_c; form in X_c -> quadric U_c U_c; free quadric of a single-form pair in
{0, U_c U_c, X_c U_c}; formless pairs of the 7 types; all placements):
  cover + mixed killer:            4470 instances UNSAT        mixed + mixed:                    4470 UNSAT
  cover + extra vertex variable (7 forms) with cover: 5040 UNSAT   cover + extra edge variable with cover: 5040 UNSAT
  mixed + extra vertex variable with cover: 5040 UNSAT            4 + 4 vertex variables (8 forms):  4515 UNSAT
  (each family has a SAT sanity instance by slices). Total this round 28,575; with 6hn: 33,045 graded instances, 0 SAT.
Not covered: forms that are sums of variables; quadric classes outside the lists; non-graded quadrics (free-quadric run: 24 UNSAT,
51 undecided).

## 6hp (round 221) the FLATTENING CONJECTURE; proof for r <= 2; a tight family
No proof of graded additivity with mixed monomials. The full system of (L), (S) identities over the 10 quadric classes does not
reduce to orthogonality of supports (e.g. (L) in degree (1,1,0,1) is a three-term relation
b~(phi_U1, Psi_X1U2) + b~(phi_X1, Psi_U1U2) + b~(phi_U2, Psi_X1U1) = 0). What can be isolated is the following special case of
additivity, which is exactly the double-duty mechanism:
FLATTENING CONJECTURE (FC). Let Omega in X1 (x) U1 (x) X2 (x) U2 over F2 have rank r in the flattening (X1 U1 | X2 U2),
 Omega = sum_{k<=r} Q_k (x) P_k, and suppose Omega = sum_{j<=r'} M_j M_j' + sum_{i<=r''} N_i N_i' with M_j in X1 (x) U2,
 M_j' in U1 (x) X2, N_i in X1 (x) X2, N_i' in U1 (x) U2. Then for all linear forms f_k in U1, g_k in U2:
      s(sum_k f_k Q_k) + s(sum_k g_k P_k) <= r + r' + r''.
 (s = a-strength of the cubic.) FC follows from additivity; a counterexample to FC is a counterexample to additivity.
Proved cases (hand):
 r' + r'' = 1 (any r): Omega is one product; its (X1U1|X2U2) rank is rho rho'; then s(T1), s(T2) <= min(rho, rho') and
   2 min(rho, rho') <= rho rho' + 1.
 r = 2: the right side is >= 3 (r' + r'' >= 1 since Omega != 0), and if r' + r'' = 1 then {rho, rho'} = {2, 1}: a rank-one factor
   gives a common linear factor on one side, so one of the strengths is 1: total <= 3. FC holds.
 r = 3 with r' + r'' = 1: {3, 1}: same common-factor argument.
 General necessary condition for a failure: min(r, a, b) + min(r, c, d) > r + r' + r'' where a, b, c, d are the dimensions of the
   X1-, U1-, X2-, U2-supports of Omega (slices along the supports bound the strengths).
TIGHT FAMILY (hand computation): supports of dim rho, Omega = M (x) M' + (M C) (x) (M' D) in Kronecker form K1 (I + C (x) D) with
 C = D = I + e1 e2^T (unipotent, rank-one perturbation): the kernel of X -> N X + X N^T + N X N^T has codimension 2 rho - 2, so
 r = 2 rho - 2, r' = 2, and the bound min + min <= 2 rho equals r + r' = 2 rho. So FC cannot be improved: there are double-duty
 decompositions with exactly as many pairs as the trivial bound 2 rho. If s(T1) = s(T2) = rho for suitable f, g these are OPTIMAL
 decompositions that are not of the separated (Lemma ADD2) type: additivity, if true, is not rigid.
 With C = I + rank one and D = I the rank drops to rho, but then Omega = (M (I + C)) (x) M' has a rank-one factor (supports collapse).

## 6hq (round 222) the 'tight family' is NOT tight (hand computation); sharper form FC' of the Flattening Conjecture
- rho = 3, M = sum x_i w_i, M' = sum u_j y_j, C = D = I + e1 e2^T. In characteristic 2:
  Omega = M M' + (M + x1 w2)(M' + u1 y2) = M u1 y2 + x1 w2 M' + x1 u1 y2 w2, i.e.
  Q_1 = x1 u1 <-> P_1 = y2 w1 + y1 w2 + y2 w2;  Q_2 = x2 u1 + x1 u2 <-> P_2 = y2 w2;  Q_3 = x3 u1 <-> P_3 = y2 w3;  Q_4 = x1 u3 <-> P_4 = y3 w2.
  r = 4 = 2 rho - 2 as predicted. But every Q_k lies in the ideal (x1, u1) and every P_k in (y2, w2):
  T1 = x1 (f1 u1 + f2 u2 + f4 u3) + u1 (f2 x2 + f3 x3): two slices; same for T2. So s(T1) + s(T2) <= 4 < r + r' = 6.
  The support bound min(r, a, b) of 6hp was too crude; no optimal non-separated decomposition arises here. No compute was needed.
- Better invariant: for a matrix space Q in X1 (x) U1 let sigma(Q) = least a + b such that Q lies in A (x) U1 + X1 (x) B with
  dim A = a, dim B = b (cover number: slices by a forms of X1 and b forms of U1). Then s(sum f_k Q_k) <= min(r, sigma(Q)).
  FC' (implies FC): min(r, sigma(Q-space)) + min(r, sigma(P-space)) <= r + r' + r''.
- Lemma (module argument, sketch): for invertible rho x rho matrices C, D, both different from I, rank(C (x) D - I) >= 2 rho - 2,
  with equality for C = D = I + (rank-one nilpotent): the kernel is Hom between the F2[t]-modules of D^{-T} and C, of dimension
  sum_{i,j} deg gcd(p_i, q_j), maximal (rho^2 - 2 rho + 2) for block types (2, 1, .., 1). So for two type-one products with
  invertible square factors, either r >= 2 rho - 2 with Q-space in a 2-generated ideal (the case above), or one factor pair is
  proportional and Omega is a single product. Either way FC' holds there.
- FC' is a finite linear-algebra statement: testable by random search over F2 on small supports (dims <= 4, r' + r'' = 2 or 3).

## 6hr (round 223) random search for violations of FC': none in 595,000 samples
r223.py: supports (a, b, c, d) in {(3,3,3,3), (4,4,4,4), (3,4,4,3), (4,3,3,4), (2,4,4,2), (4,2,2,4), (4,4,3,3), (3,3,4,4)}, random factors
(full random or of prescribed rank 1..3), (r', r'') in {(2,0), (1,1), (0,2), (3,0), (2,1), (1,2), (0,3)}; exact r, exact cover numbers
sigma by brute force over subspaces. About 85,000 samples per (r', r''), 595,000 in total.
 Violations of min(r, sigma_Q) + min(r, sigma_P) <= r + r' + r'': 0.   Minimum slack: 0 in every configuration.
 Slack 0 occurs in about 1.3 percent of samples with two products and 0.03 percent with three; the tight examples with sigma > 2
 are of DIAGONAL type (r = sigma_Q = sigma_P = r' + r'' = 3): there the number of mixed products is not smaller than r, so no gain is possible.
 No tight example with r' + r'' < r was seen beyond the single-product and 2-generated-ideal cases.
Caveat: random sampling favours generic tensors; structured rank cancellations are rare events (they were sampled through low-rank
factors only). Evidence, not proof.

## 6hs (round 224) towards a HAND proof of sigma_gr(C5) = 3: case list and the first case done
Setting: a T_C5 = two pairs, forms pure (in U or X, possibly zero), quadrics (X, U)-graded. The forms span a split killer, so
dim K_U + dim K_X >= 3 (Theorem L) and dim K_U + forced rank(K_U) <= dim K_U + dim K_X <= 4.
Forced ranks for C5 (hand): K_U = 0: 5. dim 1: 3 for a vertex variable, 4 for any other form (u0+u1: C4 after contraction; u0+u2:
 the two edges at vertex 1 merge, 4 bivectors remain). dim 2: 1 for two non-adjacent vertex variables, 2 for adjacent ones and e.g.
 <u0, u2+u3>; dim 3: 0 for the 5 covers and for <u0+u1, u2, u4>-type killers.
Case list by (number of independent U-forms, X-forms) and pair types (Grading Lemma: a type occurring once is standalone):
 (a) (1,3): UX + XX, both standalone.                      DONE below.
 (b) (2,2): UX + UX (coupled, Lemma Y2) or UU + XX (both standalone).   open
 (c) (2,1): (U,X) + (U,-) or (U,U) + (X,-).                             open
 (d) (3,0): (U,U) + (U,-);  (3,1): UU + UX;  (4,0): UU + UU (coupled).  open
PROOF of case (a). K_U = <l> has forced rank <= 3, so l is a vertex variable, say u0, and K_X = F = <x12, x23, x34>.
 T mod u0 = x12 u1u2 + x23 u2u3 + x34 u3u4. Standalone UX pair: (a u0 + pq)(a y + sum_e x_e b_e) with b_e in <p, q>
 (or A = 0, or B = 0); standalone XX pair (a y' + A)(a y'' + B) with A B = 0. Modulo u0: y pq + y' B + y'' A = T mod u0, and
 y, y', y'' is a basis of F, so pq, A, B reduce to a basis of S = <u1u2, u2u3, u3u4>; in particular pq is nonzero mod u0 and lies in S,
 so <p, q> mod u0 is a plane whose bivector is in S: one of <u1,u2>, <u2,u3>, <u3,u4>, <u2,u1+u3>, <u3,u2+u4> (decomposable
 elements of S have alpha gamma = 0).
 Now look at (L) in the terms divisible by u0: T contains x01 u0 u1 + x40 u4 u0. The XX pair contributes y' B + y'' A with
 y', y'' in F, so it has no term with x01 or x40. Hence u0 b_01 = u0 u1 and u0 b_40 = u0 u4, i.e. b_01 = u1 and b_40 = u4 modulo u0,
 and both must lie in <p, q> mod u0. So <p, q> = <u1, u4> mod u0, whose bivector u1u4 is not in S. Contradiction.
 (If A = 0 in the UX pair, the x-rank 3 would have to be carried by the two X-forms of the XX pair; if B = 0 nothing produces
 x01 u0 u1.) So case (a) is impossible. QED (a).
Remark: the mechanism of the proof is 'the star at the U-form forces <p, q> to contain the neighbours of that vertex, while the
 block bivector pq must be an edge-type bivector of the remaining graph': in a triangle-free graph the neighbours of a vertex are
 pairwise non-adjacent. This is the triangle-free input, and it should generalise.

## 6ht (round 225) hand proof of sigma_gr(C5) = 3: case (c) done (with (a): two of four cases)
LEMMA K2 (hand). The only 2-dim K_U in U with forced x-rank <= 1 for C5 are <u_a, u_b>, a, b non-adjacent.
 Proof. Let w_i be the images of u_i in W = U/K_U (dim 3, spanned by the w_i). Rank 0 would make consecutive images dependent,
 so the nonzero images form runs of equal vectors separated by zeros; a 5-cycle has at most 2 such runs: span <= 2. Rank 1: all
 w_i ^ w_{i+1} lie in one line <omega>, omega = the bivector of a plane Pi. Some adjacent pair, say w_3, w_4, spans Pi. A vertex with
 image outside Pi has neighbours with image 0 or equal to its own; so w_0 and w_2 (adjacent to 4 and 3) lie in Pi, hence w_1 is outside
 Pi, hence w_0, w_2 are in {0, w_1} and in Pi: both zero. QED.
CASE (c): exactly three independent forms (the fourth slot empty, or dependent forms gauged away: GL2 inside a coupled UX group,
 SL2 inside a pair). Types (1,2) and (0,3) are impossible (forced rank 3 resp. 5 exceeds the number of X-forms). So two U-forms
 and one X-form: K_U = <u0, u2> (Lemma K2), y = x34, T mod K_U = x34 u3u4, W = <u1, u3, u4>. Write u0 = al L + al' L',
 u2 = ga L + ga' L' in the basis (L, L') of K_U given by the two U-forms; (al, al'), (ga, ga') are independent.
 General fact used: L ^ c + L' ^ c' = 0 forces c, c' in K_U. So from (L) on the edges 01, 40, 12, 23 (which do not involve y):
   coefficient of L:  b_01 = al u1, b_40 = al u4, b_12 = ga u1, b_23 = ga u3;   coefficient of L': the same with al', ga'  (all mod K_U).
 (c1) pairs (a L + A)(a y + B), (a L' + A')(B'): A = u3u4 mod K_U from (L) mod K_U.
   If A B = 0 separately (A' of x-degree != 0): standalone UX: A = pq and b_e in <p, q>, a plane mapping onto <u3, u4> in W.
     b_01 = al u1 and b_12 = ga u1 must lie in <u3, u4>: al = ga = 0, so u0, u2 are both multiples of L': contradiction.
   If A' in Lambda^2 U: (S) is A ^ b_e + A' ^ b'_e = 0 for each edge; modulo K_U in Lambda^3 W = F2, with a'_ij the coordinates of A':
     e = 01: al + al' a'_34 = 0;  e = 12: ga + ga' a'_34 = 0. If a'_34 = 0 then al = ga = 0; if a'_34 = 1 then (al, al') and
     (ga, ga') are both multiples of (1, 1). Either way u0, u2 dependent: contradiction.
 (c2) pairs (a l + A1)(a m + B1) with l, m spanning K_U, and (a y + A2)(B2): B2 = u3u4 mod K_U.
   If A1 B1 = 0 separately: Lemma UU: slice type gives a killer of dim 2 < 3; plane type puts all contributions in K_U ^ P with a
     plane P, but the edges 01, 12, 23, 40 need u1, u3, u4 in P + K_U: three independent classes in a plane: contradiction.
   If A2 in X^2 (the only degree that couples): coefficient of x_e x_f in (S): a_e ^ b_f + a_f ^ b_e = c_ef B2. For e = 01, f = 23,
     modulo K_U: (al' ga + al ga') u1u3 = c u3u4, so the determinant al ga' + al' ga vanishes: contradiction.
 So case (c) is impossible. QED (c).
STATUS of the hand proof: (a) done, (c) done. Open: (b) four independent forms of type (2,2): UX + UX coupled, UU + XX;
 (d) (3,0), (3,1), (4,0): UU-type pairs with three or four U-forms.
Reformulation for (d) with no X-forms (useful next): vectors phi_v, psi_{e,v} in the symplectic space H = F2^4 with
   b(phi_v, psi_{e,w}) + b(phi_w, psi_{e,v}) = [vw = e]   and   b(psi_{e,v}, psi_{f,w}) = b(psi_{e,w}, psi_{f,v}) for e != f.

## 6hu (round 226) case (b) of the C5 hand proof: classification done, proof NOT done; decision to stop this line
- Classification (script, 155 subspaces): 2-dim K_U of C5 by forced rank: {1: 5, 2: 55, 3: 95}. Rank <= 2: 9 types up to the dihedral
  group: rank 1: <u1,u4>-type (5). Rank 2: <u0,u4> adjacent (5); <u0, u2+u4> (10); <u0+u1, u2> (10); <u3, u0+u1+u4> (10);
  <u1+u2, u4> (5); <u1+u2, u0+u3> (5); <u1+u2, u1+u4> (5); <u0+u1+u2, u0+u3> (5).
- Sub-case UU + XX: a first-order necessary condition (reduce the plane-type UU contribution modulo Lambda^2 K_U and modulo the
  plane P) is NOT sufficient to exclude: for K_U = <u0, u4> it is satisfied with P = <u1, u3> (two stars); the contradiction there
  comes only from the determinant symmetry of Lemma UU (a UU pair cannot carry two stars). So case (b) needs, for each of the 9
  types and both sub-cases, the second-order conditions: about 18 separate hand arguments; case (d) (no X-forms) has all 4-dim K_U
  (31 hyperplanes) plus 3-dim killers. Estimated 6 to 10 more rounds of case analysis for a statement already established by
  exhaustive computation, and only in the graded setting.
- DECISION: stop the hand proof here. Keep (a) and (c) as the model arguments (they show the triangle-free mechanism:
  'neighbours of a vertex are non-adjacent' and 'the change-of-basis determinant is forced to vanish').
- Trust gap check: no independent SAT solver is installed (pysat, z3, pycosat, cryptominisat, minisat, cadical, kissat: all missing)
  and package installs are disabled in this session, so UNSAT results still rest on my own solver cdcl4 (validated on controls only).

## 6hv (round 227) FC' IS FALSE (counterexample by hand); FC survives it because s(det_3) = 2
- Structure of one mixed product on the component flattening: type one M (x) M' gives sum_{ij} (c_i e_j) (x) (f_j d_i) (the indices
  are TWISTED between the two sides), type two N (x) N' gives sum_{ij} (c_i e_j) (x) (f_i d_j) (untwisted).
- Hence one product of each type on the same rho-dim supports gives the operator X -> X + X^T (after identifications): its kernel is
  the symmetric matrices, so r = rho (rho - 1) / 2. Explicitly, in E:
     (sum_i x_i w_i)(sum_j u_j y_j) + (sum_i x_i y_i)(sum_j u_j w_j) = sum_{i<j} (x_i u_j + x_j u_i)(y_i w_j + y_j w_i).
  For rho = 3: r = 3 with r' + r'' = 2, Q-space = span{x_i u_j + x_j u_i} (off-diagonal symmetric 3 x 3 matrices), cover number 3
  (a bilinear alternating-type space vanishes on A' x B' only if A', B' lie on a common line), same for the P-space.
  So min(r, sigma_Q) + min(r, sigma_P) = 6 > r + r' + r'' = 5: FC' FAILS. The random search of 6hr missed it (measure-zero alignment).
- This gives a 5-pair double-duty decomposition of T1 + T2 with T1 = sum_{i<j} f_ij (x_i u_j + x_j u_i), T2 likewise: for fresh forms
  f_ij = v_k this is the 3 x 3 determinant (= permanent) cubic det_3 = sum over permutations of v_a x_b u_c in 9 variables.
  A GAIN would need s(det_3) = 3. r227.py (2 pairs, variable forms, free quadrics, 51 covering sets of 3 or 4 variables):
  54 SAT, 99 UNSAT; e.g. pairs with forms (v1, -), (v2, v3), and (v1, -), (x1, u1). So s(det_3) <= 2 (det_3 = v3 (x1u2 + x2u1)
  + x3 (v1u2 + v2u1) + u3 (v1x2 + v2x1) is a 'generalised triangle'), and by substitution s(T1) <= 2 for all forms f_ij.
  No gain: 2 + 2 <= 5. FC itself is not violated. (The SAT models were not yet multiplied out by an independent script.)
- For rho >= 4 the same family costs rho (rho - 1)/2 + 2 >= 2 rho pairs: no gain possible from the trivial bound s <= rho.
  rho = 3 is the ONLY size where this family could have gained, and it is saved by the triangle-type identity for det_3.
- Lesson: cover numbers (slice rank) are the wrong proxy; the true strength is smaller exactly on the tensors that the mixed
  flattening produces. FC must be attacked with strengths, not slice ranks. The two-product case of FC is still open in general;
  the mixed-type (one of each) configuration is the dangerous one.

## 6hw (round 228) det_3: explicit 2-pair identity (verified); 5-pair double duty verified; det_3 + det_3' has no 3-pair decomposition with variable forms
- PROPOSITION (verified by independent multiplication, r228.py): for det_3 = sum over permutations of v_a x_b u_c,
     a det_3 = (a v1 + x1u1)(x3u2 + x2u3) + (a v2 + x2u1 + x1u2)(a v3 + x3u1 + x1u3).
  So s(det_3) <= 2 < slice rank 3; and s >= 2 because one pair has a killer of dim <= 2 while lambda(det_3) = 3. s(det_3) = 2.
  Note: pair 1 is a single-form pair with NONZERO free quadric x1u1 (it is needed in (S)): not a slice.
- Verified by multiplication: the E-identity M M' + N N' = sum_k Q_k P_k (3 indices) and the 5-pair double-duty decomposition of
  det_3(v,x,u) + det_3(v',y,w): pairs (a v_k + P_k)(a v'_k + Q_k), k = 1..3, plus the formless pairs (M)(M'), (N)(N').
  So det_3 + det_3' has (at least) two essentially different decompositions: 4 pairs (separated) and 5 pairs (double duty).
- Test for non-additivity on this pair (n = 18, 3 pairs, free quadrics, six variable forms = one 3-variable killer per side
  (slice type {v1,v2,v3} or index type {v1,x1,u1}; all others are equivalent by symmetry), all 15 perfect matchings):
  45 instances, ALL UNSAT (about 1 s in total). No 3-pair decomposition with variable forms. s(det_3 + det_3') = 4 in that class.
- Two-product case of FC, full-overlap square case (hand analysis, sketch): same types: operator X -> A X B + X, kernel
  <= rho^2 - 2 rho + 2 unless a factor is shared (then one product), so r >= 2 rho - 2 and the cost r + 2 >= 2 rho >= s1 + s2.
  Mixed types: operator X -> X + G X^T-type; fixed points lie in {S = G S G^T}; for G = I they are the symmetric matrices,
  r = rho (rho - 1)/2, which is below 2 rho - 2 only for rho = 2 (r = 1, strengths 1) and rho = 3 (r = 3, det_3, strengths 2).
  So in the full-overlap square case two mixed products never gain. Partial overlaps and rank-deficient factors: not written.
- Tensors with s below slice rank seen so far: triangle (1 < 2), det_3 (2 < 3), prism-type graph tensors (3 < 4). These are the
  natural inputs for double duty; none has produced a gain.

## 6hx (round 229) det_3 + det_3': all killers of det_3; 3-pair test over ALL arrangements for the GL3-symmetric killer types
- sat/kind3: det_3 has no killer of dim 1 or 2 and exactly 14 of dim 3 (of 788,035 subspaces):
  (i) the three slices <v1,v2,v3>, <x..>, <u..>; (ii) three 'diagonals' <v_i + x_i>, <v_i + u_i>, <x_i + u_i>;
  (iii) <v_i + x_i + u_i>; (iv) seven 'points': <c.v, c.x, c.u> for the 7 nonzero c in F2^3 (e.g. <v1, x1, u1>).
- Arrangements: a 3-pair decomposition on a 6-dim killer K with a fixed basis is determined, up to the gauge Sp(6, 2), by a symplectic
  form on K: 13888 choices (not just the 15 matchings of one basis: the round-228 test was far from complete).
  For killers of types (i), (ii), (iii) the diagonal GL3 of det_3 acts as the full GL3 on the three forms, so the 13888 forms fall
  into 6 orbits under GL3 x GL3 (computed).
- r229.py (change of variables to make the six forms variables; POSITIVE CONTROL: sheared forms v1+v2, v2+v3, v3 / v1'+v3', v2', v3'
  with the known 4-pair pattern: SAT): 3 pairs, free quadrics, all 6 arrangement orbits, for the type combinations
  (i,i), (i,ii), (i,iii), (ii,ii), (ii,iii), (iii,iii): 36 instances, ALL UNSAT.
  (Also: 3 two-form pairs plus one formless pair on the slice killers: 6 UNSAT; the 4-pair decompositions use single-form pairs.)
- So no 3-pair decomposition of det_3 + det_3' whose killer is K1 + K2 with K1, K2 of types (i), (ii), (iii): complete over all
  arrangements. Open: point-type killers (iv) on either side (smaller symmetry: several hundred arrangement orbits), and
  6-dim killers that do not split as K1 + K2 (no splitting lemma at dimension lambda; slice rank is additive [Gowers], so dim K = 6
  and the six forms are independent).

## 6hy (round 230) THEOREM: s(det_3 + det_3') = 4 (additive). Split-killer lemma + exhaustive arrangements
- Point-type killers (iv) (forms v1, x1, u1; symmetry S3 on the three variable groups): arrangement orbits: (iv, i), (iv, ii),
  (iv, iii): 36 each (S3 x GL3); (iv, iv): 498 (S3 x S3). 3 pairs, free quadrics: 108 + 498 = 606 instances, ALL UNSAT.
  With 6hx (36 instances): every pair (K1, K2) of 3-dim killers (14 x 14, all covered by symmetry: slices, diagonals and points are
  single orbits under S3 on groups resp. GL3) and every one of the 13888 arrangements: UNSAT. 642 instances in total.
- LEMMA SPLIT (hand). Let T1, T2 be cubics on disjoint variables V1, V2 and K a killer of T1 + T2; a = dim K cap V1, b = dim K cap V2,
  c = dim K - a - b. Modulo (K cap V1) + (K cap V2), K becomes the graph of an isomorphism theta between c-dim subspaces D1, D2 of
  the quotients, and T1 + T2 = 0 modulo K says: the images T1bar, T2bar are cubics supported on D1, D2 and correspond under theta.
  If they vanish, K cap V_i are killers and K contains a split killer. If not, c >= 3 and lambda(T_i) <= (a or b) + c - 2
  (a square-free cubic in c variables has slice rank <= c - 2).
- Application to det_3 + det_3' (lambda = 3 each) and dim K <= 6: split case: K = K1 + K2 with dim 3 each. Non-split: c >= 4 and
  a, b >= 5 - c: c = 4 forces (a, b) = (1, 1) and det_3 modulo ONE form supported on 4 variables: but det_3 modulo any of the 511
  forms has 8 essential variables (script: rank of the derivative map); c = 5, 6 would need det_3 (9 essential variables) or
  det_3 mod one form on <= 6 variables: impossible. So every killer of dim <= 6 is a split sum of two 3-dim killers.
- THEOREM (computer-assisted): s(det_3 + det_3') = 4 = s(det_3) + s(det_3). A 3-pair decomposition would give a killer of dim <= 6,
  hence a split killer K1 + K2 with six independent forms and one of 13888 arrangements; all are UNSAT (free quadrics, own solver,
  no proof logs; positive control for the change of variables passed). Upper bound 4 by the verified identity for det_3.
  So the best candidate for non-additivity found so far is ADDITIVE, and its 5-pair double-duty decomposition is not optimal.
- Method note: this exact method works when (number of pairs allowed) x 2 = lambda(T1) + lambda(T2), i.e. when s < lambda on both
  parts; for 2 C5 (5 pairs, lambda = 6) the killers of dim 7 to 10 are out of reach. Feasible next: C5 + K3 (3 pairs, lambda = 5).

## 6hz (round 231) Lemma SPLIT re-checked; coverage confirmed; C5 + K3 is out of reach of the exact method
- Lemma SPLIT, adversarial pass: (a) Kbar meets each side trivially (an element whose V2-part lies in K cap V2 has its V1-part in
  K cap V1); (b) the quotient by the graph of theta is the square-free algebra on D + C1 + C2 and T1bar(d, c1) = T2bar(d, c2) forces
  both to be a common cubic in d alone ('supported on D' means at most c essential variables, a basis-free notion);
  (c) slice rank <= c - 2 for a square-free cubic in c >= 3 variables (induction on c); (d) case list for dim K <= 6 redone
  (c = 3: a, b >= 2, dim >= 7; c = 4: a = b = 1 needs 4 essential variables, false; c = 5, 6: need det_3 on <= 5 variables). No gap.
- Coverage: under the group generated by S3 on (v, x, u) and the diagonal GL3 the 14 killers of det_3 form orbits of sizes
  1, 3, 3, 7 (script; the generators permute the killers). So THEOREM ADD-det stands as stated.
- C5 + K3 (prediction 4; nu = 3): killers: C5: 30 of dim 3 (and 7291 of dim 4); K3: 35 of dim 2, 691 of dim 3.
  Essential variables modulo one form: C5: {7: 5, 8: 15, 9: 1003}; K3: {3: 7, 5: 56}.
  By Lemma SPLIT the killers of dim <= 6 of C5 + K3 are: split (3,2) [1050, dim 5], (3,2) plus one diagonal form [about 2.0 million],
  (4,2) [about 255,000], (3,3) [20,730], and NON-SPLIT ones with (a, b, c) = (2, 1, 3): <u_a, u_b> + <one form of K3 with monomial
  quotient> + the graph identifying the two surviving monomials (these exist: the 'type B' killers of Theorem B).
  Arrangements: 13888 per 6-dim killer, 868 per 5-dim killer (GL5 modulo the automorphisms of a rank-4 alternating form on F2^5).
  Total far above 10^9 instances even after the D5 x S3 symmetry: NOT feasible. The exact method only works in the tight case
  2 (s1 + s2 - 1) = lambda1 + lambda2 with few minimal killers (as for det_3 + det_3').
- General remark: s(T1 + T2) >= ceil((lambda1 + lambda2)/2) always (slice rank is additive), so additivity can only fail when
  2 (s1 + s2 - 1) >= lambda1 + lambda2, i.e. for parts whose strength is close to their slice rank (C5: 3 = 3).

## 6ia (round 232) adding a disjoint monomial: a dangerous test case decided (additive); normal form; no general proof yet
- Why ADD-K2 is not obvious: det_3 has an optimal decomposition with a FREE form slot, (a v1 + x1u1)(x3u2 + x2u3) + (a v2 + ..)(a v3 + ..),
  so det_3 + xuv might fit into 2 pairs by putting the form x into the free slot. Checked exactly (r232.py):
  lambda(det_3 + xuv) = 4, so a 2-pair decomposition has a killer of dim exactly 4; by Lemma SPLIT it is K1 + <f> with K1 one of the
  14 killers of det_3 and f one of the 7 nonzero forms in <x, u, v> (non-split cases need dim >= 5). All 14 x 7 killers x 28
  arrangements (symplectic forms on F2^4), free quadrics: 2744 instances, ALL UNSAT.
  THEOREM (computer-assisted): s(det_3 + xuv) = 3 = s(det_3) + 1. The free slot cannot be used.
- Normal form for a decomposition of a (T + xuv) (hand): write the x-, u-, v-coefficient vectors of the forms h_x, h_u, h_v in H and
  the coefficient vectors of the monomials xu, xv, uv in the quadrics w_xu, w_xv, w_uv in H. Bidegree (0,3) of (L) says
  b(h_x, w_uv) + b(h_u, w_xv) + b(h_v, w_xu) = 1. After renaming x, u, v we may assume b(h_x, w_uv) = 1, and by Witt's theorem choose
  the symplectic basis with e_1 = h_x, e'_1 = w_uv: then P_1 = a (x + l) + A_1, Q_1 = a m + uv + B_1, the variable x occurs in no
  other form, and the monomial uv in no other quadric.
- From there I found no way to delete a pair: the substitutions x -> l, u, v -> 0 turn pair 1 into a single-form pair
  (A_1')(a m' + B_1') whose product A_1' B_1' still enters (S) (the same obstruction as in the withdrawn Slice Lemma: a formless
  product term). So ADD-K2 reduces to: 'a decomposition with t - 1 pairs plus one single-form pair with free quadric can be
  improved to t - 1 pairs when the single-form pair came from a monomial': open.
- Exact additivity results so far: C5 + K2 (4), det_3 + det_3' (4), det_3 + xuv (3). No counterexample.

## 6ib (round 233) single-form pairs with a free quadric: needed with 3 forms, not needed with 4 (det_3)
- Invariant description (hand): with F the support of the forms and W the support of the quadrics in H, a single-form pair
  (a f + A)(B) is a TRUE slice (A = 0 in some gauge) iff F^perp is not contained in W. Dependent two-form pairs are gauge-equivalent
  to single-form pairs with a free quadric, so the meaningful 'strict' class is: independent forms in all form-carrying slots, and
  true slices only.
- det_3 (r233, exact, free quadrics otherwise):
  (a) three forms (the 14 killers of dim 3, all 28 bases (l1, m1; l2) each): two-form pair + TRUE slice: 392 instances ALL UNSAT;
      the same 392 with a FREE quadric in the single-form pair: ALL SAT. So on a minimal killer the free quadric is indispensable,
      and every basis of every minimal killer carries a decomposition.
  (b) four independent forms: det_3 has 5635 killers of dim 4; two two-form pairs, all 28 arrangements each: 157,780 instances:
      18,228 SAT, 139,552 UNSAT. So strict 2-pair decompositions exist (with a 4-dim killer): s'(det_3) = 2 = s(det_3).
- Conclusion: my guess (65 percent) that the free quadric is a genuine extra resource was WRONG at the level of the count: it can be
  traded for a fourth form. It is a resource only relative to a fixed minimal killer. The obstruction in the Slice Lemma / ADD-K2
  arguments is therefore about the argument (a formless product survives the substitution), not about a different value of s.

## 6ic (round 234) CORRECTION: lambda is NOT additive for cubics in characteristic 2; the diagonal killer; new test on 2 C5
- While re-deriving the proofs for the consolidation I found a FALSE remark in 6hz: 's(T1 + T2) >= ceil((lambda1 + lambda2)/2)
  always (slice rank is additive)'. Gowers' additivity is for tensors; our lambda is for cubics in the square-free algebra over F2,
  and there T(x) + T(y) vanishes modulo the DIAGONAL forms x_i + y_i (characteristic 2). So for a copy T' of T on new variables,
  lambda(T + T') <= c (the number of variables of T), which is below 2 lambda(T) whenever lambda(T) > c/2. Correct statements:
  s(T1 + T2) >= ceil(lambda(T1 + T2) / 2), and Lemma SPLIT gives lambda(T1 + T2) >= min(lambda1 + lambda2, lambda1 + lambda2 - 2 mu + c)
  over the possible common reductions (mu = lambda of the common cubic on c variables).
  The theorems ADD-det and ADD-det-K2 did NOT use the false remark (they use Lemma SPLIT with explicit case analysis); checked.
- The diagonal killer is exactly the non-split case of Lemma SPLIT with a = b = 0 and it exists for every T + T'. It is a NEW place
  to look for non-additivity that none of my earlier scans touched (they used variable forms or forms inside one component):
  2 C5 has the 10-dim killer <x_e + x'_e, u_v + u'_v>, and 5 pairs carry exactly 10 forms.
  Hand computation: T(x,u) + T(x',u') = sum_e (x_e + x'_e) u_v u_w + sum_e x'_e (u_v + u'_v) u_w + sum_e x'_e u'_v (u_w + u'_w): ten slices.
- r234.py: 2 C5 in the coordinates where the ten diagonal forms are variables, 5 pairs, free quadrics, all 945 perfect matchings of the
  ten forms: ALL UNSAT (0.13 s each). Positive control: ten true slices by the same forms: SAT.
  This covers only the 945 arrangements of ONE basis out of the symplectic forms on a 10-dim space (about 2^45 classes), and only the
  identity isomorphism between the two copies (the stabiliser of T_C5 gives others). Weak evidence; the direction is open.
- Also noted: for a general cubic T the bound s(T + T') <= c would beat 2 s(T) only if s(T) > c/2; by a parameter count generic
  cubics have s about c/6, so the diagonal trick needs pairing of the slices, not the slices themselves.
- The consolidation file ADDITIVITY.md is postponed by one round so that it contains the corrected statements.

## 6id (round 235) the diagonal mechanism: it carries decompositions; PROPOSITION DIAG excludes the full diagonal killer for 2 C5
- Diagonal killers DO carry optimal decompositions (hand, verified by expansion): with d1 = x + x', d2 = u + u', d3 = v + v',
     a (xuv + x'u'v') = (a d1 + x'v)(a d2 + uv) + (a d3)(x'u').
  A third type of decomposition of a direct sum (neither separated nor double duty). Here the cost is 2 = additive.
- General expansion: T(x) + T(x + d) = sum_i d_i dT_i(x) + (terms of degree >= 2 in d). So in a decomposition whose forms are a basis
  of the diagonal space, the quadric multiplying the form dual to coordinate i is dT_i(x) modulo d, and (S) modulo d reads
     sum over two-form pairs (p_k, q_k) of dT_{p_k} dT_{q_k} + sum over single-form pairs dT_p (free quadric) + (formless products) = 0.
  With c/2 two-form pairs (all forms used, no free slot) this is q_B(grad T) = sum_{i<j} B_ij dT_i dT_j = 0 for a NONDEGENERATE alternating
  matrix B (the polar form of the arrangement): a LINEAR condition on B.
- PROPOSITION DIAG (hand derivation + linear algebra, r235.py, exhaustive over the solution space):
  the alternating B with sum_{i<j} B_ij dT_i dT_j = 0 form a space of dim 5 for T_C5 and its elements have rank <= 4 (< 10).
  Hence 2 C5 has NO 5-pair decomposition whose ten forms span a full diagonal killer (any isomorphism between the two copies, any
  arrangement). Same computation: xuv: dim 3, max rank 2 (consistent with the identity above: one two-form pair);
  triangle: dim 9, max rank 6 (full: a 3-pair diagonal decomposition of K3 + K3 is not excluded; irrelevant since s = 2);
  det_3: dim 0 (no two-form pair of diagonal forms at all); C7: dim 7, max rank 6 (< 14).
- Mixed shapes for 2 C5 (Lemma SPLIT): (a, b, c) with reduced cubic tau on c essential variables: (0,0,10) excluded by DIAG for 5 pairs;
  (2,2,3) [K1 = <u_a, u_b> non-adjacent, tau = monomial]: dim K = 7; (1,1,7) [tau = path of 3 edges], dim 9; (2,2,5) [adjacent
  vertices, tau = path of 2 edges], dim 9; etc.
  Exact test on (2,2,3) with K = <u0, u2, u0', u2', x34 + x34', u3 + u3', u4 + u4'>: 5 pairs, all 210 placements of the seven forms,
  free quadrics, 6 s cap: 208 run: 105 UNSAT, 103 UNKNOWN, 0 SAT. Undecided on half.
- Reminder of the range: s(2 C5) >= 5 rests on the fractional bound of STATUS 6b (Theorem M on blow-ups); upper bound 6.

## 6ie (round 236) mixed diagonal shapes for 2 C5: zeroth-order method is too weak there; fast (X,U)-graded scan started
- Hand analysis: modulo (K1, K2, delta) the equation (S) becomes: sum over two-delta pairs of dtau_p dtau_q lies in
  (ideal of the dtau_i of single-delta slots) + (span of the free products of pairs without delta). Each single-delta slot or
  formless pair absorbs a lot, so for mixed shapes ((1,1,7): (j1, j2, j0) = (3,1,1) or (2,3,0); (2,2,5); (2,2,3): vacuous since
  products of derivatives of a monomial vanish) the linear method gives no exclusion. Proposition DIAG stays limited to the full
  diagonal killer.
- Observation that makes a fast scan possible: diagonal forms x_e + x'_e and u_v + u'_v are homogeneous for the (X, U) grading, so
  after the change of variables the tensor is still of bidegree (1, 2) and the graded CNF encoder (r219) applies with two labels.
- r236.py, shape (2,2,3), K = <u0, u2, u0', u2', x34 + x34', u3 + u3', u4 + u4'>, 5 pairs, (X,U)-graded quadrics: form slot of a
  U-form: class XU; of an X-form: UU; free quadric of a single-form pair in {0, UU, XU, XX}; formless pairs: all 6 unordered pairs of
  classes. Placements 0..~104 of 210 done: 4992 instances, ALL UNSAT. Resume: python3 r236.py 223 w 480 104 (w = 0, 1).
- The free-quadric run of 6id on the same shape remains: 105 UNSAT, 103 unknown.

## 6if (round 237) shape (2,2,3) graded scan complete; ADDITIVITY.md written
- r236.py, placements 104..209: 4184 instances UNSAT. Total for the shape <u0, u2, u0', u2', x34 + x34', u3 + u3', u4 + u4'>:
  all 210 placements, 9176 instances, ALL UNSAT ((X,U)-graded quadrics, 5 pairs).
- ADDITIVITY.md (92 lines): self-contained summary with corrected statements; both hand proofs were re-derived while writing
  (Lemma ADD2: the bidegree (2,1) part of (L) has no contribution from quadrics because mixed quadrics are excluded by hypothesis;
  Lemma SPLIT: unchanged). No new gap found. HANDOFF.md question (vii) now points to it.

## 6ig (round 238) CORRECTION: the proven range for 2 C5 is [4, 6], not [5, 6]
- Re-read Theorem M (NOTES 6bd): s(a T) >= d(T), d = largest p with nonzero divided power gamma_p(T); for graph tensors d = nu(G).
  Proof is by hand there (the product identity prod (1 + t W_i) = 1). For 2 C5: nu = 4. So s(2 C5) >= 4.
- The 'fractional barrier' note (6bw) says: for the M-fold blow-up, s(R_{G^(M)}) >= nu(G^(M)) which is about M nu*(G), and
  s(R_{G^(M)}) <= M vc(G). This bounds the strength OF THE BLOW-UP. It does not give s(R_G) >= nu*(G): that would need
  s(R_{G^(M)}) <= M s(R_G), which is not proved (and is itself an additivity-type statement).
- Hence the statements '2 C5 in {5, 6}' in STATUS sections 12, 13, NOTES 6hf onward and ADDITIVITY.md were too strong: the proven
  range is 4 <= s(2 C5) <= 6 (lower bound also from s(C5 + K2) = 4 by monotonicity). Files corrected.
- Consequence for the evidence: every scan used 5 pairs and therefore also excludes 4 pairs on the same forms; nothing else changes.
- Connected analogue to keep in mind: the 2-fold blow-up C5[2] (10 vertices, nu = 5, vc = 6): there s >= 5 IS proved by Theorem M,
  and the question '5 or 6' is the clean integral-versus-fractional test on a connected triangle-free graph (30 a-free variables).

## 6ih (round 239) can s(2 C5) >= 5 be proved? Not with the present tools
- Theorem M is exactly additive: d(T + T') = d(T) + d(T') (divided powers multiply), so it gives 4 and cannot give more. Its proof
  uses gamma_2(l B + m A) = l m A B and the vanishing X_I W_J = 0 for |I| + 2|J| > s; these are relations among the PIECES of a
  decomposition, and the only T-intrinsic consequence I can extract is gamma_p(T) = 0 for p > s. The earlier search for another
  intrinsic certificate of s(C5) >= 3 (annihilators of a T: products of the quadrics, NOTES 6dv ff.) did not separate. So there is
  no algebraic certificate for C5 that could be multiplied; s(C5) = 3 itself is known only by exhaustive computation.
- Size of an exact proof of s(2 C5) >= 5 (no 4-pair decomposition) via Lemma SPLIT: killers of dim 6, 7, 8.
  dim 6: split (3,3): 30 x 30 = 900 killers; arrangements of 6 independent forms in 4 pairs: 13888 (three two-form pairs + a formless
  pair) + 18228 (two two-form pairs + two single-form pairs; GL6 modulo the automorphisms of an alternating form of rank 4) per killer:
  about 29 million instances, perhaps 2 x 10^5 after the symmetry D5 x D5 x swap: borderline but conceivable.
  dim 7: split (3,4): about 437,000 killers x about 1.8 million arrangements: more than 10^11. dim 8: worse. Mixed shape (2,2,3) also dim 7.
  So an exhaustive proof is out of reach; it needs a structural lemma that removes the non-minimal killers (as the type dichotomy
  did in Theorem B), i.e. a statement of the form 'a decomposition on a killer of dim 7 or 8 can be moved to one on a killer of dim 6'.
- Honest position: s(2 C5) is in {4, 5, 6}; all evidence (hand theorem ADD2, exact results on three other sums, 40,000+ graded
  instances on 2 C5 itself, Proposition DIAG) points to 6; nothing proves even 5.

## 6ii (round 240) programme review 2; proof logging and an independent RUP checker built and validated
- Review and decision in STATUS.md section 14: verification debt first.
- sat/cdclp.c = cdcl4 with proof logging (env PROOF=file: each learned clause in DIMACS, final '0'); the solver never deletes clauses.
- sat/rup.c: forward RUP checker written from scratch (two watched literals, unit propagation only): for each proof clause assume
  its negation, propagate, require a conflict, then add the clause; accept only if the empty clause is derived.
- Validation: PHP(6,5): solver UNSAT with 165 proof clauses: VERIFIED; same proof with its first half removed: FAILED at clause 2;
  proof consisting of the empty clause only: FAILED; a satisfiable formula with a bogus proof: FAILED. Small tensor instances
  (K2 + K2 in one pair; C5 in two pairs with cover forms) are UNSAT by unit propagation alone (0 proof clauses): VERIFIED.
- r240.py check(n, slots, T): python encoding with free quadrics (one label, all monomials) -> cdclp -> rup.

## 6ij (round 241) verification debt, first instalment: three results re-verified with checked proofs
- r241.py: instances regenerated from the original constructions (r232, r229/r230, r233), re-encoded by the independent python
  encoder (r240.check, free quadrics), solved by sat/cdclp with proof logging, proofs checked by sat/rup.
   det_3 + xuv, 2 pairs: 2744 of 2744 VERIFIED.   det_3 + det_3', 3 pairs: 642 of 642 VERIFIED.   det_3 true-slice: 392 of 392 VERIFIED.
  Every proof is just the empty clause (2 bytes): each instance is refuted by unit propagation alone, i.e. by linear-type
  consequences of (L) and (S) on the fixed forms. No dependence on search.
- Positive controls of the python encoder: det_3 in 2 pairs (v1,-),(v2,v3): SAT; det_3 + xuv in 3 pairs: SAT; det_3 + det_3' in 4
  pairs: SAT; det_3 with pair + TRUE slice: UNSAT (as in round 233). So the encoder is not vacuous.
- Remaining trust chain for these theorems: Lemma SPLIT (hand), the killer enumeration (exhaustive substitution test, kind3),
  the orbit reductions (scripted group actions), the python encoder, and unit propagation.
- Not yet re-verified: s(C5) = 3 (Theorem A), s(C5 + K2) = 4 (Theorem B), Theorem C, the 2 C5 scans, level-4 results.

## 6ik (round 242) THEOREM A re-verified with checked proofs: s(C5) = 3
- Case list for 'no 2-pair decomposition of a T_C5' (lambda = 3): the forms span a killer of dim 3 or 4.
  dim 4: four independent forms; arrangement = one of the 28 symplectic forms on the killer.
  dim 3: gauge the dependent or empty slot to zero: (l1, m1; l2, -) with a FREE quadric in the single-form pair; all bases modulo SL2
  on (l1, m1): 28 per killer (a superset of the 7 gauge classes).
- Killers regenerated with sat/kind3 (exhaustive over 6,347,715 and 53 million subspaces): 30 of dim 3, 7291 of dim 4 (as before).
  Reduction by the dihedral group of C5 (10 variable permutations, each checked to fix T_C5): 5 and 829 representatives.
- r242.py: (5 + 829) x 28 = 23,352 instances, independent python encoding, sat/cdclp with proof logging, sat/rup checker:
  23,352 of 23,352 VERIFIED UNSAT. 260 instances needed genuine conflict clauses (largest proof 5.5 kB); the rest fall to unit propagation.
- So Theorem A no longer rests on the unverified solver: trust chain = case list above (hand), killer enumeration (kind3),
  symmetry reduction (checked permutations), python encoder, RUP checker.
  Theorem E (min(s,3) = min(stc,3)) inherits this (it also uses Theorem M [hand] and Lemma G3 [hand]).
- Still unverified: Theorem B (C5 + K2; its case tree with the hand lemmas B1 to B5 must be replayed; a naive replay via Lemma SPLIT
  would need millions of instances), Theorem C, 2 C5 scans, level 4.

## 6il (round 243) Theorem B: a replay from scratch is infeasible; partial check; next: solver-free proofs for the det theorems
- Case list for C5 + K2 via Lemma SPLIT (3 pairs, killer dim 4 to 6): split shapes (a, b, c) with a >= 3, b >= 1 and c extra mixed
  forms: (3,1,0), (3,2,0), (3,3,0), (4,1,0), (4,2,0), (5,1,0), (3,1,1), (3,1,2), (3,2,1), (4,1,1), plus the non-split shape (2,0,3)
  [K1 = <u_p, u_q>, the surviving monomial identified with xuv; Theorem B's 'type B']. With D5 and GL3(F2) on <x, u, v> (which fixes
  xuv) the killers alone number about 10^5 to 10^6 for dim 5 and 6, times 868 resp. 13888 arrangements: 10^8 to 10^9 instances.
  A replay from scratch is INFEASIBLE; the original proof (THEOREMS.md section 3) relies on hand lemmas B1 to B6 and on linear
  'order tests' that discard millions of forms before SAT.
- Partial check with the new pipeline (r243.py): 4-dim killers K1(3) + <x>, all 30 killers, 28 hyperbolic arrangements (two two-form
  pairs + a formless pair with free quadrics) and the single-form arrangements: 51,240 instances built; the hyperbolic ones are HARD
  (about 25 s each with proof logging and checking): 19 VERIFIED in 480 s, all with genuine conflict proofs; 51,221 not run.
  Kill criterion of STATUS section 14 applies: Theorem B stays solver-trusted (with its original controls) for now.
- Observation for next round: 'refuted by unit propagation alone' (round 241) is the old FIRST-ORDER TEST in disguise: for forms f_j
  forming a basis of the killer and all placed in two-form pairs, (L) fixes the quadric multiplying f_j modulo K (the forced quadric
  C_j, T = sum f_j C_j mod K^2-terms) and (S) modulo K reads sum_{j<k} pi_jk C_j C_k = 0 for the nondegenerate alternating matrix pi of
  the arrangement: LINEAR in pi. So s(det_3 + det_3') = 4 and s(det_3 + xuv) = 3 should have proofs by pure linear algebra over F2
  (no SAT, no proof checker): for each split killer compute the space of admissible pi and show it contains no nondegenerate element.

## 6im (round 244) Lemma FO: the two det theorems are now solver-free
- LEMMA FO. Decomposition a T = sum_i (a f_2i + Q_2i+1)(a f_2i+1 + Q_2i), all 2t forms independent, K their span. (L): T = sum f_j Q_j.
  Take the f_j as variables. If sum f_j D_j = 0 in the squarefree ring then every D_j lies in (K) (compare monomials: a monomial of
  f_j D_j free of other K-variables in D_j cannot cancel). So Q_j = C_j mod (K), C_j = cofactor of f_j in T with K-variables removed.
  (S): sum_i Q_2i Q_2i+1 = 0, reduce mod (K): sum_{j<k} pi_jk C_j C_k = 0 with pi the standard symplectic matrix of the pairing; a
  basis change g of K sends pi to g pi g^T. Necessary condition: a full-rank alternating solution pi of a linear system.
- Weakening: with a single-form pair (f, -1) or dim K < 2t the missing forms contribute free quadrics, (S) mod (K) contains unknown
  quadrics, no linear test. With extra pairs beyond the basis the same. So FO decides exactly the case lambda = 2t.
- r244.py: det_3 + xuv: 98 killers, solution space of pi is 0 for every one (all 5 K1 types). det_3 + det_3': 196 killer pairs
  (15 type pairs), solution space 0 for every one. I.e. the pairwise products of forced quadrics are linearly independent mod (K).
  Control r244c.py: T = x1 y1y2 + x2 y1y3 + x3 y4y5 + x4 y4y6 gives a 2-dim solution space with a rank-4 element (correct).
- Consequence: both theorems hold without SAT. Remaining inputs: exhaustive killer enumeration (kind3) and Lemma SPLIT (hand).
- Caveat for 2 C5: lambda = 6 < 2t for t = 4, 5, so FO does not apply to the non-diagonal killers; DIAG is the FO test on the diagonal.
- Idea for next round: STRONG independence statement. If for EVERY killer K of dim lambda the products C_j C_k are independent, then
  s > lambda/2. Test which of our tensors have this property (C5 has s = lambda = 3, so it is the opposite extreme).

## 6in (round 245) first-order tests on C5: NOT enough for Theorem A; exact list of survivors
- LEMMA FO2 (hand). 2t - 1 independent forms in t pairs: the H-vectors span a hyperplane W of H, its radical is a line <h_r> in W.
  Gauge: t - 1 two-form pairs on W/rad and one pair (a f_r + R)(C_r + ...) with R a FREE quadric. (S) mod (K):
  sum over hyperbolic pairs C_a C_b + R C_r = 0 mod (K). For t = 2: C_a C_b in C_r * (quadrics) mod (K), linear in R.
  C_a C_b does not depend on the basis of the plane (squares of quadrics vanish in char 2), so the cases are (plane in K*, r*): 28.
  Necessary only: reduction mod (K) is a ring homomorphism, the K-parts of the quadrics are discarded.
- r245.py results. Control det_3: all 14 killers x 28 cases solvable (agrees with the 392 SAT instances of round 233).
  C5 dim 3: 25 of 30 killers excluded in all 28 cases; 5 SURVIVE (4 cases each): exactly the vertex covers <u_i, u_j, u_k>.
  C5 dim 4: 5500 of 7291 excluded (no rank-4 pi); 1791 SURVIVE, all containing at least two independent pure-u forms
  (classes by pure-x / pure-u counts: (0,3) 710, (0,7) 480, (0,15) 31, (1,3) 375, (1,7) 160, (3,3) 35).
- Conclusion: Theorem A is NOT solver-free by first-order tests. It stays RUP-verified (round 242). Reason: modulo vertex variables
  the forced quadrics x_e u_w degenerate, the obstruction lives in the K-parts (second order).
- Next: second-order test (mod (K)^2) on the vertex cover killer <u0, u1, u3> by hand, then as a script.

## 6io (round 246) second-order test: all dim-3 killers of C5 excluded WITHOUT SAT
- Setup (hand). K = <f_a, f_b, f_r> as variables, grade by K-degree: Q_j = Q_j0 + Q_j1 + Q_j2, T = T1 + T2 + T3.
  (L): Q_j0 = C_j; sum f_j Q_j1 = T2 (T2 nonzero when the cover contains an edge, e.g. x_0 u0 u1); sum f_j Q_j2 = T3.
  (S): degree 0: C_a C_b + R0 C_r = 0; degree 1: C_a Q_b1 + Q_a1 C_b + R0 Q_r1 + R1 C_r = 0.
  For fixed R0 the degree-1 part of (S) together with the degree-2 part of (L) is LINEAR in (Q_a1, Q_b1, Q_r1, R1): 84 unknowns.
- r246.py: the 5 vertex cover killers x 4 surviving (plane, r*) cases: the R0 space is affine of dim 5 in every case; all 32 choices
  fail the second-order system: 20 x 32 = 640 linear systems, NONE solvable.
  Control: det_3, 14 killers x 28 cases: every case and every R0 passes second order (true decompositions exist, round 233).
- With 6in: no 2-pair decomposition of C5 has a 3-dim killer, by F2 linear algebra only (30 killers: 25 first order, 5 second order).
- Left for a solver-free Theorem A: the 1791 dim-4 killers surviving first order. There the second-order system has no free quadric:
  for each arrangement (28 symplectic forms, or bases mod Sp4) with C_1 C_2 + C_3 C_4 = 0 mod (K), solve
  sum over pairs (C_j Q_k1 + Q_j1 C_k) = 0 and sum f_j Q_j1 = T2: one linear system per arrangement.

## 6ip (round 247) second order on the dim-4 killers of C5: 1706 of 1791 excluded, 85 survive
- r247.py: for each killer, every rank-4 first-order solution pi (7748 in total over the 1791 killers) is brought to Darboux form by a
  basis change of K (assert C_1 C_2 + C_3 C_4 = 0 mod (K) passes), then the linear system in Q_j1 (96 unknowns):
  (L) degree 2 sum f_j Q_j1 = T2 and (S) degree 1 C_1 Q_21 + Q_11 C_2 + C_3 Q_41 + Q_31 C_4 = 0.
- Control: T = x1(y1y2 + x3y1) + x2 y1y3 + x3 y4y5 + x4(y4y6 + x1y4), true decomposition with nonzero K-parts: survives (two bases).
- Result: second-order survivors 85 killers, classes by (pure-x, pure-u) nonzero forms: (0,7) 60, (0,15) 5, (1,7) 20.
  So every survivor contains a 3-dim space of pure vertex forms; the 5 of class (0,15) are <u_i : i != j>.
- Status of Theorem A: solver-free except for these 85 dim-4 killers (7321 killers in total, 7236 excluded by F2 linear algebra).
  The 85 need third order: (S) degree 2 = sum over pairs (C_j Q_k2 + Q_j1 Q_k1 + Q_j2 C_k), quadratic in Q_1; feasible by enumerating
  the affine second-order solution space if its dimension is small, or modulo the gauge.

## 6iq (round 248) third order on the 85 survivors: excludes NONE. Solver-free Theorem A parked at 98.8 percent
- r248.py: second-order solution spaces (affine, in Q_1) for the 255 surviving (killer, pi): dim 18 (160), 22 (80), 35 (15).
  All 85 killers are of the form (3 pure vertex forms) + one more form, e.g. <x0, u0, u2, u3>: a vertex cover killer plus a form g.
  Then C_g = 0 mod (K): the forced quadric of g vanishes, which is why the low orders are blind.
- r248b.py third order: (L)_3 and (S)_2 = sum over pairs (C_j Q_k2 + Q_j1 Q_k1 + Q_j2 C_k); Q_2 eliminated linearly (cokernel), leaving
  0 to 25 quadratic equations in the second-order parameters c; solved by exhaustive enumeration over the effective variables
  (at most 20; 3,064,412 points). Result: every one of the 255 cases is solvable (156 have no equation at all). Control passes.
- So the obstruction for these 85 killers sits in (S) of K-degree 3 and 4 (terms Q_1 Q_2 and Q_2 Q_2): no longer a linear test for fixed
  low-order data without enumerating 2^18 to 2^35 parameters. Decision: PARK. Theorem A stays RUP-verified (round 242); 7236 of 7321
  killers are excluded by linear algebra, the 85 of type (vertex cover + form) by SAT with checked proofs.
- Lesson: graded tests are strong exactly when the forced quadrics are independent modulo (K). Killers containing a smaller killer have a
  vanishing forced quadric and escape. For additivity this suggests a clean statement on SPLIT killers with independent forced quadrics:
  mixed products C_j(1) C_k(2) have bidegree (2,2) and are independent, so pi must be block diagonal (next round, Lemma FO-SPLIT).

## 6ir (round 249) LEMMA FO-SPLIT: first order is additive on split killers with independent forced quadrics
- LEMMA FO-SPLIT (hand). T = T1 + T2 on disjoint variables, 2t independent forms spanning K = K1 + K2 (split), dim K_i = m_i.
  Modulo (K) the ring is E1' (x) E2' (squarefree algebras in the remaining variables y of T1 and z of T2), and the forced quadrics are
  C(1)_j in E1'_2, C(2)_k in E2'_2 (T has no mixed monomials). The first-order equation sum pi C C = 0 splits by bidegree:
  (4,0): sum pi_jj' C(1)_j C(1)_j' = 0, (0,4): same for T2, (2,2): sum pi_jk C(1)_j (x) C(2)_k = 0.
  If the C(1)_j are independent and the C(2)_k are independent, the tensors C(1)_j (x) C(2)_k are independent, so the mixed block of pi
  is 0: pi = pi_1 + pi_2. Full rank forces m_1, m_2 EVEN and each pi_i is a full-rank first-order solution for T_i on K_i.
- Degenerate case (hand): choose bases with C(1)_1 = .. = C(1)_d1 = 0, C(2)_1 = .. = C(2)_d2 = 0 and the others independent. Then the mixed
  entry pi_jk is free iff j <= d1 or k <= d2: d1 m2 + m1 d2 - d1 d2 free mixed parameters.
- r249.py: dim-4 killers of C5 by rank of forced quadrics: rank 4: 3551, rank 3: 3705, rank 2: 35. Rank 4 AND a rank-4 pi: 851.
  200 random pairs with both sides independent: block diagonal in all. 200 random degenerate pairs: FO dimension equals the
  predicted dim1 + dim2 + 4 d1 + 4 d2 - d1 d2 in all.
- What it gives: on split killers with independent forced quadrics, first order for T1 + T2 with t pairs = first order for each part.
  What it does not give: higher orders, dependent forced quadrics (killers containing smaller killers), non-split killers.
- NEW OBSERVATION for next round (second order is also additive there): with pi block diagonal the pairs are (K1,K1) and (K2,K2).
  Restrict to the variables of T1 (set z = 0, K2 = 0): the K2-pairs become products R R' with R = C(2)(z) + (K)-terms restricted,
  so R lies in (K1), R R' in (K1)^2: they do not enter (S) in K1-degree 0 and 1. Hence T1 must pass FIRST AND SECOND order on K1 with
  m_1/2 pairs. The 85 second-order survivors of C5 all have dependent forced quadrics. If no independent dim-4 killer of C5 passes
  second order, then 2 C5 has no 4-pair decomposition on a split (4,4) killer with independent forced quadrics.

## 6is (round 250) LEMMA SO-SPLIT and a first excluded class for 2 C5 at 4 pairs
- LEMMA SO-SPLIT (hand). T1 + T2, 2t independent forms on a split killer K1 + K2, pi block diagonal (automatic when the forced quadrics
  are independent on both sides, Lemma FO-SPLIT). Then h(K1) and h(K2) are orthogonal nondegenerate subspaces of H; Darboux bases inside
  each (basis changes of K1, K2 plus Sp gauge) make every pair a K1-pair or a K2-pair. Apply rho: z -> 0, K2 -> 0 (ring homomorphism,
  rho(T) = T1). A K2-pair (a f + Q)(a f' + Q') maps to rho(Q) rho(Q'), and Q = C(2)(z) mod (K1) + (K2) gives rho(Q) in (K1). So
  a T1 = sum of K1-pairs + sum R R' with R, R' in (K1). Hence (L) holds for T1 on K1 exactly and (S) holds modulo (K1)^2:
  T1 passes the first- and second-order tests on K1 with dim K1 / 2 pairs. Same for T2.
- r250.py, dim-4 killers of C5 by (rank of forced quadrics, first order, second order):
  rank 4: 2700 fail FO, 851 pass FO and ALL 851 fail SO. rank 3: 2800 fail FO, 825 fail SO, 80 pass. rank 2: 30 fail SO, 5 pass.
  All 30 dim-3 killers have independent forced quadrics (rank 3).
- PROPOSITION (solver-free): 2 C5 has no 4-pair decomposition on a split killer K1 + K2 of type (4,4) with independent forced quadrics
  on both sides (3551 x 3551 killer pairs). More generally none with block diagonal pi unless both K_i are among the 85.
- Remaining for s(2 C5) >= 5 (t = 4, killer dim 6, 7, 8): (i) split (4,4) with a dependent side (3740 killers have rank <= 3) and
  non block diagonal pi; (ii) split (3,5), (5,3): by FO-SPLIT parity excluded whenever the dim-5 side has independent forced quadrics
  (dim-3 side always has): needs the list of dim-5 killers of C5; (iii) non-split killers of dim 8 (SPLIT: graphs of isomorphisms);
  (iv) killers of dim 6 and 7 (free quadrics, not a linear test).

## 6it (round 251) split (3,5) killers of 2 C5 at 4 pairs: 99.7 percent excluded at first order
- sat/kind3 10 5: C5 has exactly 384,851 killers of dim 5 (of 109,221,651 subspaces; saved r251_C5_k5.txt; every one re-checked in
  python by the substitution assert in forced()).
- Hand (degenerate FO-SPLIT, rank condition). Basis of K_i = N_i + Rel_i with vanishing forced quadrics on Rel_i (d_i of them) and
  independent ones on N_i. pi restricted to N_1 + N_2 is block diagonal pi_N1 + pi_N2, each a first-order solution on the N-quadrics;
  everything touching Rel is free. N_1 + N_2 has codimension d_1 + d_2 in the nondegenerate space, so its radical has dim <= d_1 + d_2:
  NECESSARY: corank(pi_N1) + corank(pi_N2) <= d_1 + d_2.
- r251.py: all 30 dim-3 killers: d = 0 and the three products of forced quadrics are independent, so pi_1 = 0, corank 3.
  dim-5 killers by (d2, least corank of pi_N): (0,1) 113408, (1,0) 148752, (1,2) 36320, (2,1) 60930, (2,3) 21760, (3,0) 1030,
  (3,2) 2600, (4,1) 50, (5,0) 1.
  Condition 3 + corank_N <= d2 holds only for (3,0), (4,1), (5,0): 1081 killers of 384,851.
- PROPOSITION (solver-free): a 4-pair decomposition of 2 C5 on a split killer of type (3,5) needs the 5-side among 1081 special killers
  (at least 3 vanishing forced quadrics). 30 x 383,770 = 11,513,100 pairs excluded, 32,430 left (times 2 for (5,3)).

## 6iu (round 252) split (4,4) killers with a dependent side: first-order count, and a CORRECTION of the planned hand argument
- r252.py: dim-4 killers of C5 by (d = vanishing forced quadrics, least corank of pi_N): (0,0) 851, (0,2) 2700, (1,1) 905, (1,3) 2800,
  (2,0) 5, (2,2) 30. Ordered pairs (53,158,681): rank condition corank1 + corank2 <= d1 + d2 passes for
  both independent 724,201 (= 851^2, all excluded by SO-SPLIT), one dependent 1,626,880, both dependent 911,600.
  After first order + SO-SPLIT: 2,538,480 pairs left (4.8 percent).
- Correction of the sketch in the round-252 plan (the shear goes the other way). If h(K1) is nondegenerate in H, write
  h(f) = w_f + v_f for f in K2 (w_f in the complement W = h(K1)^perp, v_f in h(K1)). Then the pairs in h(K1) carry forms
  f_j + l_j with l_j in K2 (supported on Rel2 at first order), and the W-pairs carry forms purely in K2.
  Restriction rho_1 (z -> 0, K2 -> 0): the W-pairs become FORMLESS products R_f R_f' with R_f = D_f mod (K1), D_f = sum_j c_jf C(1)_j
  in the span of the forced quadrics of T1 (NOT in (K1) unless c = 0). So for T1 on K1:
  (L) is exact and unchanged (formless pairs do not enter (L)); (S)_0: C_1 C_2 + C_3 C_4 = sum D_f D_f';
  (S)_1: sum_{K1 pairs} (C_j Q_k1 + Q_j1 C_k) lies in span(C(1)) * (K1 y) (terms D_f R_f'1).
  So second order survives only in a RELAXED form: (L)_2 exact and (S)_1 modulo span(C(1)) * (K1-linear quadrics). Not vacuous, linear.
- Status: mixed (4,4) class not closed. Next: the relaxed second-order test per dim-4 killer and arrangement.

## 6iv (round 253) the relaxed second-order test is VACUOUS (hand, no computation needed). One-sided restriction is dead for mixed killers
- (S)_1 = C_1 Q_21 + Q_11 C_2 + C_3 Q_41 + Q_31 C_4 lies in span(C) * (K1 y) by its very form, so modulo span(C) * (K1 y) it is 0;
  (L)_2 alone is always solvable (T_2 lies in (K1)^2). So the weakest relaxed test passes for every killer.
- The refined version (S = span of the D_i) is also vacuous: D_i = C_i solves (S)_0 identically and gives S = span(C).
- Structural reason (worth remembering): T1 with its form pairs on K1 plus as many FORMLESS pairs always decomposes:
  a T1 = sum (a f_j + Q_k)(a f_k + Q_j) + sum Q_j Q_k, the formless products cancel (S). So no test that looks at T1 alone can exclude
  a mixed decomposition; the constraint is the COUPLING: the formless quadrics of side 1 are the form-pair quadrics of side 2.
- Consequence: the 2,538,480 remaining (4,4) pairs need a joint argument (pi has free entries against Rel; second order is linear only
  for fixed pi: about 2^(4 d) systems of 768 unknowns per pair): not feasible by enumeration. Line stopped.
- Next target instead: killers of dim 6 = split (3,3) (900 pairs, all forced quadrics independent, all pairwise products inside a side
  independent): 6 forms in 4 pairs, h(K) of dim 6 in H = F2^8 has radical of dim 0 or 2.
  Radical 0: one formless pair: sum_{3 pairs} C C' = R_1 R_2 mod (K) (a pi-combination of products must be a PRODUCT of two quadrics).
  Radical 2: sum_{2 pairs} C C' + R_1 C_r1 + R_2 C_r2 = 0 mod (K), linear in R.

## 6iw (round 254) killers of dim 6 for 2 C5 at 4 pairs: all split (3,3); radical-2 case excluded at first order except cover x cover
- All dim-6 killers of 2 C5 are split (3,3) [uses Lemma SPLIT]: a diagonal part of dim e identifies reduced cubics in e variables;
  e <= 2: the cubic is 0, both parts are killers, dim >= 6 + e; e = 3: lambda <= k_i + 1 forces k_1, k_2 >= 2, total >= 7;
  e = 4: k_1 = k_2 = 1 and C5 modulo one form would have <= 4 essential variables, but r254.py: C5 modulo any of the 1023 forms has
  7 (5 forms), 8 (15) or 9 (1003) essential variables; e >= 5 impossible likewise. So K = K1 + K2, 30 x 30 = 900 pairs.
- 6 independent forms in 4 pairs: h(K) has dim 6 in H = F2^8, radical of dim 0 or 2.
- RADICAL 2 (hand reduction): the condition modulo (K) is P(pi) in ideal(U), where U is a 2-dim subspace of span(C) (the quadrics dual
  to the radical) and pi is a nondegenerate alternating form on span(C)/U (products modulo ideal(U) only depend on classes mod U).
  So per killer pair: 651 subspaces U, each a linear problem (6 unknowns). No dependence on the choice of complement.
- r254.py, all 15 unordered pairs of dihedral representatives (5 reps of dim-3 killers), all 651 U each: an admissible rank-4 pi exists
  ONLY for (vertex cover, vertex cover), and there for exactly one U (one forced quadric from each side: the two halves each look like
  the FO2-passing configuration of round 245).
  PROPOSITION (solver-free, first order): a 4-pair decomposition of 2 C5 with a 6-dim killer and radical 2 needs K1, K2 both vertex
  covers (25 of 900 pairs), with U unique.
- RADICAL 0 (one formless pair): P(pi) = R_1 R_2 mod (K), pi nondegenerate on all 6 forced quadrics. Bidegree (4,0): sum pi c c = R_1^(2,0) R_2^(2,0).
  Not linear; open for all 900 pairs.

## 6ix (round 255) RADICAL-2 case on 6-dim killers CLOSED (hand decoupling + round 246)
- r255.py, K1 = K2 = <u0,u1,u3>: forced quadrics c_1, c_2, c_3 (resp. e_1, e_2, e_3). The unique U is <c_1 + c_2, e_1 + e_2> =: <c_r, e_r>
  (one quadric per side); the pi-solution space on span(C)/U has dim 2 and its only rank-4 element is BLOCK DIAGONAL: c_a c_b + e_a e_b.
- Hand decoupling. General adapted basis: C'_1 = c_a + al_1, C'_2 = c_b + al_2, C'_3 = e_a + al_3, C'_4 = e_b + al_4, C'_5 = c_r, C'_6 = e_r,
  al_i = p_i c_r + q_i e_r; dual forms f_a, f_b, f_a', f_b', f_5 = f_r + sum p_i f_i, f_6 = f_r' + sum q_i f_i.
  Pairs (a f_1 + Q_2)(a f_2 + Q_1) + (a f_3 + Q_4)(a f_4 + Q_3) + (a f_5 + R_1) Q_5 + (a f_6 + R_2) Q_6.
  (S)_0, bidegree (2,2): e_r (x) [q_2 c_a + q_1 c_b + R_20^(2,0)] + c_r (x) [p_4 e_a + p_3 e_b + R_10^(0,2)] = kappa c_r e_r, hence
  G := R_20^(2,0) = q_2 c_a + q_1 c_b + mu c_r (rank-one tensors).
  Side-1 component (pure y, K1-degree as graded) of (L)_2 and (S)_1, with W := (K1 y)-part of Q_61, g_r := f_r + p_1 f_a + p_2 f_b:
  (L)_2: f_a Q_11 + f_b Q_21 + g_r Q_51 + (q_1 f_a + q_2 f_b) W = T1_2
  (S)_1: C'_1 Q_21 + Q_11 C'_2 + R_10^(2,0) Q_51 + R_11 c_r + G W + c_r (p_3 Q_41 + p_4 Q_31) = 0  (y-parts of C').
  Substituting Q_11 + q_1 W, Q_21 + q_2 W turns this into exactly the round-246 system for T1 on K1 in the basis (f_a, f_b, g_r)
  (all c_r-multiples absorbed by R_11; (S)_0 bidegree (4,0) is the side-1 first-order equation). Round 246: unsolvable for every
  vertex cover, every basis case and every R_0 (640 systems). Contradiction.
- PROPOSITION: 2 C5 has no 4-pair decomposition with a 6-dim killer whose h-image has a 2-dim radical.
  Inputs: Lemma SPLIT, killer enumeration, r254 (first order, exhaustive), r246 (second order), the hand decoupling above.
  CAVEAT: the decoupling is hand-only, not machine-checked jointly. A joint numeric confirmation is a cheap follow-up worth doing.
- Left on dim 6: radical 0: P(pi) = R_1 R_2 mod (K) with pi nondegenerate 6 x 6. Bidegree form with a_i = R_i^(2,0), m_i = R_i^(1,1),
  b_i = R_i^(0,2): (4,0) pi_11(c,c) = a_1 a_2; (3,1) a_1 m_2 + m_1 a_2 = 0; (2,2) pi_12(c,e) = a_1 b_2 + b_1 a_2 + m_1 m_2;
  (1,3) m_1 b_2 + b_1 m_2 = 0; (0,4) pi_22(e,e) = b_1 b_2.

## 6iy (round 256) radical 0: the (4,0) equation gives NOTHING (my oversight), plan changed to a small first-order SAT instance
- sat/fact.c (exhaustive over a_1 in 2^21) + r256.py: for all 5 reps of dim-3 killers and all 7 nonzero pi_11 the quartic pi_11(c,c)
  factors as a_1 a_2 (9189 to 52983 choices of a_1; 216 in the sparsest cases).
- This was predictable by hand and I should have seen it before computing: a 3 x 3 alternating matrix has rank <= 2, so
  pi_11(c,c) = (alpha)(alpha') with alpha, alpha' in span(c). No restriction on pi_11.
- Hand (i): pi = [[A, B], [B^T, D]] nondegenerate: if A = 0 then B is invertible; if A, D both nonzero rank(B) >= 1 suffices
  (example: hyperbolic planes in each side plus one mixed pair).
- Hand remark: if R_1, R_2 lie in span(C) then P(pi) = R_1 R_2 forces pi = R_1 wedge R_2 of rank 2. So radical 0 needs R_i outside
  span(C): the question is whether a rank-6 combination of products of forced quadrics can be a product of two arbitrary quadrics
  modulo (K). (2,2)-part: a_1 (x) b_2 + a_2 (x) b_1 + (second compound of the (1,1)-matrices M^1, M^2): no cheap rank bound.
- Plan: first-order radical-0 is a SMALL polynomial system: unknowns pi (15), R_1, R_2 (91 coefficients each in the 14 free variables),
  1001 quartic monomial equations each with at most 6 product terms, plus Pf(pi) = 1. Encode as CNF once per representative pair
  (15 unordered pairs of reps), solve with sat/cdclp and check the proof with sat/rup. Not solver-free, but tiny and checkable.

## 6iz (round 257) radical 0 as SAT: too hard for the own solver, but a LINEAR handle found (annihilator test)
- r257.py: CNF encoder for P(pi) = R_1 R_2 mod (K) with Pf(pi) = 1 (7226 variables, about 34,000 clauses). Controls: forced rank-2 pi
  -> SAT, model verified exactly; one fixed rank-6 pi (pair cover x cover) -> UNSAT after 164,418 conflicts (25.7 s).
  The 8 pairs tried with free pi: all UNKNOWN at the 60 s limit (about 350,000 conflicts each). XOR-heavy, bad for plain CDCL.
- New handle (hand, two lines): in the squarefree ring over F2 every quadric has square 0, so P = R_1 R_2 implies R_1 P = R_2 P = 0.
  And P(pi) != 0 for pi != 0 (the 15 products of forced quadrics are independent on split (3,3) killers). So R_1, R_2 are two nonzero
  elements of Ann_2(P(pi)) = {quadrics R : R P = 0}, a LINEAR space computable for each pi.
- r257b.py probes: dim Ann_2(P) = 4, 2, 0, 4 on four (pair, pi) samples: tiny. So radical 0 can be decided EXHAUSTIVELY and solver-free:
  for each rep pair (15) and each nondegenerate pi (13888): compute Ann_2, enumerate R_1, R_2 in it (at most 2^(2 dim)), test R_1 R_2 = P.

## 6ja (round 258) RADICAL 0 CLOSED solver-free: no 4-pair decomposition of 2 C5 has a 6-dim killer
- Lemma ANN (hand): in the squarefree F2 ring R^2 = 0 for every quadric R, so P = R_1 R_2 implies R_1 P = R_2 P = 0. P(pi) != 0 for
  pi != 0 because the 15 pairwise products of the forced quadrics are linearly independent (checked for all 15 rep pairs).
- r258.py: all 15 unordered pairs of dihedral reps of dim-3 killers x all 13888 nondegenerate alternating pi (208,320 cases):
  Ann_2(P(pi)) has dim 0 in 174,808 cases... per pair histograms: (3,3): 0: 9304, 1: 2896, 2: 1320, 3: 48, 4: 272, 5: 32, 7: 16;
  (0,3),(1,3),(2,3): 0: 12160, 1: 1344, 2: 288, 4: 96; (3,4): 0: 10200, 1: 2640, 2: 856, 3: 16, 4: 160, 5: 16;
  (0,0),(0,1),(0,2),(1,1),(1,2),(2,2): all 13888 have dim 0; (0,4),(1,4),(2,4): 0: 12352, 1: 1344, 2: 144, 4: 48;
  (4,4): 0: 10728, 1: 2496, 2: 552, 3: 16, 4: 96.
  Whenever dim >= 2 all pairs R_1, R_2 in Ann_2 were tested exactly: NO factorization P(pi) = R_1 R_2 in any case.
- Checks: 3 planted products recovered; fast pipeline equals direct Ann_2 computation on 300 random pi; the case (3,3), pi = 01|23|45
  agrees with r257b (dim 4) and with the SAT verdict UNSAT of round 257. Total run time 16 s.
- PROPOSITION (solver-free at first order): no 4-pair decomposition of 2 C5 on a 6-dim killer with radical 0.
  With round 255 (radical 2; hand decoupling + round 246): NO 4-PAIR DECOMPOSITION OF 2 C5 HAS A 6-DIM KILLER.
  Inputs: Lemma SPLIT, killer enumeration, C5 mod one form has >= 7 essential variables, r254/r255/r246, r258; the hand decoupling of
  round 255 is the only step not machine-checked.
- Next: killers of dim 7: h(K) has dim 7 in F2^8, radical exactly 1: three two-form pairs and one pair (f_r, free R):
  P(pi) + R C_r = 0 mod (K): LINEAR in (pi, R) for fixed C_r, and by Lemma ANN-type argument C_r P(pi) = 0 is necessary.

## 6jb (round 259) dim-7 killers of 2 C5 at 4 pairs: shapes, and split (3,4) at first order solved BY HAND (95.8 percent excluded)
- Shapes (Lemma SPLIT): split (3,4), (4,3); NS1 = (3,3,1): K1 + K2 + one diagonal form; NS3 = (2,2,3): r259.py (a): of the 174,251
  2-dim subspaces, C5 modulo the subspace has 3 essential variables for exactly 5 (two non-adjacent vertices <u_i, u_j>, leaving
  the monomial of the opposite edge), else >= 5. So NS3 exists: K1' + K2' + three diagonal forms identifying xuv with x'u'v'.
- Split (3,4), 7 independent forms: radical of h(K) is 1-dim; condition P(pi) + R C(u) = 0 mod (K), u in D = D1 + D2 (dual space, dims
  3 + 4), pi a nondegenerate bivector on D/u. HAND, by bidegree with R = a + m + b (c injective on D1 with independent products;
  e on D2 with kernel Rel2 of dim d2; N2 = first-order solution space of T2 on K2):
  Case A (u1 != 0, e(u2) != 0): a = c(alpha), b = e(beta) (components outside span(c), span(e) vanish), pi_11 = alpha ^ u1,
    pi_12 = u1 ^ beta + alpha ^ u2 mod D1 ^ Rel2, and modulo u ^ D: pi = sigma' + x1 ^ r1 + x2 ^ r2 with sigma' in N2, r_i in Rel2,
    x_i a basis of D1/u1. Rank 6 needs r1, r2 independent (d2 = 2) and sigma' nonzero modulo Rel2: e(n1) e(n2) = 0: class (2,0).
  Case B (u1 != 0, e(u2) = 0): pi = tau + sigma' + rho, tau in Lambda^2(D1/u1) nonzero only if K1 is a vertex cover with u1 its FO2
    direction (round 245); rank 6 then needs sigma' of rank 4 on D2: K2 among the 1791 first-order-passing dim-4 killers
    (classes (0,0), (1,1), (2,0), (2,2)); with tau = 0 back to the condition of case A.
  Case C (u1 = 0): pi_11 = 0 and pi = pi_22 + rho, rho in D1 ^ Rel2: needs d2 >= 3: impossible.
  RESULT: first-order survivors are exactly (cover K1, K2 in the 1791) and (any K1, K2 in class (2,0) = the 5 four-vertex killers):
  5 x 1791 + 30 x 5 - 25 = 9080 of 218,730 pairs.
- r259.py (b), direct computation over all 127 u on 36 sampled pairs (3 per class x cover/non-cover): agrees with the hand
  classification in all 36 (survive: cover with (0,0), (1,1), (2,0), (2,2); non-cover with (2,0) only).

## 6jc (round 260) round-255 decoupling MACHINE-CHECKED; class B closes only without cross shears; scoreboard for t = 4
- r260.py part 1: exact polynomial evaluation with random values for ALL unknowns (Q_j1, R_10, R_11, R_20 with its (2,0)-part forced
  to G, R_21) and random shears p, q, mu: the side-1 components of the joint (L)_2 and (S)_1 equal the formulas of NOTES 6ix
  (with X = R_11 + p_3 Q_41 + p_4 Q_31 + (mu + q_2 p_1 + q_1 p_2) W as the c_r-multiple) in 200 of 200 trials.
  Part 1b: for all 256 shear patterns the (2,2)-part of (S)_0 has solutions exactly with G in q_2 c_a + q_1 c_b + <c_r>.
  => the caveat on the round-255 proposition is removed: NO 4-pair decomposition of 2 C5 has a 6-dim killer (solver-free).
- Part 2, class B of round 259 (cover K1 with radical direction on side 1, K2 with two hyperbolic pairs). Hand: a Darboux dual basis
  delta_1 = x_1 + r_2, delta_2 = x_2 + r_1 (r_i in Rel2) leaves all forced quadrics unchanged but shears the K2-FORMS by K1-forms:
  F_j = f_j'' + r_2(f_j'') f_a + r_1(f_j'') f_b. Side-1 component: (S)_1 unchanged, (L)_2 gains lambda_j W_j with lambda_j in <f_a, f_b>,
  W_j arbitrary. Test: round-246 system with (L)_2 relaxed modulo (f_a, f_b)(K1 y): ALL 640 systems become solvable. So with cross
  shears (rho != 0, needs Rel2 != 0) the one-sided test is vacuous (coupling principle again); without (K2 independent: rho = 0 and
  u_2 = 0 forced) the K2-pairs contribute nothing to the side-1 component and round 246 applies.
  RESULT: (cover, K2 in class (0,0)): 5 x 851 pairs EXCLUDED at second order. Left on dim-7 split (3,4): cover x 940 dependent
  FO-passing killers (4700) + 25 non-covers x 5 four-vertex killers (125) = 4825 of 218,730.
- Structural remark (hand): a vanishing forced quadric in dual direction r means the hyperplane ker(r) of K is itself a killer
  (T = sum_{j != r} f_j C_j + (K)^2-terms and every (K)^2 monomial contains some f_j, j != r since f_r^2 = 0). So 'dependent' =
  'contains a killer hyperplane'. ALL remaining cases at t = 4 are of this kind.
- SCOREBOARD, 4-pair decompositions of 2 C5 by killer:
  dim 6 (900 pairs): CLOSED.
  dim 7 split (3,4)+(4,3): 218,730 pairs each way; 4825 left (all with a dependent 4-side). Non-split NS1 (3,3,1), NS3 (2,2,3): untreated.
  dim 8 split (4,4): 53,158,681 ordered pairs; 2,538,480 left (dependent side). Split (3,5): 11,545,530; 32,430 left. Non-split: untreated.

## 6jd (round 261, hand only) killers containing a killer hyperplane: specialization gives nothing; LEMMA HYP (first order relative to K')
- Setting: K = K' + <g>, K' a killer of T, coordinates with g and a basis f_j of K' as variables.
- (1) Gauge. In E every element u = a f + Q has u^2 = 0, so u v = u (v + u): the transvection replaces (f_s, Q_g) by (f_s + f_g, Q_g + Q_s).
  This is just a change of basis of K; it cannot make Q_g vanish. Nothing.
- (2) Specialization g -> 0 turns the pair of g into a single-form pair (or a formless pair if g is the radical form) and gives a
  decomposition of T|_{g=0} on K' with the same number of pairs. But its graded tests live in E/((K')^k + (g)), and
  (K)^2 = (K')^2 + g (K') is contained in (K')^2 + (g): every test after specialization is a quotient of the K-graded test of the same
  order for the original problem. At first order it is literally the same ring E/(K). So specialization can never exclude more than
  the graded analysis already does. Nothing new; and T|_{g=0} is cheaper anyway (C5 minus an edge or a vertex is a path).
- (3) What does help: grade by K' instead of K (keep g as a free variable). (K)^2 is contained in (K'), so this is a piece of the
  K-second order, but a LINEAR and small one, and it is a JOINT test (no one-sided restriction, shears included automatically):
  LEMMA HYP. Write C'_j for the forced quadrics of T on K' (they may contain g). In any decomposition whose forms are the basis
  (f_j, g) of K:  Q_g = g l mod (K'),  Q_j = C'_j + g n_j mod (K')  with linear forms l, n_j in the free variables, and
  Q_g = g l + sum_j f_j n_j modulo (K')^2 (the same n_j).
  Proof: (L) in K'-degree 0: g Q_g = 0 mod (K'), so Q_g in (g) + (K'). (L) in K'-degree 1: T_(1) = sum_j f_j Q_j^(0) + g Q_g^(1),
  Q_g^(1) = sum f_j n_j, hence Q_j^(0) = C'_j + g n_j.
  Then (S) modulo (K') reads: sum over pairs inside K' of (C'_j + g n_j)(C'_k + g n_k) + [pair (g, s)]: g l C'_s + radical terms = 0,
  and since g^2 = 0 it is LINEAR in (n_j, l): sum C'_j C'_k + g (n_j C'_k + C'_j n_k) + g l C'_s + ...
  For a radical pair (a f_r + R) Q_r the term R^(0) (C'_r + g n_r) is bilinear in (R, n_r) but R^(0) modulo g is fixed by the g-free part.
- Use: every remaining case at t = 4 has such a g. HYP is the cheapest joint test that sees beyond E/(K).

## 6je (round 262, hand) HYP can never beat the K-second-order test; the planned validation is decided without computing
- (K)^2 = (K')^2 + g (K') lies in (K') and (K)^3 lies in (K')^2. So any solution of the K-graded second-order system ((L) mod (K)^3,
  (S) mod (K)^2) projects to a solution of the HYP system ((L) mod (K')^2, (S) mod (K')). HYP passes whenever second order passes.
- The 85 dim-4 killers of C5 pass second AND third order (rounds 247, 248), hence they all pass HYP. The round-262 experiment would
  have returned '0 of 85 excluded'; not run. My 45 percent estimate was wrong and avoidable: the inclusion is two lines.
- What HYP is good for: only as a cheaper joint filter (fewer unknowns than joint second order). It is not a new source of exclusions.
- Where the real obstruction sits (from round 248): for killers of type (smaller killer) + (form), the contradiction appears only in
  (S) of K-degree 3 and 4, i.e. in the full nonlinear system. For C5 those 85 cases were settled by SAT (260 real conflict proofs,
  RUP-checked). The same must be expected for every remaining case of 2 C5 at t = 4.
- Honest status of the method: graded linear algebra removes 95 to 100 percent of each class but the residue (one structural family:
  a side containing a killer hyperplane) needs nonlinear solving. Residue sizes: 4825 + 32,430 + 2,538,480 split pairs plus non-split.

## 6jf (round 263) feasibility probe on the smallest residual class: instances are EASY (1 s) but NUMEROUS
- Class: dim-7 split, K1 a non-cover dim-3 killer (reps 0, 1, 2, 4 of r256.py), K2 = <u0,u1,u2,u3> (four-vertex), 4 pairs =
  three two-form pairs + (radical form, free quadric). r263.py: from each first-order admissible (u, rank-6 pi) build the adapted basis
  of K (Darboux dual basis delta = V^{-T} cb, forms = rows of Dm^{-T}; the lift of delta modulo u is a gauge choice: h_i -> h_i + eps h_r)
  and one exact instance for sat/cdcl8 (n = 20, slots 0..6 and -1).
- Count: 21,504 admissible (u, pi) per representative pair (112 directions u x 192 pi each), for each of the 4 reps.
- Probe: 5 random instances per rep, limit 20 s: 20 of 20 UNSAT, about 1 s each (no timeouts). So unlike the free-pi first-order
  SAT instance of round 257, instances with a FIXED arrangement are easy for the own solver even at n = 20.
- Cost estimate, brute force: this class 4 x 21,504 = 86,016 instances, about 24 h of solver time (about 180 heartbeat rounds).
  The other residual classes are 40 to 20,000 times larger: not feasible by plain enumeration of arrangements.
- Needed: orbit reduction of (u, pi) under the stabilizer of (K1, K2) in the FULL symmetry group of T (not only dihedral: the edge
  shears x_e -> x_e + alpha u_v + beta u_w fix T_G since u^2 = 0; 4^5 = 1024 per copy), or an encoding with pi left free.

## 6jg (round 264) orbit reduction is weak: 21,504 -> 5,504 arrangements per representative pair
- r264.py: symmetry group of T_C5 generated by the dihedral permutations and the 10 edge shears x_e -> x_e + u_v (each verified to fix
  T by substitution): order 10,240 per copy (= 10 x 4^5).
- Stabilizer of K1 = <x0, u2, u4> has image of order 2 in GL(K1); stabilizer of K2 = <u0,u1,u2,u3> has image of order 2 in GL(K2)
  (most of the stabilizer acts trivially on the killer).
- Action on (u, B) (B = bivector on D modulo u ^ D, canonical form: row of the lowest bit of u cleared): u -> A u, B -> A B A^T with A the
  matrix of the symmetry on the basis of K. The admissible set is invariant (closure check passed). Orbits: 5,504.
- So this class needs 4 x 5,504 = 22,016 instances of about 1 s: about 6 h of solver time (about 45 rounds). The larger classes are out
  of reach this way. Enumerating arrangements is not the route to s(2 C5) >= 5 with the own solver.
- Remaining cheap idea before stopping: for a FIXED arrangement the joint second-order system is linear except for the degree-0 part
  R_0 of the free quadric; measure the dimension of the R_0 space on this class; if small, the class closes by linear algebra.

## 6jh (round 265) relaxed JOINT second-order test: excludes every sampled arrangement of the residual class; exhaustive run started
- Test (necessary, linear, joint; r265.py joint()): adapted coordinates (forms = variables 0..6, pairs (0,1),(2,3),(4,5), radical 6).
  (S)_0 gives one particular R_0p and N = Ann_2(C_6) (dim d0); unknowns Q_j1 (7 x 91), R_1 (91); equations (L)_2 and (S)_1 with
  the bilinear term R_0 Q_61 linearized as R_0p Q_61 + span(N_i * (k m)).
- Control: a planted true decomposition of this shape passes (d0 = 23).
- 30 random admissible (u, pi) of the class K1 = <x0,u2,u4>, K2 = <u0,u1,u2,u3>: ALL FAIL; d0 = 1 (22 cases), 5 (6), 23 (2).
  My hand guess 'd0 >= 20 typically' was wrong: C(u) usually has a 1-dim quadric annihilator.
- Exhaustive run over the 5,504 orbit representatives of rep 0 (r265b.py, progress in r265_rep0.json): 286 done, 286 FAIL,
  1.05 s per case. To do: the remaining 5,218 of rep 0 and reps 1, 2, 4 (about 6 h single-threaded; parallelize / speed up).
- Meaning: on this class the obstruction IS visible at second order once the test is JOINT (the one-sided versions were vacuous).

## 6ji (round 266) FAST joint second-order test (1 ms per arrangement); first residual class CLOSED by linear algebra
- Hand: fixed coordinates with the basis g_1..g_7 of K as variables, C_k forced quadrics. For an arrangement F = M g:
  C'_j = C(delta_j), Q'_j1 = Qt(delta_j) with Qt = M^T Q' and delta_j the rows of M^{-T}; (L)_2 becomes sum_k g_k Qt_k = T_2, the SAME for
  all arrangements, with solutions Qt = Qt^p + (Qt_k = sum_l g_l s_kl, s symmetric matrix of linear forms, diagonal free);
  (S)_1 = sum_l D_l Qt_l + R_1 C(u) + relaxation, D_l := sum_a B_al C_a + u_l R_0p (B = lifted bivector, R_0p from (S)_0).
  Component along g_j:  sum_k s_jk D_k = tau_j  modulo (C(u), Ann_2(C(u))) * (linear forms),  s symmetric 7 x 7.
  So the test is a small symmetric linear-syzygy problem: 364 unknown coefficients plus ideal generators.
- r266.py: agrees with r265.joint on 40 of 40 random cases (all FAIL); 0.001 s versus 1.15 s per case. Controls (r266c.py): planted
  true decomposition passes; a wrong arrangement of it is rejected at (S)_0.
- Exhaustive: K1 in the 4 non-cover reps, K2 = <u0,u1,u2,u3>: all 5,504 orbit representatives AND, independently of the orbit
  reduction, all 21,504 admissible (u, pi) per rep: 86,016 of 86,016 FAIL.
- PROPOSITION (solver-free): 2 C5 has no 4-pair decomposition on a split 7-dim killer K1 + K2 with K1 a non-cover 3-dim killer and
  K2 a four-vertex killer (125 pairs; and the mirror (4,3)). Left on dim-7 split: cover x 940 dependent FO-passing dim-4 killers.
- The method is general: (first-order admissible (u, B)) -> (S)_0 -> symmetric syzygy test. 1 ms per arrangement makes the larger
  classes reachable: cover x 940 (4700 pairs, by symmetry 940 reps), then dim 8.

## 6jj (round 267) dim-7 split, cover x dependent dim-4 killers: 407 of 940 pairs done, every arrangement fails joint second order
- r267.py (streaming admissible arrangements, u with u1 = 0 skipped by case C of round 259; two shards in parallel, progress files
  r267_progress_0/1.json): K1 = <u0,u1,u3>, K2 over the 940 dim-4 killers of classes (1,1), (2,0), (2,2).
- Done: 407 pairs, 18,848 first-order admissible (u, pi), ALL FAIL the joint second-order test; no passing arrangement, none too big.
  Admissible arrangements per pair: [(32, 379), (96, 22), (768, 6)] (count: number of pairs).
- To do: the remaining 533 pairs (one more round at about 1 s per pair on 2 cores).

## 6jk (round 268) dim-7 split (3,4) CLOSED at 4 pairs; re-read of the first-order hand proof; plan for the non-split dim-7 killers
- r267.py finished: K1 = <u0,u1,u3> x all 940 dim-4 killers of classes (1,1), (2,0), (2,2): 178,400 first-order admissible (u, pi)
  (per pair: 32 (780 pairs), 96 (110), 224 (13), 768 (30), 23,296 (5)... the four-vertex killers), ALL FAIL the joint second-order test.
- PROPOSITION: 2 C5 has no 4-pair decomposition on a split 7-dim killer (types (3,4) and (4,3)).
  Proof structure: first order (round 259, hand cases A, B, C; checked by direct computation on 36 sampled pairs) leaves
  (cover, 1791 FO-passing) and (any, four-vertex); second order: cover x 851 independent (round 260, block-diagonal argument + round 246),
  non-cover x four-vertex (round 266: 86,016 arrangements), cover x 940 dependent (this run: 178,400 arrangements; computed, not by hand).
- Re-read of round 259 (requested): Case A: the (2,2) equation pi_12(c,e) = c(u1) (x) b + a (x) e(u2) with c(u1) != 0, e(u2) != 0 forces
  a in span(c), b in span(e) (components in complements vanish separately): fine. m (the (1,1)-part of R) enters only (3,1), (1,3): fine.
  Case B with u2 in Rel2 nonzero: C(u) = c(u1); pi = tau' + u1^alpha' + u1^beta + sigma + rho; modulo u ^ D, u1 ^ w = u2 ^ w, and since
  u2 lies in Rel2 these terms fall into D1 ^ Rel2 and N2: same normal form pi = tau x1^x2 + sigma' + x1^r1 + x2^r2. Rank 6 iff
  (tau != 0 and N2 contains a rank-4 element) or (r1, r2 independent and sigma' != 0 mod Rel2). No gap found.
  Remaining weakness: the exclusion of the OTHER 209,650 pairs rests on this hand proof + 36 samples, not on exhaustive computation.
- Non-split dim-7 killers. NS1 = K1 + K2 + <x + y>, x in V1/K1, y in V2/K2 both nonzero: 30 x 30 x 127 x 127 = 14.5 million killers,
  242,000 up to dihedral x dihedral x swap (15 rep pairs). Modulo (K) the two sides SHARE one variable (x = y), so the bidegree
  arguments of rounds 249-259 do not apply: first order must be computed. Generic first-order solver: unknown alternating B on D (21)
  and R (78): sum B_kl C_k C_l + R C(u) = 0, B modulo u ^ D of rank 6: about 0.25 s per killer when optimized: 17 h for all.
  So: SAMPLE first (300 random NS1 killers) to see how often first order has any solution and look for the pattern; then decide.
  NS3 = (2,2,3): 5 x 5 x 6 identifications x extensions: small, after NS1.

## 6jl (round 269) generic pipeline for 7-dim killers validated; random non-split (3,3,1) killers die at FIRST order
- r269.py class Gen: any 7 independent forms spanning a killer -> forced quadrics, generic first order (unknown alternating B (21) and
  R (78) for each of the 127 directions u; solutions modulo u ^ D; rank 6) -> joint second-order test (r266 logic).
- Validation: split case K1 = <x0,u2,u4>, K2 = <u0,u1,u2,u3>: 21,504 admissible, all FAIL (identical to round 266, obtained without
  the split-specific code). Planted control: the true arrangement is found at first order and passes second order.
- Sample: 195 random NS1 killers K1 + K2 + <x + y> (K_i random dim-3 killers, x, y random outside K_i): ALL have ZERO first-order
  admissible arrangements. 1.98 s per killer.
- Hand (why, and where survivors can be): put the shared variable w = x = y to 0: a first-order solution on K maps to a first-order
  solution for the SPLIT killer (K1 + x) + (K2 + y) restricted to a 7-dim dual space in which the direction of x + y has zero quadric.
  The quadrics c^0, e^0 are the forced quadrics of the dim-4 killers K1' = K1 + <x>, K2' = K2 + <y>. By the rank condition of round 251
  a rank-6 solution needs small coranks on both sides: K1' and K2' must both be among the 940 dependent first-order-passing dim-4
  killers (classes (1,1), (2,0), (2,2)); generic x, y give class (1,3) and are excluded. (Heuristic statement of the necessary
  condition; exact form to be derived.)
- So the NS1 residue is: pairs of dim-4 killers K1', K2' from the 940 with a choice of killer hyperplane in each: of the order of
  10^4 killers up to symmetry, not 242,000.

## 6jm (round 270) targeted samples of non-split (3,3,1) killers: still ZERO first-order solutions; partial hand condition
- r270.py / r270b.py / r270c.py, all with the generic pipeline Gen.run():
  group 2: 60 random pairs with K1 + <x>, K2 + <y> both among the 940 dependent FO-passing dim-4 killers: 0 admissible each;
  group 3 (control): 20 pairs 940 x generic: 0 each; true four-vertex x four-vertex, all 9 hyperplane choices (<u0..u3> has 3 killer
  hyperplanes: the two vertex covers and <u0, u3, u1+u2>): 0 each; cover + x, cover + y for 40 choices of (x, y): 0 each;
  four-vertex x (940), 45 random: 0 each. (My 'group 1' filter was wrong: it selected 620 pure-vertex killers, not the 5 four-vertex
  ones; the correct family is the r270b run.)  Total with round 269: 369 NS1 killers, none has a first-order admissible arrangement.
- Hand, rigorous for u in Rel only: put w = 0 (ring homomorphism). The quadrics become c^0 on D1, e^0 on D2 (forced quadrics of
  K_i' = K_i + <x_i> restricted to the complement of the x-direction) and 0 on r. With d_i = d(K_i'), the index set N1 u N2 has size
  8 - d1 - d2 inside the 6-dim D/u, the principal submatrix of B there is block diagonal with blocks first-order solutions, so
  corank(B_N1) + corank(B_N2) <= d1 + d2 - 2. With the classes (d, corank) of round 252 this allows only: one side four-vertex (2,0)
  and the other in (2,0), (1,1), (2,2). For u outside Rel the bound is weaker (not derived); the samples suggest nothing survives.
- CONJECTURE (369 samples, 0 exceptions): non-split (3,3,1) killers of 2 C5 admit no first-order solution with 4 pairs.
  A proof needs either the missing hand case (u outside Rel, with the w-linear part of the equations) or 242,000 killers x 2 s.

## 6jn (round 271) non-split (3,3,1) killers CLOSED at first order: 241,935 killers, zero admissible arrangements
- sat/fo7.c: first-order test for 7-dim killers in C (13 free variables, 715 quartic monomials as bitsets): the 21 products C_k C_l are
  eliminated once per killer, then for each of the 127 directions u the 78 vectors C(u) q; B-solutions modulo u ^ D; exact count of
  rank-6 elements. 1.1 ms per killer. Validation: per-u dimensions equal to the python reference on 12 killers after fixing one bug
  (a macro variable shadowing itself; found because the split validation case gave 11 instead of 10 for u = 1); the split case
  reproduces exactly 21,504 admissible arrangements.
- Forced quadrics for K = K1 + K2 + <x + y> without the slow generic conversion (hand): C(r) = 0 for the direction of x + y, and the
  other six are the forced quadrics of K1 (resp. K2) written in coordinates where x (resp. y) is a free variable, with x and y
  identified. Precomputed for the 5 reps x 127 classes of x (r271_side.json). Cross-check against the generic conversion: see below.
- r271e.py: all 15 unordered rep pairs x 127 x 127 = 241,935 killers: admissible count 0 for every one (267 s).
- PROPOSITION (solver-free, first order): 2 C5 has no 4-pair decomposition on a non-split 7-dim killer of shape (3,3,1).
- Left on dim 7: shape (2,2,3) (K1', K2' two non-adjacent vertices each, three diagonal forms): small, next. Then dim 8.
- Cross-check done: side construction and generic conversion give identical (maxdim, admissible) on 8 of 8 random killers.

## 6jo (round 272) dim 7 COMPLETE: no 4-pair decomposition of 2 C5 has a killer of dim <= 7. Plan for dim 8
- Shape (2,2,3). K1' = <u_i, u_{i+2}> (C5 modulo K1' = x_e u_a u_b, e = opposite edge), K2' likewise, diagonal part = graph of an
  isomorphism phi: <x,u,v> -> <x',u',v'> carrying the cubic to the cubic (the glued monomials can only cancel if span(a_i) = <x,u,v>).
  CORRECTION of my guess '6 permutations': in the squarefree ring over F2 a product of three linear forms in x, u, v equals
  det(M) x u v, so ALL 168 elements of GL(3,2) preserve the cubic (r272.py checks 168 of 168). So 5 x 5 x 168 = 4200 killers,
  168 up to dihedral x dihedral.
- r272.py: forced quadrics by direct substitution x' = M^{-1}(a + d) (equal to the generic conversion on 3 of 3 checks), sat/fo7:
  all 168 killers have ZERO first-order admissible arrangements (solution spaces modulo u ^ D of dim 3, no rank-6 element).
- Dim-7 shapes are exhausted: split (3,4), (4,3); e = 1 forces both parts to be killers: (3,3,1); e = 2 would need dim >= 8;
  e = 3 forces (2,2,3) with 3 essential variables; e >= 4 impossible (C5 mod one form has >= 7 essential variables).
- THEOREM (t = 4, killers of dim <= 7): 2 C5 has no 4-pair decomposition whose forms span a space of dim <= 7. Solver-free:
  Lemma SPLIT + killer enumerations + first order (hand for split (3,4) with a 36-pair sample check; exhaustive C computation for
  the non-split shapes; exhaustive for dim 6) + joint second order (264,416 arrangements) + rounds 246, 255, 258, 260.
- DIM 8 (the last case for s(2 C5) >= 5): 8 independent forms, h(K) = H, no radical, no free quadric.
  First order (Lemma FO): P(B) = sum B_kl C_k C_l = 0 modulo (K) with B alternating of rank 8: B in ker(Phi), 28 products, 12 free
  variables (495 quartic monomials). Second order, joint and fully linear: symmetric 8 x 8 matrix s of linear forms with
  sum_k s_jk D_k = tau_j, D_k = sum_a B_ak C_a.
  Shapes: split (4,4) [residue 2,538,480 ordered pairs], (3,5)/(5,3) [residue 32,430]; non-split: (3,4,1)/(4,3,1)
  [30 x 7291 x 127 x 63 = 1.75 x 10^9 raw, about 9 x 10^6 up to symmetry], (3,3,2) [raw 900 x 2667^2 x 6 = 3.8 x 10^10: needs a hand
  reduction first], (2,3,3)/(3,2,3) [3-dim subspaces leaving a cubic in <= 3 variables: to be enumerated], (2,2,4).
  Order of attack: write sat/fo8.c (kernel of Phi, rank-8 elements, then the second-order syzygy test for each); validate on a
  planted 4-pair decomposition; run split (4,4) residue, split (3,5) residue; then the non-split shapes with hand reductions.

## 6jp (round 273) dim-8 pipeline built and validated; probe of the split (4,4) residue: every sampled arrangement fails
- sat/fo8.c: kernel of Phi on the 28 products of the 8 forced quadrics (12 free variables, 495 quartic monomials), enumeration of the
  rank-8 kernel elements (optionally listed). r273.py: class P8 with the dim-8 joint second-order test (no radical, no free quadric:
  symmetric 8 x 8 matrix s of linear forms, sum_k s_jk D_k = tau_j, D_k = sum_a B_ak C_a), split pairs assembled from a per-side cache
  of forced quadrics and T_2 for all 7291 dim-4 killers (r273_side4.json, 6 s).
- Control: planted 4-pair decomposition on 8 forms with K-parts: kernel dim 4, exactly one rank-8 element = the true B; it passes.
- Probe: 40 random residue pairs (rank condition, a dependent side): kernel dims 11 to 19, rank-8 elements 128 to 86,016 per pair;
  second order on the first 40 B of each pair: 1,600 of 1,600 FAIL. fo8 15 ms per pair; python second order 1 ms per B.
- Volume: about 12,700 pairs up to symmetry x about 2,000 B = 2.5 x 10^7 second-order tests: 7 h in python, about 20 min with the
  test in C. Hand remark: the test depends on B only through the N x N block and the vectors beta_r = B(., r) for r in Rel (D_r = C(beta_r));
  the Rel x Rel entries do not enter.
- Next: second-order test in C inside fo8 (bitsets of 8 x 220 cubic monomials), exact residue list up to dihedral x dihedral x swap,
  exhaustive run with a progress file.

## 6jq (round 274) split (4,4) at dim 8: 15,300 of 17,731 rep pairs done; FIRST arrangements that pass second order (66), all UNSAT by exact SAT so far
- sat/so8.c: first order + joint second-order test in C, with the hand reduction 'the test depends on B only through D = B C':
  kernel elements are taken modulo Z = {B : all D_k = 0}, a class is tested if some representative has rank 8. Validation: planted
  control passes (1 rank-8 class, 1 pass); 30 residue pairs: 47,872 classes, all FAIL, agreeing with the python test; 37 microseconds
  per test.
- Residue up to symmetry: 829 dihedral reps of dim-4 killers; unordered rep pairs satisfying the rank condition and not both
  independent: 17,731. Run (r274b.py, two shards, progress files r274_progress_0/1.json): 15,300 pairs done, 26,118,144 rank-8
  classes tested, 66 PASS, no pair too big.
- The passing arrangements (r274c.py): both sides of the form <x0 + (..), u0, u2, u3> (vertex cover {0,2,3} plus an edge-type form;
  class (1,1)) or the four-vertex killer <u0,u1,u2,u3>; B block diagonal with pairs (x-form, u2), (u0, u3) on each side: exactly the
  single-side killers that survive second and third order for C5 alone (the 85 of rounds 247-248). So this is the expected hard core:
  when both sides are in that family and the arrangement is block diagonal, joint second order cannot see anything.
- Exact SAT (sat/cdcl8, forms fixed by a Darboux basis of B, 8 slots, no free slot) on 6 sampled passing arrangements: all
  UNSATISFIABLE within the 30 s limit (fast). No decomposition found.
- To do: finish the 2,431 remaining pairs; list ALL passing arrangements (so8 prints only the first per pair); decide them by exact
  SAT (and with cdclp + rup proofs where possible). Then split (4,4) is closed 'solver-free except a short explicit list'.

## 6jr (round 275) split (4,4) at dim 8: second-order run COMPLETE; residue = 1,196 explicit arrangements; exact SAT 80 of 1,196 done, all UNSAT
- r274b.py finished: all 17,731 unordered rep pairs of the residue, 45,179,200 rank-8 arrangement classes (modulo Z) tested by the joint
  second-order test, 409 classes pass, no pair too big.
- sat/so8.c with SO8ALL=1 lists every rank-8 member of a passing class (the Rel x Rel entries of B do not enter the second-order test
  but do enter the exact problem). Complete list (r275_list.json): 1,196 arrangements on 45 rep pairs, involving 9 killers:
  the eight class-(1,1) killers <x0 + {0, x3} + {0, u1} + {0, u4}, u0, u2, u3> and the four-vertex killer <u0,u1,u2,u3> (class (2,0)).
  409 of the 1,196 are block diagonal; the others have mixed entries.
- Remark: for block diagonal B the restriction to one copy gives 2 pairs on K1 plus products of elements of (K1): not a 2-pair
  decomposition of C5, so Theorem A does not apply; the exact instances are needed.
- Exact SAT (sat/cdcl8, forms = Darboux basis of B, 8 slots, 30 s limit, r275.py with progress in r275_list.json): 80 done, 80 UNSAT
  (about 1.4 s each). 1,116 to go (about 26 min of solver time).

## 6js (round 276) exact SAT on the split (4,4) second-order survivors: 674 of 1,196 done, all UNSAT
- r276.py (two shards, progress r276_done_0/1.json): 594 more instances, all 's UNSATISFIABLE' (limit 30 s, none UNKNOWN, about 1.35 s
  each). With the 80 of round 275: 674 of 1,196 decided, 0 SAT, 0 UNKNOWN. 522 to go (one more round).

## 6jt (round 277) split (4,4) at dim 8 CLOSED: all 1,196 survivors UNSAT; first-order step confirmed exhaustively
- Exact SAT (r275.py, r276.py; sat/cdcl8, 30 s limit): 1,196 of 1,196 's UNSATISFIABLE', 0 UNKNOWN, 0 SAT.
- Confirmation run (r277.py, sat/so8 on EVERY unordered rep pair outside the residue): 326,304 pairs (with the residue 17,731 this is
  all 344,035 = 829 x 830 / 2 rep pairs). Rank-8 kernel elements exist ONLY for the 5,253 pairs with both sides of class (0,0)
  (= 102 x 103 / 2), exactly as the rank condition predicts; their 57,984 arrangement classes all fail the joint second-order test
  (in agreement with Lemma SO-SPLIT). No anomaly, no flag.
- PROPOSITION: 2 C5 has no 4-pair decomposition on a split (4,4) killer.
  Proof inventory: (i) + (ii) first order: computed directly for all 344,035 rep pairs (the hand rank condition and SO-SPLIT are now
  only explanations, not inputs); (iii) joint second order: 45,237,184 arrangement classes, 409 pass; (iv) the 1,196 rank-8
  arrangements of those classes: exact SAT with the own solver, NOT proof-checked.
  Inputs: the list of 7291 dim-4 killers (sat/kind3), dihedral reduction to 829 reps (symmetry: dihedral x dihedral x swap).

## 6ju (round 278) split (3,5)/(5,3) at dim 8 CLOSED, solver-free, by direct computation
- r278a.py: the 384,851 dim-5 killers of C5 fall into 39,827 dihedral orbits (canonical form of the span under the 10 permutations);
  forced quadrics and T_2 of the reps cached (r278_side5_0/1.json, 0.7 ms each).
- r278b.py: sat/so8 on all 5 x 39,827 = 199,135 pairs (dim-3 rep, dim-5 rep): rank-8 first-order solutions exist for only 635 pairs;
  their 7,233,240 arrangement classes ALL FAIL the joint second-order test. No pair flagged as too big, no pass.
- PROPOSITION (solver-free): 2 C5 has no 4-pair decomposition on a split (3,5) or (5,3) killer.
  (The hand rank condition of round 251 predicted survivors only for dim-5 killers with >= 3 vanishing forced quadrics: consistent.)
- So ALL split killers are excluded at 4 pairs. Remaining for s(2 C5) >= 5: the non-split shapes of dim 8:
  (3,4,1)/(4,3,1): 5 x 829 x 127 x 63 = 33.2 million killers up to symmetry; (3,3,2); (2,3,3)/(3,2,3); (2,2,4).

## 6jv (round 279) non-split (3,4,1) at dim 8: FIRST ORDER computed for all 33,164,145 killers: 42,867 survive (0.13 percent)
- Hand reduction used instead of the planned w = 0 filter: the direction r of x + y has C(r) = 0, so ker Phi = r ^ D + K' with K' the
  kernel on the other 7 quadrics, and an 8 x 8 alternating matrix [[0, beta],[beta, B']] is nondegenerate iff B' (7 x 7) has rank 6
  and beta is not in its row space. So: a rank-8 first-order solution exists iff K' contains a rank-6 element. No filter needed.
- sat/fo341.c loops in C over all (side-1 entry) x (side-2 entry): side 1 = (dim-3 rep, class of x): 635 entries (r271_side.json);
  side 2 = (dim-4 rep, class of y): 829 x 63 = 52,227 entries (r279_side2.txt; forced quadrics with y as the shared free variable).
  33,164,145 killers in about 3 minutes on 2 cores. Kernel dims 2 to 14, none too big.
- Hits (r279_h0/1.txt): 42,867. Structure: 40,005 = 635 x 63 have K2 = the four-vertex killer (every K1, x and every y);
  2,754 with K2 of class (1,1) and 108 with class (2,2), all with one of 18 special side-1 entries; 222 distinct side-2 entries.
- Next: joint second order (sat/so8) on the 42,867: needs T_2 in the glued coordinates (substitute y = w + g in the side-2 tensor).

## 6jw (round 280) non-split (3,4,1): survivors reduced by symmetry to 4,210; joint second order 1,120 done, 0 passes
- r280.py: glued-coordinate tensor built by substitution (side 1 with x -> w; side 2 with y -> w + g); so8 output identical to the
  generic conversion on 4 of 4 sampled hits. Cost 0.31 s per killer (kernels of dim about 19, about 10,000 rank-8 classes each).
- r280b.py: orbit reduction with the FULL symmetry group of each copy (order 10,240: dihedral and edge shears): stabilizers of the
  killers have order 256 to 2048 and act on the classes of x resp. y: 127 classes of x fall into 26 to 29 orbits, 63 classes of y
  into 20 to 35 orbits. The 42,867 first-order survivors reduce to 4,210 killers (r280_reduced.json).
- r280c.py (two shards, progress r280_progress_0/1.json): 1,120 of 4,210 done, 11,023,872 rank-8 arrangement classes tested,
  0 passes, 0 flags. About 8 more minutes of two-core time to finish.

## 6jx (round 281) non-split (3,4,1)/(4,3,1) CLOSED solver-free; plan for (3,3,2)
- r280c.py finished: all 4,210 symmetry-reduced first-order survivors: 41,871,360 rank-8 arrangement classes, ALL FAIL the joint
  second-order test; no flag.
- Invariance check of the symmetry reduction (r281.py): for 20 random survivors (18 of them different from their orbit
  representative) the so8 output (kernel dim, classes, rank-8 classes, passes) is identical to that of the representative.
- PROPOSITION (solver-free): 2 C5 has no 4-pair decomposition on a non-split killer of shape (3,4,1) or (4,3,1).
  Chain: first order exhaustive over 33,164,145 killers (sat/fo341.c; criterion: kernel on the 7 nonzero quadrics contains a rank-6
  element); 42,867 survivors -> 4,210 under the stabilizers in the symmetry group of order 10,240 per copy; joint second order.
- Plan for (3,3,2): K = K1 + K2 + <x1 + y1, x2 + y2>. Two zero quadrics (r1, r2); the six others are the forced quadrics of K1, K2
  with (x1, x2) resp. (y1, y2) as shared free variables w1, w2. Criterion (hand): an alternating matrix [[A, beta],[beta^T, B']] with
  A 2 x 2 and beta 2 x 6 free is nondegenerate for suitable A, beta iff rank(B') >= 4 (rank 6: beta = 0; rank 4: beta invertible on
  the 2-dim kernel; rank 2: the 4-dim kernel cannot be paired with 2 rows). So: first-order survivor iff the kernel K' on the 15
  products of the six quadrics contains an element of rank >= 4.
  Count: side 1 = (dim-3 rep, 2-dim subspace X of V1/K1 with one basis): 5 x 2667 = 13,335, reducible by the stabilizer orbits on X;
  side 2 = (dim-3 rep, Y, ordered basis): 5 x 2667 x 6 = 80,010. At the measured 170,000 killers per second per core
  (fo341) the full 1.07 x 10^9 takes about 52 min on 2 cores; with orbit reduction on side 1 a few minutes.

## 6jy (round 282) non-split (3,3,2) at dim 8: first order over all 105,773,220 killers (up to symmetry): 750 survive
- Side tables (r282.py): for each dim-3 rep the 2667 two-dim subspaces X of V/K fall into 262, 262, 262, 287, 249 orbits under the
  stabilizer of K in the symmetry group of order 10,240: 1,322 side-1 entries; side 2: all 16,002 ordered bases per rep: 80,010.
- sat/fo332.c: kernel K' of Phi on the 15 products of the six nonzero forced quadrics (12 free variables: w1, w2 shared, 5 + 5);
  criterion (hand, round 281): a rank-8 first-order solution exists iff K' contains an element of rank >= 4.
  Run: 105,773,220 pairs in about 70 s on 2 cores; kernel dims 0 (99.4 percent), 1, 2, 3, 5; HITS: 750.
- Validation against the generic route (20-variable conversion + sat/fo8): 4 random non-hits have kernel dim 13 = dim(r1 ^ D + r2 ^ D)
  and no rank-8 element; 4 hits have kernel dim 15 and 3072 rank-8 elements: consistent on 8 of 8. (A first version of the check
  matched the substring 'HIT' in the summary line 'HITS'; fixed.)
- The 750 survivors: every one has the vertex cover rep on at least one side: (cover, cover) 222; (cover, other) and (other, cover)
  528; 14 distinct side-1 entries, 150 distinct side-2 entries; K' of dim 2.
- Next: joint second order on the 750 (glued tensor with y_i -> w_i + g_i; sat/so8).

## 6jz (round 283) non-split (3,3,2) CLOSED solver-free; enumeration for the last two shapes
- r283.py: glued tensor for the 750 first-order survivors (y_i -> w_i + g_i; identical so8 output to the generic conversion on 3 of 3);
  joint second order: 1,152,000 rank-8 arrangement classes, 0 passes, 0 flags.
- PROPOSITION (solver-free): 2 C5 has no 4-pair decomposition on a non-split killer of shape (3,3,2).
- sat/ess3.c (exhaustive over RREF subspaces; number of essential variables of C5 modulo L = rank of the partial derivatives):
  dim 2: 174,251 subspaces, essential variables 3: 5, 5: 135, 6: 655, 7: 6080, 8: 167,376 (same as r259.py: cross-validation);
  dim 3: 6,347,715 subspaces: 30 killers, essential variables 3: 4,285, 5: 61,480, 6: 333,760, 7: 5,948,160. None with 4.
- Remaining shapes, now explicit:
  (2,3,3)/(3,2,3): K1' one of the 5 two-dim subspaces, K2'' one of the 4,285 three-dim subspaces (r283_ess3.txt), the essential
  3-spaces E1 ~ E2 glued by any of the 168 isomorphisms (a squarefree cubic in 3 variables is the monomial in any basis):
  5 x 4,285 x 168 = 3.6 million, 719,880 up to the dihedral symmetry of copy 1.
  (2,2,4): K1', K2' among the 5; glued 4-dim spaces E1 + <z>, E2 + <z'> with phi(E1) = E2 (168), phi(z) = z' + e (31 x 31 x 8):
  1.3 x 10^6 per pair of K', 6.5 million up to symmetry. Each such killer contains a (2,2,3) killer of dim 7.
  Both need a fast line builder (substitution, as r272.fastline) and reduction by the stabilizers in the group of order 10,240.

## 6ka (round 284) shapes (2,3,3) and (2,2,4) CLOSED at first order. ALL killer shapes are now excluded at 4 pairs: s(2 C5) >= 5 (pending audit)
- (2,3,3)/(3,2,3) (r284.py): the 4,285 three-dim subspaces with 3 essential variables have 478 dihedral reps; for each the essential
  space E2 is found from second partial derivatives and the identity 'T mod K2'' = b1 b2 b3' is verified exactly; all 168 gluing maps;
  lines by substitution b = M^{-1}(a + d) (identical so8 output to the generic 20-variable conversion on 3 of 3 checks).
  80,304 killers: kernel of Phi of dim 6 to 14, NO rank-8 element in any. Closed at first order, solver-free.
- (2,2,4) (r284b.py): K1' = K2' = <u0,u2> (one rep pair by dihedral x dihedral), z, z' over the 31 nonzero classes of V/(K' + E),
  168 maps, 8 choices of e: 1,291,584 killers; validation against the generic conversion 3 of 3. Every kernel has dim 10 and
  NO rank-8 element. Closed at first order, solver-free.
- SHAPE LIST for dim 8 (Lemma SPLIT, k1 + k2 + e = 8): e = 0: (4,4), (3,5), (5,3); e = 1 (both parts killers): (3,4,1), (4,3,1);
  e = 2 (both killers): (3,3,2); e = 3 (parts leave a cubic in exactly 3 essential variables, glued by GL3): (2,3,3), (3,2,3)
  [(1,4,3) impossible: C5 mod one form has >= 7 essential variables]; e = 4: (2,2,4) only [2-dim subspaces have 3, 5, 6, 7 or 8
  essential variables, never 4; so the glued 4-spaces contain E]; e >= 5: would need a part of dim <= 1 with <= e <= 8 essential
  variables after quotient: (1,2,5), (1,1,6), (0,1,7), (0,0,8): excluded since C5 mod one form has >= 7 > 5, 6 essential variables
  for e = 5, 6, and for e = 7, 8 a part of dim 0 has 10 > e essential variables. [TO AUDIT: (1,1,6): 7 > 6 fine; (0,1,7): 10 > 7.]
- RESULT: every killer of dim 6, 7, 8 of 2 C5 is excluded for 4-pair decompositions. Hence
  THEOREM (computer-assisted, pending audit): s(2 C5) >= 5. With s(2 C5) <= 6: s(2 C5) is 5 or 6.
- AUDIT LIST before this is called a theorem: (1) statement and proof of Lemma SPLIT and the shape list above; (2) the dim-7 split
  first-order step (hand + 36 samples): recompute directly with sat/fo7 for all 5 x 7291 pairs; (3) the 1,196 exact SAT instances of
  split (4,4): own solver, no proofs; (4) symmetry reductions (dihedral x dihedral x swap; stabilizer orbits) checked by invariance
  tests only for (3,4,1); (5) the reduction 'forms of a 4-pair decomposition span a killer; dim of span = 6, 7, 8 with the stated
  radical structures' (rounds 254, 259, FO); (6) the killer lists (kind3 exhaustive) and essential-variable counts (ess3).

## 6kb (round 285) AUDIT 1 of 's(2 C5) >= 5': items 1, 2, 5 examined; no gap found so far
- ITEM 2 (dim-7 split, first order), now by direct computation (r285.py, sat/fo7 on all 5 x 7291 = 36,455 pairs, all 127 directions):
  admissible arrangements exist exactly for (cover, classes (0,0), (1,1), (2,0), (2,2)) [851 + 905 + 5 + 30] and (non-cover, class
  (2,0)) [20]: ZERO discrepancies with the hand classification of round 259. Total admissible 610,868. The hand proof is no longer
  an input.
  Second order for (cover, 851 independent), which rested on the hand argument of round 260: r285b.py (the r267 pipeline on this
  class): 334 of 851 pairs done, 668 arrangements, all FAIL. Rest next round. (An over-strict assert in r266.setup, 'K-degree in
  {1,2}', fired here: these killers contain a whole monomial, K-degree 3; relaxed, the test only uses T_1 and T_2.)
- ITEM 1 (shape classification), written out.
  SETTING: T = T1 + T2 on V = V1 + V2, K a killer, K_i = K cap V_i, c_i = T_i mod K_i (squarefree cubic on V_i/K_i).
  K/(K1 + K2) is the graph of an isomorphism phi: X -> Y, X in V1/K1, Y in V2/K2, dim e (any subspace of a direct sum meeting the
  summands trivially is such a graph).
  CLAIM: c_1 lies in the subalgebra generated by X, c_2 in that of Y, and c_1 = phi^*(c_2).
  PROOF: choose bases x_1..x_e of X, x'_j of a complement in V1/K1, y_i = phi(x_i), y'_j of a complement in V2/K2. Modulo K the
  ring is squarefree on the independent variables x_i (= y_i), x'_j, y'_j, and T = c_1(x, x') + c_2(x, y'). T = 0 there. Monomials of
  c_1 containing some x'_j cannot occur in c_2 and vice versa, so both are polynomials in x alone and they are equal. The property
  'lies in the subalgebra generated by X' does not depend on the complement.
  CONSEQUENCES: ess(c_1) = ess(c_2) =: m <= e (essential space inside X); c_1 = 0 iff c_2 = 0. A nonzero squarefree cubic has m >= 3.
  Data (exhaustive): ess(C5 mod L): dim L = 0: 10; dim 1: 7, 8 or 9; dim 2: 3 (5 subspaces), 5, 6, 7, 8; dim 3: 0 (30 killers),
  3 (4,285), 5, 6, 7. Killers have dim >= 3.
  ALL TRIPLES (k1, k2, e), k1 + k2 + e in {6, 7, 8}:
   both killers (k_i >= 3; X, Y arbitrary e-dim subspaces, phi arbitrary):
    6: (3,3,0) [r254-260]. 7: (3,4,0), (4,3,0) [r259-268, r285], (3,3,1) [r271]. 8: (4,4,0) [r273-277], (3,5,0), (5,3,0) [r278],
    (3,4,1), (4,3,1) [r279-281], (3,3,2) [r282-283].
   both non-killers, common m >= 3, m <= e, and X contains the essential space:
    e = 3: m = 3 on both sides: k_i in {2, 3}: (2,2,3) [dim 7, r272], (2,3,3), (3,2,3) [dim 8, r284]; (3,3,3) has dim 9.
    e = 4: m in {3, 4}; k1 + k2 <= 4 with k_i >= 2 (k_i <= 1 has m >= 7): (2,2,4) with m = 3 (no 2-dim L has m = 4) [r284].
    e = 5: k1 + k2 <= 3 forces some k_i <= 1, m >= 7 > 5: none. e = 6: k1 + k2 <= 2: (1,1): m >= 7 > 6; (2,0): m = 10: none.
    e = 7: (1,0), (0,1): the side with k = 0 has m = 10 > 7: none. e = 8: (0,0): m = 10 > 8: none.
   one killer, one not: impossible. Dimension < 6: no triple survives (so lambda(2 C5) = 6).
  For (2,2,4): phi maps X = E1 + <z> to Y = E2 + <z'> with phi(E1) = E2 (the essential space of the pulled-back cubic), any of the 168
  maps on E (det = 1 always), phi(z) = z' + e: all enumerated in r284b (z, z' over the 31 classes modulo K' + E, e over E2).
  NO MISSING TRIPLE FOUND.
- ITEM 5 (arrangements). A decomposition is phi in H (x) V (forms) with rank(phi) = dim K = r; phi = sum h_j (x) f_j with f_j a basis of
  K and h_j independent in H = F2^8 (symplectic). W = span(h_j). r = 8: W = H, B nondegenerate, no free quadric. r = 7: W a
  hyperplane, rad(W) = W^perp of dim 1: three two-form pairs + (radical form, free quadric). r = 6: rad(W) has dim 0 or 2 (dim W -
  dim rad is even, rad inside the 2-dim W^perp): one formless pair, or two pairs (radical form, free quadric). Repeated or dependent
  forms in the 8 slots are exactly the cases r < 8. All cases were treated in the corresponding rounds.
- Still to audit: item 3 (1,196 SAT instances, no proofs), item 4 (symmetry reductions: invariance tested for (3,4,1) only),
  item 6 (enumerations), and the remaining 517 pairs of the (cover, independent) second-order check.

## 6kc (round 286) AUDIT 2: hand argument of round 260 replaced; symmetry invariance tests pass; the 1,196 SAT instances CAN be proof-checked
- (cover, 851 independent dim-4 killers), dim-7 split: joint second order by computation (r285b.py): all 851 pairs, 2,388 first-order
  admissible arrangements, ALL FAIL. With r285.py (first order, 36,455 pairs, zero discrepancies) the dim-7 split case no longer
  uses any hand argument beyond the general lemmas: computed arrangements 264,416 + 2,388.
- Item 4, invariance tests (r286.py): split (4,4): 20 random residue pairs with independent random dihedral maps applied to the two
  copies: identical so8 output in 20 of 20 (all 20 have rank-8 classes); swap of the two copies: 20 of 20. Split (3,5): (K1 rep, K2) vs
  (K1 rep, sigma K2): 20 of 20 (nonzero kernels). (The two copies have independent symmetry groups; a reduction on one copy never
  moves the other.) Earlier: (3,4,1) stabilizer reduction 20 of 20 (round 281). Not yet tested: stabilizer orbits on X for (3,3,2).
- Item 3, feasibility (r286d.py): two random instances of the 1,196 through the INDEPENDENT python encoder of r240.py + sat/cdclp +
  sat/rup: both 'VERIFIED UNSAT (0 proof clauses)', i.e. refuted by unit propagation alone on the independent encoding, 1 s each
  (18 MB CNF). So all 1,196 can be re-verified this way in about 20 minutes.
- Still open in the audit: rerun all 1,196 through that route; invariance test for the X-orbits of (3,3,2); cross-check of the
  killer lists of dim 4 and 5 with sat/ess3.

## 6kd (round 287) AUDIT 3: independent re-verification of the 1,196 instances: 334 done, all VERIFIED UNSAT by unit propagation
- r287.py (two shards, progress r287_done_0/1.json): each instance of r275_list.json is rebuilt (Darboux basis of B, 8 form slots),
  encoded by the independent python encoder of r240.py, solved by sat/cdclp with proof logging and checked by sat/rup.
  334 of 1,196 done: all ('s UNSATISFIABLE', 'VERIFIED UNSAT (0 proof clauses)'): the empty clause follows by unit propagation
  on the independent encoding. About 2.3 s per instance; 862 to go (two to three rounds).
- Round 288: independent re-verification continued; see r287_done_0/1.json (counts in the round-288 report).
- Round 289: independent re-verification COMPLETE: 1,196 of 1,196 instances ('s UNSATISFIABLE', 'VERIFIED UNSAT'): 1,188 by unit
  propagation alone (0 proof clauses), 8 with RUP proofs of 43 or 70 clauses accepted by sat/rup. Audit item 3 done: the split (4,4)
  result no longer rests on the own CDCL solver alone. Left in the audit: killer-list cross-check with sat/ess3 (dim 4, dim 5) and
  the X-orbit invariance test for (3,3,2).

## 6ke (round 290) AUDIT COMPLETE. THEOREM (computer-assisted): s(2 C5) >= 5
- Last audit items.
  Killer lists, by an INDEPENDENT algorithm (sat/iso.c): K kills T iff the symmetric trilinear form tau of T vanishes on K-perp;
  depth-first count of tau-isotropic subspaces: dim 7: 30, dim 6: 7,291, dim 5: 384,851, dim 8, 9, 10: 0 (no killers of dim <= 2):
  identical to the substitution-based enumerations (kind3). (Also: 4,000,627 killers of dim 6 and 3,214,275 of dim 7 of C5.)
  The 4,285 three-dim subspaces with 3 essential variables: re-derived in python as hyperplanes of the dim-4 killers (if T mod L =
  b1 b2 b3 then L + <b1> is a killer): same set of 4,285 (r290.py).
  (3,3,2) orbit reduction: 20 random (K, X) (8 of them with hits) against random stabilizer images: identical sat/fo332 summary and
  hit positions on a sample of 300 side-2 entries (r290b.py).
- THEOREM. The cubic T = T_C5(x, u) + T_C5(x', u') over F2 (two disjoint 5-cycles) has a-strength at least 5: a T is not a sum of 4
  products (a f + Q)(a f' + Q') in E. Hence s(2 C5) is 5 or 6 (6 by the separated decomposition).
- PROOF INVENTORY.
  Hand lemmas: (H1) forms of a decomposition span a killer K, dim K = rank of phi; arrangements for dim 8, 7, 6 (NOTES 6kb item 5).
  (H2) shape classification of killers of T1 + T2 and the list of triples (6kb item 1; uses essential-variable data).
  (H3) Lemma FO and the graded second-order system; the symmetric-syzygy form of the joint test (6ji); 'the test depends on B only
  through D = B C' (6jq). (H4) Lemma ANN (6ja). (H5) rank criteria for glued shapes: zero quadric directions (6jv, 6jx).
  (H6) for dim 6, radical 2: reduction to the (cover, cover) side system (6ix), machine-checked in round 260.
  Enumerations: killers of C5 of dim 3, 4, 5 (two independent programs); essential variables mod 1-, 2-, 3-dim subspaces.
  Computations (all exhaustive up to verified symmetries):
   dim 6: 900 pairs; radical 2 by first order + the round-246 systems; radical 0 by Lemma ANN over 15 x 13,888 pairings.
   dim 7: split: first order 36,455 pairs (fo7), second order 266,804 arrangements; (3,3,1): 241,935 killers, none at first order;
          (2,2,3): 168 killers, none at first order.
   dim 8: split (4,4): 344,035 rep pairs, 45.2 million arrangement classes at second order, 1,196 arrangements left, UNSAT (own solver
          and independent encoder + RUP checker); split (3,5): 199,135 pairs, 7.2 million classes fail; (3,4,1): 33,164,145 killers,
          42,867 -> 4,210 survivors, 41.9 million classes fail; (3,3,2): 105,773,220 killers, 750 survivors, 1.15 million classes
          fail; (2,3,3): 80,304 killers, none at first order; (2,2,4): 1,291,584 killers, none at first order.
  Validations: planted true decompositions pass every test used (dim 7 and dim 8); fast constructions agree with the generic
  20-variable conversion on samples in every class; C testers agree with python references; symmetry reductions pass invariance tests.
- WHAT IS NOT PROVED: whether s(2 C5) is 5 or 6 (additivity for this instance); anything about 5-pair decompositions (killers of
  dim up to 10); additivity in general; ADD-K2; the Flattening Conjecture. Human-readable proofs of H1-H6 exist only as notes.

## 6kf (round 291) DECISION MEMO: what deciding s(2 C5) = 5 versus 6 would take
- Arrangements for 5 pairs (H = F2^10; r = dim of the killer, rad = radical of the span of the h-vectors; r - rad even, rad <= 10 - r):
  r = 10: 5 two-form pairs. r = 9: 4 two-form + 1 (radical form, free quadric). r = 8: 4 + 1 formless pair, or 3 + 2 radical.
  r = 7: 3 + 1 radical + 1 formless, or 2 + 3 radical. r = 6: 3 + 2 formless, or 2 + 2 radical + 1 formless, or 1 + 4 radical.
  New difficulty compared with 4 pairs: cases with TWO formless pairs or formless + radical: the first-order condition reads
  P(B) = R_1 R_2 + R_3 R_4 (a sum of two products of free quadrics); Lemma ANN does not apply; no linear handle known.
- Data: essential variables of C5 modulo a 4-dim subspace (sat/ess3, all 53,743,987): 0 (7,291 killers), 3: 659,960,
  5: 6,851,328, 6: 46,225,408. So for r = 9, 10 many more non-split shapes appear (parts of dim 4 with 3 or 5 essential variables
  glued along 3- or 5-dim spaces), besides parts of dim 3 (3, 5, 6, 7) and 2 (3, 5, 6, 7, 8).
- Size of r = 10 alone (killer counts 30 / 7,291 / 384,851 / 4,000,627 / 3,214,275 for dim 3..7): split (5,5): about 7.9 x 10^8 pairs
  up to symmetry; (4,6): 829 x 4.0 x 10^5 reps = 3.3 x 10^8; (3,7): 1.6 x 10^6; non-split, e.g. (4,4,2): 829^2 / 2 x 651^2 x 6 = about
  9 x 10^11; (5,4,1): about 6 x 10^10. At an estimated 40,000 first-order tests per second per core (45 products of 10 quadrics):
  the split shapes are about 4 hours on 2 cores; the non-split shapes of r = 10 are of the order of months. NOT feasible by plain
  enumeration here; it would need table-based rank filters (as the round-251 rank condition) to remove almost everything first.
- Where a 5-pair decomposition would most plausibly live: r = 6, killer K1 + K2 with two vertex covers (or other dim-3 killers),
  three two-form pairs and TWO formless pairs: each C5 alone needs 3 pairs on its 3-dim killer; five pairs for both would mean the
  two copies share quadrics through the formless pairs ('double duty', type 2 of ADDITIVITY.md section 3). I could not construct one
  by hand: the diagonal identity saves one pair on a pair of monomials but costs it back on the remaining paths (2 + 2 + 2 = 6).
  This class is SMALL (900 killer pairs, 15 up to symmetry, 13,888 pairings each) but nonlinear: a job for exact SAT instances
  (10 slots: 6 forms in three pairs, two pairs with slots (-1, -1)), hardness unknown.
- My estimate, stated as a guess: s(2 C5) = 6 with probability about 65 percent, 5 about 35 percent.
- RECOMMENDATION: (a) one or two rounds: probe the r = 6 class with exact SAT (sat/cdcl10 exists: check slot count) on the 15 rep
  pairs with a handful of pairings each: if instances are easy, this small class can be settled completely and it is the most
  likely home of a counterexample to additivity; (b) do NOT start the r = 9, 10 enumeration without rank filters and without the
  user's go-ahead: it is a 50 to 150 round program; (c) the P vs NP thread of the project is blocked on user input (definition of
  d(1), the 3-SAT reduction, Paper II's dichotomy): with that input the tools built here (killers, graded tests, exhaustive C
  pipelines) could be pointed at the quantity that actually matters there.

## 6kg (round 292) probe of 5 pairs on 6-dim killers with two formless pairs: all UNKNOWN at 60 s
- r292.py: instances for sat/cdcl10 (n = 20; forms = Darboux basis of a nondegenerate 6 x 6 pairing B on K1 + K2; slots
  [0..5, -1, -1, -1, -1]): rep pairs (cover, cover), (R3[0], cover), (R3[0], R3[0]) x 4 pairings (the mixed matching and three random
  ones): 12 instances, limit 60 s, two in parallel: 12 UNKNOWN, no SAT, no UNSAT.
- Control: C5 on its vertex cover killer with three single-form pairs: SAT (as it must be). (A second 'control' was mis-specified:
  slots [0,-1,1,2,-1,-1] are THREE pairs, one of them formless, not two; its SAT answer is not an anomaly. Models were not decoded.)
- Conclusion: with two formless pairs (four free quadrics) the instances are out of reach of the own solver at this time limit, in
  contrast to the fixed-arrangement instances without free quadrics (1 s). The question s(2 C5) = 5 or 6 stays open; this small
  class is where a standard SAT solver would be used first.

## 6kh (round 293) general pipeline, step 1: generic second-order tester; killer enumeration for n = 13 must go through shapes
- sat/soN.c: sat/so8.c with the number of forms NK and free variables NF as compile-time constants (-DNK=.. -DNF=..; NF <= 12).
  Check: compiled with NK = 8, NF = 12 it reproduces sat/so8 byte for byte on 20 residue pairs of the split (4,4) class. sat/so6
  (NK = 6, NF = 7) compiled for 3-pair problems on 13 variables.
- sat/isoN.c (dual enumeration for general n): for C5 + K2 (n = 13) the depth-first search through all isotropic subspaces up to
  dim 9 did not finish in 500 s (the number of low-dimensional isotropic subspaces explodes): stopped. Wrong tool for n = 13.
- Killers of T = T_C5 + x u v by the shape classification instead (hand): killers of the monomial x u v are ALL nonzero subspaces
  of <x,u,v>; its only non-killer part is 0, with 3 essential variables. Shapes (k1, k2, e):
  dim 4: (3,1,0): 30 x 7 = 210.
  dim 5: (3,2,0): 210; (4,1,0): 7,291 x 7 = 51,037; (3,1,1): 30 x 7 x 127 x 3 = 80,010; (2,0,3): 5 x 168 = 840.
  dim 6: (3,3,0): 30; (4,2,0): 51,037; (5,1,0): 384,851 x 7; (3,2,1): 30 x 7 x 127; (4,1,1): 7,291 x 7 x 63 x 3;
         (3,1,2): 30 x 7 x 2,667 x 6; (3,0,3): 4,285 x 168. About 1.6 x 10^7 before symmetry (dihedral x GL3(2) on x, u, v).
- Plan: Theorem B (no 3-pair decomposition) class by class: r = 6 (no radical: so6), r = 5 (radical 1: fo7-type tester for 5 forms),
  r = 4 (radical 0: Lemma ANN; radical 2: linear ideal test).

## 6ki (round 294) Theorem B by the general pipeline: second order is WEAK for C5 + K2; line parked
- r294.py: generic line builder for 13 variables + sat/so6 (planted control: 2 passing classes of 16 rank-6 classes, as expected for a
  true decomposition). 6-dim killers of C5 + K2 by shape, up to dihedral x GL3(2):
  (3,3,0): 30 killers, 5,040 rank-6 classes, ALL 5,040 pass second order; (4,2,0): 829, 411,466 classes, 4,512 pass;
  (5,1,0): 39,827, 2,081,237 classes, 222,873 pass; (3,2,1): 635, 106,680 classes, 1,512 pass; (4,1,1): 52,227, 2,199,864 classes,
  39,006 pass; (3,1,2): 10,452 of 13,335 done, 146,760 classes, 2,392 pass; (3,0,3) not reached. Listed passing arrangements: 567,504.
- Why: killers of C5 + K2 containing x, u, v (or two of them) contain the whole monomial x u v; its forced quadrics vanish and the
  monomial only enters (L) in K-degree 3. First and second order are blind to it. For 2 C5 this happened only for a thin family
  (cover + form); here it is the bulk.
- Consequence: a solver-free Theorem B would need the third-order step (quadratic) or half a million exact instances. Not worth it:
  Theorem B keeps its status (own solver; 19 hard instances RUP-verified in round 243). Line parked.
- Lesson for the method: the graded tests are strong when no killer contains a whole monomial of T (true for 2 C5 in dims 6 to 8
  except the listed residue), weak otherwise.

## 6kj (rounds 295/296) PROOF_2C5.md written (sections 1 to 9): self-contained account of s(2 C5) >= 5
- Re-read while writing: Lemma 5.2 restated exactly (corank c <= d and d - c even; matches fo341 'rank == 6', fo332 'rank >= 4');
  Lemma 3.5 lift independence corrected (u_k C(w) cancels against the change of R_p); Proposition 4.2 proof tidied (e >= 5 case).
  No gap found. Weakest links recorded there: (1) hand decoupling of 6ix (dim 6, radical 2), only machine-checked on random
  instances; (2) sat/so8; (3) shear-stabilizer reductions.

## 6kk (round 297) dim 6, radical 2: hand decoupling of 6ix REPLACED by exact SAT (all UNSAT)
- Witt: an arrangement is determined up to gauge by the Gram matrix of (h_j), i.e. by (U, B): one arrangement per cover pair.
  For K_i = <u0,u1,u3>: forms (u0+u1, u3), same in copy 2, radical forms u1, u1' with empty partner slots (slots 0 1 2 3 4 -1 5 -1).
  r297.py: first order holds for this arrangement (and fails for the wrong U with forms (u0, u3; u1)).
- r297b.py (sat/cdcl8, 60 s limit, about 0.7 s each): all 256 lifts of the complement: 256 UNSAT; all 25 cover pairs (rotations):
  25 UNSAT. Independent encoder + RUP on lifts 0, 35, 146: VERIFIED UNSAT (0, 0, 1 proof clauses).
- PROOF_2C5.md section 6.1 and 9 updated: no hand argument beyond the lemmas and Witt's theorem remains.
  To do (cheap): independent re-verification of all 281 instances.

## 6kl (round 298) sat/so8 cross-checked by an independent python implementation of the second-order test: full agreement
- r298.py: from-scratch Lemma 3.4 (own coordinate change, C_k, tau_kl, D = B C, symmetric s with 432 unknowns, GF(2) elimination).
  (i) all 1,196 arrangements of r275_list.json: first order, rank 8, second order PASS: 1,196 of 1,196.
  (ii) 1,421 random rank-8 first-order solutions on 73 pairs (45 list pairs, random (0,0) x (0,0), random dependent pairs):
  verdict equals membership in the so8-derived list in 1,421 of 1,421 (5 passes among them).
  r298b.py: the 45 list pairs have first-order kernels of dim 15 (36 pairs), 20 (8), 24 (1); for the 36 pairs of dim 15 all
  110,592 rank-8 elements tested: passing sets IDENTICAL to r275_list (36 of 36).
- r298a.py (background): independent RUP re-verification of the 281 instances of round 297: 110 done at the time of writing
  (r298a_done.json; rerun the rest if the process was stopped).
- Not cross-checked independently: so8 on glued shapes (3,4,1), (3,3,2) (same binary, different line builders, compared with the
  generic conversion on samples only), the radical version (Lemma 3.5, python r266) for dim 7.

## 6km (round 299) 281 instances of round 297 all RUP-verified; FIRST structural result at t = 5: radical-4 arrangement on 6-dim killers
- r298a.py finished: 281 of 281 'VERIFIED UNSAT' by the independent encoder + RUP checker (see r298a_done.json for proof sizes).
- Arrangements for t = 5 (H = F2^10), killer dim r, rad <= 10 - r, r - rad even:
  r = 6: rad 0: B (6 x 6) + two formless pairs: P(B) = R_1 R_2 + R_3 R_4.
         rad 2: B (4 x 4) + two radical forms + one formless pair: P(B) + C_5 R_1 + C_6 R_2 = R_3 R_4.
         rad 4: one hyperbolic pair + four radical forms, no formless pair: C_1 C_2 + sum_{i=3..6} C_i R_i = 0.
  r = 7: rad 1: B (6 x 6) + radical form + one formless pair: P(B) + C_7 R = R_1 R_2.   rad 3: B (4 x 4) + three radical forms.
  (All equations modulo (K), K-degree 0.)
- r299.py, r = 6, rad 4, exhaustive: 15 unordered rep pairs x 651 four-dim subspaces U of span(C): is C(d1) C(d2) in ideal(U)?
  378 hits of 9,765; ALL have a vertex cover on at least one side: (non-cover, cover): 64 each (6 pairs... reps 0,1,2,4 with 3:
  0, 1, 2 and 4 give 64), (cover, cover): 122; every pair of two non-covers: 0.
  In every hit U meets the cover side's quadric space (dims (1,1): 42 or 78, (2,1)/(1,2): 21, (3,1)/(1,3): 1).
- PROPOSITION (first order, solver-free): a 5-pair decomposition of 2 C5 on a 6-dim killer with a 4-dim radical needs a vertex
  cover side (275 of 900 pairs), with (U) among 64 resp. 122 subspaces.
- Next: exact SAT (sat/cdcl10, 5 pairs, slots f1 f2 f3 -1 f4 -1 f5 -1 f6 -1; one instance per (pair, U) by Witt) on the 378.

## 6kn (round 300) t = 5, 6-dim killers, RADICAL 4: all 378 first-order survivors UNSAT (exact SAT, own solver)
- r300.py: one instance per (rep pair, U) (Witt), forms = basis of K dual to (d1, d2, rho_1..rho_4), slots [f1 f2 | f3 - | f4 - | f5 - | f6 -],
  sat/cdcl10, 30 s limit. First-order sanity on 54 built instances: holds. Control: C5 + K2 with its 4 cover forms in 5 pairs: SAT.
  Result: 378 of 378 's UNSATISFIABLE' (r300_done_0/1.json; about 3 s each), 0 UNKNOWN.
- PROPOSITION (computer-assisted, own solver, not proof-checked): 2 C5 has no 5-pair decomposition whose forms span a 6-dim space
  with a 4-dim radical (i.e. one pair with two forms and four pairs with one form each, the 6 forms independent).
  Inputs: all 6-dim killers are split (3,3); r299 first order exhaustive (15 rep pairs x 651 U).
- Remaining at t = 5 on 6-dim killers: rad 2 (one formless pair) and rad 0 (two formless pairs); then r = 7..10.

## 6ko (round 301) t = 5, 6-dim killers, RADICAL 2 (one formless pair): first order by the annihilator test is only PARTLY decisive (sample)
- Condition modulo (K) + ideal(U): P(B) = R_3 R_4, U = <C(rho_1), C(rho_2)>, B one of the 28 nondegenerate forms on a complement.
  Test (r301.py): Ann = {R in E_2 : R P in ideal(U)_6} modulo U; if dim Ann <= 12, exact search for a factorization
  (for each R_3 in Ann a linear solve for R_4). 5 ms per case.
- Sample (r301b.py): 40 random U x 28 B = 1,120 cases per rep pair:
  pair (0,0): dead (Ann < 2) 50, no factor 693, FACTOR 0, too big 377 (median Ann dim 8)
  pair (1,2): dead 68, no factor 714, FACTOR 0, too big 338 (median 8)
  pair (4,4): dead 4, no factor 408, FACTOR 0, too big 708 (median 16)
  pair (0,3): dead 30, no factor 337, FACTOR 26, too big 727 (median 18)      [rep 3 = vertex cover]
  pair (3,3): dead 3, no factor 93, FACTOR 8, too big 1016 (median 28)
  P(B) is never in ideal(U) in the sample.
- Reading: the annihilator in the quotient ring is large (ideal(U) kills much), so 30 to 90 percent of cases are undecided by this
  test. Among decided cases a first-order factorization was found ONLY when a side is a vertex cover (34 of 34), the same pattern
  as radical 4 (round 299). Not a theorem: the 'too big' cases are open.
- Idea for the big cases (cheap, linear, necessary): P must lie in the span of the products b_i b_j of a basis of Ann modulo
  ideal(U)_4; and iterate: replace Ann by {R in Ann : exists linear combination...}. To test next round.

## 6kp (round 302) t = 5, 6-dim killers, RADICAL 2: NO first-order solution unless a side is a vertex cover (exhaustive, solver-free)
- r302.py = r301 test + (T1) span test for large annihilators: P(B) must lie in the span of the products b_a b_b of a basis of
  Ann modulo ideal(U)_4 (necessary: R_3, R_4 both lie in Ann). T1 decides EVERY large case for non-cover pairs.
- Full enumeration, 10 non-cover rep pairs x 651 U x 28 B = 182,280 cases: P in ideal(U): 0; factorization found: 0; undecided: 0.
  Per pair (dead by Ann < 2 / exact search no factor / dead by T1): (0,0), (0,1), (0,2), (1,1), (1,2), (2,2): 1073 / 11439 / 5716;
  (0,4), (1,4), (2,4): 649 / 8431 / 9148; (4,4): 225 / 7159 / 10844.
- Sample with a cover side (40 U): (0,3): 26 factorizations, 117 undecided of 1,120; (3,3): 8 factorizations, 476 undecided.
- PROPOSITION (solver-free, first order): a 5-pair decomposition of 2 C5 on a 6-dim killer K1 + K2 with a 2-dim radical needs
  K1 or K2 to be a vertex cover. With rounds 299/300 (radical 4): for the 625 pairs of two non-cover killers only radical 0
  (two formless pairs, P(B) = R_1 R_2 + R_3 R_4) remains at 5 pairs.

## 6kq (round 303) t = 5, 6-dim killers, radical 2, pairs WITH a vertex cover side: first order does NOT decide; exact SAT mostly UNKNOWN
- r303.py (r302 test, survivors recorded in r303_surv_0/1.json), 5 rep pairs x 651 U x 28 B = 91,140 cases:
  pair (0,3), (1,3), (2,3): FACTOR 612 (129 distinct U), undecided 2,108, no factor 4,958, dead by T1 10,166 each;
  pair (3,4): FACTOR 300 (59 U), undecided 2,828;  pair (3,3): FACTOR 200 (42 U), undecided 7,451, and 1 case with P in ideal(U)
  (the t = 4 radical-2 first-order solution of round 254, here with an empty fifth pair; also a first-order survivor).
  Totals: 2,336 certified first-order survivors (explicit factorization P(B) = R_3 R_4 mod ideal(U)), 16,603 undecided.
- No simple pattern: U contains the cover's special quadric c_r in only a minority of survivors.
- Exact SAT on 5 random FACTOR survivors (r303b.py: Darboux basis for B, slots [f1 f2 | f3 f4 | f5 - | f6 - | - -], sat/cdcl10,
  60 s): 1 UNSAT, 4 UNKNOWN. The own solver does not decide instances with a formless pair.
- State of t = 5 on 6-dim killers: radical 4 dead (R026); radical 2 dead without a cover side (R027), open with one
  (2,337 + up to 16,603 first-order survivors on 5 rep pairs); radical 0 untouched.

## 6kr (round 304) t = 5, 6-dim killers, RADICAL 0: no linear first-order obstruction found; explicit first-order solutions with a cover side
- First order: P(B) = R_1 R_2 + R_3 R_4 modulo (K), B nondegenerate 6 x 6, R_i free.
- Hand: (a) Lemma ANN has no linear analogue for two products (R_1 P = R_1 R_3 R_4; only R_1 R_3 P = 0, quartic in the unknowns).
  (b) The repo's R001 applies (second contractions of P lie in <R_1..R_4> + rank <= 8) but with 14 free variables rank <= 8 is
  a weak, non-linear condition. (c) With R_i in span(C) the identity forces rank B <= 4 (the 15 products are independent),
  so some R_i must leave span(C).
- Construction (hand, verified by r304.py): if side 1 is a vertex cover there are rho, alpha, alpha' (a basis of the dual of K1)
  and a quadric r_1 with C(alpha) C(alpha') = r_1 C(rho) (the FO2 property of round 245; r304.py: 12 triples for the cover rep,
  NONE for the 4 other reps). Then B = alpha ^ alpha' + rho ^ e_1 + e_2 ^ e_3 (rank 6) and
  R_1 = r_1 + e_1, R_2 = C(rho), R_3 = e_2, R_4 = e_3 satisfy P(B) = R_1 R_2 + R_3 R_4 exactly, for EVERY killer on side 2
  (checked for the 5 reps). So radical 0 passes first order on all 275 pairs with a cover side.
- Non-cover pairs: no solution of this family (no divisibility C(alpha) C(alpha') in ideal(C(rho))); the general case with R_i
  outside span(C) on both sides or with (1,1) parts is OPEN. No obstruction proved.
- Plan for second order (not run): given a first-order solution (B, R_i^(0)), the K-degree-1 equation is
  sum_k D_k Q_k^(1) + sum_i (R_i^(0) R_i'^(1) + R_i^(1) R_i'^(0)) = 0 with (L)_2 as in Lemma 3.4: LINEAR in the unknowns
  (s symmetric, R_i^(1)) once R_i^(0) are fixed; the first-order solution set is not linear, so one needs its parametrization
  (for the family above: r_1 modulo Ann(C(rho)), and the choices of e's).

## 6ks (round 305) reading round: my results against the repo's registry (R001 to R021); independent recomputations
- Dictionary: E = exterior algebra over F2 = squarefree ring; s(T) = sigma(a T) with sigma the repo's strength of a quartic.
- Regime: the repo's structural theorems need HIGH-RANK factor spans: R004 uniqueness needs minimum rank > 8t, R005 > 16t^2 + 8t,
  R006 (probe gadget; with A_i = 0 'additivity with a sufficiently high-rank block') needs probe rank > 4(t+s)q(2t+2s) + 4tq(2t+k).
  For Q = a T_C5 (n = 11, t = 3) the threshold 8t = 24 exceeds the number of variables: every instance of mine is in the
  complementary LOW-RANK regime. So R004 to R006 neither prove nor contradict additivity of s. Also a T1 + a T2 is not a sum on
  disjoint variable spaces (the two blocks share a), so even the form of R006 does not match; the disjoint analogue is
  a T1 + a' T2, and sigma(a (T1 + T2)) <= sigma(a T1 + a' T2) by the specialization a' -> a.
- R010 (divided powers) is useless on a T: gamma_2(a T) = 0 since every monomial contains a, so h_gamma = 1, while
  sigma(a T_C5) = 3 (R022) and sigma(a T_2C5) >= 5 (R025). The killer/graded method is a lower-bound tool exactly where R010 is blind.
- d(t): 'effective obstruction dimension' appears in R009 with the remark 'Original definition of d(t) required'; OPEN_PROBLEMS
  asks for d(1); F006 says it was set aside. The repo does NOT contain the definition. Not guessed.
- Independent recomputations (r305.py, output r305.out):
  R021 (i) rank of I_6 = 27 in a 28-dim space (quotient dim 1): CONFIRMED. (ii) none of the 10,795 two-dim subspaces N of V has
  D inside N ^ V, i.e. no 6-dim linear quotient kills D: CONFIRMED. (The tensor-power statement for general k was not checked.)
  R001: contraction identity with rank E <= 4t: 200 random instances (n = 24, t = 2, coordinate contractions): holds, max rank 8
  (bound attained). R011: the rank-8 upper-bound identity gamma_2(p1+..+p4) = (p1+p3+p4)(p2+p3+p4) + p3 p4: holds.
- Recommendation: use the exact tools as the repo's independent auditor on small cases, first R011 (sigma(gamma_2(A)) =
  floor(rank A / 4)): lower bounds for rank 8 (sigma != 1) and rank 12 (sigma != 2) by exhaustive/SAT means.

## 6kt (round 306) second-party check of R011 (sigma(gamma_2(A)) = floor(rank A / 4)) on small cases
- r306.py (output r306.out). Rank 8 (n = 8): Ann_2(Q) = 0, so Q is not a product (Lemma ANN): sigma != 1 INDEPENDENTLY of R010;
  with the 2-product identity: sigma = 2 confirmed. gamma_2(Q) = top monomial (3 matchings), consistent with R010.
- Rank 12 (n = 12): 3-product identity holds (upper bound 3). gamma_3(Q) != 0 (15 perfect matchings of K6, odd), gamma_4 = 0:
  lower bound 3 follows IF R010 holds; not confirmed independently (exact 'not a sum of two products' in 12 variables not run).
- Rank 16: gamma_4 != 0, gamma_5 = 0: consistent with sigma = 4 under R010.
- R010 mechanism checked numerically: gamma_2(A B) = 0 on 300 random products, gamma_3(A1 B1 + A2 B2) = 0 on 100 random
  instances (n = 12, sparse quadrics).

## 6ku (round 307) complete proof of R010 written (proofs/DIVIDED_POWER_BOUND.md in the repo)
- Gamma(Q) = prod over monomials (1 + tau m); additivity because (1 + tau m)^2 = 1; Gamma(A B) = 1 + tau A B because the
  nonzero terms of the tau^j coefficient are indexed by bijections (j! of them, even for j >= 2). No step failed.
  Holds for products of arbitrary positive-degree elements over F2. Top coefficient gamma_t = prod A_i B_i.

## 6kv (round 308) complete proofs of R001 and of R011 (first statement) written: proofs/BASIC_IDENTITIES.md in the repo
- R001: Leibniz for iota_x checked on monomials (overlap in one index: the two terms cancel in char 2). rank E <= 4t.
- R011: sigma(gamma_2(A)) = floor(r/2) for rank 2r: lower bound gamma_j(e_2(p)) = (2j-1)!! e_2j(p) + R010; upper bound by
  gamma_2(p1 + p2 + R) = (p1 + R)(p2 + R) + gamma_2(R).
- New point: gamma_j (monomial definition) is basis independent only on elements without linear part (Lemma B1).

## 6kw (round 309) R002 tested (no counterexample) and placed in the literature; a possibly STRONGER bound (floor(sqrt d)) is suggested
- Reading: every affine subspace of codimension d of the alternating forms contains a form of rank <= 2 q(d); equivalently an
  affine space with all ranks >= 2s has codimension >= s(s+1)/2.
- r309.py (n = 6): d = 2: all 98,298 pairs (first form a GL-representative): no failure; d = 3, 4, 5: 19,999 / 9,993 / 4,993
  random W: no failure. r309b.py (adversarial greedy, 400 restarts): largest affine subspace found with all ranks 6: dim 6
  (codim 9); with all ranks >= 4: dim 11 (codim 4). R002 predicts codim >= 6 resp. >= 3: consistent, not tight.
- Literature (web search, to be verified against the PDF): C. de Seguins Pazzis, 'On affine spaces of alternating matrices with
  constant rank', arXiv:2307.10347: for rank >= r = 2s the maximal dimension is dim - s^2 under a field-size hypothesis
  (|F| >= n - 1 or n - 2); F2 is NOT covered. Also arXiv:1102.4027 (rectangular matrices, codim >= binom(r+1,2), all fields).
  My greedy values at n = 6 (codim 9 = 3^2, codim 4 = 2^2) and the exact n = 4 case (Klein quadric: codim 4) match s^2.
- So over F2: R002 (codim >= s(s+1)/2) is unrefuted; the natural conjecture is the stronger codim >= s^2, i.e. a representative
  of rank <= 2 floor(sqrt d). Neither is proved here. Proof attempt (induction via fixing two rows e, f with beta(e,f) = 1 and a
  Schur complement) stops at: one needs a pair (e, f) for which the row map of the direction space has corank >= s.
- Follow-up (same round): R002 PROVED conditionally on the cited theorem (T) (affine spaces of nonsingular r x r matrices have
  dim <= r(r-1)/2): minimal-rank representative, cross-block perturbations c_M, rank(beta + c_M) = 2 rank(I + M), so I + L is an
  affine space of nonsingular matrices of dim >= r^2 - d. r309c.py: (T) holds over F2 for r = 2, 3 (exhaustive).

## 6kx (round 310) R003 upper bound proved (conditional through R002): proofs/KERNEL_SUPPORT_RANK.md in the repo
- T = sum A_i ^ B_i, Q = sum A_i B_i = 0; C = T(phi); phi|_W = <beta, .> with beta = sum_{k<=q'} x_k ^ y_k (R002, d = 2s);
  C = sum_k L_k and L_k = E_k by R001 with Q = 0: rank C <= 4 s q(2s).
- r310.py: s = 1 (bound 4): n = 6 exhaustive, 878,850 pairs with A B = 0: max rank 4, no violation; n = 8 sample 85,125: same.

## 6ky (round 311) half-dimension lemma reconstructed IN PART; R004 proved except in one boundary configuration
- H1: S_x = {T(x ^ y)} is a subspace of the support S, all ranks <= 4r, S_x = K_x^perp (K_x = {C in S : iota_x C = 0}).
- H2: a subspace U' of S with all nonzero ranks > 4r has dim <= r (S_x cap U' = 0 gives dim K_x >= u; a count of radicals gives x
  with K_x cap U' = 0, so dim K_x <= 2r - u). So dimension >= r + 1 always contains a low-rank element; dimension exactly r: open.
- H3: dim(S cap U) = 2r - c' and >= c with c' <= c: so >= r. Pure linear algebra.
- R004 follows except when r >= 2, dim(S cap U) = r (then dim U' = dim U = 2t, dim(U cap U') = 2t - r). r = 1 by R003.
- No computation this round (r >= 2 needs n >= 10 for a meaningful rank test).

## 6kz (round 312) R004 FULLY proved by second-party proofs (half-dimension lemma H4), using R001 only
- H1': E(x,y) is a sum of products l m with l in Lambda_x = iota_x(S), dim Lambda_x = dim S_x: rank of elements of S_x <= 2 dim S_x.
- H4: if U'' in S has dim r and all nonzero ranks > 4r: dim S_x <= r, ranks in S_x <= 2r, ranks in S_x + S_x' <= 4r, so
  dim(K_x cap K_x') >= r; good x (more than half of V^*) have dim K_x = r, so K_x = K constant on a spanning set: K = 0. Contradiction.
- R004: T = H + H', rank 2r <= 4t, dim(S cap U) >= r (H3), ranks > 8t >= 4r: contradiction unless r = 0.

## 6la (round 313) R005 reconstructed with complete proof: proofs/RANK_GAP_DECODING.md in the repo
- c_p = L_p + E_p; greedy basis by rank gap (dependence iff a combination of rank <= 4t|P|, needs R >= 16 t^2); coordinates unique
  by gap 8t^2 + 4t (needs R > 16 t^2 + 8t); D_k = sum_p lambda_{p,k} m_p = sum_j Omega_jk u_j is a basis of U; H has matrix
  Omega^{-1} in the basis D; mu injective on Lambda^2 U by Lemma H4; solve sum G_jk D_j D_k = Q.
- r313.py: planted t = 1, n = 28 (ranks 26): everything as predicted, runtime below 1 s.

## 6lb (round 314) R008 steps 1 and 2 proved; reading of steps 3 to 5
- Step 1: greedy centers at pairwise distance > 8t have distinct L-values: at most 2^{2t}; factor basis u_j = G_j + E'_j, rank <= 12t.
  Step 2: 2^{O(t^2)} skeletons; residual problem: find E'_j of rank <= 12t with sum G_jk (G_j + E'_j)(G_k + E'_k) = Q.
- Step 3 (gauge): J(l) = sum H_ij F_i ^ iota_{l_j} E_j. My reading (to verify next round): for l = (l_j), l_j in V^*, and y in V,
  replacing E_j by Lambda^2(id + y (x) l_j) E_j = E_j + y ^ iota_{l_j} E_j changes the quartic by y ^ J(l) exactly (the second-order
  term has y^2 = 0); ranks do not increase; if l_a(y) = 1 and y lies in the support of E_a the rank of E_a drops. So for a solution
  of minimal total error rank J is injective on the product of the duals of the error supports. Undefined in the archive: domain of
  l, 'legal', admissible y. Estimate: step 3 reconstructible with 80 percent.
- Step 4 (projection): only the target property and a reported family size 2^{O(t^2 log t)} poly(n); no construction. A random
  projection argument over F2 into dimension O(t^2) is plausible; the DETERMINISTIC family is the hard part. Estimate 40 percent.
- Step 5 (extension): shape of equations J_X(l) = b given; derivation absent. Estimate 35 percent.
- Checkpoint 10 lists the general FPT algorithm and unrestricted NP-completeness as Unresolved.

## 6lc (round 315) R008 step 3 (gauge normalization) proved: proofs/FPT_STEP3_GAUGE.md in the repo
- G1: Lambda^2(id + y (x) l)(C) = C + y iota_l C. G2: ranks do not increase, strictly decrease if g kills a support vector.
  G3: the quartic changes by exactly y J(l). G4: for a legal solution of minimal total error rank J is injective on the sum of the
  S_j^*. r315.py: G3 on 300 random instances.
- Consequence for later steps: dim im J = sum_j rank E_j <= 12 t * 2t = 24 t^2.

## 6ld (round 316) R008 step 4: existence proved; explicit universal family constructed (dimension O(t^2 log t))
- P0: Lambda^3 pi (w) = sum w(pi_i, pi_j, pi_k) f_i f_j f_k. P1: trilinear Schwartz-Zippel 1/8. P2: random pi into
  D = 3 ceil((N+1)/log2(8/7)) is good with positive probability.
- P3: M_alpha with rows rho in {r, rB, rB^2 : r <= N}, entries alpha^(rho a), over F_{2^s}: the T_r = (r, rB, rB^2) coordinate of
  z_a z_b z_c has lowest term alpha^(r omega), omega = B^2 a + B b + c injective; determinant has a unique lowest term: good for all
  but Delta = 3 N^2 (n+1)^2 n + N^2 n values of alpha. Family size poly(n, t), target dimension 3 N s.
- Deviation from the archive: O(t^2 log t) after iteration, not O(t^2); exponent of R008 not confirmed.

## 6le (round 317) R008 step 5 proved; complete second-party proof of deterministic FPT with exponent 2^{O(t^4 log t)}
- X1: E_j = Lambda^2(id + L_j) e_j (graph lift). X2: bidegree (3,1) part gives J_X(l^k) = b_k = Q_k + sum M_ij F_i^X g_j^k.
  X3: J_X = Lambda^3 pi o J o pullback is injective. Algorithm: skeleton x projection x tuples (e_j) x linear systems x final check.
- Time: 2^{O(t^2)} x poly x 2^{O(t^2 D)}, D = O(t^2 (log t + log log n)); (log n)^k <= n + k^{2k} + 16^k.
- Files in the repo: proofs/FPT_STEP5_EXTENSION.md, proofs/FPT_SUMMARY.md. No implementation, no end-to-end test.

## 6le-b (after round 317) user supplied ChatGPT's alternative step 4; audited: correct; R008 with 2^{O(t^4)} poly(n)
- pi_a(v) = (p_v(a_1), p_v(a_2), p_v(a_3)) over K = F_{2^h}, h = ceil(log2(12 n 2^D)); P_T has no cancellation (distinct exponent
  multisets); theta: Lambda^3_F2 K^3 -> Lambda^3_K K^3 gives P_T(a) != 0 => Lambda^3 pi_a (T) != 0; recursion halves above 256 (D+1);
  family size 2^{sum n_j} = 2^{O(D + log n)}. D = 48 t^2. All points check. Its step 5 equals my X1 to X3.
- Repo: sources/chatgpt-r008-step4-alternative.md, proofs/FPT_STEP4_ALTERNATIVE.md. 'HARD02' NP-completeness proof: not in the repo.

## 6lf (round 318) numerical self-audit of R008 steps 4 and 5: all tests pass
- r318a.py (step 5): 200 planted instances (dim X = 7, dim O = 3, m = 4, rank-2 errors): Lemma X2 identity 200/200; (4,0)
  identity 200/200; linear systems: unique in 131 (always the true solution), not unique in 69 (planted solution not minimal or
  projection not good: allowed), unique-but-wrong: 0.
- r318b.py (step 4, P3): lowest-exponent structure confirmed for r = 1, 2, 3; n = 6, N = 2, K = GF(4096): bad alpha per random
  W_3: 10 (once 14) of 4096, bound Delta = 3552; support vectors: 1 to 5 bad alpha.
- r318b.py (alternative step 4): theta(Lambda^3_F2 pi_a (T)) = P_T(a) in 120/120 random cases; implication never violated.

## 6lg (round 319) adversarial re-read of the R008 chain: nine points, no gap
- Clarifications: allow the empty skeleton (Q = 0); step 5 works with either projection family (alternative gives 2^{O(t^4)});
  budget D = 48 t^2. Characteristic two is essential in R001 signs, G3 symmetry and the kill y -> 0 in G4.

## 6lh (round 320) manuscript papers/fpt_theorem.tex written (6 pages, compiles): self-contained proof of R008 with 2^{O(t^4)} poly(n)
- Sections: setting; contraction lemma; clustering and skeleton; gauge normalization; universal projection (three-point evaluation,
  constant 256, budget 48 t^2); graph lifts and extension equations; algorithm with soundness, completeness, running time; remarks
  with provenance and review status. No author line, no priority claim.

## 6li (round 321) R028: additivity with a high-rank block proved (the A_i = 0 case of R006)
- Lemma K: all elements of the support of a rank-2r kernel element have rank <= 8 r^2 (basis of 2r contractions of rank <= 4r),
  or <= 4 r q(2r) by R003.
- T = H' + H_X + H_P in ker mu, rank <= 4t; (U_X + S) cap B = 0 because sigma = b + u has rank(b) + rank(u) > R; so
  H' = H_1 + H_P with independent supports, rank H' = rank H_1 + 2s and mu(H_1) = Q_X: sigma(Q_X) <= t' - s.
- Thresholds: 32 t^2 unconditional; 8 t q(4t) under (T). General R006 not addressed (definitions missing).

## 6lj (round 322) R029: probe gadget (R006) reconstructed and proved, threshold 8 (t + s + r)^2, using R001 only
- Identity: Q-hat = Q_res + sum m_{2j-1} m_{2j} + sum_{i>2s} A_i B_i with m_{2j-1} = A_{2j} + B_{2j-1}, m_{2j} = A_{2j-1} + B_{2j}.
- T = H' + H_0 has mu(T) = Q_res in Lambda^4 X, so p(T(x ^ y)) = p(error) has rank <= 2 rho; p of any element of Supp T has rank
  <= 2 rho^2: key step replacing Lemma K (no auxiliary lift needed, so the threshold depends on t only).
- (U_rad + S) cap M = 0; block form H' = W_0 + sum a_l ^ (m'_l + d_l) + sum m ^ m; rank = rank W_0 + 2 r_0 + 2s;
  projecting to X: sigma_mod(Q_res) <= t' - s - r_0.
- Earlier attempt via probe duals had uncontrolled Gram errors; the direct-sum argument avoids them.

## 6lk (round 323) probes lemma; R030 (divided powers modulo an ideal); MinRank correspondence refuted
- Probes B_i = sum_j u_j v_{j+i-1}: every nonzero combination has rank 2l (shifted leading indices).
- Lemma M: Gamma(Q + sum A_i C_i) = Gamma(Q) prod (1 + tau A_i C_i), so gamma_j(Q) not in ideal(A_i) gives sigma_mod(Q) >= j.
- Guess sigma_mod(gamma_2(F_0)) = min_c floor(rank(F_0 + sum c_i F_i)/4) is FALSE: F_0 = xa + yb, F_1 = xy: ranks 4 and 4, but
  gamma_2(F_0) = xayb = F_1 * ab, so sigma_mod = 0. Only <= holds. Hardness route needs a different base family.
- A separate hourly audit session now pushes to the same repo (audits/ directory): pull --rebase before push from now on.

## 6ll (round 324) R031: graph instances; sigma_mod(Q_C7) = 2; conditional reduction from 3-colourability (Claim X open)
- floor(alpha/2) <= sigma_mod(Q_G) <= mr(G)/2, mr = min rank of an alternating matrix with ones on non-adjacent pairs.
  mr <= 2 iff the complement is 3-colourable (vectors in F2^2).
- r324.py: no gap for N <= 5; C7: alpha 3, mr 4. r324b.py: Ann_2(Q_C7 mod I) has dim 14, exhaustive pair search: no product:
  sigma_mod(Q_C7) = 2 (control found). Same for C7 plus a chord.
- With R029 (s = 0, unpaired A_e): sigma(Q_G + sum A_e B_e) <= |E| + 1 iff sigma_mod(Q_G) <= 1. So Claim X
  ('Q_G = R R' mod I implies complement 3-colourable') would give NP-completeness of strength.

## 6lm (round 325) owner pushed R006_SHARP_FORCING.md, R007_LINEAR_HARDNESS.md, HARD02_CLIQUE_HARDNESS.md; R006 audited: no gap
- R006 sharp proof: pure (0,4) interference K = K_beta + K_B in ker mu; mixed (2,2) interference M = im R^sharp with ranks
  <= 4t q(k+2t) (R002 applied to W = span(A) + im alpha); lambda_i dual to probes and vanishing on D + M; alpha(h_i) = A_i;
  Gram J_2s + 0_r; symplectic completion; (4,0) part. All steps check. Conditional on the eigenvalue theorem cited for R002.
- Same definitions as my R029. Next: audit R007_LINEAR_HARDNESS.md and HARD02_CLIQUE_HARDNESS.md. Claim X (round 324) is on hold
  until it is clear whether HARD02 already gives NP-hardness by another route.

## 6ln (round 326) HARD02 (NP-completeness of QPD via CLIQUE and tensor subspace cover) audited: no gap
- Chain: CLIQUE -> SBVC on the incidence graph (budgets q, M - C(q,2)) -> TSC_{0,bL,bR} -> padding with private L x L identity
  blocks, L = 2K + 1 -> TSC_{2k,2k,2k} <=> sigma_U(z T) <= k for U = L2A + L2B + L2C (quotient ring degree 4 = z A B C)
  -> forcing with probes (threshold 8 t^2 + 2 t p). All steps check; r326.py confirms the section-5 identities.
- It avoids my Claim X: the ideal is chosen so that relative strength is exactly a tensor cover number.

## 6lo (round 327) R007 (3-SAT, t <= 86 m) audited by hand: no gap
- Anchor rigidity by R004 (2l > 8s); Lemma 2 (linear syzygy) checked; Theorem 3: forward identity and the five reverse steps
  (symplectic normalization, vanishing of mixed terms, local parts modulo U_0, guard table, projection to outputs) all check.
- Forcing by R006 sharp (conditional) or R029 (unconditional, n = O(m^2)). Exact gap t versus t + 1.
- No computation at faithful size (at least 42 variables for one clause).

## 6lp (round 328) papers/np_completeness.tex written (HARD02 manuscript, 6 pages)
- Sections: NP membership, CLIQUE -> SBVC, tensor subspace cover, equal budgets, relative strength, forcing theorem, composition.
- All proofs rewritten in full (symplectic completion lemma and invariance of Omega made explicit). No new claim.

## 6lq (round 329) owner's Phase A/B lower-bound file cross-checked; R032: sigma = 2 for XOR8 and AP8
- User (2026-11-29 evening): no external review, no new status label; stop reminding about external review.
- Owner's MASTER.md now says: current phase = explicit superlinear lower bounds for sigma; no SAT/ALG research, no hardness/FPT optimization.
- LB01..LB04 checked by hand: OK (minor: constant terms in LB01).
- r329.py (CNF for sigma <= t, any family), r329b.py (verification). XOR8, AP8: t = 2 SAT, verified. AP9, XOR10 at t = 2: unknown in 120 s.
- Observation: sigma = h_gamma in all decided cases with h_gamma >= 2.

## 6lr-a (round 330) R009: reconstructed definition of d(t) recorded (owner, via ChatGPT)
- d(t) = least d such that sigma(Q) > t implies some linear image in F_2^d has sigma > t. d(0) = 4. Table cells of the pasted message were lost.

## 6lr (round 330) caps of lower-bound methods (R033, F011); AP9 and XOR10 at t = 2 still unknown (400 s)
- M1 partition rank/bias <= n/6; M2 contraction criterion (new Proposition, from R001) <= n/4; M3 rigidity (R004) <= n/8; h_gamma <= n/4.
- Uncapped formulation: min rank over T0 + ker mu (alternating matrices of size C(n,2)): rigidity-type problem.
- Owner pushed 3daf9d7 (Phase B: residual divided powers, AP obstruction): to read next round.

## 6ls (round 331) owner's Phase B file cross-checked: LB05 (= Theorem M), LB06, LB07 OK; witnesses re-verified
- Gamma(AB) = 1 + tau AB holds for any A, B without constant term (k! matchings argument).
- Residual divided powers cap: floor((n-1)/3); attained by z * sum a_i b_i c_i (best explicit constant 1/3).
- R032 duplicates the owner's concurrent XOR8/AP8 result.
- Next: Phase C file (LB08..LB11; Q_p = sum x_a y_b z_{a+b} w_{a+2b}, p <= sigma <= p^2).

## 6lt (round 332) owner's Phase C_01 cross-checked (LB08..LB11 OK); R034: sigma(Q_3) in [3,4], R_{2,2}(Q_3) = 5
- Q_p = sum x_a y_b z_{a+b} w_{a+2b}. r332.py (three-pairing rank CNF), r332d.py (unrestricted sigma CNF), verifiers r332c/e.
- p = 3: rank sum 4 UNSAT for all 15 splits; (2,2,1) SAT; (3,3,0) SAT. Unrestricted t = 4 SAT in 12 conflicts (first product has no z!), t = 3 unknown (200 s).
- p = 5: t = 7, 10 unknown (150 s); (5,5,0) unknown (180 s).
- Next: read PHASE_C_02 (owner, 21b1e88: canonical MDS rigidity, cancellation tradeoffs); understand the structure of the t = 4 witness; look for a general O(p) construction.

## 6lu (round 333) owner's Phase C_02 cross-checked (LB12, LB14 OK; LB13 read only); p = 5 searches all UNKNOWN (F012)
- Owner: sigma(Q_p) <= (p^2+1)/2 (LB12); lifts inside S = span(F_c, B, D) have rank N+1 (LB13). With R034: at p = 3 minimum lifts are not in S.
- r333.py orbit ansatz (sum of p translates of k products): p=3 k=1, p=5 k=2 unknown.
- Owner pushed C_03 (half-space rigidity, rectangle rank amplification) and C_04 (exhaustive k=1 experiments, Q3 witness analysis): read next.

## 6lv (round 334) package installs work (python-sat: r334.py); C_03/C_04 cross-checked (partial); sigma(Q_3) <= 3 still undecided
- User (21:21): first settle sigma(Q_3) = 3 or 4, then p = 5.
- r335.py normalization (x0y0 -> e_1, z0w0 -> f_1 using S_4 action of tetracode automorphisms; two more columns). t=4 SAT (control); t=3 unknown 570 s (CaDiCaL, Glucose).
- r335b.py: owner's LB18 annihilator test and masks reproduced.
- PLAN: grade by x-degree. Degree 0: sum F_i G_i = 0 on (y,z,w), 9 variables; degree 1 linear in A^(1), B^(1); degree 2 linear in A^(2), B^(2); degree 3: A^(2) B^(1) + A^(1) B^(2) = 0.
  Also restriction x1 = x2 = 0 gives a 3-product decomposition of x0 * T (tight case of Theorem M): T in the ideal of the six linear forms a_i, b_i.

## 6lw (round 335) sigma(Q_3): still open; pycryptosat installed; key structural facts
- CMS: t=4 SAT 0.6 s; t=2 unknown 60 s (!), t=3 unknown 280 s. Orbit ansatz k=1 unknown.
- One-variable extension is LINEAR: Q = sum (A_i + v c_i)(B_i + v d_i) iff iota_v Q = sum c_i B_i + d_i A_i.
- sigma(Q_3 | x2=0) <= 3 (11 variables). x-degree <= 1 relaxation SAT; <= 2 unknown.
- Counting: generic strength ~ (n-2)(n-3)/24 = 3.75 at n = 12; caps (n-1)/3 = 3.67: n = 12, t = 3 is the first instance beyond all caps.
- Restricted tight Theorem M case has no rigidity (dim L in {4,5,6}).

## 6lx (round 336) correction of my counting; division of work with the ChatGPT session; case (5,4) data
- WRONG in 6lw: generic strength at n = 12 is >= 5 (lift variety dim t(2N-2t-1): 375, 492 < 495); first n beyond caps is 11.
- User (22:04): skip the audit of C_07/C_08, do the remaining cases. User (22:07): division of work proposed by ChatGPT accepted.
- Owner's LB25..LB28: after deleting a group, (rho, r) in {(5,4),(6,6)}. ChatGPT constraint in (5,4): P T_a = l_a P C_0, P = F_2 G_2 = F_3 G_3.
- r340.py: pure(A_1) = 0: x-degree <= 1 SAT (92 s), full unknown (120 s).
- PIPELINE to build (r341): pure 6-tuple -> linear degree-1 systems -> residual degree-2 bilinear system -> verdict. Test on the pure data of the 4-product witness (t = 4 version must answer YES).
- r341.py pipeline works: t=4 pure data -> YES verified; t=3 candidates (relaxation solutions, incl. (5,4)) -> NO instantly (d = 12, 17).
  Remaining task = complete enumeration of pure data (rank 4 / rank 6 kernel lifts on W with T_a in W*U_0).

## 6ly (round 337) case (5,4): slice filters vacuous (F013); identity gamma_3(T(c)) = l(c) C_0 gamma_2(T(c)); support of rank-4 kernels <= 8 (sampling; = owner's LB29)
- Gauge: if lambda(l(c)) = 1 then WLOG C_0 = B(c) + l(c) w, B(c) = iota_lambda T(c), w = iota_lambda C_0.
- ChatGPT (22:25): LB29 (support <= 8, min rank <= 4 in U_4, via pencils), LB30 (products of j > t + h_gamma support factors vanish), LB31 (hyperplane reduction; branch b = 0: 7914 of 130816 (lambda, c) survive).

## 6lz (round 338) branch b != 0 of (5,4): derivation inside H, completion sizes; owner's LB32/LB33 (graph-lift recovery) close b = 0 except 210 pairs (12 orbits)
- b != 0 mod w has the same shape as the 2-dimensional leftover of b = 0. Completion enumeration needs compiled code.
- Relaxation solutions fail already on one degree-2 pair; an x2 = 0 solution fails at T_2 not in W*U_0.
- Proposed split: this session takes b != 0 (C implementation of projected-kernel completion + recovery); ChatGPT: 12 orbits and (6,6).

## 6ma (round 339) SCOPE CHANGE by the owner/user: Q_3 decision FROZEN; active = R034 generalization (upper bounds for Q_p)
- Owner's LB34: sigma(Q_p) <= p^2/3 + O(p) via a three-row translated gadget (b-translation orbit of one product covers 3 rows; corrections x x' * D shared).
- Second Q_3 witness archived (r341_Q3_t4_second_witness.txt).
- r349.py: gadget search with free x-degree-2 residual. p=5: 3 rows SAT (11 s; A = x0w3 + x2z0 + y3z4, B = x1w2 + x2z3 + x2z4 + y3w3 + y4z4); 4, 5 rows unknown (260 s).
- Idea: m rows per orbit with C(m,2) corrections gives p^2/m + p m/2, i.e. O(p^1.5) at m ~ sqrt(2p), if m-row gadgets exist.

## 6mb (round 340) R035: gadget criterion T_a in Tr(W P) + Tr(W P'), corrections in Lambda^2 X (x) I_2 (dim (9p-3)/2); max 3 rows/product in all searches
- Plane model: invariant yzw cubics O(u,v), u = z - y, v = w - 2y; T_a = O(a,a). yz monomials -> horizontal lines, yw -> vertical, zw -> slope 2.
- Fourier picture: six cyclic modules in three directions s, t, t+2s; targets are functions of s+t.
- Counting says m ~ 1.5 generic; structured gadgets reach 3. SAT: 4 rows (p=5,7), 5 rows (p=5), k=2 with 7 rows (p=7) all unknown.

## 6mc (round 341) exhaustive p = 5: no 4-row gadget (|P'|<=1,|P|<=6; <=2,<=4; <=3,<=3); H-invariant model -> problem (star)
- (star): lines of classes i=const, j=const, i+2j=const in Z_p^2 get subspaces of K^p; e_{i+j} in the sum of the three at every point; minimize total dimension = R^H_bal(Q_p); sigma^H >= R^H_bal/6.
- Two-class version: U_i, V_j with e_{i+j} in U_i + V_j; known solutions cost p^2; lower bound p. Rigidity flavour: rank(Pi_j + D_j U) for all shifts j.
- Next: brute force (star) for p = 3 (over F_4) and the two-class version for p = 3, 5 to guess the minimum; try to prove Omega(p^2).

## 6md (round 342) problem (star): data and bounds (R036)
- two-class min: p=3: 6; p=5: 15 with dims (1,2); p=7: between 28 and 35 for uniform dims. three-class p=5: 15 with (1,1,1).
- rigorous: >= 2p^2/(p+1) (polynomial multiplication subtensors). heuristic: 0.59 p^2 (two), 0.55 p^2 (three).
- covariant families cost >= p^2. So H-invariant constructions look quadratic; subquadratic needs no order-p symmetry of this kind.

## 6me (round 343) R037: sigma^H(Q_p) >= p^{1+log_7 2}/12 (H = translation subgroup of order p fixing a variable group)
- Key inequality for (star): P injective for i+j  =>  |P| <= sum of dims over the U-, V-, W-lines meeting P (kernel trick on U_i, direct sum by disjoint coordinate sets).
- Averaging over translates: min(star) >= p |P| / max |pi_k P|.  Point sets: Katz-Tao {0,1,3}^2 off-diagonal, mapped by (a,b) -> (-2a, a+b), base 7 digits: 3^k lines per class, 6^k points.
- Two classes: p^{3/2}. Method capped at p^{3/2}. Owner's step 3: template covers at most 3 rows; Q_5 <= 12.

## 6mf (round 344) R037 self-check passed; exponent 1 + log_6 2 = 1.387 (random multipliers instead of base-7 digits)
- r355.py: p=5, F_16: blocks of the gadget-orbit lift: support, block ranks (0,5,10) = F_2 flattening ranks, character vectors: all OK.
- Method limit for three classes: p^{2 - 6/11} (Katz-Tao 11/6). Two classes: p^{3/2}.

## 6mg (round 345) generic subgroup: problem (star star), method gives only linear (F014); symmetrization limit recorded
- Z = s^perp = F_p^3, target indicator of a plane, three families of planes with row axes alpha, beta, gamma respectively.
- r356.py (invariant balanced rank by SAT, p = 5): inconclusive except (3,3,3) UNSAT for the x-fixing shift.
- Owner: lambda = 3 variant co-primary; harmonic two rows have exact strength p (LB38-LB39).

## 6mh (round 346) R038: general lambda and all four subgroups: half-rank >= p^{2 - log_3 2}/18 (triangle configuration, 2 values per small direction, 3 in the target direction)
- General reduction: l_g = a, l_k = mu_k a + nu_k b; plane sum nu_k r_k = 0; target index tau = sum mu_k r_k; four pairwise independent forms.
- Relative to owner: LB11 (full G, p^2/6); R037/R038 (order-p subgroups fixing a group, p^1.37..1.39); LB34 upper p^2/3 in this model.

## 6mi (round 347) manuscript papers/invariant_lower_bound.tex written (R037/R038), formulas re-derived: no change

## 6mj (round 348) configurations by search: lambda=2: (m0,g0) = (4,10) -> 1.3979; lambda=3: (3,7) -> 1.4354 (x-fixing subgroup)

## 6mk (round 349) star cost induced by LB34: 23,47,117,165 (p=5,7,11,13) ~ p^2; direct p=7 cost 30 SAT, 21/28 unknown; descent factor ord_p(2); Frobenius-stable solutions lose nothing

## 6ml (round 350) r356 p=5 x-fixing shift, totals 11..20: all UNKNOWN (130 s). F015. Balanced route not expected to beat 12 / 25.

## 6mm (round 351) point-set step = sums-differences SD({0,1,inf}; 1-lambda). lambda=2: exponent 2-1/1.77898 = 1.4378 (Lemm), ceiling 2-6/11 (Katz-Tao). lambda=3: >= log7/log3. R039. C search skipped (superseded).

## 6mn (round 352) all four subgroups share SD_lambda (orbit of 1-lambda). lambda>=3: weighted 7-point configuration gives SD >= 1.8394 (opt 1.84018), exponent 1.4563 > lambda=2 ceiling 1.4545. r360.py.

## 6mo (round 353) SLSQP entropy optimizer r361: SD_3 >= 1.8505 (4x3 grid), SD_4 >= 1.8798, SD_5 >= 1.8930 (certified by rounding); exponents 1.4596, 1.4680, 1.4717.

## 6mp (round 354) manuscript section 6 (R039); type-class lemma: lambda >= 3 exponents need only certified entropies.

## 6mq (round 355) r362 (lambda parameter in r350): lambda=3 never 3 rows (p=7: 0/82876 valid; p=11: 0/23533); lambda=2 control 61/25393.

## 6mr (round 356) k=2 products per orbit, lambda=3: gadget P1=y0w0|y0z1, P2=y_b w0+z2w2|z2w0, b=-4/3, covers rows 0..4 (verified p=7..199). sigma <= 2p floor(p/5) + (p mod 5)p + (9p-3)/2. R040. lambda=2: k=2 gave max 6 (no gain).

## 6ms (round 357) closed form of the 5-row gadget for general lambda: c=lam-1, beta=-(lam+1)/lam, c1=(lam^2-1)/lam, c2=(lam-1)^2/lam; hand proof (9 products); r367 3721 cases ok. Chain idea: k products -> 3k-1 rows?

## 6mt (round 358) hub-and-spokes: hub y0w0|y0z_gam; Z-spoke v: rows v{lam,1-lam,-lam}; S-spoke t: rows t{lam-1,lam,lam+1}; 1+m products -> 2+3m rows (r370: 108 verified). Greedy packing ~85%. Open: perfect packing, true corrections, 4-row product.

## 6mu (round 359) r371: exact packing (RC2) perfect or -1; corrections rank ~1.2p; FULL decompositions lambda=3: p=11: 57 (<61), 17: 121, 19: 172, 23: 254, 29: 380, 31: 405, 37: 563, 41: 702, 43: 736. Witness json + r372 verifier. R042.

## 6mv (round 360) r373 (extra hubs, packing choice): lambda=3: 25,57,77,121,152,228,347,369,519,658,691 (p=7..43). lambda=2: 26,56,77,134,151,228 (worse than LB34 49,71,109,141,193: corrections ~p vs p/3). R043.

## 6mw (round 361) tiles mod N=2+3m (lambda=3: N=5,8,11,17,20,32,44,59,68): sigma <= ((1+m)/(2+3m)) p^2 + O(p); best 23/68. Residual: yy/zz/ww classes invariant under row translation, yz/yw/zw not. R044.

## 6mx (round 362) rows <= number of cross pure monomials (proved). r377: 4-monomial spokes on hub y0w0, p=11: max gain 3 (lambda 2, 3; shapes 3+1, 2+2). Conjecture: k products -> <= 3k rows.

## 6my (round 363) joint cancellation (mode B): max 6 rows / 2 products (p=7, lambda 2 and 3). lambda=3 gadget: P1=z0w0, P1'=y_c w_{-3}+z0 w_e, P2=z1w0, P2'=y_g w0+y_{c+1}w3, c=1/2, g=-1, e=17/4; rows {0,3,3/2,-3/2,-9/2,-17/8}. Tiling by affine images pending.

## 6mz (round 364) section-16 gadget fails for p >= 17 (4 rows for p >= 19; no six-row solution in the normal form at p = 17). Sporadic. F016.

## 6na (round 365) r381 exact h-invariant decompositions, p=5, lambda=2, k=2, e=0: shift (1,1,2,3) UNKNOWN 476 s; shift (0,1,1,2) UNKNOWN 476 s. Not calibrated (LB34 shape k=2, e=3 at x-fixing should be SAT). F017. User asked (08:41 PT) for reports in the style of the owner's LB46 report.

## 6nb (round 366) calibration: (0,1) k=5 e=0 SAT 0 s; k=2 e=3 (13, LB34 shape) UNKNOWN 242 s. Encoding useless as is. F018. Next: two-step method for a shift fixing no group.

## 6nc (round 367) r382 restricted: (0,1) 13 SAT 0s, 12 SAT 21s, 11 UNKNOWN; (1,1): k=3 e=0 (15) SAT 4s; 10, 12, 13 UNKNOWN. Next: p=7 shift (1,1) k=3 e=0 = 21 < 25.

## 6nd (round 368) p=7 (1,1) k=3 lambda 2,3 UNKNOWN; k=4 UNKNOWN; doesn't scale. F019. Next: structure of the p=5 three-orbit witness (minimize support), then structured ansatz at p=7.

## 6ne (round 369) r383 sparsest (1,1) three-orbit solution, 11 monomials: y3w0*x4z2; (x1z3+z4w0)(x1w0+x3y1+y2w0); (x3z3+z2w3)(x1y1+y0w3); junk x1x3y1z3 cancels; ratio 5/3 diagonals per orbit product.

## 6nf (round 370) r384: shift (1,1), 2+2 products: max 2 diagonals (p=5,7; lambda 2,3 identical counts). F020. Next: 3+3 designed products.

## 6ng (round 371) r385 designed 3+3 for shift (1,1): with junk<=2 only 1 diagonal (p=7,11; lambda 2,3). F021. Direction closed. Next: prove the three-rows bound for one product with P' a single monomial.

## 6nh (round 372) r386 single product, P' monomial, connected P <= 4 monomials, Tr(P m0)=0: max 3 rows lambda=2, max 2 rows lambda=3 (p=7, 11). No hand proof.

## 6ni (round 373) line picture: invariants (j-i, k-lam i); yz -> horizontal, yw -> vertical, zw -> slope lam; rows = diagonal; {0,inf,1,lam} harmonic iff lam in {-1,2,1/2}. Non-yzw types give extra constraints. Proof of the bound pending.

## 6nj (round 374) star lemma: non-yzw parts = XOR of stars centred at line values; supports pinned by singly occupied lines (|alpha| <= #centres + 1). Case analysis pending.

## 6nk (round 375, new working mode: longer rounds, two tracks) r390: LB34 corrections = residual rank. r391 kernel local search: p=5 -> 12, p=11 -> 48 (R045, verified witness), p=7,13,17,23 no gain. Tile search N=71 (RC2) stalled 42 min, killed. r386/section 25 duplicates owner's LB38 for lambda=3.

## 6nl (round 376) r392 (r391 from json): lambda=3 p=11 57->56 (R046); p=7,13,17 no gain. lambda=2 p=13,17 long multi-row: no gain. p=11 saving removes chain end (0,1); restricted-row searches fail.

## 6nm (round 377) r393 exact correction-rank SAT: lambda2 p7 24 SAT 2s (r=2 UNKNOWN), p11 48 SAT / 47 UNSAT, p13 70 SAT 196s, p5 12 SAT/11 UNSAT; lambda3 p7 24 SAT / 23 UNSAT, p11 55 UNKNOWN. R047. Pattern: LB34 - 1 at p = 7, 11, 13.

## 6nn (round 378) r393: lambda2 p17 108 SAT 71s (107 UNKNOWN), p19 140 UNKNOWN; lambda3 p13 76 SAT 361s. Rows needed: p7 {0,1} or {3,5}; p11 {0,3,9} only; p13 {0,1}. R048.

## 6no (round 379) LB34-1 for all primes 7..43: rows {0,1} (p=1 mod 3), {0,3,p-2} (p=2 mod 3), fast SAT. lambda3 p17 120. Minimal delta 4 monomials (MAXDELTA=3 UNSAT at p=7): triple gadget A+=x0 y_u, B+=x0 w_v; monomial product (P=z_c w_d) A+=x0 w_d, B+=x1 y_e. R049.

## 6np (round 380) R050: p=1 mod 3 proved: A0 += x0 y_b, B0 += x0 w_{2b+2}, A_mon += x0 w_{3k+2b}, B_mon += x1 y_b; Delta = x0x1 R01(0) exactly. p=2 mod 3 closed form (8 monomials, rows 0,3,p-2) verified 11..59; Delta = x0x1R01(0) + blocks (0,2),(3,4),(0,p-2),(0,p-1). lambda3 p19 151.

## 6nq (round 381) p=2 mod 3 proof: Delta = x0x1 R01(0) + (x0x2+x3x4)T4 + x0x_{p-2}T2 + x0x_{p-1}R12; R02(0)+T4 = T2 -> merges. R050 all p >= 5. LB34-2: rows near second chain end UNSAT (p=7,13); unrestricted UNKNOWN.

## 6nr (round 382) R051 lambda=3 gadget explicit corrections 4T+1 (N23 = Tr(y0 y-1) shared). Manuscript upper_bounds_Qp (3 pages) written and sent.

## 6ns (round 383) R052: hub/spoke residual blocks: hub 1 (zw), Z-spoke 2 zw + 2 ww (shared), S-spoke 1 yw + 1 yy (shared) + 2 yz; tiles explicit; N=68: 23/68 p^2 + 320 p + 39. lb34-2 p7 UNKNOWN.

## 6nt (round 384) lambda3 r373 p=47..67: 850,1065,1253,1350,1597 verified. LB34-2 p13: rows near 2nd chain end UNSAT; bigger sets UNKNOWN. R052 linear-term reduction not done (uncovered rows are combs, not intervals).

## 6nu (round 385) r397 richer classes: calibration fails (12 not found in 174-203 s). F022. Parallel CMS runs got killed (memory?): run sequentially. r393 at p=47 lambda3 too big to build in 120 s.

## 6nv (round 386) r398/r399 complete enumeration single product P'=m0, |P|<=3: lambda3 max 2 (p<=31 / p<=19), lambda2 max 3; count of 2-row products lambda3 |P|=2 = 36(p-1). R053. p=71 lambda3 r373 unfinished.

## 6nw (round 387) r400 graph criterion = LA (0 disagreements). R054 proof: same type -> 1 row; different types -> rows in {r0,r1,r2}; 3rd row iff type(m0)=type(m2), m2 shares a0 with m0, two diagonal conditions -> lambda in {2,1/2,-1}. Manuscript 4 pages with R052, R054, table p<=67.

## 6nx (round 388) share1+pair -> extra monomials are g^{+-e} m0, <= 2 rows (proof). share3 p=23: lambda3 max 2 (1056 = 48(p-1)), lambda2 max 3 (88 = 4(p-1)). Heredity: all multi-row share3 products dominated by a <= 2 sub-product (p=11 lambda 2..10, p=13 lambda2). R055.

## 6ny (round 389) R056 share3 proof: peeling (private classes), single gamma/delta prune H_u,H_w / H_v,H_w; only 3-row case alpha+beta+gamma reduces to R054 (ii); 3e=0 excludes mixed. r404 by kinds confirms. |P|<=3 done.

## 6nz (round 390) r405 |P'|=|P|=2: max 2 rows p<=29 both lambda, histograms identical, 12(p-1) two-row. Grounded only <= 8 classes. Manuscript section 5 full proofs. R057.

## 6oa (round 391) Lemma A: sharing pair grounds only [s x y]. Extremal R057 configs: P'=s(l'), P=s'(l) decomposable. C1 one row/grounded component; C2 non-sharing pair -> <=1 row; verified p=13,17,19. R057 p=31 ok. Three-rows conj trivial for <=3k monomials (rows<=monomials).

## 6ob (round 392) r408 share-only |P|=4 p11 max2; p7 k5 max2, k6 max1; lambda2 k5 max2. r409 hill climb |P|<=6 p11: l3 best2, l2 best3. More monomials do not help. C1/C2 proofs not done.

## 6oc (round 393) r410 general P'<=3,P<=4 p11: l3 best2, l2 best3. r411: R057 rows = union of rows from each pair's grounds. C1/C2 still unproved.

## 6od (round 394) r412: component of K0 size 1 or 3, path K0-pi1-v-pi0-w; K0 has no pi0 edge (proved). Manuscript sec 6 updated, sent.

## 6oe (round 395) r413: comp(K0) = {K0} or path K0-v-K1 (joins grounds), <=1 row. r414: C2 rows only if P=P' or all four cross pairs share. Proofs open.

## 6of (round 396) C2(a) P=P' proof: G1,G2 on line l(a_alpha b_beta). All-sharing: c,d=(a_i,b_j); disjoint -> P+P'=(a1+b_j')(a2+b_j). Joining: g^e c = a with g^e s'=s -> K0-v-K1. r415 confirms.

## 6og (round 397) r416: pi1 edges at K0 only via pairs {s,x},{s,y} with s->s (or grounding); {x,y} or s->other never (p11,13). e=0 {x,y} case proved (forces d=a, grounding).

## 6oh (round 398) R058 proof: case (1) {x,y} pair: e=0 grounding, e!=0 profiles/f=0 -> d=c; case (2) reversed orientation: alpha/beta subcases -> d=c or x=y; middle vertex pairs {y,g^e y'} has no S-var. Rows: K0,v on l(b). Open: non-sharing pairs.

## 6oi (round 399) manuscript Prop two binomials (R058 + C2(a)). Non-sharing partner classes 1-4 (SS/self-cancel; S0S0; S0/0S incl P=P'; 00/00). Rows only P=P' and SS/SS (r414).

## 6oj (round 400) Lemma Z: f=indicator of all yzw classes kills both equal-type pairs -> 0 rows. One equal-type pair: <=1 row (data). Disjoint-pair classes counted p11.

## 6ok (round 401) Lemma M: f = indicator of pi_E-components avoiding L_D. Rows <= 4 candidates for mixed; data <= 1. Leaf-level analysis needed to close R057.

## 6ol (round 402) Lemma E: disjoint equal-type pair -> partner equal type -> 0 rows. r419: remaining covered rows are grounded classes themselves. Need: non-grounded rows not covered.

## 6om (round 403) r420: remaining configs: 4 grounded classes, all isolated. Isolation lemma -> R057 all primes. Proof = exclude translate coincidences of pairs of G.

## 6on (round 404) CORRECTION: grounded classes not isolated (10560 edges, r421), but components contain only grounded classes. Lemma to prove restated.

## 6oo (round 405) Remaining R057 = SS/SS only: (A) matching, s0=s1, 1320 cfg; (B) partner shares, s0!=s1, 5280 cfg; max 1 row each. Next: prove <=2 for A, B.

## 6op (round 406) R059 DONE: classes 2,3,4 impossible for diff-type disjoint pair (profiles); family A: span <g1,g2,h,h'>, units only g1,g2 on l(alpha beta); family B: span <K,Q> on l(d). R057 all primes.

## 6oq (round 407) r423 audit ok (A: units only g1,g2; B: span <K,Q>). Manuscript Thm 8 = R059, sent.

## 6or (round 408) R060: P'=m0, P all of type(m0): only t in W gens carry yzw; per line shifts of sigma_L; unit vector forces single line. r424 confirms. General mixed-type P open.

## 6os (round 409) R061: trace forces non-sharing m to be g^{+-f} m0 (droppable); W-group T in {0, Gamma_W}; Gamma kills U-group, Delta kills V-group; cases both nonempty and single other type done (<=2). Open: Gamma!=0=Delta with A u B, and Gamma=Delta=0 mixed A,B.

## 6ot (round 410) R062 proof: Gamma!=0=Delta: V-group yzw on disjoint parallel gamma-lines; clearing one gamma-line fixes T up to v0 (E_{v0}=0 mod grounds) -> 1-dim -> <=1 row off it, <=1 on it, + r0 = 3. Conjecture k=1 monomial P' done.

## 6ou (round 411) r425 audit: max 3 only harmonic, lambda 3,4 max 2 (P up to 15). Manuscript Thm 9 (7 pages).

## 6ov (round 412) |Gamma_W|>=3 -> <=2 rows (choose gamma-line avoiding both rows). 3-row configs at lambda2 contain R054 pair, single gamma/delta. Open: |Gamma_W| in {1,2}.

## 6ow (round 413) R063: |Gamma_W|=2: rows on both gamma-lines at same position x lie on l(u0 x) -> <=2; |Gamma_W|=1: third row forces |B|=1, A_V subset {g^e v0}, d=g^e v0 -> R054 (ii) -> harmonic. Monomial P' fully settled.

## 6ox (round 414) r427 audit ok (3-row only |Gamma|=1,|B|=1 at lambda 2). Manuscript Thm 9 with non-harmonic 2. 7 pages sent.

## 6oy (round 415) r428 fixed binomial P', P<=6, p11: l3 max 2, l2 max 3 (only monomial P). Symmetry: R062/R063 cover |P|=1. Next: |P'|=2 arbitrary P proof.

## 6oz (round 416) r429 p7 P'=s(x+y): |P|=2 max2, |P|=3 max 1 (l3) / 2 (l2). Proof plan noted.

## 6pa (round 417) r430: valid P for P'=s(x+y): no 00 monomials; two-type P': S0 has type(a), 0S type(b). Proof pending. Note: k>=2 is the real crux of the three-rows conjecture.

## 6pb (round 418) Two-type sharing binomial: S0 monomials type SX (z in Y impossible: single S var), 00 monomials are translates g^f a / g^f b; whole translates g^f P' droppable. Open: show translates come in whole copies.

## 6pc (round 419) R064 normal form: D_a=D_b symmetric (A,B,C classes), one-sided monomials pair (x,s'),(y,s'); P = sigma(x+y)+sL+eps xy. Next: rows for normal form.

## 6pd (round 420) r431: normal forms valid, max 2 rows even harmonic. eps=1: E_t (t in Y) killed by private Y2X class {t,y,x}; Y-group one vector. Remaining S-group (l(xy)) and eps=0.

## 6pe (round 421) normal form eps=0,L=0: T subset y0 + cap_c (c - C0). X/Y interaction at SX-SY intersections remains. Low marginal value; B recommended.

## 6pf (round 422) Wrote map of single-product results (sec 76). Normal form |C|=1 = R058. |C|>=2 open.

## 6pg (round 423) R065: shift-of-support argument; Y-span <K0,E_y0>; <=1 row for 2<=|sigma|<=p-2. Remaining: L!=0, eps=1, degenerate full sigma.

## 6ph (round 424) r433: eps=1 dims (2,2); eps=0 large dims only for sigma empty (P=sL, all contain s). Next: sigma empty case via line argument; sigma nonempty with L via shift-of-support.

## 6pi (round 425) R066 sigma empty: spans <K0,Y1,Y2> disjoint supports, or set B copied on parallel lines; eps=1 via sec 74/R059. Remaining: sigma nonempty with L.

## 6pj (round 426) r434 audits ok; mixed (sigma, L nonempty) <=1 observed; L-edges couple t and t-c.

## 6pk (round 427) mixed equations: beta_t chained with beta_{t-c} iff y0-c in L_Y; r435 targeted coupling cases max 1 row.

## 6pl (round 428) finite support if some c uncoupled. Pivot: test k=2 (sum of spans) for 7 rows.

## 6pm (round 429) r436 k=2: l3 max 5 (=R040), l2 max 6. Cross-product cancellation gives +1 over 2+2.

## 6pn (round 430) r437: k=2 lambda3 still 5 with binomial P'; k=3 lambda3 8. Pattern 3k-1 = hub-and-spokes. Refined conjecture.

## 6po (round 431) k=4 l3 p11: 11; k=3 l2: 9. p=13 pairs give 6 rows for lambda 3,5,8 (lambda^2+lambda+1, lambda^2+1 = 0 mod 13). F023. Record p=13 lambda3 (76) may improve.

## 6pp (round 432) r440 builds witness from pure parts; p13 pair route 82 (corr 17) > 76. SAT rank<=10 UNKNOWN. F024.

## 6pq (round 433) p11 4-prod 11 rows -> 65 (corr 21), SAT unknown. F025. Row-max alone insufficient.

## 6pr (round 434) manuscript sec 6 updated with k-product evidence and single-product summary.

## 6ps (round 435) lambda3 special primes for pairs: 7 (l^2-l+1), 13 (l^2+l+1). p=11,19 give 5. Pair 6-rows rare.

## 6pt (round 436) six-row pairs: alone 2+1 rows, combined 6. Structure: product2 = y_a w_b | y_a(w_c+w_d) (R060 type), product1 alpha+delta. Next: 5-parameter exhaustive scan over primes.

## 6pu (round 437) CORRECTION: p=11 six-row pairs exist (10/54450). 3k-1 evidence withdrawn (F026). If pairs exist for large p: density 1/3 for lambda3 (vs 23/68). Next: exhaustive p=17,19 chunked.

## 6pv (round 438) r442c: p17 exhaustive no 6; p19 half no 6. Remaining p19 indices 248063-380000 and 628024-994194.

## 6pw (round 439) p19 99% no 6. Six-row pairs = small-prime coincidences (11 = l^2+2, 13 = l^2+l+1). Density 1/3 for lambda3 unsupported.

## 6px (round 440) manuscript sec 6 corrected. Recommended stopping heartbeat to user.

## 6py (round 441) r443 mixed normal form: dim yzw span 2-4, <=2 yzw units (any classes). Proof pending.

## 6pz (round 442) Mixed normal form: K0 always unit; (1,1) exhaustive p=7,11: <=2 units, rows <=2 (lam 2) / <=1 (lam 3). p=13 timed out.

## 6qa (round 443) (1,1) case: second unit iff eps=0 and l in g^{d,-2d}{x,y} (sigma=g^d s). Exhaustive p<=13 all OK.

## 6qb (round 444) R067 proved (mixed |sigma|=|L|=1). Next if continued: |sigma|=1, |L|>=2 by the same group-decoupled pair equations.

## 6qc (round 445) R067 in manuscript. (1,2) exhaustive: same bound, same 2-unit count as (1,1); eps=1 can give 2 units.

## 6qd (round 446) (1,2) second unit: eps0 L={g^-d a,g^-2d a}; eps1 L={g^d x,g^d y} or {g^-d/2 x, g^-d/2 y}.

## 6qe (round 447) R068 support lemma proved; remaining for |sigma|=1: coincidence types + eps=1.

## 6qf (round 448) (1,2) eps0 unit = (x-2e,y-c) proved; full uniqueness and eps1 families open; p13 lam3 data <=1 row.

## 6qg (round 449) R069 proved. (1,2): all observed second units explained; uniqueness remains.

## 6qh (round 450) manuscript has R067-R069; (1,2) uniqueness needs S-group support lemma + type argument at p>=17.

## 6qi (round 451) R070 proved. Remaining for (1,2) uniqueness: assemble groups by type (p>=17 for generic) or a direct weight argument.

## 6qj (round 452) R071 proved: (1,2) complete.

## 6qk (round 453) wrap-up: manuscript has R067-R071; OPEN_PROBLEMS status note.

## 6ql (round 454) (1,3) p=7: <=1 row even lam2; families L={g^-d a, g^-2d a, g^-2d b}.

## 6qm (round 455) |L|=3 unit = [sigma x y] = X-singleton + Y-singleton; |L|=4 p7: <=1 row. Conjecture |L|>=3 -> <=1 row.

## 6qn (round 456) R072 singleton lemma; for |L|>=3 the (x-2e,y-c) unit is not a single generator.

## 6qo (round 457) (1,3) p=11 <=1 row both lambda; conjecture in OPEN_PROBLEMS.

## 6qp (round 458) |sigma|=2: |L|=1 only K0; |L|=2 <=1 row. Harmonic 2 rows only in R067/R071.

## 6qq (round 459) R073: Y-group <K0,B>, X-group support bound; type enumeration open.

## 6qr (round 460) R074 proved by row-count argument (two equal-size translates).

## 6qs (round 461) R075: Y-solutions = subsets of T with pair symmetry; open whether always empty for k>=3.

## 6qt (round 462) R076 proved via cycle-walk lemma (B empty for k<=p-2).

## 6qu (round 463) pivot: R007/R008 novelty vs BKW 2026 (not subsumed); lower-bound program file.

## 6qv (round 464) R007 -> S_{2,2}: gadgets ok char!=2; need symmetric R006 (Witt completion, symmetric dual representatives).

## 6qw (round 465) R077 (f(d): h(h+1)<=4d via isotropy of nilpotent symmetric spaces), R078 (kernel bound 2a f(a)). Next: reverse forcing with Witt.

## 6qx (round 466) R079 symmetric forcing proved (Witt). Next: anchor (from R078) + relative gadget with commutative monomials.

## 6qy (round 467) R080 anchor via disjoint blocks; next relative gadget (commutative guard table).

## 6qz (round 468) R081, R082: NP-hardness of quartic strength over C assembled. Next: audit pass (adversarial reread), paper note, F_q variant.

## 6ra (round 469) self-audit R077-R082 clean (convention 1/2). Next: F_q / char-p variant? or paper note for R082; then item 2 (explicit lower bounds).

## 6rb (round 470) manuscript quartic_strength_hardness.tex. Next: F_q odd char (replace nilpotence step) or explicit lower bounds.

## 6rc (round 471) R083: all fields char!=2 via Quinlan f(d)=d; NP-complete over F_q. Next: update manuscript; char 2 commutative case?

## 6rd (round 472) manuscript all-fields; F027 negative (support method capped n^{2/3}). Next: char-2 commutative? or tensor rigidity literature for item 2.

## 6re (round 473) scope fix S_{2,2} vs full strength; next: try extending R079 to linear*cubic products.

## 6rf (round 474) R084 restriction formula; robustness needed (thick gadgets?).

## 6rg (round 475) R085 robust forcing; remaining: relative robustness (thick gadgets).

## 6rh (round 476) F028 thick gadgets fail globally; switch to detailed manuscript.

## 6ri (round 477) detailed manuscript 7 pages. Next: one more careful pass on step 4 source-uniqueness (guards inside u,v linear forms) and step 2 (y,z-mixed anchor terms).

## 6rj (round 478) step 4 verified numerically (null space), steps 3,5 re-read. Next: decide next direction (char 2? parameterized? explicit lower bounds?).

## 6rk (round 479) FPT for S22 over F_q: transfer table; obstacle gauge (y^2).

## 6rl (round 480) R086 char-2 via exterior hom; F029 gauge obstacle.

## 6rm (round 481) R086 verified (disjointness + r481). Manuscript char-2 section.

## 6rn (round 482) R087 all finite fields; next: manuscript statement update, then (b) FPT second attempt or (c) rigidity survey.

## 6ro (round 483) manuscript all fields; rigidity survey; idea: conditional explicit strength lower bound from 3-SAT hardness.

## 6rp (round 484) F030 conditional route negative. Next: consolidated status report of new results and impact.

## 6rq (round 485) status file; next: FPT for S22 over F_q, new normalization.

## 6rr (round 486) FPT gauge gap confirmed (r486). Next: small-case direct-sum additivity study (exterior F2 or S22 over F3).

## 6rs (round 487) Additivity sweep: 1+1 holds on 68 random sums; 2+1 (ADD-K2) needs structured FO/SPLIT method, plain SAT times out at 9 vars.

## 6rt (round 488) ADD-K2 procedure built (r488.py), controls pass, instances not yet finished (about 4.9k killers each). Next: profile + speed up.

## 6ru (round 489) ADD-K2 holds on 14 random T (two killer-count classes). Rank-3 path lacks positive control. Next: orbit classification of 6-var cubics with s=2, then larger T (7 vars) or s(T)=2 + s=2 sums.

## 6rv (round 490) R088: ADD-K2 for all cubics in <=6 vars (6 orbits; strengths 0,1,1,2,2,1). Next: 7 variables (Lambda^3 F2^7 has finitely many orbits too, classically 10 over alg. closed fields).

## 6rw (round 491) R089: ADD-K2 holds up to 7 vars; all 7-var cubics have strength <= 2. Next: 8 vars (31 orbits; strength 3 may appear, needs a 3-pair structured procedure) or 2+2 sums.

## 6rx (round 492) 2+2: FO weak; need ~1e5 fixed-form SAT calls (reduce by Stab(K) on pi) + graph shapes + rank<=5 forms.

## 6ry (round 493) 2+2 pipeline FO->SO->fixed SAT works (controls). Remaining ~2.3k SAT calls for A+A; run in 9-min chunks with resume (skip killers done).

## 6rz (round 494) A+A split rank-6 done; A+B (4,2) SAT instances hard: try third-order filter or different encoding/variable order (reverse sides), larger budgets.

## 6sa (round 495) 2+2 split rank-6 done. Next: graph killers (enumerate via SPLIT: a,b,c) and rank<=5 slot normal forms under Sp(6).

## 6sb (round 496) R088/R089 gap closed. Need positive control for a non-split-killer decomposition. 2+2 remaining: zero-reduction superspaces + graphs + rank<=5.

## 6sc (round 497) non-split path controlled. Cross-check by plain SAT infeasible; maybe hand proof for 3 xuv (killer structure: every killer of dim <=4 of 3 disjoint xuv?).

## 6sd (round 498) R090 solver-free. Next: rank-3 SO to make R088/R089 fully solver-free; then 2+2 remaining cases with SO.

## 6se (round 499) SO3 done. Residual SAT-dependent: 166656 (52 rank-3 slots), class 7 (119 rank-4 killers). Could return to 2+2 remaining cases with FO/SO next.

## 6sf (round 500) status file written; direction: finish 2+2. Next: fixed SAT on 138 survivors, then shape (2,2).

## 6sg (round 501) finish B+B (2,3) (39 left), then shape (2,2) resumable.

## 6sh (round 502) continue: B+B (2,3) resume, A+A (2,2) resume (r501_166656_166656_22.done), then A+B, B+B (2,2).

## 6si (round 503) speed needed for (2,2): vectorize SO per K (same C_j, only pi changes) or symmetry Stab(K1+K2 base) on superspaces. Retry 5 UNK candidates swapped.

## 6sj (round 504) finish B+B (2,2) (20 reps): rerun r504_pair22.py 357120 357120 needs /tmp/stab*.pkl (recompute via r504_stabA.py, r504_stabB.py, ~3-4 min each) and add skip of processed reps.

## 6sk (round 505) B+B (2,2) open reps: retry budget-outs in swapped orientation with 1e6, run the 576-pi rep in parts; then case (ii) graphs.

## 6sl (round 506) case (i) done. Next: case (ii) graph shapes (SPLIT with nonzero reductions, c>=3); diagonal graphs for A+A (iso A->A: |Stab(A)| many) and B+B.

## 6sm (round 507) next: enumerate K = P1+P2+G_theta(+w) for (1,1) B+B and (2,1)/(1,2), reduce by Stab(P1) x Stab(P2) (and swap), FO->SO->SAT.

## 6sn (round 508) only case (iii) rank<=5 left for 2+2. Need Sp(6) normal forms of the slot map with kernel N of dim 6-r (orbits of subspaces of the symplectic F2^6 by dimension and radical rank), FO-type filters for rank 5/4, killers of dim <= 5 (split K1+K2 with dims (2,2),(2,3),(3,2), plus non-split?).

## 6so (round 509) rank 5 next: killers dim 5 = split (2,3),(3,2), non-split (2,2)+w, B+B (1,1)+G_theta; slot N=<e1>: per hyperplane P of K (31) one m1; FO5: sum_{P} pi C C + C_m1 b0 = 0 mod K linear in (pi on P, b0); need pi nondegenerate on P.

## 6sp (round 510) XOR bug fixed + reruns. Next: r510_control.py (rank-5 planted), then r510_rank5.py A A / A B / B B.

## 6sq (round 511) resume B+B rank 5 with START/STEP env (done indices in r511_BB5_part*.txt), then A+B. Strengthen SO5 control (find true (P,pi) via SAT on planted data with a larger budget).

## 6sr (round 512) R091 done. Next direction: decide (e.g. ADD-K2 / 1+2 in 8 vars, or a general hand lemma from the FO/SO pattern, or return to full-strength hardness consequences).

## 6ss (round 513) paper written. Next: general sufficient condition (which property of T makes FO+SO exclude all mixed decompositions).

## 6st (round 514) F032. Next idea: for large n relative to s (sparse cubics, e.g. disjoint sums of many xuv or random sparse T in 10-12 vars), test FQI; if FQI holds generically, FO-SPLIT + side-wise FO/SO may give additivity for generic sparse cubics (a probabilistic statement).

## 6su (round 515) general FO lemma search stopped. Next: 2+2 for 7-variable strength-2 classes of R089 (classes 3,6,7,9,10) with the r492-r512 pipeline adapted to 14 variables, starting with FO/SO counts on split killers.

## 6sv (round 516) next: SAT on class 10 + A survivors; class 9 + B run with more time; decide whether to continue this extension or pivot.

## 6sw (round 517) pivot: G1 via R085. Next: read R082 construction (papers/quartic_strength_hardness_full.tex), build the smallest instance, test S22 under random codim-1/2 restrictions (YES and NO instances) to see whether the NO value drops by more than a.

## 6sx (round 518) next: one-block model of the R081 guard step under restriction; hand analysis of relative robustness.

## 6sy (round 519) G1 paused (global accounting). Next: BKW Theorem 4 proof, uses of char 0; goal NP-hardness of slice strength over F_q.

## 6sz (round 520) R092 done. Next: does the substitution argument extend to S_{2,2}-type (quadric products) or to full strength for antichain supports? (lower bound via ideal of quadrics: no linear substitution available) ; or two-slice d>=5 padding details.

## 6ta (round 521) R092 audited. Next options: (a) write a short note on R092 (LaTeX); (b) explore partition-rank-type invariants over F_q (Bläser et al. slice rank for tensors in char p?).

## 6tb (round 522) R092 note written. Next: choose a direction (candidates in STATUS); maybe partition rank / strength-type invariants with linear factors over F_q (S_{d-k,1,...,1}) generalizing R092, or return to G1 with a new idea.

## 6tc (round 523) R093. Next: d = 2k case (k >= 3)? and padding details self-audit; then decide next direction (maybe partition-rank-type with two nonlinear factors: no substitution).

## 6td (round 524) R093 now d >= 2k (k>=2). Next: Chow rank (d=3, products of 3 linear forms) hardness over fields? known? search literature; otherwise pick next direction.

## 6te (round 525) Chow rank open. Candidate next direction: write combined note R092+R093 (update papers/slice_strength_all_fields.tex) then reassess overall plan in a new STATUS file.

## 6tf (round 526) status c written; next 2-3 rounds: Chow rank d=3 hardness attempts; then consolidation manuscript.

## 6tg (round 527) Chow = tensor rank on all 2x2x2 over F2. Next: try a proof that Chow rank of set-multilinear f_A >= tensor rank (degree argument via restriction to x-y-z trilinear part, flattening?), or a weaker bound rk_Ch >= rank/c enough for hardness? (no: NP-hardness needs exact). One more round then consolidation.

## 6th (round 528) F034. Next: consolidation manuscript combining R082-R087 (S22 hardness, all finite fields) and R092-R093 (slice-type, all fields) into one paper with complete proofs and an explicit audit checklist.

## 6ti (round 529) survey skeleton + III, IV done. Next: condense sections I (S22) and II (slice) with full proofs.

## 6tj (round 530) survey consolidated. Next: proofread survey end to end (consistency of statements with registry, numbering), then decide next research direction.

## 6tk (round 531) proofread done. Next: counterexample search pr < tr (3x3x3, F2), budgeted SAT on s = tr-1, structured tensors first (W-type, small support, matrix-multiplication-like).

## 6tl (round 532) pr=tr all 2x2x3. Next: either attempt a proof of pr >= tr for small formats (e.g. n1 = 2) by hand, or move on. Consider: for n1=2 (pencils), tensor rank is determined by Kronecker canonical form; maybe pr equals it via restriction argument.

## 6tm (round 533) pr>=tr not proved. Next: literature on symmetric rank / Waring rank NP-hardness over finite fields (Shitov), whether our substitution lemma gives something new there; else wind down with a final status report.

## 6tn (round 534) target: partition rank d=4 hardness over F_q. First step: SAT partition rank on R092-type 4-tensor instances (set-multilinear) vs hitting value.
