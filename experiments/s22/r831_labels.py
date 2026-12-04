# Round 831: machine check of Lemmas 1 and 2 of proofs/NU_IND_NP_HARD_CLAUDE.md on random 3-CNF formulas.
# Lemma 1: greedy colouring of each variable cycle with prescribed free colours at attachments (pairs at attachments,
# paths of >= 3 edges between them coloured greedily); check properness and the attachment conditions.
# Lemma 2: labels (free cycle-edge variables = random large integers, dependent edge g_1 per clause, clause-edge and
# private labels as in the note); check every cell sums to zero and labels are injective in each coordinate.
import random, sys
def instance(rng):
    nvar = rng.randint(3, 7); m = rng.randint(1, 3 * nvar)
    return nvar, [tuple((v + 1) * rng.choice([1, -1]) for v in rng.sample(range(nvar), 3)) for _ in range(m)]
def greedy_cycle(L, req, rng):
    # req: position -> forbidden colour r; returns col[i] for edge e_i = (v_i, v_{i+1})
    col = [0] * L; att = sorted(req)
    for p in att:
        a, b = [c for c in (1, 2, 3) if c != req[p]]
        if rng.random() < 0.5: a, b = b, a
        col[(p - 1) % L] = a; col[p] = b
    for idx, p in enumerate(att):
        q = att[(idx + 1) % len(att)] if len(att) > 1 else p + L
        d = (q - p) % L if len(att) > 1 else L
        # path edges e_p .. e_{p+d-1}; first and last fixed
        first, last = col[p], col[(p + d - 1) % L]
        for i in range(1, d - 1):
            prev = col[(p + i - 1) % L]
            choices = [c for c in (1, 2, 3) if c != prev and (i != d - 2 or c != last)]
            col[(p + i) % L] = choices[0]
    return col
def build(nvar, clauses, rng):
    occ = {x: [] for x in range(nvar)}
    for ci, cl in enumerate(clauses):
        for li, lit in enumerate(cl): occ[abs(lit) - 1].append((ci, li, lit > 0))
    V = []; E = []; attach = {}; att_pos = {}
    def nv(n): V.append(n); return len(V) - 1
    cyc_edges = {}
    for x in range(nvar):
        k = len(occ[x])
        if k == 0: continue
        L = 4 * k; cyc = [nv(('v', x, i)) for i in range(L)]; req = {}
        for j, (ci, li, pos) in enumerate(occ[x]):
            p = 4 * j + (1 if pos else 0); attach[(ci, li)] = cyc[p]; req[p] = li + 1
        col = greedy_cycle(L, req, rng)
        for i in range(L):
            E.append((cyc[i], cyc[(i + 1) % L], col[i]))
    for ci, cl in enumerate(clauses):
        c = nv(('c', ci))
        for li in range(3): E.append((c, attach[(ci, li)], li + 1))
    return V, E, attach
rng = random.Random(831); ok1 = ok2 = tot = 0
for t in range(int(sys.argv[1]) if len(sys.argv) > 1 else 300):
    nvar, cl = instance(rng)
    if any(len({abs(l) for l in c}) < 3 for c in cl): continue
    V, E, attach = build(nvar, cl, rng); tot += 1
    inc = {v: {} for v in range(len(V))}; good = True
    for eid, (u, v, c) in enumerate(E):
        for w in (u, v):
            if c in inc[w]: good = False
            inc[w][c] = eid
    atts = set(attach.values())
    for (ci, li), a in attach.items():
        cyc_cols = [E[e][2] for c, e in inc[a].items() if V[E[e][0]][0] == 'v' and V[E[e][1]][0] == 'v']
        if (li + 1) in cyc_cols or len(cyc_cols) != 2: good = False
    ok1 += good
    if not good: print('COLOURING FAILS', nvar, cl); continue
    # Lemma 2 labels
    isclause = lambda e: V[E[e][0]][0] == 'c' or V[E[e][1]][0] == 'c'
    lab = {}
    for e in range(len(E)):
        if not isclause(e): lab[('e', e)] = rng.randint(1, 10 ** 12)
    cyc_at = lambda a: [e for c, e in inc[a].items() if not isclause(e)]
    for ci in range(len(cl)):
        a = [attach[(ci, li)] for li in range(3)]
        g1, h1 = cyc_at(a[0])
        lab[('e', g1)] = -(lab[('e', h1)] + sum(lab[('e', e)] for i in (1, 2) for e in cyc_at(a[i])))
    for (ci, li), a in attach.items():
        ce = inc[a][li + 1]; lab[('e', ce)] = -sum(lab[('e', e)] for e in cyc_at(a))
    cells = []
    for v in range(len(V)):
        cell = []
        for f in (1, 2, 3):
            if f in inc[v]: cell.append(('e', inc[v][f]))
            else: cell.append(('p', v))
        others = [lab[x] for x in cell if x[0] == 'e']
        for x in cell:
            if x[0] == 'p': lab[x] = -sum(others)
        cells.append(cell)
    sums_ok = all(sum(lab[x] for x in cell) == 0 for cell in cells)
    inj_ok = all(len({lab[cell[f]] for cell in cells}) == len({cell[f] for cell in cells}) for f in range(3))
    good2 = sums_ok and inj_ok and all(sum(1 for c in cells if c[f] == val) <= 2 for f in range(3) for val in {c[f] for c in cells})
    ok2 += good2
    if not good2: print('LABELS FAIL', nvar, cl, sums_ok, inj_ok)
print('formulas', tot, 'Lemma 1 colouring ok', ok1, 'Lemma 2 labels ok', ok2)
