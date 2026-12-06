#!/usr/bin/env python3
"""Audit run 74: independent recomputation of MILESTONE_B_FILTERS_CLAUDE.md Sections 64 to 69
(rounds 1205 to 1210: cyclotomic VTW hosts). Written from the definitions in the note, without
reading experiments/s41/r1205..r1210. Needs the compiled audit_r1205_r1210_clique.c:
  gcc -O2 -o mc audit_r1205_r1210_clique.c ; python3 audit_r1205_r1210_cyclotomic.py ./mc <mode> [timeout]
modes: rooted (Sec 65), single (Sec 64, 66, 69), double (Sec 67), square (Sec 68), p71 (Sec 64)."""
import sys, subprocess, itertools
MC = sys.argv[1]; MODE = sys.argv[2]; TL = sys.argv[3] if len(sys.argv) > 3 else "60"

def clique(vs, adj):
    """clique number of the subgraph induced on the vertex list vs (adj: dict v -> set)"""
    vs = list(vs)
    if not vs: return 0
    rows = ["".join("1" if (b in adj[a]) else "0" for b in vs) for a in vs]
    out = subprocess.run([MC, TL], input="%d\n%s\n" % (len(vs), "\n".join(rows)), capture_output=True, text=True).stdout.split()
    return None if out[0] == "TIMEOUT" else int(out[0])

def prim_root(p):
    fs = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fs))

def classes_prime(p, d):
    g = prim_root(p); cl = [set() for _ in range(d)]
    for e in range(p - 1): cl[e % d].add(pow(g, e, p))
    assert (p - 1) % d == 0 and (p - 1) in cl[0], "need -1 in the subgroup"
    return cl

def cayley_prime(p, S):
    return {v: {(v + s) % p for s in S} for v in range(p)}

def rooted(adj, x, rmax=4):
    """numbers of K_r, r = 1..rmax, inside N(0) cap N(x)"""
    cn = sorted(adj[0] & adj[x]); idx = {v: i for i, v in enumerate(cn)}
    nb = [sum(1 << idx[u] for u in adj[v] if u in idx and idx[u] > idx[v]) for v in cn]  # higher neighbours
    cnt = [len(cn), 0, 0, 0]
    for i in range(len(cn)):
        a = nb[i]; cnt[1] += bin(a).count("1")
        if rmax < 3: continue
        m = a
        while m:
            j = (m & -m).bit_length() - 1; m &= m - 1
            b = a & nb[j]; cnt[2] += bin(b).count("1")
            if rmax < 4: continue
            mm = b
            while mm:
                l = (mm & -mm).bit_length() - 1; mm &= mm - 1
                cnt[3] += bin(b & nb[l]).count("1")
    return cnt[:rmax]

def host_report(adj, cl, omit, rmax=2, do_clique=True):
    """cl: list of classes (sets of group elements, as vertex labels with identity 0)."""
    inc = [i for i in range(len(cl)) if i not in omit]
    rep = {i: min(cl[i]) for i in range(len(cl))}
    e = [rooted(adj, rep[i], rmax) for i in inc]
    emax = [max(c[r] for c in e) for r in range(rmax)]
    res = {}
    for c in omit:
        ne = rooted(adj, rep[c], rmax)
        res[c] = dict(nonedge=ne, edgemax=emax, margin=[emax[r] - ne[r] for r in range(rmax)])
    w = None
    if do_clique:
        ws = [clique(adj[0] & adj[rep[i]], adj) for i in inc]
        if None not in ws:
            w = 2 + max(ws)
            for c in omit:
                cw = clique(adj[0] & adj[rep[c]], adj)
                res[c]["cn_clique"] = cw
                res[c]["saturated"] = None if cw is None else (cw >= w - 1)
    return w, res

if MODE == "rooted":
    for p in (61, 97, 109, 157):
        cl = classes_prime(p, 6); S = set().union(*cl[1:]); adj = cayley_prime(p, S)
        w, res = host_report(adj, cl, [0], 4, False); print(p, res[0])
