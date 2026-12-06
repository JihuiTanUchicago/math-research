# Round 1180: empirical test of host domination (*) / C1179 on random small monotone circuits.
# Giant-part witness: m vertices, giant part (alpha m) and q = k-2 small parts; X = p-thinning of the complete
# (k-1)-partite host H. G = giant-internal pairs, H = host pairs. For a monotone g given as a layered threshold circuit,
# final output [N(x) >= c] with N = number of top-layer gates true; influences averaged over c in the central 20-80% range.
# Inf_G = P(g(X+i)=1, g(X)=0), i uniform in G; Inf_H = same, j uniform in host pairs absent from X. Reports ratio.
import numpy as np, sys
rng=np.random.default_rng(1180)
def witness(m,k,alpha):
    big=int(alpha*m); lab=np.empty(m,int); lab[:big]=0; lab[big:]=1+np.arange(m-big)%(k-2)
    iu=np.triu_indices(m,1); a,b=iu
    host=lab[a]!=lab[b]; giant=(lab[a]==0)&(lab[b]==0)
    return lab,a,b,host,giant
def layer_random(P,nG,F,rng):     # each gate: F random input positions
    return np.stack([rng.choice(P,F,replace=False) for _ in range(nG)])
def layer_dense(m,a,b,nG,s,rng):  # each gate: all pairs inside a random vertex set of size s (induced density)
    idx={}; 
    for t,(x,y) in enumerate(zip(a,b)): idx[(x,y)]=t
    out=[]
    for _ in range(nG):
        U=np.sort(rng.choice(m,s,replace=False)); out.append([idx[(U[i],U[j])] for i in range(s) for j in range(i+1,s)])
    return np.array(out)
def layer_star(m,a,b,nG,F,rng):   # each gate: F random pairs at a random vertex (degree-type)
    out=[]
    for _ in range(nG):
        v=rng.integers(m); others=np.setdiff1d(rng.choice(m,F+1,replace=False),[v])[:F]
        lo=np.minimum(v,others); hi=np.maximum(v,others); out.append(lo*m-lo*(lo+1)//2+(hi-lo-1))
    return np.array(out)
def evaluate(Xb,layers,thr):
    v=Xb
    for L,t in zip(layers,thr): v=(v[:,L].sum(2)>=t[None,:])
    return v.sum(1)
def run(m,k,alpha,p,kind,depth,nG,F,B=3000):
    lab,a,b,host,giant=witness(m,k,alpha); P=len(a); Gi=np.nonzero(giant)[0]
    layers=[]; thr=[]; width=P
    for d in range(depth):
        if d==0 and kind=='dense': L=layer_dense(m,a,b,nG,F,rng)
        elif d==0 and kind=='star': L=layer_star(m,a,b,nG,F,rng)
        else: L=layer_random(width,nG,min(F if d==0 else F, width),rng)
        layers.append(L); width=nG
        # calibrate thresholds: per-gate median of input count under X (ties broken upward)
        Xc=(rng.random((800,P))<p)&host[None,:]
        v=Xc
        for L2,t2 in zip(layers[:-1],thr): v=(v[:,L2].sum(2)>=t2[None,:])
        cnt=v[:,L].sum(2); thr.append(np.maximum(1,np.ceil(np.median(cnt,0)+0.5)).astype(int))
    X=(rng.random((B,P))<p)&host[None,:]
    i=Gi[rng.integers(len(Gi),size=B)]
    XG=X.copy(); XG[np.arange(B),i]=True
    j=np.empty(B,int)
    for t in range(B):
        cand=np.nonzero(host&~X[t])[0]; j[t]=cand[rng.integers(len(cand))]
    XH=X.copy(); XH[np.arange(B),j]=True
    N0=evaluate(X,layers,thr); NG=evaluate(XG,layers,thr); NH=evaluate(XH,layers,thr)
    cs=np.arange(int(np.quantile(N0,0.2)),int(np.quantile(N0,0.8))+1)
    iG=np.mean([np.mean((N0<c)&(NG>=c)) for c in cs]); iH=np.mean([np.mean((N0<c)&(NH>=c)) for c in cs])
    return iG,iH,(NG-N0).mean(),(NH-N0).mean()
out=[]
configs=[]
for m in (30,40,50):
    for kind in ('random','star','dense'):
        for depth in (1,2,3):
            F={'random':12,'star':10,'dense':6}[kind]
            configs.append((m,6,0.5,0.6,kind,depth,400,F))
for (m,k,alpha,p,kind,depth,nG,F) in configs:
    rs=[run(m,k,alpha,p,kind,depth,nG,F,B=2000) for _ in range(4)]   # 4 independent random circuits
    s=" | ".join(f"{iG:.4f}/{iH:.4f}={iG/max(iH,1e-9):.2f}" for iG,iH,_,_ in rs)
    line=f"m={m} kind={kind} depth={depth} gates={nG} F={F}: Inf_G/Inf_H per circuit: {s}; mean dN G {np.mean([r[2] for r in rs]):.2f} H {np.mean([r[3] for r in rs]):.2f}"
    out.append(line); print(line,flush=True)
open('r1180_out.txt','w').write("\n".join(out)+"\n")
