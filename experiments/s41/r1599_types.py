"""Round 1599 (R642) exact checks.
(1) Laplace in h(ad): nu_(0,k1,j)(a,c,d) = sum_i h_i(ad) mu_(k1,j,i)(c,d), mu = det[e_i, e_k1, e_j, e_0, h(x0c), h(x0d)].
(2) TYPE lemma: for v, w in F2^6 with v|S5, w|S5 (S5 = coordinates 1..5) nonzero and distinct, there are distinct
    i, j, k1 in S5 with det[e_i, e_k1, e_j, e_0, v, w] = 1; for v|S5 = w|S5 every such determinant is 0.
(3) Kronecker form: on rows c of type v and columns d of type w, Theta_a[(c,j),(d,i)] = x[a,c] G_R[c,d] M_vw[j,i].
(4) Computation: rank of G_R[I,J] for random I, J of size m/8 inside an m x m Bernoulli(1/2) matrix (RANDOM-RANK input)."""
import random, sys, itertools
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def check1(seed):
    rng = random.Random(seed); bad = 0
    for _ in range(300):
        had, hxc, hxd = rng.randrange(64), rng.randrange(64), rng.randrange(64)
        k1, j = rng.randrange(6), rng.randrange(6)
        lhs = det2([had, 1 << k1, 1 << j, 1, hxc, hxd], 6)
        rhs = 0
        for i in range(6):
            if had >> i & 1: rhs ^= det2([1 << i, 1 << k1, 1 << j, 1, hxc, hxd], 6)
        bad += lhs != rhs
    return bad

def check2():
    bad = 0; S5 = [1, 2, 3, 4, 5]
    for v in range(64):
        for w in range(64):
            vs, ws = v >> 1, w >> 1
            if vs == 0 or ws == 0: continue
            ok = any(det2([1 << i, 1 << k1, 1 << j, 1, v, w], 6) for i, k1, j in itertools.permutations(S5, 3))
            if vs != ws and not ok: bad += 1
            if vs == ws and ok: bad += 1
    return bad

def check3(seed):
    rng = random.Random(seed); m = 6; bad = 0
    v, w = 0b000110, 0b011000
    for _ in range(20):
        GR = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
        x = [rng.randint(0, 1) for _ in range(m)]
        had = [rng.randrange(64) for _ in range(m)]
        for k1 in (1, 2, 3, 4, 5):
            M = [[det2([1 << i, 1 << k1, 1 << j, 1, v, w], 6) for i in range(6)] for j in range(6)]
            for c in range(m):
                for j in range(6):
                    # row (a,k1) entry (c,j) of sum over d of G_R[c,d] nu: direct vs Kronecker form
                    direct = 0; kron = 0
                    for d in range(m):
                        if x[c] and GR[c][d]:
                            direct ^= det2([had[d], 1 << k1, 1 << j, 1, v, w], 6)
                            for i in range(6):
                                kron ^= (had[d] >> i & 1) & M[j][i]
                    bad += direct != kron
    return bad

def comp4():
    rng = random.Random(1599); out = []
    for m in (32, 64, 128):
        rs = []
        for _ in range(5):
            s = m // 8
            rows = [sum(rng.randint(0, 1) << t for t in range(s)) for _ in range(s)]
            rs.append(rank2(rows, s))
        out.append((m, s, min(rs), sum(rs) / 5))
    return out

def _main():
    print('check1 Laplace failures', sum(check1(s) for s in range(3)), 'of 900')
    print('check2 TYPE lemma failures', check2(), 'over all 64 x 64 pairs')
    print('check3 Kronecker failures', check3(5), 'of', 20 * 5 * 6 * 6)
    for m, s, mn, mean in comp4():
        print('comp4 m', m, 'block', s, 'min rank', mn, 'mean', mean)

if __name__ == '__main__':
    _main()
