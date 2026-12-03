# Round 759: pattern-level C642 test. P_r(Z): zero patterns of A (r x groups), B (r x b-values), C (r x c-values) with
# (A,B,C).T_Z = <r>: for each (k,l,m) the terms A[k,a]B[l,b]C[m,c] over cells: if k=l=m at least one nonzero; else
# never exactly one nonzero. Sound over every field. Question: tight Z, P_r(Z) satisfiable => nu_ind(Z) >= r ?
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
from r666_lin import tight_lp
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def rand_matching(p):
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < p:
            cand = [b for b in pts if grp(b) != grp(a)]
            if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
def connected(H):
    par = list(range(len(H)))
    def f(u):
        while par[u] != u: par[u] = par[par[u]]; u = par[u]
        return u
    for k in range(3):
        first = {}
        for i, x in enumerate(H):
            if x[k] in first: par[f(i)] = f(first[x[k]])
            else: first[x[k]] = i
    return len({f(i) for i in range(len(H))}) == 1
def nu_ind(H):
    best = 0
    for k in range(1, d + 1):
        found = False
        for S in itertools.combinations(H, k):
            if any(len({x[t] for x in S}) < k for t in range(3)): continue
            A = {x[0] for x in S}; B = {x[1] for x in S}; C = {x[2] for x in S}
            if any(x not in S and x[0] in A and x[1] in B and x[2] in C for x in H): continue
            found = True; break
        if found: best = k
        else: break
    return best
def patsat(H, r, R=None):
    na = 1 + max(x[0] for x in H); nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H)
    cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    A = [[new() for _ in range(na)] for _ in range(r)]; B = [[new() for _ in range(nb)] for _ in range(r)]; C = [[new() for _ in range(nc)] for _ in range(r)]
    cl = []
    for k, l, m in itertools.product(range(r), repeat=3):
        ts = []
        for x in H:
            t = new(); a, b, c = A[k][x[0]], B[l][x[1]], C[m][x[2]]
            cl += [[-t, a], [-t, b], [-t, c], [t, -a, -b, -c]]; ts.append(t)
        if k == l == m: cl.append(ts)
        else:
            for t in ts: cl.append([-t] + [s for s in ts if s != t])
    if R is not None:
        for k, p in enumerate(R):
            for kk in range(r): cl.append([A[kk][p]] if kk == k else [-A[kk][p]])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    nu = nu_ind(H)
    if nu >= d: continue
    r = nu + 1
    s = any(patsat(H, r, R) for R in itertools.permutations(range(d), r))
    st[('nu_ind', nu, 'P_{nu+1} with normalized A satisfiable', s)] += 1
    if s and shown < 3: shown += 1; print('SAT', H, 'nu', nu, flush=True)
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
