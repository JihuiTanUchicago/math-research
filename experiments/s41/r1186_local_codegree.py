# Round 1186: a degree-gated local codegree test at one vertex v on the giant-part CLIQUE witness.
# g_v(x) = [deg_x(v) >= theta] OR OR_u (x_vu AND [codeg_x(v,u) >= theta2]). Monotone, polynomial size.
# If v is giant, deg(v) ~ p(1-alpha)m (low), present neighbours u are small with codeg ~ p^2 (1-alpha)(1-1/q) m,
# while a giant u has codeg ~ p^2 (1-alpha) m; so adding the giant pair vu flips g_v when p is in a window of
# relative width ~1/(2q) around p*. Witness: random equipartition-type labels (giant part alpha m, q small parts),
# p uniform on [p0, p0+Delta], e uniform among giant pairs. We estimate discrepancy E g(X+e) - E g(X) exactly given X
# (counting flipping giant pairs) and the average host influence (host pairs at v and host pairs u-w, u, w in N(v)).
import numpy as np, sys
rng=np.random.default_rng(1186)
def run(m,k,alpha,p0,Delta,T):
    q=k-2; pstar=p0+Delta/2
    theta=int(pstar*m*((1-alpha)+(1-(1-alpha)/q))/2)                 # between giant and small degree at p*
    theta2=int(np.ceil(pstar**2*(1-alpha)*m*(1-1/(2*q))))             # between giant-small and giant-giant codegree
    big=int(alpha*m); nG=big*(big-1)//2
    sizes=[big]+[ (m-big)//q + (1 if i<(m-big)%q else 0) for i in range(q)]
    nH=(m*m-sum(s*s for s in sizes))//2
    disc=0.0; infH=0.0; v_giant=0; gz=0
    for t in range(T):
        lab=np.empty(m,int); perm=rng.permutation(m); lab[perm[:big]]=0
        lab[perm[big:]]=1+np.arange(m-big)%q
        p=p0+Delta*rng.random(); v=0
        hostv=lab!=lab[v]; hostv[v]=False
        rowv=hostv&(rng.random(m)<p); N=np.nonzero(rowv)[0]
        deg=len(N)
        # adjacency of every u to N(v): host pairs only
        hostUN=lab[:,None]!=lab[None,N]
        A=hostUN&(rng.random((m,len(N)))<p)
        A[N,np.arange(len(N))]=False                                   # no self loops
        # symmetrise inside N x N
        idx={u:i for i,u in enumerate(N)}
        sub=A[N,:]; sub=np.triu(sub,1); sub=sub|sub.T; A[N,:]=sub
        cod=A.sum(1)                                                  # codeg(v,u) for every u
        g0=(deg>=theta) or bool((cod[N]>=theta2).any())
        if lab[v]==0: v_giant+=1
        if g0: continue
        gz+=1
        if deg+1>=theta:
            fl=np.ones(m,bool)
        else:
            fl=cod>=theta2
        gi=(lab==0); gi[v]=False
        flipsG=int((fl&gi).sum()) if lab[v]==0 else 0                 # giant pairs at v (only if v giant)
        disc+=flipsG/nG
        # host influence: absent host pairs at v
        absent=hostv&~rowv
        fH=int((fl&absent).sum())
        # host pairs u-w with u, w in N(v), absent, host: flips if codeg(v,u) = theta2-1 or codeg(v,w) = theta2-1
        crit=(cod[N]==theta2-1)
        if crit.any():
            hostNN=(lab[N][:,None]!=lab[N][None,:]); absNN=hostNN&~sub; np.fill_diagonal(absNN,False)
            pairs=absNN&(crit[:,None]|crit[None,:]); fH+=int(np.triu(pairs,1).sum())
        infH+=fH/nH
    return disc/T, infH/T, v_giant/T, gz/T, theta, theta2
out=[]
for m,k,alpha,p0,Delta,T in [(1000,5,0.5,0.4,0.2,400),(2000,5,0.5,0.4,0.2,300),(3000,5,0.5,0.4,0.2,200),(2000,6,0.5,0.4,0.2,300)]:
    d,h,vg,gz,th,th2=run(m,k,alpha,p0,Delta,T)
    n=m*(m-1)//2
    out.append(f"m={m} k={k} alpha={alpha} p in [{p0},{p0+Delta}] T={T}: discrepancy {d:.3e} (n*disc = {n*d:.1f}, m*disc = {m*d:.3f}); avg host influence {h:.3e}; Pr[v giant] {vg:.2f}; Pr[g(X)=0] {gz:.2f}; theta {th}, theta2 {th2}")
    print(out[-1],flush=True)
open('r1186_out.txt','w').write("\n".join(out)+"\n")
