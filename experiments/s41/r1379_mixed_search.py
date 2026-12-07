# (1) C1322' on random monotone DNFs (J <= 8, exact over 2^J states), random q in (0.05,0.95), random a >= 0 (small, first order),
#     ratio = sum|phi| / ( max(a/q) * max(1, sum q Inf(q)) ), plus a hill-climb on (DNF, q, a) to maximise the ratio.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1379)
tn,tw=np.polynomial.legendre.leggauss(24); tn=(tn+1)/2; tw=tw/2
def weights(x):
    w=np.ones(1)
    for xj in x: w=np.concatenate([w*(1-xj), w*xj])
    return w
def dnf_table(J,terms):
    idx=np.arange(2**J); R=np.zeros(2**J,bool)
    for T in terms:
        m=sum(1<<j for j in T); R|=(idx&m)==m
    return R.astype(float)
def ratio(Rv,q,a):
    J=len(q)
    def d1(x,i):
        x1=x.copy(); x0=x.copy(); x1[i]=1; x0[i]=0; return weights(x1)@Rv-weights(x0)@Rv
    phi=np.array([sum(w*((q[i]+a[i])*d1(t*(q+a),i)-q[i]*d1(t*q,i)) for t,w in zip(tn,tw)) for i in range(J)])
    inf=np.array([d1(q.copy(),i) for i in range(J)])
    den=max(a/q)*max(1.0,np.dot(q,inf))
    return np.abs(phi).sum()/den, phi
def rand_inst(J):
    nt=rng.integers(1,7); terms=[tuple(sorted(rng.choice(J,rng.integers(1,4),replace=False))) for _ in range(nt)]
    q=rng.uniform(0.05,0.95,J); a=1e-4*rng.random(J)*(rng.random(J)<0.6)
    if a.max()==0: a[0]=1e-4
    return terms,q,a
best=(0,None)
for trial in range(4000):
    J=int(rng.integers(3,9)); terms,q,a=rand_inst(J)
    r,_=ratio(dnf_table(J,terms),q,a)
    if r>best[0]: best=(r,(J,terms,q,a))
print(f"random search (4000 instances): worst ratio {best[0]:.3f}")
# hill climb from the worst instance
r0,(J,terms,q,a)=best
for step in range(3000):
    t2=list(terms); q2=q.copy(); a2=a.copy(); mv=rng.integers(4)
    if mv==0: q2[rng.integers(J)]=np.clip(q2[rng.integers(J)]*np.exp(0.3*rng.standard_normal()),0.02,0.98)
    elif mv==1: i=rng.integers(J); a2[i]=max(0.0,a2[i]+1e-5*rng.standard_normal())
    elif mv==2 and len(t2)<10: t2.append(tuple(sorted(rng.choice(J,rng.integers(1,4),replace=False))))
    elif len(t2)>1: t2.pop(rng.integers(len(t2)))
    if a2.max()<=0: continue
    r,_=ratio(dnf_table(J,t2),q2,a2)
    if r>r0: r0,terms,q,a=r,t2,q2,a2
r,phi=ratio(dnf_table(J,terms),q,a)
print(f"after hill climb: worst ratio {r0:.3f}; J={J}, terms={terms}")
print("   q =",np.round(q,3)); print("   a/q =",np.round(a/q/max(a/q),3)); print("   phi/(max a/q) =",np.round(phi/max(a/q),4))
