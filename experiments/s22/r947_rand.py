import sys, random, itertools
from collections import Counter
exec(open('r947_branch.py').read().split("if __name__=='__main__':")[0])
rng=random.Random(947); st=Counter()
for it in range(int(sys.argv[1])):
    nv=rng.randint(1,3); nc=rng.randint(1,3)
    CL=[[(rng.randrange(nv),rng.random()<0.5) for _ in range(3)] for _ in range(nc)]
    used=sorted({v for c in CL for v,_ in c}); m={v:i for i,v in enumerate(used)}; CL=[[(m[v],p) for v,p in c] for c in CL]; nv=len(used)
    try: cells=build(nv,len(CL))
    except AssertionError: st['improper']+=1; continue
    if cells is None: st['colour fail']+=1; continue
    H,dims=relabel(cells)
    t=sum(2*len([1 for c in CL for v,_ in c if v==x]) for x in range(nv))
    sat=any(all(any(a[v]==p for v,p in c) for c in CL) for a in itertools.product([False,True],repeat=nv))
    nu=nuind(H); st[('sat',sat,'nu-t',nu-t,'tight',tight(H))]+=1
print(st)
