#!/usr/bin/env python3
"""Second AI audit, item 25a, pass 2 (proofs/R034_GENERALIZATION_01.md, LB34).
New implementation (variables = bit positions, monomial = int mask, form =
dict-free Python set of masks), independent of audit_r034_gen_01.py and of
construct.py.  New angles:
 1. identity (1) and the two-row variant for EVERY odd modulus n <= 33
    (composite included: remark 2 of pass 1) and all r, s != 0;
 2. where the identity fails for even n (boundary of the hypothesis);
 3. the full decomposition and the count (k+1) n + k + 2 for every odd
    n = 3k + e, e in {1, 2}, 5 <= n <= 61, and n = 101;
 4. the 'lift half-rank' of the text (pass 1 did not reproduce it): rank of
    sum_i (A_i ^ B_i) as an alternating form on quadrics, divided by 2;
    it equals the number of products iff all 2t factors are independent."""
import sys
def setup(n):
    g = {'x': 0, 'y': n, 'z': 2*n, 'w': 3*n}
    return lambda c, i: 1 << (g[c] + i % n)
def mul(A, B):
    R = set()
    for a in A:
        for b in B:
            if not a & b:
                m = a | b
                if m in R: R.remove(m)
                else: R.add(m)
    return R
def form(*pairs):
    R = set()
    for a, b in pairs: R ^= {a | b}
    return R
def gadget(n, r, s, b, three=True):
    v = setup(n)
    A = form((v('x', r), v('y', b)), (v('x', r), v('y', b+s)), (v('y', b), v('z', r+s+b)))
    if three: A ^= form((v('x', r+2*s), v('w', r+2*b+2*s)))
    B = form((v('x', r), v('y', b)), (v('x', r), v('y', b-s)), (v('x', r), v('w', r+2*b+2*s)),
             (v('x', r+s), v('w', r+2*b+s)), (v('y', b), v('z', r+2*s+b)), (v('z', r+s+b), v('w', r+2*b+2*s)))
    return A, B
def Dh(n, h, s):
    v = setup(n); R = set()
    for b in range(n): R ^= {v('y', b) | v('w', 2*b+h+s)}; R ^= {v('y', b) | v('w', 2*b+h-s)}
    return R
def Js(n, s):
    v = setup(n); R = set()
    for d in range(n): R ^= {v('w', d) | v('w', d+s)}
    return R
def rows(n, rs):
    v = setup(n); R = set()
    for a in rs:
        for b in range(n): R ^= {v('x', a) | v('y', b) | v('z', a+b) | v('w', a+2*b)}
    return R
def id1(n, r, s):
    v = setup(n); R = set()
    for b in range(n):
        A, B = gadget(n, r, s, b); R ^= mul(A, B)
    R ^= mul({v('x', r) | v('x', r+s)}, Dh(n, r, s)) ^ mul({v('x', r) | v('x', r+2*s)}, Dh(n, r+3*s, s)) ^ mul({v('x', r+s) | v('x', r+2*s)}, Js(n, s))
    return R == rows(n, [r, r+s, r+2*s])
def id2(n, r, s):
    v = setup(n); R = set()
    for b in range(n):
        A, B = gadget(n, r, s, b, three=False); R ^= mul(A, B)
    R ^= mul({v('x', r) | v('x', r+s)}, Dh(n, r, s))
    return R == rows(n, [r, r+s])
def decomposition(n):
    v = setup(n); k, e = divmod(n, 3); F = []; cor = {}
    def add(key, i, j): cor.setdefault(key, set()).symmetric_difference_update({v('x', i) | v('x', j)})
    for j in range(k):
        r = 3*j
        F += [gadget(n, r, 1, b) for b in range(n)]
        add(3*j, r, r+1); add(3*j+3, r, r+2); add('J', r+1, r+2)
    if e == 2:
        F += [gadget(n, 3*k, 1, b, three=False) for b in range(n)]; add(3*k, 3*k, 3*k+1)
    if e == 1:
        F += [({v('x', 3*k) | v('y', b)}, {v('z', 3*k+b) | v('w', 3*k+2*b)}) for b in range(n)]
    main = len(F)
    for key, xq in cor.items(): F.append((xq, Js(n, 1) if key == 'J' else Dh(n, key, 1)))
    return F, main
def halfrank(F):
    """rank/2 of the alternating form sum A_i ^ B_i on the space of quadrics"""
    E = sorted(set().union(*(a | b for a, b in F))); idx = {m: i for i, m in enumerate(E)}
    M = [0]*len(E)
    for A, B in F:
        a = sum(1 << idx[m] for m in A); b = sum(1 << idx[m] for m in B)
        for m in A: M[idx[m]] ^= b
        for m in B: M[idx[m]] ^= a
    piv = {}; rk = 0
    for row in M:
        while row:
            h = row.bit_length() - 1
            if h in piv: row ^= piv[h]
            else: piv[h] = row; rk += 1; break
    return rk // 2
def indep(F):
    piv = {}; E = {}
    for A, B in F:
        for q in (A, B):
            row = 0
            for m in q: row ^= 1 << E.setdefault(m, len(E))
            while row:
                h = row.bit_length() - 1
                if h in piv: row ^= piv[h]
                else: piv[h] = row; break
            if not row: return False
    return True

bad = []
for n in range(3, 34, 2):
    ok1 = all(id1(n, r, s) for r in range(n) for s in range(1, n))
    ok2 = all(id2(n, r, s) for r in range(n) for s in range(1, n))
    print('n = %2d odd: identity (1) for all r, s != 0: %s   two-row variant: %s' % (n, ok1, ok2))
    if not (ok1 and ok2): bad.append(n)
for n in (4, 6, 8, 10):
    f1 = sum(1 for r in range(n) for s in range(1, n) if (2*s) % n and not id1(n, r, s))
    t = sum(1 for r in range(n) for s in range(1, n) if (2*s) % n)
    f2 = sum(1 for r in range(n) for s in range(1, n) if not id2(n, r, s))
    print('n = %2d even: identity (1) fails for %d of %d (r, s) with 2s != 0; two-row variant fails for %d of %d' % (n, f1, t, f2, n*(n-1)))
for n in list(range(5, 62, 2)) + [101]:
    if n % 3 == 0: continue
    F, main = decomposition(n); k = n // 3
    S = set()
    for A, B in F: S ^= mul(A, B)
    okS = S == rows(n, range(n)); cnt = len(F) == (k+1)*n + k + 2
    hr = halfrank(F) if n <= 31 else None
    print('n = %3d: main %4d corrections %2d total %4d formula %s multiplies back %s LB12 bound %d  factors independent %s  lift half-rank %s' % (n, main, len(F)-main, len(F), cnt, okS, (n*n+1)//2, indep(F), hr))
    if not (okS and cnt): bad.append(n)
print('FAILURES:', bad)
