#!/usr/bin/env python3
"""Second AI audit, run 342 (2026-12-21): papers/partition_rank_hardness.tex Section 11, first half, pass 2
(row 26c-5p: cell graphs, R135, F055, R137, R142, R143, Lemma lem:Qsr).  Standard library + gcc.

Angle of this pass: the STATEMENTS are tested with an exact decision procedure for Q(T) >= r written from the
definition (audits/scripts/audit_subrank_decide.c), not the mechanics of one proof step as in pass 1.

T0  controls of the decision procedure: Q(<3>) >= 3, Q(<2>) >= 3 false, Q(W) >= 2 false (F_2, F_3),
    F055 support: nu_ind = 2 by brute force and Q >= 3 over F_2 (found by search, not by the stated functionals).
T1  Theorem R135: Q >= 2 iff nu_ind >= 2 on random tight supports (4 x 4 x 4 over F_2; 3 x 3 x 3 over F_3 with
    random coefficients +-1).  Control: the excluded quadruple (not tight).
T2  Lemma lem:Qsr, first statement: <r> = B + C, sr(C) <= s  implies  Q(B) >= r - s.
    Exhaustive for r = 3, s = 1 over F_2 (every C of slice rank <= 1 in 3 x 3 x 3); random for
    (r, s) = (4, 1), (4, 2) over F_2 and (3, 1) over F_3.
T3  Theorem R142, k = 2: Q(W + W) >= 3 is false over F_2 (exhaustive over all restrictions up to the symmetries above).
    Claw e000 + e111 + e222 + e102: Q >= 2 true and Q >= 3 false over F_2 and F_3.
T4  Theorem R143 as stated (every value in at most two cells, every cell has a private value; no tightness, cells may
    share two values): Q >= alpha true and Q >= alpha + 1 false over F_2, random supports with dimensions <= 4.
"""
import itertools, os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "audit_subrank_decide.c")
EXE = os.path.join(os.environ.get("TMPDIR", "/tmp"), "audit_subrank_decide")
subprocess.check_call(["gcc", "-O2", "-o", EXE, SRC])
random.seed(342)

def decide(jobs):
    """jobs: list of (p, dims, r, dict cell -> coefficient).  Returns list of 0/1."""
    lines = []
    for p, (n1, n2, n3), r, T in jobs:
        ent = [str(T.get((i, j, k), 0) % p) for i in range(n1) for j in range(n2) for k in range(n3)]
        lines.append("%d %d %d %d %d %s" % (p, n1, n2, n3, r, " ".join(ent)))
    out = subprocess.run([EXE], input="\n".join(lines) + "\n", capture_output=True, text=True, check=True).stdout.split()
    assert len(out) == len(jobs), (len(out), len(jobs))
    return [int(x) for x in out]

def nu_ind(Z):
    Z = list(Z); S = set(Z); best = 0
    for size in range(1, len(Z) + 1):
        ok_size = False
        for I in itertools.combinations(Z, size):
            if any(len(set(c[f] for c in I)) < size for f in range(3)):
                continue
            box = [set(c[f] for c in I) for f in range(3)]
            if any(all(z[f] in box[f] for f in range(3)) for z in S - set(I)):
                continue
            ok_size = True; break
        if not ok_size:
            break
        best = size
    return best

def alpha(Z):
    Z = list(Z)
    adj = lambda a, b: any(a[f] == b[f] for f in range(3))
    for size in range(len(Z), 0, -1):
        for I in itertools.combinations(Z, size):
            if all(not adj(a, b) for a, b in itertools.combinations(I, 2)):
                return size
    return 0

def diag(r): return {(i, i, i): 1 for i in range(r)}
W = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}

# ---------------------------------------------------------------- T0
F055 = [(0, 2, 3), (0, 4, 1), (1, 3, 1), (2, 4, 0), (3, 0, 1)]
jobs = [(2, (3, 3, 3), 3, diag(3)), (2, (3, 3, 3), 3, diag(2)), (2, (2, 2, 2), 2, W), (3, (2, 2, 2), 2, W),
        (2, (4, 5, 4), 3, {c: 1 for c in F055}),
        (3, (3, 3, 3), 3, diag(3)), (3, (3, 3, 3), 3, {(0, 0, 0): 1, (1, 1, 1): 2, (2, 2, 2): 2})]
