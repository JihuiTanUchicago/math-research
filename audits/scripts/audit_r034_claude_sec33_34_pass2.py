#!/usr/bin/env python3
"""Second AI audit, pass 2 of sections 33, 34 of
proofs/R034_GENERALIZATION_CLAUDE_01.md (R050), run 284, 2026-12-19.

Part 1 (new angle): a proof of both theorems that does not depend on p.
  Work in the exterior algebra over F2 on variables x_L (L a symbolic
  label), y_h, z_h (h in (1/2)Z) and w_c (c in Z), and let Z act by
  tau: y_h -> y_{h+1/2}, z_h -> z_{h+1/2}, w_c -> w_{c+1}, x fixed.
  For odd n the reduction y_h -> y_{2h * 2^{-1} mod n}, w_c -> w_{c mod n}
  is an algebra homomorphism, it sends tau to the code translation
  b -> b + 2^{-1}, and it sends the class of a monomial m (modulo tau) to
  the orbit sum sum_{b in Z/n} g^b(m), which is well defined on classes.
  Hence an identity between tau-classes implies the corresponding identity
  of orbit sums for EVERY odd n for which the x labels involved are
  distinct rows.  The indices 3k = -1 (n = 1 mod 3) and r_* = -2
  (n = 2 mod 3) enter the y, z, w indices only modulo n, so they are
  replaced by the integers -1 and -2.
  Stored indices: y, z doubled (integers), w as is; tau adds 1 to all.

Part 2: direct expansion for every odd n prime to 3, 7 <= n <= N
  (pass 1 went to 100), with an implementation written from the text.
"""
import sys
from math import gcd

# ---------------- formal part ----------------
def X(L): return ('x', L)
def Y(c): return ('y', 2*c)      # y_{b+c}
def Zv(c): return ('z', 2*c)     # z_{b+c}
def W(c): return ('w', c)        # w_{2b+c}

def mono(*vs):
    s = frozenset(vs)
    return None if len(s) != len(vs) else s

def form(*monos):
    out = set()
    for m in monos:
        assert m is not None
        out ^= {m}
    return out

def mul(A, B):
    out = set()
    for a in A:
        for b in B:
            if a & b: continue
            out ^= {a | b}
    return out

def cls(m):
    idx = [v[1] for v in m if v[0] != 'x']
    assert idx, "monomial without y, z, w: orbit sum would be n times it"
    t = min(idx)
    return frozenset(v if v[0] == 'x' else (v[0], v[1]-t) for v in m)

def classes(F):
    out = set()
    for m in F: out ^= {cls(m)}
    return out

def T(c):       # sum_b y_b w_{2b+c}
    return {mono(Y(0), W(c))}
def R01(r): return T(r+1) ^ T(r-1)
def R02(r): return T(r+2) ^ T(r+4)
R12 = {mono(W(0), W(1))}

def triple(r, L, three=True):
    """base product of the triple at r (b formal); L = labels of x_r, x_{r+1}, x_{r+2}"""
    x0, x1, x2 = X(L[0]), X(L[1]), X(L[2])
    A = form(mono(x0, Y(0)), mono(x0, Y(1)), mono(Y(0), Zv(r+1)))
    if three: A ^= {mono(x2, W(r+2))}
    B = form(mono(x0, Y(0)), mono(x0, Y(-1)), mono(x0, W(r+2)), mono(x1, W(r+1)),
             mono(Y(0), Zv(r+2)), mono(Zv(r+1), W(r+2)))
    return A, B

def row(a, L):   # x_a sum_b y_b z_{a+b} w_{a+2b}
    return {mono(X(L), Y(0), Zv(a), W(a))}

def xx(pairs, quad):
    out = set()
    for (a, b) in pairs:
        out ^= mul({mono(X(a), X(b))}, quad)
    return out

