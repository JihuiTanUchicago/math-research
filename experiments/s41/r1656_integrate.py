"""Round 1656 (R697): small-case test of the integration lemma C1491 at N = 4.
Balanced symmetric trilinear forms on F2^4 form a space of dimension C(4,3) + C(4,2) + 4 = 14 (coordinates:
distinct triples, unordered pairs {e,f} -> T[e][e][f] = T[f][f][e], diagonal). Family R1 of 'rank-one' phases G
(functions of at most two non-classical polynomials of degree <= 2), and their forms T_G:
  (a) e(l q / 2): l an F2-linear form, q a classical quadratic (classical cubic);
  (b) e(l W / 4): l an F2-linear form taken in {0,1}, W an integer linear form mod 4;
  (c) e(U V / 4): U, V integer linear forms with coefficients in {0,1} (an integer quadratic of odd-graph rank <= 2);
  (d) e(a W/8 + b C(W,2)/4 + c C(W,3)/2), W the weight on a support U (a function of the single polynomial W/8).
T_G is read off from third differences at x = 0 along unit vectors (checked constant in x at all x).
For every balanced T: slice rank srk(T) (exact, srk_fast) and d(T) = the least number of family forms summing to T
(BFS in F2^14). C1491 predicts d(T) <= c srk(T); report the maximum of d over each slice-rank class."""
import itertools, math, cmath, sys
sys.path.insert(0, '.')
from r1632_srk5 import srk_fast

N = 4
COORDS = [('t', m) for m in itertools.combinations(range(N), 3)] + [('p', p) for p in itertools.combinations(range(N), 2)] + [('d', e) for e in range(N)]

def to_vec(T):
    v = 0
    for i, (kind, c) in enumerate(COORDS):
        if kind == 't': bit = T[c[0]][c[1]][c[2]]
        elif kind == 'p': bit = T[c[0]][c[0]][c[1]]
        else: bit = T[c][c][c]
        if bit: v |= 1 << i
    return v

def from_vec(v):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for i, (kind, c) in enumerate(COORDS):
        if not v >> i & 1: continue
        if kind == 't':
            for p in itertools.permutations(c): T[p[0]][p[1]][p[2]] = 1
        elif kind == 'p':
            e, f = c
            for p in set(itertools.permutations((e, e, f))) | set(itertools.permutations((f, f, e))): T[p[0]][p[1]][p[2]] = 1
        else: T[c][c][c] = 1
    return T

def third_form(val):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    ok = True
    for a, b, c in itertools.product(range(N), repeat=3):
        h, g, k = 1 << a, 1 << b, 1 << c; vals = set()
        for x in range(1 << N):
            d = 0.0
            for eps in range(8):
                y = x
                if eps & 1: y ^= h
                if eps & 2: y ^= g
                if eps & 4: y ^= k
                d += val(y) * (1 if bin(eps).count('1') % 2 == 0 else -1)
            vals.add(round(d % 1.0, 9) % 1.0)
        if len(vals) != 1: ok = False
        v = vals.pop()
        if abs(v - 0.5) < 1e-6: T[a][b][c] = 1
        elif abs(v) > 1e-6 and abs(v - 1) > 1e-6: ok = False
    return T, ok

def lin(x, w): return sum(w[i] for i in range(N) if x >> i & 1)

def _main():
    fam = set(); notconst = 0
    pairs = list(itertools.combinations(range(N), 2))
    for l in range(1, 1 << N):
        for qm in range(1 << len(pairs)):
            qp = [pairs[i] for i in range(len(pairs)) if qm >> i & 1]
            val = lambda y, l=l, qp=qp: ((bin(y & l).count('1') % 2) * (sum(1 for e, f in qp if y >> e & 1 and y >> f & 1) % 2)) / 2
            T, ok = third_form(val); notconst += (not ok); fam.add(to_vec(T))
        for W in itertools.product(range(4), repeat=N):
            val = lambda y, l=l, W=W: ((bin(y & l).count('1') % 2) * lin(y, W)) / 4
            T, ok = third_form(val); notconst += (not ok); fam.add(to_vec(T))
    for U in range(1, 1 << N):
        for V in range(1, 1 << N):
            val = lambda y, U=U, V=V: (bin(y & U).count('1') * bin(y & V).count('1')) / 4
            T, ok = third_form(val); notconst += (not ok); fam.add(to_vec(T))
    fam_abc = set(fam)
    for U in range(1, 1 << N):
        for a, b, c in itertools.product(range(8), range(4), range(2)):
            val = lambda y, U=U, a=a, b=b, c=c: (a * bin(y & U).count('1') / 8 + b * math.comb(bin(y & U).count('1'), 2) / 4 + c * math.comb(bin(y & U).count('1'), 3) / 2)
            T, ok = third_form(val)
            if ok: fam.add(to_vec(T))
    fam.discard(0); fam_abc.discard(0)
    print('family (a)-(c) size', len(fam_abc), '; with (d) functions of one weight W_U (polynomial of degree <= 3):', len(fam))
    dim = len(COORDS); dist = {0: 0}; frontier = [0]
    while frontier:
        nxt = []
        for v in frontier:
            for f in fam:
                w = v ^ f
                if w not in dist: dist[w] = dist[v] + 1; nxt.append(w)
        frontier = nxt
    by = {}
    for v in range(1 << dim):
        s = srk_fast(from_vec(v), N)
        d = dist.get(v, None)
        by.setdefault(s, []).append(d)
    print('family size', len(fam), 'non-constant third differences', notconst, 'reachable', len(dist), 'of', 1 << dim)
    for s in sorted(by):
        ds = [d for d in by[s] if d is not None]
        print('srk', s, 'forms', len(by[s]), 'max d', max(ds) if ds else None, 'unreachable', sum(1 for d in by[s] if d is None))

if __name__ == '__main__':
    _main()
