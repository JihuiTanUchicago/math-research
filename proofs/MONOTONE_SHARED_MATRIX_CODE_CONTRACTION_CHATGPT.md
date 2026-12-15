# Shared matrix descriptions, random-code refinement, and contraction-resilient monotone hardness

Author session: ChatGPT, round 18, 2026-12-06.
Status: proved a lower-order refinement for an explicit uniform monotone P/NC1 family, a generic description-sharing construction, and uniform matroid-minor robustness. Milestone B remains open; no leading-coefficient improvement or new shared DATA-variable witness. Read main registry blob 287aaf38698168a3bcfde4bdb94e6c456a2cff78 and round-17 note 067822a6466d280bbeab5ef3b75e79ac0f36913a. Reuse R258, its AND dual, and Cavalar et al. STOC 2026 Theorem 4.3. No competing theorem ID or file overwrite. No external audit prerequisite.

## 1. Statement and comparison

For any chosen efficiently computable diverging deficit d(n), there is a uniform monotone single-output family F_n in P, with polynomial-size general circuits of bounded-fan-in depth O(log n), requiring superpolynomial size for circuits with at most

  floor(log_2 n - 3 log_2 log_2 n - 4 log_2 log_2 log_2 n - d(n))

NOT gates, for sufficiently large n (when the budget is nonnegative). A fixed explicit example uses d(n)=3 log log log log n+O(1).

This saves one log log log n term over the round-17 explicit fixed-matroid construction. The function here is NOT asserted to be a single fixed matroid spanning predicate on all its inputs: its restriction to a valid fixed matrix description is such a predicate. The main deficit coefficient remains 3. The earlier round-17 fixed-matroid result remains of independent interest.

## 2. Probabilistic coding core

All logs in parameter expressions base 2. Let a be an integer tending to infinity. Choose
  k=ceil(4a log a), r=ceil(C a^(3/2) log a)
for sufficiently large fixed absolute C. For all large a, k<r and a<r/2. There exists a binary k x r matrix M of row rank k such that
  dist(C_M)>r/4 (or >=r/4 suffices), dist(C_M^perp)>a.
Proof: choose all entries independently uniform in F_2. For each fixed nonzero row coefficient vector v, v^T M is a uniform r-bit string, so Hoeffding gives Pr[weight <=r/4]<=exp(-r/8). Union bound over <2^k vectors yields o(1), since r/k tends to infinity. This also guarantees full row rank. For each fixed nonempty set of <=a columns, the column sum is uniform in F_2^k, so probability of a zero sum is 2^-k. The union bound is at most
  2^-k sum_{i=1}^a binom(r,i)
  <= 2^-k (a+1)(e r/a)^a = o(1),
since log(r/a)= (1/2)log a + log log a + O_C(1). Over F_2 every nontrivial linear relation is such a subset sum. The two events have simultaneous probability 1-o(1). No efficient method for FINDING this matrix is asserted.

Apply the exact parameter theorem in Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff, Negations are powerful even in small depth, arXiv:2512.19515v1, Theorem 4.3, with d0=floor(r/5) and t0=a. For large a d0>2k, and d0/(k sqrt(t0)) is bounded below by a sufficiently large constant by choosing C large enough. Thus for the fixed-matrix spanning predicate h_M:
  log L_mon(h_M) >= Omega(sqrt(a)/log r).
Use strict distance inequalities as required by the theorem. This is not a new sunflower lower-bound theorem. The gain is r=Theta(a^(3/2) log a) rather than Theta(a^(3/2)(log a)^2) from the previous explicit binary expansion.

## 3. Uniformization by one shared dual-rail matrix description

For an arbitrary k x r binary matrix, including matrices that do not have full row rank, define h_M(x)=[the selected columns span F_2^k]. For every M this is monotone in x. It is uniformly computable by polynomial-time binary rank. A polynomial-size general circuit of depth O(log^2(r+k)) for the predicate with matrix entries AND selection bits as inputs follows from the uniform matrix-rank algorithm used in Lemma 4.1 of Cavalar et al. It suffices to form the selected-column matrix by replacing unselected columns with zero. The algorithm handles arbitrary matrices, not just the hard ones.

