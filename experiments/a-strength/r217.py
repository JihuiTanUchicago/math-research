import sys,itertools,subprocess,collections,time
def tensor(nv,edges):
    ne=len(edges); return ne+nv,[(1<<e)|(1<<(ne+v))|(1<<(ne+w)) for e,(v,w) in enumerate(edges)]
def batchN(insts,tag,tl,ns):
    fn='sat/c_%s.q'%tag
    with open(fn,'w') as f:
        f.write('%d\n'%len(insts))
        for n,slots,T in insts: f.write('%d '%n+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
    o=subprocess.run(['sat/cdcl%d'%ns,'-b',fn,str(tl)],capture_output=True,text=True).stdout
    return [ln for ln in o.split('\n') if ln.startswith('s ')]
def matchings(items):
    if not items: yield []; return
    a=items[0]; rest=items[1:]
    for m in matchings(rest): yield [(a,-1)]+m
    for i,b in enumerate(rest):
        for m in matchings(rest[:i]+rest[i+1:]): yield [(a,b)]+m
def arrangements(forms,npairs):
    for m in matchings(list(forms)):
        if len(m)>npairs: continue
        m=m+[(-1,-1)]*(npairs-len(m)); yield [x for p in m for x in p]
C5=[(i,(i+1)%5) for i in range(5)]
if __name__=='__main__':
    t0=time.time()
    # validation
    n,T=tensor(5,C5); cov=[5+0,5+2,5+3]
    r=batchN([(n,a,T) for a in arrangements(cov,3)],'v1',20,6); print('C5, 3 pairs (cdcl6):',dict(collections.Counter(r)))
    n,T=tensor(7,C5+[(5,6)]); cov=[6+0,6+2,6+3,6+5]
    r=batchN([(n,a,T) for a in arrangements(cov,3)],'v2',20,6); print('C5+K2, 3 pairs:',dict(collections.Counter(r)))
    r=batchN([(n,a,T) for a in arrangements(cov,4)],'v3',20,8); print('C5+K2, 4 pairs (cdcl8):',dict(collections.Counter(r)))
    r=batchN([(n,a,T) for a in arrangements(cov,5)][:10],'v4',20,10); print('C5+K2, 5 pairs (cdcl10), first 10:',dict(collections.Counter(r)),'%.0fs'%(time.time()-t0),flush=True)
