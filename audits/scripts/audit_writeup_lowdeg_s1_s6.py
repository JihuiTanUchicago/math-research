#!/usr/bin/env python3
"""Second AI audit, run 125: WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 1 to 6.
Usage: python3 audit_writeup_lowdeg_s1_s6.py     (standard library only, about 20 s)
A1 constants of Section 1 and thresholds of 4.7; threshold of 3.5 (displayed formula against the run 116 condition)
A2 GOOD-EDGE: all graphs on <= 6 vertices
A3 MIXED-PIVOT: exact stochastic dominance, all graphs on <= 5 vertices, several q
A4 Q-BIAS: exact p-biased bias of random quadratics
A5 VDC2 (no hypothesis on pi_i needed) and CUBIC-BIAS, exact
A6 DECOMP identity; MULTI-STAR on triangle parity n = 6 (sigma_h >= count for all h; bias^2 bound exact)
"""
import math, random, itertools
rnd = random.Random(125)
def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk
p = math.exp(-2); s = 2*p*(1-p); ps = p*p/(p*p+(1-p)**2); pi0 = 2*ps*(1-ps); c3 = 1-s+s*math.sqrt(1-pi0)
lam = -math.log(1-2*p*p)

def A1():
    print('A1 s = %.6f, p_* = %.7f, pi_0 = %.7f, c_3 = %.6f, 1-2p^2 = %.6f, lambda = %.5f' % (s, ps, pi0, c3, 1-2*p*p, lam))
    def bound(n1):
        a = n1//2; m = a//2
        return math.sqrt((1-s)**m + c3**(n1-a))
    for target in (0.1, 0.01):
        n1 = 4
        while bound(n1) > target or bound(n1+1) > target: n1 += 1
        print('   4.7: bound <= %g from n - k = %d on (value %.5f; at %d: %.5f); rate -ln(c_3)/4 = %.6f'
              % (target, n1, bound(n1), n1-1, bound(n1-1), -math.log(c3)/4))
    d, eps = 0.3, 0.1
    disp = (math.log(4/eps)/0.0373 + 3)/(2-4*d)
    r0 = math.ceil(math.log(2/eps)/lam)
    rep = (r0 - 2 + math.log2(1/eps))/(2-4*d)
    print('   3.5: displayed formula at delta = 0.3, eps = 0.1: exponent %.1f (text: about 126); '
          'run 116 condition 2^(r0-2) k^4/n^2 <= eps with r0 = %d: exponent %.1f' % (disp, r0, rep))
    for eps in (1e-6, 1e-9):
        disp = (math.log(4/eps)/0.0373 + 3)/(2-4*d)
        need = (math.log(2/eps)/lam + math.log2(1/eps))/(2-4*d)
        print('        eps = %g: displayed %.1f, needed %.1f' % (eps, disp, need))

def graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for bits in range(1 << len(pairs)):
        A = [0]*n
        for j, (u, v) in enumerate(pairs):
            if (bits >> j) & 1: A[u] |= 1 << v; A[v] |= 1 << u
        yield A
def sub(A, S):
    mask = sum(1 << v for v in S); return [A[v] & mask for v in S]

def A2():
    tot = 0
    for n in range(2, 7):
        for A in graphs(n):
            r = rank(A)
            if r < 2: continue
            ok = False
            for u in range(n):
                for v in range(u+1, n):
                    if (A[u] >> v) & 1 and rank(sub(A, [w for w in range(n) if w not in (u, v)])) >= r - 2:
                        ok = True; break
                if ok: break
            assert ok; tot += 1
    print('A2 GOOD-EDGE: holds for all %d labelled graphs of rank >= 2 on 2..6 vertices' % tot)

