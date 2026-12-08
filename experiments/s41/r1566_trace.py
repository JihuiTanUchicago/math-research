"""Round 1566: TRACE-CUBIC (R609) exact checks.

P(x,y,z) = Tr(X Y Z), X = sum_{i<L} x_i alpha^i (same for Y, Z), over F_(2^r).
Monomial x_i y_j z_k present iff s_(i+j+k) = Tr(alpha^(i+j+k)) = 1.
Claims checked:
 (1) for a != 0 in F_(2^r) and I, J subsets of [0,L) with alpha^I, alpha^J spanning,
     rank [Tr(a alpha^(i+j))]_(i in I, j in J) = r;
 (2) every window of r consecutive terms of (Tr(gamma alpha^j))_j is nonzero (gamma != 0);
 (3) with S random (q), when alpha^(Y_S) and alpha^(Z_S) span and X_S nonempty-span,
     E_h 2^(-rank M_h[S,S]/2) <= 2^(-dim span alpha^(X_S)) + 2^(-r/2) (exact over h for small S).
"""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

POLY = {4: 0b10011, 5: 0b100101, 6: 0b1000011}

def mul(a, b, r):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a >> r & 1:
            a ^= POLY[r]
    return res

def powers(r, L):
    out, v = [], 1
    for _ in range(3 * L):
        out.append(v); v = mul(v, 2, r)
    return out

def trace(v, r):
    t, w = 0, v
    for _ in range(r):
        t ^= w; w = mul(w, w, r)
    return t & 1

def span_dim(vecs):
    return rank_big(list(vecs))

def _main():
    rng = random.Random(1566)
    bad = 0; cnt = 0
    for r in (4, 5, 6):
        L = 3 * r
        pw = powers(r, L)
        s = [trace(v, r) for v in pw]
        # (2)
        for g in range(1, 1 << r):
            seq = [trace(mul(g, pw[j], r), r) for j in range(L + r)]
            for t in range(L):
                cnt += 1
                if not any(seq[t:t + r]):
                    bad += 1
        # (1)
        for _ in range(40):
            I = [i for i in range(L) if rng.random() < 0.5]
            J = [j for j in range(L) if rng.random() < 0.5]
            if span_dim(pw[i] for i in I) < r or span_dim(pw[j] for j in J) < r:
                continue
            for a in range(1, 1 << r):
                rows = []
                for i in I:
                    x = 0
                    for jj, j in enumerate(J):
                        if trace(mul(a, pw[i + j], r), r):
                            x |= 1 << jj
                    rows.append(x)
                cnt += 1
                if rank_big(rows) != r:
                    bad += 1
    print('checks (1)+(2):', cnt, 'failures', bad)

    # (3) full M_h on S for r = 4, L = 6 (N = 18), S q-random
    r, L = 4, 6
    pw = powers(r, L)
    s = [trace(v, r) for v in pw]
    N = 3 * L
    def var(part, i):
        return part * L + i
    mons = [(var(0, i), var(1, j), var(2, k)) for i in range(L) for j in range(L) for k in range(L) if s[i + j + k]]
    bad3 = 0; tested = 0
    for _ in range(200):
        S = [v for v in range(N) if rng.random() < 0.6]
        XS = [v for v in S if v < L]; YS = [v - L for v in S if L <= v < 2 * L]; ZS = [v - 2 * L for v in S if v >= 2 * L]
        if span_dim(pw[j] for j in YS) < r or span_dim(pw[k] for k in ZS) < r:
            continue
        w = span_dim(pw[i] for i in XS)
        idx = {v: t for t, v in enumerate(S)}
        Sset = set(S)
        # slice matrices restricted to S
        sl = {g: [0] * len(S) for g in S}
        for (a, b, c) in mons:
            for g, u, v in ((a, b, c), (b, a, c), (c, a, b)):
                if g in Sset and u in Sset and v in Sset:
                    sl[g][idx[u]] ^= 1 << idx[v]
                    sl[g][idx[v]] ^= 1 << idx[u]
        tot = 0.0
        for mask in range(1 << len(S)):
            M = [0] * len(S)
            for t, g in enumerate(S):
                if mask >> t & 1:
                    M = [x ^ y for x, y in zip(M, sl[g])]
            tot += 2.0 ** (-rank_big(M) / 2)
        E = tot / 2 ** len(S)
        tested += 1
        if E > 2.0 ** (-w) + 2.0 ** (-r / 2) + 1e-12:
            bad3 += 1; print('FAIL', len(S), w, E)
    print('check (3): tested', tested, 'failures', bad3)


if __name__ == '__main__':
    _main()
