"""Round 1597 (R640).
Part 1: RANK-CODE SELECTION lemma, exact check: for matrices Lam_1..Lam_n over F2 and r >= 1, the set
Low = {gamma in {0,1}^n : rank(sum gamma_c Lam_c) < r} has the property that any two members differ in a set Delta
with rank(sum over Delta of Lam_c) < 2r; hence if every Delta with |Delta| >= beta n has rank >= 2r, Low has Hamming
diameter < beta n and P_p(Low) <= sum_(j < beta n) C(n,j) max(p,1-p)^(n-j)  (crude: 2^(H(beta) n) max(p,1-p)^((1-beta) n)).
Part 2: the apex matrices Lam_c(delta) = sum_d delta_d G_R[c,d] Phi_cd of C1467 (q = 1, p = 1/2): minimum rank of
sum over Delta of Lam_c for |Delta| >= n/3, and the empirical P_gamma(rank L_g < rho m)."""
import random, sys, itertools, math
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def part1(seed):
    rng = random.Random(seed); n, sz = 8, 6
    Lam = [[rng.randrange(1 << sz) if rng.random() < 0.5 else 0 for _ in range(sz)] for _ in range(n)]
    def comb(mask):
        rows = [0] * sz
        for c in range(n):
            if mask >> c & 1:
                rows = [rows[i] ^ Lam[c][i] for i in range(sz)]
        return rank2(rows, sz)
    rk = [comb(mk) for mk in range(1 << n)]
    bad = 0
    for r in range(1, sz + 1):
        low = [mk for mk in range(1 << n) if rk[mk] < r]
        for g1 in low:
            for g2 in low:
                if rk[g1 ^ g2] >= 2 * r: bad += 1
        # diameter bound
        dmin = min([bin(D).count('1') for D in range(1, 1 << n) if rk[D] < 2 * r] + [n + 1])
        diam = max([bin(g1 ^ g2).count('1') for g1 in low for g2 in low] + [0])
        if diam >= dmin and diam > 0:
            # diameter must be achieved by a low-rank-difference set: diam must be <= max size of such Delta
            dmax = max([bin(D).count('1') for D in range(1, 1 << n) if rk[D] < 2 * r] + [0])
            if diam > dmax: bad += 1
    return bad

def build(m, seed):
    rng = random.Random(seed)
    def hv(): return rng.randrange(64)
    I = range(m)
    x = [[rng.randint(0, 1) for _ in I] for _ in I]; y = [[rng.randint(0, 1) for _ in I] for _ in I]
    GLab = [[rng.randint(0, 1) for _ in I] for _ in I]; GRcd = [[rng.randint(0, 1) for _ in I] for _ in I]
    had = [[hv() for _ in I] for _ in I]; hbc = [[hv() for _ in I] for _ in I]
    hxc = [hv() for _ in I]; hxd = [hv() for _ in I]
    # Phi_cd as list of 6m row bitmasks over 6m columns (u = all ones)
    Phi = {}
    for c in I:
        for d in I:
            rows = [0] * (6 * m)
            if GRcd[c][d]:
                for a in I:
                    if not x[a][c]: continue
                    for b in I:
                        if not (GLab[a][b] and y[b][d]): continue
                        for k in range(6):
                            for k1 in range(6):
                                if det2([had[a][d], 1 << k1, hbc[b][c], 1 << k, hxc[c], hxd[d]], 6):
                                    rows[6 * b + k] |= 1 << (6 * a + k1)
            Phi[(c, d)] = rows
    return Phi, rng

def part2(m, seed):
    Phi, rng = build(m, seed)
    delta = [rng.randint(0, 1) for _ in range(m)]
    Lam = []
    for c in range(m):
        rows = [0] * (6 * m)
        for d in range(m):
            if delta[d]:
                rows = [rows[i] ^ Phi[(c, d)][i] for i in range(6 * m)]
        Lam.append(rows)
    def comb(mask):
        rows = [0] * (6 * m)
        for c in range(m):
            if mask >> c & 1:
                rows = [rows[i] ^ Lam[c][i] for i in range(6 * m)]
        return rank2(rows, 6 * m)
    rk = [comb(mk) for mk in range(1 << m)]
    big = [rk[mk] for mk in range(1, 1 << m) if 3 * bin(mk).count('1') >= m]
    return min(big), sum(1 for v in rk if v < m) / (1 << m), sum(rk) / len(rk)

def _main():
    print('part1 violations', sum(part1(s) for s in range(30)), 'over 30 instances, r = 1..6')
    for m in (6, 8):
        for s in range(3):
            mn, plow, mean = part2(m, 31 * m + s)
            print('part2 m', m, 'min rank over |Delta| >= m/3:', mn, '(2 rho m for rho = 1/2:', m, ')',
                  'P_gamma(rank L_g < m) =', round(plow, 4), 'mean rank', round(mean, 1))

if __name__ == '__main__':
    _main()
