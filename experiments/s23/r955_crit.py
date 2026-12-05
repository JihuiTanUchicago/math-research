# Round 955: vertex-critical supports. A minimal counterexample to Q_F2 <= nu is vertex-critical: deleting all cells
# through any single value keeps nu (otherwise Q <= 1 + Q(rest) <= nu by induction, deleting a slice lowers Q by <= 1).
# Generate nu = 2 supports (unions of 2-3 R224-type families, glued even cubes, random), keep the vertex-critical ones,
# test Q >= 3 over F2, and record shapes.
import sys, itertools, random, time, numpy as np
from collections import Counter
from r949_gain import Qge
rng = random.Random(int(sys.argv[1])); m = int(sys.argv[2]); TOT = float(sys.argv[3]); TL = 20
cells = list(itertools.product(range(m), repeat=3))
def nu(Z, cap=4):
    best = 0
    for k in range(1, cap):
        if any(all(len({c[f] for c in S}) == k for f in range(3)) for S in itertools.combinations(Z, k)): best = k
        else: break
    return best
def star(f, a): return [c for c in cells if c[f] == a]
def maj(p): return [c for c in cells if sum(c[f] == p[f] for f in range(3)) >= 2]
def cube():
    a, d = rng.sample(range(m), 2); b, b2 = rng.sample(range(m), 2); c, c2 = rng.sample(range(m), 2)
    return [(a,b,c), (a,b2,c2), (d,b,c2), (d,b2,c)]
def fam():
    t = rng.random()
    if t < 0.15: return star(rng.randrange(3), rng.randrange(m))
    if t < 0.55: return maj(rng.choice(cells))
    return cube()
def critical(Z):
    k = nu(Z)
    vals = {(f, c[f]) for c in Z for f in range(3)}
    return all(nu([c for c in Z if c[f] != a]) == k for f, a in vals)
T0 = time.time(); st = Counter(); shapes = Counter()
while time.time() - T0 < TOT:
    r = rng.random(); nf = 2 if r < 0.5 else 3
    Z = set()
    for _ in range(nf): Z |= set(fam())
    Z = sorted(c for c in Z if rng.random() < rng.uniform(0.6, 1.0))
    if len(Z) < 3: continue
    k = nu(Z)
    if k != 2: st[('nu', k)] += 1; continue
    if not critical(Z): st['nu2 not critical'] += 1; continue
    T = np.zeros((m, m, m), int)
    for c in Z: T[c] = 1
    ok = Qge(T, 3, TL); st[('nu2 critical, Q>=3', ok)] += 1
    shapes[(len(Z), tuple(sorted(len({c[f] for c in Z}) for f in range(3))))] += 1
    if ok is not False: print('candidate', ok, Z, flush=True)
print('m', m, dict(st), 'time', round(time.time() - T0), flush=True)
print('critical shapes (cells, sorted value counts):', shapes.most_common(15), flush=True)
