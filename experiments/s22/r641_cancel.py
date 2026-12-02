# Explicit restriction of the minimal C627 exception to <3> over every field (signs instead of F2 cancellation).
import numpy as np, itertools
H=[(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]
T=np.zeros((4,5,5),dtype=int)
for c in H: T[c]=1
A=np.array([[0,0,0,1],[0,0,1,0],[1,-1,0,0]])   # a3 ; a2 ; a0 - a1
B=np.array([[1,0,0,0,0],[0,0,0,1,1],[0,0,1,0,0]])  # b0 ; b3 + b4 ; b2
C=np.array([[0,1,0,0,0],[1,0,0,0,0],[0,0,0,1,0]])  # c1 ; c0 ; c3
R=np.einsum('ia,jb,kc,abc->ijk',A,B,C,T)
print(R.tolist())
print("equals <3> over Z (hence over every field):", all(R[i,j,k]==(1 if i==j==k else 0) for i,j,k in itertools.product(range(3),repeat=3)))
# tightness labels
import sys; sys.path.insert(0,'.')
src=open('r635_selfcheck.py').read(); exec('import numpy as np\ndef tight'+src.split('def tight')[1].split('def antichain_proj')[0])
print("support tight:",tight(H))
