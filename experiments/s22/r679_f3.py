# Round 679: format solver over F_p (one-hot) returning B, C; then test the pattern version of Lemma F over F3.
# Q >= d (d = number of a-values) iff exist B (d x n2), C (d x n3) with B T_p C^T diagonal for every a-slice and the
# diagonal matrix D invertible (encoded with an inverse E: D E = I).
import sys, random, itertools, time
from collections import Counter
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from pysat.card import CardEnc
import networkx as nx
import r663_claw as R
from r666_lin import tight_lp
def format_model(H, p):
    d = 1 + max(x[0] for x in H); n2 = 1 + max(x[1] for x in H); n3 = 1 + max(x[2] for x in H)
    pool = IDPool(); cl = []
    def elem():
        v = [pool.id(('e', len(pool.obj2id), k)) for k in range(p)]; cl.extend(CardEnc.equals(v, 1, vpool=pool).clauses); return v
    def op(a, b, f):
        c = elem()
        for i in range(p):
            for j in range(p): cl.append([-a[i], -b[j], c[f(i, j)]])
        return c
    mul = lambda x, y: x * y % p; add = lambda x, y: (x + y) % p
    def ssum(ts):
        acc = ts[0]
        for t in ts[1:]: acc = op(acc, t, add)
        return acc
    B = [[elem() for _ in range(n2)] for _ in range(d)]; C = [[elem() for _ in range(n3)] for _ in range(d)]
    E = [[elem() for _ in range(d)] for _ in range(d)]
    D = {}
    for a in range(d):
        cells = [(b, c) for (x, b, c) in H if x == a]
        for i in range(d):
            for j in range(d):
                s = ssum([op(B[i][b], C[j][c], mul) for b, c in cells])
                if i != j: cl.append([s[0]])
                else: D[(a, i)] = s
    for a in range(d):
        for q in range(d):
            s = ssum([op(D[(a, i)], E[i][q], mul) for i in range(d)])
            cl.append([s[1 if a == q else 0]])
    S = Cadical153(bootstrap_with=cl)
    if not S.solve(): return None
    m = set(l for l in S.get_model() if l > 0)
    val = lambda v: next(k for k in range(p) if v[k] in m)
    return [[val(B[i][b]) for b in range(n2)] for i in range(d)], [[val(C[i][c]) for c in range(n3)] for i in range(d)]
def induced(S, H):
    for f in range(3):
        if len({x[f] for x in S}) < len(S): return False
    vals = [{x[f] for x in S} for f in range(3)]
    return not any(y not in S and all(y[f] in vals[f] for f in range(3)) for y in H)
def pattern_ok(H, Bm, Cm):
    d = len(Bm); groups = [[x for x in H if x[0] == a] for a in range(d)]
    cov = {x: {i for i in range(d) if Bm[i][x[1]] and Cm[i][x[2]]} for x in H}
    for S in itertools.product(*groups):
        if not induced(list(S), H): continue
        G = nx.Graph(); G.add_nodes_from([('p', a) for a in range(d)] + [('i', i) for i in range(d)])
        G.add_edges_from((('p', a), ('i', i)) for a, x in enumerate(S) for i in cov[x])
        if len(nx.bipartite.maximum_matching(G, top_nodes=[('p', a) for a in range(d)])) // 2 == d: return True
    return False
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); p = int(sys.argv[3]); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 5); m = rng.randint(4, min(9, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        f = min(range(3), key=lambda k: dims[k]); perm = [f] + [k for k in range(3) if k != f]
        H = [tuple(x[k] for k in perm) for x in H]
        if not tight_lp(H): continue
        out = format_model(H, p)
        if out is None: st['not full'] += 1; continue
        ok = pattern_ok(H, *out); st[('full', 'pattern version', ok)] += 1
        st[('full', 'nu_ind == d', R.nuind(H) == 1 + max(x[0] for x in H))] += 1
        if not ok: print('FAIL', H, out, flush=True)
    print('F%d STATS' % p, dict(st))
