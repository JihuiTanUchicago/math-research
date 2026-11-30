from r12b import flattening
from dc import *
import random, itertools
rng=random.Random(16)
def rk(rows):
    return len(rank_basis([r for r in rows if r]))
ok=tot=0; indep=0; dist={}
for trial in range(120):
    N=rng.choice([10,12,14,16]); k=rng.choice([2,3,4,5]); m=N-k
    dens=rng.choice([0.08,0.2,0.5])
    ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    Q={mo for mo in ms if pc(mo&((1<<k)-1))>=2 and rng.random()<dens}
    if not Q: continue
    # B_ab : 2-forms on y-variables from the exactly-two-x part
    B={}
    for mo in Q:
        xs=mo&((1<<k)-1)
        if pc(xs)==2:
            a=(xs&-xs).bit_length()-1; b=xs.bit_length()-1; ys=mo>>k
            i=(ys&-ys).bit_length()-1; j=ys.bit_length()-1
            B.setdefault((a,b),set()).add((i,j))
    # g = dim span B_ab (as vectors over pairs)
    pidx={p:n for n,p in enumerate(itertools.combinations(range(m),2))}
    g=rk([sum(1<<pidx[p] for p in v) for v in B.values()])
    # H = sum (E_ab+E_ba) (x) B_ab, size k*m
    H=[0]*(k*m)
    for (a,b),v in B.items():
        for (i,j) in v:
            for (r,c) in [((a,i),(b,j)),((a,j),(b,i)),((b,i),(a,j)),((b,j),(a,i))]:
                H[r[0]*m+r[1]]^=1<<(c[0]*m+c[1])
    corankH=k*m-rk(H)
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: break
    _,_,rank=flattening(transform(Q,M),N)
    e=k*(N-1)-rank
    full=(g==k*(k-1)//2)
    pred=corankH+2*(k*(k-1)//2-g)
    tot+=1; indep+=full
    if full: ok+=(e==corankH)
    dist[(full,e==pred)]=dist.get((full,e==pred),0)+1
print("instances",tot,"with independent B_ab:",indep,"of which e == corank(H):",ok)
print("(B_ab independent, e == corank(H) + 2*(C(k,2)-g)) counts:",dist)
