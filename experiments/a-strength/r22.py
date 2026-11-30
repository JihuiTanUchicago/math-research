import random, itertools
from dc import rank_basis
rng=random.Random(24)
def corankH(k,m):
    H=[0]*(k*m)
    for a in range(k):
        for b in range(a+1,k):
            for i in range(m):
                for j in range(i+1,m):
                    if rng.random()<0.5:
                        for (r,c) in (((a,i),(b,j)),((a,j),(b,i)),((b,i),(a,j)),((b,j),(a,i))):
                            H[r[0]*m+r[1]]^=1<<(c[0]*m+c[1])
    return k*m-len(rank_basis([h for h in H if h]))
print("corank(H) distribution for uniformly random B_ab (trials=400): fraction with corank 0/1/2/3/4+ ; max")
for k in (2,3,4,5,6):
    for m in (6,9,12,20):
        if k*m>90: continue
        cs=[corankH(k,m) for _ in range(400)]
        d=[sum(1 for c in cs if c==v)/400 for v in range(4)]+[sum(1 for c in cs if c>=4)/400]
        print(" k=%d m=%2d size=%3d : "%(k,m,k*m)+" ".join("%.3f"%x for x in d)+"  max %d"%max(cs),flush=True)
