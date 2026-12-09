"""Round 1596 (R639). Apex tensor T^x0 (true cofactor) and its double linearization:
cof = det[h(ad), h(ag), h(bc), h(bg), h(x0c), h(x0d)] = sum_(k,k1) h_k(bg) h_k1(ag) omega_(k,k1)(a,b,c,d),
omega_(k,k1) = det with row bg -> e_k and row ag -> e_k1 (independent of g).
Then M_u[b,g] = sum_a u_a T[a,b,g] = sum_(k,k1,a) h_k(bg) Lg[(b,k),(a,k1)] h_k1(ag),
Lg[(b,k),(a,k1)] = u_a G_L[a,b] sum_(c,d) x[a,c] y[b,d] G_R[c,g] G_R[d,g] G_R[c,d] omega_(k,k1)(a,b,c,d).
Part 1: exact check of this identity. Part 2: rank(Lg)/m (the quantity of C1467)."""
import random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def inst(m, seed, q):
    rng = random.Random(seed)
    def hv(): return rng.randrange(64) if rng.random() < q else 0
    I = range(m)
    D = dict(x=[[rng.randint(0, 1) for _ in I] for _ in I], y=[[rng.randint(0, 1) for _ in I] for _ in I],
             GLab=[[rng.randint(0, 1) for _ in I] for _ in I], GRcd=[[rng.randint(0, 1) for _ in I] for _ in I],
             GRcg=[[rng.randint(0, 1) for _ in I] for _ in I], GRdg=[[rng.randint(0, 1) for _ in I] for _ in I],
             had=[[hv() for _ in I] for _ in I], hag=[[hv() for _ in I] for _ in I],
             hbc=[[hv() for _ in I] for _ in I], hbg=[[hv() for _ in I] for _ in I],
             hxc=[hv() for _ in I], hxd=[hv() for _ in I], u=[rng.randint(0, 1) for _ in I])
    return D

def omega(D, a, b, c, d):
    out = {}
    for k in range(6):
        for k1 in range(6):
            out[(k, k1)] = det2([D['had'][a][d], 1 << k1, D['hbc'][b][c], 1 << k, D['hxc'][c], D['hxd'][d]], 6)
    return out

def Lmat(D, m, g, OM):
    rows = []
    for b in range(m):
        for k in range(6):
            r = 0
            for a in range(m):
                if not (D['u'][a] and D['GLab'][a][b]): continue
                for k1 in range(6):
                    s = 0
                    for c in range(m):
                        if not (D['x'][a][c] and D['GRcg'][c][g]): continue
                        for d in range(m):
                            if D['y'][b][d] and D['GRdg'][d][g] and D['GRcd'][c][d]:
                                s ^= OM[(a, b, c, d)][(k, k1)]
                    if s: r |= 1 << (6 * a + k1)
            rows.append(r)
    return rows

def part1(seed):
    m = 3; D = inst(m, seed, 0.7)
    OM = {(a, b, c, d): omega(D, a, b, c, d) for a in range(m) for b in range(m) for c in range(m) for d in range(m)}
    bad = 0
    for g in range(m):
        L = Lmat(D, m, g, OM)
        H = 0
        for a in range(m): H |= D['hag'][a][g] << (6 * a)
        for b in range(m):
            direct = 0
            for a in range(m):
                if not (D['u'][a] and D['GLab'][a][b]): continue
                for c in range(m):
                    if not (D['x'][a][c] and D['GRcg'][c][g]): continue
                    for d in range(m):
                        if D['y'][b][d] and D['GRdg'][d][g] and D['GRcd'][c][d]:
                            direct ^= det2([D['had'][a][d], D['hag'][a][g], D['hbc'][b][c], D['hbg'][b][g], D['hxc'][c], D['hxd'][d]], 6)
            via = 0
            for k in range(6):
                if D['hbg'][b][g] >> k & 1:
                    via ^= bin(L[6 * b + k] & H).count('1') & 1
            bad += direct != via
    return bad

def part2(m, seed, q):
    D = inst(m, seed, q)
    D['u'] = [1] * m
    OM = {(a, b, c, d): omega(D, a, b, c, d) for a in range(m) for b in range(m) for c in range(m) for d in range(m)}
    return [rank2(Lmat(D, m, g, OM), 6 * m) for g in range(min(m, 3))]

def _main():
    print('part1 failures', sum(part1(s) for s in range(20)), 'over 20 instances x 9 entries')
    for q in (1.0, 0.5):
        for m in (4, 6, 8):
            rs = []
            for s in range(2): rs += part2(m, 1000 * m + s, q)
            print('part2 q', q, 'm', m, 'rank(Lg) values', rs, 'mean/m', round(sum(rs) / len(rs) / m, 2))

if __name__ == '__main__':
    _main()
