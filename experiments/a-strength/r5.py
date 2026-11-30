from r3 import cover, vc, hide
from dc import *
import itertools, random, time, sys
rng=random.Random(11)
t0=time.time(); bad=0; done=0
allE=list(itertools.combinations(range(6),2))
while time.time()-t0<330 and done<14:
    m=rng.choice([5,6,7]); E=tuple(sorted(rng.sample(allE,m)))
    used=sorted({v for e in E for v in e}); idx={v:i for i,v in enumerate(used)}; n=len(used)
    E=[(idx[a],idx[b]) for a,b in E]; v=vc(n,E)
    T={(1<<i)|(1<<j)|(1<<(n+e)) for e,(i,j) in enumerate(E)}; N3=n+m
    s1=cover(hide(T,N3),N3,3,1,v)
    Q={t|(1<<N3) for t in T}; N4=N3+1
    b2=cover(hide(Q,N4),N4,4,2,v+1)
    done+=1; bad+=(s1!=v)+(b2!=v+1)
    print("n",n,"m",m,"VC",v,"slice",s1,"b2",b2,"%.0fs"%(time.time()-t0),flush=True)
print("larger graphs",done,"failures",bad)
