import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1508_delinj import run
import itertools as _it


def max_families(mons):
    best = (0, [])
    for k in (1, 2, 3):
        fams = [sub for sub in _it.combinations(mons, k) if len({v for m in sub for v in m}) == 3 * k]
        if fams:
            best = (k, fams)
        else:
            break
    return best
random.seed(15081)
tot = {"cases": 0, "B": 0, "fail1": 0, "fail2": 0, "lem": [0, 0]}
for t in range(40):
    n = 8
    mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([16, 24, 32, 40]))
    Q = random.sample(list(itertools.combinations(range(n), 2)), random.choice([0, 2, 6, 12]))
    nu, fams = max_families(mons)
    bl, m1, m2, lem = run(mons, Q, n, fams[0], lemma=(t < 5))
    tot["cases"] += 1; tot["B"] += bl; tot["fail1"] += m1 < bl; tot["fail2"] += m2 < bl
    tot["lem"][0] += lem[0]; tot["lem"][1] += lem[1]
print("dense random n = 8:", tot, flush=True)
m = 6
E = list(itertools.combinations(range(m), 2)); pos = {e: i for i, e in enumerate(E)}
tri = [tuple(sorted((pos[(a, b)], pos[(a, c)], pos[(b, c)]))) for a, b, c in itertools.combinations(range(m), 3)]
m5 = 5; E5 = list(itertools.combinations(range(m5), 2)); pos5 = {e: i for i, e in enumerate(E5)}
tri5 = [tuple(sorted((pos5[(a, b)], pos5[(a, c)], pos5[(b, c)]))) for a, b, c in itertools.combinations(range(m5), 3)]
nu, fams = max_families(tri5); print("K5 triangle parity:", run(tri5, [], 10, fams[0], lemma=False)[:3], flush=True)
nu6, fams6 = max_families(tri)
for k in (4,):
    f4 = [sub for sub in itertools.combinations(tri, 4) if len({v for mm in sub for v in mm}) == 12]
    if f4:
        nu6, fams6 = 4, f4
print("K6 triangle parity (nu = %d):" % nu6, run(tri, [], 15, fams6[0], lemma=False)[:3], flush=True)
