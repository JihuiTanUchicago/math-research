"""Round 541: gap check for the Blaeser et al. vertex-cover gadget (abstract hypergraph, no antichain labels needed for VC).
bom-SAT from random 3-SAT via copy cycles; gadget per variable = 18-cycle of literal nodes with alternating polarity, each cycle edge
plus a private free node; clause edges on used literal nodes (2-clauses get a private free node). Check 9n + minUnsat/3 <= VC <= 9n + minUnsat."""
import itertools, random, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def bom(clauses, nv):
    occ = {v: [] for v in range(1, nv + 1)}; new3 = []; cnt = 0; copy = {}
    for ci, C in enumerate(clauses):
        nc = []
        for lit in C:
            cnt += 1; copy[cnt] = abs(lit); occ[abs(lit)].append(cnt); nc.append(cnt if lit > 0 else -cnt)
        new3.append(nc)
    two = []
    for v, cs in occ.items():
        if len(cs) == 1: continue  # unused variables with one occurrence: no cycle needed (still each copy occurs <=3 times)
        for i in range(len(cs)): two.append([cs[i], -cs[(i + 1) % len(cs)]])
    return new3, two, cnt
def build(new3, two, n):
    edges = []; node = 0
    lit_nodes = {}
    for k in range(1, n + 1):
        cyc = list(range(node, node + 18)); node += 18          # polarity: even index positive, odd negative
        for i in range(18):
            edges.append((cyc[i], cyc[(i + 1) % 18], node)); node += 1
        lit_nodes[k] = {True: [cyc[0], cyc[2], cyc[4]], False: [cyc[1], cyc[3], cyc[5]]}
    used = {k: 0 for k in range(1, n + 1)}
    def take(lit):
        k = abs(lit); i = used[k]; used[k] += 1; return lit_nodes[k][lit > 0][i]
    for C in new3: edges.append(tuple(take(l) for l in C))
    for C in two: edges.append((take(C[0]), take(C[1]), node)); node += 1
    return edges, node
def vc(edges, N):
    for s in range(0, N + 1):
        pool = IDPool(start_from=N + 1)
        cl = [[e + 1 for e in E] for E in edges] + CardEnc.atmost(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
        sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete()
        if r: return s
def lo_vc(edges, N, start):
    s = start
    while True:
        pool = IDPool(start_from=N + 1)
        cl = [[e + 1 for e in E] for E in edges] + CardEnc.atmost(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
        sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete()
        if r: return s
        s += 1
def min_unsat(cls, nv):
    from pysat.examples.rc2 import RC2
    from pysat.formula import WCNF
    w = WCNF()
    for C in cls: w.append(C, weight=1)
    r = RC2(w); r.compute(); c = r.cost; r.delete(); return c
rng = random.Random(int(sys.argv[1])); ok = 0
for trial in range(int(sys.argv[2])):
    nv = rng.randint(3, 5); k = rng.randint(0, 2)
    cl = [[s1 * 1, s2 * 2, s3 * 3] for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    rng.shuffle(cl); cl = cl[:8 - k]
    cl += [[rng.choice([1, -1]) * v for v in rng.sample(range(1, nv + 1), 3)] for _ in range(rng.randint(0, 3))]
    new3, two, n = bom(cl, nv)
    mu = min_unsat(new3 + two, n)
    E, N = build(new3, two, n)
    v = lo_vc(E, N, 9 * n)
    good = 9 * n + mu / 3 <= v <= 9 * n + mu; ok += good
    print(f'nv={nv} m={len(cl)} n={n} minUnsat(bom)={mu} minUnsat(orig)={min_unsat(cl, nv)} VC={v} 9n={9*n} {"OK" if good else "FAIL"}', flush=True)
print('ok', ok)
