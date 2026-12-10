"""Round 1786 (R826): planted check of the in-neighbour lemma. (a) Planted L-cycles (L = 4, 5, 6) with random pendant trees (beta free, r1781_cycleL.py shapes):
count the nonzero in-neighbours of each cycle node. (b) Planted shared node: a second predecessor q2 = c_(L-1) + c_0 of c_0 is forced to have an arc to c_0
(B(q2, c_0) = q2) and rank <= 2 is tested; by R826 q2 lies in span(C) off C, so it is never in R_2 for L >= 4.
Usage: python3 r1786_planted_indeg.py D L shapes members seed"""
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


st = {}
def inc(k, n=1):
    st[k] = st.get(k, 0) + n


cyc = [1 << j for j in range(L)]
base = []
for j in range(L):
    base.append(("eq", cyc[j], cyc[(j + 1) % L], cyc[j]))
    base.append(("im", cyc[j], [cyc[j], cyc[j - 1]], 0))
for sh in range(shapes):
    par = {}; level = {j: 0 for j in range(L)}; planted = list(range(L))
    for v in range(L, D):
        if rng.random() < 0.15:
            continue
        cand = planted[:]
        deep = max(level[q] for q in cand)
        if rng.random() < 0.6:
            cand = [q for q in cand if level[q] == deep] or cand
        p = rng.choice(cand)
        par[v] = p; level[v] = level[p] + 1; planted.append(v)
    cons = list(base)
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
        val = sample(*sol)
        M = {u: rows_of(val, u) for u in range(1 << D)}
        R2 = {u for u in range(1, 1 << D) if rank(M[u]) <= 2}
        if not all(c in R2 for c in cyc):
            continue
        inc("members")
        for j in range(L):
            ins = [u for u in R2 if u != cyc[j] and apply(M[u], cyc[j]) == u]
            inc("cycle_nodes"); inc("in_count_%d" % len(ins))
# (b) forced second predecessor
q2 = cyc[L - 1] ^ cyc[0]
sol = solve(base + [("eq", q2, cyc[0], q2)])
if sol is None:
    inc("forced_second_predecessor_system_inconsistent")
else:
    for m in range(members * 20):
        val = sample(*sol)
        M = {u: rows_of(val, u) for u in [q2] + cyc}
        if all(rank(M[c]) <= 2 for c in cyc):
            inc("forced_members"); inc("forced_q2_in_R2", rank(M[q2]) <= 2)
print("D=%d L=%d" % (D, L), sorted(st.items()))
