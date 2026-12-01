"""Search invertible cross-row pairings on coordinate pure spans."""
from itertools import permutations
from incidence import coordinate_maps


def triples(lam):
    return [tuple((i,7+(r+i)%7,14+(r+lam*i)%7)) for r in range(2) for i in range(7)]


def match_reps(lam):
    tri = triples(lam)
    blocks = [frozenset(q) for q in tri]
    maps = [tuple(blocks.index(frozenset(m[v+2]-2 for v in q)) for q in tri)
            for m in coordinate_maps(lam)]
    matching = {tuple(f) for f in permutations(range(7))
                if all(blocks[i] & blocks[7+f[i]] for i in range(7))}
    reps = []
    while matching:
        f = min(matching)
        orbit = set()
        for perm in maps:
            g = [None]*7
            for i,j in enumerate(f):
                a,b = sorted([perm[i],perm[7+j]])
                g[a] = b-7
            orbit.add(tuple(g))
        assert orbit <= matching
        matching -= orbit
        reps.append((f,len(orbit)))
    return reps


if __name__ == "__main__":
    for lam in (2,3):
        print("lambda",lam,"matching representatives and orbit sizes",match_reps(lam))
