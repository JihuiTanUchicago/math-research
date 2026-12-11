#!/usr/bin/env python3
"""Audit run 155 (MILESTONE_B Sections 666 to 673, R838 to R845). Independent of the author programs.
Modes:
  lemma [seed] [n]  random square matrices over F2: R838 (k-row lemma, k = corank) and R845 (ii), (iii)
                    as stated and in the corrected form X2 of the auditor revision.
  f396              the stored form experiments/s41/r1804_f396_form.txt: R_3, ranks, kernels, pushforwards,
                    single and double repairs, mixed-pair criterion, degree-2 test.
Normal form: B symmetric bilinear on F2^d with B(e_i,e_i) = e_i; M_x y = B(x,y); R_t = {x : rank M_x <= t};
N_t[x][y] = [B(x,y) = x]; modification (x,c), c nonzero in im M_x: row x replaced by [B(x,y) = x + c].
Matrices are lists of row bitmasks."""
import sys, random, itertools, os

def rank(rows):
    p = {}; r = 0
    for x in rows:
        while x:
            h = x.bit_length() - 1
            if h not in p: p[h] = x; r += 1; break
            x ^= p[h]
    return r

def kernel(rows, m):
    """basis of {z : rows . z = 0}, columns 0..m-1"""
    piv = {}; rr = []
    for x in rows:
        for h, q in piv.items():
            if x >> h & 1: x ^= q
        if x:
            h = x.bit_length() - 1
            for g in list(piv):
                if piv[g] >> h & 1: piv[g] ^= x
            piv[h] = x
    free = [c for c in range(m) if c not in piv]
    out = []
    for f in free:
        z = 1 << f
        for h, q in piv.items():
            if q >> f & 1: z |= 1 << h
        out.append(z)
    return out

def transpose(rows, m):
    return [sum(((rows[i] >> j) & 1) << i for i in range(len(rows))) for j in range(m)]

def par(x): return bin(x).count('1') & 1

def mode_lemma(seed, n):
    rnd = random.Random(seed)
    st = dict(r838=0, r838_bad=0, ii_corank2=0, ii_cases=0, iii_cases=0, iii_stated_bad=0, iii_corr_bad=0, outout_repairs=0)
    for _ in range(n):
        m = rnd.randint(2, 7)
        k = rnd.randint(1, min(3, m - 1))
        # random matrix of corank exactly k
        while True:
            A = [rnd.getrandbits(m) for _ in range(m - k)]
            if rank(A) == m - k: break
        rows = []
        for i in range(m):
            x = 0
            for a in A:
                if rnd.getrandbits(1): x ^= a
            rows.append(x)
        if rank(rows) != m - k: continue
        V = kernel(transpose(rows, m), m); R = kernel(rows, m)
        xs = rnd.sample(range(m), k); ds = [rnd.getrandbits(m) for _ in range(k)]
        r2 = rows[:]
        for x, dl in zip(xs, ds): r2[x] ^= dl
        a = rank([sum(((V[j] >> xs[i]) & 1) << j for j in range(k)) for i in range(k)]) == k
        b = rank([sum(par(ds[i] & R[j]) << j for j in range(k)) for i in range(k)]) == k
        st['r838'] += 1
        if (rank(r2) == m) != (a and b): st['r838_bad'] += 1
        if k != 1: continue
        v, rho = V[0], R[0]
        out = [x for x in range(m) if not v >> x & 1]; inn = [x for x in range(m) if v >> x & 1]
        if not out or not inn: continue
        x2 = rnd.choice(out); x1 = rnd.choice(inn); d2 = rnd.getrandbits(m); d1 = rnd.getrandbits(m)
        N2 = rows[:]; N2[x2] ^= d2
        if par(d2 & rho) == 0:
            st['ii_cases'] += 1
            if rank(N2) == m - 2: st['ii_corank2'] += 1
        Nf = N2[:]; Nf[x1] ^= d1
        repaired = rank(Nf) == m
        st['iii_cases'] += 1
        if par(d2 & rho) == 1:
            R2 = kernel(N2, m); assert len(R2) == 1
            rho2 = R2[0]
            # rho2 solves N z = e_x2, d2 . z = 1
            assert all(par(rows[i] & rho2) == (1 if i == x2 else 0) for i in range(m)) and par(d2 & rho2) == 1
            stated = par(d1 & rho2) == 1
            corr = stated
        else:
            stated = False
            corr = rank(N2) == m - 1 and par(d1 & rho) == 1
        if stated != repaired: st['iii_stated_bad'] += 1
        if corr != repaired: st['iii_corr_bad'] += 1
        if len(out) >= 2:
            y1, y2 = rnd.sample(out, 2); No = rows[:]; No[y1] ^= rnd.getrandbits(m); No[y2] ^= rnd.getrandbits(m)
            if rank(No) == m: st['outout_repairs'] += 1
    print('lemma seed', seed, 'n', n, st)

