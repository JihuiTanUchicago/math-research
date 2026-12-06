#!/usr/bin/env python3
"""Audit run 68: MILESTONE_B_FILTERS_CLAUDE.md Sections 20 to 26 (rounds 1161 to 1167).
Modes: tr (Lemma TR: maximal K_k-free graphs that are not complete multipartite),
       cw (Lemma CW1 (c): range must use p0, not p1), sp (incident bound of 'Partial proof of GR'),
       gr (auditor Lemma GR-ind: exact E[e(S)/(1+cut(S))] over all graphs on <= 6 vertices, identity, pointwise bound),
       gr2 (Monte Carlo on probes in the range the notes left open), ext (auditor Lemma EXT: greedy extension).
Standard library only."""
import sys, itertools, random, math
from fractions import Fraction as Fr

def has_clique(adj, n, k):
    def rec(cands, need):
        if need == 0: return True
        for v in cands:
            if rec([w for w in cands if w > v and adj[v][w]], need - 1): return True
        return False
    return rec(list(range(n)), k)

def mode_tr():
    for k in (3, 4, 5):
        n = 5 + (k - 3)
        adj = [[0]*n for _ in range(n)]
        for i in range(5):
            j = (i + 1) % 5; adj[i][j] = adj[j][i] = 1
        for a in range(5, n):
            for b in range(n):
                if a != b: adj[a][b] = adj[b][a] = 1
        free = not has_clique(adj, n, k)
        maximal = True
        for a, b in itertools.combinations(range(n), 2):
            if not adj[a][b]:
                adj[a][b] = adj[b][a] = 1
                if not has_clique(adj, n, k): maximal = False
                adj[a][b] = adj[b][a] = 0
        # complete multipartite iff non-adjacency is transitive
        trans = all(not (not adj[a][b] and not adj[b][c] and adj[a][c])
                    for a, b, c in itertools.permutations(range(n), 3))
        print(f"k={k}: C5 join K_{k-3} on {n} vertices: K_k-free={free}, edge-maximal={maximal}, "
              f"complete multipartite={trans}")

def sample_cw(m, k, p, rng, alpha=None):
    """returns (adj of X, e) ; balanced if alpha None, else giant part"""
    perm = list(range(m)); rng.shuffle(perm)
    part = [0]*m
    if alpha is None:
        for i, v in enumerate(perm): part[v] = i % (k - 1)
        cand = [(a, b) for a in range(m) for b in range(a+1, m) if part[a] == part[b]]
    else:
        g = int(alpha*m)
        for i, v in enumerate(perm): part[v] = 0 if i < g else 1 + (i - g) % (k - 2)
        cand = [(a, b) for a in range(m) for b in range(a+1, m) if part[a] == part[b] == 0]
    adj = [[0]*m for _ in range(m)]
    for a in range(m):
        for b in range(a+1, m):
            if part[a] != part[b] and rng.random() < p: adj[a][b] = adj[b][a] = 1
    return adj, part, rng.choice(cand)

def ext_exists(adj, part, e, k, m):
    u, v = e
    parts = sorted(set(part) - {part[u]})
    cands = [[w for w in range(m) if part[w] == q and adj[u][w] and adj[v][w]] for q in parts]
    def rec(i, chosen):
        if i == len(cands): return True
        for w in cands[i]:
            if all(adj[w][x] for x in chosen) and rec(i+1, chosen+[w]): return True
        return False
    cands.sort(key=len)
    return rec(0, [])

