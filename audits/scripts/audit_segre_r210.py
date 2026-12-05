# Auditor script (run 34). Python 3 standard library only.
#  (1) the support of the polarized Segre tensor is isomorphic to the list in SEGRE_SUBRANK_CLAUDE.md, nu_ind = 2
#  (2) block lemma: every 3x3 minor of [[0,Phi],[Phi^T,0]] and of diag(Phi,Phi) is 0 or +-det(Phi)*entry
#  (3) R210: for random graphs, m(T_G) (Theorem A of R119) = alpha(G) and the restriction of an independent set is a unit tensor
#  (4) Round 858(c): greedy induced matching on bounded-degree supports, bound N > c(D) k
import itertools, random
random.seed(34)

# (1)
segre = set()
for r in range(2):
    for s in range(2):
        segre.add((r, 2 + s, 2 * r + s))      # a_r c_s -> E_rs ; x index a_r = r, z index c_s = 2+s
        segre.add((2 + s, r, 2 * r + s))      # b_s d_r -> E_rs ; x index b_s = 2+s, z index d_r = r
listed = {(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)}
perms = list(itertools.permutations(range(4)))
iso = any({(p[a], q[b], r[c]) for a, b, c in segre} == listed for p in perms for q in perms for r in perms)
def nu_ind(Z):
    Z = list(Z); best = 0
    for k in range(1, len(Z) + 1):
        for S in itertools.combinations(Z, k):
            cs = [set(c[f] for c in S) for f in range(3)]
            if any(len(cs[f]) < k for f in range(3)): continue
            if sum(1 for c in Z if all(c[f] in cs[f] for f in range(3))) == k: best = k
    return best
print("(1) isomorphic to the listed support (leg permutations only):", iso, "; nu_ind =", nu_ind(segre), nu_ind(listed))

# (2) exact integer arithmetic on random integer Phi; identify each minor
def det(m):
    n = len(m)
    if n == 1: return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j+1:] for row in m[1:]]) for j in range(n))
ok = True; nonzero = [0, 0]
for case in range(2):
    for trial in range(20):
        P = [[random.randint(-9, 9) for _ in range(2)] for _ in range(2)]
        PT = [[P[0][0], P[1][0]], [P[0][1], P[1][1]]]
        if case == 0: M = [[0, 0] + P[0], [0, 0] + P[1], PT[0] + [0, 0], PT[1] + [0, 0]]
        else:         M = [P[0] + [0, 0], P[1] + [0, 0], [0, 0] + P[0], [0, 0] + P[1]]
        d = det(P); ent = {P[0][0], P[0][1], P[1][0], P[1][1]}
        cnt = 0
        for I in itertools.combinations(range(4), 3):
            for J in itertools.combinations(range(4), 3):
                mn = det([[M[i][j] for j in J] for i in I])
                if not any(mn == sg * d * e for sg in (1, -1) for e in ent | {0}): ok = False
                if mn: cnt += 1
        nonzero[case] = max(nonzero[case], cnt)
print("(2) block lemma on 20 random integer Phi per case:", ok, "; nonzero minors (of 16):", nonzero)

# (3)
def alpha(n, E):
    best = 0
    for mask in range(1 << n):
        if all(not (mask >> u & 1 and mask >> v & 1) for u, v in E): best = max(best, bin(mask).count("1"))
    return best
def mT(cells, k):          # largest set pairwise distinct in each of the first k legs
    best = 0
    def rec(i, chosen):
        nonlocal best
        best = max(best, len(chosen))
        for j in range(i, len(cells)):
            if all(cells[j][f] != c[f] for c in chosen for f in range(k)): rec(j + 1, chosen + [cells[j]])
    rec(0, []); return best
good = True
for trial in range(300):
    n = random.randint(2, 8); E = [e for e in itertools.combinations(range(1, n + 1), 2) if random.random() < 0.4]
    Ez = [(u - 1, v - 1) for u, v in E]; m = len(E)
    cells = [tuple((0 if v in E[l] else v) for l in range(m)) + (v,) for v in range(1, n + 1)]
    a = alpha(n, Ez)
    if mT(cells, m) != a: good = False
    # restriction for a maximum independent set S: keep the last-leg coordinates of S; check diagonal shape
    for mask in range(1 << n):
        S = [v for v in range(1, n + 1) if mask >> (v - 1) & 1]
        if len(S) == a and all(not (u in S and v in S) for u, v in E):
            kept = [c for c in cells if c[-1] in S]
            if len(kept) != a or any(len({c[f] for c in kept}) != a for f in range(m + 1)): good = False
            break
print("(3) R210 on 300 random graphs (n <= 8): m(T_G) = alpha(G) and unit restriction:", good)

# (4) greedy: forbidden set of a pick relative to the picks P has size <= (3(D-1) + 9(D-1)^2) |P| + |P|
def induced(Z, S):
    cs = [set(c[f] for c in S) for f in range(3)]
    return all(len(cs[f]) == len(S) for f in range(3)) and sum(1 for c in Z if all(c[f] in cs[f] for f in range(3))) == len(S)
res = True; tested = 0
for trial in range(400):
    D = random.choice([2, 3]); nv = random.randint(6, 14)
    Z = set(); deg = [dict(), dict(), dict()]
    for _ in range(200):
        c = tuple(random.randrange(nv) for _ in range(3))
        if c in Z or any(deg[f].get(c[f], 0) >= D for f in range(3)): continue
        Z.add(c)
        for f in range(3): deg[f][c[f]] = deg[f].get(c[f], 0) + 1
    Z = sorted(Z); cD = 3 * (D - 1) + 9 * (D - 1) ** 2 + 1
    P = []
    while True:
        cand = [x for x in Z if x not in P and induced(Z, P + [x])]
        forb = len(Z) - len(cand)
        if forb > cD * len(P): res = False
        if not cand: break
        P.append(random.choice(cand)); tested += 1
    if len(Z) > cD * len(P): res = False     # greedy stops only when all cells are forbidden
print("(4) greedy bound |forbidden| <= c(D)|P|, c(D) = 3(D-1) + 9(D-1)^2 + 1:", res, "; greedy steps tested:", tested)
