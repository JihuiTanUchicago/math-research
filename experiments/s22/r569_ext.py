"""Round 569: restriction of scalars for analytic rank. For T over F_4 ({0,1} graph tensor), T'(x,y,z) = Tr_{F4/F2}(T(x,y,z)) is an
F_2-trilinear form on F_2^{2n} spaces; Z(T') = Z_{F4}(T) as sets, so AR_2(T') = 2 AR_4(T). Brute-force check on small graph tensors."""
import itertools, random, sys, math
exec(open('r568_count.py').read().split('\nrng = random')[0])
# F4 = F2[w]/(w^2+w+1): element (a0,a1) = a0 + a1 w
def mul(a, b):
    a0, a1 = a; b0, b1 = b
    c0 = a0 * b0 + a1 * b1; c1 = a0 * b1 + a1 * b0 + a1 * b1
    return (c0 % 2, c1 % 2)
def add(a, b): return ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)
def tr(a): return a[1] % 2   # Tr(a0 + a1 w) = a0 Tr(1) + a1 Tr(w) = 0 + a1 (Tr(1) = 0, Tr(w) = w + w^2 = 1)
basis = [(1, 0), (0, 1)]
def Tprime(cells, xs, ys):
    zs = sorted({c[2] for c in cells}, key=str)
    cnt = 0
    E = list(itertools.product([0, 1], repeat=2))
    for xv in itertools.product(E, repeat=len(xs)):
        X = dict(zip(xs, xv))
        for yv in itertools.product(E, repeat=len(ys)):
            Y = dict(zip(ys, yv)); ok = True
            for z in zs:
                s = (0, 0)
                for c in cells:
                    if c[2] == z: s = add(s, mul(X[c[0]], Y[c[1]]))
                # T'(x,y,.) = 0 iff Tr(s * e) = 0 for both basis e iff s = 0
                if any(tr(mul(s, e)) for e in basis): ok = False; break
            cnt += ok
    return cnt
rng = random.Random(int(sys.argv[1])); good = True
for t in range(int(sys.argv[2])):
    G3 = [(c, i) for c in range(3) for i in range(rng.randint(1, 2))]
    E = [(u, v) for u, v in itertools.combinations(G3, 2) if u[0] != v[0] and rng.random() < 0.5]
    if not E: continue
    V1, V2, V3, xs, ys, cells = build(G3, E)
    N = len(xs) + len(ys)
    if N > 6: continue
    zp = Tprime(cells, xs, ys); z4 = formula(V1, V2, V3, xs, ys, E, 4)
    ar2 = 2 * N - math.log2(zp); ar4 = N - math.log(z4, 4)
    good &= zp == z4 and abs(ar2 - 2 * ar4) < 1e-9
    print(f'N={N} |Z(T\x27, F2)|={zp} |Z(T, F4)|={z4} AR2(T\x27)={ar2:.4f} 2*AR4(T)={2*ar4:.4f}', flush=True)
print('identity holds:', good)
