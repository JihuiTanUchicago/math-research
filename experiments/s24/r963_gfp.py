# Round 963 (item 30): is Q(T_G) >= q over F_p for a 3-coloured graph tensor T_G? Decomposition model:
# <q> = sum_e x_{u(e)} (x) x_{v(e)} (x) c_e placed in the factors of the colours of u, v and the remaining factor,
# x_w in F_p^q per vertex (possibly zero; first nonzero entry normalised to 1, by rescaling c_e), c_e in F_p^q free per edge.
# One-hot SAT encoding over F_p. Symmetry breaking: sorting the first vertex vector is justified by S_q together with the
# diagonal torus of <q> (D1 D2 D3 = I), not by coordinate permutations and vertex rescaling alone (review R228).
import sys, itertools, time, threading
from pysat.formula import IDPool
from pysat.solvers import Glucose4
def model(p, q, colours, edges, sym=True):
    pool = IDPool(); cl = []
    V = sorted(colours)
    def var(name, val): return pool.id((name, val))
    def elem(name):  # one-hot element of F_p
        lits = [var(name, a) for a in range(p)]
        cl.append(lits); cl.extend([[-x, -y] for x, y in itertools.combinations(lits, 2)])
        return name
    X = {(w, i): elem(('x', w, i)) for w in V for i in range(q)}
    C = {(e, k): elem(('c', e, k)) for e in range(len(edges)) for k in range(q)}
    # vertex vectors may be zero; first nonzero entry = 1
    for w in V:
        for i in range(q):
            # if entries before i are 0 and entry i nonzero then entry i == 1
            for a in range(2, p):
                cl.append([var(X[(w, j)], b) for j in range(i) for b in range(1, p)] + [-var(X[(w, i)], a)])
    if sym:  # S_q: entries of the first vertex vector nonincreasing (as integers 0..p-1)
        w0 = V[0]
        for i in range(q - 1):
            for a in range(p):
                for b in range(a + 1, p):
                    cl.append([-var(X[(w0, i)], a), -var(X[(w0, i + 1)], b)])
    def mul(n1, n2, tag):
        out = elem(tag)
        for a, b in itertools.product(range(p), repeat=2):
            cl.append([-var(n1, a), -var(n2, b), var(out, (a * b) % p)])
        return out
    for i, j, k in itertools.product(range(q), repeat=3):
        idx = (i, j, k); terms = []
        for e, (u, v) in enumerate(edges):
            cu, cv = colours[u], colours[v]; h = 6 - cu - cv  # colours 1,2,3
            pos = {cu - 1: ('x', u), cv - 1: ('x', v), h - 1: ('c', e)}
            nodes = []
            for f in range(3):
                kind, obj = pos[f]
                nodes.append(X[(obj, idx[f])] if kind == 'x' else C[(obj, idx[f])])
            t1 = mul(nodes[0], nodes[1], ('t1', e, i, j, k)); t = mul(t1, nodes[2], ('t', e, i, j, k)); terms.append(t)
        # running sum mod p
        cur = terms[0]
        for n, t in enumerate(terms[1:]):
            s = elem(('s', i, j, k, n))
            for a, b in itertools.product(range(p), repeat=2):
                cl.append([-var(cur, a), -var(t, b), var(s, (a + b) % p)])
            cur = s
        target = 1 if i == j == k else 0
        cl.append([var(cur, target)])
    return cl, pool
def solve(p, q, colours, edges, tl):
    cl, pool = model(p, q, colours, edges)
    S = Glucose4(bootstrap_with=cl); timer = threading.Timer(tl, S.interrupt); timer.start(); T0 = time.time()
    ok = S.solve_limited(expect_interrupt=True); timer.cancel(); S.delete()
    return ok, time.time() - T0, pool.top
if __name__ == '__main__':
    p = int(sys.argv[1]); q = int(sys.argv[2]); tl = float(sys.argv[3]); name = sys.argv[4]
    graphs = {
        'prism': ({0: 1, 1: 2, 2: 3, 3: 2, 4: 3, 5: 1}, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
        'triangle': ({0: 1, 1: 2, 2: 3}, [(0, 1), (1, 2), (0, 2)]),
        'prism-v0': ({1: 2, 2: 3, 3: 2, 4: 3, 5: 1}, [(1, 2), (3, 4), (4, 5), (3, 5), (1, 4), (2, 5)]),
        'P3': ({0: 1, 1: 2, 2: 1}, [(0, 1), (1, 2)]),
        'C5': ({0: 1, 1: 2, 2: 1, 3: 2, 4: 3}, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    }
    col, E = graphs[name]
    ok, t, nv = solve(p, q, col, E, tl)
    print(f'{name} over F{p}: Q >= {q}? {ok}  ({t:.1f}s, {nv} vars)', flush=True)
