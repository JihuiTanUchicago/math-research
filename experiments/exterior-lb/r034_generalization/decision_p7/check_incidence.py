"""Test the induced action against direct coordinate substitutions on test lifts."""
from collections import Counter
from random import Random
from incidence import coordinate_maps, transforms


def targets(lam):
    return sorted((a,2+b,9+(a+b)%7,16+(a+lam*b)%7) for a in range(2) for b in range(7))


def balance(q):
    x,y,z,w=q
    return [((x,y),(z,w)),((x,z),(y,w)),((x,w),(y,z))]


def trial(lam,word):
    quads=targets(lam)
    pairs=[]
    for q,d in zip(quads,word):
        bits=(d&1,d>>1,1^(d&1)^(d>>1))
        pairs.extend(pair for pair,bit in zip(balance(q),bits) if bit)
    for mapping,action in zip(coordinate_maps(lam),transforms(lam),strict=True):
        terms=Counter()
        for left,right in pairs:
            halves=[tuple(sorted(mapping[i] for i in half)) for half in (left,right)]
            terms[tuple(sorted(halves))]+=1
        measured=[]
        for q in quads:
            bits=[terms[tuple(sorted(pair))]%2 for pair in balance(q)]
            assert sum(bits)%2==1
            measured.append(bits[0]+2*bits[1])
        assert measured==[rename[word[i]] for i,rename in action]


if __name__=="__main__":
    rng=Random(4707)
    for lam in (2,3):
        for d in range(4):
            trial(lam,[d]*14)
        for i in range(20):
            trial(lam,[rng.randrange(4) for _ in range(14)])
        print("lambda",lam,"direct action checks",24*len(list(coordinate_maps(lam))))
