# Subrank of order-4 tensors is NP-hard (R119): self-contained proof for audit

Status: PENDING AUDIT. Written in round 813 (priority queue item 2 of RESEARCH_PROTOCOL.md) as a standalone version of
the round-600 argument (proofs/SLICE_STRENGTH_FQ_CLAUDE.md, "Round 600"), with every step written out. Nothing below
depends on other results of this repository.

## 0. Conventions

F is a field, arbitrary and fixed. An order-(k+1) tensor is T in F^{n_1} (x) ... (x) F^{n_k} (x) F^m, with entries
T_{a_1, ..., a_k, e}. The last factor is called the free factor. For matrices A_f in F^{q x n_f} (f = 1..k) and C in
F^{q x m}, the restriction (A_1 (x) ... (x) A_k (x) C) T is the tensor Y in (F^q)^{(x)(k+1)} with

    Y_{j_1, ..., j_k, i} = sum_{a, e} A_1[j_1, a_1] ... A_k[j_k, a_k] C[i, e] T_{a, e}.            (0.1)

The unit tensor <q> has entries 1 at (i, ..., i, i), i = 1..q, and 0 elsewhere. The subrank Q(T) is the largest q such
that <q> is a restriction of T (Strassen). The support supp T is the set of (a, e) with T_{a, e} != 0.

m(T) denotes the largest size of a set S of support elements that are pairwise distinct in each of the first k
coordinates: for (a, e) != (a', e') in S, a_f != a'_f for every f = 1..k. (No condition on the free coordinate e.)

## 1. Theorem A (determinantal upper bound)

**Theorem A.** For every order-(k+1) tensor T over every field, Q(T) <= m(T).

*Proof.* Fix q and define a polynomial in the q^{k+1} entries of Y in (F^q)^{(x)(k+1)}:

    Det(Y) = sum_{sigma_1, ..., sigma_k in S_q} sgn(sigma_1) ... sgn(sigma_k) prod_{i=1}^q Y_{sigma_1(i), ..., sigma_k(i), i}.

(a) Det(<q>) = 1. The product prod_i <q>_{sigma_1(i), ..., sigma_k(i), i} is nonzero only if sigma_f(i) = i for all i and
f, i.e. all sigma_f are the identity, and then it is 1 with sign +1.

(b) Let Y = (A_1 (x) ... (x) A_k (x) C) T. Substituting (0.1) into each of the q factors of a fixed term and choosing,
for each i, one pair (a^i, e^i) = (a^i_1, ..., a^i_k, e^i) from the sum in the i-th factor:

    prod_i Y_{sigma_1(i), ..., sigma_k(i), i}
      = sum_{(a^1, e^1), ..., (a^q, e^q)} prod_{f=1}^k ( prod_i A_f[sigma_f(i), a^i_f] ) * prod_i C[i, e^i] T_{a^i, e^i}.

Summing over sigma_1, ..., sigma_k with signs and exchanging the finite sums, the sigma_f-sum factorises:

    Det(Y) = sum_{(a^i, e^i)_{i <= q}} prod_{f=1}^k D_f(a^1_f, ..., a^q_f) * prod_i C[i, e^i] T_{a^i, e^i},
    D_f(a^1_f, ..., a^q_f) = sum_{sigma in S_q} sgn(sigma) prod_i A_f[sigma(i), a^i_f] = det( A_f[:, a^1_f] | ... | A_f[:, a^q_f] ),

by the Leibniz formula det M = sum_sigma sgn(sigma) prod_i M[sigma(i), i] applied to the q x q matrix M whose i-th column
is column a^i_f of A_f.

