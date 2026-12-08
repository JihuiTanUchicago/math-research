# Round 1557: exact check of the F2 identities for 3-edge subgraph counts:
#  e3(E) = E1*E2, #(P3+K2) = #P3*E1 + #Star3 + #Tri, #3K2 = E1*E2 + E1*#P3 + #P4 (all mod 2), #P3 = sum_v C(d_v, 2).
import itertools, random
def counts(n, E):
    Es = sorted(E); m = len(Es)
    tri = star = p4 = p3k2 = m3 = 0
    for t in itertools.combinations(Es, 3):
        vs = {}
        for e in t:
            for v in e: vs[v] = vs.get(v, 0) + 1
        nv = len(vs); degs = sorted(vs.values())
        if nv == 3: tri += 1
        elif nv == 4 and degs == [1, 1, 1, 3]: star += 1
        elif nv == 4: p4 += 1
        elif nv == 5: p3k2 += 1
        else: m3 += 1
    deg = [0] * n
    for a, b in Es: deg[a] += 1; deg[b] += 1
    p3 = sum(d * (d - 1) // 2 for d in deg)
    e1 = m; e2 = m * (m - 1) // 2; e3 = m * (m - 1) * (m - 2) // 6
    return tri, star, p4, p3k2, m3, p3, e1, e2, e3
if __name__ == "__main__":
    rng = random.Random(1557); bad = [0, 0, 0]; tot = 0
    for n in (5, 6, 7, 8):
        allE = list(itertools.combinations(range(n), 2))
        for _ in range(300):
            E = [e for e in allE if rng.random() < 0.5]
            tri, star, p4, p3k2, m3, p3, e1, e2, e3 = counts(n, E)
            tot += 1
            if (e3 - e1 * e2) % 2: bad[0] += 1
            if (p3k2 - p3 * e1 - star - tri) % 2: bad[1] += 1
            if (m3 - e1 * e2 - e1 * p3 - p4) % 2: bad[2] += 1
    print("graphs tested: %d (n = 5..8, 300 each)" % tot)
    print("violations: e3 = E1 E2: %d; P3+K2 identity: %d; 3K2 identity: %d" % tuple(bad))
