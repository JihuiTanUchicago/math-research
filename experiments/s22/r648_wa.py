# Explicit non-additivity: A = <5> - S (S = image of W), Q(A) = 3 over F2 but W (+) A >= <5> over every field.
import numpy as np, itertools, sys
exec(open('r608_sat3.py').read().split('\nif __name__')[0])
u=[1,0,0,0,0]; v=[1,0,1,1,1]; up=[0,0,1,0,1]; vp=[0,1,1,0,1]; w=[0,0,1,1,1]; wp=[0,1,0,1,0]
r=5
S=np.einsum('i,j,k->ijk',u,up,w)+np.einsum('i,j,k->ijk',u,vp,wp)+np.einsum('i,j,k->ijk',v,up,wp)
D=np.zeros((5,5,5),dtype=int)
for i in range(5): D[i,i,i]=1
A=D-S   # over Z
# W (+) A in format 7x7x7 (W on indices 0,1; A on 2..6); maps (x,y) -> Mx + y
Wt=np.zeros((2,2,2),dtype=int); Wt[0,0,1]=Wt[0,1,0]=Wt[1,0,0]=1
T=np.zeros((7,7,7),dtype=int); T[:2,:2,:2]=Wt; T[2:,2:,2:]=A
Ma=np.zeros((5,7),dtype=int); Mb=np.zeros((5,7),dtype=int); Mc=np.zeros((5,7),dtype=int)
Ma[:,0]=u; Ma[:,1]=v; Mb[:,0]=up; Mb[:,1]=vp; Mc[:,0]=wp; Mc[:,1]=w
for M in (Ma,Mb,Mc): M[:,2:]=np.eye(5,dtype=int)
R=np.einsum('ia,jb,kc,abc->ijk',Ma,Mb,Mc,T)
print("restriction of W(+)A equals <5> over Z:", np.array_equal(R,D))
for p in (2,3):
    cells=[]
    for idx in itertools.product(range(5),repeat=3):
        cells+=[idx]*int(A[idx]%p)
    q3=Qge_sat([5,5,5],cells,3,p); q4=Qge_sat([5,5,5],cells,4,p)
    print(f"F{p}: Q(A)>=3 {q3}, Q(A)>=4 {q4}",flush=True)