Encode each of the kr matrix entries by a pair (p_j,q_j), with (1,0) meaning bit 1 and (0,1) bit 0. Define
  A=AND_j(p_j OR q_j), B=OR_j(p_j AND q_j).
Thus A detects completeness and B detects contradiction. On complete contradiction-free descriptions, decode M from the p_j bits.

For N disjoint r-bit data blocks define
  F(p,q,x)= B OR (A AND AND_{i=1}^N h_{M(p)}(x^(i))).
All incomplete contradiction-free descriptions are rejected, all contradictory descriptions are accepted, and complete valid descriptions use the ordinary conjunction of rank predicates. Arbitrary unused padding bits are ignored.

This is monotone in EVERY input bit. In data bits, the rank test is monotone for every fixed matrix. In description bits, the contradictory set is upward-closed and accepted. A complete contradiction-free description has no distinct larger complete contradiction-free description, because changing any zero description bit to one makes some pair contradictory. An incomplete noncontradictory description starts with label 0. These cases prove monotonicity without assuming anything about rank monotonicity in matrix entries (which would be false). Importantly, B overrides incomplete descriptions even when they also contain a missing pair.

The family is uniform P because it accepts all descriptions by these explicit rules, and never searches for a hard matrix. Its general circuit size is polynomial and depth
  O(log(kr)+log^2 r+log N).
This proof does not require a test that the code has good distances. No oracle or nonuniform advice is hidden in the evaluator. Only the lower-bound restriction chooses a good code nonuniformly, which is legitimate.

Fix the description to ANY good matrix from Section 2. The resulting function is AND_N h_M on the data bits, with all description bits now constants. A circuit for F with T NOTs restricts to one with no more gates or NOTs. The AND version of R258 (by Boolean duality, see round 17) gives
  L_T(F)>=L_mon(h_M)-T for T<=floor(log N).
There is no need to find the matrix efficiently to prove this worst-case lower bound.

## 4. Parameters in the final input length

Let n be the final length; L=ceil(log(n+1)), U=ceil(log(L+1)). Choose a polynomial-time computable positive integer H=H(n) tending to infinity, H<=U eventually. Set a=(L U H)^2 and use Section 2's k,r. Then
  r=Theta(L^3 U^4 H^3),
  k=Theta(L^2 U^3 H^2),
  log L_mon(h_M)>=Omega(L H).
The shared matrix description occupies 2kr=polylog(n)=o(n) bits. Set
  N=floor((n-2kr)/r)
and use the remaining n-2kr-Nr bits as ignored padding. For sufficiently large n the construction fits, and the finitely many smaller lengths can be defined as constant zero. All parameter computations take polynomial time in n. As N=Theta(n/r),
  floor(log N)>=log n-3 log log n-4 log log log n-3 log H-O(1).
The monotone lower bound in the restriction is n^{omega(1)} because H->infinity, so subtracting T=O(log n) does not change its logarithmic lower scale. The general circuit depth is O(log n+(log log n)^2)=O(log n), with polynomial-time uniform construction from the rank algorithm; no stronger uniformity convention for NC1 is asserted.

For a given computable diverging deficit d(n), choose H=2^{min(floor(d(n)/6),floor(log U))} for large n, handling small lengths separately and using a computable diverging integer lower approximation when necessary. Then 3 log H+O(1)<=d(n) eventually. The explicit example H=ceil(log(U+1)) gives extra deficit 3 log log log log n+O(1). QED.

