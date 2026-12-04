#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 33, 34
(R050: LB34 minus one for every prime p >= 5).  Builds the decomposition with
exactly the displayed factors and corrections (no rank factorization, no
solver) on the auditor's own LB34 (audit_r034_claude_sec28_32.py) and expands.
usage: python3 audit_r034_claude_sec33_34.py [nmax]     (default 100)
Also tests odd composite n (the proofs never use primality), the stated
intermediate changes Delta, and two witness files."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r034_claude_sec28_32 as M

def r050(n):
    C = M.Ctx(n); p = n; k, e = divmod(p, 3)
    prods, corr, xf = M.lb34(C)
    x = lambda i: C.v('x', i); y = lambda i: C.v('y', i); w = lambda i: C.v('w', i)
    T = lambda c: {y(b) | w(2 * b + c) for b in range(p)}
    R12 = set()
    for t in range(p): R12 ^= {w(t) | w(t + 1)}
    old = M.expand(prods)
    new = [(set(A), set(B)) for A, B in prods]
    if e == 1:
        for b in range(p):
            new[b][0].symmetric_difference_update({x(0) | y(b)})
            new[b][1].symmetric_difference_update({x(0) | w(2 * b + 2)})
            A, B = new[k * p + b]
            assert A == {x(3 * k) | y(b)}
            A ^= {x(0) | w(3 * k + 2 * b)}; B ^= {x(1) | y(b)}
        # LB34's corrections without (x0 x1) R01(0)
        cs = [(xq, E) for (key, xq), (_, E) in zip(sorted(xf.items()), corr) if key != ('D', 0)]
        delta = M.mul({x(0) | x(1)}, T(1) ^ T(-1))
    else:
        rs = 3 * k
        for b in range(p):
            new[b][0].symmetric_difference_update({x(0) | y(b), x(0) | y(b + 1)})
            new[b][1].symmetric_difference_update({x(0) | y(b - 1), x(0) | w(2 * b + 2)})
            new[p + b][0].symmetric_difference_update({x(3) | y(b)})
            new[p + b][1].symmetric_difference_update({x(3) | w(2 * b + 5)})
            new[k * p + b][0].symmetric_difference_update({x(0) | w(rs + 2 * b + 2)})
            new[k * p + b][1].symmetric_difference_update({x(rs) | y(b)})
        cs = [({x(0) | x(2), x(3) | x(4), x(0) | x(p - 2)}, T(2))]
        for j in range(1, k):
            cs.append(({x(3 * j) | x(3 * j + 2), x(3 * j + 3) | x(3 * j + 4)}, T(3 * j + 2) ^ T(3 * j + 4)))
        cs.append(({x(3 * j + 1) | x(3 * j + 2) for j in range(k)} | {x(0) | x(p - 1)}, R12))
        delta = (M.mul({x(0) | x(1)}, T(1) ^ T(-1)) ^ M.mul({x(0) | x(2), x(3) | x(4)}, T(4))
                 ^ M.mul({x(0) | x(p - 2)}, T(2)) ^ M.mul({x(0) | x(p - 1)}, R12))
    quad = all(bin(m).count('1') == 2 for A, B in new + cs for m in A | B)
    okdelta = (M.expand(new) ^ old) == delta
    ok = M.expand(new + cs) == C.Q()
    return len(new), len(cs), ok, okdelta, quad

if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    isp = lambda q: q > 1 and all(q % d for d in range(2, int(q ** .5) + 1))
    bad = []; good = {1: [], 2: []}
    for n in range(7, nmax + 1, 2):
        if n % 3 == 0 or (n % 3 == 2 and n < 11): continue
        a, c, ok, okd, quad = r050(n); k = n // 3
        fine = ok and okd and quad and a == (k + 1) * n and c == k + 1
        (good[n % 3] if fine else bad).append(n)
    for e in (1, 2):
        print('n = %d mod 3: decomposition equals Q_n with (k+1)n + k+1 products, change of the orbit products equals the stated Delta:' % e)
        print('   primes:', [n for n in good[e] if isp(n)]); print('   odd composites:', [n for n in good[e] if not isp(n)])
    print('failures:', bad)
    print('totals:', {n: (n // 3 + 1) * (n + 1) for n in (7, 13, 19, 31, 37, 43, 61, 67)})
    for fn, tot in (('witness_r393_lam3_p19_151.json', 151), ('witness_r382_lam2_p5_s01_12.json', 12)):
        d = json.load(open(os.path.join(M.WDIR, fn))); C = M.Ctx(d['p'], d['lambda'])
        F = [({C.parse(t) for t in A}, {C.parse(t) for t in B}) for A, B in d['products']]
        print(fn, '| p', d['p'], 'lambda', d['lambda'], '| products', len(F), '(claimed %d)' % tot, '| expansion equals Q_p:', M.expand(F) == C.Q(),
              '| all factors quadratic:', all(bin(m).count('1') == 2 for A, B in F for m in A | B))
