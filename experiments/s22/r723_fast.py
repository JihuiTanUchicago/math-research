# Round 723: fast perfect-induced-matching test (same 2-SAT as r683_pim.twosat, no networkx).
import itertools
def twosat_fast(H, d):
    groups = [[] for _ in range(d)]
    for x in H: groups[x[0]].append(x)
    if any(not g for g in groups): return False
    lit = {}
    for p, g in enumerate(groups):
        lit[g[0]] = 2 * p
        if len(g) == 2: lit[g[1]] = 2 * p + 1
    N = 2 * d; adj = [[] for _ in range(N)]
    for p, g in enumerate(groups):
        if len(g) == 1: adj[2 * p + 1].append(2 * p)
    byv = [{}, {}, {}]
    for x in H:
        for f in (1, 2): byv[f].setdefault(x[f], []).append(x)
    conf = set()
    for f in (1, 2):
        for cs in byv[f].values():
            if len(cs) == 2: conf.add((cs[0], cs[1]))
    for y in H:
        u = [z for z in byv[1][y[1]] if z != y]; v = [z for z in byv[2][y[2]] if z != y]
        if u and v: conf.add((u[0], v[0]))
    for u, v in conf:
        a, b = lit[u], lit[v]
        if a // 2 == b // 2:
            if a == b: adj[a].append(a ^ 1)
            continue
        adj[a].append(b ^ 1); adj[b].append(a ^ 1)
    # Tarjan SCC (iterative)
    index = [0] * N; low = [0] * N; onst = [False] * N; idx = [None] * N; comp = [-1] * N
    stack = []; counter = [1]; c = 0
    for s in range(N):
        if idx[s] is not None: continue
        work = [(s, 0)]
        while work:
            v, i = work.pop()
            if i == 0:
                idx[v] = low[v] = counter[0]; counter[0] += 1; stack.append(v); onst[v] = True
            recurse = False
            for j in range(i, len(adj[v])):
                w = adj[v][j]
                if idx[w] is None:
                    work.append((v, j + 1)); work.append((w, 0)); recurse = True; break
                elif onst[w]: low[v] = min(low[v], idx[w])
            if recurse: continue
            if low[v] == idx[v]:
                while True:
                    w = stack.pop(); onst[w] = False; comp[w] = c
                    if w == v: break
                c += 1
            if work:
                u = work[-1][0]; low[u] = min(low[u], low[v])
    return all(comp[2 * p] != comp[2 * p + 1] for p in range(d))
if __name__ == '__main__':
    import random
    from r683_pim import twosat
    rng = random.Random(1); bad = 0; tot = 0
    import r723_chunk as R
    for _ in range(3000):
        mb, mc = rng.choice(R.Ms), rng.choice(R.Ms)
        if mb & mc: continue
        lb, lc = R.labels(mb), R.labels(mc); H = [(x // 2, lb[x], lc[x]) for x in range(12)]
        tot += 1; bad += twosat(H, 6) != twosat_fast(H, 6)
    print('checked', tot, 'mismatches', bad)
