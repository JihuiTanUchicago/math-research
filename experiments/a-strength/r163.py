import itertools,subprocess,time,collections,sys,random
def tensor(nv,edges):
    ne=len(edges); return ne+nv,sorted((1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges))
def batch(insts,tag,tl):
    fn='sat/c_%s.q'%tag
    with open(fn,'w') as f:
        f.write('%d\n'%len(insts))
        for n,slots,T in insts: f.write('%d '%n+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
    o=subprocess.run(['sat/cdcl4','-b',fn,str(tl)],capture_output=True,text=True).stdout
    return [ln for ln in o.split('\n') if ln.startswith('s ')]
def pairings(items):
    # all ways to place up to 6 items into 3 unordered pairs of slots (pairs unordered, order inside pair irrelevant); pad with -1
    items=list(items)+[-1]*(6-len(items)); seen=set()
    for p in itertools.permutations(items):
        key=tuple(sorted(tuple(sorted(p[2*i:2*i+2])) for i in range(3)))
        if key not in seen: seen.add(key); yield p
def search(name,nv,edges,budget,tl=3,size=6,seed=0):
    t0=time.time(); n,T=tensor(nv,edges); ne=len(edges)
    sets=[]
    for S in itertools.combinations(range(n),size):
        Sm=sum(1<<i for i in S)
        if all(t&Sm for t in T): sets.append(S)
    random.Random(seed).shuffle(sets)
    st=collections.Counter(); done=0; sat=None
    for i in range(0,len(sets),20):
        if time.time()-t0>budget: break
        insts=[]; own=[]
        for S in sets[i:i+20]:
            for p in pairings(S): insts.append((n,list(p),T)); own.append(p)
        r=batch(insts,'r163',tl); st.update(r); done+=len(sets[i:i+20])
        for p,x in zip(own,r):
            if x=='s SATISFIABLE': sat=p
        if sat: break
    nm=lambda i: ('x%d%d'%edges[i] if i<ne else 'u%d'%(i-ne)) if i>=0 else '0'
    print('%-7s n=%d coordinate killers of size %d: %d, tried %d, results %s, %.0fs'%(name,n,size,len(sets),done,dict(st),time.time()-t0),flush=True)
    if sat: print('   SAT with pairs:',[(nm(sat[2*i]),nm(sat[2*i+1])) for i in range(3)])
tri=[(0,1),(1,2),(0,2)]
search('K3+K2',5,tri+[(3,4)],15,size=4)                         # control: s = 2, expect SAT quickly (3 pairs allowed)
search('C5',5,[(i,(i+1)%5) for i in range(5)],20,size=4)        # control: s = 3: with only 4 forms in 3 pairs
search('C5+K2',7,[(i,(i+1)%5) for i in range(5)]+[(5,6)],50)    # control: s = 4, expect no SAT
search('W5',6,[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)],110)
