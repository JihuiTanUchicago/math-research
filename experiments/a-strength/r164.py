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
def search(name,nv,edges,budget,tl=3,size=6,seed=0,start=0,par=0,tag='x'):
    t0=time.time(); n,T=tensor(nv,edges); ne=len(edges)
    sets=[]
    for S in itertools.combinations(range(n),size):
        Sm=sum(1<<i for i in S)
        if all(t&Sm for t in T): sets.append(S)
    random.Random(seed).shuffle(sets)
    st=collections.Counter(); done=0; sat=None
    last=start
    for i in range(start,len(sets),20):
        if (i//20)%2!=par: continue
        if time.time()-t0>budget: break
        last=i+20
        insts=[]; own=[]
        for S in sets[i:i+20]:
            for p in pairings(S): insts.append((n,list(p),T)); own.append(p)
        r=batch(insts,tag,tl); st.update(r); done+=len(sets[i:i+20])
        for p,x in zip(own,r):
            if x=='s SATISFIABLE': sat=p
        if sat: break
    nm=lambda i: ('x%d%d'%edges[i] if i<ne else 'u%d'%(i-ne)) if i>=0 else '0'
    print('%-7s n=%d sets %d, worker %d from %d: tried %d, reached index %d, results %s, %.0fs'%(name,n,len(sets),par,start,done,last,dict(st),time.time()-t0),flush=True)
    if sat: print('   SAT with pairs:',[(nm(sat[2*i]),nm(sat[2*i+1])) for i in range(3)])

G={'W5':(6,[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)]),'prism':(6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]),'C7':(7,[(i,(i+1)%7) for i in range(7)])}
name=sys.argv[1]; nv,ed=G[name]
search(name,nv,ed,float(sys.argv[2]),start=int(sys.argv[3]),par=int(sys.argv[4]),tag='r164_%s_%s'%(name,sys.argv[4]))
