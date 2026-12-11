#!/usr/bin/env python3
"""Audit run 151 (R810, F390; MILESTONE_B Section 638). Independent of r1770_dirsum.py.
Normal forms over F2: B(e_i, e_i) = e_i, B(e_i, e_j) = B(e_j, e_i) arbitrary. For summands B1, B2 (dimensions 3, 4;
with 3-cycles, 4-cycles, two 3-cycles, or nonsingular) and their direct sum: R_2 = A + Bp + Mx as in R810, the
mixed-by-mixed block of N is the identity, in-neighbours of mixed nodes, corank over F2 additive, the set of all
simple directed cycles of the sum = cycles of B1 x {0} and {0} x cycles of B2, cycles pairwise disjoint.
Also the explicit form F390 (coefficient k:ij means coordinate k of B(e_i, e_j)).  Usage: python3 this.py [seed]"""
import random, sys, itertools
def table(d, bee):
    n = 1 << d; B = [[0]*n for _ in range(n)]
    for x in range(1, n):
        lo = (x & -x).bit_length() - 1; px = x & (x - 1)
        for y in range(1, n):
            ly = (y & -y).bit_length() - 1; py = y & (y - 1)
            B[x][y] = (B[x][py] ^ B[x][1 << ly]) if py else (B[px][y] ^ bee[lo][ly])
    return B
def rank_of(B, x):
    basis = []
    for v in B[x]:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)
def analyse(d, bee):
    n = 1 << d; B = table(d, bee); rk = [rank_of(B, x) for x in range(n)]
    R2 = [x for x in range(n) if rk[x] <= 2]
    rows = [sum(1 << j for j, y in enumerate(R2) if B[x][y] == x) for x in R2]
    r = 0; w = rows[:]
    for c in range(len(R2)):
        p = next((i for i in range(r, len(w)) if (w[i] >> c) & 1), None)
        if p is None: continue
        w[r], w[p] = w[p], w[r]
        for i in range(len(w)):
            if i != r and (w[i] >> c) & 1: w[i] ^= w[r]
        r += 1
    out = {x: [y for y in R2 if y and y != x and B[x][y] == x] for x in R2 if x}
    alive = set(out); ch = True
    while ch:
        ch = False
        for x in list(alive):
            if not any(y in alive for y in out[x]) or not any(x in out[u] for u in alive):
                alive.discard(x); ch = True
    cycles = []
    def dfs(path, used):
        for y in out[path[-1]]:
            if y == path[0] and len(path) >= 2: cycles.append(tuple(path))
            elif y in alive and y > path[0] and y not in used: dfs(path + [y], used | {y})
    for x in sorted(alive): dfs([x], {x})
    return dict(B=B, rk=rk, R2=R2, corank=len(R2) - r, cycles=cycles, out=out)
def rand_form(d, rng, p=0.5):
    bee = [[0]*d for _ in range(d)]
    for i in range(d):
        bee[i][i] = 1 << i
        for j in range(i + 1, d):
            bee[i][j] = bee[j][i] = sum(1 << k for k in range(d) if rng.random() < p)
    return bee
def dsum(d1, b1, d2, b2):
    d = d1 + d2; bee = [[0]*d for _ in range(d)]
    for i in range(d1):
        for j in range(d1): bee[i][j] = b1[i][j]
    for i in range(d2):
        for j in range(d2): bee[d1 + i][d1 + j] = b2[i][j] << d1
    return bee
def from_coeffs(d, s):
    bee = [[0]*d for _ in range(d)]
    for i in range(d): bee[i][i] = 1 << i
    for t in s.replace(' ', '').split(','):
        k, ij = t.split(':'); i, j = int(ij[0]), int(ij[1]); bee[i][j] ^= 1 << int(k); bee[j][i] ^= 1 << int(k)
    return bee
