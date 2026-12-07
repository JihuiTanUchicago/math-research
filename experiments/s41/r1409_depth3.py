# Round 1409: depth-3 circuit C = OR_j AND(h_j1, h_j2), h = OR_t AND(f_t, f'_t), f = OR of l-cliques
# over a random m-set. Switch types (two-sided, 0 -> 1): leaf f switch = small; AND switch with one input on
# in X = type of the switching input; AND switch with both inputs off in X = large; OR switch = small if
# some switching child is small, else large. Output switch is 'small-only' if its type is small.
# Bound to test: small-only <= 4 rho* ln(1/beta) / (1 - max P(AND_j(X))) (Lemma D3 (iii)).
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
def run(n,k,l,J,T,samples,seed=23,target=0.35):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and m+1<=n//3: m+=1
    def newf(): return rnd.sample(range(n),m)
    C=[[[ (newf(),newf()) for _ in range(T)] for _ in range(2)] for _ in range(J)]
    offX=0; small=0; large=0; fon=0; fsw=0; nf=0; hon=0; nh=0; andon=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        outX=False; outY=False; types=[]
        for gj in C:
            hX=[];hY=[];hT=[]
            for h in gj:
                xs=[];ys=[];ts=[]
                for U1,U2 in h:
                    a,b,c,d=fval(U1,l,adj),fval(U2,l,adj),fval(U1,l,Y),fval(U2,l,Y)
                    nf+=2; fon+=a+b; fsw+=(c and not a)+(d and not b)
                    x=a and b; y=c and d
                    t=None
                    if y and not x: t='small' if (a or b) else 'large'
                    xs.append(x); ys.append(y); ts.append(t)
                X_=any(xs); Y_=any(ys); nh+=1; hon+=X_
                t=None
                if Y_ and not X_: t='small' if 'small' in ts else 'large'
                hX.append(X_); hY.append(Y_); hT.append(t)
            x=hX[0] and hX[1]; y=hY[0] and hY[1]; andon+=x
            outX|=x; outY|=y
            if y and not x:
                if hX[0] or hX[1]: types.append(hT[0] if not hX[0] else hT[1])
                else: types.append('large')
        offX+= not outX
        if outY and not outX:
            if 'small' in types: small+=1
            else: large+=1
    beta=offX/samples; q=fon/nf; rho=(fsw/nf)/max(q,1e-9)
    return p,m,beta,(small+large)/samples,small/samples,large/samples,rho,hon/nh,andon/(samples*J)
for n,k,l,J,T,sm in [(16,5,3,6,3,2000),(24,5,3,8,3,1500),(32,5,3,10,4,1000),(16,6,3,6,3,2000),(24,6,3,8,3,1500),(32,6,3,10,4,1000)]:
    p,m,beta,adv,s,lg,rho,ph,pa=run(n,k,l,J,T,sm)
    b=4*rho*log(1/max(beta,1e-9))/(1-pa)
    print(f"n={n} k={k} J={J} T={T} p={p:.3f} m={m} P(h on)={ph:.3f} P(AND_j on)={pa:.3f} beta={beta:.3f} adv={adv:.4f} small-only={s:.4f} large={lg:.4f} rho*={rho:.3f} bound={b:.4f}")
    sys.stdout.flush()
