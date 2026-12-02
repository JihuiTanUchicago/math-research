# Round 710: (A) rank reduction at the propagation level: on random connected tight all-pairs supports, compare
# 'some consistent case assignment' with 'some consistent ALL-RANK-1 assignment'. (B) in all-rank-1 consistent
# assignments, check the lemma: possible cells (b[i_p], c[i_p] not forced zero) never form a surround conflict, and
# shared b-values (c-values) between possible cells occur only between type-c (type-b) groups.
import sys, random, time, itertools
from collections import Counter
import networkx as nx
from r683_pim import twosat
from r666_lin import tight_lp
from r707_prop2 import propagate, Contra, hall_ok, alive_case
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def rand_matching():
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < 0.7:
            cand = [b for b in pts if grp(b) != grp(a)]
            if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
def rank1_assignments(H):
    opts = [(frozenset([i]), f) for i in range(d) for f in 'bc']
    O = [None] * d; out = []
    def rec(p):
        if p == d: out.append((list(O), propagate(H, O))); return
        for o in opts:
            if p == 0 and min(o[0]) != 0: continue
            if any(q and q[0] == o[0] for q in O[:p]): continue
            O[p] = o
            try: propagate(H, O); rec(p + 1)
            except Contra: pass
            O[p] = None
    rec(0); return out
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(), rand_matching()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    Gr = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
    if not nx.is_connected(Gr) or not tight_lp(H): continue
    R1 = rank1_assignments(H); al = alive_case(H)
    st[('consistent', al, 'consistent rank-1', bool(R1), 'PIM', twosat(H, d))] += 1
    for O, s in R1:
        ip = [min(o[0]) for o in O]; ty = [o[1] for o in O]
        poss = [x for x in H if s.get(('b', x[1], ip[x[0]])) != 0 and s.get(('c', x[2], ip[x[0]])) != 0]
        for x, z in itertools.combinations(poss, 2):
            if x[0] == z[0]: continue
            if x[1] == z[1]: st[('b-share types', ''.join(sorted(ty[x[0]] + ty[z[0]])))] += 1
            if x[2] == z[2]: st[('c-share types', ''.join(sorted(ty[x[0]] + ty[z[0]])))] += 1
        for y in H:
            bp = next((z for z in H if z != y and z[1] == y[1]), None); cp = next((z for z in H if z != y and z[2] == y[2]), None)
            if bp in poss and cp in poss and bp[0] != cp[0]: st['surround conflict among possible cells'] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
