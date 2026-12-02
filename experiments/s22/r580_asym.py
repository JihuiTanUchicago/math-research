# Asymptotic subrank of R100 graph tensors via Strassen's tight-tensor formula
# Q~(T) = min_theta max_P 2^{sum theta_i H(P_i)} = 2^{max_P min_i H(P_i)} (minimax)
import random, math, itertools, sys
import numpy as np, cvxpy as cp, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds

def graph(n_per, deg, seed):
    rng = random.Random(seed); parts = [list(range(i*n_per,(i+1)*n_per)) for i in range(3)]
    d = {v:0 for p in parts for v in p}; E=set()
    for _ in range(40*n_per):
        i,j = rng.sample(range(3),2); u=rng.choice(parts[i]); v=rng.choice(parts[j])
        if d[u]<deg and d[v]<deg and (min(u,v),max(u,v)) not in E:
            E.add((min(u,v),max(u,v))); d[u]+=1; d[v]+=1
    return parts, sorted(E)

def support(parts, E):
    part = {v:i for i,p in enumerate(parts) for v in p}
    trip=[]
    for idx,(u,v) in enumerate(E):
        c=[None]*3; c[part[u]]=('v',u); c[part[v]]=('v',v); k=3-part[u]-part[v]; c[k]=('p',idx)
        trip.append(tuple(c))
    return trip

def hstar(trip):
    m=len(trip); P=cp.Variable(m, nonneg=True); cons=[cp.sum(P)==1]; t=cp.Variable(); 
    for i in range(3):
        labels=sorted(set(x[i] for x in trip),key=str); A=np.zeros((len(labels),m))
        for e,x in enumerate(trip): A[labels.index(x[i]),e]=1
        cons.append(t <= cp.sum(cp.entr(A@P))/math.log(2))
    cp.Problem(cp.Maximize(t),cons).solve(solver='CLARABEL'); return t.value

def vc(nv,E):
    c=np.ones(nv); A=np.zeros((len(E),nv))
    for r,(u,v) in enumerate(E): A[r,u]=A[r,v]=1
    res=milp(c,constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(nv),bounds=Bounds(0,1)); return round(res.fun)

def nu(E):
    G=nx.Graph(); G.add_edges_from(E); return len(nx.max_weight_matching(G,maxcardinality=True))

# sanity: perfect matching between parts 0,1 -> unit tensor
parts=[list(range(5)),list(range(5,10)),[]]; E=[(i,i+5) for i in range(5)]
print("matching check: 2^h* =", round(2**hstar(support(parts,E)),4), "(expect 5)")
rows=[]
for n_per in [4,6,8,12,20]:
    for s in range(4):
        parts,E=graph(n_per,3,1000*n_per+s); T=support(parts,E); h=hstar(T)
        V=vc(3*n_per,E); N=nu(E); rows.append((n_per,len(E),N,2**h,V))
        print(f"n/part {n_per} |E| {len(E)} nu {N} Q~ {2**h:.3f} VC {V} VC/Q~ {V/2**h:.3f} Q~/nu {2**h/N:.3f}")
