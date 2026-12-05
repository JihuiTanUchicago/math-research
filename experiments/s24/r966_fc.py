# Round 966: exact tests over F_p of Q(T_G) <= nu(G) on random 3-colourable factor-critical graphs (odd cycle + odd
# ears) and on disjoint unions of two such graphs (additivity test). Uses the decomposition SAT model of r963_gfp.py.
import sys, random, itertools, time
exec(open('r963_gfp.py').read().split("if __name__ == '__main__':")[0])
def three_colouring(n, edges):
    for col in itertools.product((1, 2, 3), repeat=n):
        if all(col[u] != col[v] for u, v in edges): return {i: col[i] for i in range(n)}
    return None
def random_fc(rng, nmax):
    L = rng.choice([3, 5]); n = L; edges = [(i, (i + 1) % L) for i in range(L)]
    while n < nmax:
        k = rng.choice([0, 2]) if n + 2 <= nmax else 0   # interior vertices of the ear (even), ear has k+1 edges
        a, b = rng.sample(range(n), 2) if k == 0 else (rng.randrange(n), rng.randrange(n))
        if k == 0:
            if (a, b) in edges or (b, a) in edges: break
            edges.append((a, b)); 
            if rng.random() < 0.5: break
            continue
        path = [a] + list(range(n, n + k)) + [b]; n += k
        edges += [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    edges = list({tuple(sorted(e)) for e in edges if e[0] != e[1]})
    return n, edges
p = int(sys.argv[1]); seed = int(sys.argv[2]); N = int(sys.argv[3]); TL = float(sys.argv[4]); TOT = float(sys.argv[5])
rng = random.Random(seed); T0 = time.time(); st = {}
while time.time() - T0 < TOT and sum(st.values()) < N:
    mode = rng.random() < 0.5
    if mode:
        n, E = random_fc(rng, 7)
    else:
        n1, E1 = random_fc(rng, 5); n2, E2 = random_fc(rng, 5)
        n = n1 + n2; E = E1 + [(u + n1, v + n1) for u, v in E2]
    col = three_colouring(n, E)
    if col is None: st['not 3-colourable'] = st.get('not 3-colourable', 0) + 1; continue
    nu = max(k for k in range(n // 2 + 1) if any(len({x for e in S for x in e}) == 2 * k for S in itertools.combinations(E, k)))
    ok, t, _ = solve(p, nu + 1, col, E, TL)
    key = ('single' if mode else 'union', ok); st[key] = st.get(key, 0) + 1
    if ok: print('COUNTEREXAMPLE', n, E, col, flush=True)
    print(('single' if mode else 'union'), 'n', n, 'edges', len(E), 'nu', nu, 'Q>=nu+1:', ok, round(t, 1), flush=True)
print('STATS', st, round(time.time() - T0))
