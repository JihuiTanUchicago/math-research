# Round 1091: exact subrank Q_{F_2}(Mult_A) for products A of finite fields F_{2^k}, by backtracking on the
# restriction criterion: pairs (x_i, y_i) with {x_i y_i} independent modulo span{x_i y_j : i != j}.
# A sub-family of a witness is a witness, so pairs are added one at a time with pruning; pairs are added in increasing
# index order (the criterion is invariant under permuting pairs). Units: if r > (n+1)/2 no x_i / y_j is a unit.
import sys, itertools, time
IRR = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011}
def fmul(a, b, k):
    m = IRR[k]; r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> k & 1: a ^= m
    return r
def build(ks):
    n = sum(ks); offs = [sum(ks[:i]) for i in range(len(ks))]
    N = 1 << n
    def comp(e): return [(e >> offs[i]) & ((1 << ks[i]) - 1) for i in range(len(ks))]
    def mul(a, b):
        ca, cb = comp(a), comp(b); r = 0
        for i, k in enumerate(ks):
            r |= fmul(ca[i], cb[i], k) << offs[i]
        return r
    unit = [all(c != 0 for c in comp(e)) for e in range(N)]
    M = [[mul(a, b) for b in range(N)] for a in range(N)]
    return n, N, M, unit
def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)
def ok(M, pairs):
    r = len(pairs)
    off = [M[pairs[i][0]][pairs[j][1]] for i in range(r) for j in range(r) if i != j]
    dia = [M[x][y] for x, y in pairs]
    return rank(off + dia) == rank(off) + r
def max_subrank(ks, tlimit=480):
    n, N, M, unit = build(ks)
    t0 = time.time()
    allpairs = [(x, y) for x in range(1, N) for y in range(1, N) if M[x][y]]
    best = [1, [(1, 1)]] if True else None
    # first pair WLOG: if a unit pair exists in an optimal witness we may scale it to (1,1); we do not assume that,
    # we search all first pairs but up to the unit-group action: keep first pair canonical under (x,y)->(ux, vy).
    seen = set(); firsts = []
    units = [u for u in range(1, N) if unit[u]]
    for x, y in allpairs:
        key = min((M[u][x], M[v][y]) for u in units for v in units)
        if key not in seen:
            seen.add(key); firsts.append(key)
    timed_out = [False]
    def rec(pairs, start):
        if time.time() - t0 > tlimit:
            timed_out[0] = True; return
        if len(pairs) > best[0]:
            best[0] = len(pairs); best[1] = list(pairs)
        if len(pairs) >= n: return
        for idx in range(start, len(allpairs)):
            p = allpairs[idx]
            if p in pairs: continue
            if len(pairs) + 1 > (n + 1) // 2 and (unit[p[0]] or unit[p[1]]):
                continue
            pairs.append(p)
            if ok(M, pairs): rec(pairs, idx + 1)
            pairs.pop()
            if timed_out[0]: return
    for f in firsts:
        rec([f], 0)
        if timed_out[0]: break
    return n, best[0], best[1], timed_out[0], time.time() - t0
if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1].split(',')]
    lim = float(sys.argv[2]) if len(sys.argv) > 2 else 480
    n, b, w, to, dt = max_subrank(ks, lim)
    conj = sum((k + 1) // 2 for k in ks)
    print(f"A = {' x '.join('F_2^'+str(k) for k in ks)}: n = {n}, Q found = {b}, conjecture sum ceil(k/2) = {conj}, timed_out = {to}, time = {dt:.1f}s, witness = {w}", flush=True)
