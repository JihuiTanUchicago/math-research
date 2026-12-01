"""Round 568: audit of R103 by exact counting over F_q. Brute force |Z(F_q)| for small graph tensors versus the stratum formula
sum_{(A,B) covering E12} (q-1)^{|V1-A|+|V2-B|} q^{F - |W(A,B)|}."""
import itertools, random, sys
def build(G3, E):
    V1 = [v for v in G3 if v[0] == 0]; V2 = [v for v in G3 if v[0] == 1]; V3 = [v for v in G3 if v[0] == 2]
    xs = list(V1); ys = list(V2); cells = []
    for (u, v) in E:
        a, b = sorted([u, v])
        if (a[0], b[0]) == (0, 1): cells.append((a, b, ('p', a, b)))
        elif (a[0], b[0]) == (0, 2): p = ('p', a, b); ys.append(p); cells.append((a, p, b))
        else: p = ('p', a, b); xs.append(p); cells.append((p, a, b))
    return V1, V2, V3, xs, ys, cells
def brute(xs, ys, cells, q):
    zs = sorted({c[2] for c in cells}, key=str); cnt = 0
    for xv in itertools.product(range(q), repeat=len(xs)):
        X = dict(zip(xs, xv))
        for yv in itertools.product(range(q), repeat=len(ys)):
            Y = dict(zip(ys, yv))
            if all(sum(X[c[0]] * Y[c[1]] for c in cells if c[2] == z) % q == 0 for z in zs): cnt += 1
    return cnt
def formula(V1, V2, V3, xs, ys, E, q):
    E12 = [(u, v) for (u, v) in E if {u[0], v[0]} == {0, 1}]
    F = len(xs) - len(V1) + len(ys) - len(V2); tot = 0
    for A in itertools.chain.from_iterable(itertools.combinations(V1, k) for k in range(len(V1) + 1)):
        for B in itertools.chain.from_iterable(itertools.combinations(V2, k) for k in range(len(V2) + 1)):
            AB = set(A) | set(B)
            if not all(u in AB or v in AB for u, v in E12): continue
            W = [w for w in V3 if any((w in e) and (set(e) - {w}).pop() not in AB for e in E)]
            tot += (q - 1) ** (len(V1) - len(A) + len(V2) - len(B)) * q ** (F - len(W))
    return tot
rng = random.Random(int(sys.argv[1])); ok = True
for t in range(int(sys.argv[2])):
    G3 = [(c, i) for c in range(3) for i in range(rng.randint(1, 2))]
    E = [(u, v) for u, v in itertools.combinations(G3, 2) if u[0] != v[0] and rng.random() < 0.5]
    if not E: continue
    V1, V2, V3, xs, ys, cells = build(G3, E)
    if len(xs) + len(ys) > 9: continue
    for q in (2, 3):
        b = brute(xs, ys, cells, q); f = formula(V1, V2, V3, xs, ys, E, q); ok &= b == f
        print(f'|V|={len(G3)} |E|={len(E)} q={q} brute={b} formula={f} {"OK" if b == f else "MISMATCH"}', flush=True)
print('all match:', ok)
