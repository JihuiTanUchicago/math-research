"""Round 552: structured candidates for Question 6.1 (str(f_T) = prk(T)?) over F2, d = 4, n = 3. Exact SAT for prk and str."""
import itertools, sys, time
exec(open('r551_q61.py').read().split('\nrng = random')[0])
n = 3; C = list(itertools.product(range(n), repeat=4))
cands = {
 'sum0mod3': {c for c in C if sum(c) % 3 == 0},
 'a+b=c+d': {c for c in C if (c[0] + c[1] - c[2] - c[3]) % 3 == 0},
 'a+c=b+d': {c for c in C if (c[0] + c[2] - c[1] - c[3]) % 3 == 0},
 'diag': {(a, a, a, a) for a in range(n)},
 'F035': {(a, b, 2 - a, 2 - b) for a in range(n) for b in range(n)},
 'mixed3': ({(a, b, a, b) for a in range(n) for b in range(n)} ^ {(a, a, b, b) for a in range(n) for b in range(n)} ^ {(a, b, b, a) for a in range(n) for b in range(n)}),
 'a=b or c=d': {c for c in C if (c[0] == c[1]) != (c[2] == c[3])},
 'ab+cd': {c for c in C if (c[0] * c[1] + c[2] * c[3]) % 3 == 1},
}
which = sys.argv[1:] or list(cands)
for name in which:
    T = cands[name]; t0 = time.time()
    p, ty = rank(T, 4, n, S4, 5)
    F = {tuple(sorted(g * n + c[g] for g in range(4))) for c in T}
    s, dg = strength(F, 4 * n, 4, p - 1) if p and p > 1 else (None, None)
    print(f'{name}: |T|={len(T)} prk={p} types={ty} str={"<"+str(p)+" !!! "+str(s) if s is not None else p} ({time.time()-t0:.0f}s)', flush=True)
