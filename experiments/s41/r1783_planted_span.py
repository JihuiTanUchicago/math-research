"""Round 1783 (R823): spanning test C1525e on planted deep trees (beta free) of r1781_cycleL.py. For each member: corank of N, all directed cycles of
length 3 to 6, their full pendant-tree vectors (uniform rule), membership in the left kernel, and the rank deficit corank - rank(tree vectors).
Usage: python3 r1783_planted_span.py D L shapes members seed"""
import sys
import random
import runpy

D, L, shapes, members, seed = (int(a) for a in sys.argv[1:6])
sys.argv = ["r1781_cycleL.py", str(D), str(L), "0", "0", "0"]
g = runpy.run_path("/home/claude/math-research/experiments/s41/r1781_cycleL.py")
solve, rows_of, apply, rank = g["solve"], g["rows_of"], g["apply"], g["rank"]
rng = random.Random(seed)


def sample(piv, free):
    val = 0
    for w in free:
        if rng.random() < 0.5:
            val |= 1 << w
    for h, (pm, pr) in piv.items():
        if pr ^ (bin(pm & val & ~(1 << h)).count("1") & 1):
            val |= 1 << h
    return val


def rank_masks(vs):
    pv = {}; rk = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in pv:
                v ^= pv[h]
            else:
                pv[h] = v; rk += 1; break
    return rk


st = {}
def inc(k, n=1):
    st[k] = st.get(k, 0) + n


def tree_vec(cyc, R, Rs, out, inn, idx):
    Cs = set(cyc)
    S = []
    for u in R:
        if u in Cs:
            continue
        ins = [c for c in cyc if u in out[c]]
        if len(ins) == 1 and not any(c in out[u] for c in cyc) and (u ^ ins[0]) not in Rs:
            S.append(u)
    T = [list(cyc), S]
    depth = 1
    while T[-1] and len(T) < 12:
        k = len(T)
        E = set(q for lv in T for q in lv)
        ear = set(q for lv in T[:k - 1] for q in lv)
        prev = set(T[k - 1])
        Tk = []
        for v in R:
            if v in E:
                continue
            hp = [q for q in inn[v] if q in prev]
            if len(hp) != 1:
                continue
            if any(v in out[c] or c in out[v] for c in cyc):
                continue
            if any(q in E for q in out[v]) or any(q in ear for q in inn[v]):
                continue
            if (v ^ hp[0]) not in Rs:
                Tk.append(v)
        T.append(Tk)
        if Tk:
            depth = k
    m = 0
    for lv in T:
        for q in lv:
            m |= 1 << idx[q]
    return m, depth


def process(val):
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R = [u for u in range(1 << D) if rank(M[u]) <= 2]
    Rs = set(R); idx = {u: i for i, u in enumerate(R)}
    B = lambda a, b: apply(M[a], b)
    out = {u: [v for v in R if v != u and B(u, v) == u] for u in R}
    inn = {v: [] for v in R}
    for u in R:
        for v in out[u]:
            inn[v].append(u)
    Nr = []
    for u in R:
        m = 1 << idx[u]
        for v in out[u]:
            m |= 1 << idx[v]
        Nr.append(m)
    cork = len(R) - rank_masks(Nr)
    inc("members")
    if not cork:
        return
    inc("singular")
    cycles = []
    def dfs(path):
        cur = path[-1]
        if len(path) >= 3 and path[0] in out[cur]:
            cycles.append(list(path))
        if len(path) == 6:
            return
        for v in out[cur]:
            if v > path[0] and v not in path:
                dfs(path + [v])
    for s0 in R:
        dfs([s0])
    vecs = []
    for cyc in cycles:
        m, depth = tree_vec(cyc, R, Rs, out, inn, idx)
        acc = 0
        for i in range(len(R)):
            if (m >> i) & 1:
                acc ^= Nr[i]
        inc("cycles_L%d" % len(cyc)); inc("depth%d" % depth)
        if acc:
            inc("tree_not_in_left_kernel")
        vecs.append(m)
    deficit = cork - rank_masks(vecs)
    inc("deficit%d" % deficit); inc("corank%d" % cork)


for sh in range(shapes):
    par = {}; level = {j: 0 for j in range(L)}
    planted = list(range(L))
    for v in range(L, D):
        if rng.random() < 0.15:
            continue
        cand = planted[:]
        deep = max(level[q] for q in cand)
        if rng.random() < 0.6:
            cand = [q for q in cand if level[q] == deep] or cand
        p = rng.choice(cand)
        par[v] = p; level[v] = level[p] + 1; planted.append(v)
    cyc = [1 << j for j in range(L)]
    cons = []
    for j in range(L):
        cons.append(("eq", cyc[j], cyc[(j + 1) % L], cyc[j]))
        cons.append(("im", cyc[j], [cyc[j], cyc[j - 1]], 0))
    for v in sorted(par):
        p = par[v]; vv = 1 << v; pp = 1 << p
        cons += [("eq", pp, vv, pp), ("im", vv, [vv, pp], 0)]
        if level[v] >= 2:
            for q in planted:
                if q != v and level[q] <= level[v] - 2:
                    cons.append(("eq", vv, 1 << q, 0))
    sol = solve(cons)
    if sol is None:
        continue
    for m in range(members):
        process(sample(*sol))
print("D=%d L=%d" % (D, L), sorted(st.items()))
