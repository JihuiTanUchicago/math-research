#!/usr/bin/env python3
"""Second AI audit, run 348 (2026-12-21), pass 2 of proofs/LEMMA_K_IDEAS_CLAUDE.md.  Standard library only.

Usage:  python3 audits/scripts/audit_lemma_k_ideas_pass2.py [path of compiled audits/scripts/audit_subrank_decide.c]
(run from the repository root; without the argument part 1 is skipped).

1. Exact Q over F_2 (and F_3 where cheap) of the two degenerate cycle supports of the run 189 revision
   (item left open by pass 1), with the decider audit_subrank_decide.c.
2. The 'correct statement' of the run 189 revision, tested as a formula: for a linear support of value degree <= 2,
   every square minor det S(Phi)[I, J] equals, up to one global sign, the product over the connected components of
   the subgraph induced on I u J of
       0                            if the component has different numbers of rows and columns, or no perfect matching,
       its unique matching monomial if it is a path,
       M_1 + (-1)^(m-1) M_2         if it is a whole cycle with 2m edges.
   The prediction is computed from the graph only; the minor by the Leibniz expansion over Z.
3. Round 916 counts, recomputed from experiments/s22/r722_out/data.pkl with the author's enumeration
   (support, linear_ok, connected, has_pim of experiments/s22/review866/pat.py, imported with stub modules in place
   of pysat and sympy, which are not installed here) and an INDEPENDENT tightness test: Z is tight iff for no
   coordinate f and no two values v != v' of f the vector e_v - e_v' lies in the row space over Q of the
   cells-by-values incidence matrix (pat.tight uses a sympy null space instead).
"""
import itertools, random, subprocess, sys, types, pickle, time
from fractions import Fraction as Fr

def cycle_support(labels):
    m = len(labels) // 2; Z = []
    for i in range(m):
        Z.append((labels[2*i], i, i)); Z.append((labels[2*i + 1], (i + 1) % m, i))
    return Z

# ---------------- 1 ----------------
def record(Z, p, r):
    G = sorted({z[0] for z in Z}); n1 = len(G)
    n2 = max(z[1] for z in Z) + 1; n3 = max(z[2] for z in Z) + 1
    T = [[[0]*n3 for _ in range(n2)] for _ in range(n1)]
    for g, v, u in Z: T[G.index(g)][v][u] = 1
    return "%d %d %d %d %d " % (p, n1, n2, n3, r) + " ".join(
        str(T[i][j][k]) for i in range(n1) for j in range(n2) for k in range(n3)) + "\n"

if len(sys.argv) > 1:
    for name, lab, tests in (("6-cycle p r q p r q", "prqprq", [(2, 2), (2, 3), (3, 2), (3, 3)]),
                             ("8-cycle p q r s q p s r", "pqrsqpsr", [(2, 2), (2, 3), (3, 2)])):
        Z = cycle_support(lab)
        for p, r in tests:
            out = subprocess.run([sys.argv[1]], input=record(Z, p, r), capture_output=True, text=True).stdout.strip()
            print("1. %-24s F_%d  Q >= %d: %s" % (name, p, r, out), flush=True)
else:
    print("1. skipped (no decider given)")

# ---------------- 2 ----------------
def padd(a, b, s=1):
    c = dict(a)
    for m, x in b.items():
        c[m] = c.get(m, 0) + s * x
        if c[m] == 0: del c[m]
    return c
def pmul(a, b):
    c = {}
    for m, x in a.items():
        for n, y in b.items():
            k = tuple(sorted(m + n)); c[k] = c.get(k, 0) + x * y
            if c[k] == 0: del c[k]
    return c
def perm_sign(p):
    s = 1; p = list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]; p[i], p[j] = p[j], p[i]; s = -s
    return s
def leibniz(I, J, E):
    """E: dict (v, u) -> group label.  Determinant of the submatrix rows I, columns J, as dict monomial -> coefficient."""
    d = {}
    for perm in itertools.permutations(range(len(J))):
        mon = []
        for a, b in enumerate(perm):
            g = E.get((I[a], J[b]))
            if g is None: break
            mon.append(g)
        else:
            d = padd(d, {tuple(sorted(mon)): perm_sign(perm)})
    return d
