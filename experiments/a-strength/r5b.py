from pipe import *
import itertools, random
rng=random.Random(21)
def compress(T,keep):
    pos={v:i for i,v in enumerate(keep)}
    out=set()
    for m in T:
        out.add(sum(1<<pos[i] for i in range(64) if m>>i&1))
    return out
def eval_mixed(Om,Qp,extra,N,k):
    z=0
    for r in range(len(extra)+1):
        for S in itertools.combinations(extra,r):
            vs=0; ok=True
            for m in S:
                if vs&m: ok=False;break
                vs|=m
            if not ok: continue
            keep=[i for i in range(N) if not vs>>i&1]; n=len(keep)
            if n==0: z^=1; continue
            Or=compress({m for m in Om if not m&vs},keep); Qr=compress({m for m in Qp if not m&vs},keep)
            U=None
            for kk in range(k+1):
                U=Search(Qr,n,kk).run() if Qr else []
                if U is not None: break
            z^=evaluate(Or,Qr,n,U)
    return z
ok=tot=nz=0
for N,k,t in [(10,2,2),(10,2,3),(12,2,3),(12,3,3),(12,3,4)]:
    for _ in range(12):
        Qp,_=planted(N,k,0.3,rng)
        monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        extra=[m for m in rng.sample(monos,t) if m not in Qp]
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.5}
        z=eval_mixed(Om,Qp,extra,N,k); zb=brute(Om,Qp|set(extra),N)
        tot+=1; ok+=z==zb; nz+=zb
print("mixed class agreement",ok,"/",tot,"nonzero",nz)
