"""Round 504: orbit representatives of the 10,795 superspaces of the base K1 + K1' (K1 = <24,36>, the dim-2 killer rep of A) in A + A
under G = (Stab_A(K1) x Stab_A(K1)) x| swap. Full Stab(A) by backtracking (|Stab(A)| = 120960), filtered to elements fixing K1;
a generating set of 30 random elements per side plus the swap. Using fewer generators can only split orbits (still a cover)."""
import json, random, time, itertools
from r488 import rref
from r492_stab import stabilizer, act_form
from r492_split6 import reps
A = [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)]
t0 = time.time(); St = stabilizer(A); print('|Stab(A)| =', len(St), f'{time.time()-t0:.0f}s', flush=True)
K1 = sorted(rref(reps['166656']['2'][0]))
fix = [g for g in St if sorted(rref([act_form(c, g) for c in K1])) == K1]
print('|Stab_A(K1)| =', len(fix), '(expected 120960/21 =', 120960 // 21, ')', flush=True)
rng = random.Random(0); gens1 = rng.sample(fix, 30)
def act(v, g, side):           # act on 12-bit form v with g on one block
    lo, hi = v & 63, v >> 6
    if side == 0: lo = act_form(lo, g)
    else: hi = act_form(hi, g)
    return lo | (hi << 6)
def swap(v): return (v >> 6) | ((v & 63) << 6)
base = rref(K1 + [k << 6 for k in K1])
pivots = {r.bit_length() - 1 for r in base}; cc = [i for i in range(12) if i not in pivots]
vecs = [sum(1 << cc[i] for i in range(len(cc)) if c >> i & 1) for c in range(1, 1 << len(cc))]
supers = set()
for i1 in range(len(vecs)):
    for i2 in range(i1 + 1, len(vecs)):
        supers.add(tuple(sorted(rref(base + [vecs[i1], vecs[i2]]))))
print('superspaces', len(supers), flush=True)
maps = [lambda v, g=g: act(v, g, 0) for g in gens1] + [lambda v, g=g: act(v, g, 1) for g in gens1] + [swap]
left = set(supers); reps_out = []
while left:
    K0 = left.pop(); reps_out.append(list(K0)); front = [K0]
    while front:
        K = front.pop()
        for f in maps:
            K2 = tuple(sorted(rref([f(v) for v in K])))
            assert K2 in supers or K2 in set(map(tuple, reps_out)) or K2 not in left
            if K2 in left: left.discard(K2); front.append(K2)
print('orbit representatives', len(reps_out), f'{time.time()-t0:.0f}s', flush=True)
json.dump(reps_out, open('r504_AA22_reps.json', 'w'))
