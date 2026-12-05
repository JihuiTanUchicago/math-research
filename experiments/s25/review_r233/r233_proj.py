# R233 sanity: Q_p(T)>=k  vs  OR over |S|=min(k^2,n3) of Q_p(T[:,:,S])>=k ; also the 3-factor version.
import sys, random, itertools, time
sys.path.insert(0,'/home/claude/math-research/experiments/s25/review_r229')
from r229_q2 import Q_at_least
def sub(T,S,f):
    idx={s:i for i,s in enumerate(S)}; out={}
    for c,v in T.items():
        if c[f] in idx: c2=list(c); c2[f]=idx[c[f]]; out[tuple(c2)]=v
    return out
def Qge(T,ns,k,p):
    if not T: return k<=0
    r=Q_at_least(T,ns,k,p,tl=60); assert r is not None,'timeout'; return r
seed,p,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(seed); st={}; bad=0; t0=time.time()
for it in range(N):
    n1,n2=random.choice([(2,2),(2,3),(3,3)]); n3=random.choice([5,6]); k=2
    dens=random.choice([0.1,0.15,0.2,0.3])
    if random.random()<0.3:  # low-rank structured: sum of r random rank-ones
        T={}
        for _ in range(random.choice([1,2,3])):
            a=[random.randrange(p) for _ in range(n1)];b=[random.randrange(p) for _ in range(n2)];c=[random.randrange(p) for _ in range(n3)]
            for x,y,z in itertools.product(range(n1),range(n2),range(n3)):
                T[(x,y,z)]=(T.get((x,y,z),0)+a[x]*b[y]*c[z])%p
        T={c:v for c,v in T.items() if v}
    else:
        T={c:random.randrange(1,p) for c in itertools.product(range(n1),range(n2),range(n3)) if random.random()<dens}
    ns=(n1,n2,n3); full=Qge(T,ns,k,p); m=min(k*k,n3)
    proj=any(Qge(sub(T,S,2),(n1,n2,m),k,p) for S in itertools.combinations(range(n3),m))
    if full!=proj: bad+=1; print('MISMATCH',ns,T,full,proj,flush=True)
    st[full]=st.get(full,0)+1
print('p',p,'tests',N,'Q>=2 true/false',st,'mismatches',bad,'time %.0f'%(time.time()-t0))
