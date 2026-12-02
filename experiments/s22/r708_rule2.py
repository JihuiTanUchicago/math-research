# Round 708: from a propagation-consistent case assignment (R155 rules), can a perfect induced matching be read off?
# Rule: choose an SDR i_p of the supports S_p and in each group a cell x_p whose b[i_p] and c[i_p] are not forced
# zero after propagation. Questions per surviving assignment: does SOME choice give a PIM? does EVERY choice?
import sys, random, time, itertools
from collections import Counter
import networkx as nx
from r683_pim import twosat
from r666_lin import tight_lp
from r707_prop2 import propagate, Contra, hall_ok
def is_pim(H, I):
    for x, y in itertools.combinations(I, 2):
        if any(x[f] == y[f] for f in range(3)): return False
    vals = [set(x[f] for x in I) for f in range(3)]
    return not any(all(z[f] in vals[f] for f in range(3)) for z in H if z not in I)
def all_alive(H, cap=200):
    d = 1 + max(x[0] for x in H)
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    O = [None] * d; out = []
    def rec(p):
        if len(out) >= cap: return
        if p == d:
            out.append((list(O), propagate(H, O))); return
        for o in opts:
            if p == 0 and min(o[0]) != 0: continue
            O[p] = o
            if hall_ok([q[0] if q else None for q in O]):
                try: propagate(H, O); rec(p + 1)
                except Contra: pass
            O[p] = None
    rec(0); return out
def choices(H, O, st):
    d = len(O); G = [[x for x in H if x[0] == p] for p in range(d)]
    for perm in itertools.permutations(range(d)):
        if not all(perm[p] in O[p][0] for p in range(d)): continue
        opts = []
        for p in range(d):
            i = perm[p]
            opts.append([x for x in G[p] if st.get(('b', x[1], i)) != 0 and st.get(('c', x[2], i)) != 0])
        for I in itertools.product(*opts): yield list(I)
if __name__ == '__main__':
    d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
    grp = lambda x: x // 2
    def rand_matching():
        pts = list(range(n)); rng.shuffle(pts); m = []
        while len(pts) >= 2:
            a = pts.pop()
            if rng.random() < 0.6:
                cand = [b for b in pts if grp(b) != grp(a)]
                if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
        return m
    def labels(m):
        lab = {}; v = 0
        for a, b in m: lab[a] = lab[b] = v; v += 1
        for x in range(n):
            if x not in lab: lab[x] = v; v += 1
        return lab
    st = Counter(); t0 = time.time()
    while time.time() - t0 < T:
        mb, mc = rand_matching(), rand_matching()
        if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
        lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
        G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
        if not nx.is_connected(G) or not tight_lp(H) or not twosat(H, d): continue
        for O, s in all_alive(H):
            k2 = sum(len(o[0]) == 2 for o in O)
            res = [is_pim(H, I) for I in choices(H, O, s)]
            st[('rank-2 groups', k2, 'some', any(res), 'every', all(res) and bool(res))] += 1
        st['supports'] += 1
    print('d', d, 'STATS', dict(st))
