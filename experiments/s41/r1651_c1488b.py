"""Round 1651 (R692): proof checks for C1488b and the low-rank part of C1489.
(1) BLOCK FORM: with H = supp h, L_h[e][f] = A_ef (h_e + h_f) (e != f), L_h[e][e] = (Ah)_e; the principal submatrices
    of L_h on E1 meet H and on E1 minus H are identities (E1 = supp(Ah)), so rank L_h >= wt(Ah)/2. Exact, all h, N <= 8.
(2) C1488b: bias(T_Q) = E_h 2^(-rank L_h) <= E_h 2^(-wt(Ah)/2) <= ((1 + 2^(-1/2))/2)^(rank A) (information set),
    i.e. arank(T_Q) >= c0 rank_F2(A), c0 = log2(2/(1 + 2^(-1/2))) = 0.2284. Exact on graphs N <= 8.
(3) LOW-RANK C1489: a degree-2 phase f = i^(L) (-1)^(B) with M = A_B + diag(c mod 2) of F2-rank s has Walsh support
    spanning a space of dimension <= s + 1 (f is a function of s + 1 classical linear forms); i^(W^2) depends only on
    W mod 2. Exact for random (L, B), N <= 8."""
import itertools, math, random, sys, cmath
sys.path.insert(0, '.')
from r1649_graphrank import bias_G, rank_rows

def Lh_rank(adj, N, h):
    Ah = 0
    for i in range(N):
        if h >> i & 1: Ah ^= adj[i]
    rows = []
    for e in range(N):
        v = 0
        for f in range(N):
            if f == e:
                if Ah >> e & 1: v |= 1 << f
            elif adj[e] >> f & 1 and ((h >> e & 1) ^ (h >> f & 1)): v |= 1 << f
        rows.append(v)
    return rank_rows(rows), bin(Ah).count('1')

def _main():
    rng = random.Random(1651); bad = [0, 0, 0, 0]; c0 = math.log2(2 / (1 + 2 ** -0.5)); worst = 9e9
    for N in (4, 5, 6, 7, 8):
        for t in range(6):
            adj = [0] * N
            for e, f in itertools.combinations(range(N), 2):
                if rng.random() < [0.2, 0.5, 0.9][t % 3]: adj[e] |= 1 << f; adj[f] |= 1 << e
            rA = rank_rows(adj)
            if rA == 0: continue
            tot = 0.0
            for h in range(1 << N):
                r, w = Lh_rank(adj, N, h)
                if 2 * r < w: bad[0] += 1
                tot += 2.0 ** (-r)
            tot /= 1 << N
            if abs(tot - bias_G(adj, N)) > 1e-12: bad[1] += 1
            if tot > ((1 + 2 ** -0.5) / 2) ** rA + 1e-12: bad[2] += 1
            worst = min(worst, -math.log2(tot) / rA)
    for N in (4, 6, 8):
        for t in range(8):
            c = [rng.randrange(4) for _ in range(N)]
            Bp = [(e, f) for e, f in itertools.combinations(range(N), 2) if rng.random() < [0.1, 0.4][t % 2]]
            if t % 4 == 3: Bp = Bp[:2]
            f = []
            for x in range(1 << N):
                L = sum(c[i] for i in range(N) if x >> i & 1)
                bq = sum(1 for e, g in Bp if x >> e & 1 and x >> g & 1) & 1
                f.append((1j) ** L * (-1) ** bq)
            supp = []
            for s in range(1 << N):
                v = sum(f[x] * (-1) ** bin(x & s).count('1') for x in range(1 << N))
                if abs(v) > 1e-9: supp.append(s)
            dim = rank_rows([s ^ supp[0] for s in supp]) + (1 if supp[0] else 0)
            M = [0] * N
            for e, g in Bp: M[e] ^= 1 << g; M[g] ^= 1 << e
            for i in range(N):
                if c[i] & 1: M[i] ^= 1 << i
            if dim > rank_rows(M) + 1: bad[3] += 1
    print('(1) rank L_h >= wt(Ah)/2 failures', bad[0], '; bias formula mismatches', bad[1])
    print('(2) bias(T_Q) <= ((1 + 2^-1/2)/2)^rank A failures', bad[2], '; min arank/rankA %.3f (c0 = %.4f)' % (worst, c0))
    print('(3) Walsh support dimension <= rank M + 1 failures', bad[3])
    ok = all((w * w) % 4 == w % 2 for w in range(1000))
    print('(3b) i^(W^2) depends only on W mod 2:', ok)

if __name__ == '__main__':
    _main()
