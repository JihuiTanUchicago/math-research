# Round 938: max_nfev as 5th argument.
# Round 937: q = 10 starts near an induced-matching restriction of size 9 (plus random 10th row and noise), and random
# starts; two-phase LM as r936_numsub.py. Usage: python3 r937_near9.py seed tlimit noise frac_near
import sys, time, itertools, numpy as np
from scipy.optimize import least_squares
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
n=4; q=10; N=n*n; rng=np.random.default_rng(int(sys.argv[1])); TL=float(sys.argv[2]); NOISE=float(sys.argv[3]); FR=float(sys.argv[4]); NF=int(sys.argv[5])
cells=[(i*n+j,j*n+k,k*n+i) for i in range(n) for j in range(n) for k in range(n)]
T=np.zeros((N,N,N))
for c in cells: T[c]=1
# induced matching of size 9 by SAT
X=[i+1 for i in range(len(cells))]; top=len(cells); U=[[None]*N for _ in range(3)]; cl=[]
for f in range(3):
    for v in range(N):
        top+=1; U[f][v]=top; inc=[X[t] for t,c in enumerate(cells) if c[f]==v]
        cl.append([-U[f][v]]+inc); cl+= [[U[f][v],-x] for x in inc]
        enc=CardEnc.atmost(inc,1,top_id=top,encoding=EncType.pairwise); cl+=enc.clauses; top=max(top,enc.nv)
for t,c in enumerate(cells): cl.append([X[t]]+[-U[f][c[f]] for f in range(3)])   # induced
enc=CardEnc.atleast(X,9,top_id=top,encoding=EncType.seqcounter); cl+=enc.clauses
S=Glucose4(bootstrap_with=cl); assert S.solve(); m=set(l for l in S.get_model() if l>0)
IM=[cells[t] for t in range(len(cells)) if X[t] in m]; print('induced matching',IM,flush=True)
D=np.zeros((q,q,q))
for i in range(q): D[i,i,i]=1
P=3*q*N; SL=[0.0]
def unpack(x): return x[:q*N].reshape(q,N),x[q*N:2*q*N].reshape(q,N),x[2*q*N:].reshape(q,N)
def res(x):
    A,B,C=unpack(x); R=np.einsum('ia,jb,kc,abc->ijk',A,B,C,T,optimize=True)-D
    return np.concatenate([R.ravel(),SL[0]*x])
def jac(x):
    A,B,C=unpack(x); J=np.zeros((q**3+P,P))
    MA=np.einsum('jb,kc,abc->ajk',B,C,T,optimize=True); MB=np.einsum('ia,kc,abc->ibk',A,C,T,optimize=True); MC=np.einsum('ia,jb,abc->ijc',A,B,T,optimize=True)
    J4=J[:q**3].reshape(q,q,q,P)
    for i in range(q):
        J4[i,:,:,i*N:(i+1)*N]=MA.transpose(1,2,0); J4[:,i,:,q*N+i*N:q*N+(i+1)*N]=MB.transpose(0,2,1); J4[:,:,i,2*q*N+i*N:2*q*N+(i+1)*N]=MC
    J[q**3:]=SL[0]*np.eye(P); return J
def near():
    A=np.zeros((q,N)); B=np.zeros((q,N)); C=np.zeros((q,N))
    for i,(a,b,c) in enumerate(IM): A[i,a]=B[i,b]=C[i,c]=1
    A[9]=rng.normal(size=N); B[9]=rng.normal(size=N); C[9]=rng.normal(size=N)
    return np.concatenate([A.ravel(),B.ravel(),C.ravel()])+NOISE*rng.normal(size=P)
T0=time.time(); out=[]
while time.time()-T0<TL:
    mode='near' if rng.random()<FR else 'rand'
    x0=near() if mode=='near' else rng.normal(size=P)*0.6
    SL[0]=np.sqrt(1e-3); r=least_squares(res,x0,jac=jac,method='lm',max_nfev=NF,xtol=1e-15,ftol=1e-15,gtol=1e-15)
    SL[0]=np.sqrt(1e-10); r=least_squares(res,r.x,jac=jac,method='lm',max_nfev=NF,xtol=1e-15,ftol=1e-15,gtol=1e-15)
    rr=np.sqrt((r.fun[:q**3]**2).sum()); nm=np.linalg.norm(r.x)
    kind='bounded-exact' if rr<1e-8 and nm<20 else ('border-type' if rr<1e-3 else ('stuck~1' if abs(rr-1)<0.05 else 'other'))
    out.append((mode,kind)); print(mode,f'{rr:.3e}',f'{nm:.1f}',kind,round(time.time()-T0),flush=True)
    if kind=='bounded-exact': np.save('r937_solution.npy',r.x)
from collections import Counter
print('SUMMARY',sorted(Counter(out).items()))
