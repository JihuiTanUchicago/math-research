import sys,collections
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
def allsub(nv,edges):
    ne=len(edges)
    for d,S in subspaces(nv):
        kb=basis_of(S,nv); NB=complete(kb,nv); inv=invert(NB,nv)
        uform=[{1<<(ne+j) for j in range(nv) if inv[v]>>j&1} for v in range(nv)]
        dead=sum(1<<(ne+j) for j in range(d)); cols=collections.defaultdict(int)
        for e,(v,w) in enumerate(edges):
            for m in pm(uform[v],uform[w]):
                if not m&dead: cols[m]^=1<<e
        r=len(basis_of(span(list(cols.values())),ne)) if cols else 0
        yield d,r,S
def nm(m,nv): return '+'.join('u%d'%v for v in range(nv) if m>>v&1)
for name in ('W5','octa','h11b','prism'):
    ed=G[name]; best={}
    for d,r,S in allsub(6,ed):
        for f in S:
            if f and d-1+r<best.get(f,99): best[f]=d-1+r
    c=collections.Counter(best.values())
    print(name,'lambda(T mod f) over the 63 forms f:',dict(sorted(c.items())),'| forms with value<=4 by weight:',dict(sorted(collections.Counter(bin(f).count('1') for f,v in best.items() if v<=4).items())))
