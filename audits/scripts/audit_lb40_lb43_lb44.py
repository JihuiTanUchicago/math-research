#!/usr/bin/env python3
"""Audit run 46: tests for LB40 (linear-cover equality lemma), LB43, LB44.
Standard library only.  Usage:
  python3 audit_lb40_lb43_lb44.py lemma      # equality lemma, exhaustive p = 2, 3
  python3 audit_lb40_lb43_lb44.py grid       # LB44 (hence LB43) exhaustive on the 3 x 3 grid
  python3 audit_lb40_lb43_lb44.py sample     # random samples on code rows, p = 5, 7
Conventions: F2, exterior algebra = squarefree commutative algebra.
The linear system tested for LB43/LB44 is exactly what the proofs use:
  T0 = sum_i a_i C_i,  T1 = sum_i b_i C_i,  C_i arbitrary quadrics in the 3p moving variables,
with (a_i) a basis of L0 and (b_i) a basis of L1 (L0, L1 direct sums of one line per triple).
"""
import sys, random, itertools

# ---------- lemma ----------
def subspaces(n, k):
    """all k-dim subspaces of F2^n as RREF row lists (ints, bit c = column c)"""
    for piv in itertools.combinations(range(n), k):
        free = []
        for r, pc in enumerate(piv):
            free.append([c for c in range(pc + 1, n) if c not in piv])
        tot = [len(f) for f in free]
        for vals in itertools.product(*[range(1 << t) for t in tot]):
            rows = []
            for r, pc in enumerate(piv):
                v = 1 << pc
                for t, c in enumerate(free[r]):
                    if vals[r] >> t & 1: v |= 1 << c
                rows.append(v)
            yield piv, rows

def det3(a, b, c):
    # a, b, c 3-bit ints; determinant over F2
    d = 0
    for (i, j, k) in ((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)):
        d ^= (a >> i & 1) & (b >> j & 1) & (c >> k & 1)
    return d

def lemma(p):
    n = 3 * p
    DET = [[[det3(a, b, c) for c in range(8)] for b in range(8)] for a in range(8)]
    good = 0; total = 0; bad = 0
    for piv, rows in subspaces(n, p):
        total += 1
        # annihilator basis
        ann = []
        for f in range(n):
            if f in piv: continue
            v = 1 << f
            for r, pc in enumerate(piv):
                if rows[r] >> f & 1: v |= 1 << pc
            ann.append(v)
        zero = True
        for a, b, c in itertools.combinations(ann, 3):
            s = 0
            for i in range(p):
                s ^= DET[a >> 3*i & 7][b >> 3*i & 7][c >> 3*i & 7]
            if s: zero = False; break
        if zero:
            good += 1
            # is L a direct sum of one line per block?
            span = set()
            for m in range(1 << p):
                v = 0
                for r in range(p):
                    if m >> r & 1: v ^= rows[r]
                span.add(v)
            ok = all(sum(1 for v in span if v and v == (v & (7 << 3*i))) == 1 for i in range(p))
            if not ok: bad += 1
    print(f"lemma p={p}: subspaces of dim p: {total}; with T = 0 mod L: {good}; of these not a sum of block lines: {bad}; expected 7^p = {7**p}")

# ---------- linear systems ----------
class Sys:
    def __init__(self, n):
        self.n = n
        self.pairs = list(itertools.combinations(range(n), 2))
        self.trip = {t: i for i, t in enumerate(itertools.combinations(range(n), 3))}
        self.NC = len(self.trip)
        # mono[c][q] = bit of cubic monomial c * pair q, or 0
        self.mono = [[0] * len(self.pairs) for _ in range(n)]
        for c in range(n):
            for q, (u, v) in enumerate(self.pairs):
                if c != u and c != v:
                    self.mono[c][q] = 1 << self.trip[tuple(sorted((c, u, v)))]
    def cubic(self, triples):
        t = 0
        for tr in triples: t ^= 1 << self.trip[tuple(sorted(tr))]
        return t
    def solvable(self, a, b, T0, T1):
        """a, b lists of p linear forms (coordinate bitmasks)."""
        NC = self.NC
        basis = {}
        def reduce(v):
            while v:
                h = v.bit_length() - 1
                w = basis.get(h)
                if w is None: return v
                v ^= w
            return 0
        for i in range(len(a)):
            ca = [c for c in range(self.n) if a[i] >> c & 1]
            cb = [c for c in range(self.n) if b[i] >> c & 1]
            for q in range(len(self.pairs)):
                v = 0
                for c in ca: v ^= self.mono[c][q]
                w = 0
                for c in cb: w ^= self.mono[c][q]
                v |= w << NC
                v = reduce(v)
                if v: basis[v.bit_length() - 1] = v
        return reduce(T0 | (T1 << NC)) == 0

