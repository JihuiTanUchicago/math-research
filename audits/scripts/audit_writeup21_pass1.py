# Audit run 215, second unit, write-up Section 21.2: the realization conditions.
# Unknowns: entries T[m] of a symmetric 4-linear form over F2^N, m a multiset of size 4.
# (1) T(x,x,y,z) symmetric in (x,y,z);  (2) T(x,x,x,y) = T(x,x,y,y) = T(x,y,y,y).
# Claim checked: the solution space of (1), imposed for ALL vectors x, y, z, is exactly the space of forms whose
# entry depends only on the support set of the index tuple (dimension = number of subsets of size 1..4), and (2)
# adds nothing.
import itertools
def rank(rows):
    b = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in b: v ^= b[h]
            else: b[h] = v; break
    return len(b)
for N in (3, 4, 5):
    ms = list(itertools.combinations_with_replacement(range(N), 4)); idx = {m: i for i, m in enumerate(ms)}
    def lin(vs):  # T(v1,v2,v3,v4) as a mask over unknowns
        r = 0
        for t in itertools.product(*[[a for a in range(N) if v >> a & 1] for v in vs]):
            r ^= 1 << idx[tuple(sorted(t))]
        return r
    e1 = []; e2 = []
    V = range(1 << N)
    for x in V:
        for y in V:
            e2.append(lin((x, x, x, y)) ^ lin((x, x, y, y))); e2.append(lin((x, x, y, y)) ^ lin((x, y, y, y)))
            for z in V:
                e1.append(lin((x, x, y, z)) ^ lin((y, y, x, z)))
    r1 = rank(e1); r12 = rank(e1 + e2); r2 = rank(e2)
    sup = [0] * 0
    # support-only forms: basis vectors = sum of unknowns with a given support
    basis = {}
    for m in ms: basis.setdefault(frozenset(m), 0); basis[frozenset(m)] |= 1 << idx[m]
    ok = all(bin(e & b).count("1") % 2 == 0 for e in set(e1) for b in basis.values())
    print("N=%d: unknowns %d, rank of (1) %d, solution dimension %d, supports of size <= 4: %d, support-only forms satisfy (1): %s, rank of (1)+(2) %d, rank of (2) alone %d"
          % (N, len(ms), r1, len(ms) - r1, len(basis), ok, r12, r2))
