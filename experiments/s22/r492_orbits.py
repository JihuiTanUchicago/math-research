import time, sys, itertools, json
import r488
r488.N = 6
from r488 import subspaces, is_killer, rref, substitute
from r492_stab import random_stab_elements, act_form
REPS = {'166656': [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], '357120': [(0,4,5),(1,2,3)]}
res = {}
for name, T in REPS.items():
    t0 = time.time(); Tb = {sum(1 << a for a in m) for m in T}
    gens = random_stab_elements(T, 12, seed=1)
    for g in gens:   # check: g preserves T as a polynomial of E
        img = [sum(((g[i] >> j) & 1) << i for i in range(6)) for j in range(6)]
        assert substitute(Tb, img) == Tb
    res[name] = {}
    for d in (2, 3, 4):
        ks = [tuple(sorted(rref(K))) for K in subspaces(list(range(6)), d) if is_killer(Tb, K)[0]]
        left = set(ks); reps = []
        while left:
            K0 = left.pop(); reps.append(K0); front = [K0]
            while front:
                K = front.pop()
                for g in gens:
                    K2 = tuple(sorted(rref([act_form(c, g) for c in K])))
                    assert K2 in left or K2 in set(reps) or True
                    if K2 in left: left.discard(K2); front.append(K2)
        res[name][d] = reps
        print(name, 'dim', d, 'killers', len(ks), 'orbit reps under <12 random stabilizer elements>:', len(reps), f'{time.time()-t0:.1f}s', flush=True)
json.dump({n: {d: [list(K) for K in v] for d, v in r.items()} for n, r in res.items()}, open('r492_killer_reps.json', 'w'))
