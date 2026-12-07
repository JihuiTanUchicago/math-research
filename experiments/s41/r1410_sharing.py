# Round 1410: sharing in depth 3. Pool of I inner ANDs (each AND of two l-clique ORs over random m-sets);
# pool of H h-gates, each the OR of T inner ANDs drawn from the pool (inner fan-out phi_in = H*T/I);
# J outer ANDs, each AND of two distinct h's (outer fan-out phi_out = 2J/H); output = OR of outer ANDs.
# Types as in r1409. Reports small-only / (4 rho* ln(1/beta)/(1-m)^2).
import random, itertools, sys
from math import comb, log
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def fval(U,l,adj): return any(isclq(T,adj) for T in itertools.combinations(U,l))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,I,H,T,J,samples,seed=29,target=0.35):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and m+1<=n//3: m+=1
    inner=[(rnd.sample(range(n),m),rnd.sample(range(n),m)) for _ in range(I)]
    hs=[rnd.sample(range(I),T) for _ in range(H)]
    outs=[tuple(rnd.sample(range(H),2)) for _ in range(J)]
    offX=small=large=0; fon=fsw=nf=0; mx=0.0; andon=[0]*J
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        iv=[]
        for U1,U2 in inner:
            a,b,c,d=fval(U1,l,adj),fval(U2,l,adj),fval(U1,l,Y),fval(U2,l,Y)
            nf+=2; fon+=a+b; fsw+=(c and not a)+(d and not b)
            x=a and b; y=c and d
            iv.append((x,y,('small' if (a or b) else 'large') if (y and not x) else None))
        hv=[]
        for h in hs:
            X_=any(iv[t][0] for t in h); Y_=any(iv[t][1] for t in h)
            ts=[iv[t][2] for t in h]
            hv.append((X_,Y_,('small' if 'small' in ts else 'large') if (Y_ and not X_) else None))
        outX=outY=False; types=[]
        for idx,(a,b) in enumerate(outs):
            x=hv[a][0] and hv[b][0]; y=hv[a][1] and hv[b][1]; andon[idx]+=x
            outX|=x; outY|=y
            if y and not x:
                if hv[a][0]: types.append(hv[b][2])
                elif hv[b][0]: types.append(hv[a][2])
                else: types.append('large')
        offX+= not outX
        if outY and not outX:
            if 'small' in types: small+=1
            else: large+=1
    beta=offX/samples; rho=(fsw/nf)/max(fon/nf,1e-9); m_=max(andon)/samples
    b=4*rho*log(1/max(beta,1e-9))/(1-m_)**2
    return p,beta,small/samples,large/samples,rho,b
print("n k  I  H T  J phi_in phi_out beta small-only large rho* bound ratio")
for n,k in [(24,5),(32,5),(32,6)]:
    for I,H,T,J in [(48,16,3,8),(48,16,3,16),(48,16,3,32),(48,16,3,64),(24,16,3,16),(12,16,3,16)]:
        p,beta,s,lg,rho,b=run(n,k,3,I,H,T,J,800)
        print(f"{n} {k} {I:2d} {H} {T} {J:2d} {H*T/I:4.1f} {2*J/H:4.1f} {beta:.3f} {s:.4f} {lg:.4f} {rho:.3f} {b:.4f} {s/max(b,1e-9):.2f}")
        sys.stdout.flush()
