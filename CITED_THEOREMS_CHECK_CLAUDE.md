# Check of cited theorems against the original sources (Claude, 2026-12-22, round 1 of at most 3)

Owner instruction of 2026-12-22: list every cited theorem that the audit reports mark as "not read", open the
original, compare the parameters we quote, and record the rounds and conclusions affected by any mismatch.

Access in this round: arXiv PDFs and Theory of Computing PDFs could be opened through web search results. The
Dagstuhl LIPIcs PDF of Santhanam (CCC 2023) needs a per-URL approval that was not answered, ECCC was in maintenance
(every ECCC download returned a maintenance page), and the MIT DSpace bitstream of Murray-Williams failed at the site.
Rows marked NOT OPENED below are therefore still unverified at the theorem level; only the abstract was compared.

## Summary table

| Cited result | Where we use it | Opened? | Verdict |
|---|---|---|---|
| Reingold-Steinke-Vadhan, arXiv:1306.3004v2, Theorem 7.1 | ChatGPT round 74 Lemma B, Theorem C; round 75 Theorem A | yes | seed, model, error MATCH; running time MISMATCH (see 1) |
| Santhanam, CCC 2023, Theorems 21, 42 | ChatGPT rounds 71, 72, 73, 75 (uniform subclass lower bounds) | NOT OPENED (abstract only) | unverified; one risk flagged (see 2) |
| Shpilka-Volkovich, ToC 10(18) 2014, Theorem 5.9, Proposition 2.4 | ChatGPT round 52 Theorem B, Section 3 | yes | MATCH (see 3) |
| Minahan-Volkovich, CCC 2017, Theorems 1 to 3 | ChatGPT round 52 Steps 2, 3 | NOT OPENED (abstract only) | abstract consistent; field-size clause unverified (see 4) |
| Gurjar-Korwar-Saxena-Thierauf (GKST), CCC 2015, Theorem 3.2 | ChatGPT round 53 Lemma A, Theorem C | yes (arXiv:1411.7341v2) | MATCH (see 5) |
| Murray-Williams, STOC 2018 / SICOMP 2020, Theorems 1.2, 1.3 | BARRIER_ATLAS_CHATGPT.md Section 2 (Links A to D) | NOT OPENED (abstract only) | headline consistent; theorem-level hypotheses unverified (see 6) |

## 1. Reingold-Steinke-Vadhan Theorem 7.1

Original (arXiv:1306.3004v2, Section 7, proof in Appendix C): a pseudorandom generator family with seed
s = O(sqrt(n) log^3(n) log(nw/eps)) such that for any length-n, width-w, oblivious, read-once branching program B
(arbitrary variable order, not required to be regular or permutation),
||E[B[G(U)]] - E[B[U]]||_2 <= eps (spectral norm of the difference of expected transition matrices).
Explicitness as stated: G is computable in space O(s). No running-time bound is stated in the theorem or in
Appendix C.

Our quotation (proofs/UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md line 42,
proofs/UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md line 19): seed O(sqrt(u) log^3(u) log(uw/eps)),
arbitrary order, spectral-norm error. These MATCH. The scalar-error step (start vector times accept indicator,
norms product <= sqrt(w), so eps = 1/(6w) gives scalar error <= 1/6) is our own and is correct.

MISMATCH: both files use "a polynomial-time construction" / "its evaluation is fixed polynomial time, not merely
space bounded". The original guarantees only space O(s); with s = Theta(sqrt(u) polylog u) this alone gives time
2^(O(s)), which is not polynomial. Round 75 says explicitly that the polynomial running time is "a reconstruction
of the published algorithm, not a newly implemented complete RSV generator".

Affected: ChatGPT round 74 Lemma B and Theorem C, round 75 Theorem A and every application that needs the sampler to
run in fixed polynomial time (round 75 applications (i) to (vi)). Correction: these statements hold as written
conditional on the round 75 reconstruction of Appendix C (polynomial-time evaluation of each recursion level), not
on RSV Theorem 7.1 as published. The cited source supports only the space bound. Statements that need only the seed
length and error (round 74 Lemma A, Theorem D) are unaffected.

## 2. Santhanam CCC 2023, Theorems 21 and 42 (NOT OPENED)