(c) A term of the last sum is nonzero only if every T_{a^i, e^i} != 0, i.e. (a^i, e^i) in supp T, and every D_f != 0.
If a^i_f = a^{i'}_f for some f and i != i', the matrix in D_f has two equal columns and D_f = 0. Hence a nonzero term
needs q support elements (a^1, e^1), ..., (a^q, e^q) pairwise distinct in each of the first k coordinates (they are then
automatically distinct as elements). If q > m(T) there is no such family, every term vanishes, and Det(Y) = 0 for every
restriction Y of T. By (a), <q> is not a restriction of T. So Q(T) <= m(T). No property of F was used. QED

**Remark A' (border subrank).** For q > m(T), Det((A_1 (x) ... (x) A_k (x) C) T) is the zero polynomial in the entries
of the A_f and C, so Det vanishes on the Zariski closure of the set of restrictions of T, which does not contain <q>.
Hence also the border subrank is at most m(T) (over an algebraically closed field, where border subrank is defined).

## 2. Theorem B (hypergraph tensors)

Let H be a k-partite k-uniform hypergraph: disjoint vertex classes V_1, ..., V_k and an edge set E of k-tuples
e = (e_1, ..., e_k) with e_f in V_f. A matching is a set of pairwise disjoint edges; nu(H) is the largest size of a
matching. The hypergraph tensor is the {0,1} tensor

    T_H = sum_{e in E} u_{e_1} (x) ... (x) u_{e_k} (x) w_e   in F^{V_1} (x) ... (x) F^{V_k} (x) F^E,

with u_v, w_e standard basis vectors (the free index is the edge itself, a "private index").

**Theorem B.** Q(T_H) = nu(H) over every field, for every k >= 1.

*Proof.* Upper bound. supp T_H = {(e, e) : e in E}. Two support elements (e, e), (e', e') with e != e' are distinct in
coordinate f iff e_f != e'_f. So a set of support elements pairwise distinct in all k coordinates is exactly a set of
edges pairwise disjoint (two edges of a k-partite hypergraph meet iff they share a vertex in some class V_f). Hence
m(T_H) = nu(H) and Theorem A gives Q(T_H) <= nu(H).

Lower bound. Let M = {g^1, ..., g^q} be a matching. Put A_f[j, v] = 1 if v = g^j_f and 0 otherwise (A_f in F^{q x V_f}),
and C[i, e] = 1 if e = g^i, else 0. By (0.1),

    Y_{j_1, ..., j_k, i} = sum_{e in E} prod_f [e_f = g^{j_f}_f] * [e = g^i] = prod_f [g^i_f = g^{j_f}_f].

Since the edges of M are pairwise disjoint, g^i_f = g^j_f iff i = j. So Y_{j_1, ..., j_k, i} = 1 iff j_1 = ... = j_k = i,
that is Y = <q>. Hence Q(T_H) >= nu(H). QED

## 3. Theorem C (hardness)

Fix a field F. SUBRANK_{k+1}(F): given a tensor T with entries in {0, 1}, of order k+1 and given format, and an integer
q, decide whether Q_F(T) >= q (the input size is n_1 ... n_k m plus the bits of q).

**Theorem C.** For every field F:
1. SUBRANK_4(F) is NP-hard, already for {0,1} tensors; for finite F it is NP-complete.
2. Maximising subrank of {0,1} order-4 tensors (the optimisation version) is NP-hard to approximate within 95/94 - eps
   for every eps > 0; order 5 within 48/47 - eps; order 6 within 30/29 - eps; order 7 within 23/22 - eps; and order
   k+1 within Omega(k / ln k); and, unless NP is contained in BPP, within k / (12 + eps) for k >= k_0(eps)
   (Lee-Svensson-Thiery, arXiv 2409.17831, for k-dimensional matching).

*Proof.* (1) Reduction from 3-dimensional matching (3DM, NP-complete, Karp 1972): an instance is a 3-partite 3-uniform
hypergraph H with edge set E inside V_1 x V_2 x V_3 and an integer q; the question is nu(H) >= q. Map it to (T_H, q). The
tensor T_H has format |V_1| x |V_2| x |V_3| x |E| and |E| ones, computable in time polynomial in the instance size. By
Theorem B, nu(H) >= q iff Q_F(T_H) >= q. So 3DM reduces to SUBRANK_4(F) in polynomial time.
Membership in NP for finite F: a certificate is (A_1, A_2, A_3, C) with q <= min(n_1, n_2, n_3, m) (Q(T) is at most each
dimension, since <q> is a restriction only if each flattening has rank >= q), of polynomial size; checking
(A_1 (x) A_2 (x) A_3 (x) C) T = <q> takes polynomially many field operations. For infinite fields only hardness is
claimed.
(2) The map H -> T_H preserves the objective value exactly (Q(T_H) = nu(H)), so (for the value version) any algorithm approximating Q within a factor rho on {0,1} order-(k+1) tensors approximates
nu within rho on k-partite k-uniform hypergraphs. The inapproximability bounds for maximum k-dimensional matching then
transfer: 95/94 for Max-3DM and 48/47 for Max-4DM (Chlebik-Chlebikova, TCS 2006, even with every element in exactly two
edges), 30/29 for k = 5 and 23/22 for k = 6, and Omega(k / ln k) for general k (Hazan-Safra-Schwartz, Comput. Complexity
2006; their 54/53 for 4-DM is superseded by 48/47), and k / (12 + eps) under NP not in BPP (Lee-Svensson-Thiery).
All these are stated for maximum k-dimensional matching on k-partite k-uniform hypergraphs (checked round 814), which is
exactly the objective nu(H) here. QED

## 4. What could go wrong (for the auditor)

- Restriction convention: the proof uses linear maps on all k+1 factors (subrank in Strassen's sense). Any other
  convention (e.g. degenerations) changes the statement; Remark A' covers border subrank.
- The free factor is essential: with all k+1 coordinates constrained the analogous bound is false in characteristic
  != 2 (the group-algebra tensor of Z/2 has support with no two elements distinct in all three coordinates, yet Q = 2;
  F045 in FAILED_APPROACHES.md). Theorem A uses no condition on the free coordinate, and the proof never needs one.
- Order 3: Theorem A with any choice of free factor reduces to a bipartite matching bound, computable in polynomial time,
  so it cannot give hardness at order 3; that case is open (queue item 3).
- Literature (round 814): Det is Cayley's first hyperdeterminant (Cayley 1843) with the free factor's permutation
  fixed to the identity. Amanov-Yeliussizov (arXiv 2107.08864) use it to prove LOWER bounds on (odd) partition rank and
  slice rank; they do not mention subrank or matchings. The lower bound Q >= induced matching number of the support is
  standard (e.g. Arunachalam-Vrana-Zuiddam). We found no earlier statement of the upper bound Q <= m(T) or of
  Q(T_H) = nu(H).
- Literature (round 813 search): we found no earlier hardness result for subrank; the literature describes the
  complexity of subrank as largely unknown (e.g. Arunachalam-Vrana-Zuiddam, arXiv 1905.03148: "Not much is known about
  the complexity of computing subrank").

## Auditor revision (2026-12-05, second AI audit, run 33)

No statement was changed. Second AI audit: no gap found; record and tests in
audits/AUDIT_ORDER4_SUBRANK_NP_HARD_CLAUDE.md (script audits/scripts/audit_order4_subrank.py).

Auditor remark on Remark A'. The restriction to algebraically closed fields is not needed. Over any field F, if
eps^d <q> + O(eps^{d+1}) = (A_1(eps) (x) ... (x) A_k(eps) (x) C(eps)) T with matrices over F[eps], apply Theorem A to T
over the field F((eps)) (the number m(T) does not depend on the field): for q > m(T), Det of the right side is 0,
while Det(eps^d <q> + O(eps^{d+1})) = eps^{dq} (1 + O(eps)) != 0 because Det is homogeneous of degree q with
Det(<q>) = 1. So the border subrank defined by degenerations is at most m(T) over every field.

Not re-checked in this audit: the constants quoted in Theorem C (2) against the cited papers.

## Auditor revision (2026-12-19, second AI audit, pass 2, run 294)

No statement was changed. Second AI audit, pass 2: no gap found; record and tests in
audits/AUDIT_ORDER4_SUBRANK_NP_HARD_CLAUDE.md (script audits/scripts/audit_order4_subrank_pass2.py).

Auditor note on Theorem C (2), one MINOR clarification. In "order k+1 within Omega(k / ln k)" and "within
k / (12 + eps) for k >= k_0(eps)", k is a FIXED constant: the tensor T_H is given by all its n_1 ... n_k m entries
(Section 3), which is polynomial in the size of H only for fixed k. For each fixed k the reduction H -> T_H is
polynomial and the transfer is exact. A statement with k growing with the input would need the sparse (support list)
encoding, as in R210; it is not claimed here.

Constants checked against the sources in this pass (through a web reader, not by a human): Hazan-Safra-Schwartz
(ECCC TR03-020), Theorem 1: "NP-hard to approximate k-DM to within O(k / ln k)"; Theorem 2: 4-DM, 5-DM, 6-DM within
54/53 - eps, 30/29 - eps, 23/22 - eps. Lee-Svensson-Thiery (arXiv 2409.17831), Theorem 1.1: unless NP is contained in
BPP, for every eps > 0 and k >= k_0(eps), no polynomial-time algorithm approximates k-Dimensional Matching within
k / (12 + eps). Both are stated for k-dimensional matching, as the proof needs. NOT checked: the constants 95/94
(3-DM) and 48/47 (4-DM) attributed to Chlebik-Chlebikova (TCS 2006); the paper was not opened. If only the checked
sources are used, the order-5 constant is 54/53 (as in the registry row R119) instead of 48/47, and order 4 is
APX-hard with the constant of the cited source.
