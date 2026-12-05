# Round 954: search over F2 for supports with nu = 2 and Q >= 3 (C598 over F2, case nu = 2).
import sys, itertools, random, time, numpy as np
from r949_gain import Qge
rng = random.Random(int(sys.argv[1])); m = int(sys.argv[2]); TOT = float(sys.argv[3]); TL = 20
cells = list(itertools.product(range(m), repeat=3))
def nu(Z):
    best = 0
    for k in range(1, 5):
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
    if t < 0.3: return star(rng.randrange(3), rng.randrange(m))
    if t < 0.7: return maj(rng.choice(cells))
    return cube()
T0 = time.time(); st = {}
while time.time() - T0 < TOT:
    mode = rng.random()
    if mode < 0.6:
        Z = set(fam()) | set(fam())
        Z = [c for c in Z if rng.random() < 0.8]
    else:
        Z = [c for c in cells if rng.random() < rng.uniform(0.1, 0.5)]
    if len(Z) < 3 or nu(Z) != 2: continue
    T = np.zeros((m, m, m), int)
    for c in Z: T[c] = 1
    ok = Qge(T, 3, TL); key = ('mode', 'union' if mode < 0.6 else 'random', 'Q>=3', ok); st[key] = st.get(key, 0) + 1
    if ok is not False: print('candidate', ok, sorted(Z), flush=True)
print('m', m, st, 'time', round(time.time() - T0), flush=True)
