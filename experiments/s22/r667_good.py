# Round 667: which cells are 'good' for substitution on R136 gadgets?
# x is good if for some pair {f,g} of colours, nu_ind(G - x - N_f(x) - N_g(x)) <= nu_ind(G) - 1.
import sys, random, io, contextlib, itertools
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, opt, sat
from collections import Counter

def sub(V, E, dele):
    keep = [v for v in range(len(V)) if v not in dele]; ix = {v: i for i, v in enumerate(keep)}
    return [V[v] for v in keep], [(ix[u], ix[v], c) for u, v, c in E if u in ix and v in ix]

def good_cells(V, E):
    nu = opt(V, E); nb = {v: {} for v in range(len(V))}
    for u, v, c in E: nb[u][c] = v; nb[v][c] = u
    res = {}
    for x in range(len(V)):
        best = None
        for f, g in itertools.combinations((1, 2, 3), 2):
            d = {x} | {nb[x][c] for c in (f, g) if c in nb[x]}
            val = opt(*sub(V, E, d)) if len(d) < len(V) else 0
            best = val if best is None else min(best, val)
        res[x] = best <= nu - 1
        if len(sys.argv) > 3 and V[x][0] == 'c': print('clause', x, 'nu', nu, 'min nu(Z_pair)', best, flush=True)
    return nu, res, nb

def kind(V, nb, x):
    if V[x][0] == 'c': return 'clause'
    if len(nb[x]) == 3: return 'attachment'
    if any(len(nb[y]) == 3 for y in nb[x].values()): return 'next_to_attachment'
    return 'cycle'

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); st = Counter()
    for t in range(int(sys.argv[2])):
        nvar = 3; m = rng.randint(1, 4) if len(sys.argv) <= 3 else int(sys.argv[3])
        clauses = [tuple((v + 1) * rng.choice([1, -1]) for v in rng.sample(range(nvar), 3)) for _ in range(m)]
        V, E = build(nvar, clauses); nu, res, nb = good_cells(V, E); s = sat(nvar, clauses)
        for x, g in res.items(): st[(kind(V, nb, x), 'good' if g else 'bad')] += 1
        st['instances'] += 1; st['sat'] += s
        print(t, dict(sorted(st.items(), key=str)), flush=True)
    print(dict(sorted(st.items(), key=str)))
