"""Canonical first-digit constraints for p=7, using actual coordinate permutations."""
from itertools import permutations


def actions(lam):
    slopes = (0,1,pow(lam,-1,7))
    steps = (1,1,lam)
    for perm in permutations(range(3)):
        k = slopes[perm[0]]
        scale = (slopes[perm[1]]-k)%7
        if any((scale*r+k)%7 != slopes[perm[g]] for g,r in enumerate(slopes)):
            continue
        for flip in (0,1):
            for shift in range(7):
                mapping = [flip,1-flip]
                for g in range(3):
                    dest = perm[g]
                    for raw in range(7):
                        t = raw*pow(steps[g],-1,7)%7
                        v = scale*t
                        if flip:
                            v = slopes[dest]-v
                        mapping.append(2+7*dest+(steps[dest]*(v+shift))%7)
                yield perm,mapping


def relabel_digit(digit,perm):
    x,y=digit&1,digit>>1
    bits = (x,y,1^x^y)
    return bits[perm.index(0)]+2*bits[perm.index(1)]


def canonical_support(lam,products):
    target = sorted((a,2+b,9+(a+b)%7,16+(a+lam*b)%7) for a in range(2) for b in range(7))
    def word(pairs):
        result=[]
        for x,y,z,w in target:
            def contribution(g,h,i,j):
                m,n=tuple(sorted((g,h))),tuple(sorted((i,j)))
                return sum((m in left and n in right)+(n in left and m in right) for left,right in pairs)%2
            result.append(contribution(x,y,z,w)+2*contribution(x,z,y,w))
        return result
    images=[]
    from incidence import coordinate_maps
    for mapping in coordinate_maps(lam):
        image=[[{tuple(sorted((mapping[v],mapping[t]))) for v,t in side} for side in pair] for pair in products]
        images.append((word(image),image))
    return min(images,key=lambda entry:entry[0])[1]


if __name__ == "__main__":
    for lam in (2,3):
        target={(a,2+b,9+(a+b)%7,16+(a+lam*b)%7) for a in range(2) for b in range(7)}
        maps=list(actions(lam))
        assert len(set(tuple(m) for _,m in maps))==len(maps)
        elements={tuple(m) for _,m in maps}
        for _,m in maps:
            for _,n in maps:
                assert tuple(m[n[v]] for v in range(23)) in elements
        for perm,mapping in maps:
            assert len(set(mapping))==23
            assert {tuple(sorted(mapping[v] for v in q)) for q in target}==target
        anchor=min(target)
        for q in target:
            movers={p for p,m in maps if tuple(sorted(m[v] for v in q))==anchor}
            assert movers=={p for p,m in maps}
        print(lam,len(maps),[min(relabel_digit(d,p) for p,m in maps) for d in range(4)])


def word_actions(lam):
    target=sorted((a,2+b,9+(a+b)%7,16+(a+lam*b)%7) for a in range(2) for b in range(7))
    for perm,mapping in actions(lam):
        source=[None]*14
        for j,q in enumerate(target):
            dest=target.index(tuple(sorted(mapping[v] for v in q)))
            source[dest]=j
        yield source, [relabel_digit(d,perm) for d in range(4)]


def fixed_count(source,rename):
    left=set(range(14))
    count=1
    while left:
        j=next(iter(left))
        length=0
        while j in left:
            left.remove(j)
            j=source[j]
            length+=1
        valid=0
        for start in range(4):
            digit=start
            for _ in range(length):
                digit=rename[digit]
            valid+=digit==start
        count*=valid
    return count


if __name__=="__main__":
    for lam in (2,3):
        group=list(word_actions(lam))
        total=sum(fixed_count(*action) for action in group)
        assert total%len(group)==0
        print("lambda",lam,"full parity-word orbits",total//len(group))
