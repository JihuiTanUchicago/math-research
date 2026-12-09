"""Round 1598 (R641). Row (b,k) of Sigma_Delta = sum over c in Delta of Lam_c(delta) is r_b = Gamma_b eta_b with
eta_b = (h_j(bc))_(c in Delta, j) private to b, and
Gamma_b[(a,k1),(c,j)] = u_a G_L[a,b] 1(c in Delta) x[a,c] sum_d delta_d G_R[c,d] y[b,d] nu_(k,k1,j)(a,c,d),
nu_(k,k1,j)(a,c,d) = det[h(ad), e_k1, e_j, e_k, h(x0c), h(x0d)] (no b).
Part 1: exact check of r_b = Gamma_b eta_b. Part 2: rank Gamma_b (k = 0) over the private randomness of b."""
import random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def inst(m, rng, q=1.0):
    def hv(): return rng.randrange(64) if rng.random() < q else 0
    I = range(m)
    return dict(x=[[rng.randint(0, 1) for _ in I] for _ in I], y=[[rng.randint(0, 1) for _ in I] for _ in I],
                GLab=[[rng.randint(0, 1) for _ in I] for _ in I], GRcd=[[rng.randint(0, 1) for _ in I] for _ in I],
                had=[[hv() for _ in I] for _ in I], hbc=[[hv() for _ in I] for _ in I],
                hxc=[hv() for _ in I], hxd=[hv() for _ in I], u=[rng.randint(0, 1) for _ in I],
                delta=[rng.randint(0, 1) for _ in I], Delta=[rng.randint(0, 1) for _ in I])

def nu(D, a, c, d, k, k1, j):
    return det2([D['had'][a][d], 1 << k1, 1 << j, 1 << k, D['hxc'][c], D['hxd'][d]], 6)

def gamma_rows(D, m, b, k):
    # Gamma_b as list over (a,k1) of bitmask over (c,j)
    out = []
    for a in range(m):
        for k1 in range(6):
            r = 0
            if D['u'][a] and D['GLab'][a][b]:
                for c in range(m):
                    if not (D['Delta'][c] and D['x'][a][c]): continue
                    for j in range(6):
                        s = 0
                        for d in range(m):
                            if D['delta'][d] and D['GRcd'][c][d] and D['y'][b][d]:
                                s ^= nu(D, a, c, d, k, k1, j)
                        if s: r |= 1 << (6 * c + j)
            out.append(r)
    return out

def part1(seed):
    rng = random.Random(seed); m = 3; D = inst(m, rng, 0.7); bad = 0
    for b in range(m):
        eta = 0
        for c in range(m): eta |= D['hbc'][b][c] << (6 * c)
        for k in range(6):
            G = gamma_rows(D, m, b, k)
            for a in range(m):
                for k1 in range(6):
                    via = bin(G[6 * a + k1] & eta).count('1') & 1
                    direct = 0
                    if D['u'][a] and D['GLab'][a][b]:
                        for c in range(m):
                            if not (D['Delta'][c] and D['x'][a][c]): continue
                            for d in range(m):
                                if D['delta'][d] and D['GRcd'][c][d] and D['y'][b][d]:
                                    direct ^= det2([D['had'][a][d], 1 << k1, D['hbc'][b][c], 1 << k, D['hxc'][c], D['hxd'][d]], 6)
                    bad += via != direct
    return bad

def part2(m, seed, trials):
    rng = random.Random(seed); D = inst(m, rng)
    D['u'] = [1] * m; D['Delta'] = [1] * m
    rs = []
    for t in range(trials):  # resample the private randomness of b = 0
        for a in range(m): D['GLab'][a][0] = rng.randint(0, 1)
        D['y'][0] = [rng.randint(0, 1) for _ in range(m)]
        G = gamma_rows(D, m, 0, 0)
        # transpose to rank: rank of the 6m x 6m matrix given by rows G
        rs.append(rank2(G, 6 * m))
    return rs

def _main():
    print('part1 failures', sum(part1(s) for s in range(15)), 'over 15 instances x 162 entries')
    for m in (4, 6, 8):
        for s in range(2):
            rs = part2(m, 77 * m + s, 20 if m < 8 else 10)
            print('part2 m', m, 'inst', s, 'rank Gamma_b over private b-randomness: min', min(rs),
                  'mean', round(sum(rs) / len(rs), 1), 'frac < m:', sum(1 for v in rs if v < m) / len(rs))

if __name__ == '__main__':
    _main()
