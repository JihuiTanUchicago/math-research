"""Enumerate target coordinate symmetries and their local pairing actions."""
from itertools import permutations
from first_digit import relabel_digit, actions


def coordinate_maps(lam):
    quads=[(r,2+b,9+(r+b)%7,16+(r+lam*b)%7) for r in range(2) for b in range(7)]
    blocks=[set(q[1:]) for q in quads]
    edge={(i,j): next(iter(blocks[i]&blocks[7+j])) for i in range(7) for j in range(7) if blocks[i]&blocks[7+j]}
    neighbors=[frozenset(i for i in range(7) if (i,j) in edge) for j in range(7)]
    line={v:j for j,v in enumerate(neighbors)}
    assert len(edge)==21 and len(line)==7
    flip=next(m for perm,m in actions(lam) if m[0]==1)
    for f in permutations(range(7)):
        g=[line.get(frozenset(f[i] for i in n)) for n in neighbors]
        if None in g:
            continue
        m=list(range(23))
        for (i,j),v in edge.items():
            m[v]=edge[f[i],g[j]]
        for image in (m,[flip[v] for v in m]):
            assert len(set(image))==23
            yield image


def transforms(lam):
    quads=[(r,2+b,9+(r+b)%7,16+(r+lam*b)%7) for r in range(2) for b in range(7)]
    for m in coordinate_maps(lam):
        trans=[None]*14
        for i,q in enumerate(quads):
            image=[m[v] for v in q]
            dest=quads.index(tuple(sorted(image)))
            perm=[(v-2)//7 for v in image[1:]]
            trans[dest]=(i,tuple(relabel_digit(j,perm) for j in range(4)))
        yield trans


def fixed(t):
    left=set(range(14))
    count=1
    while left:
        i=next(iter(left))
        j=i
        product=list(range(4))
        while j in left:
            left.remove(j)
            j,rename=t[j]
            product=[product[rename[d]] for d in range(4)]
        count*=sum(product[d]==d for d in range(4))
    return count


if __name__=="__main__":
    for lam in (2,3):
        group=list(transforms(lam))
        assert len(set(map(tuple,group)))==len(group)
        total=sum(fixed(t) for t in group)
        assert total%len(group)==0
        print("lambda",lam,"maps",len(group),"word orbits",total//len(group))
