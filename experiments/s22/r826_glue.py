# Round 826: mixed Lemma F tests over F_2 with an exact tightness filter, and a read-off gluing test.
# For tight supports Z (every value in <= 2 cells, linear) with Q_F2 = s(Z) (slice cover number), take a full SAT model
# (A, B, C) restricting T_Z to <s>, a minimum cover decomposition into s slice parts, compute the blocks J_l (R198) and
# check R202 numerically; then test READ-OFF: is there a choice of one cell per part such that every chosen cell x of
# a leg-l part s has a nonzero 'carrier' (b_x[j] c_x[j] != 0 for a leg-1 part, analogously for legs 2, 3) at some index
# j in J_l with the indices distinct, and the chosen cells form an induced matching of Z?
import random, sys, time, itertools
import numpy as np, networkx as nx
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from r666_lin import tight_lp
from r814_ess import nu_ind
def model(dims, cells, r):
    pool = IDPool(); cl = []
    X = [[[pool.id((L, i, a)) for a in range(dims[L])] for i in range(r)] for L in range(3)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(X[0][i][a], X[1][j][b], X[2][k][c]) for (a, b, c) in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    s = Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    m = set(l for l in s.get_model() if l > 0); s.delete()
    return [np.array([[1 if X[L][i][a] in m else 0 for a in range(dims[L])] for i in range(r)]) for L in range(3)]
def rank2(M):
    M = M.copy() % 2; r = 0
    for c in range(M.shape[1]):
        p = next((i for i in range(r, M.shape[0]) if M[i, c]), None)
        if p is None: continue
        M[[r, p]] = M[[p, r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r
rng = random.Random(int(sys.argv[1])); t0 = time.time(); stat = {'tested': 0, 'tight': 0, 'Q=s': 0, 'nu=s': 0, 'r202ok': 0, 'readoff': 0}
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(4, 8); nv = rng.randint(3, 6); H = []; cnt = {}
    for _ in range(80):
        c = tuple(rng.randrange(nv) for _ in range(3))
        if any(cnt.get((f, c[f]), 0) >= 2 for f in range(3)) or any(sum(c[f] == d[f] for f in range(3)) >= 2 for d in H): continue
        H.append(c)
        for f in range(3): cnt[(f, c[f])] = cnt.get((f, c[f]), 0) + 1
        if len(H) == n: break
    stat['tested'] += 1
    if not tight_lp(H): continue
    stat['tight'] += 1
    G = nx.Graph(); G.add_nodes_from(range(len(H)))
    for i, j in itertools.combinations(range(len(H)), 2):
        if any(H[i][f] == H[j][f] for f in range(3)): G.add_edge(i, j)
    Mt = nx.max_weight_matching(G, maxcardinality=True); s = len(H) - len(Mt)
    vals = [sorted({h[f] for h in H}) for f in range(3)]; mp = [{v: i for i, v in enumerate(vs)} for vs in vals]
    HH = [tuple(mp[f][h[f]] for f in range(3)) for h in H]; dims = [len(v) for v in vals]
    mod = model(dims, HH, s)
    if mod is None: continue
    stat['Q=s'] += 1
    if nu_ind(H) == s: stat['nu=s'] += 1
    else: print('MIXED LEMMA F FAILS', H, flush=True)
    A, B, C = mod
    # parts: matching edges (leg = shared coordinate) and unmatched cells (any value; take leg 0)
    parts = []
    matched = set()
    for i, j in Mt:
        f = next(f for f in range(3) if HH[i][f] == HH[j][f]); parts.append((f, [i, j])); matched |= {i, j}
    for i in range(len(H)):
        if i not in matched: parts.append((0, [i]))
    maps = [A, B, C]
    vec = {}
    for (f, ids) in parts:
        v = HH[ids[0]][f]; vec.setdefault(f, []).append(maps[f][:, v])
    J = {}
    for f, vs in vec.items():
        Mv = np.array(vs).T % 2
        J[f] = {i for i in range(s) if Mv[i].any()}
    ok202 = sum(len(J.get(f, ())) for f in range(3)) == s and len(set().union(*J.values())) == s
    stat['r202ok'] += ok202
    # read-off: candidate (cell, index j in J_f) with carrier nonzero
    cand = []
    for pi, (f, ids) in enumerate(parts):
        o = [g for g in range(3) if g != f]
        for x in ids:
            for j in J.get(f, ()):
                if maps[o[0]][j, HH[x][o[0]]] and maps[o[1]][j, HH[x][o[1]]]: cand.append((pi, x, j))
    found = False
    byp = {}
    for c in cand: byp.setdefault(c[0], []).append(c)
    if len(byp) == len(parts):
        for choice in itertools.product(*[byp[p] for p in range(len(parts))]):
            if len({c[2] for c in choice}) < len(choice): continue
            Sx = [H[c[1]] for c in choice]
            if any(len({x[t] for x in Sx}) < len(Sx) for t in range(3)): continue
            box = [{x[t] for x in Sx} for t in range(3)]
            if any(h not in Sx and all(h[t] in box[t] for t in range(3)) for h in H): continue
            found = True; break
    stat["readoff"] += found
    print(stat, flush=True)
    if not found: print('READ-OFF FAILS', H, 'parts', parts, flush=True)
print(stat, flush=True)
