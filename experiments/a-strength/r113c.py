import random, itertools, time, sys, collections, json
exec(open('r113b.py').read().split("\nif __name__=='__main__':")[0])
rng=random.Random(81); tri=[sum(1<<i for i in c) for c in itertools.combinations(range(8),3)]
def lam_of(C):
    for k in (1,2,3):
        o=subprocess.run(['sat/kgen','8',str(k),'0','x']+[str(m) for m in C],capture_output=True,text=True)
        if int(o.stderr.strip())>0: return k,int(o.stderr.strip())
    return 4,0
t0=time.time(); hist=collections.Counter(); cands=[]
while time.time()-t0<60:
    C={m for m in tri if rng.random()<rng.choice([0.3,0.5,0.5,0.7])}
    l,c=lam_of(C); hist[l]+=1
    if l==4: cands.append(sorted(C))
print('lambda distribution over random cubics on 8 variables:',dict(hist),flush=True)
# hill-climb: minimise number of 3-dim killers
best=None
for rs in range(6):
    C={m for m in tri if rng.random()<0.5}; l,c=lam_of(C)
    for step in range(40):
        if l==4: break
        m=rng.choice(tri); C2=C^{m}; l2,c2=lam_of(C2)
        if (l2,-c2)>=(l,-c): C,l,c=C2,l2,c2
    print('  restart',rs,'reached lambda',l,'with',c,'killers of that dim',flush=True)
    if l==4: cands.append(sorted(C))
res=[]
for C in cands[:6]:
    lam,r,ks=decide(C,maxk4=3000); print('lambda-4 cubic, %d terms, 4-dim killers %d ->'%(len(C),len(ks[4])),r,'%.0fs'%(time.time()-t0),flush=True); res.append((C,r))
    if time.time()-t0>240: break
json.dump(res,open('r113_l4.json','w'))
