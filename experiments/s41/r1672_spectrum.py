"""Round 1672 (R713): spectrum of |Z| for all normal forms B(x,z) = x o z + A(x,z) (A_k alternating) at d = 3 and d = 4 (exhaustive),
GL orbit of the diagonal under B -> M^(-1) B(M., M.) (the action preserving D = id), and point counts over F4.
|Z| over F2 via bit masks: for coordinate k and alternating bits a, mask[k][a] = set of (x,z) with x_k z_k + A_k(x,z) = 0."""
import itertools, sys
import numpy as np

def pairs_of(d):
    return [(i, j) for i in range(d) for j in range(i + 1, d)]

def masks(d):
    P = pairs_of(d); e = len(P); n = 2 ** d
    xs = np.array([[(h >> i) & 1 for i in range(d)] for h in range(n)], dtype=np.int64)
    X = np.repeat(xs, n, axis=0); Zz = np.tile(xs, (n, 1))
    out = np.zeros((d, 2 ** e, n * n), dtype=bool)
    for k in range(d):
        base = X[:, k] * Zz[:, k]
        terms = [(X[:, i] * Zz[:, j] + X[:, j] * Zz[:, i]) % 2 for i, j in P]
        for a in range(2 ** e):
            v = base.copy()
            for t in range(e):
                if a >> t & 1: v = v + terms[t]
            out[k, a] = (v % 2) == 0
    return out

def spectrum(d):
    e = d * (d - 1) // 2; m = masks(d); E = 2 ** e
    hist = {}; maxers = []
    if d == 3:
        for a in itertools.product(range(E), repeat=3):
            s = int((m[0, a[0]] & m[1, a[1]] & m[2, a[2]]).sum()); hist[s] = hist.get(s, 0) + 1
            if s == 27: maxers.append(a)
        return hist, maxers
    packed = [np.packbits(m[k], axis=1) for k in range(d)]   # (64, 32) bytes
    pc = np.array([bin(i).count('1') for i in range(256)], dtype=np.int64)
    for a0 in range(E):
        for a1 in range(E):
            ab = packed[0][a0] & packed[1][a1]
            c = ab[None, None, :] & packed[2][:, None, :] & packed[3][None, :, :]
            s = pc[c].sum(axis=2)
            vals, cnts = np.unique(s, return_counts=True)
            for v, c2 in zip(vals, cnts): hist[int(v)] = hist.get(int(v), 0) + int(c2)
            for a2, a3 in np.argwhere(s == 81): maxers.append((a0, a1, int(a2), int(a3)))
    return hist, maxers

def gl(d):
    out = []
    for cols in itertools.product(range(1, 2 ** d), repeat=d):
        M = np.array([[(cols[j] >> i) & 1 for j in range(d)] for i in range(d)], dtype=np.int64)
        r = 0; basis = []
        for x in cols:
            for b in basis: x = min(x, x ^ b)
            if x: basis.append(x)
        if len(basis) == d: out.append(M)
    return out

def inv2(M):
    d = len(M); A = np.concatenate([M % 2, np.eye(d, dtype=np.int64)], axis=1)
    for c in range(d):
        p = next(r for r in range(c, d) if A[r, c])
        A[[c, p]] = A[[p, c]]
        for r in range(d):
            if r != c and A[r, c]: A[r] ^= A[c]
    return A[:, d:]

def orbit_of_diagonal(d):
    """Normal forms M^(-1) ((M x) o (M z)): coordinate k of the image is sum_l Minv[k][l] (M x)_l (M z)_l = x^T (sum_l Minv[k][l] m_l m_l^T) z,
    m_l the l-th row of M; return the alternating parts as bit tuples."""
    P = pairs_of(d); res = set()
    for M in gl(d):
        Mi = inv2(M); code = []
        for k in range(d):
            S = np.zeros((d, d), dtype=np.int64)
            for l in range(d):
                if Mi[k, l]: S ^= np.outer(M[l], M[l])
            assert all(S[i, i] == (1 if i == k else 0) for i in range(d))
            code.append(sum(int(S[i, j]) << t for t, (i, j) in enumerate(P)))
        res.add(tuple(code))
    return res

F4MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]

def f4count(a, d):
    P = pairs_of(d); cnt = 0
    for x in itertools.product(range(4), repeat=d):
        for z in itertools.product(range(4), repeat=d):
            ok = True
            for k in range(d):
                v = F4MUL[x[k]][z[k]]
                for t, (i, j) in enumerate(P):
                    if a[k] >> t & 1: v ^= F4MUL[x[i]][z[j]] ^ F4MUL[x[j]][z[i]]
                if v: ok = False; break
            cnt += ok
    return cnt

if __name__ == '__main__':
    for d in (3, 4):
        hist, maxers = spectrum(d)
        orb = orbit_of_diagonal(d)
        print('d = %d spectrum of |Z|:' % d, dict(sorted(hist.items())))
        print('  maximizers (|Z| = 3^d):', len(maxers), '; GL orbit of the diagonal:', len(orb), '; maximizers outside the orbit:', sum(1 for a in maxers if tuple(a) not in orb), '; orbit elements not maximal:', len(orb - set(map(tuple, maxers))))
        sys.stdout.flush()
    for d in (2, 3):
        e = d * (d - 1) // 2
        cs = [f4count(a, d) for a in itertools.product(range(2 ** e), repeat=d)]
        print('F4, d = %d: max point count %d versus 7^d = %d; values:' % (d, max(cs), 7 ** d), sorted(set(cs)))
