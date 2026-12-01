"""Round 566: more evidence for C565 (GR = slice cover on antichain supports): n = 4 random antichain supports and R100 graph
instances (3-coloured graph, private vertex per edge, constant-sum labels; GR vs VC(G)). Point counts over F_p, p in (7,11,13)."""
import itertools, random, sys, math
exec(open('r565_gr.py').read().split('\nrng = random')[0])
def gr_est(T, n, ps):
    xs = [math.log(p) for p in ps]; ys = [math.log(countZ(T, n, p)) for p in ps]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return 2 * n - sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
mode = sys.argv[1]; rng = random.Random(int(sys.argv[2])); trials = int(sys.argv[3]); out = []
for _ in range(trials):
    if mode == 'rand4':
        n = 4; P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
        for c in order:
            if rng.random() < 0.5 and anti(P + [c]): P.append(c)
        T = set(P); target = cover(T, n)
    else:  # graph instance: 3 colour classes of size m, edges random, private vertices appended
        m = 1; V = [(c, i) for c in range(3) for i in range(m + 1)]
        E = [(u, v) for u, v in itertools.combinations(V, 2) if u[0] != v[0] and rng.random() < 0.5]
        if not E or len(E) > 4: continue
        cnt = [m + 1] * 3; H = []
        for (u, v) in E:
            k = 3 - u[0] - v[0]; e = [None] * 3; e[u[0]] = u[1]; e[v[0]] = v[1]; e[k] = cnt[k]; cnt[k] += 1; H.append(tuple(e))
        n = max(cnt); N = sum(cnt); K = 4 ** (N + 5); lab = {}; j = 0
        for c in range(3):
            for i in range(m + 1): j += 1; lab[(c, i)] = 4 ** j
        for e in H:
            k = [c for c in range(3) if e[c] > m][0]; lab[(k, e[k])] = K - sum(lab[(c, e[c])] for c in range(3) if c != k)
        pos = [{i: r for r, i in enumerate(sorted(range(cnt[c]), key=lambda i: lab[(c, i)]))} for c in range(3)]
        T = {tuple(pos[c][e[c]] for c in range(3)) for e in H}
        if n > 4 or not anti(list(T)): continue
        target = cover(T, n)
    g = gr_est(T, n, [7, 11, 13]); out.append((target, round(g, 2)))
    print(f'{mode} n={n} |T|={len(T)} cover={target} GR~{g:.2f}', flush=True)
print('max |GR - cover| =', max(abs(a - b) for a, b in out) if out else None)
