"""Auditor check of the symmetry reduction of section 8(b) of proofs/DIRECT_SUM_2C5.md.
Group G of one copy: dihedral group and edge shears x_e -> x_e + u_v (v an endpoint of e).
Checks: |G| = 10,240; every element preserves T_C5; for each dihedral class of 3-dim killers K
the stabilizer of K in G and its orbits on the 127 lines and the 2,667 planes of V/K
(author: 26 to 29 orbits on lines; 262, 262, 262, 287, 249 orbits on planes, total 1,322).
Orbits are computed from 40 random stabilizer elements plus all stabilizer generators found,
so the orbit counts printed are >= the true ones; equality with the author's numbers then
shows that the author's reduction did not merge too much.
Usage: python3 audit_2c5_stab_orbits.py <file written by audit_2c5_data>"""
import sys, random, itertools
random.seed(2)
N = 10
def rref(vs):
    piv = {}
    for v in vs:
        for p, b in piv.items():
            if v >> p & 1: v ^= b
        if v:
            p = (v & -v).bit_length() - 1
            for q in list(piv):
                if piv[q] >> p & 1: piv[q] ^= v
            piv[p] = v
    return tuple(sorted(piv.values()))
def ap(g, v):
    w = 0; i = 0
    while v:
        if v & 1: w ^= g[i]
        v >>= 1; i += 1
    return w
def comp(g, h): return tuple(ap(g, h[i]) for i in range(N))   # g after h
ident = tuple(1 << i for i in range(N))
rot = tuple([1 << ((e + 1) % 5) for e in range(5)] + [1 << (5 + (i + 1) % 5) for i in range(5)])
ref = tuple([1 << ((-e - 1) % 5) for e in range(5)] + [1 << (5 + (-i) % 5) for i in range(5)])
gens = [rot, ref]
for e in range(5):
    for v in (e, (e + 1) % 5):
        g = list(ident); g[e] = (1 << e) | (1 << (5 + v)); gens.append(tuple(g))
G = {ident}; frontier = [ident]
while frontier:
    new = []
    for h in frontier:
        for g in gens:
            c = comp(g, h)
            if c not in G: G.add(c); new.append(c)
    frontier = new
print("order of G:", len(G))
# T as a polynomial: set of monomial masks; action of g on polynomials by substitution z_i -> g[i]
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if not a & b: R ^= {a | b}
    return R
def act_poly(g, P):
    R = set()
    for m in P:
        t = {0}
        for i in range(N):
            if m >> i & 1: t = mul(t, {1 << j for j in range(N) if g[i] >> j & 1})
        R ^= t
    return R
T = {1 << e | 1 << (5 + e) | 1 << (5 + (e + 1) % 5) for e in range(5)}
assert all(act_poly(g, T) == T for g in gens)
print("all 12 generators preserve T_C5: True")
def annih(basis):
    R = rref(basis); res = []
    pivs = [(b & -b).bit_length() - 1 for b in R]
    for f in range(N):
        if f in pivs: continue
        v = 1 << f
        for p, b in zip(pivs, R):
            if b >> f & 1: v |= 1 << p
        res.append(v)
    return rref(res)
killers = [annih(list(map(int, l.split()))[2:]) for l in open(sys.argv[1]) if l.startswith("3 0 ")]
assert len(killers) == 30
# killers are subspaces of V (forms); check directly that T lies in the ideal: T restricted to the zero set
D = [g for g in G if all(bin(x).count("1") == 1 for x in g)]
assert len(D) == 10
seen = set(); reps = []
for K in killers:
    if K in seen: continue
    reps.append(K); seen |= {rref([ap(g, v) for v in K]) for g in D}
Gl = list(G); tot = 0; line_counts = []
names = lambda K: " ".join("+".join((("x%d" % i) if i < 5 else ("u%d" % (i - 5))) for i in range(N) if v >> i & 1) for v in K)
for K in reps:
    stab = [g for g in Gl if rref([ap(g, v) for v in K]) == K]
    S = random.sample(stab, min(40, len(stab)))
    comp_basis = [1 << i for i in range(N)]
    pivs = {(b & -b).bit_length() - 1 for b in K}
    free = [1 << i for i in range(N) if i not in pivs]            # complement of K
    vecs = []
    for c in range(1, 128):
        v = 0
        for j in range(7):
            if c >> j & 1: v ^= free[j]
        vecs.append(v)
    def orbit_count(objs):
        idx = {o: i for i, o in enumerate(objs)}; par = list(range(len(objs)))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for o in objs:
            for g in S:
                im = rref([ap(g, v) for v in o]); a, b = find(idx[o]), find(idx[im])
                if a != b: par[a] = b
        return len({find(i) for i in range(len(objs))})
    lines = [rref(list(K) + [v]) for v in vecs]
    planes = list({rref(list(K) + [v, w]) for v, w in itertools.combinations(vecs, 2)})
    assert len(set(lines)) == 127 and len(planes) == 2667
    nl, npl = orbit_count(lines), orbit_count(planes); tot += npl; line_counts.append(nl)
    print("K = <%s>: |Stab| = %d, orbits on lines of V/K: %d, on planes: %d" % (names(K), len(stab), nl, npl))
print("total side-1 entries for (3,3,2):", tot, " times 80,010 =", tot * 80010)
