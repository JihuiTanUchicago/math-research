import itertools,random
rng=random.Random(154)
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
worst=99; n=0
for _ in range(20000):
    nv=rng.randint(4,8); E=[e for e in itertools.combinations(range(nv),2) if rng.random()<rng.choice([0.2,0.4,0.7])]
    if not E: continue
    dW=rng.randint(0,nv); w=[rng.randrange(1<<dW) if dW else 0 for _ in range(nv)]
    r=rk(list(w)); dimK=nv-r   # K = kernel of v -> w_v restricted to its image
    rows=[]
    for v,x in E:
        a,b=w[v],w[x]; val=0
        for i in range(dW):
            for j in range(i+1,dW):
                if ((a>>i&1)&(b>>j&1))^((a>>j&1)&(b>>i&1)): val|=1<<(i*8+j)
        rows.append(val)
    vc=min(len(c) for k in range(nv+1) for c in itertools.combinations(range(nv),k) if all(v in c or x in c for v,x in E))
    worst=min(worst,dimK+rk(rows)-vc); n+=1
print('samples',n,'min of dim K + rank - vc:',worst)