GL3 = None
def gl(p):
    out = []
    for rows in itertools.product(range(1, 1 << p), repeat=p):
        # independent?
        span = {0}
        ok = True
        for r in rows:
            if r in span: ok = False; break
            span |= {s ^ r for s in span}
        if ok: out.append(rows)
    return out

def lines(triple):
    """the 7 nonzero vectors of span(triple) as coordinate bitmasks"""
    out = []
    for m in range(1, 8):
        v = 0
        for t in range(3):
            if m >> t & 1: v |= 1 << triple[t]
        out.append(v)
    return out

def grid():
    p = 3; S = Sys(9)
    R0 = [(0,1,2),(3,4,5),(6,7,8)]; R1 = [(0,3,6),(1,4,7),(2,5,8)]
    T0 = S.cubic(R0); T1 = S.cubic(R1)
    G = gl(3)
    print("GL3(F2) size", len(G))
    # control: identical partitions are solvable
    a = [1 << t[0] for t in R0]
    print("control (T1 := T0, b := a) solvable:", S.solvable(a, a, T0, T0))
    reps = {"constant": (0,0,0), "two equal": (0,0,1), "bijection": (0,1,2)}
    for name, f in reps.items():
        a = [1 << R0[i][f[i]] for i in range(3)]
        cnt = 0; sol = 0; solcoord = 0
        for l1 in itertools.product(*[lines(t) for t in R1]):
            for M in G:
                b = []
                for i in range(3):
                    v = 0
                    for j in range(3):
                        if M[i] >> j & 1: v ^= l1[j]
                    b.append(v)
                cnt += 1
                if S.solvable(a, b, T0, T1): sol += 1
        print(f"grid p=3, first cover coordinate of type '{name}': systems {cnt}, solvable {sol}")
        sys.stdout.flush()

def code_rows(p, lam, r0=0, r1=1):
    y = lambda b: b % p; z = lambda b: p + b % p; w = lambda b: 2*p + b % p
    row = lambda a: [(y(b), z(a + b), w(a + lam * b)) for b in range(p)]
    return row(r0), row(r1)

def rand_gl(p, rng):
    while True:
        rows = [rng.randrange(1, 1 << p) for _ in range(p)]
        span = {0}; ok = True
        for r in rows:
            if r in span: ok = False; break
            span |= {s ^ r for s in span}
        if ok: return rows

def sample():
    rng = random.Random(46)
    for p, lam, N in ((5, 2, 150), (5, 3, 150), (7, 3, 30)):
        S = Sys(3 * p)
        R0, R1 = code_rows(p, lam)
        assert all(len(set(s) & set(t)) <= 1 for s in R0 for t in R1)
        T0 = S.cubic(R0); T1 = S.cubic(R1)
        a = [1 << t[0] for t in R0]
        if N == 150 and lam == 2:
            print("control p=5 (T1 := T0, b := a):", S.solvable(a, a, T0, T0))
        for mode in ("LB44: L0 coordinate, L1 arbitrary lines", "LB43: both coordinate", "preview of LB45: both arbitrary lines"):
            sol = 0
            for _ in range(N):
                if mode.startswith("preview"):
                    a = [rng.choice(lines(t)) for t in R0]
                else:
                    a = [1 << rng.choice(t) for t in R0]
                if mode.startswith("LB43"):
                    l1 = [1 << rng.choice(t) for t in R1]
                else:
                    l1 = [rng.choice(lines(t)) for t in R1]
                M = rand_gl(p, rng)
                b = []
                for i in range(p):
                    v = 0
                    for j in range(p):
                        if M[i] >> j & 1: v ^= l1[j]
                    b.append(v)
                if S.solvable(a, b, T0, T1): sol += 1
            print(f"p={p} lambda={lam} {mode}: samples {N}, solvable {sol}")
            sys.stdout.flush()

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "lemma": lemma(2); lemma(3)
    elif m == "grid": grid()
    elif m == "sample": sample()