res = decide(jobs)
print("T0 controls [Q(<3>)>=3, Q(<2>)>=3, Q(W)>=2 F2, Q(W)>=2 F3, F055 Q>=3 F2, <3> F3, diag(1,2,2) F3] =", res,
      "; nu_ind(F055) =", nu_ind(F055))
assert res == [1, 0, 0, 0, 1, 1, 1] and nu_ind(F055) == 2

# ---------------------------------------------------------------- T1
def random_tight(n, lab_range, density):
    while True:
        a = random.sample(range(-lab_range, lab_range + 1), n)
        b = random.sample(range(-lab_range, lab_range + 1), n)
        c = random.sample(range(-lab_range, lab_range + 1), n)
        Z0 = [(i, j, k) for i in range(n) for j in range(n) for k in range(n) if a[i] + b[j] + c[k] == 0]
        Z = [z for z in Z0 if random.random() < density]
        if len(Z) >= 2:
            return Z

jobs, expect = [], []
for _ in range(600):
    Z = random_tight(4, 4, random.choice([0.4, 0.7, 1.0]))
    jobs.append((2, (4, 4, 4), 2, {z: 1 for z in Z})); expect.append(int(nu_ind(Z) >= 2))
res = decide(jobs)
bad = sum(1 for x, y in zip(res, expect) if x != y)
print("T1 R135 over F_2, 4x4x4 tight supports: %d cases, %d with nu_ind >= 2, %d with nu_ind <= 1 and >= 3 cells, mismatches: %d"
      % (len(jobs), sum(expect), sum(1 for j, e in zip(jobs, expect) if not e and len(j[3]) >= 3), bad))
assert bad == 0
jobs, expect = [], []
for _ in range(400):
    Z = random_tight(3, 3, random.choice([0.5, 0.8, 1.0]))
    jobs.append((3, (3, 3, 3), 2, {z: random.choice([1, 2]) for z in Z})); expect.append(int(nu_ind(Z) >= 2))
res = decide(jobs)
bad = sum(1 for x, y in zip(res, expect) if x != y)
print("T1 R135 over F_3, 3x3x3 tight supports, random coefficients: %d cases, %d with nu_ind >= 2, mismatches: %d"
      % (len(jobs), sum(expect), bad))
assert bad == 0
quad = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1)]
res = decide([(2, (2, 2, 2), 2, {z: 1 for z in quad}), (3, (2, 2, 2), 2, {z: 1 for z in quad})])
print("T1 control, excluded quadruple (not tight): nu_ind =", nu_ind(quad), "; Q >= 2 over F_2, F_3:", res)

# ---------------------------------------------------------------- T2
def add(p, X, Y, sign=1):
    R = dict(X)
    for k, v in Y.items():
        R[k] = (R.get(k, 0) + sign * v) % p
    return {k: v for k, v in R.items() if v}

def slice_rank_one(p, r, leg):
    v = [random.randrange(p) for _ in range(r)]
    Mx = [[random.randrange(p) for _ in range(r)] for _ in range(r)]
    C = {}
    for i in range(r):
        for j in range(r):
            for k in range(r):
                idx = [None, None, None]
                others = [f for f in range(3) if f != leg]
                idx[leg] = i; idx[others[0]] = j; idx[others[1]] = k
                val = v[i] * Mx[j][k] % p
                if val: C[tuple(idx)] = val
    return C

# exhaustive r = 3, s = 1 over F_2
seen = set(); jobs = []
for leg in range(3):
    others = [f for f in range(3) if f != leg]
    for v in itertools.product(range(2), repeat=3):
        if not any(v): continue
        for mbits in range(1, 512):
            C = {}
            for i in range(3):
                if not v[i]: continue
                for j in range(3):
                    for k in range(3):
                        if (mbits >> (3 * j + k)) & 1:
                            idx = [None] * 3; idx[leg] = i; idx[others[0]] = j; idx[others[1]] = k
                            C[tuple(idx)] = 1
            key = frozenset(C)
            if key in seen: continue
            seen.add(key)
            jobs.append((2, (3, 3, 3), 2, add(2, diag(3), C)))
