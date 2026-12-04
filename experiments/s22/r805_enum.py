# Round 805: exhaustive classification of tight connected d = 4 supports (two cells per a-value, every b- and c-value
# in at most two cells, no two cells agreeing in two coordinates) with nu_ind = 2, up to isomorphism.
import sys, itertools, time
sys.argv = ['x', '4', '0', '1']
exec(open('r759_patK.py').read().split('st = Counter()')[0])
exec(open('r805_iso.py').read().split('segre = ')[0].split('sup = ')[0] + open('r805_iso.py').read().split('return best')[0].split('def canon')[1].join(['def canon', 'return best']) if False else '')
exec('\n'.join(open('r805_iso.py').read().split('\n')[2:18]).replace("sup = [eval(l[:l.rfind(']') + 1]) for l in open('r799_supports.txt').read().splitlines() if l.strip()]", ''))
cells = list(range(8)); grp_ = lambda x: x // 2
def matchings(pts):
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    yield from ([m] for m in [])
    for m in matchings(rest): yield m            # a unmatched
    for b in rest:
        if grp_(b) == grp_(a): continue
        r2 = [x for x in rest if x != b]
        for m in matchings(r2): yield [(a, b)] + m
M = list(matchings(cells)); print('matchings', len(M), flush=True)
def labels_(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in cells:
        if x not in lab: lab[x] = v; v += 1
    return lab
types = {}; t0 = time.time(); cnt = 0; seen = set()
for i, mb in enumerate(M):
    sb = set(map(frozenset, mb)); lb = labels_(mb)
    for mc in M:
        if sb & set(map(frozenset, mc)): continue
        lc = labels_(mc); H = [(grp_(x), lb[x], lc[x]) for x in cells]
        key = tuple(sorted(H))
        if key in seen: continue
        seen.add(key)
        if not connected(H) or not tight_lp(H) or nu_ind(H) != 2: continue
        cnt += 1
        c = canon(H)
        if c not in types: types[c] = H; print('NEW TYPE', len(types), H, len(set(x[1] for x in H)), len(set(x[2] for x in H)), flush=True)
    if i % 100 == 0: print('progress', i, '/', len(M), 'candidates', cnt, 'types', len(types), round(time.time() - t0), flush=True)
print('DONE candidates', cnt, 'types', len(types), flush=True)
