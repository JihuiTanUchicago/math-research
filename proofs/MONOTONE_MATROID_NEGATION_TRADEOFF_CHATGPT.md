# Improved negation lower bounds for explicit binary matroid spanning in P and NC1

Author session: ChatGPT, round 17, 2026-12-06.
Status: positive quantitative theorem proved from the published-in-preprint coding lower-bound framework and the already established R258 OR-transfer. No new B-target bound, no claimed general-circuit separation. Read main THEOREM_REGISTRY blob 287aaf38698168a3bcfde4bdb94e6c456a2cff78, CLIQUE_NEGATION_LIMITED_CLAUDE blob 3e3d41cf95e1bfb4d15d3866ff99294b1eaa31c0, and round-16 sparse-strip blob 2dda6a74d3407188e04b6222099e5be1a44c5e49. R258 already states the general exponent transfer; R260 mentions a 3+o(1) loss for P formula-size bounds, not the circuit-size corollary below. Do not duplicate their claims as novel. The new result here is the concrete coding-core instantiation with sharper parameters, explicit matroid preservation, NC1 upper bound, and the corresponding global signed witness. No concurrent file overwritten or numerical theorem ID assigned.

## 1. Theorem

There exists an explicit single-output monotone family in P, with general Boolean circuits of polynomial size and depth O(log n), for which every circuit with at most

  floor(log_2 n - 3 log_2 log_2 n - 5 log_2 log_2 log_2 n - d(n))

NOT gates requires n^{omega(1)} size, for any chosen polynomial-time computable diverging deficit d(n) (uniform family may depend on d). In particular a single explicit example works with d(n)=3 log log log log n+O(1) and thus with every fixed (3+epsilon) log log n deficit for sufficiently large n. Moreover the function is the spanning predicate of one explicit binary representable matroid, including loops for padding. It is not just an arbitrary OR of monotone functions.

Here P refers to uniform deterministic polynomial-time computation. NC1 refers to the conventional nonuniform circuit class, with polynomial-time uniform construction available; no additional claim of DLOGTIME-uniform or logspace-uniform NC1 is needed. The original core is taken from Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff, "Negations are powerful even in small depth", arXiv:2512.19515v1, Theorem 4.3 and Corollary 4.15. Their Theorem 4.16 already proves an explicit monotone core of size 2^{r^{1/3-o(1)}} with general depth O(log^2 r). We use their quantitative parameter theorem to improve the logarithmic factors rather than reprove its sunflower or bounded-independence arguments.

## 2. Quantitative coding core

Use binary logarithms. Let n be the FINAL input length, L=ceil(log_2(n+1)), U=ceil(log_2(L+1)). Choose an integer H=H(n) with H->infinity and H<=U for large n, computable in polynomial time in n. Define

  a=(L U H)^2,
  m=C (L U H)^3 ceil(log_2 a),
  ell=ceil(log_2 m),
  r=ell m,
  k=ell a.

Here C is a sufficiently large absolute integer constant. All lengths are integers; m>a eventually. By Corollary 4.15 of Cavalar et al., there is a uniformly constructible binary [r,k] linear code with generator matrix M in F_2^{k x r} satisfying

  dist(C_code)>=m-a,
  dist(C_code^perp)>=a.

Their construction expands a Reed-Solomon code of dimension a and length m over F_{2^ell} into binary coordinates. This is a standard known construction, not a new code.

Set d=m-a-1, t0=a-1. These are strict lower bounds on the two distances, as required in their Definition 4.2 and Theorem 4.3. We deliberately use the lower bound a-1 on the dual distance, rather than require its exact value or substitute its larger possible upper bound. For large n, d>2k. Further,

  d/(k sqrt(t0)) = Theta(C log a / ell),

which is bounded below by a sufficiently large absolute constant when C is chosen large enough. Indeed ell/log a tends to 3/2. Theorem 4.3, in the explicit final form of its proof following Lemma 4.12, gives

  L_mon(h_M) >= (c d/(k sqrt(t0)))^{sqrt(t0)/(b log r)}

up to an absolute constant, for absolute positive c,b, where

  h_M(x)=1 iff the selected columns of M span F_2^k.

Thus, choosing C to make the base greater than 2, we obtain

  log_2 L_mon(h_M) >= Omega(sqrt(a)/log r)
                     = Omega(L H).

Here log r=Theta(U) since H<=U and H->infinity. In particular the local monotone lower bound is already n^{omega(1)} in the OUTER size n. The core length is

  r=Theta(a^{3/2}(log a)^2)
   =Theta(L^3 U^5 H^3).