def mode_cw():
    rng = random.Random(1)
    for (m, k, p0, p1) in ((40, 5, 0.1, 0.9), (60, 6, 0.1, 0.9), (60, 6, 0.6, 0.9)):
        lim1 = math.log(m)/math.log(1/p1); lim0 = math.log(m)/math.log(1/p0)
        ok = 0; T = 300
        for _ in range(T):
            p = rng.uniform(p0, p1)
            adj, part, e = sample_cw(m, k, p, rng)
            ok += ext_exists(adj, part, e, k, m)
        mu0 = (m/(k-1))**(k-2) * p0**(k*(k-1)//2 - 1)
        print(f"m={m} k={k} p in [{p0},{p1}]: log_(1/p1) m = {lim1:.1f}, log_(1/p0) m = {lim0:.2f}, "
              f"first moment at p0 = {mu0:.3g}, Pr[f(X+e)=1] = {ok}/{T}")

def mode_sp():
    for al in (Fr(1,2), Fr(1,3)):
        # triangle u,v,w ; given u,v in S: h = 2*[w not in S]
        contrib = al*al*(al*1 + (1-al)*Fr(1,3))
        claimed = al*al/((1-al)*(2+2+1))
        repaired = 2*al*al/((1-al)*(2+2))
        print(f"alpha={al}: triangle edge contribution = {contrib} = {float(contrib):.4f}; "
              f"claimed bound alpha^2/((1-alpha)(d_u+d_v+1)) = {float(claimed):.4f}; "
              f"repaired 2 alpha^2/((1-alpha)(d_u+d_v)) = {float(repaired):.4f}")

def exact_ratio(n, edges, al):
    tot = 0.0
    for S in range(1 << n):
        e = c = 0
        for a, b in edges:
            x = (S >> a) & 1; y = (S >> b) & 1
            if x and y: e += 1
            elif x != y: c += 1
        if e:
            s = bin(S).count("1")
            tot += al**s * (1-al)**(n-s) * e/(1+c)
    return tot

def mode_gr():
    for al in (0.5, 0.3, 0.7):
        for n in (2, 3, 4, 5, 6):
            pairs = list(itertools.combinations(range(n), 2))
            if n == 6 and al != 0.5:
                rng = random.Random(n); it = (rng.getrandbits(len(pairs)) for _ in range(4000))
            else:
                it = range(1, 1 << len(pairs))
            best = (0, None)
            for mask in it:
                edges = [pairs[i] for i in range(len(pairs)) if (mask >> i) & 1]
                v = exact_ratio(n, edges, al)
                if v > best[0]: best = (v, edges)
            print(f"alpha={al} n={n}: max E[e(S)/(1+cut(S))] = {best[0]:.4f} "
                  f"(alpha/(1-alpha) = {al/(1-al):.3f}) at |B| = {len(best[1])}")
    # identity of step 1 and pointwise bound of step 2 on random graphs
    rng = random.Random(7); worst = 0; maxdev = 0
    for _ in range(300):
        n = rng.randint(3, 9); al = rng.choice((0.3, 0.5, 0.7))
        pairs = [pr for pr in itertools.combinations(range(n), 2) if rng.random() < rng.choice((0.2, 0.5, 0.9))]
        nb = [[] for _ in range(n)]
        for a, b in pairs: nb[a].append(b); nb[b].append(a)
        K = math.ceil(2/(1-al))
        lhs = exact_ratio(n, pairs, al); rhs = 0.0
        for S in range(1 << n):
            pr = 1.0
            for v in range(n): pr *= al if (S >> v) & 1 else 1 - al
            cs = {v: sum((S >> w) & 1 for w in nb[v]) for v in range(n) if not (S >> v) & 1}
            T = sum(cs.values()); W = 0.0; extra = 0
            for v, c in cs.items():
                o = len(nb[v]) - c
                W += c/(1 + T - c + o)
                if 2*c > T and o < len(nb[v])/K: extra += len(nb[v])
            rhs += pr*W
            worst = max(worst, W - (2 + K + extra))
        rhs *= al/(2*(1-al))
        maxdev = max(maxdev, abs(lhs - rhs))
    print(f"step 1 identity: max |lhs - rhs| over 300 random graphs = {maxdev:.2e}")
    print(f"step 2 pointwise bound W <= 2 + K + sum d_v 1[D_v, E'_v]: max violation = {worst:.3f} (must be <= 0)")

def mode_gr2():
    rng = random.Random(3); m = 200; al = 0.5; T = 4000
    def probe(name, edges):
        tot = 0.0
        for _ in range(T):
            S = [rng.random() < al for _ in range(m)]
            e = c = 0
            for a, b in edges:
                if S[a] and S[b]: e += 1
                elif S[a] != S[b]: c += 1
            tot += e/(1+c)
        print(f"  {name:38s} |B| = {len(edges):5d}  E[e/(1+cut)] ~ {tot/T:.3f}")
    print(f"m = {m}, alpha = {al}, independent labels, {T} samples (bound of GR-dense: alpha/(1-alpha) = 1)")
    probe("matching of 5", [(2*i, 2*i+1) for i in range(5)])
    probe("perfect matching", [(2*i, 2*i+1) for i in range(m//2)])
    probe("union of 8 perfect matchings (circulant)", [(i, (i+d) % m) for i in range(m) for d in range(1, 5)])
    probe("clique on 12", list(itertools.combinations(range(12), 2)))
    probe("clique on 30", list(itertools.combinations(range(30), 2)))
    probe("20 disjoint K_5", [(5*t+a, 5*t+b) for t in range(20) for a, b in itertools.combinations(range(5), 2)])
    probe("K_{3,150}", [(a, 3+b) for a in range(3) for b in range(150)])
    probe("5 disjoint stars K_{1,30}", [(31*t, 31*t+1+j) for t in range(5) for j in range(30)])
    probe("K_6 plus perfect matching on the rest", list(itertools.combinations(range(6), 2)) + [(6+2*i, 7+2*i) for i in range(97)])

def mode_ext():
    rng = random.Random(5)
    for (m, k, p0, p1) in ((60, 4, 0.5, 0.75), (120, 4, 0.5, 0.75), (240, 4, 0.5, 0.75), (90, 5, 0.6, 0.85), (180, 5, 0.6, 0.85)):
        T = 300 if m <= 120 else 120; full = greedy = 0
        for _ in range(T):
            p = rng.uniform(p0, p1)
            adj, part, e = sample_cw(m, k, p, rng, alpha=0.5)
            full += ext_exists(adj, part, e, k, m)
            # greedy of Lemma EXT: first candidate in each part
            u, v = e; cands = [[w for w in range(m) if part[w] == q and adj[u][w] and adj[v][w]] for q in range(1, k-1)]
            ok = True
            for i in range(len(cands)):
                if not cands[i]: ok = False; break
                x = cands[i][0]
                for j in range(i+1, len(cands)): cands[j] = [w for w in cands[j] if adj[x][w]]
            greedy += ok
        s = 0.5*m/(k-2)
        print(f"giant part alpha=1/2, m={m} k={k} p in [{p0},{p1}]: s p0^(k-1) = {s*p0**(k-1):.1f}; "
              f"Pr[f(X+e)=1] = {full}/{T}; greedy succeeds {greedy}/{T}")

if __name__ == "__main__":
    {"tr": mode_tr, "cw": mode_cw, "sp": mode_sp, "gr": mode_gr, "gr2": mode_gr2, "ext": mode_ext}[sys.argv[1]]()
