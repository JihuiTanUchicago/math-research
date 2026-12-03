# Round 769: relaxed-inducedness Lemma F test. Random tight connected two-cell-group supports Z (d groups); for each
# pair {p, q} form Z' (merge a-values p, q; d - 1 a-values). If Z' has a full restriction over F2 (Q_F2(Z') = d - 1),
# check the relaxed PIM: Z - G_p or Z - G_q has a PIM (equivalently an induced matching of Z of size d - 1 missing p
# or q).
import sys, random, time, itertools
from collections import Counter
from r698_pure import model
from r666_lin import tight_lp
exec(open('r759_patK.py').read().split('def nu_ind')[0])
def pim(H, groups):
    G = [[x for x in H if x[0] == g] for g in groups]
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < len(groups) or len({x[2] for x in pick}) < len(groups): continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[0] in groups and x[1] in Bs and x[2] in Cs for x in H): continue
        return True
    return False
def relab(H):
    m = [{}, {}, {}]
    out = []
    for x in H:
        y = []
        for f in range(3):
            if x[f] not in m[f]: m[f][x[f]] = len(m[f])
            y.append(m[f][x[f]])
        out.append(tuple(y))
    return out, [len(mm) for mm in m]
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    for p, q in itertools.combinations(range(d), 2):
        Hm = [((p if x[0] == q else x[0]), x[1], x[2]) for x in H]
        Hr, dims = relab(Hm)
        full = model(dims, Hr, d - 1) is not None
        if not full: st['merged not full over F2'] += 1; continue
        rel = pim(H, [g for g in range(d) if g != p]) or pim(H, [g for g in range(d) if g != q])
        st[('merged full', 'relaxed PIM', rel)] += 1
        if not rel:
            dels = [g for g in range(d) if g not in (p, q) and pim(H, [h for h in range(d) if h != g])]
            adj = [g for g in dels if any(x[0] == g and y[0] in (p, q) and (x[1] == y[1] or x[2] == y[2]) for x in H for y in H)]
            st[('no relaxed PIM', 'deletable outside pair', len(dels), 'adjacent to pair', len(adj))] += 1
    if len(seen) % 2000 == 0: print('PROGRESS', len(seen), dict(st), round(time.time() - t0), flush=True)
print('d', d, 'supports', len(seen)); print(dict(st))
