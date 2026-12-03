"""Exact linear feasibility census across all scalar masks with calibrated mixed parts."""
from collections import Counter
from uf_check import system


def rotate(m):
    return ((m<<2)&16383)|(m>>12)


if __name__=="__main__":
    seen=set()
    by_weight=Counter()
    reps=0
    for m in range(1<<14):
        if m in seen: continue
        orbit={m}
        v=rotate(m)
        while v!=m:
            orbit.add(v)
            v=rotate(v)
        assert not orbit&seen
        seen|=orbit
        reps+=1
        solution=system(m,3,True)
        by_weight[m.bit_count(),None if solution is None else solution[1]]+=len(orbit)
    assert len(seen)==1<<14
    print("masks",len(seen),"orbits",reps)
    for (weight,n),count in sorted(by_weight.items(),key=lambda x:(x[0][0],-1 if x[0][1] is None else x[0][1])):
        print("weight",weight,"affine dimension",n,"masks",count)
