# Audit of proofs/DET_FORM_CLAUDE.md (R675 DET-FORM in general degree; R676 flattening R647 from DET-FORM)

## Audit pass 1: run 133, 2026-12-09

Audited file: proofs/DET_FORM_CLAUDE.md at commit 99aafc5 (round 1635), blob 22ec82c011 before the auditor
revision, 78 lines, whole file; with MILESTONE_B_FILTERS_CLAUDE.md Sections 499, 500 (records of the same results).
Why: named in runs 131 and 132 as the last unaudited dependency of the general-s clique-parity theorem
(SGEN_MULTIPARTITE_CLAUDE.md Section 1 quotes 'By DET-FORM' without proof in general degree).

### Findings by step

| Step | Claim | Finding |
|---|---|---|
| 1 Statement | coefficient of z_e z_f (e != f) in D_h1 ... D_h(D-2) P = sum over degree-D monomials m containing e, f of det[h_j(i)], i in m - {e, f} | OK. Rederived without reading the proof: D_h z^m = sum over nonempty A of h^A z^(m - A) is an identity of multilinear polynomials (no squares arise), so iterating is legitimate in the normal form |
| 2 Iteration, degree | ordered tuples of nonempty pairwise disjoint A_j; degree <= abs(m) - k | OK |
| 2 Coefficient | abs(m) < D impossible; abs(m) = D forces singletons, permanent = determinant over F2 | OK (abs(m) = D - 1 would need k nonempty disjoint sets in a set of size k - 1). D = 2: k = 0, g = P, empty determinant 1: OK |
| 3 Use | 'top free degree attained by the cliques whose free edges number D' | MINOR (wording, tautology); see D3 |
| 6.1 | degree-D monomials = transversals, coefficient 1, distinct | OK inside P1 u ... u Ps. MINOR: SGEN Section 0 also conditions on leftover vertices and, planted, on edges at K; not treated; same proof (D1) |
| 6.2 | transversals through e = p1p3, f = p2p4 are {p1..p4} u tau | OK (e, f lie in different row/column index sets, so e != f) |
| 6.3 | d0 = 4 + 4 (s - 4) + C(s - 4, 2) rows; row order irrelevant over F2 | OK; matches SGEN Section 0 names u, v, w, z, alpha..delta, eta, with h(g) in F2^d0 as rows |
| interface with SPARSE_VDC | M[S, S], directions supported in S, derivatives of P | OK; MINOR: not stated why monomials leaving S drop out (zero row), D2 |

No GAP, no ERROR. Three MINOR clarifications, appended to the proof file (Auditor revision, D1 to D3).

### Tests

    $ python3 audits/scripts/audit_det_form.py      (2.8 s)
    T1 lemma, n = D + 3, D = 2..6, degenerate directions included: checks 18520 failures 0
    T2 flattening s = 4 parts (2, 2, 2, 2) leftover 1 K 2 : entries 32 mismatches 0
    T2 flattening s = 4 parts (3, 1, 2, 2) leftover 2 K 1 : entries 18 mismatches 0
    T2 flattening s = 5 parts (2, 2, 1, 2, 3) leftover 1 K 1 : entries 12 mismatches 0
    T2 flattening s = 5 parts (1, 2, 2, 1, 2) leftover 1 K 2 : entries 12 mismatches 0
    T2 flattening s = 6 parts (1, 1, 1, 1, 2, 2) leftover 1 K 1 : entries 3 mismatches 0
    T3 negative control (one tau dropped, s = 5): entries 24 mismatches 6 (must be > 0)
    ALL OK

T1 computes the full normal form of g from its truth table (not only the tested coefficient), so it also checks
'degree <= 2'. T2 evaluates the clique parity of the whole graph (parts, leftover vertices, K) at the 4 * 2^d0
points and compares with the determinant sum; it goes beyond the author's check in: unequal parts, vertices outside
the parts, a planted K, and several tau at s = 6. The author's scripts r1634_detform.py, r1635_flatcheck.py were not
rerun.

### Verdict

second AI audit: no gap found (R675, R676). With runs 131, 132 the general-s theorem of SGEN_MULTIPARTITE_CLAUDE.md
now has every written step audited by an AI auditor; it stays conditional on R622, R640, R646 as audited earlier,
and is not PROVEN (no independent human review).

### What a later pass should look at

1. The p < 1/2 reading of F (D2) inside SGEN Section 12 end to end (the item left open in run 132).
2. Bipartite chains S4/S5/S6: their own count of top-degree monomials (audited in those files, not re-read here).
