# Search integer stars S (entries in {-1,0,1}) with GR(<5> - S) apparently 3 in characteristic 0:
# screen by analytic rank over F_7 and F_11 (both near 3 suggests GR = 3, which would give Q <= 3 over C).
import numpy as np, itertools, math, random, sys
src=open('r650_gr.py').read(); exec(src.split('u=[1,0,0,0,0]')[0]); exec('def countA'+src.split('def countA')[1].split('for p in')[0])
def AR(T,p): return 10-math.log(countA(T,p),p)
rng=random.Random(int(sys.argv[1])); best=[]
import time; t0=time.time()
while time.time()-t0<float(sys.argv[2]):
    vecs=[np.array([rng.choice([-1,0,0,1]) for _ in range(5)]) for _ in range(6)]
    u,v,up,vp,w,wp=vecs
    S=np.einsum('i,j,k->ijk',u,up,w)+np.einsum('i,j,k->ijk',u,vp,wp)+np.einsum('i,j,k->ijk',v,up,wp)
    A=-S
    for i in range(5): A[i,i,i]+=1
    a7=AR(A,7)
    if a7<3.5:
        a11=AR(A,11)
        best.append((a7,a11,[list(x) for x in vecs])); print(f"AR7={a7:.3f} AR11={a11:.3f} vecs={[list(x) for x in vecs]}",flush=True)
print("done",len(best))
