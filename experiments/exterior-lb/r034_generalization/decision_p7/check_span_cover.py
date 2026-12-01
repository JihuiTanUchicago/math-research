"""Independently check every certificate byte by linear algebra on 7-bit vectors."""
import base64
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import sys
import zlib


@lru_cache(None)
def inverse_actions(rows):
    images = [[0]*128 for _ in range(2)]
    for v in range(128):
        direct = sum(((v & row).bit_count()%2)<<i for i,row in enumerate(rows))
        transpose = 0
        for i,row in enumerate(rows):
            if v>>i & 1:
                transpose ^= row
        images[0][direct] = v
        images[1][transpose] = v
    if len(set(images[0])) != 128:
        return None
    def action(v):
        return (images[0][v&127]<<7) | images[1][v>>7]
    return action


def run(encoded):
    data = zlib.decompress(base64.b64decode(Path(encoded).read_bytes()))
    cert = iter(data)
    triples = [frozenset((i,7+(r+i)%7,14+(r+3*i)%7)) for r in range(2) for i in range(7)]
    # Count every marked matching without using the C++ scanner.
    matches = [f for f in permutations(range(7)) if all(triples[i]&triples[7+j] for i,j in enumerate(f))]
    from incidence import coordinate_maps
    identity = {tuple(sorted(triples[i]&triples[i+7]))[0] for i in range(7)}
    orbit = set()
    target_quads = {(r,*sorted(v+2 for v in t)) for r in range(2)
                    for t in triples[7*r:7*r+7]}
    for m in coordinate_maps(3):
        assert sorted(m)==list(range(23))
        assert {tuple(sorted(m[v] for v in q)) for q in target_quads}==target_quads
        orbit.add(frozenset(m[v+2]-2 for v in identity))
    centers = {frozenset(next(iter(triples[i]&triples[j+7])) for i,j in enumerate(f)) for f in matches}
    assert centers==orbit and len(orbit)==24
    pairs = [(a,b) for a in range(21) for b in range(a)]
    counts = Counter()
    masks = range(1<<14)
    for word in masks:
        edges = []
        for i,t in enumerate(triples):
            center = t & triples[(i+7)%14]
            v = sorted(t-center)[word>>i&1]
            edges.append(center|{v})
        disjoint = [a|b for a,b in combinations(edges,2) if a.isdisjoint(b)]
        assert len(disjoint)==len(set(disjoint))
        sources = defaultdict(list)
        for i,e in enumerate(edges):
            for v in range(21):
                if v not in e:
                    sources[e|{v}].append((i,v))
        unknown = [(1<<14)-1]*21
        one = [[0]*21 for _ in range(2)]
        for t, slots in sources.items():
            if len(slots)==1:
                i,v = slots[0]
                unknown[v] ^= 1<<i
                for r in range(2):
                    if t in triples[7*r:7*r+7]:
                        one[r][v] |= 1<<i
        extra = [(i,j) for i in range(7) for j in range(7) if i!=j and edges[i]&edges[7+j]]
        for selection in range(1<<len(extra)):
            rows = [1<<i for i in range(7)]
            for bit,(i,j) in enumerate(extra):
                if selection>>bit&1:
                    rows[i] |= 1<<j
            action = inverse_actions(tuple(rows))
            code = next(cert)
            if code==255:
                assert action is None
                counts['singular']+=1
                continue
            assert action is not None and code<len(pairs)
            a,b=pairs[code]
            assert frozenset((a,b)) not in edges
            constant = 0
            for u,v in ((a,b),(b,a)):
                constant ^= (action(one[0][u]) & one[1][v]).bit_count()%2
                # Linear terms in each free slot and all bilinear terms.
                assert not (action(one[0][u]) & unknown[v])
                assert not (action(one[1][v]) & unknown[u])
                bits=unknown[u]
                while bits:
                    low=bits&-bits
                    assert not (action(low)&unknown[v])
                    bits ^= low
            assert constant==1
            counts['constant-one']+=1
    assert next(cert,None) is None
    print("matchings",len(orbit),"supports per marked matching",len(masks))
    print("independently checked",len(data),"certificate bytes",dict(counts))


if __name__=="__main__":
    run(sys.argv[1])
