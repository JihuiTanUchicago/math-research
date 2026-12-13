"""Auditor script, run 206 (audit pass 44). Independent of experiments/s41/r1659_pairs.py and r1664_slice.py.
Part A (Section 524, R700): block forms at N = 4, in exact integer arithmetic mod 16.
  Method 1 (used for every member): Moebius inversion of the value table 16 * phase in Z/16; a function is a
  non-classical polynomial of degree <= 4 iff 2^(|S|-1) divides m_S for every S, and then (rule of R699 (ii))
  L_a = m_a, Q_ab = m_ab/2, C_abc = m_abc/4, D = m_abcd/8 (mod 2).
  Method 2 (cross-check on a sample and on every rejected member): fourth differences of the value table at ALL
  16 base points (the author's script uses 4 base points) along unit vectors.
  Families are enumerated exhaustively ((C) over all lifts mod 4 plus random lifts mod 8; (W) completely), the
  author's script samples (C) and (W).
Part B (Section 529.1, F355): one explicit hand example where T(e(lt P3)) != SL(l, T3), checked from value tables.
Part C (Section 523.3): e(x_0/16) has form e_0^(x4) = (e_0 e_0^T)(x1,x2) (e_0 e_0^T)(x3,x4), a pair piece of partition rank 1
  that is outside the span {L = 0} of the symmetrized pair forms REAL(S(B, B2)).
Standard library only; about 20 s."""
import itertools, math, random
N = 4
SUB = [[t for t in range(16) if t & s == t] for s in range(16)]
PC = [bin(s).count('1') for s in range(16)]
pairs = list(itertools.combinations(range(N), 2)); trip = list(itertools.combinations(range(N), 3))
COORDS = [15] + [sum(1 << i for i in m) for m in trip] + [sum(1 << i for i in p) for p in pairs] + [1 << a for a in range(N)]

def moebius(f):
    return [sum(f[t] * (-1) ** (PC[s] - PC[t]) for t in SUB[s]) % 16 for s in range(16)]

def vec_m1(f):
    m = moebius(f); v = 0
    for s in range(1, 16):
        if m[s] % (1 << (PC[s] - 1)): return None
    for i, s in enumerate(COORDS):
        if (m[s] >> (PC[s] - 1)) & 1: v |= 1 << i
    return v

def vec_m2(f):
    """fourth differences at all base points; None if not constant in x or not in {0, 8} mod 16"""
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        vals = set()
        for x in range(16):
            d = 0
            for eps in range(16):
                y = x
                for t in range(4):
                    if eps >> t & 1: y ^= 1 << idx[t]
                d += f[y] * (-1) ** PC[eps]
            vals.add(d % 16)
        if len(vals) != 1: return None
        v = vals.pop()
        if v not in (0, 8): return None
        T[idx] = v // 8
    v = 0
    for i, s in enumerate(COORDS):
        a = [j for j in range(N) if s >> j & 1]
        idx = {4: (0, 1, 2, 3), 3: (a[0], a[0]) + tuple(a[1:]), 2: (a[0], a[0], a[0], a[-1]), 1: (a[0],) * 4}[len(a)]
        if T[idx]: v |= 1 << i
    # symmetry and the R699 fill-in rule
    for idx in T:
        st = sorted(set(idx)); s = sum(1 << j for j in st)
        assert T[idx] == (v >> COORDS.index(s)) & 1, 'fill-in rule fails'
    return v

