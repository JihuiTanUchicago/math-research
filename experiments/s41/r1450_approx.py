# Round 1450: approximating the triangle-threshold gate [T >= t] (t = null median) on the slice by unions of clique terms.
import numpy as np, math, itertools
rng=np.random.default_rng(1450)
def sample(n,m,k,planted):
    iu=np.triu_indices(n,1); M=len(iu[0]); A=np.zeros((n,n),dtype=np.int64)
    if planted:
        K=rng.choice(n,k,replace=False); S=np.zeros(n,bool); S[K]=True
        inK=S[iu[0]]&S[iu[1]]; a=np.nonzero(inK)[0]; b=np.nonzero(~inK)[0]
        ch=np.concatenate([a,rng.choice(b,m-len(a),replace=False)])
    else: ch=rng.choice(M,m,replace=False)
    A[iu[0][ch],iu[1][ch]]=1; return A+A.T
def omega_ge(A,W,l):
    # does G[W] contain an l-clique (OR of all l-clique terms inside W)
    W=list(W); adj=A
    def ext(cl,cand):
        if len(cl)==l: return True
        for i,v in enumerate(cand):
            if ext(cl+[v],[u for u in cand[i+1:] if adj[v,u]]): return True
        return False
    return ext([],W)
n,k,T=40,5,1500; M=n*(n-1)//2; m=round(math.exp(-2)*M)
tri=[t for t in itertools.combinations(range(n),3)]
Xs=[sample(n,m,k,False) for _ in range(T)]; Ys=[sample(n,m,k,True) for _ in range(T)]
TX=np.array([np.trace(A@A@A)//6 for A in Xs]); TY=np.array([np.trace(A@A@A)//6 for A in Ys])
t=np.median(TX); gX=TX>=t; gY=TY>=t
print(f"n={n} k={k} m={m}: t={t}, P_X[g]={gX.mean():.3f}, P_Y[g]={gY.mean():.3f}")
res=[]
def ev(name,aX,aY):
    aX=np.array(aX); aY=np.array(aY)
    res.append((np.mean(aX!=gX),name,np.mean(aX&~gX),np.mean(~aX&gX),np.mean(aY!=gY)))
ev("constant 0",[False]*T,[False]*T); ev("constant 1",[True]*T,[True]*T)
for R in [5,10,20,40,80,160]:
    idx=rng.choice(len(tri),R,replace=False); sel=[tri[i] for i in idx]
    f=lambda A:any(A[a,b] and A[a,c] and A[b,c] for a,b,c in sel)
    ev(f"OR of {R} random triangle terms",[f(A) for A in Xs],[f(A) for A in Ys])
for w,l in [(12,3),(15,3),(20,4),(40,4),(40,5)]:
    W=range(w); f=lambda A:omega_ge(A,W,l)
    ev(f"omega(G[{w} vertices])>={l}",[f(A) for A in Xs],[f(A) for A in Ys])
for e,name,pos,neg,ey in sorted(res):
    print(f"{name:34s} err_X={e:.3f} (pos {pos:.3f}, neg {neg:.3f})  err_Y={ey:.3f}")