def formal():
    ok = True
    # LB34 triple and two-row triple at r = 0 (general r by the symmetry
    # x_a -> x_{a+r}, z_c -> z_{c+r}, w_c -> w_{c+r} of Q)
    A, B = triple(0, (0, 1, 2))
    lhs = classes(mul(A, B)) ^ classes(xx([(0, 1)], R01(0))) ^ classes(xx([(0, 2)], R02(0))) \
        ^ classes(xx([(1, 2)], R12))
    rhs = classes(row(0, 0) | row(1, 1) | row(2, 2))
    print("formal: LB34 triple = rows r, r+1, r+2 :", lhs == rhs); ok &= lhs == rhs
    A, B = triple(0, (0, 1, 2), three=False)
    lhs = classes(mul(A, B)) ^ classes(xx([(0, 1)], R01(0)))
    rhs = classes(row(0, 0) | row(1, 1))
    print("formal: LB34 two-row triple = rows r, r+1 :", lhs == rhs); ok &= lhs == rhs

    # ---- section 33, n = 1 mod 3: labels 0,1,2 and M = 3k = n-1 (index -1)
    A, B = triple(0, (0, 1, 2))
    A2 = A ^ {mono(X(0), Y(0))}; B2 = B ^ {mono(X(0), W(2))}
    d0 = classes(mul(A2, B2)) ^ classes(mul(A, B))
    Am = {mono(X('M'), Y(0))}; Bm = {mono(Zv(-1), W(-1))}
    Am2 = Am ^ {mono(X(0), W(-1))}; Bm2 = Bm ^ {mono(X(1), Y(0))}
    dm = classes(mul(Am2, Bm2)) ^ classes(mul(Am, Bm))
    e1 = d0 == classes(xx([(0, 1)], {mono(Y(0), W(1))}))
    e2 = dm == classes(xx([(0, 1)], {mono(Y(0), W(-1))}))
    e3 = (d0 ^ dm) == classes(xx([(0, 1)], R01(0)))
    print("formal, n = 1 mod 3: change of triple 0 is x0 x1 T_1 :", e1)
    print("formal, n = 1 mod 3: change of the monomial row is x0 x1 T_{-1} :", e2)
    print("formal, n = 1 mod 3: total change = x0 x1 R01(0) :", e3)
    ok &= e1 and e2 and e3
    # the monomial row itself: x_M y_b z_{M+b} w_{M+2b}
    e = classes(mul(Am, Bm)) == classes(row(-1, 'M')); print("formal: monomial row :", e); ok &= e

    # ---- section 34, n = 2 mod 3: labels 0..5, P2 = n-2 (index -2), P1 = n-1
    A, B = triple(0, (0, 1, 2))
    A2 = A ^ form(mono(X(0), Y(0)), mono(X(0), Y(1)))
    B2 = B ^ form(mono(X(0), Y(-1)), mono(X(0), W(2)))
    d0 = classes(mul(A2, B2)) ^ classes(mul(A, B))
    s0 = classes(xx([(0, 1)], R01(0))) ^ classes(xx([(0, 2)], T(4))) ^ classes(row(0, 0))
    print("formal, n = 2 mod 3: change of triple 0 = x0x1 R01(0) + x0x2 T_4 + x0 row_0 :", d0 == s0)
    A, B = triple(3, (3, 4, 5))
    A2 = A ^ {mono(X(3), Y(0))}; B2 = B ^ {mono(X(3), W(5))}
    d3 = classes(mul(A2, B2)) ^ classes(mul(A, B))
    s3 = classes(xx([(3, 4)], T(4)))
    print("formal, n = 2 mod 3: change of triple 3 = x3 x4 T_4 :", d3 == s3)
    A, B = triple(-2, ('P2', 'P1', None), three=False)
    A2 = A ^ {mono(X(0), W(0))}; B2 = B ^ {mono(X('P2'), Y(0))}
    ds = classes(mul(A2, B2)) ^ classes(mul(A, B))
    ss = classes(xx([(0, 'P2')], T(2))) ^ classes(xx([(0, 'P1')], R12)) ^ classes(row(0, 0))
    print("formal, n = 2 mod 3: change of the two-row triple = x0 x_{n-2} T_2 + x0 x_{n-1} R12 + x0 row_0 :", ds == ss)
    delta = d0 ^ d3 ^ ds
    old = classes(xx([(0, 1)], R01(0))) ^ classes(xx([(0, 2), (3, 4)], R02(0)))
    new = classes(xx([(0, 2), (3, 4), (0, 'P2')], T(2))) ^ classes(xx([(0, 'P1')], R12))
    e = delta == (old ^ new)
    print("formal, n = 2 mod 3: Delta = (LB34 corrections) + (displayed corrections) :", e)
    ok &= (d0 == s0) and (d3 == s3) and (ds == ss) and e
    return ok

