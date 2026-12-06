# Round 1166: do degree/codegree statistics give a monotone test beating O(1/n) on the giant-part CLIQUE witness?
# Coupled samples: X (giant-part witness), Y = X + e. Statistic C_theta(x) = #edges uv with codeg(u,v) >= theta
# (monotone in x). For every monotone psi(w, c) (up-set in the (weight, C) plane), the coupled advantage is
# P(psi(W_X, C_X) = 0, psi(W_X + 1, C_Y) = 1). We fit the best up-set on half of the samples (DP over staircases)
# and evaluate it on the other half; report n * advantage.
import numpy as np, random
rng=np.random.default_rng(1166)
m=40; k=6; alpha=0.5; p0,p1=0.6,0.85; N=30000
n=m*(m-1)//2
big=int(alpha*m)
iu=np.triu_indices(m,1)
def sample():
    perm=rng.permutation(m); col=np.empty(m,int)
    col[perm[:big]]=0
    for i,v in enumerate(perm[big:]): col[v]=1+i%(k-2)
    p=rng.uniform(p0,p1)
    inter=(col[:,None]!=col[None,:])
    A=(rng.random((m,m))<p)&inter; A=np.triu(A,1); A=A|A.T
    giant=np.where(col==0)[0]
    u,v=rng.choice(giant,2,replace=False)
    B=A.copy(); B[u,v]=B[v,u]=True
    return A,B
res={}
thetas=[6,7,8,9]
W=[];CX={t:[] for t in thetas};CY={t:[] for t in thetas}
for s in range(N):
    A,B=sample()
    W.append(int(A[iu].sum()))
    for M,store in ((A,CX),(B,CY)):
        Mi=M.astype(np.int32); cod=Mi@Mi
        for t in thetas:
            store[t].append(int(((cod>=t)&M)[iu].sum()))
W=np.array(W)
def best_upset(w,cx,cy,idx_fit,idx_eval):
    ws=np.arange(w.min(),w.max()+2); cs=np.arange(min(cx.min(),cy.min()),max(cx.max(),cy.max())+2)
    off_w=ws[0]; off_c=cs[0]; Tn=len(cs)
    # gain(w, t_w, t_{w+1}) = #fit samples with w_X=w, c_X < t_w, c_Y >= t_{w+1}
    from collections import defaultdict
    by_w=defaultdict(list)
    for i in idx_fit: by_w[w[i]].append((cx[i]-off_c, cy[i]-off_c))
    # DP over w with state t (index into cs, t in 0..Tn), t nonincreasing in w
    INF=-10**9
    prev=np.zeros(Tn+1)  # best gain up to w-1 given t_{w}=t ... we do forward with pairs
    # simple DP: value[t] = best total for prefix ending with threshold t at current w
    val=np.zeros(Tn+1)
    choice=[]
    for wi,wv in enumerate(ws[:-1]):
        pts=by_w.get(wv,[])
        # contribution depends on t_w (=current) and t_{w+1} (=next <= current)
        cxs=np.array([a for a,b in pts],int) if pts else np.zeros(0,int)
        cys=np.array([b for a,b in pts],int) if pts else np.zeros(0,int)
        # cnt_lt[t] = #pts with cx < t ; for pair (t, t2): #pts with cx < t and cy >= t2
        newval=np.full(Tn+1,-1e18); arg=np.zeros(Tn+1,int)
        tgrid=np.arange(Tn+1)
        if len(cxs):
            M=(cxs[None,:]<tgrid[:,None])            # t x pts
            G=(cys[None,:]>=tgrid[:,None])           # t2 x pts
            gain=M.astype(np.int32)@G.T.astype(np.int32)  # gain[t,t2]
        else:
            gain=np.zeros((Tn+1,Tn+1),int)
        # t2 <= t (nonincreasing thresholds)
        tot=val[:,None]+gain
        tot=np.where(tgrid[None,:]<=tgrid[:,None],tot,-1e18)
        newval=tot.max(axis=0); arg=tot.argmax(axis=0)
        choice.append(arg); val=newval
    # reconstruct thresholds
    t=int(np.argmax(val)); th=[t]
    for arg in reversed(choice): t=int(arg[t]); th.append(t)
    th=th[::-1]  # thresholds for ws[0..]
    thr={ws[i]:th[i] for i in range(len(th))}
    ev=sum(1 for i in idx_eval if cx[i]-off_c<thr[w[i]] and cy[i]-off_c>=thr.get(w[i]+1,0))
    return ev/len(idx_eval)
idx=np.arange(N); rng.shuffle(idx); fit,ev=idx[:N//2],idx[N//2:]
out=[f"m={m} k={k} alpha={alpha} p in [{p0},{p1}] n={n} samples={N} (half fit, half evaluate)"]
# weight-only test (slice mass) for reference
out.append(f"weight threshold only: n * max_w P(W = w) = {n*np.bincount(W).max()/N:.2f}")
for t in thetas:
    cx=np.array(CX[t]); cy=np.array(CY[t])
    oneD=max(np.mean((cx<c)&(cy>=c)) for c in range(cx.min(),cy.max()+2))
    adv=best_upset(W,cx,cy,fit,ev)
    out.append(f"theta={t}: mean C_X={cx.mean():.1f}, sd={cx.std():.1f}; best 1D test n*adv={n*oneD:.2f}; best 2D up-set (held out) n*adv={n*adv:.2f}")
    print(out[-1],flush=True)
open('r1166_out.txt','w').write("\n".join(out)+"\n"); print(out[0]); print(out[1])
