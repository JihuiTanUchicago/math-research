#!/usr/bin/env python3
"""Audit run 338, pass 2 of row 26c-5g: the data sentence of the paragraph "Graph tensors" of
papers/subrank_complexity.tex (Section 5): 'Exact computation over F_3 confirms Q = nu for all 7 connected
3-colourable factor-critical graphs on 3 or 5 vertices with every proper colouring (15 tensors), and for the
prism C_3 x K_2 (Q = 3)'.  Written from the statement; experiments/s24/r966_fc.py was not read.
Usage: python3 audit_subrank_paper_sec5_pass2.py <path of the compiled audit_subrank_paper_sec5_pass2.c>"""
import sys, itertools, subprocess
exe = sys.argv[1]

def maxmatch(n, E, removed=()):
    best = 0
    def rec(i, used, k):
        nonlocal best
        best = max(best, k)
        for j in range(i, len(E)):
            a, b = E[j]
            if a in used or b in used or a in removed or b in removed: continue
            rec(j + 1, used | {a, b}, k + 1)
    rec(0, frozenset(), 0)
    return best

def connected(n, E):
    seen = {0}; todo = [0]
    while todo:
        v = todo.pop()
        for a, b in E:
            for x, y in ((a, b), (b, a)):
                if x == v and y not in seen: seen.add(y); todo.append(y)
    return len(seen) == n

def canon(n, E):
    return min(tuple(sorted(tuple(sorted((pm[a], pm[b]))) for a, b in E)) for pm in itertools.permutations(range(n)))

def colourings(n, E):
    """proper colourings with 3 colours up to Aut(G) x S_3"""
    auts = [pm for pm in itertools.permutations(range(n))
            if sorted(tuple(sorted((pm[a], pm[b]))) for a, b in E) == sorted(E)]
    seen = set(); out = []
    for col in itertools.product(range(3), repeat=n):
        if any(col[a] == col[b] for a, b in E): continue
        if col in seen: continue
        out.append(col)
        for pm in auts:
            for s in itertools.permutations(range(3)):
                c2 = [0] * n
                for v in range(n): c2[pm[v]] = s[col[v]]
                seen.add(tuple(c2))
    return out

def tensor(n, E, col):
    """cells of T_G: one cell per edge, its two vertices in their colour classes, a private index in the third"""
    idx = [dict(), dict(), dict()]
    def get(f, key): return idx[f].setdefault(key, len(idx[f]))
    for v in range(n): get(col[v], ('v', v))
    cells = []
    for e in E:
        a, b = e
        cell = [None] * 3
        cell[col[a]] = get(col[a], ('v', a)); cell[col[b]] = get(col[b], ('v', b))
        f = 3 - col[a] - col[b]; cell[f] = get(f, ('p', e))
        cells.append(tuple(cell))
    return [len(d) for d in idx], cells

def qge3(p, dims, cells, rot):
    d = [dims[(i + rot) % 3] for i in range(3)]
    line = "%d %d %d %d %d " % (p, d[0], d[1], d[2], len(cells)) + " ".join(
        "%d %d %d 1" % (c[rot % 3], c[(1 + rot) % 3], c[(2 + rot) % 3]) for c in cells)
    return int(subprocess.run([exe], input=line + "\n", capture_output=True, text=True).stdout.strip())

# 1. the graphs
classes = {}
for n in (3, 5):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        if not connected(n, E): continue
        if any(maxmatch(n, E, (v,)) != (n - 1) // 2 for v in range(n)): continue   # factor-critical
        classes.setdefault(canon(n, E), n)
graphs = []
for E, n in sorted(classes.items(), key=lambda t: (t[1], len(t[0]), t[0])):
    cols = colourings(n, list(E))
    if cols: graphs.append((n, list(E), cols))
print("connected factor-critical graphs on 3 or 5 vertices up to isomorphism:", len(classes),
      "; 3-colourable:", len(graphs), "; colourings up to Aut x S_3:", sum(len(g[2]) for g in graphs))

# 2. Q >= 3 ? over F_3 and F_2, three cyclic orders of the factors
bad = 0; ntens = 0
for n, E, cols in graphs:
    nu = maxmatch(n, E)
    for col in cols:
        dims, cells = tensor(n, E, col); ntens += 1
        res = {p: [qge3(p, dims, cells, r) if max(dims) <= 5 else None for r in range(3)] for p in (3, 2)}
        print("n=%d edges=%d colouring=%s format=%s nu=%d  Q>=3 over F_3 (3 factor orders): %s  over F_2: %s"
              % (n, len(E), "".join(map(str, col)), "x".join(map(str, dims)), nu, res[3], res[2]))
        if any(x != 0 for x in res[3] + res[2]): bad += 1
print("tensors:", ntens, "; tensors with some answer different from 'Q <= 2':", bad)

# 3. positive controls: graphs with nu = 3 must give Q >= 3 (Q >= nu), in all three factor orders
ctrl = [("path P6", 6, [(0,1),(1,2),(2,3),(3,4),(4,5)], (0,1,2,0,1,2)),
        ("path P6, two colours", 6, [(0,1),(1,2),(2,3),(3,4),(4,5)], (0,1,0,1,0,1)),
        ("C6", 6, [(0,1),(1,2),(2,3),(3,4),(4,5),(0,5)], (0,1,2,0,1,2)),
        ("triangle + pendant path of 3 edges", 6, [(0,1),(1,2),(0,2),(2,3),(3,4),(4,5)], (0,1,2,0,1,2))]
for name, n, E, col in ctrl:
    dims, cells = tensor(n, E, col)
    res = [qge3(3, dims, cells, r) if max(dims) <= 5 else None for r in range(3)]
    print("control %-36s format=%s nu=%d Q>=3 over F_3: %s" % (name, "x".join(map(str, dims)), maxmatch(n, E), res))
    assert all(x in (1, None) for x in res) and any(x == 1 for x in res)

# 4. the prism: every vertex lies in every maximum (perfect) matching and prism - v is one of the graphs above,
#    so Q(prism) <= Q(prism - v) + 1 = 3 by the reduction of the paragraph
prism = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
assert maxmatch(6, prism) == 3
E5 = [(a, b) for a, b in prism if 5 not in (a, b)]
assert canon(5, E5) in classes and maxmatch(5, E5) == 2
print("prism: nu = 3, prism - v is factor-critical on 5 vertices (in the list above): Q(prism) <= 2 + 1 = 3")
assert bad == 0
print("ALL OK")