Theorem 4.3 applies to ANY distance parameters satisfying the inequalities; no assumption of actual maximum code distance is needed. The m choice is smaller by a log factor than the particular m=a^{3/2}(log a)^2 in their Theorem 4.16. The core's general polynomial size and O(log^2 r) depth follow from their Lemma 4.1 (binary matrix rank). Its explicitness follows from Corollary 4.15.

## 3. Matroid-preserving amplification and exact negation budget

Put B=floor(n/r) and form the block-diagonal matrix

  A_n = diag(M,M,...,M)  (B copies),

with n-Br extra zero columns. Define F_n(x)=1 iff the selected columns of A_n have full row rank Bk. This is a monotone function and precisely the conjunction AND_B h_M on the disjoint r-bit blocks. Zero columns do not affect the answer. The matrix represents a direct sum of B copies of the binary matroid of M, plus loops. Its minimal true inputs are bases and all have the same weight Bk.

For clarity, the AND version of R258 follows immediately by duality: for any circuit computing F, swap AND and OR and constants, retain each NOT gate, and regard each input wire as the same positive input. By induction this computes 1-F(1-x), with the SAME number of NOTs and total gates. This maps AND_B h_M to OR_B h_M^d, where h_M^d(x)=1-h_M(1-x); monotone size is invariant under this dualization. Therefore R258 yields

  L_T(F_n) >= L_mon(h_M)-T     for T<=floor(log_2 B).

Since r=o(n), floor(log B)>=log n-log r-O(1). From Section 2,

  floor(log B) >= log n - 3 log log n - 5 log log log n
                         - 3 log H - C_0,

for an absolute constant C_0, including all rounding and fixed C factors. Since L_mon(h_M)>=2^{Omega(L H)}, the additive T loss is negligible, so

  log_2 L_T(F_n) >= Omega(L H)
  for every T up to that integer budget.

Explicit example H=max(1,ceil(log_2(U+1))) gives the extra loss 3 log log log log n+O(1). More generally for a chosen polynomial-time computable diverging nonnegative deficit d(n), choose H=max(1,2^{min(floor(d(n)/6),floor(log_2 U))}) for sufficiently large n, handling small n separately. Then H->infinity, H<=U, 3 log H+C_0<=d(n) eventually. For noninteger real-valued d one needs only a computable integer lower approximation to d that also diverges. Thus no arbitrary noncomputable family is assumed. The leading 3+o(1) coefficient follows for any such slow H bounded by U.

General upper bounds: evaluate each core by its general rank circuit in parallel and take a balanced AND. The total size is B poly(r)=poly(n), and depth O(log^2 r+log B)=O((log log n)^2+log n)=O(log n). Generating the matrix and evaluating ranks can also be done uniformly in deterministic polynomial time in n. If invoking uniformity conventions for NC1, claim only polynomial-time uniform construction from the cited uniform core; do not assume stronger uniformity not specified in its proof.

## 4. Global signed witness on the explicit matroid

For every fixed c>0 and s=n^c large enough for the LP basis, apply the previously proved round-4 minimax lemma to h_M^d at test size s and error eta=n^-10 (one can instead take s=max(n,n^c) to cover all c). There exist distributions P,N on the respective positive and negative inputs of h_M^d with

  max_{g in M_s}(E_P g-E_N g)<=eta.

Otherwise finite minimax gives a probability mixture of monotone size-s tests separating all positive and negative inputs by margin eta; sampling O((r+1)/eta^2) tests and thresholding their outputs computes h_M^d by a monotone circuit of size polynomial in n, contradicting Section 2. This uses prior minimax and monotone size lower bounds, not a new approximation theorem.

On the dual global function F_n^d=OR_B h_M^d (ignoring padding), form P_i,N_i by filling all previous blocks with independent N, the current block with P or N, and all later blocks with zero. Unused bits fixed zero. With nu0=sum_{i=1}^B(P_i-N_i), the earlier telescoping argument gives for EVERY size-s monotone test

  -1<=<nu0,g><=B eta,
  <nu0,F_n^d>=B.

The one-sided upper bound follows by conditioning on previous blocks and restricting g; the lower bound follows by coupling N_i<=P_{i+1} and telescoping. Correct by

  nu=(nu0-B eta(delta_1-delta_0))/(1+B eta).