def A3():
    tot = 0; worst = 1
    for n in range(2, 6):
        for A in graphs(n):
            r = rank(A)//2
            if r == 0: continue
            cnt = {}
            for S in range(1 << n):
                Sl = [v for v in range(n) if (S >> v) & 1]
                key = (len(Sl), rank(sub(A, Sl))//2); cnt[key] = cnt.get(key, 0) + 1
            for q in (0.1, 0.2707, 0.5, 0.8, 0.95):
                for j in range(1, r+1):
                    lhs = sum(c*q**sz*(1-q)**(n-sz) for (sz, x), c in cnt.items() if x >= j)
                    rhs = sum(math.comb(r, i)*(q*q)**i*(1-q*q)**(r-i) for i in range(j, r+1))
                    assert lhs >= rhs - 1e-12; worst = min(worst, lhs - rhs)
            tot += 1
    print('A3 MIXED-PIVOT: rank(A_S)/2 >=_st Bin(r, q^2) for all %d graphs on 2..5 vertices, q in {0.1, 0.2707, 0.5, 0.8, 0.95} (min slack %.1e)' % (tot, worst))

def bias_poly(monos, N, probs):
    """exact E(-1)^P, P = set of monomial bitmasks, coordinate i is 1 with probability probs[i]"""
    tot = 0.0
    for x in range(1 << N):
        w = 1.0
        for i in range(N): w *= probs[i] if (x >> i) & 1 else 1 - probs[i]
        v = 0
        for mo in monos:
            if x & mo == mo: v ^= 1
        tot += -w if v else w
    return tot

def A4():
    worst = 0
    for _ in range(60):
        N = rnd.choice([6, 7, 8]); pp = rnd.choice([p, 0.3, 0.5])
        monos = [(1 << i) | (1 << j) for i in range(N) for j in range(i+1, N) if rnd.random() < 0.35]
        monos += [1 << i for i in range(N) if rnd.random() < 0.5]
        A = [0]*N
        for mo in monos:
            if bin(mo).count('1') == 2:
                i, j = [t for t in range(N) if (mo >> t) & 1]; A[i] |= 1 << j; A[j] |= 1 << i
        b = abs(bias_poly(monos, N, [pp]*N)); bd = (1-2*pp*pp)**(rank(A)/2)
        assert b <= bd + 1e-12; worst = max(worst, b/bd)
    print('A4 Q-BIAS: |bias_p| <= (1 - 2p^2)^(rank/2) on 60 random quadratics with linear parts (max ratio %.3f)' % worst)

def A5():
    # VDC2 with arbitrary pi_i (including pi_i = p_* outside [pi_0, 1 - pi_0])
    worst = 0
    for _ in range(40):
        N = 7; Rset = [i for i in range(N) if rnd.random() < 0.4]
        probs = [0.5 if i in Rset else rnd.choice([ps, 0.01, 0.3, 0.9]) for i in range(N)]
        monos = [(1 << i) | (1 << j) for i in range(N) for j in range(i+1, N) if rnd.random() < 0.4]
        monos += [1 << i for i in range(N) if rnd.random() < 0.5]
        M = [0]*N
        for mo in monos:
            if bin(mo).count('1') == 2:
                i, j = [t for t in range(N) if (mo >> t) & 1]; M[i] |= 1 << j; M[j] |= 1 << i
        lhs = bias_poly(monos, N, probs)**2
        rhs = 0.0
        for h in range(1 << N):
            w = 1.0
            for i in range(N):
                r = 2*probs[i]*(1-probs[i]); w *= r if (h >> i) & 1 else 1 - r
            if all(bin(M[i] & h).count('1') % 2 == 0 for i in Rset): rhs += w
        assert lhs <= rhs + 1e-12; worst = max(worst, lhs/rhs)
    print('A5a VDC2: |E_nu(-1)^Q|^2 <= P_h((M h)_R = 0) on 40 instances with arbitrary pi_i off R, including p_* (max ratio %.3f)' % worst)
    worst = 0
    for _ in range(25):
        N = 8; pp = rnd.choice([p, 0.3])
        s_ = 2*pp*(1-pp); pst = pp*pp/(pp*pp+(1-pp)**2); pi = 2*pst*(1-pst)
        cub = [m for m in ((1 << i) | (1 << j) | (1 << k) for i, j, k in itertools.combinations(range(N), 3)) if rnd.random() < 0.3]
        low = [(1 << i) | (1 << j) for i in range(N) for j in range(i+1, N) if rnd.random() < 0.3]
        lhs = bias_poly(cub + low, N, [pp]*N)**2; rhs = 0.0
        for h in range(1 << N):
            w = s_**bin(h).count('1')*(1-s_)**(N-bin(h).count('1'))
            M = [0]*N
            for mo in cub:
                if bin(mo & h).count('1') % 2 == 0 and False: pass
                idx = [t for t in range(N) if (mo >> t) & 1]
                for i in idx:
                    if (h >> i) & 1:
                        a, b = [t for t in idx if t != i]; M[a] ^= 1 << b; M[b] ^= 1 << a
            sig = rank([M[i] for i in range(N) if (h >> i) & 1])
            rhs += w*(1-pi)**(sig/2)
        assert lhs <= rhs + 1e-12; worst = max(worst, lhs/rhs)
    print('A5b CUBIC-BIAS: bias^2 <= E_h (1 - pi_0)^(sigma_h/2) on 25 random cubics, N = 8, p = e^-2 and 0.3 (max ratio %.3f)' % worst)

def A6():
    for L in (0, 1):
        for Q in (0, 1):
            assert (-1)**(L*Q) == (1 + (-1)**L + (-1)**Q - (-1)**(L+Q))/2
    n = 6; E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}; N = len(E)
    tri = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
    # A = {0,1,2}, B = {3,4,5}; centre x y = (0,1); stars {0z, 1z}, z in B  (m = 1, t = 3)
    centre = idx[(0, 1)]; star = [(idx[(0, z)], idx[(1, z)]) for z in (3, 4, 5)]
    fails = 0; rhs = 0.0
    for h in range(1 << N):
        M = [0]*N
        for t3 in tri:
            for i in t3:
                if (h >> i) & 1:
                    a, b = [t for t in t3 if t != i]; M[a] ^= 1 << b; M[b] ^= 1 << a
        sig = rank([M[i] for i in range(N) if (h >> i) & 1])
        if (h >> centre) & 1 and sig < sum((h >> a) & 1 for a, b in star): fails += 1
        rhs += s**bin(h).count('1')*(1-s)**(N-bin(h).count('1'))*(1-pi0)**(sig/2)
    monos = [(1 << a) | (1 << b) | (1 << c) for a, b, c in tri]
    b2 = bias_poly(monos, N, [p]*N)**2
    print('A6 DECOMP identity OK; triangle parity n = 6: sigma_h >= #{h(a_l) = 1} whenever h(centre) = 1 (failures: %d of 2^15); '
          'bias^2 = %.5f <= E_h (1-pi_0)^(sigma_h/2) = %.5f <= (1-s)^1 + c_3^3 = %.5f' % (fails, b2, rhs, (1-s) + c3**3))
    assert fails == 0 and b2 <= rhs <= (1-s) + c3**3

if __name__ == '__main__':
    A1(); A2(); A3(); A4(); A5(); A6()
