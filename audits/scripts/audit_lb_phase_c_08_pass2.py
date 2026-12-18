"""Second AI audit, item 24c-8, pass 2 (run 279).  LB28, Step 3, decided a second time WITHOUT quotients.

Input: the "REC" lines of audit_lb_phase_c_08_pass2.c (x y z u v e0..e6 g pattern), where x, y, z are the
ordered pairs a_i | b_i << 9 of the map c -> (a(c), b(c)), M = <u, v>, G0 = u s + v t with s, t the XOR of
the e_i selected by the low / high seven bits of g, and pattern bit k = verdict of the C program on slice k
(slice order 100, 010, 001, 111, 110, 101, 011).

Test used here: T(c) in W F0 + W G0 + L(c) Lambda^2 W inside Lambda^3 W (84 coordinates), which is the same
as membership of the image of T(c) in W' F0' + W' G0' in Lambda^3(W / L(c)) because the kernel of
Lambda^3 W -> Lambda^3(W/L) is L Lambda^2 W.  No coordinates on the quotient, no pivot bookkeeping shared
with the C program.      python3 audit_lb_phase_c_08_pass2.py out.txt
"""
import sys
from itertools import combinations
CV = [1, 2, 4, 7, 3, 5, 6]
Tm = [[(1 << b) | (1 << (3 + (a + b) % 3)) | (1 << (6 + (a + 2 * b) % 3)) for b in range(3)] for a in range(3)]
cub = {sum(1 << i for i in c): k for k, c in enumerate(combinations(range(9), 3))}
quads = [sum(1 << i for i in c) for c in combinations(range(9), 2)]
def lin(v): return {1 << i for i in range(9) if v >> i & 1}
def mul(A, B):
    r = set()
    for a in A:
        for b in B:
            if not a & b: r ^= {a | b}
    return r
def vec(A):
    r = 0
    for m in A: r |= 1 << cub[m]
    return r
def add(basis, v):               # basis: dict pivot -> fully usable row (reduce by highest bit)
    while v:
        h = v.bit_length() - 1
        if h not in basis: basis[h] = v; return True
        v ^= basis[h]
    return False
def member(basis, v):
    while v:
        h = v.bit_length() - 1
        if h not in basis: return False
        v ^= basis[h]
    return True
cache = {}
def base(x, y, z, u, v, s):
    key = (x, y, z, u, v, s)
    if key not in cache:
        pr = 0
        for a, m in enumerate((x, y, z)):
            if CV[s] >> a & 1: pr ^= m
        a_, b_ = pr & 511, pr >> 9
        B = {}
        for l in (a_, b_):
            for q in quads: add(B, vec(mul(lin(l), {q})))
        F = mul(lin(u), lin(v))
        for i in range(9): add(B, vec(mul({1 << i}, F)))
        T = set()
        for a in range(3):
            if CV[s] >> a & 1: T ^= set(Tm[a])
        cache[key] = (B, vec(T), len(B))
    return cache[key]
n = agree = 0; pats = {}; dims = {}
for line in open(sys.argv[1]):
    if not line.startswith('REC'): continue
    f = list(map(int, line.split()[1:])); x, y, z, u, v = f[:5]; e = f[5:12]; g, pat = f[12], f[13]
    sp = tp = 0
    for i in range(7):
        if g >> i & 1: sp ^= e[i]
        if g >> (7 + i) & 1: tp ^= e[i]
    G = mul(lin(u), lin(sp)) ^ mul(lin(v), lin(tp))
    mine = 0
    for s in range(7):
        B0, T, d0 = base(x, y, z, u, v, s); B = dict(B0)
        for i in range(9): add(B, vec(mul({1 << i}, G)))
        dims[len(B) - d0] = dims.get(len(B) - d0, 0) + 1
        if member(B, T): mine |= 1 << s
    n += 1; agree += (mine == pat); pats[mine] = pats.get(mine, 0) + 1
print("records", n, "agree with the C verdict on all seven slices:", agree)
print("patterns (bit k = slice k passes):", {format(p, '07b')[::-1]: c for p, c in sorted(pats.items())})
print("dimension added by W G0 modulo W F0 + L Lambda^2 W:", dict(sorted(dims.items())))