res = decide(jobs)
print("T2 lem:Qsr exhaustive, r = 3, s = 1, F_2: %d distinct C of slice rank 1; Q(<3> + C) >= 2 in %d of them"
      % (len(jobs), sum(res)))
assert sum(res) == len(jobs)
jobs3 = [(2, (3, 3, 3), 3, j[3]) for j in jobs[::40]]
r3 = decide(jobs3)
print("   (the bound is attained: Q(<3> + C) >= 3 fails for %d of %d sampled C)" % (len(r3) - sum(r3), len(r3)))
for (p, r, s, N) in [(2, 4, 1, 120), (2, 4, 2, 300), (3, 3, 1, 300)]:
    jobs = []
    for _ in range(N):
        C = {}
        for _t in range(s):
            C = add(p, C, slice_rank_one(p, r, random.randrange(3)))
        jobs.append((p, (r, r, r), r - s, add(p, diag(r), C, sign=-1)))
    res = decide(jobs)
    print("T2 lem:Qsr random, r = %d, s = %d, F_%d: Q(<r> - C) >= r - s in %d of %d" % (r, s, p, sum(res), N))
    assert sum(res) == N

# ---------------------------------------------------------------- T3
WW = dict(W); WW.update({(i + 2, j + 2, k + 2): 1 for (i, j, k) in W})
claw = {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1, (1, 0, 2): 1}
res = decide([(2, (4, 4, 4), 2, WW), (2, (4, 4, 4), 3, WW),
              (2, (3, 3, 3), 2, claw), (2, (3, 3, 3), 3, claw), (3, (3, 3, 3), 2, claw), (3, (3, 3, 3), 3, claw)])
print("T3 R142 k = 2 over F_2: Q(W+W) >= 2:", res[0], ", Q(W+W) >= 3:", res[1],
      "; claw: Q >= 2, Q >= 3 over F_2:", res[2:4], ", over F_3:", res[4:6],
      "; alpha(claw) =", alpha(list(claw)), ", nu_ind(claw) =", nu_ind(list(claw)))
assert res == [1, 0, 1, 0, 1, 0]

# ---------------------------------------------------------------- T4
def random_r143():
    dims = [random.randint(2, 4) for _ in range(3)]
    Z = []
    for _ in range(random.randint(2, 7)):
        c = tuple(random.randrange(dims[f]) for f in range(3))
        if c in Z: continue
        Y = Z + [c]
        if any(sum(1 for y in Y if y[f] == v) > 2 for f in range(3) for v in range(dims[f])): continue
        if any(all(sum(1 for y in Y if y[f] == x[f]) > 1 for f in range(3)) for x in Y): continue
        Z = Y
    return dims, Z

jobs, meta = [], []
stats = {}
while len(meta) < 60:
    dims, Z = random_r143()
    if len(Z) < 2: continue
    al = alpha(Z)
    assert nu_ind(Z) == al
    if al > 3: continue
    jobs.append((2, tuple(dims), al, {z: 1 for z in Z}))
    hi = al + 1 <= min(3, min(dims))
    if hi: jobs.append((2, tuple(dims), al + 1, {z: 1 for z in Z}))
    meta.append((al, hi)); stats[al] = stats.get(al, 0) + 1
res = decide(jobs)
pos = 0; ok = True; upper_tested = 0
for al, hi in meta:
    ok &= res[pos] == 1; pos += 1
    if hi:
        ok &= res[pos] == 0; pos += 1; upper_tested += 1
print("T4 R143 over F_2: %d supports (alpha -> count %s); Q >= alpha always; Q >= alpha + 1 never (%d supports where alpha + 1 <= min(3, smallest dimension)): %s"
      % (len(meta), sorted(stats.items()), upper_tested, ok))
assert ok
print("all assertions passed")
