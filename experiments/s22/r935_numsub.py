# Round 935: numerical search for restrictions <n,n,n> -> <q> over R (Levenberg-Marquardt with an l2 norm penalty).
# Usage: python3 r935_numsub.py n q starts lam seed tlimit
import sys, time, numpy as np
from scipy.optimize import least_squares
n,q,starts=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); lam=float(sys.argv[4]); rng=np.random.default_rng(int(sys.argv[5])); TL=float(sys.argv[6])
N=n*n; T=np.zeros((N,N,N))
for i in range(n):
    for j in range(n):
        for k in range(n): T[i*n+j,j*n+k,k*n+i]=1
D=np.zeros((q,q,q))
for i in range(q): D[i,i,i]=1
P=3*q*N; sl=np.sqrt(lam)
def unpack(x): return x[:q*N].reshape(q,N),x[q*N:2*q*N].reshape(q,N),x[2*q*N:].reshape(q,N)
def res(x):
    A,B,C=unpack(x); R=np.einsum('ia,jb,kc,abc->ijk',A,B,C,T,optimize=True)-D
    return np.concatenate([R.ravel(),sl*x])
def jac(x):
    A,B,C=unpack(x); J=np.zeros((q**3+P,P))
    MA=np.einsum('jb,kc,abc->ajk',B,C,T,optimize=True)   # dR[i,j,k]/dA[i,a]
    MB=np.einsum('ia,kc,abc->ibk',A,C,T,optimize=True)
    MC=np.einsum('ia,jb,abc->ijc',A,B,T,optimize=True)
    J4=J[:q**3].reshape(q,q,q,P)
    for i in range(q):
        J4[i,:,:,i*N:(i+1)*N]=MA.transpose(1,2,0)
        J4[:,i,:,q*N+i*N:q*N+(i+1)*N]=MB.transpose(0,2,1)
        J4[:,:,i,2*q*N+i*N:2*q*N+(i+1)*N]=MC
    J[q**3:]=sl*np.eye(P)
    return J
T0=time.time(); best=[]
for s in range(starts):
    if time.time()-T0>TL: break
    x0=rng.normal(size=P)*0.6
    r=least_squares(res,x0,jac=jac,method='lm',max_nfev=3000,xtol=1e-15,ftol=1e-15,gtol=1e-15)
    R=r.fun[:q**3]; resid=np.sqrt((R**2).sum()); nrm=np.linalg.norm(r.x)
    best.append((resid,nrm)); print(f'start {s} resid {resid:.3e} norm {nrm:.2f}',flush=True)
best.sort(); print('n',n,'q',q,'lam',lam,'starts',len(best),'best5',[(f'{a:.2e}',round(b,1)) for a,b in best[:5]],'time',round(time.time()-T0))
