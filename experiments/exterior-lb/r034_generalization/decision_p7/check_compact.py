"""Independent local exterior multiplication and finite support control certificates."""
from itertools import product
from first_digit import canonical_support


def wedge(left, right):
    out = set()
    for a in left:
        for b in right:
            if not a & b:
                out.symmetric_difference_update({a | b})
    return out


def check_identity():
    vectors = [{1 << i for i in range(4) if mask >> i & 1} for mask in range(16)]
    for u, v, c, d in product(vectors, repeat=4):
        assert not wedge(wedge(u, v), wedge(u, c) ^ wedge(v, d))
    print("pure four-coordinate specializations verified:", 16**4)


def support_check(lam):
    h = pow(lam, -1, 7)
    slots = []
    for i in range(7):
        y,w,z = 2+i,16+lam*i%7,9+(i+1-h)%7
        slots.append([[(y,w),(0,z),(1,2+(i-h)%7)],[(w,z),(0,9+i),(1,y)]])
    slots = canonical_support(lam, slots)
    target = {frozenset((r,2+i,9+(r+i)%7,16+(r+lam*i)%7)) for r in range(2) for i in range(7)}
    sources = {}
    for i, (left,right) in enumerate(slots):
        for a,b in product(left,right):
            q = frozenset(a+b)
            if len(q)==4:
                sources.setdefault(q,[]).append(((i,0,a),(i,1,b)))
    forced = set()
    reasons = {}
    for q in target:
        if len(sources.get(q,[]))==1:
            forced.update(sources[q][0])
            for slot in sources[q][0]:
                reasons[slot] = sorted(q)
    # A target coefficient with no available source is itself a contradiction.
    absent = target - sources.keys()
    print("lambda",lam,"forced bits from singleton targets",len(forced),
          "unsupported targets",len(absent))
    if absent:
        print("missing quartet",min(sorted(q) for q in absent))
        assert lam==3
        return
    # In the nonharmonic support a zero target can have a single forced product.
    wrong = [sorted(q) for q,terms in sources.items() if q not in target
             and all(a in forced and b in forced for a,b in terms) and len(terms)%2]
    print("forced spurious quartets",len(wrong),"first",min(wrong,default=None))
    if lam==2:
        assert target=={q for q,terms in sources.items() if len(terms)%2}
    else:
        assert wrong
        for pair in sources[frozenset(min(wrong))]:
            for slot in pair:
                print("slot",slot,"forced by target",reasons[slot])


if __name__=="__main__":
    check_identity()
    for lam in (2,3):
        support_check(lam)
