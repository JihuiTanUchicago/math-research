"""Independent finite consistency test on the 42 allowed coefficient slots."""
from itertools import product
from first_digit import canonical_support

def audit(lam):
    h=pow(lam,-1,7)
    allowed=[]
    for i in range(7):
        y,w,z=2+i,16+(lam*i)%7,9+(i+1-h)%7
        allowed.append([[(y,w),(0,z),(1,2+(i-h)%7)],[(w,z),(0,9+i),(1,y)]])
    slots=canonical_support(lam,allowed)
    target={tuple(sorted((a,2+b,9+(a+b)%7,16+(a+lam*b)%7)))
            for a in (0,1) for b in range(7)}
    terms={}
    for i,(left,right) in enumerate(slots):
        for j,q in enumerate(sorted(left)):
            for k,t in enumerate(sorted(right)):
                quartet=tuple(sorted(q+t))
                if len(set(quartet))==4:
                    terms.setdefault(quartet,[]).append((6*i+j,6*i+3+k))
    fixed={}
    for _ in range(43):
        before=len(fixed)
        for q in sorted(target|set(terms)):
            pairs=terms.get(q,[])
            free=sorted({v for pair in pairs for v in pair if v not in fixed})
            feasible=[]
            for vals in product((0,1),repeat=len(free)):
                env=fixed|dict(zip(free,vals))
                if (sum(env[x]*env[y] for x,y in pairs)%2)==int(q in target):
                    feasible.append(vals)
            if not feasible:
                print("lambda",lam,"local contradiction at quartet",q,"forced bits",len(fixed))
                return False
            for i,var in enumerate(free):
                if all(row[i]==feasible[0][i] for row in feasible):
                    fixed[var]=feasible[0][i]
        if before==len(fixed):
            break
    print("lambda",lam,"consistent after propagation, forced bits",len(fixed))
    return True

if __name__=="__main__":
    assert audit(2)
    assert not audit(3)