By the same minimax and telescoping argument as round 17, for every fixed polynomial component size s (s>=n for finiteness), the fixed-matrix restriction has Lambda_s >= (1-o(1))N. Equivalently the full F also has Lambda_s at least that value by monotone restriction of any fractional representation. A dual measure on the restriction can be pushed forward with the constant description bits; every small monotone test restricts to a small monotone test, so this is a full feasible witness. The unused bits may be fixed to zero. This gives Lambda_s(F)=Omega(n/(L^3 U^4 H^3)) as a LOWER bound, not an exact value.

## 5. General shared-description transfer lemma

The preceding device is not specific to rank. Suppose descriptions d in {0,1}^p specify r-bit Boolean predicates via a uniform evaluator E(d,x), monotone in x for every d. Use the same dual-rail A,B tests and any fixed monotone outer operation on N blocks. The resulting function is globally monotone; if E is polynomial-time then so is the new function. A restriction to any valid d implements the specified outer composition. For OR or AND this transfers R258 with total input length 2p+Nr, not N(2p+r). Thus p=poly(r) need not be paid once per block. This is particularly useful when r=polylog(n), and lets one use a nonuniform hard parameter choice without losing uniformity of the overall function.

If E need not be monotone for arbitrary descriptions, define E_up(d,x)=exists y<=x with E(d,y)=1. This is monotone in x for every d, agrees with E when that described predicate is monotone, and is in NP if E is polynomial-time (or has polynomial certificates). The same construction then gives a uniform monotone NP family for the OR/AND of polynomially many block evaluations. In the AND case one may guess one polynomial certificate per block, still total polynomial length. It does NOT give a P upper bound for arbitrary nonmonotone E. Also it does not provide a free uniformization on global r~n data with a description much larger than n. Sharing descriptions is not sharing the free DATA variables. The simple dual-rail monotone completion is standard in spirit; we do not claim novelty for it in isolation.

## 6. Contraction-resilient code hardness

Lemma. Let M be k x r full row rank with primal code distance d and dual distance d*. Let S be an independent set of c columns, and T a disjoint set of e columns to be deleted. Let M' represent the surviving columns modulo span(S), i.e. the matroid contraction by S followed by deletion of T. If e<d and c<d*, then M' has full row rank k-c and
  dist(C_M') >= d-e, dist(C_M'^perp) >= d*-c
(with an empty nonzero dual interpreted as infinite distance).
Proof. Linear functionals on the quotient correspond to row functionals vanishing on S. For any nonzero such functional, the original codeword is nonzero and has weight >=d, all its S entries are zero, and puncturing the T entries removes at most e nonzero bits. Thus every nonzero quotient functional remains nonzero on the surviving columns and the row rank is k-c; the distance lower bound follows. A nonzero dependency in the quotient among j surviving columns lifts to a dependency among those j columns and at most c columns of S; hence j+c>=d*. This proves the dual-distance bound. The independence assumption holds automatically for |S|<d*. QED. These are standard shortening/puncturing facts written explicitly to verify the use of the coding theorem.

Apply to the good matrix of Section 2 for EVERY S,T with |S|<=floor(a/2), |T|<=floor(r/16). The remaining rank is k-|S|=Theta(k), the remaining length r' is Theta(r), primal distance >3r/16 and dual distance >a/2. Choose d'=floor(r/8), t'=floor(a/2). Theorem 4.3 remains applicable because d'>2(k-|S|) for large a and d'/((k-|S|) sqrt(t')) is larger than a sufficient absolute constant by choosing the original C large enough. Therefore
  log L_mon(h_{M/S\\T}) >= Omega(sqrt(a)/log r)
uniformly across these choices. All constants are independent of S,T. In Boolean terms, fixing the S coordinates to 1 and the T coordinates to 0 preserves the same asymptotic monotone lower bound; the quotient predicate is exactly the original spanning restriction.

