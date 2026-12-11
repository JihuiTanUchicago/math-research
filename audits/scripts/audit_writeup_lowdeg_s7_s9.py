#!/usr/bin/env python3
"""Second AI audit, run 160: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 7 to 9.
C1 phi(3), phi(4), phi(5) of TRI-GROUP by exact enumeration, thresholds 295 and 585.
C2 TRI-QUAD: constants 0.000499 and 2.77e-5; where the explicit bound beats TRI-GROUP (gamma = 0.01 and optimized).
C3 COUPLING-D exactly on random polynomials (N = 6), null and planted form.
C4 BIASED-SZ exhaustively (all nonzero multilinear polynomials in 3 variables, several bias vectors).
C5 RANDOM-RANK-MASKED exactly on small masks.
C6 SPLIT-PIVOT constants.
Usage: python3 audit_writeup_lowdeg_s7_s9.py   (standard library only, about 10 s)"""
import itertools, math, random
random.seed(1607)
p = math.exp(-2); q = 2*p

def rank2(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        v = rows.pop(); rk += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]; rows = [w for w in rows if w]
    return rk

def phi(g):
    edges = list(itertools.combinations(range(g), 2)); idx = {e: i for i, e in enumerate(edges)}
    tri = []
    for a, b, c in itertools.combinations(range(g), 3):
        tri.append((idx[a, b], idx[a, c], idx[b, c]))
    tot = 0.0
    for st in itertools.product(range(3), repeat=len(edges)):   # 0 outside S, 1 in S - h, 2 in h
        rows = [0]*len(edges)
        for t in tri:
            if st[t[0]] and st[t[1]] and st[t[2]]:
                for x in range(3):
                    if st[t[x]] == 2:
                        e, f = [t[y] for y in range(3) if y != x]
                        rows[e] ^= 1 << f; rows[f] ^= 1 << e
        w = 1.0
        for s in st: w *= (1-q) if s == 0 else p
        tot += w * 2**(-rank2(rows)/2)
    return tot

print('C1 phi(3) = %.6f phi(4) = %.6f' % (phi(3), phi(4)), end=' ')
p5 = phi(5); print('phi(5) = %.6f' % p5)
for target in (0.1, 0.01):
    m = 1
    while p5**(m/2) > target: m += 1
    print('   adv <= %g needs %d groups, n - k >= %d' % (target, m, 5*m))

L1 = math.log(1/(1-p))
print('C2 (3 p^2/16) ln(1/(1-p)) = %.6f ; divided by 18: %.4e' % (3*p*p/16*L1, 3*p*p/16*L1/18))
def lnquad(m, gamma):
    w = m//3; r = math.ceil(p*w/2); c = math.ceil(p*w); t = r//2
    a = gamma*w + r*math.log(2) - (c-t)*(r-t)*L1
    b = w*math.log(math.exp(-p*w/8) + math.exp(-p*w/4) + math.exp(-gamma*w) + 2**(-t/2))
    mx = max(a, b); return min(0.0, mx + math.log(math.exp(a-mx) + math.exp(b-mx)))/2
def lngroup(m): return (m//5)/2*math.log(p5)
for label, f in (('gamma = 0.01', lambda m: lnquad(m, 0.01)), ('best gamma on a grid', lambda m: min(lnquad(m, g/2000) for g in range(1, 60)))):
    better = [m for m in range(100, 2001) if f(m) < lngroup(m)]
    worse_after = [m for m in range(better[0], 2001) if f(m) >= lngroup(m)]
    print('   TRI-QUAD vs TRI-GROUP,', label, ': first better at n - k =', better[0], '; still worse at', len(worse_after),
          'later values, the last one', worse_after[-1] if worse_after else None, '; at 560: %.3f vs %.3f' % (f(560), lngroup(560)))

# C3 COUPLING-D
N = 6
def bias(P, law):   # P: set of monomial masks; law: list of P(x_i = 1), or None for forced values
    tot = 0.0
    for x in range(1 << N):
        w = 1.0
        for i in range(N): w *= law[i] if x >> i & 1 else 1-law[i]
        if w == 0: continue
        val = sum(1 for mono in P if x & mono == mono) & 1
        tot += w * (-1)**val
    return tot
worst = 0
for trial in range(20):
    P = set(random.randrange(1, 1 << N) for _ in range(random.randrange(1, 9)))
    EK = random.choice([0, 0b000011, 0b010100])
    lhs = bias(P, [1.0 if EK >> i & 1 else p for i in range(N)])
    rhs = 0.0
    for S in range(1 << N):
        if S & EK: continue                      # S ranges over subsets of the complement of E(K)
        wS = 1.0
        for i in range(N):
            if not EK >> i & 1: wS *= q if S >> i & 1 else 1-q
        rhs += wS * bias(P, [1.0 if EK >> i & 1 else (0.5 if S >> i & 1 else 0.0) for i in range(N)])
    worst = max(worst, abs(lhs-rhs))
print('C3 COUPLING-D (null and planted form), 20 random polynomials on 6 coordinates: largest |lhs - rhs| = %.2e' % worst)

# C4 BIASED-SZ
monos = list(range(8)); worst = 9
for coeffs in range(1, 1 << 8):
    P = [m for m in monos if coeffs >> m & 1]
    D = max(bin(m).count('1') for m in P)
    for law in ([p, p, p], [p, 0.5, 1-p], [1-p, 1-p, 1-p], [0.3, 0.6, p]):
        pr = 0.0
        for x in range(8):
            w = 1.0
            for i in range(3): w *= law[i] if x >> i & 1 else 1-law[i]
            if sum(1 for m in P if x & m == m) & 1: pr += w
        worst = min(worst, pr/p**D)
print('C4 BIASED-SZ, all 255 nonzero polynomials in 3 bits, 4 bias vectors in [p, 1-p]: least P(F = 1)/p^D = %.4f (must be >= 1)' % worst)

# C5 RANDOM-RANK-MASKED
worst = 0
for trial in range(12):
    r, c = random.choice([(2, 3), (3, 3), (3, 4)])
    masks = [random.sample(range(c), random.randrange(2, c+1)) for _ in range(r)]
    c1 = min(len(K) for K in masks)
    cells = [(a, j) for a in range(r) for j in masks[a]]
    dist = [0.0]*(min(r, c)+1)
    for bits in itertools.product((0, 1), repeat=len(cells)):
        rows = [0]*r; w = 1.0
        for (a, j), b in zip(cells, bits):
            w *= p if b else 1-p
            if b: rows[a] |= 1 << j
        dist[rank2(rows)] += w
    for t in range(1, r+1):
        lhs = sum(dist[:t]); rhs = 2**r * (1-p)**(max(c1-t, 0)*(r-t))
        worst = max(worst, lhs/rhs)
print('C5 RANDOM-RANK-MASKED, 12 random masks, all t: largest (left side)/(right side) = %.3f (must be <= 1)' % worst)
qp = p/(1-p)
print('C6 SPLIT-PIVOT at q1 = q2 = p: q\' = %.4f, 1 - q\'^2/2 = %.5f, direction density p/2 = %.4f' % (qp, 1-qp*qp/2, p/2))
