# Find the r=5 star-lemma failure from r648_cons.py (seed 653) and re-check it.
import random, itertools, sys, numpy as np
sys.argv=['x','5','40']
src=open('r648_cons.py').read().split("r=int(sys.argv[1])")[0]; exec(src)
r=5; N=40; rng=random.Random(648+r)
for t in range(N):
    perm=list(range(r)); rng.shuffle(perm)
    sizes=[1,1,1]
    for _ in range(rng.randint(0,r-3)): sizes[rng.randrange(3)]+=1
    I=perm[:sizes[0]]; J=perm[sizes[0]:sizes[0]+sizes[1]]; K=perm[sizes[0]+sizes[1]:sum(sizes)]
    vec=lambda S:[1 if i in S else 0 for i in range(r)]
    u,up,wp=vec(I),vec(J),vec(K)
    v,vp,w=[[rng.randrange(2) for _ in range(r)] for _ in range(3)]
    T=full(r,[u,v,up,vp,w,wp])
    if not Qge_arr(T,r-1):
        print("FAIL I,J,K",I,J,K,"u",u,"v",v,"u'",up,"v'",vp,"w",w,"w'",wp)
        print("Q>=3:",Qge_arr(T,3))
        np.save('r648_cex.npy',T); break
