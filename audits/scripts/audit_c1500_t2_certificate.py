# Audit run 158 (2026-12-11): end-to-end certificate test of "C1500 at t = 2 for every normal form"
# (R836 (a) = R835 + R773 + R755). Shares no code with the earlier audit programs.
# For a normal form B (symmetric bilinear F2^d x F2^d -> F2^d, B(x,x) = x; M_x z = B(x,z)):
#   1. R_2 = {x : rank M_x <= 2}; arcs x -> y (x != y in R_2) iff B(x,y) = x; all simple directed cycles.
#   2. checks: cycles pairwise node-disjoint; N = ([B(x,y) = x]) singular iff a cycle exists.
#   3. for every choice of one node per cycle (capped by maxcomb): target_x = pred(x) at the chosen nodes,
#      target_x = x elsewhere; g_x(z) = [B(x,z) = target_x] on ALL of F2^d.
#      checks: target_x in im M_x; ANF degree of g_x <= rank M_x (R755 (i), R773), by Moebius transform;
#      the truth tables g_x are linearly independent over F2 (rank = |R_2|); the square matrix on R_2 is
#      invertible; |R_2| <= 1 + d + C(d,2).
# Usage: python3 audit_c1500_t2_certificate.py all3 | rnd d n seed | seeded d L n seed | sums
import sys, random, itertools

def make(d, bee):
    col = [[0] * d for _ in range(1 << d)]          # col[x][j] = B(x, e_j)
    for x in range(1, 1 << d):
        i = x.bit_length() - 1; rest = x ^ (1 << i)
        for j in range(d):
            bij = (1 << i) if i == j else bee.get((min(i, j), max(i, j)), 0)
            col[x][j] = col[rest][j] ^ bij
    B = [[0] * (1 << d) for _ in range(1 << d)]
    for x in range(1 << d):
        row = B[x]; c = col[x]
        for y in range(1, 1 << d):
            j = y.bit_length() - 1
            row[y] = row[y ^ (1 << j)] ^ c[j]
    return B, col

def rk(vs):
    piv = {}; k = 0
    for v in vs:
        while v:
            h = v.bit_length()
            if h not in piv: piv[h] = v; k += 1; break
            v ^= piv[h]
    return k

def degree(tt, d):                                   # tt: list of 0/1 of length 2^d
    a = tt[:]
    for i in range(d):
        for m in range(1 << d):
            if m >> i & 1: a[m] ^= a[m ^ (1 << i)]
    return max([bin(m).count("1") for m in range(1 << d) if a[m]], default=-1)

def cycles(nodes, succ):
    out = []
    for s in nodes:
        stack = [(s, [s])]
        while stack:
            v, path = stack.pop()
            for w in succ[v]:
                if w == s: out.append(path)
                elif w > s and w not in path: stack.append((w, path + [w]))
    return out

STAT = dict(forms=0, cyclic=0, singular=0, comb=0, maxR=0, maxcyc=0, functions=0, deg2=0, attained=0)
def check(d, bee, maxcomb=64, rng=None):
    B, col = make(d, bee)
    n = 1 << d
    assert all(B[x][x] == x for x in range(n))
    rank = [rk(col[x]) for x in range(n)]
    R = [x for x in range(n) if rank[x] <= 2]
    bound = 1 + d + d * (d - 1) // 2
    assert len(R) <= bound, ("BOUND VIOLATED", d, bee)
    succ = {x: [y for y in R if y != x and B[x][y] == x] for x in R}
    cyc = cycles(R, succ)
    used = [v for c in cyc for v in c]
    assert len(used) == len(set(used)), ("cycles overlap", d, bee, cyc)
    N = [sum((1 << k) for k, y in enumerate(R) if B[x][y] == x) for x in R]
    sing = rk(N) < len(R)
    assert sing == bool(cyc), ("singular without cycle or cycle without singular", d, bee)
    STAT["forms"] += 1; STAT["cyclic"] += bool(cyc); STAT["singular"] += sing
    STAT["maxR"] = max(STAT["maxR"], len(R)); STAT["maxcyc"] = max(STAT["maxcyc"], len(cyc))
    STAT["attained"] += len(R) == bound
    combos = list(itertools.product(*cyc))
    if len(combos) > maxcomb: combos = (rng or random).sample(combos, maxcomb)
    pred = {}
    for c in cyc:
        for k, v in enumerate(c): pred[v] = c[k - 1]
    for v, p in pred.items(): assert B[p][v] == p
    for ch in combos:
        tgt = {x: x for x in R}
        for v in ch: tgt[v] = pred[v]
        tts = []
        for x in R:
            assert tgt[x] in B[x]                    # target in im M_x
            tt = [int(B[x][z] == tgt[x]) for z in range(n)]
            dg = degree(tt, d)
            assert 0 <= dg <= rank[x], ("degree", d, bee, x, dg, rank[x])
            STAT["deg2"] += dg == 2; STAT["functions"] += 1
            tts.append(sum(b << z for z, b in enumerate(tt)))
        assert rk(tts) == len(R), ("functions dependent", d, bee, ch)
        sq = [sum(((t >> y) & 1) << k for k, y in enumerate(R)) for t in tts]
        assert rk(sq) == len(R), ("matrix on R_2 singular after the rule", d, bee, ch)
        STAT["comb"] += 1

def cyc_form(L, off=0):
    return {(min(off + i, off + (i + 1) % L), max(off + i, off + (i + 1) % L)): 1 << (off + i) for i in range(L)}
def rnd_form(d, rng, dens=0.5, fixed=None):
    bee = dict(fixed or {})
    for i in range(d):
        for j in range(i + 1, d):
            if (i, j) not in bee:
                bee[(i, j)] = sum((1 << k) for k in range(d) if rng.random() < dens)
    return bee

mode = sys.argv[1]
if mode == "all3":
    prs = [(0, 1), (0, 2), (1, 2)]
    for vals in itertools.product(range(8), repeat=3): check(3, dict(zip(prs, vals)))
elif mode == "rnd":
    d, n, seed = map(int, sys.argv[2:5]); rng = random.Random(seed)
    for _ in range(n): check(d, rnd_form(d, rng, rng.choice([0.1, 0.25, 0.5])), rng=rng)
elif mode == "seeded":                                # C_L on the first L coordinates, random cross terms
    d, L, n, seed = map(int, sys.argv[2:6]); rng = random.Random(seed)
    for _ in range(n): check(d, rnd_form(d, rng, rng.choice([0.0, 0.1, 0.25, 0.5]), cyc_form(L)), rng=rng)
elif mode == "sums":                                  # direct sums of cycles, all node combinations up to 64
    for parts in [(3,), (4,), (5,), (6,), (7,), (3, 3), (3, 4), (4, 4), (3, 5), (3, 3, 3)]:
        bee = {}; off = 0
        for L in parts: bee.update(cyc_form(L, off)); off += L
        before = STAT["comb"]; check(off, bee, rng=random.Random(158))
        print("direct sum", parts, "d =", off, "combinations checked", STAT["comb"] - before)
print(mode, sys.argv[2:], STAT)
