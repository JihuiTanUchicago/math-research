#!/usr/bin/env python3
"""Audit run 301, pass 2 of proofs/R034_GENERALIZATION_02.md and proofs/R034_GENERALIZATION_03.md.
Python 3 standard library only.  Exterior algebra over F_2 = squarefree commutative algebra; a form is a set of
bitmask monomials.  Variables: y_i -> bit i, z_i -> bit p + i, w_i -> bit 2p + i.
Conventions (as in pass 1): T_a = sum_b y_b z_{a+b} w_{a+lambda b}; tau_b shifts the labels of y, z, w by
(b, b, lambda b); Tr = sum_b tau_b; row a is admissible for the pure seed (F, G) iff T_a lies in Tr(W F + W G).
Modes:
  support   file 02, general necessary support condition, tested on random pure seeds (new: pass 1 only read it)
  s16       file 03, Section 2: the 16^3 search for rows -1, 0, 1 (lambda = 2, t = 1): minimum over the 4096 choices
            of the rank of the residual in Lambda^2 X (x) Lambda^2 W (not reproduced in pass 1)
"""
import sys, random
from itertools import product

def setup(p, lam):
    def var(g, i): return 1 << (g * p + i % p)
    def shift(m, b):
        r = 0
        for g, s in ((0, b), (1, b), (2, lam * b)):
            for i in range(p):
                if m >> (g * p + i) & 1: r |= var(g, i + s)
        return r
    def Tr(form):
        out = set()
        for m in form:
            for b in range(p): out ^= {shift(m, b)}
        return out
    def mul(f, g):
        out = set()
        for a in f:
            for b in g:
                if a & b == 0: out ^= {a | b}
        return out
    def T(a): return {var(0, b) | var(1, a + b) | var(2, a + lam * b) for b in range(p)}
    return var, Tr, mul, T

class Span:
    def __init__(self): self.idx = {}; self.basis = {}
    def vec(self, form):
        v = 0
        for m in form:
            if m not in self.idx: self.idx[m] = len(self.idx)
            v |= 1 << self.idx[m]
        return v
    def reduce(self, v, c=0):
        while v:
            h = v.bit_length() - 1
            if h not in self.basis: return v, c
            bv, bc = self.basis[h]; v ^= bv; c ^= bc
        return 0, c
    def add(self, v, c=0):
        v, c = self.reduce(v, c)
        if v: self.basis[v.bit_length() - 1] = (v, c); return None
        return c            # a dependency: combination c of the generators is zero

