# Audit of proofs/R034_TWO_ROW_COMPATIBILITY_02.md (LB40, LB41)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 46

- Audited blob: 5a2879a09b before the auditor revision (last commit touching the file: 52273a3; HEAD 7e18db8).
- Scope: the whole file, read line by line. Reason for taking it before the files of the queue: LB43 to LB47 all
  start from "LB40's Lagrangian kernel", "LB40's common factors" and "LB40's cover lemma".
- Conventions: W = moving variables (dimension 3p), products are quadric times quadric, the lift is the bivector
  omega in Lambda^2(Lambda^2 V) with support S (over F2 a quadric has square zero, so the product factors through
  Lambda^2). Lower bound p for one row: Theorem M (item 24b), not re-audited.
- Scripts: audits/scripts/audit_lb40_lb43_lb44.py (mode lemma), audits/scripts/audit_lb41_pairs.py.

### Findings, LB40

1. The two local decompositions. OK. (x u)(v w) = x u v w; (u v + x v)(u w) = x u v w because u v u w = 0. Pure
   projections: one quadric (v w) against two (u v, u w), so rho = p + j and the pure lift sum of j terms
   (u v) wedge (u w) has rank 2j.
2. Kernel of deletion is isotropic (one row). OK. Elements of K are x l with l in W; a symplectic pair in K has
   product x^2 l l' = 0, and omega = e wedge f + (rank 2p - 2), which would give p - 1 products.
3. Projected rank 2 rho - 2p. OK, the file gives no argument; mine: the push-forward of a nondegenerate bivector to
   S/K is the restriction of the dual form to Ann(K), which omega identifies with the omega-orthogonal of K; its
   radical is K-perp cap K = K (K isotropic), so the rank is (2p - k) - k with k = 2p - rho.
4. rho = p: K Lagrangian, x T = sum (x l_i)(C_i + x m_i), T = sum l_i C_i, the l_i independent because
   gamma_p(T) = prod l_i C_i is the top monomial. OK (divided powers: item 2 of the checklist).
5. Linear-cover equality lemma. OK. Checked each step: Lambda^3 W = Alt^3(W*) in every characteristic; T in
   L Lambda^2 W iff T vanishes on A = Ann(L); extension of scalars; a generic a in A has all active block
   components nonzero; B_a has rank 2r and radical sum of the lines span(a_i); an isotropic subspace has dimension
   at most r + r, so r = p and A contains the radical; the generic a span A, so every block projection preserves A;
   each A cap W_i* has dimension at most 2; descent to F2 because the projections are defined over F2.
   Exhaustive confirmation over F2: p = 2: 49 of 651 subspaces; p = 3: 343 of 788035 subspaces; all of them are
   direct sums of one line per block (7^p of them, as there must be).
6. Parametrization C_i = d_i mod L and sum l_i (C_i + d_i) = 0. OK (grading by L-degree for W = L + U).
7. Two rows: "the same isotropic-kernel argument uses either full-height single-row slice". MINOR (too terse; the
   naive transcription is false). An element of the two-row kernel is x0 a + x1 b + s x0 x1, and two such elements
   have product x0 x1 (a b' + a' b), which is not zero in general, so the one-row argument cannot be repeated
   literally. Complete argument: let s be the substitution x1 = 0. Then s(omega) is a lift of x0 T0, which has
   strength p, so s is injective on S and s(S) is symplectic for s(omega). By finding 2 the kernel K' of "delete x0"
   on s(S) is isotropic. Deletion of both variables is (delete x0) after s, so K = s^{-1}(K') is isotropic for omega.
   Hence dim K <= p, rho >= p, and for rho = p a basis k_i = x0 a_i + x1 b_i + s_i x0 x1 of K with partners
   C_i + x0 m_i + x1 m'_i + t_i x0 x1 gives T0 = sum a_i C_i and T1 = sum b_i C_i with the same C_i; (a_i) is
   independent by the slice x1 = 0 and (b_i) by the slice x0 = 0. This is exactly the interface used by LB43, LB44,
   LB45. Written into the proof file as an auditor note (no statement changed).
8. L0 != L1. OK. A common L is invariant under both families of block projections; they are commuting coordinate
   projectors whose pairwise products are projectors on at most one coordinate and sum to the identity, so L is a
   coordinate subspace; then span(C_i mod L) would be spanned by two disjoint nonempty sets of monomials.

### Findings, LB41

9. Each pure factor divides a triple, F = u a, G = u d. OK. From alpha G + beta F = t0 and alpha' G + beta' F = t1
   with F, G monomials or zero: each target is divisible by F or by G, not both by the same one (no common pair),
   so F | t0, G | t1 after a swap, both nonzero, and F G = 0 gives the common variable u.
10. alpha, beta + b, alpha' + c, beta' in span(u, a, d). OK (after division by u: d alpha + a (beta + b) = 0 mod u;
    components outside span(a, d) give monomials that cannot cancel; the a-coefficient of alpha equals the
    d-coefficient of beta + b).
11. Coefficient of b c in the x0 x1 part is one; all other monomials of that part are code pairs of the two triples
    or cross pairs in {a, b} x {c, d}. OK.
12. Uniqueness of cross pairs for nonharmonic lambda. OK by hand (offsets r_k - r_g and r_g - r_h between groups,
    displacement +-(r_h - r_g) inside a group, 2 invertible mod p), and by enumeration: for p = 5, 7, 11, 13, 17 and
    every lambda in 2..p-1, "every cross pair determines (row-0 triple, centre) and is no code pair of rows 0, 1"
    holds exactly when lambda is not in {2, -1, 1/2}.
13. Converse. OK: the products of LB39 have monomial pure factors y_b w_2b and w_2b z_{b+h} with common variable w,
    one triple per row each (audited in run 45). For the other harmonic parameters the relabeling is a permutation
    of variables mapping the two rows to two rows, so the local model is preserved (equivalence of the codes:
    audit of file 03).
14. Not checked: local_pair.py and check.py (corroboration only; the "26 verified single-row constructions" of the
    registry row); the last section (status) contains no proof.

### Tests

    $ python3 audits/scripts/audit_lb40_lb43_lb44.py lemma
    lemma p=2: subspaces of dim p: 651; with T = 0 mod L: 49; of these not a sum of block lines: 0; expected 7^p = 49
    lemma p=3: subspaces of dim p: 788035; with T = 0 mod L: 343; of these not a sum of block lines: 0; expected 7^p = 343
    $ python3 audits/scripts/audit_lb41_pairs.py
    p=5: harmonic [2, 3, 4]; parameters where (claim holds) != (nonharmonic): []
    p=7: harmonic [2, 4, 6]; parameters where (claim holds) != (nonharmonic): []
    p=11: harmonic [2, 6, 10]; parameters where (claim holds) != (nonharmonic): []
    p=13: harmonic [2, 7, 12]; parameters where (claim holds) != (nonharmonic): []
    p=17: harmonic [2, 9, 16]; parameters where (claim holds) != (nonharmonic): []

### Verdict

Second AI audit: no gap found (LB40, LB41). One MINOR: the two-row isotropy sentence is written out in an auditor
note at the end of the proof file. Later pass: the statement "rho = p,...,2p all occur" for two rows is not claimed;
nothing else specific.
