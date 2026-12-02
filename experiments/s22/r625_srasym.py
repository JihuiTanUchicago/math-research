# R128 check: hub hypergraph H(G,m) + m stars of size s=2m.
# tau(H) = min(m, VC(G)) + m (ILP), asymptotic sr = Qtilde = 2^{max_P min_f H(P_f)} = 2m (cvxpy).
import random, itertools, numpy as np, cvxpy as cp
from scipy.optimize import milp, LinearConstraint, Bounds
def build(G, col, m):
    E=[]; vid={}
    def V(key):
        if key not in vid: vid[key]=len(vid)
        return vid[key]
    for i in range(m):
        for (u,v) in G:
            e=[None]*4; e[0]=V(('z',i))
            e[1+col[u]]=V(('g',u)); e[1+col[v]]=V(('g',v))
            k=3-col[u]-col[v]; e[1+k]=V(('p',i,u,v))
            E.append(tuple(e))
    s=2*m
    for a in range(m):
        for j in range(s):
            E.append((V(('a',a)),V(('f2',a,j)),V(('f3',a,j)),V(('f4',a,j))))
    return E,len(vid)
def tau(E,n):
    A=np.zeros((len(E),n))
    for r,e in enumerate(E):
        for v in e: A[r,v]=1
    res=milp(c=np.ones(n),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(n),bounds=Bounds(0,1))
    return round(res.fun)
def vc(G,nv):
    return tau([(u,v) for u,v in G],nv)
def qtilde(E):
    p=cp.Variable(len(E),nonneg=True); t=cp.Variable(); cons=[cp.sum(p)==1]
    for f in range(4):
        verts=sorted(set(e[f] for e in E))
        M=np.zeros((len(verts),len(E))); idx={v:i for i,v in enumerate(verts)}
        for r,e in enumerate(E): M[idx[e[f]],r]=1
        cons.append(cp.sum(cp.entr(M@p))/np.log(2)>=t)
    cp.Problem(cp.Maximize(t),cons).solve()
    return 2**t.value
if __name__=="__main__":
  random.seed(625); ok=0; tot=0
  for trial in range(12):
      nv=random.randint(4,7); col=[random.randrange(3) for _ in range(nv)]
      G=[(u,v) for u in range(nv) for v in range(u+1,nv) if col[u]!=col[v] and random.random()<0.5]
      if not G: continue
      used=sorted(set(itertools.chain(*G)))
      t=vc(G,nv)
      for m in [max(1,t-1),t,t+1]:
          E,n=build(G,col,m); T=tau(E,n); Q=qtilde(E)
          pred=min(m,t)+m; eq=(T==round(Q)) and abs(Q-round(Q))<1e-3
          tot+=1; ok+= (T==pred) and abs(Q-2*m)<1e-2 and (eq==(t>=m))
          print(f"|E(G)|={len(G)} VC={t} m={m} tau(H)={T} pred={pred} Qtilde={Q:.4f} 2m={2*m} sr==asym:{eq} VC>=m:{t>=m}")
  print(f"PASS {ok}/{tot}")
