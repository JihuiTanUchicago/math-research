# Round 1232: monotone (up-set) versus arbitrary half-plane tests on the pair of statistics (e, s = sum deg^2) for the
# density-matched pair: X = G(n, p), p ~ U[p0, p0+Delta]; Y = G(n, p') + K_k, p' matched. For each direction
# (cos a, sin a), the best threshold test on a*e+b*s has advantage = KS distance of the projected samples.
# Up-set tests: a in [0, pi/2] (nonnegative normal). Arbitrary: a in [0, pi).
import numpy as np, math, time
rng=np.random.default_rng(1232); out=[]
p0,Dl=0.5,0.1
def sample(n,k,M,planted):
    N=n*(n-1)//2; a=k*(k-1)//2; iu=np.triu_indices(n,1)
    E=np.empty(M); S=np.empty(M)
    for i in range(M):
        p=rng.uniform(p0,p0+Dl)
        if planted: p=(N*p-a)/(N-a)
        x=rng.random(N)<p
        A=np.zeros((n,n),dtype=np.int32); A[iu]=x; A=A+A.T
        if planted:
            K=rng.choice(n,k,replace=False); A[np.ix_(K,K)]=1; np.fill_diagonal(A,0)
        d=A.sum(1); E[i]=d.sum()/2; S[i]=(d.astype(np.float64)**2).sum()
    return E,S
def ks(u,v):
    allv=np.sort(np.concatenate([u,v])); cu=np.searchsorted(np.sort(u),allv,side='left')/len(u); cv=np.searchsorted(np.sort(v),allv,side='left')/len(v)
    return np.max(np.abs(cu-cv)), (cu-cv)[np.argmax(np.abs(cu-cv))]
for n in (100,200):
    k=math.ceil(2*math.log(n)/math.log(1/(p0+Dl)))+2; M=6000; t0=time.time()
    Ex,Sx=sample(n,k,M,False); Ey,Sy=sample(n,k,M,True)
    # standardise
    me,se=Ex.mean(),Ex.std(); ms,ss=Sx.mean(),Sx.std()
    ex,ey=(Ex-me)/se,(Ey-me)/se; sx,sy=(Sx-ms)/ss,(Sy-ms)/ss
    best_up=(0,None); best_all=(0,None)
    for ang in np.linspace(0,math.pi,361)[:-1]:
        c,s_=math.cos(ang),math.sin(ang)
        # threshold test [proj >= t]: advantage = P_Y - P_X = cdf_X(t) - cdf_Y(t)
        d,sgn=ks(c*ey+s_*sy,c*ex+s_*sx)
        val=d
        if val>best_all[0]: best_all=(val,ang)
        if ang<=math.pi/2+1e-9 and val>best_up[0]: best_up=(val,ang)
    N=n*(n-1)//2
    line=(f"n={n} k={k} M={M} ({time.time()-t0:.0f}s): best up-set half-plane advantage {best_up[0]:.4f} (angle {math.degrees(best_up[1]):.1f} deg), "
          f"best arbitrary half-plane {best_all[0]:.4f} (angle {math.degrees(best_all[1]):.1f} deg); sampling noise about {1.36*math.sqrt(2/M):.4f}; "
          f"N*up={N*best_up[0]:.0f}, N*all={N*best_all[0]:.0f}; corr(e,s) under X {np.corrcoef(Ex,Sx)[0,1]:.4f}")
    out.append(line); print(line,flush=True)
open('experiments/s41/r1232_out.txt','w').write("\n".join(out)+"\n")
# Part 2: quadrant up-sets [e >= a, s >= b] (AND of two monotone thresholds), best over a grid of (a, b).
out2=[]
for n in (100,200):
    k=math.ceil(2*math.log(n)/math.log(1/(p0+Dl)))+2; M=6000
    Ex,Sx=sample(n,k,M,False); Ey,Sy=sample(n,k,M,True)
    qa=np.quantile(np.concatenate([Ex,Ey]),np.linspace(0.02,0.98,49))
    best=(0,None)
    for a in qa:
        mx=Ex>=a; my=Ey>=a
        # residual s threshold among those
        cand=np.quantile(np.concatenate([Sx[mx],Sy[my]]),np.linspace(0.0,1.0,101)) if mx.any() and my.any() else []
        for b in cand:
            adv=np.mean(my&(Sy>=b))-np.mean(mx&(Sx>=b))
            if abs(adv)>abs(best[0]): best=(adv,(a,b))
    N=n*(n-1)//2
    line=f"n={n} k={k}: best quadrant up-set advantage {best[0]:.4f} (noise about {1.36*math.sqrt(2/M):.4f}, grid search inflates), N*adv={N*best[0]:.0f}; heuristic prediction N*adv ~ k^3/(Delta n) = {k**3/(Dl*n):.0f}"
    out2.append(line); print(line,flush=True)
open('experiments/s41/r1232_out.txt','a').write("\n".join(out2)+"\n")
