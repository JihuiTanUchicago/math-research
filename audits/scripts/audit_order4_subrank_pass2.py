#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md (R119).

New angle (pass 1 tested order 4 with m(T) = 1): order 3 over F_2, where
Theorem A can be applied with each of the three factors as the free one.
Exact subrank test, written from the definition of a restriction:
<q> <= T iff there are A_1, A_2 (q x n) and C with
(A_1 (x) A_2 (x) C) T = <q>; C is eliminated exactly: for fixed A_1, A_2 the
slices S_e = A_1 T_e A_2^t (e = third index) must contain every diagonal
matrix unit E_ii in their span.  Any of the three factors may play the role
of "third" in this test (the answer does not depend on it); the bound m_f
depends on the free factor f.

T1: random 3 x 3 x 3 tensors over F_2: Q(T) <= min_f m_f(T), tested as
    "no <q> for q = min_f m_f + 1" (q = 2 or 3), all A_1, A_2 examined.
T2: Theorem B for k = 2 (bipartite graphs, order 3, free factor = edges):
    Q(T_H) = nu(H): explicit restriction gives <nu>, no <nu + 1>.
T3: positive control: tensors with a planted <q> are found by the test.
Standard library only.  Run time about 1 minute.
"""
import itertools, random, sys, time

random.seed(20261219)
T0 = time.time()
PAR = [bin(i).count("1") & 1 for i in range(8)]


def rowvec(mask, M):
    """mask (3-bit row selector) times 3 x 3 matrix M (list of row masks)."""
    r = 0
    for a in range(3):
        if mask >> a & 1:
            r ^= M[a]
    return r


def in_span(vectors, targets):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    for t in targets:
        while t:
            h = t.bit_length() - 1
            if h not in basis:
                return False
            t ^= basis[h]
    return True


def full_rank_tuples(q):
    out = []
    for rows in itertools.product(range(1, 8), repeat=q):
        # rank q over F_2
        if q == 2 and rows[0] == rows[1]:
            continue
        if q == 3 and (len(set(rows)) < 3 or rows[0] ^ rows[1] == rows[2]):
            continue
        out.append(rows)
    return out


FR = {2: full_rank_tuples(2), 3: full_rank_tuples(3)}
assert len(FR[2]) == 42 and len(FR[3]) == 168


def has_unit(slices, q):
    """slices: list of 3 x 3 matrices over F_2 (each a list of 3 row masks).
    True iff <q> is a restriction of the tensor with these slices.
    A_1, A_2 can be taken of rank q (a restriction to <q> has flattening
    rank q in every factor)."""
    pre = [[rowvec(m, S) for m in range(8)] for S in slices]
    targets = [1 << (i * q + i) for i in range(q)]
    for A1 in FR[q]:
        rv = [[p[r] for r in A1] for p in pre]
        for A2 in FR[q]:
            vecs = []
            for rr in rv:
                v = 0
                for j1 in range(q):
                    x = rr[j1]
                    for j2 in range(q):
                        if PAR[x & A2[j2]]:
                            v |= 1 << (j1 * q + j2)
                vecs.append(v)
            if in_span(vecs, targets):
                return True
    return False


def max_bip_matching(pairs, n=3):
    best = 0
    pairs = list(pairs)
    for r in range(1, n + 1):
        for sub in itertools.combinations(pairs, r):
            if len({p[0] for p in sub}) == r and len({p[1] for p in sub}) == r:
                best = r
                break
        else:
            break
    return best


def m_free(supp, f):
    """m(T) with coordinate f free: largest set of support elements pairwise
    distinct in the two other coordinates."""
    others = [c for c in range(3) if c != f]
    # two support elements with the same pair of non-free coordinates cannot
    # both be chosen, so it is a bipartite matching number
    pairs = {(s[others[0]], s[others[1]]) for s in supp}
    return max_bip_matching(pairs)


def slices_of(supp, n3):
    sl = [[0, 0, 0] for _ in range(n3)]
    for (a, b, e) in supp:
        sl[e][a] ^= 1 << b
    return sl


def flat_ranks(supp):
    out = []
    for f in range(3):
        rows = {}
        for s in supp:
            o = [s[c] for c in range(3) if c != f]
            rows[s[f]] = rows.get(s[f], 0) | 1 << (o[0] * 3 + o[1])
        basis = {}
        for v in rows.values():
            while v:
                h = v.bit_length() - 1
                if h in basis:
                    v ^= basis[h]
                else:
                    basis[h] = v
                    break
        out.append(len(basis))
    return out


# ---- T3 first (positive control of the test itself)
ctrl = 0
for q in (2, 3):
    for _ in range(6):
        # planted: random invertible changes of basis of <q> padded
        g = [random.choice(FR[3]) for _ in range(3)]
        cells = set()
        for i in range(q):
            for a in range(3):
                for b in range(3):
                    for c in range(3):
                        if (g[0][i] >> a & 1) and (g[1][i] >> b & 1) and (g[2][i] >> c & 1):
                            cells ^= {(a, b, c)}
        assert has_unit(slices_of(cells, 3), q)
        ctrl += 1
print("T3: %d planted tensors (<q> under invertible maps, q = 2, 3): found by the exact test" % ctrl)

# ---- T1
stats = {}
viol = 0
beats_flat = 0
N1 = 0
for trial in range(4000):
    dens = random.choice([0.15, 0.2, 0.25, 0.3, 0.4])
    supp = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if random.random() < dens]
    if not supp:
        continue
    ms = [m_free(supp, f) for f in range(3)]
    mm = min(ms)
    if mm >= 3:
        continue
    fr = min(flat_ranks(supp))
    q = mm + 1
    if q == 3 and stats.get(3, 0) >= 500:
        continue
    N1 += 1
    stats[q] = stats.get(q, 0) + 1
    if fr >= q:
        beats_flat += 1          # flattening ranks do not exclude <q>
    if has_unit(slices_of(supp, 3), q):
        viol += 1
        print("VIOLATION", supp, ms)
print("T1: %d random 3x3x3 tensors over F_2, q = min_f m_f + 1: tested q counts %s; "
      "restrictions to <q> found: %d; in %d of them all flattening ranks are >= q "
      "(the bound is not a flattening bound there)  [%.0fs]"
      % (N1, dict(sorted(stats.items())), viol, beats_flat, time.time() - T0))
assert viol == 0

# ---- T2
n2 = 0
cnt = {}
allpairs = [(a, b) for a in range(3) for b in range(3)]
for trial in range(60):
    E = random.sample(allpairs, random.randint(1, 5))
    nu = max_bip_matching(E)
    supp = [(a, b, i) for i, (a, b) in enumerate(E)]
    assert m_free(supp, 2) == nu
    sl = slices_of(supp, len(E))
    # explicit restriction of Theorem B: has_unit must find <nu>
    assert has_unit(sl, nu) if nu >= 2 else True
    if nu <= 2:
        if cnt.get(nu, 0) >= (25 if nu == 1 else 18):
            continue
        cnt[nu] = cnt.get(nu, 0) + 1
        assert not has_unit(sl, nu + 1), E
        n2 += 1
print("T2: %d bipartite graphs on 3 + 3 vertices (nu = 1, 2 counts %s): m(T_H) = nu(H), "
      "<nu> found, no <nu + 1> over F_2 (all rank-q pairs A_1, A_2)  [%.0fs]"
      % (n2, dict(sorted(cnt.items())), time.time() - T0))
print("all tests passed")
