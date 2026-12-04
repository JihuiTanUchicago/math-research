# Round 819: structured enumeration for the leg-split bound (see r819_split.py). Each variable cycle chooses a parity
# (one of its two perfect edge covers) and its cells go to the chosen edge slices; each clause cell chooses one of its
# three values; optionally each attachment cell may instead go to its link value (shared with a clause cell).
import sys, itertools, time, random
from r814_ess import nu_ind
from r644_sat import build, support
def structured(nv, cl, attach_free, sample=None, seed=819):
    V, E = build(nv, cl); cells = support(V, E)
    cyc = {}
    for i, v in enumerate(V):
        if v[0] == 'v': cyc.setdefault(v[1], []).append(i)
    clauses = [i for i, v in enumerate(V) if v[0] == 'c']
    # edges of cycle: consecutive cells share a value; edge index e between pos j and j+1
    def shared(i, j):
        return [f for f in range(3) if cells[i][f] == cells[j][f]][0]
    attach = [i for i, c in enumerate(cells) if V[i][0] == 'v' and all(c[f][0] == 'e' for f in range(3))]
    combos_cyc = list(itertools.product(range(2), repeat=len(cyc)))
    combos_cl = list(itertools.product(range(3), repeat=len(clauses)))
    combos_at = list(itertools.product(range(2), repeat=len(attach))) if attach_free else [tuple([0] * len(attach))]
    allc = list(itertools.product(combos_cyc, combos_cl, combos_at))
    if sample and len(allc) > sample: allc = random.Random(seed).sample(allc, sample)
    best = None
    for pc, cc, ac in allc:
        leg = {}
        for x, (k, idx) in zip(pc, cyc.items()):
            L = len(idx)
            for j in range(L):
                # pair positions (j, j+1) with j = k mod 2: cell idx[j] goes to edge (j, j+1) if j%2==k else edge (j-1, j)
                if j % 2 == k: leg[idx[j]] = shared(idx[j], idx[(j + 1) % L])
                else: leg[idx[j]] = shared(idx[j - 1], idx[j])
        for c, f in zip(clauses, cc): leg[c] = f
        for a, flag in zip(attach, ac):
            if flag:
                leg[a] = next(f for f in range(3) if any(cells[a][f] == cells[z][f] for z in clauses))
        b = sum(nu_ind([cells[i] for i in range(len(cells)) if leg[i] == l]) for l in range(3))
        if best is None or b < best[0]: best = (b, pc, cc, ac)
    return len(cells), nu_ind(cells), best[0], len(allc)
for name, nv, cl, af, smp in [('1 clause', 3, [(1, 2, 3)], 1, None), ('2 clauses', 3, [(1, 2, 3), (-1, -2, -3)], 1, None),
                              ('unsat 8', 3, [tuple(s * (i + 1) for s, i in zip(sg, range(3))) for sg in itertools.product([1, -1], repeat=3)], 0, 3000)]:
    t0 = time.time(); n, nu, b, tried = structured(nv, cl, af, smp)
    print(name, 'cells', n, 'nu_ind', nu, 'min structured leg-split bound', b, 'assignments', tried, round(time.time() - t0), 's', flush=True)
