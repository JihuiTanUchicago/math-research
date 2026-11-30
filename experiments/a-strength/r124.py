import random, itertools, time, sys, collections, json, subprocess, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9; t0=time.time()
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
rng=random.Random(124)
quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(4,9),2)]
rq=lambda: {q for q in quads if rng.random()<0.5}
def subst(C,M):  # x_i -> linear form M[i] (mask)
    R=set()
    for m in C:
        P={0}
        for i in range(9):
            if m>>i&1: P=pm(P,{1<<j for j in range(9) if M[i]>>j&1})
        R^=P
    return R
def rank(M):
    M=list(M); r=0
    for b in range(9):
        p=next((i for i in range(r,9) if M[i]>>b&1),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(9):
            if i!=r and M[i]>>b&1: M[i]^=M[r]
        r+=1
    return r
tries=0
while True:
    tries+=1; A1,B1,A2,B2=rq(),rq(),rq(),rq()
    if pm(A1,B1)^pm(A2,B2): continue
    Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
    if not Cp or killers(Cp,3): continue
    break
print('planted after',tries,'tries; (S) verified; no 3-dim killer; monomials',len(Cp),flush=True)
while True:
    M=[rng.randrange(1,512) for _ in range(9)]
    if rank(M)==9: break
C2=subst(Cp,M); print('after GL9:',len(C2),'monomials, 3-dim killers',len(killers(C2,3)),flush=True)
json.dump({'Cp':sorted(Cp),'C2':sorted(C2),'A1':sorted(A1),'B1':sorted(B1),'A2':sorted(A2),'B2':sorted(B2)},open('r124_control.json','w'))
k4=killers(C2,4); random.Random(1).shuffle(k4); print('4-dim killers',len(k4),flush=True); n=0; found=None
for i in range(0,len(k4),40):
    if time.time()-t0>float(sys.argv[1]): break
    insts=[]
    for B in k4[i:i+40]:
        Tc,L=coordinatise(C2,B); insts+=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,Mm)) for Mm in F28]
    sts=bsat(insts,'r124',tl=5); n+=len(insts)
    if 's SATISFIABLE' in sts: found=i; break
print('instances',n,'SAT found in batch',found,'%.0fs'%(time.time()-t0))
