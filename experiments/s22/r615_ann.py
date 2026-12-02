import numpy as np, itertools, random
exec(open('r613_oblique.py').read().split('rng=random.Random(4)')[0])
def tensor_from(Phi,rng):
    vals=[sorted({e[f] for e in Phi},key=str) for f in range(3)]; dims=[len(v) for v in vals]
    T={tuple(vals[f].index(e[f]) for f in range(3)): rng.uniform(1,2) for e in Phi}; return T,dims
def ann_dim(T,dims):
    a,b,c=dims; nv=a*a+b*b+c*c; rows=[]
    for i,j,k in itertools.product(range(a),range(b),range(c)):
        r=np.zeros(nv)
        for i2 in range(a):
            if (i2,j,k) in T: r[i*a+i2]+=T[(i2,j,k)]
        for j2 in range(b):
            if (i,j2,k) in T: r[a*a+j*b+j2]+=T[(i,j2,k)]
        for k2 in range(c):
            if (i,j,k2) in T: r[a*a+b*b+k*c+k2]+=T[(i,j,k2)]
        rows.append(r)
    M=np.array(rows); return nv-np.linalg.matrix_rank(M,tol=1e-8)
def diag_dim(T,dims):
    a,b,c=dims; M=np.array([[1 if (x==i or y==a+j or z==a+b+k) else 0 for x,y,z in [(t,t,t) for t in range(a+b+c)]] for (i,j,k) in T])
    rows=[]
    for (i,j,k) in T:
        r=np.zeros(a+b+c); r[i]=1; r[a+j]=1; r[a+b+k]=1; rows.append(r)
    return a+b+c-np.linalg.matrix_rank(np.array(rows))
rng=random.Random(2); out=[]
for t in range(12):
    n=rng.randint(3,4); m=rng.randint(2,5)
    cls=[tuple(rng.choice([1,-1])*v for v in rng.sample(range(1,n+1),3)) for _ in range(m)]
    Phi=build(n,cls); T,d=tensor_from(Phi,rng)
    print(f"n={n} m={m} NAE-sat={nae_sat(n,cls)} dims={d} dim g_T={ann_dim(T,d)} diagonal-torus dim={diag_dim(T,d)}",flush=True)
