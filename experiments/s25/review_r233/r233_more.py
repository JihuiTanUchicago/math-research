# (i) k=3, n3=10 (m=9 nontrivial); (ii) 3-factor corollary: Q>=2 iff some 4x4x4 coordinate subtensor has Q>=2 (5x5x5 inputs).
import sys, random, itertools, time
sys.path.insert(0,'/home/claude/math-research/experiments/s25/review_r229'); sys.path.insert(0,'.')
from r229_q2 import Q_at_least
def subS(T,Ss):
    idx=[{s:i for i,s in enumerate(S)} for S in Ss]; out={}
    for c,v in T.items():
        if all(c[f] in idx[f] for f in range(3)): out[tuple(idx[f][c[f]] for f in range(3))]=v
    return out
def Qge(T,ns,k,p):
    if not T: return False
    r=Q_at_least(T,ns,k,p,tl=120); assert r is not None; return r
mode,seed,p,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); random.seed(seed); st={}; bad=0; t0=time.time()
for it in range(N):
    if mode=='k3':
        ns=(3,3,10); k=3; dens=random.choice([0.1,0.15,0.2])
        T={c:random.randrange(1,p) for c in itertools.product(*map(range,ns)) if random.random()<dens}
        full=Qge(T,ns,k,p); proj=any(Qge(subS(T,[range(3),range(3),S]),(3,3,9),k,p) for S in itertools.combinations(range(10),9))
    else:
        ns=(5,5,5); k=2; dens=random.choice([0.04,0.06,0.08,0.12])
        T={c:random.randrange(1,p) for c in itertools.product(*map(range,ns)) if random.random()<dens}
        full=Qge(T,ns,k,p); proj=False
        for S1 in itertools.combinations(range(5),4):
            for S2 in itertools.combinations(range(5),4):
                for S3 in itertools.combinations(range(5),4):
                    if Qge(subS(T,[S1,S2,S3]),(4,4,4),k,p): proj=True;break
                if proj:break
            if proj:break
    if full!=proj: bad+=1; print('MISMATCH',T,full,proj,flush=True)
    st[full]=st.get(full,0)+1
    if time.time()-t0>400: break
print(mode,'p',p,'tests',it+1,'Q>=k true/false',st,'mismatches',bad,'time %.0f'%(time.time()-t0))