# ---------------- numeric part ----------------
def numeric(n):
    k, rem = divmod(n, 3)
    def x(a): return 1 << (a % n)
    def y(a): return 1 << (n + a % n)
    def z(a): return 1 << (2*n + a % n)
    def w(a): return 1 << (3*n + a % n)
    def q(*vs):
        s = set()
        for u, v in vs:
            assert u != v
            s ^= {u | v}
        return s
    def mulb(A, B):
        out = set()
        for a in A:
            for b in B:
                if a & b: continue
                m = a | b
                if m in out: out.remove(m)
                else: out.add(m)
        return out
    Tn = lambda c: {y(b) | w(2*b+c) for b in range(n)}
    R12n = {w(t) | w(t+1) for t in range(n)}
    prods = []
    for j in range(k + (1 if rem == 2 else 0)):
        r = 3*j; three = j < k
        for b in range(n):
            A = q((x(r), y(b)), (x(r), y(b+1)), (y(b), z(r+1+b)))
            if three: A ^= q((x(r+2), w(r+2*b+2)))
            B = q((x(r), y(b)), (x(r), y(b-1)), (x(r), w(r+2*b+2)), (x(r+1), w(r+2*b+1)),
                  (y(b), z(r+2+b)), (z(r+1+b), w(r+2*b+2)))
            if rem == 1 and r == 0:
                A ^= q((x(0), y(b))); B ^= q((x(0), w(2*b+2)))
            if rem == 2 and r == 0:
                A ^= q((x(0), y(b)), (x(0), y(b+1))); B ^= q((x(0), y(b-1)), (x(0), w(2*b+2)))
            if rem == 2 and r == 3:
                A ^= q((x(3), y(b))); B ^= q((x(3), w(2*b+5)))
            if rem == 2 and r == 3*k:
                A ^= q((x(0), w(r+2*b+2))); B ^= q((x(r), y(b)))
            prods.append((A, B))
    if rem == 1:
        for b in range(n):
            prods.append((q((x(3*k), y(b)), (x(0), w(3*k+2*b))),
                          q((z(3*k+b), w(3*k+2*b)), (x(1), y(b)))))
    cor = []
    if rem == 1:
        # LB34 chain without its end (x0 x1) R01(0): quadrics R02(3j) = T_{3j+2} + T_{3j+4}
        for j in range(k):
            xs = q((x(3*j), x(3*j+2)))
            if j + 1 < k: xs ^= q((x(3*j+3), x(3*j+4)))
            cor.append((xs, Tn(3*j+2) ^ Tn(3*j+4)))
        cor.append((set().union(*[q((x(3*j+1), x(3*j+2))) for j in range(k)]), R12n))
    else:
        cor.append((q((x(0), x(2)), (x(3), x(4)), (x(0), x(n-2))), Tn(2)))
        for j in range(1, k):
            cor.append((q((x(3*j), x(3*j+2)), (x(3*j+3), x(3*j+4))), Tn(3*j+2) ^ Tn(3*j+4)))
        xs = q((x(0), x(n-1)))
        for j in range(k): xs ^= q((x(3*j+1), x(3*j+2)))
        cor.append((xs, R12n))
    tot = set()
    for A, B in prods + cor:
        tot ^= mulb(A, B)
    target = {x(a) | y(b) | z(a+b) | w(a+2*b) for a in range(n) for b in range(n)}
    return tot == target, len(prods) + len(cor), (k+1)*n + k + 1

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 160
    ok = formal()
    print("formal part all true:", ok)
    good = {1: [], 2: []}; bad = []
    for n in range(7, N+1, 2):
        if gcd(n, 6) != 1: continue
        e, cnt, claim = numeric(n)
        if e and cnt == claim: good[n % 3].append(n)
        else: bad.append((n, e, cnt, claim))
    for rm in (1, 2):
        print("n = %d mod 3, expansion equals Q_n with (k+1)n + k + 1 products:" % rm, good[rm])
    print("failures:", bad)
    for n in (5,):
        try: print("n = 5 (outside the hypothesis p >= 7 / p >= 11):", numeric(5))
        except Exception as ex: print("n = 5: construction not defined (", type(ex).__name__, ")")