def predicted(I, J, E):
    """Product formula from the graph alone (up to sign)."""
    nodes = [('v', i) for i in I] + [('u', j) for j in J]
    adj = {x: [] for x in nodes}
    for (v, u), g in E.items():
        if v in I and u in J:
            adj[('v', v)].append((('u', u), g)); adj[('u', u)].append((('v', v), g))
    seen = set(); prod = {(): 1}
    for x in nodes:
        if x in seen: continue
        comp = [x]; seen.add(x); st = [x]
        while st:
            y = st.pop()
            for z, _ in adj[y]:
                if z not in seen: seen.add(z); comp.append(z); st.append(z)
        rows = [y for y in comp if y[0] == 'v']; cols = [y for y in comp if y[0] == 'u']
        if len(rows) != len(cols): return {}
        nedges = sum(len(adj[y]) for y in comp) // 2
        if nedges == len(comp):                       # a whole cycle (all degrees 2), 2m edges
            m = len(rows); y = comp[0]; prev = None; order = []
            while True:                               # walk around the cycle, collecting labels in order
                nxt = [(z, g) for z, g in adj[y] if z != prev]
                if prev is None: nxt = nxt[:1]
                z, g = nxt[0]; order.append(g); prev, y = y, z
                if y == comp[0]: break
            M1 = {tuple(sorted(order[0::2])): 1}; M2 = {tuple(sorted(order[1::2])): 1}
            fac = padd(M1, M2, (-1) ** (m - 1))
        else:                                         # a path: peel leaves to get the unique perfect matching
            deg = {y: len(adj[y]) for y in comp}; alive = set(comp); mon = []; ok = True
            while alive:
                leaves = [y for y in alive if sum(1 for z, _ in adj[y] if z in alive) == 1]
                if not leaves: ok = False; break      # an isolated vertex is left
                y = leaves[0]; z, g = [(z, g) for z, g in adj[y] if z in alive][0]
                mon.append(g); alive -= {y, z}
            if not ok: return {}
            fac = {tuple(sorted(mon)): 1}
        prod = pmul(prod, fac)
        if not prod: return {}
    return prod
def random_support(n, rng):
    cells = list(itertools.product(range(n), repeat=3)); rng.shuffle(cells)
    Z = []; deg = {}
    for z in cells:
        if any(deg.get((t, z[t]), 0) >= 2 for t in range(3)): continue
        if any(sum(x == y for x, y in zip(z, w)) >= 2 for w in Z): continue
        Z.append(z)
        for t in range(3): deg[(t, z[t])] = deg.get((t, z[t]), 0) + 1
    return Z
def test_formula(Z):
    E = {(v, u): g for g, v, u in Z}
    assert len(E) == len(Z)
    V = sorted({v for v, u in E}); U = sorted({u for v, u in E})
    n = bad = wholecyc = 0
    for r in range(1, min(len(V), len(U)) + 1):
        for I in itertools.combinations(V, r):
            for J in itertools.combinations(U, r):
                d = leibniz(I, J, E); q = predicted(I, J, E); n += 1
                if d != q and d != {m: -c for m, c in q.items()}: bad += 1
                if len(q) > 1 or any(abs(c) > 1 for c in q.values()): wholecyc += 1
    return n, bad, wholecyc
rng = random.Random(348)
tot = bad = nontriv = nsup = 0
special = [cycle_support(l) for l in ("prqprq", "pqrsqpsr", "pqpq", "abcdef", "abcdefgh", "pqrpqr", "pqrstpqrst")]
# two disjoint cycles in one support (labels shared between the cycles)
special.append(cycle_support("prqprq") + [(g, v + 3, u + 3) for g, v, u in cycle_support("pqpq")])
for Z in special + [None] * 600:
    if Z is None:
        n = rng.choice((3, 4, 5)); Z = random_support(n, rng); Z = Z[:rng.randrange(3, len(Z) + 1)]
        # relabel the groups at random to force coincidences between matching monomials (linearity kept: a relabeling
        # that merges two groups is rejected if two cells then share two coordinates)
        if rng.random() < 0.5:
            G = sorted({z[0] for z in Z}); k = rng.randrange(1, len(G) + 1)
            f = {g: rng.randrange(k) for g in G}; Z2 = [(f[g], v, u) for g, v, u in Z]
            if len({(v, u) for g, v, u in Z2}) == len(Z2): Z = Z2
    a, b, c = test_formula(Z); tot += a; bad += b; nontriv += c; nsup += 1
