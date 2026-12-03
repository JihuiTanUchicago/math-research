# Round 751: test the potential obstruction to V3 (owner chain p -> p' -> q').
import itertools
from r725_red import reduced_model
# indices i=0 (p), j=1 (p'), k=2 (q'); b labels: bx=0, by=1, bx2=2, bu=3, bu2=4; c labels: cx=0, cy=1, cy2=2, cx2=3
H = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 2, 3), (2, 3, 0), (2, 4, 2)]
d = 3
r = reduced_model(H, want_z=True)
opts = r[1] if r else None
import itertools as it
opts = [(frozenset(s), '') for s in it.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
kidx = lambda S, f='': next(k for k, o in enumerate(opts) if o == (frozenset(S), f))
fix = {0: kidx([0, 1]), 1: kidx([1, 2]), 2: kidx([2], 'b')}
za = {}
for i in range(d):
    za[('b', 0, i)] = (i == 1); za[('c', 0, i)] = (i == 1)          # x on <e_j>,<e_j>
    za[('b', 1, i)] = (i == 0); za[('c', 1, i)] = (i == 0)          # y on <e_i>
    za[('c', 2, i)] = (i in (1, 2))                                # c_y' on {j, k}
res = reduced_model(H, fix=fix, zassign=za, want_z=True)
print('configuration realizable by the four rules:', res is not None)
if res:
    cs, op, z, sdr = res; print('sdr', sdr, 'b_x2', [i for i in range(d) if z[('b', 2, i)]], 'c_x2', [i for i in range(d) if z[('c', 3, i)]])
# PIM of this support?
def pim(H, d):
    G = [[x for x in H if x[0] == g] for g in range(d)]
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        return pick
print('PIM', pim(H, d))
G = [[x for x in H if x[0] == g] for g in range(d)]
allp = []
for pick in itertools.product(*G):
    if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
    Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
    if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
    allp.append(pick)
print('all PIMs', allp)
