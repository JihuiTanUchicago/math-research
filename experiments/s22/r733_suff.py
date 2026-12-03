# Round 733: localisation of the reduced-system contradiction. For each obstruction (no PIM), find the groups whose
# rules (diagonal carrier + off-diagonal pairing + case choice constraints of that group) are needed: drop the rules
# of one group at a time (the group's case still counts for the SDR) and check feasibility. Compare with the groups
# on a shortest 2-SAT contradiction (x =>* not x =>* x) in the PIM implication graph.
import ast, itertools
from collections import Counter, deque
from pysat.solvers import Minisat22
def reduced(H, drop=()):
    d = 1 + max(x[0] for x in H); G = [[x for x in H if x[0] == p] for p in range(d)]
    nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H); cnt = [0]
    def new():
        cnt[0] += 1; return cnt[0]
    ZB = [[new() for i in range(d)] for v in range(nb)]; ZC = [[new() for i in range(d)] for u in range(nc)]
    cl = []; T = {}
    def term(x, j, k):
        if (x, j, k) not in T:
            t = new(); b, c = ZB[x[1]][j], ZC[x[2]][k]; cl.extend([[-t, b], [-t, c], [t, -b, -c]]); T[(x, j, k)] = t
        return T[(x, j, k)]
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    CASE = [[new() for o in opts] for p in range(d)]
    for p in range(d):
        cv = CASE[p]; cl.append(list(cv)); cl.extend([[-a, -b] for a, b in itertools.combinations(cv, 2)])
        if p in drop: continue
        g = G[p]
        for (S, f), c in zip(opts, cv):
            for x in g:
                for i in range(d):
                    if i in S: continue
                    if len(S) == 2 or f == 'b': cl.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cl.append([-c, -ZC[x[2]][i]])
            for i in S: cl.append([-c] + [term(x, i, i) for x in g])
        for j, k in itertools.permutations(range(d), 2):
            if len(g) == 2: cl.extend([[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]])
    PI = [[new() for i in range(d)] for p in range(d)]
    for p in range(d): cl.append(list(PI[p])); cl.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
    for i in range(d): cl.extend([[-PI[p][i], -PI[q][i]] for p, q in itertools.combinations(range(d), 2)])
    for p in range(d):
        for i in range(d): cl.append([-PI[p][i]] + [CASE[p][k] for k, o in enumerate(opts) if i in o[0]])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
def implication_groups(H):
    d = 1 + max(x[0] for x in H); groups = [[x for x in H if x[0] == p] for p in range(d)]
    lit = {}
    for p, g in enumerate(groups):
        lit[g[0]] = (p, True); lit[g[1]] = (p, False)
    conf = set()
    for u, v in itertools.combinations(H, 2):
        if u[1] == v[1] or u[2] == v[2]: conf.add((u, v))
    for y in H:
        u = next((z for z in H if z != y and z[1] == y[1]), None); v = next((z for z in H if z != y and z[2] == y[2]), None)
        if u is not None and v is not None: conf.add((u, v))
    adj = {}
    for u, v in conf:
        (pu, su), (pv, sv) = lit[u], lit[v]
        adj.setdefault((pu, su), []).append((pv, not sv)); adj.setdefault((pv, sv), []).append((pu, not su))
    def path(a, b):
        prev = {a: None}; dq = deque([a])
        while dq:
            v = dq.popleft()
            if v == b: break
            for w in adj.get(v, []):
                if w not in prev: prev[w] = v; dq.append(w)
        if b not in prev: return None
        out = []; v = b
        while v is not None: out.append(v); v = prev[v]
        return out
    best = None
    for p in range(d):
        a, b = (p, True), (p, False); P1, P2 = path(a, b), path(b, a)
        if P1 and P2:
            gs = {v[0] for v in P1 + P2}
            if best is None or len(gs) < len(best): best = gs
    return best
def neighbours(H, P):
    out = set(P)
    for x in H:
        if x[0] in P:
            for z in H:
                if z[1] == x[1] or z[2] == x[2]: out.add(z[0])
    return out
for src in ('r694_d3.txt', 'r705_d4.txt'):
    L = [ast.literal_eval(l) for l in open(src).read().splitlines() if l.startswith('[')]
    st = Counter()
    for H in L:
        d = 1 + max(x[0] for x in H)
        cyc = implication_groups(H)
        only_cyc = not reduced(H, drop=tuple(p for p in range(d) if p not in cyc))
        nb = neighbours(H, cyc)
        only_nb = not reduced(H, drop=tuple(p for p in range(d) if p not in nb))
        st[('rules of cycle groups suffice', only_cyc, 'cycle + neighbours suffice', only_nb, 'cycle = all groups', len(cyc) == d)] += 1
    print(src, dict(sorted(st.items(), key=str)))
