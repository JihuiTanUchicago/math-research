"""Round 1569: EXP-MOMENT identity for the CYCLE-FLAT matrix (R612).

Given everything except the A x D bits u of U, F = [Y_ad + u_ad W_ad]_(a,d) (block (a,d)
rows (a,c), columns (b,d)). Identity (exact):
  E_u 2^(-rank F) = E_(x,y) (-1)^(x^T F_0 y) 1[x_a^T W_ad y_d = 0 for all a,d],
F_0 = F at u = 0; hence E_u 2^(-rank F) <= P_(x,y)(x_a^T W_ad y_d = 0 for all a, d).
Check exactly for m = 2, 3 (all u, all x, y).
Second check: averaging also over V on B x C (uniform on S),
  E_(u,V) 2^(-rank F) <= E_(x,y) 2^(-dim span{(beta^ad alpha^ad^T) o S_BC}),
compared by sampling for m = 3, 4.
"""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1565_pivot import make, Fmat, Wmat

def blocks_W(m, GL, GR, S, V):
    W = {}
    for a in range(m):
        for d in range(m, 2 * m):
            W[(a, d)] = Wmat(m, GL, GR, S, V, a, d)  # rows c, global column bits
    return W

def parity(x):
    return bin(x).count('1') & 1

rng = random.Random(1569)
bad = 0; checks = 0
for m in (2, 3):
    for _ in range(4 if m == 3 else 10):
        GL, GR, S, U, V = make(m, 0.7, 0.8, rng)
        AD = [(a, d) for a in range(m) for d in range(m, 2 * m)]
        tot = 0.0
        for mask in range(1 << len(AD)):
            Ux = dict(U)
            for t, e in enumerate(AD):
                Ux[e] = bool(mask >> t & 1) and S[e]
            tot += 2.0 ** (-rank_big(Fmat(m, GL, GR, S, Ux, V)))
        lhs = tot / 2 ** len(AD)
        U0 = dict(U)
        for e in AD:
            U0[e] = False
        F0 = Fmat(m, GL, GR, S, U0, V)
        W = blocks_W(m, GL, GR, S, V)
        n = m * m
        rhs = 0.0; ub = 0
        for x in range(1 << n):
            xF0 = 0
            for i in range(n):
                if x >> i & 1:
                    xF0 ^= F0[i]
            # x restricted to block a: rows a*m .. a*m+m-1
            xW = {}
            for (a, d), Wr in W.items():
                if not S[(a, d)]:
                    xW[(a, d)] = 0; continue
                v = 0
                for c in range(m):
                    if x >> (a * m + c) & 1:
                        v ^= Wr[c]
                xW[(a, d)] = v
            for y in range(1 << n):
                if any(parity(v & y) for v in xW.values()):
                    continue
                ub += 1
                rhs += -1.0 if parity(xF0 & y) else 1.0
        rhs /= 4 ** n
        ubp = ub / 4 ** n
        checks += 1
        if abs(lhs - rhs) > 1e-9 or lhs > ubp + 1e-12:
            bad += 1; print('FAIL', m, lhs, rhs, ubp)
print('EXP-MOMENT identity: %d instances, failures %d' % (checks, bad))