This is a genuine robust-restriction consequence, but not an adaptive B construction. The row rank after such a contraction is k-c=Theta(a log a). For any update budget D<k-c, the sparse truncated spanning function [spans quotient] OR [weight>D] equals the simple threshold [weight>D], because no set of <=D columns can span that rank. Thus its fractional mass is zero at polynomial test size. Any potentially nontrivial update must allow D>=k-c, much larger than the entire guaranteed contraction-resilience range a/2. The current distance argument does not keep the process in the region of robust lower bounds after a large negative update. This is the precise missing step, not a proof that all matroid-based nonlocal witnesses fail.

## 7. Recent literature check and limitations

- Cavalar et al. Theorem 4.3 and Corollary 4.15 verified from https://arxiv.org/html/2512.19515v1 . Publication as STOC 2026 verified via Technion publication record https://cris.technion.ac.il/en/publications/negations-are-powerful-even-in-small-depth/ . Corrects round 17's uncertainty about venue.
- New derandomized sunflower paper by the same authors, ECCC TR26-220 (September 28, 2026), arXiv:2611.23109, Theorem 1.1 (PDF page index 3 visually inspected), https://eccc.weizmann.ac.il/report/2026/220/ . It reduces independence to O(w log(1/delta)) for robust width-w sunflower bounds, but increases the sunflower threshold base to order w log(1/delta)/q. At the coding proof's tiny error delta=r^(-Theta(w)), this means independence O(w^2 log r) versus the earlier O(w^2 log^2 r), while the root sunflower bound worsens from O(w log r) to O(w^2 log r). A direct substitution into the old coding proof does not give a better leading exponent by these parameter estimates. No universal optimality or barrier for the newer technique is asserted. It might be useful for genuinely different distributions.
- Kardeş arXiv:2612.00464 / ECCC TR26-354 still gives the relevant publicly stated coefficient-4 P bound. No priority claim against unpublished stronger work.
- This round improves a lower-order logarithmic loss for an explicit P/NC1 function; it does not improve the fixed-matroid theorem of round 17, the general NP coefficient 2 of round 13, or the HALF-CLIQUE result of round 7. Milestone B requires o(log log n) loss; it remains open. No new shared-data-variable construction or general circuit lower bound. The distance lemma is standard coding theory, its use for uniform robust lower bounds is a direct corollary of a cited theorem; priority of the particular application and the shared-description quantitative refinement is unverified. No Lean or independent human verification claimed. Task C not initiated.

## Auditor revision (2026-12-15, second AI audit, run 242)

Scope: whole file read line by line; Sections 2 to 6 audited step by step and rederived by hand, with tests (audits/scripts/audit_shared_matrix_code_contraction_pass1.py: the two union bounds of Section 2 and its side conditions for C = 100; the shared-description function built on 18 bits and checked monotone on all inputs; circuit duality; parameters of Section 4; the contraction/deletion lemma by brute force on 1500 instances; the general transfer of Section 5). Not audited: the last paragraph of Section 4 (Lambda_s >= (1 - o(1)) N), which rests on the minimax and telescoping argument of round 17 (no audit of round 17 exists; this bound does not follow from R258 alone), and Section 7. Theorem 4.3 of arXiv 2512.19515 was not read; it is used in the form quoted in round 17. Verdict: second AI audit: no gap found, conditional on that theorem and on R258. No statement above was changed. Details: audits/AUDIT_MONOTONE_SHARED_MATRIX_CODE_CONTRACTION_CHATGPT.md. Remarks:

1. Section 2: with C = 100 both union bounds are below 1 and k < r, a < r/2, d0 > 2k hold from a = 8; the size of C is fixed by the constant of the cited theorem (d0/(k sqrt(a)) tends to C/20).
2. Section 3: the depth O(log^2 r) of rank over F_2 with the matrix as input is classical (rank in NC^2). The registry row R258 has "- floor(log2 N)" in place of "- T"; immaterial.
3. Section 4: the O(1) in the bound on floor(log N) depends on C (about 10 for C = 100), and "sufficiently large n" is beyond 2^200 for C = 100.
4. Section 6: the hypothesis c < d* only serves to make S independent; for any independent S the two bounds hold as stated.
