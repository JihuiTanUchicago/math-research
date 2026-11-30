import random, itertools, time, sys, collections, json, subprocess
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9
tri=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def dT(C):
    E={0}
    for m in C: E=E^{x|m for x in E if not x&m}
    return max(bin(x).count('1') for x in E)//3
rng=random.Random(116); t0=time.time()
while True:
    C={m for m in tri if rng.random()<rng.choice([0.3,0.5,0.5])}
    if dT(C)>=3: continue
    if not killers(C,3): break
json.dump(sorted(C),open('r117_C.json','w')); print('C',len(C),'monomials',sorted(C),flush=True)
t1=time.time(); k4=killers(C,4); print('4-dim killers:',len(k4),'kgen %.1fs'%(time.time()-t1),flush=True)
# independent check of a sample of killers: C mod K == 0 by Gaussian substitution
def inideal(C,B):
    Tc,L=coordinatise(C,B); return True if Tc is not None else False
random.Random(1).shuffle(k4); stats=collections.Counter(); done=0; sat=None
for i in range(0,len(k4),40):
    if time.time()-t0>float(sys.argv[1]): break
    insts=[];
    for B in k4[i:i+40]:
        Tc,L=coordinatise(C,B); insts+=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M)) for M in F28]
    sts=bsat(insts,'r117',tl=5); stats.update(sts); done+=len(k4[i:i+40])
    print(done,dict(stats),'%.0fs'%(time.time()-t0),flush=True)
    if 's SATISFIABLE' in sts: sat=i; break
print('RESULT killers',len(k4),'tried',done,dict(stats),'SAT' if sat is not None else 'no SAT')
