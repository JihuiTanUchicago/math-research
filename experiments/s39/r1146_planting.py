"""Round 1146 (item 57): planted large independent sets in sparse random graphs H (G = complement of H for CLIQUE).
Null: G(m, c/m). Planted: choose S of size k, forbid edges inside S, and keep the expected number of edges equal by
raising the probability on the allowed pairs. Statistics (monotone in G = antimonotone in H, or simple proxies):
edge count, number of isolated vertices, number of degree-1 vertices, max degree, triangles, size of the greedy
minimum-degree independent set. Advantage proxy: |mean_P - mean_N| / pooled sd (standardised mean difference d);
for a threshold test the advantage is about d/sqrt(2 pi) when d is small."""
import numpy as np, math, sys, time
rng = np.random.default_rng(1146)
def sample(m, c, k, planted):
    p = c / m
    if planted:
        S = rng.choice(m, k, replace=False); inS = np.zeros(m, bool); inS[S] = True
        allowed = m * (m - 1) / 2 - k * (k - 1) / 2
        p2 = p * (m * (m - 1) / 2) / allowed
    iu = np.triu_indices(m, 1)
    U = rng.random(len(iu[0]))
    if planted:
        bad = inS[iu[0]] & inS[iu[1]]
        E = (U < p2) & ~bad
    else:
        E = U < p
    a, b = iu[0][E], iu[1][E]
    deg = np.bincount(a, minlength=m) + np.bincount(b, minlength=m)
    adj = [[] for _ in range(m)]
    for x, y in zip(a, b): adj[x].append(y); adj[y].append(x)
    # triangles
    sets = [set(l) for l in adj]; tri = 0
    for x, y in zip(a, b):
        tri += len(sets[x] & sets[y])
    tri //= 3
    # greedy min-degree independent set
    alive = np.ones(m, bool); d = deg.copy().astype(float); size = 0
    import heapq
    h = [(deg[v], v) for v in range(m)]; heapq.heapify(h); cur = deg.copy()
    while h:
        dv, v = heapq.heappop(h)
        if not alive[v] or dv != cur[v]: continue
        size += 1; alive[v] = False
        for u in adj[v]:
            if alive[u]:
                alive[u] = False
                for w in adj[u]:
                    if alive[w]: cur[w] -= 1; heapq.heappush(h, (cur[w], w))
    return [len(a), int((deg == 0).sum()), int((deg == 1).sum()), int(deg.max()), tri, size]
names = ["edges", "isolated", "deg1", "maxdeg", "triangles", "greedyIS"]
c = 3.0
for m in (200, 400, 800, 1600):
    T = 120 if m <= 800 else 60
    t0 = time.time()
    N = np.array([sample(m, c, 0, False) for _ in range(T)])
    g = N[:, 5].mean()
    k = int(round(g * 1.05))  # plant slightly above the typical greedy size
    P = np.array([sample(m, c, k, True) for _ in range(T)])
    ds = []
    for j, nm in enumerate(names):
        sd = math.sqrt((P[:, j].var() + N[:, j].var()) / 2) or 1.0
        ds.append(f"{nm}: dP-N={P[:, j].mean() - N[:, j].mean():+.2f} d={(P[:, j].mean() - N[:, j].mean()) / sd:+.2f}")
    print(f"m={m} c={c} k={k} (greedy null mean {g:.1f}, k/m={k/m:.3f}) T={T} time={time.time()-t0:.0f}s | " + "; ".join(ds), flush=True)