def check_sum(d1, b1, d2, b2, st):
    a1 = analyse(d1, b1); a2 = analyse(d2, b2); a = analyse(d1 + d2, dsum(d1, b1, d2, b2))
    m1 = (1 << d1) - 1; B = a['B']
    for z in range(1 << (d1 + d2)):            # rank additivity
        if a['rk'][z] != a1['rk'][z & m1] + a2['rk'][z >> d1]: st['rank'] += 1
    mixed = [z for z in a['R2'] if z & m1 and z >> d1]
    if any(a1['rk'][z & m1] != 1 or a2['rk'][z >> d1] != 1 for z in mixed): st['mixedrk'] += 1
    for z in mixed:                              # identity block and in-neighbours
        for z2 in mixed:
            if (B[z][z2] == z) != (z == z2): st['mixedblock'] += 1
        inn = sorted(u for u in a['R2'] if u and u != z and B[u][z] == u)
        if inn != sorted([z & m1, z & ~m1]): st['mixedin'] += 1
    if a['corank'] != a1['corank'] + a2['corank']: st['corank'] += 1
    cs = sorted(tuple(sorted(c)) for c in a['cycles'])
    ex = sorted([tuple(sorted(c)) for c in a1['cycles']] + [tuple(sorted(x << d1 for x in c)) for c in a2['cycles']])
    if cs != ex: st['cycles'] += 1
    if any(set(c) & set(c2) for c, c2 in itertools.combinations(cs, 2)): st['notdisjoint'] += 1
    lens = {len(c) for c in cs}
    if len(lens) >= 2: st['twolengths'] += 1
    st['sums'] += 1; st['coranks'][a['corank']] = st['coranks'].get(a['corank'], 0) + 1
    return a
def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 151)
    pool = {}                                    # (d, signature of cycle lengths) -> forms
    want = {(3, ()): 4, (3, (3,)): 4, (4, ()): 4, (4, (3,)): 4, (4, (4,)): 4, (4, (3, 3)): 3}
    tries = 0
    while any(len(pool.get(k, [])) < v for k, v in want.items()) and tries < 400000:
        tries += 1; d = rng.choice([3, 4, 4, 4]); bee = rand_form(d, rng, rng.choice([0.15, 0.3, 0.5]))
        a = analyse(d, bee); key = (d, tuple(sorted(len(c) for c in a['cycles'])))
        if key in want and len(pool.setdefault(key, [])) < want[key]: pool[key].append(bee)
    print('summand pool:', {k: len(v) for k, v in pool.items()}, 'after', tries, 'random forms')
    st = dict(sums=0, rank=0, mixedrk=0, mixedblock=0, mixedin=0, corank=0, cycles=0, notdisjoint=0, twolengths=0, coranks={})
    items = [(k[0], f) for k, v in pool.items() for f in v]
    for (d1, b1), (d2, b2) in itertools.combinations_with_replacement(items, 2):
        if d1 + d2 <= 7: check_sum(d1, b1, d2, b2, st)
    print('sums of dimension <= 7:', st)
    st8 = dict(st, sums=0, coranks={}, twolengths=0)
    four = [f for k, v in pool.items() if k[0] == 4 and k[1] for f in v]
    for b1, b2 in rng.sample(list(itertools.combinations_with_replacement(four, 2)), 6): check_sum(4, b1, 4, b2, st8)
    print('six sums 4 + 4 of singular summands (d = 8):', st8)
    f3 = from_coeffs(3, '0:01, 0:02, 1:01'); f4 = from_coeffs(4, '0:02, 0:03, 1:01, 1:02, 2:12, 3:02, 3:12')
    a3 = analyse(3, f3); a4 = analyse(4, f4); s = dict(st, sums=0, coranks={}, twolengths=0); a = check_sum(3, f3, 4, f4, s)
    print('F390: summand cycles', a3['cycles'], a4['cycles'], 'coranks', a3['corank'], a4['corank'])
    print('F390: sum at d = 7: corank', a['corank'], 'cycles', a['cycles'], 'failures', {k: v for k, v in s.items() if k not in ('sums', 'coranks', 'twolengths')})
main()