This has mass zero, is full-LP feasible at size s, and objective (B-B eta)/(1+B eta)=(1-o(1))B. Finally let C(x)=1-x and mu=-C_*nu. For every monotone test g, its Boolean dual g^d is monotone of the same size (zero function if g is constant one). Since nu has mass zero,

  <mu,g>=<nu,g^d> in [-1,0],
  <mu,F_n>=<nu,F_n^d>.

Consequently there exists a global signed witness for the explicit binary matroid with

  Lambda_s(F_n) >= (1-o(1)) B
               = Omega(n/(L^3 U^5 H^3)).

This is an actual existence proof for the full test class, not merely for low-degree moments. The local pair is supplied by minimax rather than an efficient sampler; no efficient algorithm for finding the exponentially represented optimum is claimed. The witnesses still use independent column blocks, so this does NOT solve the edge-overlap or nonlocal shared-variable problem B.

## 5. Comparison and boundaries

Kardeş, arXiv:2612.00464v1, Theorems 1.1 and 2.3, proves log n-(4+epsilon)log log n NOT requirement for explicit monotone P functions using matching cores. The concrete coefficient 3 above is a strict improvement over that stated P CIRCUIT-size bound; it also places the amplified family in NC1 with the stated uniformity. R258 in the repository already states the general 1/alpha exponent transfer, and R260 already records a coefficient 3 for a P FORMULA-size bound. The present theorem should be attributed as a direct corollary/instantiation of prior OR-transfer plus Cavalar et al.'s stronger coding theorem, not claimed as a novel lower-bound mechanism.

The matroid property is preserved by AND amplification, as opposed to arbitrary OR, so the theorem supplies a concrete family of explicit binary matroid spanning predicates with large negation requirements. The prior literature contains matroid monotone circuit lower bounds and the present argument builds directly on them. No claim of publication priority over all circuit-complexity work, or over the announced unpublished results of Andrades. There is no change to the best CLIQUE budget (round 7) or NP-complete budget (round 13). Milestone B requires loss o(log log n); the leading coefficient here is 3, not 0. No proof of a new global overlapping witness at the B scale was found this round. The general full-LP nonlocal strategy is still open; further amplification of independent cores only reproduces the input-cost limitation.

References actually checked in this round:
- Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff, https://arxiv.org/html/2512.19515v1 , Theorems 1.5, 4.3, 4.16; Lemmas 4.1, 4.12; Corollary 4.15 and its quantitative distance conditions. The source is a preprint dated Dec 22, 2025; publication venue not independently established.
- Kardeş, https://arxiv.org/html/2612.00464v1 , Theorems 1.1, 2.3; ECCC TR26-354.
- Andrades, arXiv:2611.41792, search returned v1, no confirmed stronger public proof.
- CKR 2022, https://doi.org/10.1007/s00453-022-01000-3 , remains the stronger seed for general monotone NP families; not used to assert P membership.
No Lean formalization or independent human verification claimed. Continue without waiting for Claude. No task C work.

## Auditor revision (2026-12-15, second AI audit, run 243)

Scope: whole file read line by line; Sections 2 to 4 audited step by step and rederived by hand, with tests (audits/scripts/audit_matroid_negation_tradeoff_pass1.py: distance and dual distance of the binary expansion of Reed-Solomon codes on ten small cases; the parameters of Section 2 and the budget of Section 3 for C = 100; block-diagonal rank; the telescoping witness of Section 4 with exact rationals). Not read: Theorem 4.3, Definition 4.2, Corollary 4.15, Lemma 4.1 of arXiv 2512.19515 (no network). Section 5 not audited. Verdict: second AI audit: no gap found, conditional on Theorem 4.3 in the form quoted in Section 2 and on R258. No statement above was changed. Details: audits/AUDIT_MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md. Remarks:

1. Section 2: the binary expansion of the Reed-Solomon code has distance >= m - a + 1 and dual distance >= a + 1 (classical; checked by brute force), one more than the note uses. The limits ell/log a -> 3/2 and d/(k sqrt(t0)) -> 2C/3 are approached slowly and from the safe side for the second; the size of C is fixed by the constant of the cited theorem.
2. Section 3: for C = 100 the constant C_0 is about 14.3 and r <= n holds from n = 2^64; the registry row R258 has "- floor(log2 N)" in place of "- T" (immaterial).
3. Section 4: "large enough for the LP basis" means s >= n (round 3). The padding bits are 0 under nu and 1 under mu. The argument also supports the last paragraph of Section 4 of round 18.
4. Section 5: the arXiv identifiers given for Kardes and Andrades disagree with LITERATURE.md line 472 and the registry note of round 1139; not resolved (no network).
