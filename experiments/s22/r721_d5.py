# Round 721: d = 5 census check of Lemma F via R155 propagation. Cells 0..9, a-groups {2g, 2g+1}. b- and c-values =
# partial matchings avoiding group mates. b-matchings are taken up to the symmetry group (group permutations and
# swaps inside groups); c-matchings range over all (no pair shared with the b-matching: linearity). Keep connected
# supports without a perfect induced matching (2-SAT) and check that no case assignment survives propagation
# (r707_prop2.alive_case): then the support is not full over any field. If a case survives, test tightness and
# report (potential counterexample to Lemma F / C707). Usage: r721_d5.py NC chunk nchunks
import sys, itertools, time
from collections import Counter
import networkx as nx
from r683_pim import twosat
from r707_prop2 import alive_case
from r666_lin import tight_lp
NC = int(sys.argv[1]); D = NC // 2; chunk, nch = int(sys.argv[2]), int(sys.argv[3])
grp = lambda x: x // 2
def matchings(pts):
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    for m in matchings(rest): yield m
    for i, b in enumerate(rest):
        if grp(a) != grp(b):
            for m in matchings(rest[:i] + rest[i + 1:]): yield [(a, b)] + m
Ms = [frozenset(frozenset(e) for e in m) for m in matchings(list(range(NC)))]
syms = []
for perm in itertools.permutations(range(D)):
    for sw in itertools.product((0, 1), repeat=D):
        syms.append([2 * perm[x // 2] + ((x % 2) ^ sw[x // 2]) for x in range(NC)])
reps = []; seen = set()
for m in Ms:
    if m in seen: continue
    orb = {frozenset(frozenset(s[v] for v in e) for e in m) for s in syms}
    seen |= orb; reps.append(m)
def labels(m):
    lab = {}; v = 0
    for e in m:
        a, b = tuple(e); lab[a] = lab[b] = v; v += 1
    for x in range(NC):
        if x not in lab: lab[x] = v; v += 1
    return lab
print('matchings', len(Ms), 'b-orbit representatives', len(reps), flush=True)
st = Counter(); t0 = time.time()
for ri, mb in enumerate(reps):
    if ri % nch != chunk: continue
    lb = labels(mb)
    for mc in Ms:
        if mb & mc: continue
        lc = labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(NC)]
        G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
        if not nx.is_connected(G): continue
        st['connected linear'] += 1
        if twosat(H, D): continue
        st['no PIM'] += 1
        if alive_case(H):
            st['ALIVE without PIM'] += 1
            tg = tight_lp(H); st[('ALIVE', 'tight', tg)] += 1
            print('ALIVE', H, 'tight', tg, flush=True)
    print('rep', ri, dict(st), '%.0fs' % (time.time() - t0), flush=True)
print('DONE chunk', chunk, dict(st))
