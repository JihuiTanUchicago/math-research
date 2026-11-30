# r361.py (round 353): entropy lower bounds for sums-differences exponents SD({0,inf,lam}; lam-1) on finite supports.
# maximize r subject to H(target) - r*H_k >= 0 (k = 1,2,3), P a probability vector on the support (SLSQP, restarts).
import sys, time
import numpy as np
from scipy.optimize import minimize
def setup(pts,lam):
    fs=[[i for i,j in pts],[j for i,j in pts],[i+lam*j for i,j in pts],[i+(lam-1)*j for i,j in pts]]
    Ms=[]
    for v in fs:
        vals=sorted(set(v)); M=np.zeros((len(vals),len(pts)))
        for c,x in enumerate(v): M[vals.index(x),c]=1
        Ms.append(M)
    return Ms
def H(q):
    q=np.clip(q,1e-300,None); return float(-(q*np.log(q)).sum())
def gradH(M,P):
    q=np.clip(M@P,1e-300,None); return -(np.log(q)+1)@M
def ratio(Ms,P): return H(Ms[3]@P)/max(H(Ms[k]@P) for k in range(3))
def solve(pts,lam,restarts=20,seed=0,tlim=60):
    Ms=setup(pts,lam); n=len(pts); rng=np.random.default_rng(seed); best=(0,None); t0=time.time()
    cons=[{'type':'eq','fun':lambda x: x[:n].sum()-1,'jac':lambda x: np.r_[np.ones(n),0]}]
    for k in range(3):
        cons.append({'type':'ineq','fun':(lambda x,k=k: H(Ms[3]@x[:n])-x[n]*H(Ms[k]@x[:n])),
                     'jac':(lambda x,k=k: np.r_[gradH(Ms[3],x[:n])-x[n]*gradH(Ms[k],x[:n]),-H(Ms[k]@x[:n])])})
    for it in range(restarts):
        if time.time()-t0>tlim: break
        P0=rng.dirichlet(np.ones(n)*(1.0 if it else 50.0)); r0=ratio(Ms,P0)*0.98
        res=minimize(lambda x:-x[n],np.r_[P0,r0],jac=lambda x:np.r_[np.zeros(n),-1],method='SLSQP',bounds=[(1e-9,1)]*n+[(1,2)],constraints=cons,options={'maxiter':500,'ftol':1e-12})
        P=np.clip(res.x[:n],0,None); P/=P.sum(); v=ratio(Ms,P)
        if v>best[0]: best=(v,P)
    return best
if __name__=='__main__':
    runs=[]
    for lam in (3,4,5):
        runs.append(('7pt',lam,[(0,1),(0,2),(lam,0),(lam,1),(lam,2),(2*lam,0),(2*lam,1)]))
        for m,n in ((3,3),(4,3),(3,4),(4,4),(5,4),(5,5)):
            runs.append(('grid %dx%d'%(m,n),lam,[(lam*i,j) for i in range(m) for j in range(n)]))
    runs.append(('unit grid 3x3',2,[(i,j) for i in range(3) for j in range(3)]))
    runs.append(('unit grid 4x4',2,[(i,j) for i in range(4) for j in range(4)]))
    runs.append(('unit grid 7x3',3,[(i,j) for i in range(7) for j in range(3)]))
    runs.append(('unit grid 10x4',3,[(i,j) for i in range(10) for j in range(4)]))
    for name,lam,pts in runs:
        v,P=solve(pts,lam,tlim=35)
        print('lambda %d %-14s points %2d  alpha %.5f  exponent %.5f'%(lam,name,len(pts),v,2-1/v),flush=True)
        if lam==3 and len(pts)<=20: print('   weights',{p:round(float(w),4) for p,w in zip(pts,P) if w>5e-4})
