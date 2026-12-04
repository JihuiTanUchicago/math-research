# Round 806: for each d = 5 type, the gcd of the (d-1) x (d-1) minors of the slice pencil M(Phi) for each choice of
# output leg (Phi = dual variables of that leg), and its factorization.
import sys, re, itertools, sympy as sp
types = [eval(l.split('NEW TYPE')[1].split(' values')[0].split(' ', 2)[2]) for l in open(sys.argv[1]) if l.startswith('NEW TYPE')]
for ti, H in enumerate(types, 1):
    out = []
    for leg in range(3):
        o = [t for t in range(3) if t != leg]
        vals = [sorted(set(x[t] for x in H)) for t in range(3)]
        P = sp.symbols('f0:%d' % len(vals[leg]))
        M = sp.zeros(len(vals[o[0]]), len(vals[o[1]]))
        for x in H: M[vals[o[0]].index(x[o[0]]), vals[o[1]].index(x[o[1]])] += P[vals[leg].index(x[leg])]
        r = min(M.shape) - 1
        g = 0
        for I in itertools.combinations(range(M.shape[0]), r):
            for J in itertools.combinations(range(M.shape[1]), r):
                m = sp.expand(M.extract(list(I), list(J)).det())
                if m != 0: g = sp.gcd(g, m) if g != 0 else m
        out.append((leg, sp.factor(g)))
    print('type', ti, 'shape', M.shape, flush=True)
    for leg, g in out: print('   output leg', leg, 'gcd of minors:', g, flush=True)
