"""Round 1594: APEX-FACTOR (R636). For fixed x-apex x0 the bits nA = G_L[A1, x0], nB = G_L[B, x0]
are independent across x0 and enter W_(x0 g0) only as row/column masks, so
P(x^T W_(x0 g0) y = 0 for all x0, g0 | rest) = prod_x0 2^(-arank(T^x0)) at p = 1/2,
T^x0[a, b, g] = sum_(c,d) x[a,c] y[b,d] G_L[a,b] G_R[c,d] K_(x0 g)(a,b,c,d).
Part 1: exact check by enumeration. Part 2: arank(T)/m for K = 1 (masks G_R[c,g] G_R[d,g])."""
import itertools, random

def rank2(rows, ncols):
    rows = [r for r in rows]; r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(rows)):
            if rows[i] >> c & 1: piv = i; break
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> c & 1: rows[i] ^= rows[r]
        r += 1
    return r

def arank_prob(T, na, nb, ng):
    # returns P_{u,v}(T(u,v,g) = 0 for all g) = E_u 2^(-rank of matrix rows g: (sum_a u_a T[a][b][g])_b)
    tot = 0.0
    for u in range(1 << na):
        rows = []
        for g in range(ng):
            r = 0
            for b in range(nb):
                s = 0
                for a in range(na):
                    if u >> a & 1: s ^= T[a][b][g]
                r |= s << b
            rows.append(r)
        tot += 2.0 ** (-rank2(rows, nb))
    return tot / (1 << na)

def part1(seed):
    rnd = random.Random(seed)
    na, nb, nc, nd, nx, ng = 3, 3, 2, 2, 2, 2
    x = [[rnd.randint(0, 1) for _ in range(nc)] for _ in range(na)]
    y = [[rnd.randint(0, 1) for _ in range(nd)] for _ in range(nb)]
    GLab = [[rnd.randint(0, 1) for _ in range(nb)] for _ in range(na)]
    GRcd = [[rnd.randint(0, 1) for _ in range(nd)] for _ in range(nc)]
    K = {(x0, g, a, b, c, d): rnd.randint(0, 1) for x0 in range(nx) for g in range(ng)
         for a in range(na) for b in range(nb) for c in range(nc) for d in range(nd)}
    GRm = [[rnd.randint(0, 1) for _ in range(ng)] for _ in range(nc + nd)]
    def T(x0):
        return [[[sum(x[a][c] * y[b][d] * GLab[a][b] * GRcd[c][d] * GRm[c][g] * GRm[nc + d][g]
                      * K[(x0, g, a, b, c, d)] for c in range(nc) for d in range(nd)) % 2
                  for g in range(ng)] for b in range(nb)] for a in range(na)]
    Ts = [T(x0) for x0 in range(nx)]
    # direct enumeration over all bits G_L[A1 u B, A2]
    nbits = nx * (na + nb); good = 0
    for bits in range(1 << nbits):
        ok = True
        for x0 in range(nx):
            off = x0 * (na + nb)
            u = [bits >> (off + a) & 1 for a in range(na)]
            v = [bits >> (off + na + b) & 1 for b in range(nb)]
            for g in range(ng):
                s = 0
                for a in range(na):
                    for b in range(nb):
                        s ^= u[a] & v[b] & Ts[x0][a][b][g]
                if s: ok = False; break
            if not ok: break
        good += ok
    direct = good / (1 << nbits)
    prod = 1.0
    for x0 in range(nx): prod *= arank_prob(Ts[x0], na, nb, ng)
    return direct, prod

def part2(m, samples, seed):
    rnd = random.Random(seed); out = []
    for _ in range(samples):
        x = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]
        y = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]
        GLab = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]
        GRcd = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]
        Mc = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]  # G_R[c, g]
        Md = [[rnd.randint(0, 1) for _ in range(m)] for _ in range(m)]  # G_R[d, g]
        T = [[[0] * m for _ in range(m)] for _ in range(m)]
        for g in range(m):
            for a in range(m):
                for b in range(m):
                    if not GLab[a][b]: continue
                    s = 0
                    for c in range(m):
                        if not (x[a][c] and Mc[c][g]): continue
                        for d in range(m):
                            s ^= y[b][d] & Md[d][g] & GRcd[c][d]
                    T[a][b][g] = s
        P = arank_prob(T, m, m, m)
        import math
        out.append(-math.log2(P))
    return sum(out) / len(out), min(out)

def _main():
    for s in range(5):
        d, p = part1(s)
        print('part1 seed', s, 'direct', d, 'product', p, 'equal', abs(d - p) < 1e-12)
    for m in (4, 6, 8, 10):
        mean, mn = part2(m, 6 if m < 10 else 3, 100 + m)
        print('part2 m', m, 'mean arank', round(mean, 2), 'min', round(mn, 2), 'mean/m', round(mean / m, 3))

if __name__ == '__main__':
    _main()
