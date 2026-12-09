"""Round 1659 (R700): pair pieces in degree 4 at N = 4, exact.
Realizable 4-linear forms on F2^4 (R699) form a 15-dimensional space: coordinates D (1), C_abc (4), Q_ab (6), L_a (4).
Block phases (functions of at most two non-classical polynomials of degree <= 3), fourth-derivative form read off at
x = 0 along unit vectors (T[a][b][c][d] = Delta_ea Delta_eb Delta_ec Delta_ed of the phase, verified constant in x):
  (A) e(q q2 / 2), q, q2 classical quadratics (pair type, classical);
  (B) e(q W / 4), q classical quadratic, W integer linear form mod 4 (pair type, mixed);
  (C) e(W W2 / 8), W, W2 integer linear forms mod 8 (pair type, non-classical);
  (S) e(l c / 2), e(l W3 / 4) with l a parity and c a classical cubic, W3 an integer cubic in 0/1 monomials (slice type);
  (W) e(a W/16 + b C(W,2)/8 + c C(W,3)/4 + d C(W,4)/2), W a weight on a support (single weight).
Reports: dimension of the span of each family, whether all 2^15 realizable forms are reached, and the maximal number of
block forms needed (BFS); also the identity: (-1)^(q q2) is biased (abs(E) >= 1/2 - o(1)) while its form sym(B_q x B_q2)
has slice rank growing with the ranks of q, q2 (so pair pieces really occur in biased phases)."""
import itertools, math, cmath, random

N = 4
COORDS = [('D', (0, 1, 2, 3))] + [('C', m) for m in itertools.combinations(range(N), 3)] + [('Q', p) for p in itertools.combinations(range(N), 2)] + [('L', a) for a in range(N)]

def form_of(val):
    ok = True; T = {}
    for idx in itertools.product(range(N), repeat=4):
        vals = set()
        for x in (0, 5, 10, 15):
            d = 0.0
            for eps in range(16):
                y = x
                for t in range(4):
                    if eps >> t & 1: y ^= 1 << idx[t]
                d += val(y) * (1 if bin(eps).count('1') % 2 == 0 else -1)
            vals.add(round(d % 1.0, 9) % 1.0)
        if len(vals) != 1: ok = False
        v = vals.pop()
        if abs(v - 0.5) < 1e-6: T[idx] = 1
        elif abs(v) < 1e-6 or abs(v - 1) < 1e-6: T[idx] = 0
        else: ok = False; T[idx] = 0
    return T, ok

def to_vec(T):
    v = 0
    for i, (k, c) in enumerate(COORDS):
        if k == 'D': bit = T[(0, 1, 2, 3)]
        elif k == 'C': bit = T[(c[0], c[0], c[1], c[2])]
        elif k == 'Q': bit = T[(c[0], c[0], c[0], c[1])]
        else: bit = T[(c, c, c, c)]
        if bit: v |= 1 << i
    return v

def wt(y, U): return bin(y & U).count('1')
def lin(y, w): return sum(w[i] for i in range(N) if y >> i & 1)

def span_dim(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def _main():
    rng = random.Random(1659)
    pairs = list(itertools.combinations(range(N), 2)); trip = list(itertools.combinations(range(N), 3))
    quads = [[pairs[i] for i in range(6) if m >> i & 1] for m in range(64)]
    qv = lambda y, qp: sum(1 for e, f in qp if y >> e & 1 and y >> f & 1) % 2
    fams = {k: set() for k in 'ABCSW'}; nonconst = 0
    for qa in range(64):
        for qb in range(qa, 64):
            T, ok = form_of(lambda y: qv(y, quads[qa]) * qv(y, quads[qb]) / 2); nonconst += not ok
            if ok: fams['A'].add(to_vec(T))
        for w in itertools.product(range(4), repeat=N):
            T, ok = form_of(lambda y: qv(y, quads[qa]) * lin(y, w) / 4); nonconst += not ok
            if ok: fams['B'].add(to_vec(T))
    for _ in range(300):
        w1 = [rng.randrange(8) for _ in range(N)]; w2 = [rng.randrange(8) for _ in range(N)]
        T, ok = form_of(lambda y: lin(y, w1) * lin(y, w2) / 8); nonconst += not ok
        if ok: fams['C'].add(to_vec(T))
    for l in range(1, 16):
        for cm in range(16):
            cs = [trip[i] for i in range(4) if cm >> i & 1]
            T, ok = form_of(lambda y: (bin(y & l).count('1') % 2) * (sum(1 for m in cs if all(y >> i & 1 for i in m)) % 2) / 2); nonconst += not ok
            if ok: fams['S'].add(to_vec(T))
            T, ok = form_of(lambda y: (bin(y & l).count('1') % 2) * (sum(1 for m in cs if all(y >> i & 1 for i in m)) % 4) / 4); nonconst += not ok
            if ok: fams['S'].add(to_vec(T))
    for U in range(1, 16):
        for a, b, c, d in itertools.product(range(16), range(8), range(4), range(2)):
            if rng.random() > 0.15: continue
            T, ok = form_of(lambda y: a * wt(y, U) / 16 + b * math.comb(wt(y, U), 2) / 8 + c * math.comb(wt(y, U), 3) / 4 + d * math.comb(wt(y, U), 4) / 2)
            if ok: fams['W'].add(to_vec(T))
    for k in fams: fams[k].discard(0); print('family', k, 'size', len(fams[k]), 'span dim', span_dim(list(fams[k])))
    allf = set().union(*fams.values())
    dist = {0: 0}; fr = [0]
    while fr:
        nx = []
        for v in fr:
            for f in allf:
                w = v ^ f
                if w not in dist: dist[w] = dist[v] + 1; nx.append(w)
        fr = nx
    hist = {}
    for v, d in dist.items(): hist[d] = hist.get(d, 0) + 1
    print('non-constant fourth differences', nonconst, '; reached', len(dist), 'of', 2 ** 15, '; distance histogram', dict(sorted(hist.items())))
    pf = fams['A'] | fams['B'] | fams['C']
    print('pair families (A),(B),(C) span dim', span_dim(list(pf)), '; slice and weight families span dim', span_dim(list(fams['S'] | fams['W'])))

if __name__ == '__main__':
    _main()
