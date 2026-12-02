import numpy as np, itertools, sys
exec(open('r608_sat3.py').read().split('\nif __name__')[0])
u=[1,0,0,0,0]; v=[1,0,1,1,1]; up=[0,0,1,0,1]; vp=[0,1,1,0,1]; w=[0,0,1,1,1]; wp=[0,1,0,1,0]
S=np.einsum('i,j,k->ijk',u,up,w)+np.einsum('i,j,k->ijk',u,vp,wp)+np.einsum('i,j,k->ijk',v,up,wp)
A=-S
for i in range(5): A[i,i,i]+=1
p=int(sys.argv[1]); cells=[]
for idx in itertools.product(range(5),repeat=3): cells+=[idx]*int(A[idx]%p)
print(f"F{p}: Q(A)>=4 ?", Qge_sat([5,5,5],cells,4,p), flush=True)