elif MODE == "single":
    for d, ps in ((6, (37, 61, 73, 97, 109, 157)), (4, (41, 73, 89, 97, 113, 137, 193, 233, 241, 257, 281))):
        for p in ps:
            cl = classes_prime(p, d); S = set().union(*cl[1:]); adj = cayley_prime(p, S)
            w, res = host_report(adj, cl, [0]); print("p", p, "d", d, "w", w, "2sqrt(p) %.1f" % (2 * p ** .5), res[0], flush=True)
elif MODE == "double":
    for p in (61, 73, 97, 109, 157):
        cl = classes_prime(p, 6)
        for om in ([0, 1], [0, 2], [0, 3]):
            S = set().union(*[cl[i] for i in range(6) if i not in om]); adj = cayley_prime(p, S)
            w, res = host_report(adj, cl, om, 1)
            print("p", p, "omit", om, "k", None if w is None else w + 1, {c: res[c].get("saturated") for c in om}, flush=True)
elif MODE == "p71":
    p, d = 71, 5; cl = classes_prime(p, d)
    for o in range(5):
        S = set().union(*[cl[i] for i in range(5) if i != o]); adj = cayley_prime(p, S)
        w, res = host_report(adj, cl, [o]); print("p 71 d 5 omit", o, "w", w, res[o], flush=True)
elif MODE == "square":
    for r in (5, 7, 11, 13):
        c = next(c for c in range(2, r) if pow(c, (r - 1) // 2, r) == r - 1)   # non-residue: F_r[t]/(t^2 - c)
        mul = lambda x, y: ((x[0] * y[0] + c * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)
        els = [(a, b) for a in range(r) for b in range(r)]; q = r * r
        def order(x):
            y, k = x, 1
            while y != (1, 0): y = mul(y, x); k += 1
            return k
        g = next(x for x in els if x != (0, 0) and order(x) == q - 1)
        pw = [(1, 0)]
        for _ in range(q - 2): pw.append(mul(pw[-1], g))
        num = {x: i for i, x in enumerate(els)}   # (0,0) -> vertex 0
        for d in [d for d in range(3, r + 2) if (r + 1) % d == 0]:
            cl = [set() for _ in range(d)]
            for e, x in enumerate(pw): cl[e % d].add(num[x])
            assert all(num[(a, 0)] in cl[0] for a in range(1, r))
            j = 1
            Sx = [x for e, x in enumerate(pw) if e % d != j]
            adj = {num[v]: {num[((v[0] + s[0]) % r, (v[1] + s[1]) % r)] for s in Sx} for v in els}
            w, res = host_report(adj, cl, [j], 2, q <= 121)
            print("q", q, "d", d, "w", w, res[j], "predicted codegree margin", -(d - 2) * (r + 1) // d - 1, flush=True)
elif MODE == "cm":
    # auditor Lemma CM: codegree margin = max_{e != 0} (e,e)_d - (0,0)_d - 2, where (i,j)_d = #{z in C_i : z + 1 in C_j}
    for d, ps in ((6, (37, 61, 73, 97, 109, 157, 181, 193, 229, 241, 277, 313)), (4, (41, 73, 89, 97, 113, 137, 193, 233, 241, 257, 281, 313)), (5, (71, 101, 131))):
        for p in ps:
            cl = classes_prime(p, d); S = set().union(*cl[1:]); adj = cayley_prime(p, S)
            diag = [sum(1 for z in cl[e] if (z + 1) % p in cl[e]) for e in range(d)]
            ne = len(adj[0] & adj[min(cl[0])]); ed = [len(adj[0] & adj[min(cl[i])]) for i in range(1, d)]
            f = (p - 1) // d
            assert ne == p - 2 * f + diag[0] and all(ed[c - 1] == p - 2 - 2 * f + diag[(-c) % d] for c in range(1, d))
            print("p", p, "d", d, "diag cyclotomic numbers", diag, "non-edge codegree", ne, "edge codegrees by class", ed,
                  "margin", max(ed) - ne, "= max(e,e) - (0,0) - 2 =", max(diag[1:]) - diag[0] - 2)