def load_f396():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'experiments', 's41', 'r1804_f396_form.txt')
    line = open(path).readline()
    a = line.strip().split(':')[-1]
    assert len(a) == 50
    d = 5; bee = [[0] * d for _ in range(d)]
    for i in range(d): bee[i][i] = 1 << i
    b = 0
    for k in range(d):
        for i in range(d):
            for j in range(i + 1, d):
                if a[b] == '1': bee[i][j] |= 1 << k; bee[j][i] |= 1 << k
                b += 1
    return d, bee

def mode_f396():
    d, bee = load_f396(); n = 1 << d; T = 3
    def Bf(x, y):
        s = 0
        for i in range(d):
            if x >> i & 1:
                for j in range(d):
                    if y >> j & 1: s ^= bee[i][j]
        return s
    B = [[Bf(x, y) for y in range(n)] for x in range(n)]
    assert all(B[x][x] == x for x in range(n))
    rk = {x: rank([B[x][1 << j] for j in range(d)]) for x in range(n)}
    pts = [x for x in range(n) if rk[x] <= T]; m = len(pts); idx = {x: i for i, x in enumerate(pts)}
    print('R_3 (point:rank):', ' '.join('%d:%d' % (x, rk[x]) for x in pts))
    def row(x, t): return sum(1 << idx[y] for y in pts if B[x][y] == t)
    rows = [row(x, x) for x in pts]
    V = kernel(transpose(rows, m), m); R = kernel(rows, m)
    print('|R_3| =', m, 'corank =', m - rank(rows))
    v, rho = V[0], R[0]
    P = [pts[i] for i in range(m) if v >> i & 1]; S = [pts[i] for i in range(m) if rho >> i & 1]
    print('left-kernel support', P, 'right-kernel support', S)
    s = 0
    for y in S: s ^= y
    print('s = sum of S =', s, '; B(x,s) for x in P:', [B[x][s] for x in P])
    Q = [[sum((y >> i & 1) & (y >> j & 1) for y in S) & 1 for j in range(d)] for i in range(d)]
    def quad(x):  # M_x Q M_x^T != 0, M_x has columns B(x,e_j)
        cols = [B[x][1 << j] for j in range(d)]
        for k1 in range(d):
            for k2 in range(d):
                t = 0
                for i in range(d):
                    for j in range(d):
                        if Q[i][j] and cols[i] >> k1 & 1 and cols[j] >> k2 & 1: t ^= 1
                if t: return True
        return False
    mods = []; bad = 0
    for x in pts:
        push = {}
        for y in S: push[B[x][y]] = push.get(B[x][y], 0) + 1
        odd = any(c & 1 for c in push.values())
        if x in P: print('  pushforward at support fibre', x, sorted(push.items()))
        if odd != quad(x): bad += 1
        im = sorted({B[x][y] for y in range(n)})
        nodd = 0
        for t in im:
            if t == x: continue
            dl = row(x, t) ^ rows[idx[x]]; mods.append((x, t, dl)); nodd += par(dl & rho)
        assert nodd % 2 == 0
    print('fibres where (odd pushforward) != (M_x Q M_x^T != 0):', bad, 'of', m)
    single = sum(1 for (x, t, dl) in mods if rank([r ^ (dl if i == idx[x] else 0) for i, r in enumerate(rows)]) == m)
    print('modifications:', len(mods), '; single repairs:', single)
    cnt = dict(inin=0, inout=0, outout=0); rep = dict(inin=0, inout=0, outout=0); agree = 0; agree_corr = 0; d2rho0 = 0; ck2 = 0
    for (xa, ta, da), (xb, tb, db) in itertools.combinations(mods, 2):
        if xa == xb: continue
        ia, ib = xa in P, xb in P
        key = 'inin' if ia and ib else 'outout' if not ia and not ib else 'inout'
        cnt[key] += 1
        N2 = rows[:]; N2[idx[xa]] ^= da; N2[idx[xb]] ^= db
        ok = rank(N2) == m; rep[key] += ok
        if key == 'inout':
            (x1, d1), (x2, d2) = ((xa, da), (xb, db)) if ia else ((xb, db), (xa, da))
            N1 = rows[:]; N1[idx[x2]] ^= d2
            if par(d2 & rho):
                rho2 = kernel(N1, m); assert len(rho2) == 1
                pred = par(d1 & rho2[0]) == 1; predc = pred
            else:
                d2rho0 += 1; pred = False
                c1 = rank(N1) == m - 1; ck2 += (not c1)
                predc = c1 and par(d1 & rho) == 1
            agree += pred == ok; agree_corr += predc == ok
    print('pairs of modifications at two distinct fibres:', cnt, '; repairing:', rep)
    print('mixed pairs: stated criterion agrees', agree, '; corrected criterion agrees', agree_corr,
          '; with delta2.rho = 0:', d2rho0, 'of which N2 has corank 2:', ck2)

if __name__ == '__main__':
    if sys.argv[1] == 'lemma': mode_lemma(int(sys.argv[2]) if len(sys.argv) > 2 else 1, int(sys.argv[3]) if len(sys.argv) > 3 else 200000)
    else: mode_f396()
