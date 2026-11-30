import random, itertools, time, sys, collections, json, subprocess, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9; t0=time.time()
D=json.load(open('r125_control.json')); C2=set(D['C2']); M=D['M']
span=lambda B: frozenset(itertools.accumulate([0]) ) 
def sp(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
k4=killers(C2,4); target=sp(M[:4]); pos=[i for i,B in enumerate(k4) if sp(B)==target]
print('4-dim killers',len(k4),'planted killer listed by kgen at',pos,flush=True)
def run(Bs):
    insts=[]
    for B in Bs:
        Tc,L=coordinatise(C2,B); insts+=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,Mm)) for Mm in F28]
    return collections.Counter(bsat(insts,'r125',tl=5))
print('planted killer:',dict(run([k4[pos[0]]])),flush=True)
random.Random(1).shuffle(k4); tot=collections.Counter(); n=0
for i in range(0,len(k4),40):
    if time.time()-t0>float(sys.argv[1]): break
    tot.update(run(k4[i:i+40])); n+=40
print('shuffled order, killers tried',n,dict(tot),'%.0fs'%(time.time()-t0),flush=True)
