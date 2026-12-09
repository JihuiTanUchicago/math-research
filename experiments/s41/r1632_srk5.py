"""Round 1632 (R673, F349): fast exact slice rank, N = 5 tests of C1480, greedy witness lemma, certification failure.
Fast srk: srk(T) = min over subspaces X, Y of codim X + codim Y + rank{T(x, y, .) : x in basis X, y in basis Y}
(the best Z is the annihilator of those functionals). Checked against srk_gen of r1629 on N = 4 (exact check (a)).
GREEDY LEMMA: nw(T) >= ceil(srk(T) / 9), where nw is the largest number of monomials with pairwise disjoint
coordinate sets (check (b)). CERTIFICATION: for disjoint witness families, compare k with srk(T restricted to the
union U of their coordinates) (check (c), F349)."""
import random, itertools, math, sys
sys.path.insert(0, '.')
from r1629_slicerank import srk_gen, all_subspaces

_S = {}
def subs(n):
    if n not in _S: _S[n] = all_subspaces(n)
    return _S[n]

def rank_bits(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def srk_fast(T, n):
    if not any(T[a][b][c] for a in range(n) for b in range(n) for c in range(n)): return 0
    row = [[sum(T[a][b][c] << c for c in range(n)) for b in range(n)] for a in range(n)]
    V = [[0] * (1 << n) for _ in range(1 << n)]
    for x in range(1 << n):
        for y in range(1 << n):
            v = 0
            for a in range(n):
                if x >> a & 1:
                    for b in range(n):
                        if y >> b & 1: v ^= row[a][b]
            V[x][y] = v
    S = sorted(subs(n), key=lambda t: -t[0]); best = n
    for kx, bx in S:
        if n - kx >= best: continue
        for ky, by in S:
            base = 2 * n - kx - ky
            if base >= best: continue
            r = rank_bits([V[x][y] for x in bx for y in by])
            if base + r < best: best = base + r
    return best

def restrict(T, S):
    return [[[T[a][b][c] for c in S] for b in S] for a in S]

def nw_families(T, n):
    mons = list({frozenset((a, b, c)) for a in range(n) for b in range(n) for c in range(n) if T[a][b][c]})
    fams = []
    def rec(start, used, fam):
        fams.append(list(fam))
        for i in range(start, len(mons)):
            if not (mons[i] & used): rec(i + 1, used | mons[i], fam + [mons[i]])
    rec(0, frozenset(), [])
    return fams

def rand_form(n, dens, rng):
    return [[[1 if rng.random() < dens else 0 for _ in range(n)] for _ in range(n)] for _ in range(n)]

def _main():
    rng = random.Random(1632)
    bad_a = 0
    for t in range(40):
        T = rand_form(4, [0.1, 0.2, 0.4][t % 3], rng)
        if srk_fast(T, 4) != srk_gen(T, 4): bad_a += 1
    print('(a) fast srk versus exhaustive srk_gen, N = 4, 40 forms: mismatches', bad_a)
    n = 5; forms = []
    for t in range(20):
        forms.append((str([0.06, 0.12, 0.25, 0.5][t % 4]), rand_form(n, [0.06, 0.12, 0.25, 0.5][t % 4], rng)))
    forms.append(('diag', [[[1 if a == b == c else 0 for c in range(n)] for b in range(n)] for a in range(n)]))
    dm = [[[0] * n for _ in range(n)] for _ in range(n)]
    for (a, b, c) in [(0, 1, 2), (3, 4, 0)]: dm[a][b][c] = 1
    forms.append(('two monomials', dm))
    mm = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for i in range(2):
        for j in range(2):
            for k in range(2): mm[2 * i + j][2 * j + k][2 * k + i] = 1
    bad_b = 0; worst = {0.5: 9e9, 1 / 3: 9e9}; cert = 0; certmax = 0; out = []
    for name, T in forms:
        s = srk_fast(T, n)
        if s == 0: continue
        sr = {}
        for k in range(n + 1):
            for S in itertools.combinations(range(n), k):
                sr[S] = srk_fast(restrict(T, S), k) if k else 0
        ch = {}
        for q in (0.5, 1 / 3):
            E = sum(q ** len(S) * (1 - q) ** (n - len(S)) * 2.0 ** (-v) for S, v in sr.items())
            ch[q] = -math.log2(E) / (q ** 3 * s); worst[q] = min(worst[q], ch[q])
        fams = nw_families(T, n); nw = max(len(f) for f in fams)
        if nw < math.ceil(s / 9): bad_b += 1
        gap = 0
        for f in fams:
            if not f: continue
            U = tuple(sorted(frozenset().union(*f)))
            g = len(f) - sr[U]
            gap = max(gap, g)
        if gap > 0: cert += 1
        certmax = max(certmax, gap)
        out.append((name, s, nw, gap, round(ch[0.5], 3), round(ch[1 / 3], 3)))
    smm = srk_fast(mm, 4)
    for x in out: print('form', x[0], 'srk', x[1], 'nw', x[2], 'max(k - srk(T_U))', x[3], 'chat(1/2)', x[4], 'chat(1/3)', x[5])
    print('2x2 matrix multiplication tensor (N = 4): srk', smm)
    print('(b) greedy lemma nw >= ceil(srk/9) failures:', bad_b)
    print('(c) forms with a disjoint family of k witnesses but srk(T_U) < k:', cert, 'of', len(out), 'max deficit', certmax)
    print('min chat at N = 5: q=1/2 %.3f q=1/3 %.3f' % (worst[0.5], worst[1 / 3]))

if __name__ == '__main__':
    _main()