def mode_support():
    rng = random.Random(3011)
    for p, lam in [(5, 2), (5, 3), (7, 2), (7, 3), (7, 5)]:
        var, Tr, mul, T = setup(p, lam)
        inv = pow((1 - lam) % p, p - 2, p)
        W = [var(g, i) for g in range(3) for i in range(p)]
        viol = nonempty = tot_rows = 0; trials = 400
        for trial in range(trials):
            if trial % 4 == 0:      # planted: the normalized template of file 03 plus noise
                t = rng.randrange(p)
                F = {var(0, 0) | var(1, 0)}; G = {var(0, 0) | var(1, 1), var(1, 0) | var(2, t)}
                for _ in range(rng.randrange(0, 3)):
                    a, b = rng.sample(range(3 * p), 2); (F if rng.random() < .5 else G).__ixor__({(1 << a) | (1 << b)})
            else:
                F = set(); G = set()
                for S in (F, G):
                    for _ in range(rng.randrange(1, 5)):
                        a, b = rng.sample(range(3 * p), 2); S ^= {(1 << a) | (1 << b)}
            labels = set()
            for m in F | G:
                bits = [i for i in range(3 * p) if m >> i & 1]
                (g1, i1), (g2, i2) = [(b // p, b % p) for b in bits]
                if (g1, g2) == (0, 1): labels.add((i2 - i1) % p)
                elif (g1, g2) == (0, 2): labels.add((i2 - lam * i1) % p)
                elif (g1, g2) == (1, 2): labels.add(((i2 - lam * i1) * inv) % p)
            sp = Span()
            for x in W:
                sp.add(sp.vec(Tr(mul({x}, F)))); sp.add(sp.vec(Tr(mul({x}, G))))
            rows = [a for a in range(p) if sp.reduce(sp.vec(T(a)))[0] == 0]
            if rows: nonempty += 1
            tot_rows += len(rows)
            if not set(rows) <= labels: viol += 1
        print("p = %d, lambda = %d: %d random pure seeds, %d with an admissible row (%d rows in all); admissible row "
              "without its label in the pure cross-pair support: %d" % (p, lam, trials, nonempty, tot_rows, viol))

def mode_s16():
    lam = 2
    for p in [5, 7, 11, 13]:
        var, Tr, mul, T = setup(p, lam)
        W = [var(g, i) for g in range(3) for i in range(p)]
        n = 3 * p
        F = {var(0, 0) | var(1, 0)}; G = {var(0, 0) | var(1, 1), var(1, 0) | var(2, 1)}
        # unknown (alpha, beta) in W x W: generator k < n is alpha = W[k] (image Tr(W[k] G)), k >= n is beta (Tr(W[k-n] F))
        sp = Span(); kernel = []
        for k in range(2 * n):
            img = Tr(mul({W[k]}, G)) if k < n else Tr(mul({W[k - n]}, F))
            c = sp.add(sp.vec(img), 1 << k)
            if c is not None: kernel.append(c)
        base = {}
        for a in (-1, 0, 1):
            v, c = sp.reduce(sp.vec(T(a % p)))
            assert v == 0
            base[a] = c
        def forms(c):
            return ({W[k] for k in range(n) if c >> k & 1}, {W[k] for k in range(n) if c >> (k + n) & 1})
        # check the solutions and the kernel
        for a in (-1, 0, 1):
            al, be = forms(base[a]); assert Tr(mul(al, G)) ^ Tr(mul(be, F)) == T(a % p)
        for c in kernel:
            al, be = forms(c); assert Tr(mul(al, G)) ^ Tr(mul(be, F)) == set()
        # residual: coefficient of x_a x_a' is Tr(alpha_a beta_a' + alpha_a' beta_a); bilinear table on base + kernel
        qs = Span()
        def Bil(c1, c2):
            a1, b1 = forms(c1); a2, b2 = forms(c2)
            return qs.vec(Tr(mul(a1, b2)) ^ Tr(mul(a2, b1)))
        vecs = {a: [base[a]] + kernel for a in (-1, 0, 1)}
        tab = {}
        for a, a2 in ((-1, 0), (-1, 1), (0, 1)):
            tab[a, a2] = [[Bil(u, v) for v in vecs[a2]] for u in vecs[a]]
        K = len(kernel)
        hist = {}
        best = None
        def rank3(vs):
            b = []
            for v in vs:
                for w in b: v = min(v, v ^ w)
                if v: b.append(v)
            return len(b)
        for cm, c0, c1 in product(range(1 << K), repeat=3):
            ch = {-1: cm, 0: c0, 1: c1}
            res = []
            for (a, a2), t in tab.items():
                ia = [0] + [k + 1 for k in range(K) if ch[a] >> k & 1]
                ib = [0] + [k + 1 for k in range(K) if ch[a2] >> k & 1]
                v = 0
                for i in ia:
                    for j in ib: v ^= t[i][j]
                res.append(v)
            r = rank3(res)
            hist[r] = hist.get(r, 0) + 1
        print("p = %2d: image rank %d (6p - 4 = %d), kernel dimension %d, %d choices; rank of the residual: %s; minimum %d"
              % (p, len(sp.basis), 6 * p - 4, K, (1 << K) ** 3, dict(sorted(hist.items())), min(hist)))

if __name__ == "__main__":
    {"support": mode_support, "s16": mode_s16}[sys.argv[1]]()