print("2. product formula for minors: supports %d, minors %d, mismatches %d, minors with a whole-cycle factor "
      "that is not 0 or +-monomial: %d" % (nsup, tot, bad, nontriv), flush=True)
# negative control: the binomial sentence of round 914 ('M_1 +- M_2 with two distinct monomials') on the 6-cycle
E = {(v, u): g for g, v, u in cycle_support("prqprq")}
print("   control: 6-cycle p r q p r q full minor", leibniz((0, 1, 2), (0, 1, 2), E),
      "| 8-cycle p q r s q p s r full minor", leibniz((0, 1, 2, 3), (0, 1, 2, 3),
      {(v, u): g for g, v, u in cycle_support("pqrsqpsr")}))

# ---------------- 3 ----------------
for name in ("pysat", "pysat.solvers", "pysat.card", "sympy"):
    sys.modules[name] = types.ModuleType(name)
sys.modules["pysat.solvers"].Glucose4 = None
sys.modules["pysat.card"].CardEnc = None; sys.modules["pysat.card"].EncType = None
sys.path.insert(0, "experiments/s22/review866")
from pat import support, linear_ok, connected, has_pim

def tight_rowspace(cells):
    idx = {}
    for f in range(3):
        for v in sorted({c[f] for c in cells}): idx[(f, v)] = len(idx)
    n = len(idx); basis = {}                       # pivot column -> reduced row
    def reduce(row):
        row = row[:]
        for j in range(n):
            if row[j] and j in basis:
                c = row[j]; b = basis[j]
                row = [x - c * y for x, y in zip(row, b)]
        return row
    for c in cells:
        row = [Fr(0)] * n
        for f in range(3): row[idx[(f, c[f])]] = Fr(1)
        row = reduce(row)
        piv = next((j for j in range(n) if row[j]), None)
        if piv is not None:
            row = [x / row[piv] for x in row]; basis[piv] = row
    # full reduction needs rows reduced against later pivots too: reduce() loops over columns in increasing order and
    # a basis row may have nonzero entries at later pivot columns, which the loop meets later; correct as written.
    for f in range(3):
        vals = [k for k in idx if k[0] == f]
        for a, b in itertools.combinations(vals, 2):
            row = [Fr(0)] * n; row[idx[a]] = Fr(1); row[idx[b]] = Fr(-1)
            if not any(reduce(row)): return False
    return True
def acyclic(cells):
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for c in cells:
        a, b = f(('b', c[1])), f(('c', c[2]))
        if a == b: return False
        par[a] = b
    return True
# sanity of the tightness test on known cases
assert tight_rowspace([(i*2+j, j*2+k, k*2+i) for i in range(2) for j in range(2) for k in range(2)])   # supp <2,2,2>
assert tight_rowspace(cycle_support("prqprq")) and not tight_rowspace(cycle_support("pqpq"))
d = 5; T0 = time.time()
Ms, reps = pickle.load(open("experiments/s22/r722_out/data.pkl", "rb"))
st = dict(conn_lin=0, nopim=0, nopim_acyc=0, nopim_acyc_tight=0, nopim_cyc=0, nopim_cyc_tight_first2000=0,
          nopim_cyc_tight_all=0)
for orb in range(len(reps)):
    mb = [tuple(e) for e in reps[orb]]
    for mcs in Ms:
        cells = support(d, mb, [tuple(e) for e in mcs])
        if not linear_ok(cells) or not connected(cells): continue
        st['conn_lin'] += 1
        if has_pim(cells, d): continue
        st['nopim'] += 1
        t = tight_rowspace(cells)
        if acyclic(cells):
            st['nopim_acyc'] += 1; st['nopim_acyc_tight'] += t
        else:
            st['nopim_cyc'] += 1; st['nopim_cyc_tight_all'] += t
            if st['nopim_cyc'] <= 2000: st['nopim_cyc_tight_first2000'] += t
print("3. round 916 recount: orbits", len(reps), "matchings", len(Ms), st, "time %.0f s" % (time.time() - T0))
print("   round 916 text: conn_lin 64341, without PIM 43095, acyclic 37462 (36847 tight), 1832 of the first 2000 cyclic tight")
