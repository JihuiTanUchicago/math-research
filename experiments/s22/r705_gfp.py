# Round 705: the d = 3 fullness ideals of r704_gb.py over GF(p) (sympy groebner, modulus=p).
import sys, ast, time
import sympy as sp
p = int(sys.argv[2]); i0 = int(sys.argv[1])
H = ast.literal_eval(open('r694_d3.txt').read().splitlines()[2 + i0])
d2 = 1 + max(x[1] for x in H); d3 = 1 + max(x[2] for x in H)
B = sp.Matrix(3, d2, lambda i, v: sp.Symbol(f'b{i}_{v}')); C = sp.Matrix(3, d3, lambda i, v: sp.Symbol(f'c{i}_{v}'))
t = sp.Symbol('t'); eqs = []; D = []
for q in range(3):
    M = sp.zeros(3, 3)
    for x in H:
        if x[0] == q: M += B[:, x[1]] * C[:, x[2]].T
    eqs += [sp.expand(M[j, k]) for j in range(3) for k in range(3) if j != k]
    D.append([M[j, j] for j in range(3)])
eqs.append(sp.expand(t * sp.Matrix(D).det() - 1)); eqs = [e for e in eqs if e != 0]
gens = sorted(set().union(*[e.free_symbols for e in eqs]), key=str); t0 = time.time()
G = sp.groebner(eqs, *gens, order='grevlex', modulus=p)
print(i0, p, 'GB == [1]:', list(G.exprs) == [1], 'time %.1f' % (time.time() - t0), flush=True)
