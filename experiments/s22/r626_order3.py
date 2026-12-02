# R129 check (order 3): G = G0 join Y (|Y| = n-t-1), every edge 2-subdivided and 3-coloured,
# graph tensor with private vertex per edge (R100), plus k = |V_1| stars of size s = 2k in part 1.
# Claims: tau(H) = min(n, |Y|+VC(G0)) + |E(G)| + k ; |V_1| before stars = n + n|Y| + |E(G0)| = k ; Qtilde = 2k.
import random, numpy as np, cvxpy as cp, sys
sys.path.insert(0,'.')
from r625_srasym import tau
def build(G0,n,Y):
    vid={}; col={}
    def V(key,c):
        if key not in vid: vid[key]=len(vid); col[vid[key]]=c
        return vid[key]
    gedges=[]
    def edge(a,b):  # graph edge between vertex ids a,b with private in third colour
        c=3-col[a]-col[b]; p=V(('p',len(gedges)),c); e=[None]*3
        e[col[a]]=a; e[col[b]]=b; e[c]=p; gedges.append(tuple(e))
    for w in range(n): V(('g',w),0)
    for j in range(Y): V(('y',j),1)
    for (u,v) in G0:  # A-A path: x in B, y in C
        x=V(('s1',u,v),1); y=V(('s2',u,v),2)
        edge(vid[('g',u)],x); edge(x,y); edge(y,vid[('g',v)])
    for w in range(n):
        for j in range(Y):  # A - x(C) - y(A) - v(B)
            x=V(('t1',w,j),2); y=V(('t2',w,j),0)
            edge(vid[('g',w)],x); edge(x,y); edge(y,vid[('y',j)])
    k=sum(1 for v in col if col[v]==0); s=2*k
    for a in range(k):
        c=V(('a',a),0)
        for i in range(s):
            l=V(('l',a,i),1); p=V(('q',a,i),2); gedges.append((c,l,p))
    return gedges,len(vid),k,col
def qtilde(E):
    p=cp.Variable(len(E),nonneg=True); t=cp.Variable(); cons=[cp.sum(p)==1]
    for f in range(3):
        verts=sorted(set(e[f] for e in E)); idx={v:i for i,v in enumerate(verts)}
        M=np.zeros((len(verts),len(E)))
        for r,e in enumerate(E): M[idx[e[f]],r]=1
        cons.append(cp.sum(cp.entr(M@p))/np.log(2)>=t)
    cp.Problem(cp.Maximize(t),cons).solve()
    return 2**t.value
random.seed(626); ok=tot=0
for trial in range(10):
    n=random.randint(3,5)
    G0=[(u,v) for u in range(n) for v in range(u+1,n) if random.random()<0.6]
    if not G0: continue
    vc0=tau([(u,v) for u,v in G0],n)
    for t in sorted(set([max(0,vc0-1),vc0])):
        Y=n-t-1
        if Y<0: continue
        E,N,k,col=build(G0,n,Y)
        T=tau(E,N); Q=qtilde(E)
        nE=len(G0)+n*Y
        pred=min(n,Y+vc0)+nE+k
        assert k==n+n*Y+len(G0)
        eq=(T==round(Q)) and abs(Q-round(Q))<1e-3
        good=(T==pred) and abs(Q-2*k)<1e-2 and (eq==(vc0>t))
        tot+=1; ok+=good
        print(f"n={n} |E0|={len(G0)} VC0={vc0} t={t} |Y|={Y} tau={T} pred={pred} k={k} Qt={Q:.4f} sr==asym:{eq} VC0>t:{vc0>t}")
print(f"PASS {ok}/{tot}")
