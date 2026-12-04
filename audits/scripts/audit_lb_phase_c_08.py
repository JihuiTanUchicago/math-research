"""Second AI audit, item 24c-8 (LB28, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md).
(1) Even-weight slices: no quotient of W by 0 or by a line passes
    gamma_2 = 0 and support <= 6.
(2) Positive controls for the necessary conditions of Steps 1 and 2 as
    implemented in audit_lb_phase_c_08.c (invariant form): planted
    T = l*u*v + m*(u*s + v*t) in 7 variables must pass.
Elements: frozensets of bitmask monomials (squarefree commutative algebra)."""
import random, itertools
def mul(A, B):
    r = set()
    for a in A:
        for b in B:
            if a & b == 0: r ^= {a | b}
    return frozenset(r)
def add(A, B): return frozenset(set(A) ^ set(B))
def lin(v): return frozenset(1 << i for i in range(v.bit_length()) if v >> i & 1)
def gamma2(T):
    T = sorted(T); r = set()
    for i in range(len(T)):
        for j in range(i + 1, len(T)):
            if T[i] & T[j] == 0: r ^= {T[i] | T[j]}
    return r
def rank(rows):
    rows = list(rows); rk = 0
    for i in range(len(rows)):
        if rows[i]:
            rk += 1; low = rows[i] & -rows[i]
            for j in range(i + 1, len(rows)):
                if rows[j] & low: rows[j] ^= rows[i]
    return rk
def enc(T, n): return sum(1 << m for m in T)
def supdim(T, n):
    return rank([sum(1 << (m ^ (1 << i)) for m in T if m >> i & 1) for i in range(n)])
Tm = [[(1 << b) | (1 << (3 + (a + b) % 3)) | (1 << (6 + (a + 2 * b) % 3)) for b in range(3)] for a in range(3)]
def Tc(c): 
    r = set()
    for a in range(3):
        if c >> a & 1: r ^= set(Tm[a])
    return frozenset(r)
def substitute(T, img):
    r = frozenset()
    for m in T:
        e = frozenset([0])
        for k in range(9):
            if m >> k & 1: e = mul(e, img[k])
        r = add(r, e)
    return r
# (1)
for c in (3, 5, 6):
    passing = 0
    T = Tc(c)
    if not gamma2(T) and supdim(T, 9) <= 6: passing += 1
    for a in range(1, 512):
        top = a.bit_length() - 1
        img = [lin(1 << k) for k in range(9)]
        img[top] = lin(a ^ (1 << top))          # quotient by the line <a>
        Tb = substitute(T, img)
        if not gamma2(Tb) and supdim(Tb, 9) <= 6: passing += 1
    print("even slice c=%d%d%d: quotients by 0 or a line passing both tests: %d of 512; gamma2(T(c)) has %d terms"
          % (c & 1, c >> 1 & 1, c >> 2 & 1, passing, len(gamma2(T))))
# (2)
random.seed(8)
n = 7; ok1 = ok2 = tot = 0; dims = {0: 0, 1: 0, 2: 0}
one = frozenset([0])
for trial in range(4000):
    u, v = random.randrange(128), random.randrange(128)
    if trial % 4 == 1: v = u
    if trial % 4 == 2: u = 0
    s, t, l, m = (random.randrange(128) for _ in range(4))
    F = mul(lin(u), lin(v)); G = add(mul(lin(u), lin(s)), mul(lin(v), lin(t)))
    T = add(mul(lin(l), F), mul(lin(m), G))
    if not T: continue
    tot += 1
    if not gamma2(T) and supdim(T, n) <= 6: ok1 += 1
    d = rank([u, v]); dims[d] += 1
    if d == 2:
        if not mul(mul(lin(u), lin(v)), T):
            rows = [enc(mul(lin(1 << j), mul(lin(u), T)), n) | (enc(mul(lin(1 << j), mul(lin(v), T)), n) << 128) for j in range(n)]
            if rank(rows) <= 4: ok2 += 1
    elif d == 1:
        w = u or v
        if not mul(lin(w), T) and supdim(T, n) == 3: ok2 += 1
print("positive controls: %d nonzero planted cubics (dim M' = 2: %d, 1: %d, 0: %d); pass Step 1 test: %d; pass Step 2 test: %d"
      % (tot, dims[2], dims[1], dims[0], ok1, ok2))