def span_dim(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def lin(y, w): return sum(w[i] for i in range(N) if y >> i & 1)
rng = random.Random(206)
quads = [[pairs[i] for i in range(6) if m >> i & 1] for m in range(64)]
qtab = [[sum(1 for e, f in qp if y >> e & 1 and y >> f & 1) % 2 for y in range(16)] for qp in quads]
members = {k: [] for k in 'ABCSW'}
for qa in range(64):
    for qb in range(qa, 64):
        members['A'].append([8 * qtab[qa][y] * qtab[qb][y] % 16 for y in range(16)])
    for w in itertools.product(range(4), repeat=N):
        members['B'].append([4 * qtab[qa][y] * lin(y, w) % 16 for y in range(16)])
W4 = list(itertools.product(range(4), repeat=N))
lt4 = {w: [lin(y, w) for y in range(16)] for w in W4}
for w1 in W4:
    for w2 in W4:
        members['C'].append([2 * lt4[w1][y] * lt4[w2][y] % 16 for y in range(16)])
for _ in range(3000):
    w1 = [rng.randrange(8) for _ in range(N)]; w2 = [rng.randrange(8) for _ in range(N)]
    members['C'].append([2 * lin(y, w1) * lin(y, w2) % 16 for y in range(16)])
for l in range(1, 16):
    for cm in range(16):
        cs = [trip[i] for i in range(4) if cm >> i & 1]
        cv = [sum(1 for m in cs if all(y >> i & 1 for i in m)) for y in range(16)]
        members['S'].append([8 * (PC[y & l] % 2) * (cv[y] % 2) % 16 for y in range(16)])
        members['S'].append([4 * (PC[y & l] % 2) * (cv[y] % 4) % 16 for y in range(16)])
for U in range(1, 16):
    for a, b, c, d in itertools.product(range(16), range(8), range(4), range(2)):
        members['W'].append([(a * PC[y & U] + 2 * b * math.comb(PC[y & U], 2) + 4 * c * math.comb(PC[y & U], 3) + 8 * d * math.comb(PC[y & U], 4)) % 16 for y in range(16)])

fams = {}; rejected = {}
for k in 'ABCSW':
    fams[k] = set(); rejected[k] = []
    for f in members[k]:
        v = vec_m1(f)
        if v is None: rejected[k].append(f)
        else: fams[k].add(v)
    fams[k].discard(0)
    print('family', k, 'members', len(members[k]), 'rejected (degree > 4)', len(rejected[k]), 'distinct nonzero forms', len(fams[k]), 'span dim', span_dim(sorted(fams[k])))
print('rejected in A, B, S:', len(rejected['A']), len(rejected['B']), len(rejected['S']), '; rejected members of S of the kind e(l c/2):', sum(1 for i, f in enumerate(members['S']) if i % 2 == 0 and vec_m1(f) is None))
# cross-check of method 1 by method 2
bad = 0; cnt = 0
for k in 'ABCSW':
    sample = rng.sample(members[k], 60) + rejected[k][:40]
    for f in sample:
        cnt += 1
        if vec_m1(f) != vec_m2(f): bad += 1
print('method 1 versus fourth differences at all 16 base points:', cnt, 'members,', bad, 'disagreements')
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
print('block forms', len(allf), '; reached', len(dist), 'of', 2 ** 15, '; histogram', dict(sorted(hist.items())))
print('pair families span', span_dim(sorted(fams['A'] | fams['B'] | fams['C'])), '; S and W span', span_dim(sorted(fams['S'] | fams['W'])))
# overlaps explain why 1 + 31 + 35 + 26 + 65 = 158 members give 114 block forms
print('pairwise overlaps:', {a + b: len(fams[a] & fams[b]) for a, b in itertools.combinations('ABCSW', 2)})
# is (B) a set of pair forms REAL(S(A, D))?  coordinates of B members: D, C, Q, L parts
parts = lambda v: (v & 1, (v >> 1) & 15, (v >> 5) & 63, (v >> 11) & 15)
print('family B: forms with D != 0:', sum(1 for v in fams['B'] if parts(v)[0]), ', with Q != 0:', sum(1 for v in fams['B'] if parts(v)[2]), ', with L != 0:', sum(1 for v in fams['B'] if parts(v)[3]))
print('family C: forms with D, C or L part:', sum(1 for v in fams['C'] if parts(v)[0] or parts(v)[1] or parts(v)[3]), '(35 = number of planes of F2^4: the decomposable 2-forms in the Q coordinates)')
print('family S: forms with Q != 0:', sum(1 for v in fams['S'] if parts(v)[2]), ', with L != 0:', sum(1 for v in fams['S'] if parts(v)[3]))

# Part B: F355, explicit example. l = x_0, P3 = x_2 / 8.  phase = x_0 x_2 / 8.
f = [2 * (y & 1) * (y >> 2 & 1) % 16 for y in range(16)]
v = vec_m2(f); q02 = COORDS.index(0b0101)
print('F355 example: form of e(x0 x2/8) = E_{02} only:', v == 1 << q02)
# T3 of e(x2/8) is e_2^(x3); SL(l, T3)[0,0,2,2] = l_0 T3[0,2,2] + l_0 T3[0,2,2] + l_2 T3[0,0,2] + l_2 T3[0,0,2] = 0, but T[0,0,2,2] = 1
T3 = lambda a, b, c: int(a == b == c == 2); l = [1, 0, 0, 0]
def SL(idx): return sum(l[idx[t]] * T3(*[idx[u] for u in range(4) if u != t]) for t in range(4)) % 2
print('SL at (0,0,2,2), (0,0,0,2), (0,2,2,2):', SL((0, 0, 2, 2)), SL((0, 0, 0, 2)), SL((0, 2, 2, 2)), ' T = 1, 1, 1 there')
# Part C: e(x_0/16)
f = [(y & 1) for y in range(16)]
v = vec_m2(f); print('form of e(x0/16) is L_0 only:', v == 1 << COORDS.index(1), '; L-coordinate set, so outside the span {L = 0} of REAL(S(B, B2))')