Abstract (CCC 2023 / ECCC TR23-028): non-trivial solutions to the proposed circuit-based sampling tasks imply
uniform lower bounds such as NP not in uniform ACC0; the required algorithms follow from standard cryptographic
assumptions; new unconditional results: NP has no polynomial-size uniform AC0 circuits with a bottom layer of MOD6
gates, nor with a bottom layer of threshold gates.

Our quotation: Theorem 21 (transfer: a sampler with a fixed PH oracle for a polynomially simulatable class C gives
NP not in LOGTIME-uniform polynomial-size C); Theorem 42 (for fixed prime p, an unconditional polynomial-time hitting
set generator for AC0[p] with seed l - floor(sqrt(l)), against nonuniform families at all large lengths).

Risk flagged: round 72 calls the Theorem 42 generator "cryptographic". If Theorem 42 is conditional on a
cryptographic assumption, or holds only infinitely often, or only against uniform adversaries, then round 71
Theorem C, Corollary D and round 72 Lemma A / Theorem C become conditional. Round 71 audit note 5 already records
that step 4 needs the nonuniform, all-large-lengths form. This must be decided from the PDF (round 2 of this check).

## 3. Shpilka-Volkovich Theorem 5.9 and Proposition 2.4

Original (ToC 10(18), 2014): for a PROP P with individual degrees <= d, given by black box, and a justifying
assignment a, a non-degenerate PROF computing P is constructed by querying P only on a + A_n^3(W), where W is a fixed
set of d+1 field elements containing 0 and A_n^3(W) are the vectors of W^n of Hamming weight <= 3; time poly(n, d).
Section 5 assumes |F| > d; the algorithm used (Section 5.2.3) is non-adaptive. Proposition 2.4: a is justifying iff
the defining condition holds for every subset I of size |var(P)| - 1.

Our quotation (round 52, line 12 and Step 3): queries differing from a justifying point in <= 3 coordinates with
values in a fixed (d+1)-set; poly time; non-adaptive. MATCH. For multilinear use d = 1, so |F| > 1 always holds.

## 4. Minahan-Volkovich (NOT OPENED)

Abstract: first polynomial-time deterministic black-box identity test for read-once formulas and related models,
and as an application the first polynomial-time deterministic reconstruction. Consistent with our use of
Theorems 1, 2 (explicit polynomial-size hitting sets for PROPs and sums of two PROPs). Unverified: the clause
"including small base fields via extension-field evaluations" used in round 52 Step 2 over characteristic two.
Affected if wrong: round 52 Step 2 over F2 (would need an explicit extension of degree O(log n), which costs only a
polynomial factor, so the conclusion is expected to survive).

## 5. GKST Theorem 3.2

Original (arXiv:1411.7341v2, Section 3.2): if A is an n-variate polynomial of individual degree d computed by a sum
of c ROABPs of width w, there is a (whitebox) PIT for A in time w^(O(2^c)) (nd)^(O(c)). Section 3.1 (Theorem 3.1)
treats two ROABPs with different variable orders; the reduction of Section 3.2 allows each summand its own order.
No field condition in the whitebox section.

Our quotation (round 53): deterministic whitebox identity testing for a constant sum of bounded-width ROABPs with
different given orders, polynomial for constant c. MATCH. Caveat for round 53 Theorem C: after a balanced merge the
number of summands is w^2 terms; the bound is polynomial only while that number is a constant independent of n,
which is the regime round 53 states (constant w).

## 6. Murray-Williams (NOT OPENED)

Abstract: if NP has n^k-size circuits then NP verifiers have n^(O(k^3))-size witness circuits; analogous statement
for NQP; with Williams' ACC-SAT algorithm, for every fixed k, NQP does not have n^(log^k n)-size ACC o THR circuits.
BARRIER_ATLAS Link B quotes the NQP easy-witness bound 2^(O((log n)^(K^3))) from NQP in SIZE[2^((log n)^K)];
consistent with the abstract (k^3 dependence). Theorem numbers 1.2, 1.3 and Lemma 4.1 hypotheses unverified.

## Next (round 2 of this check)

Open the Santhanam LIPIcs PDF (needs the owner to approve
https://drops.dagstuhl.de/storage/00lipics/lipics-vol264-ccc2023/LIPIcs.CCC.2023.35/LIPIcs.CCC.2023.35.pdf ),
and the ECCC versions of Minahan-Volkovich (TR16-171) and Murray-Williams (TR17-188) once ECCC is back. Decide item 2
first: it is the only row where a mismatch would change a stated unconditional result.
